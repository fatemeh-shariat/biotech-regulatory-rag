from src.rag import answer_question

result = answer_question("What is long-term follow-up for gene therapy products?")

print(list(result.keys()))

first = result["sources"][0]
print({key: value for key, value in first.items() if key != "content"})
print(first["content"][:150])


