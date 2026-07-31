#!/usr/bin/env python3
"""Append Garmin Connect activity exports to the Training log in my-health-profile.md.

Usage:
    python scripts/add_activities.py export.csv
    python scripts/add_activities.py export.csv --profile path/to/my-health-profile.md
    python scripts/add_activities.py export.csv --dry-run

Getting the CSV export from Garmin Connect:
    1. Sign in at https://connect.garmin.com.
    2. Left nav -> Activities -> All Activities.
    3. Optional: use the filter panel to narrow by date range or activity
       type if you only want a subset.
    4. Scroll down the list until every activity you want to include has
       loaded. Garmin loads the list in batches as you scroll, and the
       export only grabs rows that have already loaded on the page.
    5. Click "Export CSV" (small button/icon above the activity list).
       This downloads a file, usually named Activities.csv, to your
       Downloads folder.
    6. Point this script at that file.
"""

import argparse
import csv
import re
import sys
from datetime import datetime
from pathlib import Path

LOG_HEADER = "## Training log (append newest at top)"

DATE_FORMATS = [
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %I:%M %p",
    "%Y-%m-%d %I:%M:%S %p",
    "%Y-%m-%d",
    "%m/%d/%Y %H:%M:%S",
    "%m/%d/%Y %I:%M %p",
    "%m/%d/%Y %I:%M:%S %p",
    "%m/%d/%Y",
]

# Candidate CSV header names (normalized: lowercased, letters/digits only)
# mapped to the field we care about. Garmin's export headers have shifted
# over the years, so match loosely rather than pinning to one exact set.
COLUMN_CANDIDATES = {
    "date": ["date"],
    "activity_type": ["activitytype", "type"],
    "title": ["title"],
    "distance": ["distance"],
    "time": ["time", "movingtime", "elapsedtime"],
    "avg_hr": ["avghr"],
    "max_hr": ["maxhr"],
    "calories": ["calories"],
}

EMPTY_VALUES = {"", "--", "-", "n/a", "na"}


def normalize(header):
    return re.sub(r"[^a-z0-9]", "", header.lower())


def build_column_map(fieldnames):
    normalized = {normalize(h): h for h in fieldnames}
    column_map = {}
    for field, candidates in COLUMN_CANDIDATES.items():
        for candidate in candidates:
            if candidate in normalized:
                column_map[field] = normalized[candidate]
                break
    return column_map


def is_empty(value):
    return value is None or value.strip().lower() in EMPTY_VALUES


def parse_date(raw):
    raw = raw.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(raw, fmt).date()
        except ValueError:
            continue
    return None


def format_entry(date, row, column_map):
    parts = []

    activity = None
    if "title" in column_map and not is_empty(row.get(column_map["title"])):
        activity = row[column_map["title"]].strip()
    elif "activity_type" in column_map and not is_empty(row.get(column_map["activity_type"])):
        activity = row[column_map["activity_type"]].strip()
    else:
        activity = "Activity"
    parts.append(activity)

    has_distance = "distance" in column_map and not is_empty(row.get(column_map["distance"]))
    has_time = "time" in column_map and not is_empty(row.get(column_map["time"]))
    if has_distance and has_time:
        parts.append(
            f"{row[column_map['distance']].strip()} mi in {row[column_map['time']].strip()}"
        )
    elif has_distance:
        parts.append(f"{row[column_map['distance']].strip()} mi")
    elif has_time:
        parts.append(row[column_map["time"]].strip())

    hr_bits = []
    if "avg_hr" in column_map and not is_empty(row.get(column_map["avg_hr"])):
        hr_bits.append(f"avg HR {row[column_map['avg_hr']].strip()}")
    if "max_hr" in column_map and not is_empty(row.get(column_map["max_hr"])):
        hr_bits.append(f"max HR {row[column_map['max_hr']].strip()}")
    if hr_bits:
        parts.append(", ".join(hr_bits))

    if "calories" in column_map and not is_empty(row.get(column_map["calories"])):
        parts.append(f"{row[column_map['calories']].strip()} cal")

    summary = ", ".join(parts)
    return f"- {date.isoformat()} — {summary}. Felt: "


def existing_dates(lines, start_idx):
    dates = set()
    date_re = re.compile(r"^- (\d{4}-\d{2}-\d{2}) —")
    for line in lines[start_idx:]:
        if line.startswith("## "):
            break
        m = date_re.match(line.strip())
        if m:
            dates.add(m.group(1))
    return dates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path, help="Path to the Garmin Connect CSV export")
    parser.add_argument(
        "--profile",
        type=Path,
        default=Path("my-health-profile.md"),
        help="Path to my-health-profile.md (default: ./my-health-profile.md)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print what would be added without writing the file",
    )
    args = parser.parse_args()

    if not args.csv_path.exists():
        sys.exit(f"CSV not found: {args.csv_path}")
    if not args.profile.exists():
        sys.exit(f"Profile not found: {args.profile}")

    with args.csv_path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            sys.exit("CSV has no header row.")
        column_map = build_column_map(reader.fieldnames)
        if "date" not in column_map:
            sys.exit(
                "Couldn't find a Date column in the CSV. "
                f"Headers found: {reader.fieldnames}"
            )
        rows = list(reader)

    profile_lines = args.profile.read_text(encoding="utf-8").splitlines()
    try:
        header_idx = next(
            i for i, line in enumerate(profile_lines) if line.strip() == LOG_HEADER
        )
    except StopIteration:
        sys.exit(f"Couldn't find '{LOG_HEADER}' in {args.profile}")

    insert_at = header_idx + 1
    already_logged = existing_dates(profile_lines, insert_at)

    parsed = []
    skipped_dates = 0
    skipped_unparseable = 0
    for row in rows:
        raw_date = row.get(column_map["date"], "")
        date = parse_date(raw_date)
        if date is None:
            skipped_unparseable += 1
            continue
        if date.isoformat() in already_logged:
            skipped_dates += 1
            continue
        parsed.append((date, row))

    if not parsed:
        print(
            f"No new activities to add. "
            f"({skipped_dates} already logged, {skipped_unparseable} had unparseable dates)"
        )
        return

    # Newest first among the new entries, matching "append newest at top".
    parsed.sort(key=lambda item: item[0], reverse=True)
    new_lines = [format_entry(date, row, column_map) for date, row in parsed]

    print(f"Adding {len(new_lines)} new activity(ies):")
    for line in new_lines:
        print(f"  {line}")
    if skipped_dates:
        print(f"Skipped {skipped_dates} row(s) already logged.")
    if skipped_unparseable:
        print(f"Skipped {skipped_unparseable} row(s) with an unparseable date.")

    if args.dry_run:
        print("\nDry run — file not modified.")
        return

    updated = profile_lines[:insert_at] + new_lines + profile_lines[insert_at:]
    args.profile.write_text("\n".join(updated) + "\n", encoding="utf-8")
    print(f"\nUpdated {args.profile}")


if __name__ == "__main__":
    main()
