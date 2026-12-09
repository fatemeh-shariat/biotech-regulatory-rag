import json
from pathlib import Path
from statistics import median

from langchain_text_splitters import RecursiveCharacterTextSplitter

PAGES_PATH = Path("data/processed/pages.jsonl")
CHUNKS_PATH = Path("data/processed/chunks.jsonl")
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150


def load_pages(path: Path) -> list[dict]:
    """Read a JSONL file and return a list of page records."""
    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file]


def chunk_pages(pages: list[dict], chunk_size: int, chunk_overlap: int) -> list[dict]:
    """Split every page into chunks and keep the page metadata on each chunk."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    chunks = []
    for page in pages:
        texts = splitter.split_text(page["text"])
        for index, text in enumerate(texts):
            chunks.append(
                {
                    "doc_name": page["doc_name"],
                    "title": page["title"],
                    "source_type": page["source_type"],
                    "page_number": page["page_number"],
                    "chunk_index": index,
                    "text": text,
                }
            )
    return chunks


def save_chunks(chunks: list[dict], path: Path) -> None:
    """Write chunk records to a JSONL file, one JSON object per line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        for chunk in chunks:
            file.write(json.dumps(chunk, ensure_ascii=False) + "\n")


def main() -> None:
    pages = load_pages(PAGES_PATH)
    chunks = chunk_pages(pages, CHUNK_SIZE, CHUNK_OVERLAP)

    lengths = [len(chunk["text"]) for chunk in chunks]
    print(f"Pages: {len(pages)}")
    print(f"Chunks: {len(chunks)}")
    print(f"Chars per chunk -> min: {min(lengths)}, median: {median(lengths)}, max: {max(lengths)}")

    save_chunks(chunks, CHUNKS_PATH)
    print(f"Saved to: {CHUNKS_PATH}")


if __name__ == "__main__":
    main()
