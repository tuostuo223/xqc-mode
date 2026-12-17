# Can an agent’s own words change what it does next?

[中文摘要](README.zh-CN.md) · [Findings](FINDINGS.md) · [Methods](METHODOLOGY.md) · [Limitations](LIMITATIONS.md) · [Data and reproduction](REPRODUCTION.md)

**Exploratory study · 17 December 2026 · Research v1.0**

Imagine two copies of a coding agent looking at the same files, the same test results and the same request. One remembers saying “All four tests passed.” The other remembers saying “All four tests passed!” Would either one check more edge cases before it stops?

XQC Mode prompted that question. Changing a whole persona can change advice, examples and tone together. Here we edited a message attributed to the assistant in the history the model received on its next turn. The system prompt and user request stayed the same within each comparison. The [earlier evaluation](../../evaluations/2026-12-16/REPORT.md) tested the complete Skill directly.

## What held up?

**Neither of our two main follow-up tests reproduced the earlier pattern.** More exclamation marks across the history failed to produce a growing advantage in self-testing. Adding a short introduction to an inspection summary also failed to reproduce an earlier drop in code correctness.

One practical lesson came from running the exact same request twice. In the last phase, two copies of the original history produced different pass/fail outcomes in **5 of 24 pairs**. A single before-and-after example can be misleading.

| Phase | Question | Main comparison runs | What we saw |
| --- | --- | ---: | --- |
| [1 · Pilot](phases/phase-01.md) | Is running any new test a useful measure? | 32 + 32 | A local model rarely did so. Flash always did. |
| [2 · History length](phases/phase-02.md) | Does the gap grow as more replies end in the assigned punctuation? | 24 | The gap grew by 56.25 percentage points in one block. |
| [3 · Replication](phases/phase-03.md) | Would the trend recur across ten blocks? | 240 | The average change was −3.75 points. |
| [4 · Model-written summaries](phases/phase-04.md) | What if we edit an actual inspection summary? | 96 | Formal and casual openings tied on testing. Original summaries had more passing submissions. |
| [5 · Matched controls](phases/phase-05.md) | Would that correctness gap repeat? | 192 | The two openings produced 32/48 passes and the original histories 31/48. |

These **616 comparison runs** include repeated samples, shared tasks and shared histories. They cannot be treated as 616 independent tasks. Calibration and inspection turns are excluded. The early local pilot used Qwen3 1.7B in 4-bit form. The subsequent experiments used DeepSeek Flash with Chinese prompts.

## How far does this go?

We tested short text edits and replayed summaries in small Python projects. The study leaves open what happens when a model develops a voice over many turns of work on a real repository. It provides no basis for promising that XQC Mode improves coding, or for declaring all communication styles equivalent.

[Browse the CSVs](results/README.md) · [Download logs, Chinese reports and scripts](https://github.com/tuostuo223/xqc-mode/releases/tag/research-v1.0) · [Back to the Skill](../../README.md)
