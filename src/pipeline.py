from __future__ import annotations

from pathlib import Path


def run_pipeline(
    input_dir: Path,
    output_csv: Path,
    output_xlsx: Path,
    audit_log_path: Path,
) -> None:
    input_dir.mkdir(parents=True, exist_ok=True)
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    output_xlsx.parent.mkdir(parents=True, exist_ok=True)
    audit_log_path.parent.mkdir(parents=True, exist_ok=True)

    raise NotImplementedError("Pipeline will be implemented in subsequent commits.")
