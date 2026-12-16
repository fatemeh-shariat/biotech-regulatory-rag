import json
from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter

PAGES_PATH = Path("data/processed/pages.jsonl")
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150


def main() -> None:
    with PAGES_PATH.open(encoding="utf-8") as file:
        pages = [json.loads(line) for line in file]

    page = pages[10]

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )
    chunks = splitter.split_text(page["text"])

    print(f"Document: {page['doc_name']}, page {page['page_number']}")
    print(f"Page length: {len(page['text'])} chars")
    print(f"Number of chunks: {len(chunks)}")

    for index, chunk in enumerate(chunks):
        print(f"\n--- chunk {index} ({len(chunk)} chars) ---")
        print(chunk)


if __name__ == "__main__":
    main()


