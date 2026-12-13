"""Check cases E001–E010 against their sources, reference answers and calculations."""

import argparse
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE.parents[2]))

from development.s2_execution.common import loads, read, sha
from development.s2_execution.dataset import reject_reference_fields
from development.s2_execution.derive import derive_nonbio


def check_sources(problems):
    sources = read(BASE / "sources.json")
    records = sources["source_records"]
    by_id = {s["source_id"]: s for s in records}
    assert len(by_id) == len(records) == 12
    assert len({s["source_family"] for s in records}) == sources["source_family_count"] == 10

    optional = {
        "evidence/cloud-2014-report.pdf",
        "evidence/metrology-1510.07866v3.pdf",
        "evidence/paired-fixed-1806.01871v1.pdf",
    }
    assert optional == {name for s in records for name in s.get("local_file_sha256", {})}
    for sid, source in by_id.items():
        assert source["url"].startswith("https://") and source["version"] and source["inspected_locations"], sid
        linked = [p["problem_id"] for p in problems if sid in p["source_ids"]]
        assert linked and linked == source["linked_problem_ids"], sid
        assert set(source.get("local_file_sha256", {})) <= set(source["local_files"])
        for name in source["local_files"]:
            path = BASE / name
            if name in optional and not path.exists():
                continue
            assert path.is_file(), name
            if name in optional:
                assert sha(path) == source["local_file_sha256"][name], name
    return by_id


def check_records(pid, records, section):
    if pid == "E008":
        assert records["factor_order"] == list(range(1, 9))
        runs = records["runs"]
        assert [row["column"] for row in runs] == list(range(1, 21))
        for row in runs:
            signs = row["factor_settings"]
            assert len(signs) == 8 and set(signs) <= {"+", "-"}
            assert f'| {row["column"]} | {" | ".join(signs)} | {row["y"]} |' in section
    elif records:
        assert loads(section.split("```json\n", 1)[1].split("```", 1)[0]) == records, pid
        if pid == "E007":
            assert set(records["original_extra_start_years"]).isdisjoint(records["smbb_extra_start_years"])


def check_case(problem, reference, sources, section):
    pid = problem["problem_id"]
    assert reference["problem_id"] == pid
    assert problem["source_ids"] == reference["source_ids"]
    assert set(problem["source_assets"]) <= {
        asset for sid in problem["source_ids"] for asset in sources[sid]["local_files"]
    }
    for sid in problem["source_ids"]:
        assert sources[sid]["url"] in section, sid
    for key in ("title", "target_treatment", "scope", "scientific_claim"):
        assert problem[key] in section, (pid, key)
    for passage in problem["evidence"]:
        assert passage["source_id"] in problem["source_ids"]
        assert passage["location"] in section and passage["text"] in section.replace(r"\*", "*"), pid
    check_records(pid, problem["records"], section)

    answers = {}
    questions = zip(problem["questions"], reference["questions"], strict=True)
    for i, (question, ref) in enumerate(questions, 1):
        qid = question["question_id"]
        assert qid == ref["question_id"] == f"{pid}-Q{i:02d}"
        assert set(question) == {"question_id", "instruction", "options"}
        text = section.split(f"#### {qid}\n", 1)[1].split("\n###", 1)[0]
        assert question["instruction"] in text, qid
        options = dict(re.findall(r"^- `([^`]+)`: (.+)$", text, re.M))
        assert options == question["options"] and ref["reference_option"] in options, qid
        assert f'**Reference** `{ref["reference_option"]}`. {ref["evidence_rationale"]}' in text, qid
        answers[qid] = ref["reference_option"]

    expected = reference["deterministic_work"]["expected_outcome"]
    result = section.split("### Result\n", 1)[1].split("```json\n", 1)[1].split("```", 1)[0]
    assert loads(result) == expected, pid
    calculated = derive_nonbio(problem, answers)["output"]
    assert calculated == {k: v for k, v in expected.items() if k != "description"}, pid


def validate():
    inputs = read(BASE / "inputs.json")
    reject_reference_fields(inputs)
    problems = inputs["problems"]
    evaluation = read(BASE / "evaluation.json")
    assert [p["problem_id"] for p in problems] == [f"E{i:03d}" for i in range(1, 11)]
    assert len(problems) == evaluation["problem_count"]
    assert sum(len(p["questions"]) for p in problems) == evaluation["question_count"] == 18
    assert evaluation["review"]["reviewer"] == "author" and evaluation["review"]["reviewed_on"]
    sources = check_sources(problems)
    document = (BASE / "CASES.md").read_text()
    for problem, reference in zip(problems, evaluation["problems"], strict=True):
        anchor = problem["problem_id"].lower()
        section = document.split(f'<a id="{anchor}"></a>', 1)[1].split('<a id=', 1)[0]
        check_case(problem, reference, sources, section)
    print("Passed 10 cases and 18 Choices.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true", help=argparse.SUPPRESS)
    parser.parse_args()
    validate()
