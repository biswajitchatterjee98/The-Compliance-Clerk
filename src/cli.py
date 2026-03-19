from __future__ import annotations

import argparse
from pathlib import Path

from src.pipeline import run_pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="The Compliance Clerk")
    parser.add_argument("--input", required=True, help="Input folder containing PDF files")
    parser.add_argument("--output", required=True, help="Output XLSX path")
    parser.add_argument("--audit", required=True, help="Audit JSONL path")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    input_dir = Path(args.input)
    output_xlsx = Path(args.output)
    audit_path = Path(args.audit)
    output_csv = output_xlsx.with_suffix(".csv")

    run_pipeline(
        input_dir=input_dir,
        output_csv=output_csv,
        output_xlsx=output_xlsx,
        audit_log_path=audit_path,
    )


if __name__ == "__main__":
    main()
