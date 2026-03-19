from decimal import Decimal

import pytest

from src.schemas import validate_record


def test_validate_echallan_record() -> None:
    payload = {
        "doc_type": "echallan",
        "source_file": "sample.pdf",
        "confidence": 0.91,
        "challan_number": "CH123",
        "vehicle_number": "MH12AB1234",
        "violation_date": "2025-08-12",
        "amount": "500.00",
        "offence_description": "No Parking",
        "payment_status": "Paid",
    }
    record = validate_record(payload)
    assert record.doc_type == "echallan"
    assert record.amount == Decimal("500.00")


def test_validate_na_record() -> None:
    payload = {
        "doc_type": "na_permission",
        "source_file": "na.pdf",
        "confidence": 0.88,
        "survey_number": "45/2",
        "land_area": "1.25 acres",
        "owner_name": "Ravi Kumar",
        "order_date": "2024-12-01",
        "authority_details": "District Collector Office",
    }
    record = validate_record(payload)
    assert record.doc_type == "na_permission"
    assert record.owner_name == "Ravi Kumar"


def test_validate_record_rejects_unknown_fields() -> None:
    payload = {
        "doc_type": "echallan",
        "source_file": "sample.pdf",
        "confidence": 0.91,
        "challan_number": "CH123",
        "fields": {"vehicle_number": "MH12AB1234"},
    }
    with pytest.raises(Exception):
        validate_record(payload)
