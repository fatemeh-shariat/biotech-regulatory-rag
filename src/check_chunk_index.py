import json
from collections import Counter
from pathlib import Path

CHUNKS_PATH = Path("data/processed/chunks.jsonl")

with CHUNKS_PATH.open("r", encoding="utf-8") as f:
    chunks = [json.loads(line) for line in f]

pairs = Counter((c["doc_name"], c["chunk_index"]) for c in chunks)
duplicates = {key: n for key, n in pairs.items() if n > 1}

print("Total chunks:", len(chunks))
print("Unique (doc_name, chunk_index) pairs:", len(pairs))
print("Duplicated pairs:", len(duplicates))
print("Examples:", list(duplicates.items())[:5])
