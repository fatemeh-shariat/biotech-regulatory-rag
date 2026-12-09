import json
from collections import defaultdict
from pathlib import Path
from statistics import median

PAGES_PATH = Path("data/processed/pages.jsonl")


def load_pages(path: Path) -> list[dict]:
    """Read a JSONL file and return a list of page records."""
    pages = []
    with path.open(encoding="utf-8") as file:
        for line in file:
            pages.append(json.loads(line))
    return pages


def main() -> None:
    pages = load_pages(PAGES_PATH)

    print(f"Total pages: {len(pages)}")
    print(f"Record keys: {list(pages[0].keys())}")

    lengths = [len(page["text"]) for page in pages]
    print(f"Chars per page -> min: {min(lengths)}, median: {median(lengths)}, max: {max(lengths)}")
    print(f"Total chars: {sum(lengths)}")

    pages_by_doc = defaultdict(int)
    chars_by_doc = defaultdict(int)
    for page in pages:
        pages_by_doc[page["doc_name"]] += 1
        chars_by_doc[page["doc_name"]] += len(page["text"])

    print("\nPer document:")
    for doc_name in pages_by_doc:
        print(f"  {doc_name}: {pages_by_doc[doc_name]} pages, {chars_by_doc[doc_name]} chars")


if __name__ == "__main__":
    main()

