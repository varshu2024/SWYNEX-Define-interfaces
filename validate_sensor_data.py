#!/usr/bin/env python3
"""Standard-library validator for the simulated sensor monitor interface."""
import csv
import io
import math
from datetime import datetime

FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSORS = {"voltage", "current", "temperature"}
STATUSES = {"open", "pending", "closed"}

def validate_rows(rows):
    if not rows:
        raise ValueError("input contains no records")
    seen = set()
    for line, row in enumerate(rows, start=2):
        missing = [f for f in FIELDS if f not in row or row[f] is None or str(row[f]).strip() == ""]
        if missing:
            raise ValueError(f"row {line}: missing required field(s): {', '.join(missing)}")
        sid = str(row["sample_id"]).strip()
        if sid in seen:
            raise ValueError(f"row {line}: duplicate sample_id {sid}")
        seen.add(sid)
        try:
            # Accept ISO 8601 Z and offset-aware/naive ISO timestamps.
            datetime.fromisoformat(str(row["timestamp"]).replace("Z", "+00:00"))
        except ValueError:
            raise ValueError(f"row {line}: timestamp is not valid ISO 8601")
        if row["sensor"] not in SENSORS:
            raise ValueError(f"row {line}: unsupported sensor {row['sensor']!r}")
        if row["status"] not in STATUSES:
            raise ValueError(f"row {line}: unsupported status {row['status']!r}")
        for field in ("value", "threshold"):
            try:
                number = float(row[field])
            except (TypeError, ValueError):
                raise ValueError(f"row {line}: {field} must be numeric")
            if not math.isfinite(number):
                raise ValueError(f"row {line}: {field} must be finite")
    return f"ACCEPT: {len(rows)} record(s) satisfy the interface contract"

def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"header must be exactly: {','.join(FIELDS)}")
        return list(reader)

def run_tests():
    print("T01 normal input")
    print(validate_rows(read_csv("sensor_readings_working.csv")))
    print("T02 empty input")
    try:
        validate_rows([])
    except ValueError as exc:
        print("REJECT as expected:", exc)
    print("T03 constraint violation (synthetic unsupported sensor)")
    bad = [{
        "sample_id": "SYNTH-INVALID-01", "timestamp": "2026-01-01T08:00:00Z",
        "sensor": "humidity", "value": "45", "threshold": "60", "status": "open"
    }]
    try:
        validate_rows(bad)
    except ValueError as exc:
        print("REJECT as expected:", exc)

if __name__ == "__main__":
    run_tests()
