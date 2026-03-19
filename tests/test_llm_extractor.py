from src.llm_extractor import _normalize_confidence


def test_normalize_confidence_applies_fallback_for_zero() -> None:
    payload = {
        "doc_type": "echallan",
        "source_file": "x.pdf",
        "confidence": 0.0,
        "challan_number": "CH1",
        "vehicle_number": "MH12AA0001",
        "violation_date": "2026-03-01",
        "amount": 500,
        "offence_description": "No Parking",
        "payment_status": "Paid",
    }
    out = _normalize_confidence(payload, doc_type="echallan")
    assert out["confidence"] > 0


def test_normalize_confidence_keeps_positive_value() -> None:
    payload = {
        "doc_type": "na_permission",
        "source_file": "na.pdf",
        "confidence": 0.77,
        "survey_number": "1/2",
    }
    out = _normalize_confidence(payload, doc_type="na_permission")
    assert out["confidence"] == 0.77
