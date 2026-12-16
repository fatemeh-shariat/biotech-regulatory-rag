import json
from pathlib import Path

CHUNKS_PATH = Path("data/processed/chunks.jsonl")

chunks = []
with CHUNKS_PATH.open("r", encoding="utf-8") as f:
    for line in f:
        chunks.append(json.loads(line))

print("Number of chunks:", len(chunks))
print("Keys of first chunk:", list(chunks[0].keys()))
print()
print(json.dumps(chunks[0], indent=2, ensure_ascii=False))
