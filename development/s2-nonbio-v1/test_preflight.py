from copy import deepcopy
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from rules import conclude, predict
from score import evaluate

BASE = Path(__file__).resolve().parent


class PreflightChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads((BASE/"inputs/cases.json").read_text())
        cls.groups = json.loads((BASE/"inputs/evidence.json").read_text())
        cls.refs = json.loads((BASE/"evaluation/references.json").read_text())

    def example(self, cid):
        c = deepcopy(next(c for c in self.cases if c["case_id"] == cid))
        text = next(g["evidence_text"] for g in self.groups if g["group_id"] == c["group_id"])
        return c, text

    def all_predictions(self):
        return [predict(*self.example(c["case_id"])) for c in self.cases]

    def test_reviewed_text_predictions_and_separate_oracle(self):
        scores, oracle = evaluate(self.all_predictions(), self.cases, self.refs)
        self.assertEqual(len(oracle), 12)
        for r in scores["per_case"]:
            for k in ("relation_exact", "count_correct", "label_correct", "action_correct", "oracle_count_correct", "oracle_label_correct"):
                self.assertTrue(r[k], (r["case_id"], k))
            self.assertTrue(r.get("engineering_correct", True))

    def test_evidence_matches_case_documentation(self):
        document = (BASE / "CASES.md").read_text()
        for group in self.groups:
            section = document.split("\n## " + group["group_id"] + "\n", 1)[1].split("\n## ", 1)[0]
            passage = "\n".join(line[2:] for line in section.splitlines() if line.startswith("> "))
            self.assertEqual(group["evidence_text"], passage)

    def test_ids_and_claim_numbers_do_not_drive_relation_extraction(self):
        for case in self.cases:
            c, text = self.example(case["case_id"])
            before = predict(c, text)
            c["case_id"], c["group_id"] = "renamed", "unseen-name"
            c["claim_text"] = "There are 999 independent units."
            c["declared_counts"] = {"target": 999}
            after = predict(c, text)
            self.assertEqual(before["extraction"], after["extraction"])
            self.assertEqual(after["result"]["label"], "insufficient" if case["case_id"] == "D03" else "inconsistent")

    def test_mix_numerals_and_scope_conditions(self):
        c, text = self.example("D01-S")
        changed = text.replace("three prisms", "four prisms")
        c["declared_counts"] = {"target": 1, "prism": 4, "half_prism": 8}
        p = predict(c, changed)
        self.assertEqual(p["result"]["counts"], {"target": 1, "prism": 4, "half_prism": 8})
        self.assertEqual(p["result"]["label"], "supported")
        c["scope"]["same_curing_scheme"] = False
        self.assertIsNone(predict(c, text)["result"]["label"])

    def test_build_ids_are_extracted_and_scope_filtered(self):
        c, text = self.example("D02")
        text = text.replace("7, 8, and 9", "17, 18, and 19")
        c["scope"]["specimen_ids"] = ["17", "19"]
        p = predict(c, text)
        self.assertEqual(p["extraction"]["relation"]["memberships"], [["17", "build1"], ["19", "build1"]])
        c["scope"]["specimen_ids"] = ["7"]
        self.assertIsNone(predict(c, text)["result"]["label"])

    def test_empty_or_incomplete_memberships_leave_count_unknown(self):
        extraction = predict(*self.example("D02"))["extraction"]
        for memberships, claimed in (([], 0), ([["7", "build1"], ["8", None]], 1)):
            with self.subTest(memberships=memberships):
                extraction["relation"]["memberships"] = memberships
                result = conclude(extraction, {"target": claimed})
                self.assertIsNone(result["count"])
                self.assertEqual(result["label"], "insufficient")

    def test_heat_scope_and_duplicate_ids(self):
        c, text = self.example("H01-L")
        text = text.replace("1, 10, 16, 19, and 24", "2, 4, 4, 6, 8, and 10")
        c["scope"]["column_ids"] = ["2", "4", "6", "8", "10", "10"]
        self.assertEqual(predict(c, text)["result"]["count"], 5)
        c["target_treatment"] = "whole-specimen heat treatment"
        self.assertEqual(predict(c, text)["result"]["count"], 1)
        c["scope"]["temperature_c"] = 800
        self.assertIsNone(predict(c, text)["result"]["label"])

    def test_c02_correct_operator_and_six_row_range(self):
        c, text = self.example("C02-S")
        p = predict(c, text)
        self.assertEqual(p["result"]["counts"], {"target": 2, "cutter": 1, "scan": 6})
        self.assertEqual([r["operator"] for r in p["extraction"]["relation"]["scan_rows"]], ["O1"]*3+["O3"]*3)
        c["scope"]["operators"] = ["O1"]
        p = predict(c, text)
        self.assertEqual((p["result"]["count"], p["result"]["label"]), (1, "inconsistent"))
        c["scope"]["part_ids"].append("1C")
        self.assertIsNone(predict(c, text)["result"]["label"])

    def test_d03_three_fields_and_no_invented_run_count(self):
        c, text = self.example("D03")
        p = predict(c, text)
        self.assertEqual(p["extraction"]["relation"]["atoms"], {"treatment_level": "water_bath_temperature_control", "run_boundary": "not_stated", "specimen_assignment": "not_stated"})
        self.assertIsNone(p["result"]["count"])
        p = predict(c, text+" The three prisms belong to runs A, B, and C, each with a separately set temperature.")
        self.assertIsNone(p["result"]["label"])
        self.assertEqual(p["route"], "review_before_model_design")

    def test_unknown_or_missing_clauses_are_not_scientific_insufficiency(self):
        for case in self.cases:
            c, text = self.example(case["case_id"])
            for changed in (text+" Additional run details are available.", text.split(". ", 1)[1]):
                p = predict(c, changed)
                self.assertIsNone(p["result"]["label"])
                self.assertEqual(p["model_calls"], 0)

    def test_candidate_omission_only_gates_simulated_branch(self):
        c, text = self.example("D01-O")
        p = predict(c, text)
        self.assertEqual(p["engineering"]["choice"], "other")
        self.assertIsNone(p["engineering"]["downstream_count"])
        self.assertEqual(p["result"]["count"], 1)
        c["engineering"]["choices"].append({"id": "mixing_batch", "text": "One batch from one mixing operation"})
        self.assertEqual(predict(c, text)["engineering"]["action"], "continue")

    def test_no_reference_or_network_access_during_predictions(self):
        examples = [self.example(c["case_id"]) for c in self.cases]
        with patch("pathlib.Path.open", side_effect=AssertionError("file access")), patch("builtins.open", side_effect=AssertionError("file access")), patch("socket.socket", side_effect=AssertionError("network")):
            for c, text in examples:
                self.assertEqual(predict(c, text)["extraction"]["status"], "parsed")


if __name__ == "__main__":
    unittest.main(verbosity=2)
