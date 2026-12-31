# Evaluation Results

## Retrieval baseline (2026-12-30)

Setup: chunk size 1000, overlap 150, text-embedding-3-small, vector search only (cosine).
Test set: 8 answerable questions, page-level matching.

| Metric | Value |
|--------|-------|
| Hit@5  | 0.75  |
| MRR@20 | 0.59  |

| Question | Rank of first gold page |
|----------|-------------------------|
| q02 | 7 |
| q03 | 4 |
| q04 | 1 |
| q05 | 1 |
| q06 | 4 |
| q07 | 1 |
| q08 | 9 |
| q09 | 1 |
