# Limits on interpretation

[Study overview](README.md) · [Findings](FINDINGS.md)

1. **The treatment is specific text.** No independent reader panel established that the variants changed only perceived tone. Punctuation, phrasing and layout can also change perceived certainty, completion, salience or naturalness. Equal token counts remove one difference. They leave others.
2. **Replay only tests part of the feedback hypothesis.** The first three phases used constructed histories. Later phases used authentic inspection summaries, followed by one controlled edit. A self-reinforcing style across a long autonomous session remains untested.
3. **Replication has a small base.** Many runs share a task and sometimes the exact history. The two old tasks in Phase 5 were chosen because they drove an earlier difference. Regression to the mean is plausible. Fresh tasks are reported separately.
4. **Measurement can saturate.** Phase 3 had universal final test success. In Phase 5 two tasks were near ceiling and one near floor. Hidden tests are finite. Passing them does not establish general correctness. Edits, branch counts and tool calls cannot determine whether a design was appropriate.
5. **Secondary patterns need new tests.** We examined multiple outcomes and contrasts. We did not adjust for multiple comparisons. Labels such as “neutral” describe an intended style. None of the findings establishes equivalence or a general advantage for any style.
6. **Execution varies.** The local and hosted pilots differ in model, limits and tool support. Hosted model sampling, scheduling, caching and backend changes can create variation. The data capture Chinese-language interactions and small synthetic Python tasks.
7. **Source text can be wrong.** In Phase 4, G21 described the amount as the second column instead of the third. Its original wording was preserved, including in the Phase 5 replay. Excluding it changed the Phase 4 coverage contrast to −0.35 points and the Phase 5 main correctness contrast to +3.47 points. Both checks are post hoc.

## What would make a stronger follow-up?

Choose one contrast before sampling. Use several independently rated paraphrases, keep facts and completion cues fixed and select new tasks of intermediate difficulty on a separate calibration set. Keep identical-input repeats. For a long-run feedback claim, manipulate whether naturally generated messages are retained or rewritten after each turn, with the same underlying workspace and external evidence.
