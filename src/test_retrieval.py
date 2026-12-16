import os

from dotenv import load_dotenv
from openai import OpenAI
from supabase import create_client

load_dotenv()

EMBEDDING_MODEL = "text-embedding-3-small"
TOP_K = 5

openai_client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])

question = "What is potency assurance for cell and gene therapy products?"

response = openai_client.embeddings.create(model=EMBEDDING_MODEL, input=question)
query_vector = response.data[0].embedding

result = supabase.rpc(
    "match_chunks",
    {"query_embedding": query_vector, "match_count": TOP_K},
).execute()

print(f"Question: {question}\n")
for rank, row in enumerate(result.data, start=1):
    snippet = row["content"].replace("\n", " ")[:300]
    print(f"[{rank}] similarity={row['similarity']:.4f}")
    print(f"    file: {row['metadata']['file_name']}  page: {row['page_number']}")
    print(f"    text: {snippet}...\n")
