#!/usr/bin/env python3
"""
Task 02 validator for the SWYNEX digital-controller practice data.

This script checks the 16 supplied CSV records using the Task 01 Boolean
function and separately checks one missing-input and one invalid-input
synthetic example. It is a Python data/reference-model check, not an HDL
simulator. Run from the project root:

    python validation/validate.py
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL = ROOT / "data" / "original" / "practice-data.csv"
RESULTS = ROOT / "results"
WORKING = ROOT / "data" / "working"

REQUIRED_COLUMNS = [
    "case_id", "reset", "enable", "input_a", "input_b", "expected_output"
]
BIT_FIELDS = ["reset", "enable", "input_a", "input_b", "expected_output"]


def parse_binary_field(row, field):
    value = row.get(field)
    if value is None or str(value).strip() == "":
        raise ValueError(f"MISSING_INPUT: {field}")
    value = str(value).strip()
    if value not in ("0", "1"):
        raise ValueError(f"INVALID_INPUT: {field}={value}")
    return int(value)


def evaluate(row):
    """Return the Boolean output for a valid row; reject missing/non-binary data."""
    values = {field: parse_binary_field(row, field) for field in BIT_FIELDS}
    observed = int(
        (values["reset"] == 0)
        and (values["enable"] == 1)
        and (values["input_a"] == 1)
        and (values["input_b"] == 1)
    )
    return observed


def read_input():
    with ORIGINAL.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError(
                f"Unexpected columns. Expected {REQUIRED_COLUMNS}; got {reader.fieldnames}"
            )
        return list(reader)


def write_csv(path, fieldnames, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    WORKING.mkdir(parents=True, exist_ok=True)

    source_rows = read_input()
    truth_rows = []
    all_pass = True

    for row in source_rows:
        observed = evaluate(row)
        expected = int(row["expected_output"])
        result = "PASS" if observed == expected else "FAIL"
        all_pass = all_pass and (result == "PASS")
        truth_rows.append({
            **row,
            "observed_output": observed,
            "result": result,
        })

    truth_fields = REQUIRED_COLUMNS + ["observed_output", "result"]
    write_csv(RESULTS / "truth-table.csv", truth_fields, truth_rows)
    write_csv(WORKING / "practice-data-output.csv", truth_fields, truth_rows)

    # T01 uses supplied normal case T08. S01 and S02 are clearly labelled
    # synthetic data-quality cases; they are not extra hardware input values.
    t08 = next(row for row in source_rows if row["case_id"] == "T08")
    synthetic_cases = [
        {
            "test_id": "T01",
            "test_case": "Normal input (source case T08)",
            "case_id": "T08",
            "row": dict(t08),
            "expected": "1",
        },
        {
            "test_id": "T02",
            "test_case": "Missing or empty input (synthetic S01)",
            "case_id": "S01",
            "row": {
                "case_id": "S01", "reset": "0", "enable": "1",
                "input_a": "", "input_b": "1", "expected_output": "1"
            },
            "expected": "MISSING_INPUT: input_a",
        },
        {
            "test_id": "T03",
            "test_case": "Constraint violation (synthetic S02)",
            "case_id": "S02",
            "row": {
                "case_id": "S02", "reset": "0", "enable": "1",
                "input_a": "2", "input_b": "1", "expected_output": "1"
            },
            "expected": "INVALID_INPUT: input_a=2",
        },
    ]

    validation_rows = []
    log_lines = [
        "SWYNEX VLSI INTERNSHIP - TASK 02 VALIDATION LOG",
        "Logic: Y = (~reset) & enable & input_a & input_b",
        "Check type: Python CSV/reference-model validation",
        "Note: This log is not evidence of HDL simulation.",
        "",
        f"Supplied data rows checked: {len(truth_rows)}",
        f"Supplied data matches: {sum(r['result'] == 'PASS' for r in truth_rows)}/{len(truth_rows)}",
        "",
        "Required validation-template cases:",
    ]

    for case in synthetic_cases:
        try:
            observed = str(evaluate(case["row"]))
        except ValueError as exc:
            observed = str(exc)
        result = "PASS" if observed == case["expected"] else "FAIL"
        validation_rows.append({
            "test_id": case["test_id"],
            "test_case": case["test_case"],
            "expected": case["expected"],
            "observed": observed,
            "pass_fail": result,
            "evidence": (
                "results/truth-table.csv (T08); results/test-log.txt"
                if case["test_id"] == "T01"
                else "results/validation-results.csv; results/test-log.txt"
            ),
        })
        log_lines.append(
            f"{case['test_id']} | {case['case_id']} | expected={case['expected']} "
            f"| observed={observed} | {result}"
        )

    validation_fields = [
        "test_id", "test_case", "expected", "observed", "pass_fail", "evidence"
    ]
    write_csv(RESULTS / "validation-results.csv", validation_fields, validation_rows)
    write_csv(RESULTS / "validation-template-filled.csv", validation_fields, validation_rows)

    model_passes = sum(r["result"] == "PASS" for r in truth_rows)
    template_passes = sum(r["pass_fail"] == "PASS" for r in validation_rows)
    log_lines += [
        "",
        f"Python reference-model result: {model_passes}/{len(truth_rows)} PASS",
        f"Required validation-template result: {template_passes}/{len(validation_rows)} PASS",
        "HDL testbench status: NOT RUN in this environment; run it in Vivado or Icarus Verilog.",
    ]
    (RESULTS / "test-log.txt").write_text("\n".join(log_lines) + "\n", encoding="utf-8")

    print("\n".join(log_lines))
    if not all_pass or template_passes != 3:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
