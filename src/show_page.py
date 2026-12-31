import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

name = sys.argv[1]
page = int(sys.argv[2])

with open("data/processed/pages.jsonl", encoding="utf-8") as file:
    for line in file:
        row = json.loads(line)
        if name in row["doc_name"] and row["page_number"] == page:
            print(row["doc_name"], "| page", row["page_number"])
            print(row["text"])
            break
    else:
        print("Page not found")
