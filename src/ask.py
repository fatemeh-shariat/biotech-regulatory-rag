import sys

from src.rag import generate_answer, retrieve

TOP_K = 5

question = " ".join(sys.argv[1:]).strip()
if not question:
    sys.exit('Usage: python -m src.ask "your question"')

rows = retrieve(question, top_k=TOP_K)
print(generate_answer(question, rows))
print()
for number, row in enumerate(rows, start=1):
    print(
        f"[{number}] {row['metadata']['file_name']} page {row['page_number']} "
        f"(similarity {row['similarity']:.3f})"
    )


