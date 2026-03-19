# The Compliance Clerk - Project Report

## 1. Project Overview

**Project Title:** The Compliance Clerk - Intelligent Document Extraction  
**Objective:** Build a Python-based pipeline that extracts key fields from heterogeneous government/legal PDFs (eChallan and NA Permission documents) and exports standardized CSV/XLSX reports with an LLM-backed extraction layer and full audit logs.

This solution automates a manually intensive process and reduces data-entry errors by combining deterministic PDF/OCR preprocessing with schema-enforced LLM extraction.

## 2. Problem Statement

The operations team processes large numbers of compliance documents daily. Manual extraction is:
- time-consuming,
- inconsistent,
- prone to human mistakes.

The required system must handle different document types, normalize outputs, and provide transparency of LLM behavior through logs.

## 3. Implemented Solution

### 3.1 High-level pipeline

1. **Input ingestion:** Read PDFs from an input folder.
2. **Text extraction:** Attempt direct digital text extraction using `pypdf`.
3. **OCR fallback:** If extracted text quality/length is low, apply OCR using `pdf2image + pytesseract`.
4. **Document classification:** Classify document as `echallan` or `na_permission`.
5. **LLM extraction:** Send compact document text to GPT model and request strict JSON output.
6. **Schema enforcement:** Validate output with Pydantic models and retry with repair prompts if invalid.
7. **Audit logging:** Store prompt/response metadata in append-only JSONL.
8. **Report generation:** Export consolidated output into `report.csv` and `report.xlsx`.

### 3.2 Project modules

- `src/config.py` - environment/config loading.
- `src/pdf_reader.py` - direct extraction + OCR fallback + OCR cache.
- `src/classifier.py` - doc type classifier.
- `src/schemas.py` - strict Pydantic schemas.
- `src/llm_extractor.py` - prompting, response parsing, retries, shape/confidence normalization.
- `src/audit_logger.py` - JSONL audit writer.
- `src/report_writer.py` - consolidated CSV/XLSX report generation.
- `src/pipeline.py` - end-to-end orchestration.
- `src/cli.py` - command line entrypoint.

## 4. Requirement-wise Compliance

### Requirement 1: Multi-format parsing

Implemented extraction for:
- **eChallan:** `challan_number`, `vehicle_number`, `violation_date`, `amount`, `offence_description`, `payment_status`
- **NA Permission:** `survey_number`, `land_area`, `owner_name`, `order_date`, `authority_details`

Outputs for both types are normalized into one consolidated report schema.

### Requirement 2: LLM integration + schema enforcement

- Integrated OpenAI GPT model (`gpt-4o-mini` configurable via env).
- Enforced strict schema validation using Pydantic (`doc_type`-specific records).
- Implemented guardrails:
  - strict JSON-only prompting,
  - automatic repair prompt on invalid JSON/schema mismatch,
  - retry loop with capped attempts,
  - normalization of nested `fields` outputs into top-level keys.

### Requirement 3: Audit trail

- Implemented append-only audit file: `logs/llm_audit.jsonl`
- Logged metadata includes:
  - timestamp,
  - file name,
  - doc type,
  - model,
  - prompt version,
  - OCR source indicator,
  - raw response,
  - parsed JSON,
  - validation status,
  - error details.

### Requirement 4: Version control with atomic commits

Development was tracked via incremental, meaningful commits reflecting feature progression (scaffold, OCR, schema, LLM retries, audit logs, reporting, orchestration, tests/docs).

## 5. Efficiency Measures

To reduce OCR/LLM cost and improve throughput:
- **OCR only when needed** (based on direct extraction quality threshold).
- **OCR cache by SHA-256 file hash** to avoid repeated OCR for same PDF.
- **Text truncation/chunk limit** before LLM submission.
- **Deterministic classification before extraction** to narrow field scope in prompts.
- **Low-temperature structured extraction** to reduce response variance.

## 6. Testing and Validation

Implemented automated tests for:
- schema validation behavior,
- classifier behavior,
- report normalization behavior,
- confidence normalization behavior.

Current test status: **all tests passing**.

## 7. Run Instructions (Reproducibility)

```bash
cd "/Users/biswajit/Documents/Assignments/TheComplianceClerk"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
brew install tesseract poppler
export OPENAI_API_KEY="YOUR_KEY"
python -m src.cli --input ./sample_pdfs --output ./outputs/report.xlsx --audit ./logs/llm_audit.jsonl
```

Generated artifacts:
- `outputs/report.csv`
- `outputs/report.xlsx`
- `logs/llm_audit.jsonl`

## 8. Sample Outcome

The system successfully extracted and populated key fields for both document types from sample PDFs and generated:
- a consolidated tabular report,
- a complete LLM audit trail.

## 9. Limitations and Future Improvements

- Current classifier is lightweight keyword-based; can be upgraded to ML/LLM classifier.
- OCR quality depends on scan quality and system OCR stack.
- Confidence is currently normalized heuristically when model confidence is zero/missing.
- Potential improvements:
  - SQLite audit backend,
  - asynchronous/batch processing,
  - richer document pre-segmentation,
  - UI dashboard for review and corrections.

## 10. Conclusion

The project meets the core assignment requirements:
- multi-format document parsing,
- LLM-based structured extraction with schema enforcement,
- full auditability,
- consolidated Excel/CSV output,
- and incremental atomic development workflow.

The resulting pipeline is reproducible, modular, and ready for practical extension.
