import os

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

response = supabase.table("documents").select("id, file_name").execute()

doc_ids = {row["file_name"]: row["id"] for row in response.data}

print("Documents in database:", len(doc_ids))
for file_name, doc_id in sorted(doc_ids.items(), key=lambda x: x[1]):
    print(doc_id, "|", file_name)
