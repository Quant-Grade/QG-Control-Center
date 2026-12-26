"""Quant-Grade / Control Center | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(source, scan_complete, readable, alive, sealed, age):
    if age < 0:
        raise ValueError("invalid observation age")
    checks = [
        ("Source", source, source == "live"),
        ("Directory scan", "Readable" if readable else "Unknown", readable and scan_complete),
        ("Process", "Running" if alive else "Stopped", alive),
        ("Last observation", f"{age} seconds ago", age <= 30),
        ("Saved result", "Sealed" if sealed else "Open record", sealed),
    ]
    if source != "live":
        return "Rehearsal", checks
    if not scan_complete or not readable:
        return "Unknown", checks
    if sealed:
        return "Sealed result", checks
    if age > 30:
        return "Refresh required", checks
    return ("Working" if alive else "Worker gone"), checks


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
