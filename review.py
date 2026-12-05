"""Compare two recorded MT5 backtest configurations."""

import argparse
import json
import sys
from pathlib import Path

FIELDS = (
    "symbol",
    "start_date",
    "end_date",
    "ea_build",
    "settings_id",
    "tick_model",
)


def load_run(path: Path) -> dict[str, str]:
    record = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(record, dict):
        raise ValueError(f"{path}: expected a JSON object")
    for field in FIELDS:
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{path}: {field} must be a non-empty string")
    return record


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    args = parser.parse_args()
    try:
        baseline = load_run(args.baseline)
        candidate = load_run(args.candidate)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2

    differences = [field for field in FIELDS if baseline[field] != candidate[field]]
    for field in differences:
        print(f"DIFFERENT {field}: {baseline[field]!r} -> {candidate[field]!r}")
    if not differences:
        print("All recorded comparison fields match.")
    return int(bool(differences))


if __name__ == "__main__":
    sys.exit(main())
