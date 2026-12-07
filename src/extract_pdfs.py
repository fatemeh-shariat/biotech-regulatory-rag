
import json
import re
from pathlib import Path

import pymupdf


def extract_pdf_pages(pdf_path: Path, source_type: str) -> list[dict]:
    """Extract text page by page from a single PDF."""
    pages = []
    with pymupdf.open(pdf_path) as doc:
        title = TITLE_OVERRIDES.get(pdf_path.name) or doc.metadata.get("title") or pdf_path.stem
        for page in doc:
            text = clean_page_text(page.get_text())
            text, reached_refs = cut_references(text)
            if text:
                pages.append(
                    {
                        "doc_name": pdf_path.name,
                        "title": title,
                        "source_type": source_type,
                        "page_number": page.number + 1,
                        "text": text,
                    }
                )
            if reached_refs:
                break
    return pages




def extract_all_pdfs(raw_dir: Path) -> list[dict]:
    """Extract all PDFs under raw_dir; source_type comes from the subfolder name."""
    all_pages = []
    for pdf_path in sorted(raw_dir.glob("*/*.pdf")):
        source_type = pdf_path.parent.name
        all_pages.extend(extract_pdf_pages(pdf_path, source_type))
    return all_pages


NOISE_LINES = {
    "Contains Nonbinding Recommendations",
    "Draft – Not for Implementation",
    "frontiersin.org",
    "Frontiers in Immunology",
    "Wang et al.",
    "10.3389/fimmu.2026.1841160",
    "ARTICLE",
    "NATURE COMMUNICATIONS | (2022) 13:1182 | https://doi.org/10.1038/s41467-022-28738-2 | www.nature.com/naturecommunications",
    "NATURE COMMUNICATIONS | https://doi.org/10.1038/s41467-022-28738-2",
    "Molecular Therapy: Methods & Clinical Development Vol. 32 September 2024",
    "Molecular Therapy: Methods & Clinical Development",

}



TITLE_OVERRIDES = {
    "potency_assurance_cgt_draft_2023.pdf": (
        "Potency Assurance for Cellular and Gene Therapy Products; "
        "Draft Guidance for Industry"
    ),
}


LIGATURES = str.maketrans(
    {
        "\ufb00": "ff",
        "\ufb01": "fi",
        "\ufb02": "fl",
        "\ufb03": "ffi",
        "\ufb04": "ffl",
        "\ufb05": "st",
        "\ufb06": "st",
    }
)




def clean_page_text(text: str) -> str:
    """Remove repeated headers and lines that contain only a number."""
    text = text.translate(LIGATURES)
    kept = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.isdigit():
            continue
        if stripped in NOISE_LINES:
            continue
        kept.append(stripped)
    result = "\n".join(kept)
    return re.sub(r"([a-z])-\n([a-z])", r"\1\2", result)


REFERENCE_HEADINGS = {"references", "reference", "bibliography"}


def cut_references(text: str) -> tuple[str, bool]:
    """Cut the text at a References heading; return (text_before, found)."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.strip().lower().rstrip(".:") in REFERENCE_HEADINGS:
            while i > 0 and re.fullmatch(r"([IVXLC]+|\d+)\.?", lines[i - 1].strip()):
                i -= 1
            return "\n".join(lines[:i]), True
    return text, False

def save_pages_jsonl(pages: list[dict], output_path: Path) -> None:
    """Save pages to a JSONL file, one JSON object per line."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8") as f:
        for page in pages:
            f.write(json.dumps(page, ensure_ascii=False) + "\n")





if __name__ == "__main__":
    pages = extract_all_pdfs(Path("data/raw"))
    save_pages_jsonl(pages, Path("data/processed/pages.jsonl"))
    print(f"Saved {len(pages)} pages")












