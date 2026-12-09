from chunk_documents import CHUNK_OVERLAP, CHUNK_SIZE, PAGES_PATH, chunk_pages, load_pages

SHORT_LIMIT = 200
MAX_TO_SHOW = 10


def main() -> None:
    pages = load_pages(PAGES_PATH)
    chunks = chunk_pages(pages, CHUNK_SIZE, CHUNK_OVERLAP)

    short_chunks = [chunk for chunk in chunks if len(chunk["text"]) < SHORT_LIMIT]
    print(f"Short chunks (under {SHORT_LIMIT} chars): {len(short_chunks)} of {len(chunks)}")

    for chunk in short_chunks[:MAX_TO_SHOW]:
        header = (
            f"{chunk['doc_name']} | page {chunk['page_number']} | "
            f"chunk {chunk['chunk_index']} | {len(chunk['text'])} chars"
        )
        print(f"\n--- {header} ---")
        print(chunk["text"])


if __name__ == "__main__":
    main()
