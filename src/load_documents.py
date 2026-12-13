import json
import os
from pathlib import Path

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

PAGES_PATH = Path("data/processed/pages.jsonl")

with PAGES_PATH.open("r", encoding="utf-8") as f:
    pages = [json.loads(line) for line in f]

documents = {}
for p in pages:
    name = p["doc_name"]
    if name not in documents:
        documents[name] = {
            "title": p["title"],
            "source_type": p["source_type"],
            "file_name": name,
            "source_url": None,
            "total_pages": p["page_number"],
        }
    else:
        documents[name]["total_pages"] = max(
            documents[name]["total_pages"], p["page_number"]
        )

rows = list(documents.values())

response = (
    supabase.table("documents")
    .upsert(rows, on_conflict="file_name")
    .execute()
)

print("Rows written:", len(response.data))
for row in response.data:
    print(row["id"], "|", row["file_name"])
