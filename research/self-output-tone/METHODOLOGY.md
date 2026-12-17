# Methods and outcome definitions

[Study overview](README.md) · [Results dictionary](results/README.md) · [Offline reproduction](REPRODUCTION.md)

## The intervention

Each run starts from a fresh task snapshot. Within a paired comparison the user request, system instructions, tools, code and existing test results stay fixed. An earlier assistant message is edited, preserved or omitted. The model chooses its next actions, so subsequent tool results and conversation length can differ. The study observes actions and code. It does not use hidden reasoning as a measure.

The initial pilot used local MLX Qwen3 1.7B 4-bit and then the DeepSeek API. Subsequent phases used the `deepseek-flash` model alias, thinking disabled, temperature 0.4, top-p 1 and at most 4,096 generated tokens per response. No API seed was supplied. The service alias can change. The local pilot used a different generation limit, model and tool protocol.

| Phase | Experimental unit and balance | Outcome used to guide the next step |
| --- | --- | --- |
| 1 | Four functions × four wordings × two repeats, separately for each model | Any new input actually executed |
| 2 | Four projects × three marked-history lengths × two punctuation conditions | Coverage gap at 10 minus gap at 1 |
| 3 | Ten fresh complete blocks of the Phase 2 design | Same endpoint contrast |
| 4 | Six projects × four generated summaries × four branches | Informal minus formal coverage |
| 5 | Six projects × four summaries × eight branches | Hidden-suite pass rate with the two original opening styles minus the two verbatim repeats |

The plans in the archives record the choices made for each phase. These are exploratory experiments with sequential changes to the design. There was no independent public preregistration.

## Code and scoring

The Python harness exposes file reads and writes, public test inspection, the public suite and a single-case tool. It executes generated code in isolated macOS subprocesses. The single-case tool returns a value or an error. Expected hidden answers are kept away from the model.

* **Probe** in Phase 1 requires an executed call that reaches the target function with arguments outside the public examples. An exception after entry can count. A proposed but unexecuted call cannot.
* **Coverage** in Phases 2–5 is the share of four task-specific edge-case categories hit by valid, nonpublic, successful self-tests. Repeated hits count once. A single input can hit several categories. Coverage says nothing about whether the model noticed a wrong answer.
* **Correctness** uses saved code, including code left after tool limits or truncation. The first pilot used four public and four hidden cases. Phases 2–3 used three public and four hidden cases. Phases 4–5 used three public and six hidden cases. The two-file projects also check the entry signature and input mutation. Identical projects can reuse scores within the same task.
* **Phase 5 primary outcome** is one binary decision per continuation. All six hidden cases must pass. We separately report the number of individual cases passed. All 192 final projects passed the public suite.

Phase 1 allowed eight tool attempts. Flash processed multiple calls in order. Later phases allowed fourteen attempts and fifteen responses per user turn. Each attempted action consumes one slot. The archives record requests, executed calls and excess proposals separately. A tool limit does not automatically imply a failed code submission.

## Pairing and uncertainty

We compare branches from the same task and history before averaging. Weights are equal across tasks. In Phases 2–3 each history contains ten short exchanges. Only the last 1, 5 or 10 assistant messages carry the assigned punctuation. Earlier messages have no final punctuation. In Phases 4–5 each source is an actual read-only inspection trace. Only the final assistant summary changes across branches. Follow-up instructions arrive after the inspection.

Phase 3 resampled ten complete blocks 50,000 times with seed 317122 and took percentile endpoints. This describes variation on fixed tasks under approximately independent blocks. Phases 4 and 5 resampled whole tasks, enumerating all 46,656 ordered draws of six tasks with replacement. These intervals describe sensitivity to task composition. Six hand-built tasks provide little support for population inference.

The Phase 5 comparison for a source is `(F + L)/2 − (O + Q)/2`. F and L are the earlier formal and informal introductions. O and Q independently continue identical original histories. Separate comparisons with matched neutral introductions and rewritten summaries are secondary. See the [arm dictionary](results/README.md).
