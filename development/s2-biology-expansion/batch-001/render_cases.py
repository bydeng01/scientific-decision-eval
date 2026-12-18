"""Generate the biological case descriptions from the released data."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def read(name):
    return json.loads((BASE / name).read_text())


def block(value):
    return "```json\n" + json.dumps(value, indent=2) + "\n```"


def render_cases():
    cases = read("inputs.json")["problems"]
    evaluation = read("evaluation.json")
    sources = {s["source_id"]: s for s in read("sources.json")["source_records"]}
    first = cases[0]["questions"][0]
    common = {key: first["options"][key] for key in ("other", "not_stated", "conflicting")}
    lines = [
        "# Biological cases",
        "The cases use evidence adapted from the [cited studies](sources.json) and claims written for this benchmark.",
        f"The author reviewed all eight Choices and reference answers on {evaluation['review']['reviewed_on']}.",
        "\n".join(f"- [{p['problem_id']} — {p['title']}](#{p['problem_id'].lower()})" for p in cases),
        "Each question asks for one answer. Code computes the counts and claim labels. "
        "The [full instructions](inputs.json) give priority to `conflicting` when the evidence contradicts itself. "
        "All eight questions include these options.",
        "\n".join(f"- `{key}` — {text}" for key, text in common.items()),
    ]
    for case, reference in zip(cases, evaluation["problems"], strict=True):
        pid = case["problem_id"]
        lines.extend([
            f'<a id="{pid.lower()}"></a>',
            f"## {pid} — {case['title']}",
            f"**Target treatment** {case['target_treatment']}",
            f"**Scope** {case['scope']}",
            "### Evidence",
        ])
        for sid in case["source_ids"]:
            source = sources[sid]
            lines.append(f"[{source['citation']}]({source['url']}) {source['version']}")
        for passage in case["evidence"]:
            lines.extend([f"**{passage['location']}**", passage["text"]])
        lines.extend(["### Claim", case["scientific_claim"], "### Records", block(case["records"]), "### Choices"])
        for question in case["questions"]:
            prompt = question["instruction"].partition(" Select exactly one option")[0]
            options = "\n".join(f"- `{key}` — {text}" for key, text in question["options"].items()
                                if common.get(key) != text)
            lines.extend([f"#### {question['question_id']}", prompt, options])
        lines.append("### Reference answers")
        for answer in reference["questions"]:
            lines.extend([
                f"**{answer['question_id']}** — `{answer['reference_option']}`",
                f"{answer['rationale']} {answer['downstream_role']}",
            ])
        lines.extend([
            "### Expected output", reference["deterministic_work"], block(reference["expected_code_output"]),
            "### Limits", reference["inference_boundary"],
        ])
    return "\n\n".join(lines) + "\n"


if __name__ == "__main__":
    (BASE / "CASES.md").write_text(render_cases())
