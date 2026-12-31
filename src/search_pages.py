import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

words = [re.escape(word) for word in sys.argv[1:]]
pattern = re.compile(r"\b(" + "|".join(words) + r")\b", re.IGNORECASE)
count = 0

with open("data/processed/pages.jsonl", encoding="utf-8") as file:
    for line in file:
        row = json.loads(line)
        for text_line in row["text"].splitlines():
            if pattern.search(text_line):
                count += 1
                print(row["doc_name"], "| page", row["page_number"], "|", text_line.strip())

print("Matches:", count)

