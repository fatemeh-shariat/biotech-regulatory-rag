import json
import os
from collections import defaultdict
from pathlib import Path

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

response = supabase.table("documents").select("id, file_name").execute()
doc_ids = {row["file_name"]: row["id"] for row in response.data}

CHUNKS_PATH = Path("data/processed/chunks.jsonl")

with CHUNKS_PATH.open("r", encoding="utf-8") as f:
    chunks = [json.loads(line) for line in f]

chunks.sort(key=lambda c: (c["doc_name"], c["page_number"], c["chunk_index"]))

counters = defaultdict(int)
rows = []
for c in chunks:
    name = c["doc_name"]
    rows.append(
        {
            "document_id": doc_ids[name],
            "chunk_index": counters[name],
            "page_number": c["page_number"],
            "content": c["text"],
            "metadata": {
                "title": c["title"],
                "source_type": c["source_type"],
                "file_name": name,
                "page_chunk_index": c["chunk_index"],
            },
        }
    )
    counters[name] += 1

print("Rows built:", len(rows))
print()
print(json.dumps(rows[1], indent=2, ensure_ascii=False))

