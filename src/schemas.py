from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Literal, Union

from pydantic import BaseModel, ConfigDict, Field


DocType = Literal["echallan", "na_permission"]


class BaseRecord(BaseModel):
    model_config = ConfigDict(extra="forbid")
    source_file: str
    confidence: float = Field(ge=0.0, le=1.0, default=0.8)
    doc_type: DocType


class EChallanRecord(BaseRecord):
    doc_type: Literal["echallan"] = "echallan"
    challan_number: str | None = None
    vehicle_number: str | None = None
    violation_date: date | None = None
    amount: Decimal | None = None
    offence_description: str | None = None
    payment_status: str | None = None


class NAPermissionRecord(BaseRecord):
    doc_type: Literal["na_permission"] = "na_permission"
    survey_number: str | None = None
    land_area: str | None = None
    owner_name: str | None = None
    order_date: date | None = None
    authority_details: str | None = None


UnifiedRecord = Union[EChallanRecord, NAPermissionRecord]


def validate_record(payload: dict) -> UnifiedRecord:
    doc_type = payload.get("doc_type")
    if doc_type == "echallan":
        return EChallanRecord.model_validate(payload)
    if doc_type == "na_permission":
        return NAPermissionRecord.model_validate(payload)
    raise ValueError(f"Unsupported doc_type: {doc_type!r}")
