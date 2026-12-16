from src.rag import generate_answer, retrieve

question = "What is long-term follow-up for gene therapy products?"
rows = retrieve(question, top_k=5)
answer = generate_answer(question, rows)

print(answer)
print()
for number, row in enumerate(rows, start=1):
    print(f"[{number}] {row['metadata']['file_name']} page {row['page_number']}")

