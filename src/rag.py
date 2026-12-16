import os

from dotenv import load_dotenv
from openai import OpenAI
from supabase import create_client

load_dotenv()

EMBEDDING_MODEL = "text-embedding-3-small"
DEFAULT_TOP_K = 5

openai_client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
supabase = create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_KEY"])

SYSTEM_PROMPT = """You are a regulatory affairs assistant for cell and gene therapy (CGT) documents.

Answer the user's question using ONLY the numbered sources provided in the context.

Rules:
1. Every factual statement must end with the number of the source that supports it, like [1] or [2][3].
2. Never use outside knowledge. Never invent sources, page numbers, or quotes.
3. If the sources do not contain enough information to answer, reply exactly: "I could not find enough information in the provided documents to answer this question." Do not guess.
4. If a source says it is a draft guidance, or if sources disagree, say so.
5. Be concise and precise, and use the terminology of the sources.
6. Write the answer in English."""


def embed_question(question: str) -> list[float]:
    response = openai_client.embeddings.create(model=EMBEDDING_MODEL, input=question)
    return response.data[0].embedding


def retrieve(question: str, top_k: int = DEFAULT_TOP_K) -> list[dict]:
    query_vector = embed_question(question)
    result = supabase.rpc(
        "match_chunks",
        {"query_embedding": query_vector, "match_count": top_k},
    ).execute()
    return result.data


def build_context(rows: list[dict]) -> str:
    blocks = []
    for number, row in enumerate(rows, start=1):
        meta = row["metadata"]
        header = (
            f"[{number}] Source: {meta['title']} "
            f"(file: {meta['file_name']}, page {row['page_number']})"
        )
        blocks.append(f"{header}\n{row['content']}")
    return "\n\n---\n\n".join(blocks)


def build_messages(question: str, context: str) -> list[dict]:
    user_content = f"Context:\n{context}\n\nQuestion: {question}"
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_content},
    ]


CHAT_MODEL = "gpt-4.1-mini"


def generate_answer(question: str, rows: list[dict]) -> str:
    messages = build_messages(question, build_context(rows))
    response = openai_client.chat.completions.create(
        model=CHAT_MODEL,
        messages=messages,
        temperature=0,
    )
    return response.choices[0].message.content


def answer_question(question: str, top_k: int = DEFAULT_TOP_K) -> dict:
    rows = retrieve(question, top_k=top_k)
    answer = generate_answer(question, rows)
    sources = [
        {
            "number": number,
            "title": row["metadata"]["title"],
            "file_name": row["metadata"]["file_name"],
            "page": row["page_number"],
            "similarity": round(row["similarity"], 4),
            "content": row["content"],
        }
        for number, row in enumerate(rows, start=1)
    ]
    return {"question": question, "answer": answer, "sources": sources}



