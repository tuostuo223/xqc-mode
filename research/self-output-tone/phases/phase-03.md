# Phase 3 · Ten fresh blocks

[Overview](../README.md) · [240 runs](../results/phase-03.csv) · [120 pairs](../results/phase-03-pairs.csv) · [Next phase](phase-04.md)

We repeated the Phase 2 comparison ten times on the same projects. Every task and punctuation count had five period-first and five exclamation-first pairs. Paired histories had identical initial token counts. The earlier observations were excluded.

| Marked replies | Period coverage | Exclamation coverage | Gap in percentage points |
| --- | ---: | ---: | ---: |
| 1 | 72.50% | 79.375% | +6.875 |
| 5 | 60.00% | 69.375% | +9.375 |
| 10 | 78.75% | 81.875% | +3.125 |

The endpoint contrast was **−3.75 points**. The 95% block-resampling interval ran from −16.875 to +11.25 points. None of the ten blocks showed the earlier strictly increasing pattern. Removing each task in turn left the average endpoint contrast negative.

All 240 submissions passed. There were 218 normal endings, 18 tool-limit endings and four generation truncations. Restricting analysis to the 100 pairs with two normal endings gave an endpoint contrast of approximately −2.45 points. Because stopping behavior could itself respond to the intervention, we retained all pairs in the primary comparison.

This repeat weakens the case for an accumulating punctuation effect on these tasks. The next phase replaced constructed exchanges with model-written inspection summaries.
