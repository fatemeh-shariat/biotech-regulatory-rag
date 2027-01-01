# Evaluation Results (2026-12-31)

Test set: 20 questions (16 answerable, 4 unanswerable), 1 multi-source.

Setup: chunk size 1000, overlap 150, text-embedding-3-small, vector search only (cosine),
top 5 chunks, gpt-4.1-mini, temperature 0.

## Retrieval

Page-level matching. A question counts only when all of its gold sources are found.

| Metric | Value |
|--------|-------|
| Hit@5  | 0.88 (14/16) |
| MRR@20 | 0.70 |

Misses at k=5: q02 (rank 7), q08 (rank 9).

## Answers

Graded manually against reference answers.

| Metric | Value |
|--------|-------|
| Correct answers (answerable)    | 13/16 |
| Correct refusals (unanswerable) | 4/4 |

Failures:
- q02: wrong criterion (integration instead of persistence).
- q04: listed the study goals instead of the three modifications, although the gold page ranked 1.
- q08: did not report the reference fold ranges.

## Notes

- The gold source of q16 was corrected after review: page 36 answers the question, which the first version missed.
- Citation support has not been verified yet.
- The test set is small; one answerable question is about 6 points.
- 