import json
from pathlib import Path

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

print("Pages read:", len(pages))
print("Documents found:", len(documents))
print()
for d in documents.values():
    print(d["file_name"], "|", d["source_type"], "|", d["total_pages"], "pages")
    print("   title:", d["title"])
