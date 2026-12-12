import csv
import re

# Matches either "2026-10-12 10:15:12" or "2026-10-12T10:15:12" followed by LEVEL, service, and message
LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>INFO|WARNING|ERROR)\s+"
    r"(?P<service>\S+)\s+"
    r"(?P<message>.+)$"
)

def parse_log(filepath):
    entries = []
    malformed_count = 0

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if not stripped:
                continue

            match = LOG_PATTERN.match(stripped)
            if not match:
                malformed_count += 1
                continue

            entries.append(match.groupdict())

    return entries, malformed_count

def parse_billing(filepath):
    rows = []
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    return rows