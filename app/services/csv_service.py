from __future__ import annotations

import csv
from pathlib import Path
from typing import Dict, List


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
LEADS_FILE = DATA_DIR / "leads.csv"
PERFORMANCE_FILE = DATA_DIR / "performance.csv"

LEAD_HEADERS = ["lead_name", "phone", "email", "source", "interest_level", "notes"]
PERFORMANCE_HEADERS = [
    "campaign_name",
    "platform",
    "impressions",
    "clicks",
    "leads",
    "spend",
    "sales_or_admissions",
]


def ensure_csv_file(path: Path, headers: List[str]) -> None:
    """Create the CSV file with headers if it does not exist yet."""

    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("w", newline="", encoding="utf-8") as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=headers)
            writer.writeheader()


def append_row(path: Path, headers: List[str], row: Dict[str, object]) -> None:
    """Append one row to a CSV file, creating the file first if needed."""

    ensure_csv_file(path, headers)
    with path.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=headers)
        writer.writerow(row)


def read_rows(path: Path, headers: List[str]) -> List[Dict[str, str]]:
    """Read all rows from a CSV file as dictionaries."""

    ensure_csv_file(path, headers)
    with path.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        return list(reader)


def save_lead(row: Dict[str, object]) -> None:
    append_row(LEADS_FILE, LEAD_HEADERS, row)


def get_leads() -> List[Dict[str, str]]:
    return read_rows(LEADS_FILE, LEAD_HEADERS)


def save_performance(row: Dict[str, object]) -> None:
    append_row(PERFORMANCE_FILE, PERFORMANCE_HEADERS, row)


def get_performance_rows() -> List[Dict[str, str]]:
    return read_rows(PERFORMANCE_FILE, PERFORMANCE_HEADERS)


def initialize_data_files() -> None:
    """Ensure all expected data files exist."""

    ensure_csv_file(LEADS_FILE, LEAD_HEADERS)
    ensure_csv_file(PERFORMANCE_FILE, PERFORMANCE_HEADERS)
