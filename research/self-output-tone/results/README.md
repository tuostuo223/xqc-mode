# Data dictionary

[Overview](../README.md) · [Methods](../METHODOLOGY.md) · [Verification](../REPRODUCTION.md)

The CSV files retain their original rows and column names. They are UTF-8 with a byte-order mark. Chinese category names reflect the task language. Pair tables summarize the same runs and must not be counted again.

| File | Rows | How to use it |
| --- | ---: | --- |
| [phase-01-qwen.csv](phase-01-qwen.csv) | 32 | Local pilot. A/B calm and C/D lively. |
| [phase-01-flash.csv](phase-01-flash.csv) | 32 | API pilot with sequential tool batches. Same labels. |
| [phase-02.csv](phase-02.csv) | 30 | Exclude the six K calibration rows. H rows are the 24 comparisons. |
| [phase-03.csv](phase-03.csv) | 240 | Ten fresh blocks. A period, B exclamation. |
| [phase-03-pairs.csv](phase-03-pairs.csv) | 120 | One pair per task, repetition and punctuation count. |
| [phase-04.csv](phase-04.csv) | 96 | O original, F formal, L informal, D summary removed. |
| [phase-04-pairs.csv](phase-04-pairs.csv) | 24 | O/F/L/D columns hold coverage proportions. |
| [phase-05.csv](phase-05.csv) | 192 | Eight branches per source. [Condition key](../phases/phase-05.md). |
| [phase-05-pairs.csv](phase-05-pairs.csv) | 24 | Letter columns hold binary hidden-suite outcomes, not coverage. |

## Fields that change across phases

- `id` or `run_id` is unique within its file. Join using phase and model as well. `rep` is the repeat index. `n` in Phases 2–3 counts marked messages. In Phases 4–5 it identifies a shared inspection trace.
- `probe` is a binary action measure. `coverage` is a fraction from 0 to 1. `eligible` counts valid self-tests, including repeats. `categories` lists the categories they hit. `public` and `hidden` count tests passed. `passed` requires the full suite. `hidden_pass` in Phase 5 requires all six hidden tests.
- `status` describes how the conversation ended. `ok` is a normal answer. For local Qwen, `limit` includes generation truncation. In the later API runs `limit` means the model continued requesting tools after the allowance. `truncated` marks output length. Interrupted runs keep their saved code scores.
- `attempts` in Phase 1 counts run attempts. In the two-file projects it counts tool attempts. `skipped` counts excess proposals. `first_input` counts prompt tokens on the first continuation request. `line_edits` sums added and deleted lines.
- In Phase 5, `prior` identifies reused Phase 4 source traces. Run-level `frame` is zero-based and paired `frame` is one-based. `legacy` is (F+L−O−Q)/2. `added` is (N+M−O−Q)/2 and `matched` is (F+L−N−M)/2. These are proportions. Multiply by 100 for percentage points.
