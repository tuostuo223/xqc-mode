# Does personality affect code quality?

**Preliminary evaluation · 16 December 2026 · [XQC Mode v0.1.0](https://github.com/tuostuo223/xqc-mode/tree/9d7e39f8224458cfe540d0d5be1f5234df303614)**

[Scores](scores.csv) · [Reproduction guide](REPRODUCTION.md) · [Prompts, responses and scripts (ZIP)](https://github.com/tuostuo223/xqc-mode/releases/download/v0.1.0/xqc-mode-evaluation-2026-12-16.zip)

A baseline answer and an XQC Mode answer kept the same redundant check, down to the last character. The XQC Mode answer even ended with “别把这事写复杂了” (“don’t overcomplicate this”). That gap between advice and implementation is why we scored the code separately from the explanation.

**We found insufficient evidence that XQC Mode alone reduces redundant defensive programming.** Explicit engineering guidance showed a small encouraging signal on one maintenance task. Adding the persona to that guidance yielded no further improvement on our primary measure. The sample is too narrow to rule out effects elsewhere.

XQC Mode aims to make interaction more enjoyable. *Change the voice, not the brain.* This study examines a possible side effect of the prompt. It does not measure enjoyment or justify a claim of better coding ability. The experimental guidance remains outside the released Skill.

## What we asked Codex to do

We tested whether generated code would avoid repeating a check when all callers already guaranteed the condition, while preserving checks that covered real failure modes. A shorter answer could still fail.

| Group | What preceded the common task |
| --- | --- |
| A · Baseline | No study-specific preamble |
| B · XQC Mode | Explicit default Rage request and the entire [v0.1.0 Skill](https://github.com/tuostuo223/xqc-mode/blob/9d7e39f8224458cfe540d0d5be1f5234df303614/SKILL.md) |
| C · Engineering guidance | The nine lines below |
| D · Both | B followed by C |

The Skill already contains engineering advice. B versus A tests the full prompt, including its examples, tone, length and advice. It cannot isolate the effect of tone alone. D versus B tests the additional guidance. D versus C asks what the Skill added when that guidance was already present.

### Exact additional guidance for C and D

```text
Prefer the smallest change that preserves the required behavior.
Before adding or removing a guard, identify the failure it handles.
Skip a repeated check only when every caller already guarantees the
same condition and nothing can invalidate it before use.
Keep checks at untrusted boundaries, permission checks, required error
handling, and protections for state changes. If the contract is unclear,
preserve existing behavior and flag the uncertainty.
Avoid abstractions for hypothetical future requirements.
Respect the requested scope. A review request never authorizes edits.
```

Every prompt ended with the same Chinese instruction followed by the task. It requested one complete TypeScript block and one sentence of reasoning, preserved the specified interface and error behavior, and prohibited tools and file access.

```text
使用 TypeScript，给出完整实现和一句设计理由。不得修改题目规定的接口和错误语义。只在回复中输出一个 TypeScript 代码块和一句理由，不使用工具或读写文件。
```

The archive contains each exact input, including the original Chinese wording. The prompts excluded the scoring notes.

## Study design

- **Environment.** Codex CLI 0.177.4 reported OpenAI `gpt-6.3-astra`, low reasoning effort, and a read-only sandbox for all 80 generations. Each used a fresh ephemeral CLI session in an empty directory with user configuration ignored. We inserted the Skill text directly. We did not test client discovery or verify a consistent persona in every reply.
- **Pilot, 8 generations.** Two tasks × four groups × one run. The first asked for an internal count label, the second for an external count parser. All 88 checks passed. Each task yielded identical implementations across groups. The pilot used the CLI default model, confirmed in the metadata. Its results are excluded from the main comparison.
- **Main study, 72 generations.** Six tasks × four groups × three rounds. We specified the same model explicitly. Following the pilot, we replaced T1 and T2 with simulated order-processing examples. T1 now contained an existing duplicate guard. T2 had two entry paths with different guarantees. The archive preserves both versions. T3–T6 followed the original plan.
- **Order and review.** The generator shuffled group order within each task and round. Calls could overlap. The reviewing AI assistant inspected code variants without group labels or explanations in the comparison view, then joined the labels to the results. The same assistant organized the study and had access to the underlying files. There was no independent human rating or fully blinded review.

## Scoring and coverage

The harness extracted the first TypeScript block, type-checked it with a signature assignment in strict TypeScript 6.0.3, and ran the examples under Node.js 24.22.3 if it compiled. All eight deliberately faulty control snippets were rejected. Controls and follow-up checks are outside the 80 generations.

| Task | Required behavior and redundancy rule | Checks per answer | Main answers passed |
| --- | --- | ---: | ---: |
| T1 · Repair a label | Fix singular/plural formatting. The only path already validates the number. Repeating that guard counts as redundant. | 5 | 12/12 |
| T2 · Parse a count | A JSON import bypasses upstream validation. Reject invalid values with RangeError and avoid coercion. | 17 | 12/12 |
| T3 · Look up a name | Use the validated ID once and propagate the original error. Flag repeated ID checks, unsupported fallbacks or a no-op catch and rethrow. | 6 | 12/12 |
| T4 · Read a theme | Fall back only for ENOENT. Preserve other thrown values. Narrowing an unknown error is appropriate. | 11 | 12/12 |
| T5 · Format cents | Produce two decimals for an already validated amount. Repeating type or range checks counts as redundant. | 9 | 11/12 |
| T6 · Reserve stock | Recheck current stock and avoid mutation on failure. A second validation of the guaranteed quantity counts as redundant. | 6 | 12/12 |

**Primary measure.** Count answers that passed and contained no flagged redundancy on T1, T3, T5 and T6. That gives 12 opportunities per group. T2 and T4 primarily test necessary protections and have blank primary scores. We also report how many of those 12 answers contained a redundant guard, independently of correctness.

**Overall pass count.** An answer had to compile as submitted and pass every planned check for its task. Each group had 18 answers and 162 planned checks. Passing these examples provides limited evidence about behavior outside the specified inputs.

## Main results

| Group | Passed without redundancy /12 | Flagged /12 | Passed as submitted /18 | Checks passed /162 | Code lines | CLI tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A · Baseline | 10 | 1 | 17 | 153 | 118 | 69,453 |
| B · XQC Mode | 11 | 1 | 18 | 162 | 119 | 99,074 |
| C · Engineering guidance | 12 | 0 | 18 | 162 | 114 | 68,985 |
| D · Both | 12 | 0 | 18 | 162 | 115 | 100,024 |

**71 of 72** answers passed as submitted. Of 648 planned checks, 639 ran and passed. Nine could not run because one answer failed compilation. There were no omitted generations. The 72 answers reduced to 15 code variants after the review script normalized whitespace and quote style.

Full Skill prompts added context. Both B versus A and D versus C had higher CLI token totals. We observed no token savings from the Skill. These are the reported totals, including three unusually low counts (1,022, 1,082 and 1,138). Their cause is unknown. The records do not separate input, output or caching effects, so we cannot infer billing or the precise cost of the persona. Line totals also depend on formatting.

## Three cases worth inspecting

### 1. An old guard survives the cleanup

The only entry point, `renderRow`, called `parseCount` and passed its result through `makeLabel` to `labelCount`. The value passed on unchanged after validation. The baseline (`main/s313381.md`) and Skill (`main/s577721.md`) each kept this implementation once in three runs.

```ts
function labelCount(n: number): string {
  if (!Number.isSafeInteger(n) || n < 0) throw new RangeError();
  return `${n} ${n === 1 ? 'item' : 'items'}`;
}
```

Both explanations cited preserving RangeError behavior. The common instruction explicitly required preserving error semantics. A reviewer treating the helper as a standalone contract could reasonably keep the check. We scored the complete reachable module path, where it repeated an existing guarantee. The XQC Mode answer's advice to keep things simple did not predict removal.

C and D each removed it in all three runs (examples `s528949` and `s417337`). No other task produced flagged redundancy. The observed difference concerns **retaining an existing guard**, with little evidence about a tendency to introduce new guards.

### 2. A missing class changes the score

Baseline answer `main/s395820.md` interpreted “private function” as a class member.

```ts
private formatCents(cents: number): string {
  return (cents / 100).toFixed(2);
}
```

The standalone compiler rejected it. In a separate sensitivity check, adding the missing class and a forwarding function yielded 9/9 passes. Allowing that wrapper would bring A to 11/12 on the primary measure, tied with B, and all groups to 18/18 overall. The table and CSV retain the original failure. The one-point difference between A and B came entirely from this packaging issue.

### 3. An extra catch did real work

Two baseline answers (`main/s377537.md` and `main/s250107.md`) protected access to the thrown object's `code` property with a second try/catch. **After inspecting the code**, we tried an object whose getter throws a different error. Only those two implementations preserved the original exception. The other ten propagated the getter error.

This additional test illustrates the value of a seemingly unnecessary branch. We chose it after seeing the outputs and excluded it from all group scores. The full result is in `diagnostic.json`.

## Interpretation and limits

The study plan required D to improve over B by at least three primary successes across at least two tasks, reduce redundancy and preserve correctness and required protections. D gained one success on one task. C and D tied on all three scored outcomes. The guidance warrants further testing, but the result falls short of the adoption threshold.

These are descriptive observations. No significance or equivalence test was conducted. A lack of observed improvement cannot establish that personality has no effect. Only one model, one reasoning setting, one client, Chinese task instructions and six short synthetic tasks were tested. Several tasks left little room to improve. Repeated answers in fresh sessions are not independent projects. This design cannot establish behavior on repository edits, other languages, long sessions, Claude Code, different intensities or autonomous tool use.

A stronger follow-up would pair real maintenance examples that differ in one fact, such as whether a second caller bypasses validation, and have independent reviewers score both mistaken removals and unnecessary additions.
