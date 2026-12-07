"""Validate the synthetic rack records and reproduce the headline metrics."""

import csv
from datetime import date
import json
from pathlib import Path
from statistics import mean


PROJECT = Path(__file__).resolve().parent


def read_csv(filename):
    with (PROJECT / "data" / filename).open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_model(inspections, cases):
    model_path = PROJECT / "RackAcceptanceQuality.SemanticModel" / "model.bim"
    model = json.loads(model_path.read_text(encoding="utf-8"))
    for table, records in zip(model["model"]["tables"], [inspections, cases], strict=True):
        expression = table["partitions"][0]["source"]["expression"]
        rows = [
            json.loads("[" + line.strip().rstrip(",")[1:-1] + "]")
            for line in expression[1:-1]
        ]
        normalized = [
            ["" if value is None else str(value) for value in row] for row in rows
        ]
        require(
            normalized == [list(record.values()) for record in records],
            f'Embedded rows do not match the CSV for {table["name"]}',
        )


def main():
    inspections = read_csv("inspections.csv")
    cases = read_csv("qrqc-cases.csv")
    racks = {row["Rack ID"]: row for row in inspections}
    failed = {row["Rack ID"] for row in inspections if row["First Pass"] == "Fail"}
    require(len(racks) == len(inspections), "Duplicate rack ID")
    require(all(row["First Pass"] in {"Pass", "Fail"} for row in inspections), "Invalid first-pass status")
    require(len({row["Case ID"] for row in cases}) == len(cases), "Duplicate case ID")
    require({row["Rack ID"] for row in cases} == failed and len(cases) == len(failed),
            "Each failed rack must match exactly one QRQC case")

    closure_days = []
    for case in cases:
        rack = racks[case["Rack ID"]]
        shared_fields = ("Week Starting", "Build Line", "Shift", "Failure Stage", "Primary Defect")
        require(all(case[field] == rack[field] for field in shared_fields), f'Case attributes mismatch for {case["Case ID"]}')
        require(case["Opened Date"] == rack["Inspection Date"], f'Opening date mismatch for {case["Case ID"]}')
        if case["Status"] == "Closed":
            duration = (date.fromisoformat(case["Closed Date"]) - date.fromisoformat(case["Opened Date"])).days
            require(duration >= 0 and duration == int(case["Days to Close"]), f'Invalid duration for {case["Case ID"]}')
            closure_days.append(duration)
        else:
            require(case["Status"] == "Open" and not (case["Closed Date"] or case["Days to Close"]),
                    f'Invalid open case {case["Case ID"]}')

    verify_model(inspections, cases)
    print(f"Racks tested: {len(inspections)}")
    print(f"First-pass failures: {len(failed)}")
    print(f"First-pass yield: {1 - len(failed) / len(inspections):.1%}")
    print(f"Open QRQC cases: {len(cases) - len(closure_days)}")
    print(f"Closed QRQC cases: {len(closure_days)}")
    print(f"Average days to close: {mean(closure_days):.1f}")


if __name__ == "__main__":
    main()
