from src.rag import build_context, build_messages, retrieve

question = "What is long-term follow-up for gene therapy products?"
rows = retrieve(question, top_k=3)
messages = build_messages(question, build_context(rows))

print(messages[0]["content"])
print("-----")
print(messages[1]["content"][:200])
print("...")
print(messages[1]["content"][-150:])
