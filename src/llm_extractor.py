from __future__ import annotations

import json
from dataclasses import dataclass

from openai import OpenAI
from pydantic import ValidationError
from tenacity import retry, stop_after_attempt, wait_exponential

from src.config import Settings
from src.schemas import DocType, UnifiedRecord, validate_record


@dataclass
class ExtractionResult:
    parsed_record: UnifiedRecord | None
    raw_response: str
    validation_status: str
    error_details: str | None = None


def build_extraction_prompt(doc_type: DocType, source_file: str, text: str) -> str:
    if doc_type == "echallan":
        fields = "challan_number, vehicle_number, violation_date, amount, offence_description, payment_status"
    else:
        fields = "survey_number, land_area, owner_name, order_date, authority_details"
    return (
        "Extract structured data from the provided document text.\n"
        "Return JSON only with no prose.\n"
        f"Required: doc_type, source_file, confidence and fields: {fields}.\n"
        "Use ISO date format YYYY-MM-DD when date is available.\n"
        f"doc_type must be '{doc_type}' and source_file must be '{source_file}'.\n\n"
        f"Document text:\n{text}"
    )


def build_repair_prompt(previous_response: str, errors: str, doc_type: DocType, source_file: str) -> str:
    return (
        "Your previous output did not satisfy schema validation.\n"
        "Return corrected JSON only.\n"
        f"doc_type must be '{doc_type}', source_file must be '{source_file}'.\n"
        f"Validation errors: {errors}\n"
        f"Previous response:\n{previous_response}"
    )


@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
def _call_llm(client: OpenAI, model: str, prompt: str) -> str:
    response = client.chat.completions.create(
        model=model,
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": "You are a strict information extraction engine.",
            },
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content or "{}"


def extract_record_with_enforcement(
    settings: Settings,
    doc_type: DocType,
    source_file: str,
    text: str,
) -> ExtractionResult:
    client = OpenAI(api_key=settings.openai_api_key)
    trimmed_text = text[: settings.llm_max_chars]

    prompt = build_extraction_prompt(doc_type=doc_type, source_file=source_file, text=trimmed_text)
    raw = _call_llm(client=client, model=settings.model_name, prompt=prompt)
    parse_err = None

    for _ in range(settings.max_retries + 1):
        try:
            payload = json.loads(raw)
            record = validate_record(payload)
            return ExtractionResult(parsed_record=record, raw_response=raw, validation_status="valid")
        except (json.JSONDecodeError, ValidationError, ValueError) as exc:
            parse_err = str(exc)
            repair_prompt = build_repair_prompt(
                previous_response=raw,
                errors=parse_err,
                doc_type=doc_type,
                source_file=source_file,
            )
            raw = _call_llm(client=client, model=settings.model_name, prompt=repair_prompt)

    return ExtractionResult(
        parsed_record=None,
        raw_response=raw,
        validation_status="invalid",
        error_details=parse_err,
    )
