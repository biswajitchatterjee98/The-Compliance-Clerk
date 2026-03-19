from src.report_writer import REPORT_COLUMNS, normalize_rows


def test_normalize_rows_adds_missing_columns() -> None:
    rows = [{"doc_type": "echallan", "source_file": "a.pdf", "challan_number": "C1"}]
    normalized = normalize_rows(rows)
    row = normalized[0]
    assert set(row.keys()) == set(REPORT_COLUMNS)
    assert row["challan_number"] == "C1"
    assert row["owner_name"] == ""
