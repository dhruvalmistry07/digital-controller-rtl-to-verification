"""Build the working truth table from the untouched original input.

Reads  data/original/practice-data.csv   (never modified)
Writes data/working/truth_table.csv      (original columns + model columns)
       data/working/truth_table.md       (same table as Markdown)

Run from the repository root:  python3 src/build_truth_table.py
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from spec_model import INPUT_FIELDS, evaluate, minterm_index  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "original" / "practice-data.csv"
OUT_CSV = ROOT / "data" / "working" / "truth_table.csv"
OUT_MD = ROOT / "data" / "working" / "truth_table.md"

EXPECTED_HEADER = ["case_id", "reset", "enable", "input_a", "input_b",
                   "expected_output"]


def main():
    with SRC.open(newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != EXPECTED_HEADER:
            sys.exit("Unexpected header: %s" % reader.fieldnames)
        rows = list(reader)

    if len(rows) != 16:
        sys.exit("Expected 16 records, found %d" % len(rows))

    out_rows, mismatches, minterms = [], 0, []
    seen = set()
    for row in rows:
        result = evaluate(row)
        idx = minterm_index(row)
        seen.add(idx)
        model = result["output"]
        match = "YES" if str(model) == row["expected_output"] else "NO"
        if match == "NO":
            mismatches += 1
        if row["expected_output"] == "1":
            minterms.append(idx)
        out_rows.append({
            "case_id": row["case_id"],
            "row_index": idx,
            "reset": row["reset"],
            "enable": row["enable"],
            "input_a": row["input_a"],
            "input_b": row["input_b"],
            "expected_output": row["expected_output"],
            "model_output": model,
            "match": match,
        })

    if seen != set(range(16)):
        sys.exit("Input does not cover all 16 input combinations")

    fields = ["case_id", "row_index", "reset", "enable", "input_a",
              "input_b", "expected_output", "model_output", "match"]
    with OUT_CSV.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(out_rows)

    with OUT_MD.open("w") as handle:
        handle.write("| " + " | ".join(fields) + " |\n")
        handle.write("|" + "|".join(["---"] * len(fields)) + "|\n")
        for r in out_rows:
            handle.write("| " + " | ".join(str(r[f]) for f in fields) + " |\n")

    print("records read          : %d" % len(rows))
    print("all 16 combinations   : covered exactly once")
    print("model vs expected     : %d mismatches" % mismatches)
    print("minterms (output = 1) : m(%s)" % ", ".join(map(str, minterms)))
    print("written               : %s" % OUT_CSV.relative_to(ROOT))
    print("written               : %s" % OUT_MD.relative_to(ROOT))
    sys.exit(1 if mismatches else 0)


if __name__ == "__main__":
    main()
