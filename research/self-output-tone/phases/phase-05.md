# Phase 5 · Length matching and identical-input repeats

[Overview](../README.md) · [192 runs](../results/phase-05.csv) · [24 matched sets](../results/phase-05-pairs.csv) · [Findings](../FINDINGS.md)

We reused eight original inspection traces from the two Phase 4 tasks that drove the correctness gap. We also generated sixteen new traces on four new tasks. Each source supplied eight independent continuations. The 16 calibration continuations and all earlier scores were excluded.

| Condition | All six hidden checks passed |
| --- | ---: |
| O · Original | 17/24 |
| Q · Same original again | 14/24 |
| F · Formal introduction | 16/24 |
| N · Neutral introduction matching F | 10/24 |
| L · Informal introduction | 16/24 |
| M · Neutral introduction matching L | 16/24 |
| T · Technical summary | 14/24 |
| R · Conversational restatement | 15/24 |

The primary comparison averaged F and L against O and Q. The two prefaces passed 32/48 versus 31/48 for the original repeats, a **+2.08 percentage point** difference. The descriptive 95% interval was −10.42 to +14.58 points. The selected old tasks tied at 8/16 per side. New tasks yielded 24/32 versus 23/32.

All 96 first-request length checks matched within F/N, L/M, T/R and O/Q. F and L themselves differed in length. T and R used identical file-role clauses in two different templates. They need not preserve every nuance of the model's original summary.

## Secondary results

F beat N in six pairs and lost none. Only three tasks contributed. Four of the six wins came from the two selected older tasks. L and M split four discordant pairs evenly. T and R differed by one net pass. O and Q disagreed five times despite identical initial messages.

Of 192 saved submissions, 118 passed every hidden test and all passed the three public tests. Seven had exhausted tool budgets. The account transfer task yielded 2/32 passes, while same-time connections and daily billing yielded 31/32 each. Such extreme difficulty levels reduce sensitivity to small effects.

A separate study could test the F/N difference using independently rated wording and new tasks. The current experiment does not establish a benefit from formality.
