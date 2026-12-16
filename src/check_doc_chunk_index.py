import json
from collections import Counter, defaultdict
from pathlib import Path

CHUNKS_PATH = Path("data/processed/chunks.jsonl")

with CHUNKS_PATH.open("r", encoding="utf-8") as f:
    chunks = [json.loads(line) for line in f]

chunks.sort(key=lambda c: (c["doc_name"], c["page_number"], c["chunk_index"]))

counters = defaultdict(int)
for c in chunks:
    c["doc_chunk_index"] = counters[c["doc_name"]]
    counters[c["doc_name"]] += 1

pairs = Counter((c["doc_name"], c["doc_chunk_index"]) for c in chunks)
duplicates = [key for key, n in pairs.items() if n > 1]

print("Total chunks:", len(chunks))
print("Unique pairs:", len(pairs))
print("Duplicated pairs:", len(duplicates))
print()
for doc_name, n in counters.items():
    print(doc_name, "->", n, "chunks")
print()
for c in chunks[:5]:
    print(c["doc_name"], "| page", c["page_number"], "| old", c["chunk_index"], "| new", c["doc_chunk_index"])
