create or replace function public.match_chunks(
  query_embedding extensions.vector(1536),
  match_count integer default 5
)
returns table (
  id bigint,
  document_id bigint,
  chunk_index integer,
  page_number integer,
  content text,
  metadata jsonb,
  similarity double precision
)
language sql
stable
set search_path = public, extensions
as $$
  select
    c.id,
    c.document_id,
    c.chunk_index,
    c.page_number,
    c.content,
    c.metadata,
    1 - (c.embedding <=> query_embedding) as similarity
  from public.chunks c
  where c.embedding is not null
  order by c.embedding <=> query_embedding
  limit match_count;
$$;


