from __future__ import annotations

from pathlib import Path

from src.audit_logger import append_audit_log
from src.classifier import classify_document
from src.config import load_settings
from src.llm_extractor import extract_record_with_enforcement
from src.pdf_reader import extract_text_with_ocr_fallback
from src.report_writer import write_reports

def run_pipeline(
    input_dir: Path,
    output_csv: Path,
    output_xlsx: Path,
    audit_log_path: Path,
) -> None:
    if not input_dir.exists():
        raise FileNotFoundError(f"Input directory not found: {input_dir}")
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    output_xlsx.parent.mkdir(parents=True, exist_ok=True)
    audit_log_path.parent.mkdir(parents=True, exist_ok=True)

    settings = load_settings()
    pdf_files = sorted(input_dir.glob("*.pdf"))
    rows: list[dict] = []

    for pdf_path in pdf_files:
        extracted = extract_text_with_ocr_fallback(
            path=pdf_path,
            min_text_len_for_no_ocr=settings.min_text_len_for_no_ocr,
            cache_dir=settings.ocr_cache_dir,
        )
        doc_type = classify_document(extracted.text)
        result = extract_record_with_enforcement(
            settings=settings,
            doc_type=doc_type,
            source_file=pdf_path.name,
            text=extracted.text,
        )

        append_audit_log(
            audit_path=audit_log_path,
            event={
                "file_name": pdf_path.name,
                "doc_type": doc_type,
                "model": settings.model_name,
                "prompt_version": "v1",
                "text_source": extracted.source,
                "used_ocr": extracted.used_ocr,
                "raw_response": result.raw_response,
                "parsed_json": result.parsed_record,
                "validation_status": result.validation_status,
                "error_details": result.error_details,
            },
        )

        if result.parsed_record is not None:
            rows.append(result.parsed_record.model_dump(mode="json"))

    write_reports(rows=rows, output_csv=output_csv, output_xlsx=output_xlsx)
