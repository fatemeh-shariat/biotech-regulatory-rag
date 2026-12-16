import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.embeddings.create(
    model="text-embedding-3-small",
    input="How is the potency of a gene therapy product assured?",
)

vector = response.data[0].embedding

print("Vector length:", len(vector))
print("First 5 numbers:", vector[:5])
print("Tokens used:", response.usage.total_tokens)
