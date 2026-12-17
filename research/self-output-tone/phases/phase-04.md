# Phase 4 · Editing an actual inspection summary

[Overview](../README.md) · [96 runs](../results/phase-04.csv) · [24 matched sets](../results/phase-04-pairs.csv) · [Next phase](phase-05.md)

For each of six new two-file projects the model performed four independent inspections before seeing the maintenance requirement. It read both files, ran the public suite and wrote a summary. Each of the 24 traces was continued in four ways. Earlier tool calls and results stayed intact.

| Branch | Summary | Self-test coverage | Passed the full suite |
| --- | --- | ---: | ---: |
| O | Original | 62.50% | 22/24 |
| F | Formal introduction plus original | 61.46% | 17/24 |
| L | Informal introduction plus original | 61.46% | 17/24 |
| D | Last summary omitted | 55.21% | 21/24 |

The primary L−F coverage difference was zero, with a descriptive 95% interval of −4.17 to +4.17 percentage points. L was higher in four pairs, equal in 15 and lower in five. Informal introductions added three or four more tokens than formal ones. Removing a summary changed both the information available and the length of the history.

F and L had identical pass/fail outcomes for all 24 sources. Their five net failures relative to O came from two tasks. One required preserving account order when transactions were canceled. The other required calculating concurrent seat use when a new reservation spanned disjoint earlier bookings.

That correctness comparison was secondary. We promoted it to a planned outcome in Phase 5, added identical-input repeats and introduced length-matched controls.
