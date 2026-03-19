# The Compliance Clerk

Python CLI tool for extracting structured data from heterogeneous compliance PDFs.

## Supported document types

- eChallan
- NA (Non-Agricultural) Permission PDFs

## Extracted fields

- eChallan: challan_number, vehicle_number, violation_date, amount, offence_description, payment_status
- NA Permission: survey_number, land_area, owner_name, order_date, authority_details

## Features

- PDF direct text extraction with OCR fallback
- OCR cache by file hash for reduced repeated cost
- LLM extraction with schema validation and repair retries
- Append-only JSONL audit trail for every LLM interaction
- Consolidated CSV and XLSX report output

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:
   - `pip install -e .[dev]`
3. Set required environment variable:
   - `export OPENAI_API_KEY=your_key`
4. Optional configuration:
   - `export OPENAI_MODEL=gpt-4o-mini`
   - `export MAX_RETRIES=2`
   - `export MIN_TEXT_LEN_FOR_NO_OCR=180`
   - `export LLM_MAX_CHARS=12000`
   - `export OCR_CACHE_DIR=.cache/ocr`

## Run

```bash
python -m src.cli \
  --input ./sample_pdfs \
  --output ./outputs/report.xlsx \
  --audit ./logs/llm_audit.jsonl
```

This generates:
- `outputs/report.xlsx`
- `outputs/report.csv`
- `logs/llm_audit.jsonl`

## Audit log format

Each JSONL row contains timestamp and extraction metadata including:
- `file_name`
- `doc_type`
- `model`
- `prompt_version`
- `text_source` (`pdf_text`, `ocr`, or `ocr_cache`)
- `used_ocr`
- `raw_response`
- `parsed_json`
- `validation_status`
- `error_details`

## Notes

- OCR requires system-level Tesseract and Poppler installation.
- If a record fails schema validation even after retries, it is logged with `validation_status=invalid`.
