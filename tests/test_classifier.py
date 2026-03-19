from src.classifier import classify_document


def test_classifier_detects_echallan() -> None:
    text = "Vehicle offence challan payment pending for violation."
    assert classify_document(text) == "echallan"


def test_classifier_detects_na_permission() -> None:
    text = "NA Permission order date and survey details approved by authority."
    assert classify_document(text) == "na_permission"
