"""Run the validation cases and fill in validation-template.csv.

Reads  templates/validation-template.csv   (header and T01-T03 names)
       data/original/practice-data.csv      (for the regression check)
Writes validation/validation-results.csv    (expected, observed, evidence)
       validation/evidence/validation-run.log

Run from the repository root:  python3 src/run_validation.py
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spec_model import evaluate  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "templates" / "validation-template.csv"
PRACTICE = ROOT / "data" / "original" / "practice-data.csv"
RESULTS = ROOT / "validation" / "validation-results.csv"
LOG = ROOT / "validation" / "evidence" / "validation-run.log"


def fmt(row):
    return "reset=%s enable=%s input_a=%s input_b=%s" % (
        row["reset"], row["enable"], row["input_a"], row["input_b"])


def describe(result):
    if result["status"] == "OK":
        return "status=OK output=%s" % result["output"]
    return "status=INVALID reason=%s" % result["reason"]


def main():
    with TEMPLATE.open(newline="") as handle:
        template = list(csv.DictReader(handle))
    names = {r["test_id"]: r["test_case"] for r in template}

    # Records exactly as they would arrive from a source file.
    t01 = {"reset": "0", "enable": "1", "input_a": "1", "input_b": "1"}
    t02 = {"reset": "0", "enable": "1", "input_a": "1", "input_b": ""}
    t03 = {"reset": "0", "enable": "1", "input_a": "2", "input_b": "1"}
    t04 = {"reset": "1", "enable": "1", "input_a": "1", "input_b": "1"}

    with PRACTICE.open(newline="") as handle:
        practice = list(csv.DictReader(handle))
    bad = [r["case_id"] for r in practice
           if str(evaluate(r)["output"]) != r["expected_output"]]
    matched = len(practice) - len(bad)

    cases = [
        ("T01", names["T01"], t01, "status=OK output=1",
         "practice-data.csv row T08 lists expected_output=1"),
        ("T02", names["T02"], t02,
         "status=INVALID reason=MISSING_INPUT:input_b",
         "blank input_b was not replaced by a default value"),
        ("T03", names["T03"], t03,
         "status=INVALID reason=OUT_OF_RANGE:input_a=2",
         "input_a=2 is outside the documented 0 or 1 range"),
        ("T04", "Reset priority", t04, "status=OK output=0",
         "practice-data.csv row T16 lists expected_output=0"),
    ]

    lines, out_rows, failures = [], [], 0
    for test_id, label, rec, expected, note in cases:
        observed = describe(evaluate(rec))
        ok = observed == expected
        failures += 0 if ok else 1
        evidence = "src/run_validation.py ran model on [%s] -> %s; %s" % (
            fmt(rec) if rec["input_b"] != "" else
            fmt(rec).replace("input_b=", "input_b=<empty>"), observed, note)
        out_rows.append({"test_id": test_id, "test_case": label,
                         "expected": expected, "observed": observed,
                         "pass_fail": "PASS" if ok else "FAIL",
                         "evidence": evidence})
        lines.append("%s | %-24s | %s | expected: %s | observed: %s | %s" % (
            test_id, label, fmt(rec), expected, observed,
            "PASS" if ok else "FAIL"))

    expected = "16 of 16 rows match"
    observed = "%d of %d rows match" % (matched, len(practice))
    ok = observed == expected
    failures += 0 if ok else 1
    out_rows.append({
        "test_id": "T05", "test_case": "Full regression on practice-data.csv",
        "expected": expected, "observed": observed,
        "pass_fail": "PASS" if ok else "FAIL",
        "evidence": "model output compared with expected_output for every "
                    "record; mismatching case_ids: %s" % (bad or "none")})
    lines.append("T05 | %-24s | all 16 records | expected: %s | observed: %s "
                 "| %s" % ("Full regression", expected, observed,
                           "PASS" if ok else "FAIL"))

    fields = ["test_id", "test_case", "expected", "observed", "pass_fail",
              "evidence"]
    with RESULTS.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(out_rows)

    summary = "SUMMARY: %d of %d validation cases passed" % (
        len(out_rows) - failures, len(out_rows))
    lines.append(summary)
    LOG.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
