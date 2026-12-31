import json
import sys

from src.rag import retrieve

sys.stdout.reconfigure(encoding="utf-8")

case_id = sys.argv[1]

with open("eval/testset.jsonl", encoding="utf-8") as file:
    rows = [json.loads(line) for line in file if line.strip()]

case = next(row for row in rows if row["id"] == case_id)
gold = {
    (source["file_name"], page)
    for source in case["gold_sources"]
    for page in source["pages"]
}

results = retrieve(case["question"], top_k=20)

for rank, result in enumerate(results, start=1):
    file_name = result["metadata"]["file_name"]
    page = result["page_number"]
    mark = "<-- GOLD" if (file_name, page) in gold else ""
    print(rank, file_name, "page", page, round(result["similarity"], 3), mark)
