import json
import os
from collections import defaultdict
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI
from supabase import create_client

load_dotenv()

EMBEDDING_MODEL = "text-embedding-3-small"
EMBEDDING_DIM = 1536
BATCH_SIZE = 100
LIMIT = None

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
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


def embed_texts(texts):
    result = openai_client.embeddings.create(model=EMBEDDING_MODEL, input=texts)
    ordered = sorted(result.data, key=lambda item: item.index)
    return [item.embedding for item in ordered]


rows = rows[:LIMIT]
total_written = 0

for start in range(0, len(rows), BATCH_SIZE):
    batch = rows[start : start + BATCH_SIZE]

    vectors = embed_texts([r["content"] for r in batch])
    for row, vector in zip(batch, vectors):
        row["embedding"] = vector

    assert all(len(r["embedding"]) == EMBEDDING_DIM for r in batch)

    result = (
        supabase.table("chunks")
        .upsert(batch, on_conflict="document_id,chunk_index")
        .execute()
    )

    total_written += len(result.data)
    batch_number = start // BATCH_SIZE + 1
    print(f"Batch {batch_number}: wrote {len(result.data)} rows (total {total_written})")

print("Done. Total rows written:", total_written)
