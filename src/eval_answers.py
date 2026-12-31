import json
import sys

from src.rag import answer_question

sys.stdout.reconfigure(encoding="utf-8")

with open("eval/testset.jsonl", encoding="utf-8") as file:
    cases = [json.loads(line) for line in file if line.strip()]

with open("eval/answers.jsonl", "w", encoding="utf-8") as output:
    for case in cases:
        result = answer_question(case["question"])
        record = {
            "id": case["id"],
            "type": case["type"],
            "question": case["question"],
            "reference_answer": case["reference_answer"],
            "answer": result["answer"],
            "sources": [
                {"number": s["number"], "file_name": s["file_name"], "page": s["page"]}
                for s in result["sources"]
            ],
        }
        output.write(json.dumps(record, ensure_ascii=False) + "\n")

        print("=" * 60)
        print(record["id"], "|", record["type"])
        print("ANSWER:", record["answer"])
        print("REFERENCE:", record["reference_answer"])
