from __future__ import annotations

from src.schemas import DocType


def classify_document(text: str) -> DocType:
    lower = text.lower()
    echallan_markers = ("challan", "vehicle", "offence", "violation", "payment")
    na_markers = ("survey", "non-agricultural", "na permission", "order date", "authority")

    echallan_score = sum(1 for token in echallan_markers if token in lower)
    na_score = sum(1 for token in na_markers if token in lower)

    if echallan_score >= na_score:
        return "echallan"
    return "na_permission"
