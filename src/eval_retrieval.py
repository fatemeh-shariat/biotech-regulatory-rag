import json
import sys

from src.rag import retrieve

sys.stdout.reconfigure(encoding="utf-8")

TOP_K = 20
HIT_K = 5

with open("eval/testset.jsonl", encoding="utf-8") as file:
    rows = [json.loads(line) for line in file if line.strip()]

cases = [row for row in rows if row["type"] == "answerable"]
hits = 0
reciprocal_sum = 0.0

for case in cases:
    gold = {
        (source["file_name"], page)
        for source in case["gold_sources"]
        for page in source["pages"]
    }
    results = retrieve(case["question"], top_k=TOP_K)

    first_rank = None
    for rank, result in enumerate(results, start=1):
        key = (result["metadata"]["file_name"], result["page_number"])
        if key in gold:
            first_rank = rank
            break

    if first_rank is not None:
        reciprocal_sum += 1 / first_rank
        if first_rank <= HIT_K:
            hits += 1

    print(case["id"], "rank:", first_rank)

print(f"Questions: {len(cases)}")
print(f"Hit@{HIT_K}: {hits / len(cases):.2f}")
print(f"MRR@{TOP_K}: {reciprocal_sum / len(cases):.2f}")
