"""Check the biological cases, source files and reference calculations."""
import argparse
import copy
import hashlib
import json
import re
from pathlib import Path

from derive import derive
from render_cases import render_cases

B = Path(__file__).resolve().parent
ROOT = B.parents[2]
UNDISTRIBUTED_SOURCE_PDFS = {"evidence/luria-delbruck-1943.pdf"}


def read(name):
    return json.loads((B / name).read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate():
    inputs, evaluation = read("inputs.json"), read("evaluation.json")
    sources = read("sources.json")["source_records"]
    ps, es = inputs["problems"], evaluation["problems"]
    pids = [p["problem_id"] for p in ps]
    qids = [q["question_id"] for p in ps for q in p["questions"]]
    assert pids == ["B001", "B002", "B003", "B004"]
    assert len(qids) == len(set(qids)) == 8
    assert evaluation["evaluation_only"] is True
    assert pids == [e["problem_id"] for e in es]
    sids = [s["source_id"] for s in sources]
    assert len(sids) == len(set(sids)) == 4

    old = json.loads((ROOT / "development/s2-nonbio-v1/inputs/evidence.json").read_text())
    expansion = json.loads((ROOT / "development/s2-nonbio-expansion/batch-001/inputs.json").read_text())
    old_choices = json.loads((ROOT / "development/s2-nonbio-v1/choices/inputs.json").read_text())
    old_ids = [p["group_id"] for p in old]
    exp_ids = [p["problem_id"] for p in expansion["problems"]]
    old_qids = {q["question_id"] for q in old_choices["questions"]}
    old_qids |= {q["question_id"] for p in expansion["problems"] for q in p["questions"]}
    assert not set(qids) & old_qids
    assert len(set(old_ids + exp_ids + pids)) == 20
    assert len(old_ids) == 6 and len(exp_ids) == 10
    assert evaluation["review"]["reviewer"] == "author"
    assert evaluation["review"]["reviewed_on"] and evaluation["review"]["scope"]

    forbidden = {"reference_option", "rationale", "expected_code_output", "review", "reviewer", "reviewed_on", "final_label"}
    def clean_inputs(item):
        if isinstance(item, dict):
            assert not set(item) & forbidden
            for v in item.values():
                clean_inputs(v)
        elif isinstance(item, list):
            for v in item:
                clean_inputs(v)
    clean_inputs(inputs)

    fallback_checks = 0
    for p, e in zip(ps, es, strict=True):
        pid = p["problem_id"]
        assert re.fullmatch(r"B\d{3}", pid)
        assert len(p["questions"]) == 2
        assert set(p["source_ids"]) <= set(sids)
        assert {x["source_id"] for x in p["evidence"]} == set(p["source_ids"])
        assert all(x["location"] and x["text"] for x in p["evidence"])
        assert p["claim_origin"] == "benchmark_constructed_not_a_source_author_claim"
        assert [q["question_id"] for q in p["questions"]] == [q["question_id"] for q in e["questions"]]
        answers = {q["question_id"]: q["reference_option"] for q in e["questions"]}
        for i, (q, ref) in enumerate(zip(p["questions"], e["questions"]), 1):
            qid = q["question_id"]
            assert qid == f"{pid}-Q{i:02d}"
            assert {"other", "not_stated", "conflicting"} <= set(q["options"])
            assert all(isinstance(x, str) and x.strip() for x in q["options"].values())
            for fragment in ["Select exactly one", "missing, partial, or ambiguous", "conflicting before", "Do not count"]:
                assert fragment in q["instruction"]
            assert ref["reference_option"] in q["options"] and ref["rationale"] and ref["downstream_role"]
            for choice, output in [("other", "candidate_completion_required"),
                                   ("not_stated", "insufficient_evidence"),
                                   ("conflicting", "evidence_conflict")]:
                candidate = dict(answers, **{qid: choice})
                result = derive(p, candidate)
                assert result == {"status": output, "counts": None, "clauses": None, "final_label": None}
                fallback_checks += 1
        assert derive(p, answers) == e["expected_code_output"]
        try:
            derive(p, {})
        except ValueError:
            pass
        else:
            raise AssertionError("Missing answer was silently treated as source evidence")
        mixed = {p["questions"][0]["question_id"]: "not_stated", p["questions"][1]["question_id"]: "conflicting"}
        assert derive(p, mixed)["status"] == "evidence_conflict"

    # Selected-arm scope and donor identity matter independently of row count.
    pooling = copy.deepcopy(ps[2])
    answers = {q["question_id"]: q["reference_option"] for q in es[2]["questions"]}
    pooling["records"]["pools"] = [p for p in pooling["records"]["pools"] if p["pool_size"] == 8]
    assert derive(pooling, answers) == es[2]["expected_code_output"]
    for pool in pooling["records"]["pools"]:
        if pool["pool_id"].endswith("2"):
            pool["contributors"] = ["new_" + c for c in pool["contributors"]]
    result = derive(pooling, answers)
    assert result["counts"]["distinct_contributors"] == 32
    assert result["clauses"]["distinct_mice"] == "consistent"
    assert result["counts"]["separately_observed_contributor_profiles"] == 0
    assert es[3]["expected_code_output"]["counts"]["validated_new_germline_lines"] is None
    assert es[0]["expected_code_output"]["counts"]["distinct_F0_ancestors"] is None
    assert es[1]["expected_code_output"]["counts"]["exact_mutation_origins"] is None

    assert (B / "CASES.md").read_text() == render_cases(), "CASES.md differs from the case data"
    omitted = {p for p in UNDISTRIBUTED_SOURCE_PDFS if not (B / p).exists()}
    assert UNDISTRIBUTED_SOURCE_PDFS <= {p for s in sources for p in s['local_files']}
    asset_count = 0
    for source in sources:
        assert source["verified_locations"] and source["limitations"]
        for path, digest in source["local_files"].items():
            if path in omitted:
                continue
            assert sha(B / path) == digest, f"Source asset changed: {path}"
            asset_count += 1
    return {"cases": len(ps), "questions": len(qids), "fallback_checks": fallback_checks,
            "source_assets_verified": asset_count, "source_assets_omitted": sorted(omitted)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true", help=argparse.SUPPRESS)
    parser.parse_args()
    print(json.dumps({"status": "passed", **validate()}, indent=2))


if __name__ == "__main__":
    main()
