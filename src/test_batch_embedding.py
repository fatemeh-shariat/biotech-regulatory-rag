import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

CHUNKS_PATH = Path("data/processed/chunks.jsonl")

with CHUNKS_PATH.open("r", encoding="utf-8") as f:
    chunks = [json.loads(line) for line in f]

empty = [c for c in chunks if not c["text"].strip()]
print("Empty chunks:", len(empty))

sample = chunks[:3]
texts = [c["text"] for c in sample]

response = client.embeddings.create(
    model="text-embedding-3-small",
    input=texts,
)

print("Inputs sent:", len(texts))
print("Embeddings returned:", len(response.data))
for item in response.data:
    print("index", item.index, "| length", len(item.embedding))
print("Tokens used:", response.usage.total_tokens)

