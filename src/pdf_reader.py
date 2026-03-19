from __future__ import annotations

import hashlib
from dataclasses import dataclass
from pathlib import Path

import pytesseract
from pdf2image import convert_from_path
from pypdf import PdfReader


@dataclass
class ExtractedText:
    text: str
    source: str
    used_ocr: bool


def file_sha256(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(1024 * 1024)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def extract_text_from_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    chunks: list[str] = []
    for page in reader.pages:
        page_text = page.extract_text() or ""
        if page_text.strip():
            chunks.append(page_text.strip())
    return "\n".join(chunks).strip()


def run_ocr_for_pdf(path: Path) -> str:
    images = convert_from_path(str(path))
    chunks: list[str] = []
    for img in images:
        text = pytesseract.image_to_string(img)
        if text.strip():
            chunks.append(text.strip())
    return "\n".join(chunks).strip()


def extract_text_with_ocr_fallback(path: Path, min_text_len_for_no_ocr: int, cache_dir: Path) -> ExtractedText:
    direct_text = extract_text_from_pdf(path)
    if len(direct_text) >= min_text_len_for_no_ocr:
        return ExtractedText(text=direct_text, source="pdf_text", used_ocr=False)

    cache_dir.mkdir(parents=True, exist_ok=True)
    digest = file_sha256(path)
    cache_file = cache_dir / f"{digest}.txt"
    if cache_file.exists():
        cached_text = cache_file.read_text(encoding="utf-8")
        return ExtractedText(text=cached_text, source="ocr_cache", used_ocr=True)

    ocr_text = run_ocr_for_pdf(path)
    cache_file.write_text(ocr_text, encoding="utf-8")
    return ExtractedText(text=ocr_text, source="ocr", used_ocr=True)
