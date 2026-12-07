"""Verify the synthetic data and reproduce the dashboard's headline metrics."""

import base64
from collections import Counter
import csv
from datetime import datetime
import json
from pathlib import Path
import re
from statistics import median
import zlib


PROJECT = Path(__file__).resolve().parent


def read_csv(name):
    with (PROJECT / "data" / name).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_embedded_data(datasets):
    model = PROJECT / "DataCenterFieldOperations.SemanticModel" / "model.bim"
    tables = json.loads(model.read_text(encoding="utf-8"))["model"]["tables"]
    for table in tables:
        expression = table["partitions"][0]["source"]["expression"][1]
        payload = re.search(r'Binary.FromText\("([^"]+)"', expression).group(1)
        rows = json.loads(zlib.decompress(base64.b64decode(payload), -15))
        normalized = [["" if entry is None else str(entry) for entry in row] for row in rows]
        require(normalized == [list(row.values()) for row in datasets[table["name"]]],
                f'Embedded data differs from the CSV for {table["name"]}')


def main():
    racks = read_csv("rack-deployments.csv")
    links = read_csv("connectivity-checks.csv")
    tickets = read_csv("break-fix-tickets.csv")
    rack_ids = {r["Rack ID"] for r in racks}
    require(len(rack_ids) == len(racks), "Duplicate rack ID")
    require(len({r["Link ID"] for r in links}) == len(links), "Duplicate link ID")
    require(len({r["Ticket ID"] for r in tickets}) == len(tickets), "Duplicate ticket ID")
    require(all(r["Rack ID"] in rack_ids for r in [*links, *tickets]), "Orphan link or ticket")
    require(Counter(r["Rack ID"] for r in links) == Counter({r: 6 for r in rack_ids}),
            "Each sample rack should have six planned links")

    ready = {r["Rack ID"] for r in racks if r["Deployment Status"] == "Ready for handoff"}
    require(all(r["Current Result"] == "Pass" for r in links if r["Rack ID"] in ready),
            "Ready racks must have passed all link checks")
    require(all(bool(r["Handoff Date"]) == (r["Rack ID"] in ready) and
                (r["Rack ID"] not in ready or r["Rack and Stack"] == r["Cabling"] == "Complete")
                for r in racks), "Rack stages and handoff date must agree with readiness")
    blocked = {r["Rack ID"] for r in racks if r["Deployment Status"] == "Blocked"}
    faults = {r["Rack ID"]: r["Issue"] for r in links if r["Current Result"] == "Fail"}
    unresolved = {(r["Rack ID"], r["Issue Category"]) for r in tickets if r["Status"] != "Resolved"}
    require(blocked == set(faults) and all(pair in unresolved for pair in faults.items()),
            "Every failed link should map to a blocked rack and unresolved ticket")

    hours = []
    for ticket in tickets:
        if ticket["Status"] == "Resolved":
            opened = datetime.fromisoformat(ticket["Opened Date"])
            closed = datetime.fromisoformat(ticket["Closed Date"])
            duration = (closed - opened).total_seconds() / 3600
            require(duration >= 0 and duration == int(ticket["Hours to Resolve"]),
                    f'Resolution duration differs for {ticket["Ticket ID"]}')
            hours.append(duration)
        else:
            require(not (ticket["Closed Date"] or ticket["Hours to Resolve"]),
                    f'Unresolved ticket has close data for {ticket["Ticket ID"]}')

    verify_embedded_data({"Deployments": racks, "Connectivity": links, "Tickets": tickets})
    results = Counter(r["Current Result"] for r in links)
    validated = results["Pass"] + results["Fail"]
    print(f"Racks in scope: {len(racks)}")
    print(f"Ready for handoff: {len(ready)} ({len(ready) / len(racks):.1%})")
    print(f"Blocked racks: {len(blocked)}")
    print(f"Links validated: {validated} of {len(links)}")
    print(f"Validated link pass rate: {results['Pass'] / validated:.1%}")
    print(f"Unresolved tickets: {len(tickets) - len(hours)}")
    print(f"Median resolution: {median(hours):.1f} hours")


if __name__ == "__main__":
    main()
