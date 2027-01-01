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
    results = retrieve(case["question"], top_k=TOP_K)
    source_ranks = []

    for source in case["gold_sources"]:
        found = None
        for rank, result in enumerate(results, start=1):
            same_file = result["metadata"]["file_name"] == source["file_name"]
            if same_file and result["page_number"] in source["pages"]:
                found = rank
                break
        source_ranks.append(found)

    full_rank = None if None in source_ranks else max(source_ranks)

    if full_rank is not None:
        reciprocal_sum += 1 / full_rank
        if full_rank <= HIT_K:
            hits += 1

    print(case["id"], "rank:", full_rank, "| per source:", source_ranks)

print(f"Questions: {len(cases)}")
print(f"Hit@{HIT_K}: {hits / len(cases):.2f}")
print(f"MRR@{TOP_K}: {reciprocal_sum / len(cases):.2f}")
