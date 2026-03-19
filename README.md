# The Compliance Clerk

Python CLI tool for extracting structured data from heterogeneous compliance PDFs.

## Quick start

1. Create and activate a virtual environment.
2. Install dependencies:
   - `pip install -e .[dev]`
3. Set API key:
   - `export OPENAI_API_KEY=your_key`
4. Run:
   - `python -m src.cli --input ./sample_pdfs --output ./outputs/report.xlsx --audit ./logs/llm_audit.jsonl`
