"""Checks 2026.csv. Run it with: python3 check.py"""
import csv
import sys
from datetime import date
from pathlib import Path

FILE = "2026.csv"
COLUMNS = ["organisation", "country", "category", "affected", "status", "from", "until", "reason", "mentions_ai", "source", "link", "screenshot"]
ALLOWED = {
    "category": ["Company", "Education", "Finance", "Government", "Health", "Local government", "Nonprofit", "Research"],
    "status": ["Offline", "Partly offline", "Restricted"],
    "mentions_ai": ["yes", "no"],
    "source": ["notice", "news"],
}
MAY_BE_EMPTY = ["from", "until", "screenshot"]


def day(text):
    try:
        return date.fromisoformat(text)
    except ValueError:
        return None


def problems(row):
    if None in row or None in row.values():
        yield "wrong number of columns. Put text that contains a comma in double quotes"
        return
    for column, value in row.items():
        if value != value.strip():
            yield f"{column} starts or ends with a space"
        if not value and column not in MAY_BE_EMPTY:
            yield f"{column} is empty"
    for column, values in ALLOWED.items():
        if row[column] not in values:
            yield f"{column} must be one of: {', '.join(values)}"
    if not row["link"].startswith("https://"):
        yield "link must start with https://"
    if row["screenshot"] and not Path("screenshots", row["screenshot"]).is_file():
        yield "screenshot is not a file in the screenshots folder"
    start, end = day(row["from"]), day(row["until"])
    if row["from"] and not start:
        yield "from must be a date like 2026-12-24, or empty"
    if row["until"][:1].isdigit() and not end:
        yield "until must be a date like 2027-01-04, a word like January, or empty"
    if start and end and end < start:
        yield "until is before from"


def main():
    errors, seen = [], {}
    with open(FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, strict=True)
        if reader.fieldnames != COLUMNS:
            sys.exit(f"The first line of {FILE} must be: {','.join(COLUMNS)}")
        for row in reader:
            line = reader.line_num
            errors += [f"Line {line}: {problem}" for problem in problems(row)]
            key = ((row["organisation"] or "").casefold(), row["country"])
            if key in seen:
                errors.append(f"Line {line}: {row['organisation']} is already on line {seen[key]}")
            seen[key] = line
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(seen)} organisations, all fine")


main()
