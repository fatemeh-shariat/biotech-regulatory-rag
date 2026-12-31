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


## Answer quality baseline

Model: gpt-4.1-mini, temperature 0. Graded manually against reference answers.

| Metric | Value |
|--------|-------|
| Correct refusals (unanswerable) | 2/2 |
| Correct answers (answerable)    | 5/8 |

Failures:
- q02: wrong criterion (integration instead of persistence); gold page ranked 7.
- q04: listed the study goals instead of the three modifications; gold page ranked 1.
- q08: did not report the reference fold ranges; gold page ranked 9.

Note: q09 counted as correct but omits the open-question caveat.

