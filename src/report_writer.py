from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd


REPORT_COLUMNS = [
    "doc_type",
    "source_file",
    "confidence",
    "challan_number",
    "vehicle_number",
    "violation_date",
    "amount",
    "offence_description",
    "payment_status",
    "survey_number",
    "land_area",
    "owner_name",
    "order_date",
    "authority_details",
]


def normalize_rows(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    normalized: list[dict[str, Any]] = []
    for row in rows:
        normalized.append({col: row.get(col, "") for col in REPORT_COLUMNS})
    return normalized


def write_reports(rows: list[dict[str, Any]], output_csv: Path, output_xlsx: Path) -> None:
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    output_xlsx.parent.mkdir(parents=True, exist_ok=True)

    normalized = normalize_rows(rows)
    df = pd.DataFrame(normalized, columns=REPORT_COLUMNS)
    df.to_csv(output_csv, index=False)
    df.to_excel(output_xlsx, index=False)
