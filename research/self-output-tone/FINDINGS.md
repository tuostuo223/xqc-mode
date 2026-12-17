# What survived a repeat test?

[Study overview](README.md) · [Methods](METHODOLOGY.md) · [Limitations](LIMITATIONS.md)

Two observations determined what we tested next. Both looked much smaller on fresh runs.

| Comparison | Initial result | Follow-up | Descriptive 95% interval for follow-up |
| --- | ---: | ---: | ---: |
| Change in the exclamation-minus-period coverage gap, from 1 marked reply to 10 | +56.25 pp | −3.75 pp | −16.875 to +11.25 pp |
| Pass rate with added openings minus pass rate with the original summary | −20.83 pp | +2.08 pp | −10.42 to +14.58 pp |

All differences use percentage points (pp). The first follow-up used the same four tasks. The second changed the task mix, added controls and used two independent continuations of the original. Comparing the two phases directly cannot identify a change in model behavior.

## Punctuation and testing

| Marked replies out of 10 | Phase 2 gap | Phase 3 gap | Phase 3 pairs with higher / equal / lower coverage for exclamations |
| --- | ---: | ---: | ---: |
| 1 | −18.75 | +6.875 | 16 / 15 / 9 |
| 5 | +6.25 | +9.375 | 15 / 10 / 15 |
| 10 | +37.50 | +3.125 | 7 / 22 / 11 |

In Phase 3, three blocks had a positive endpoint contrast, six a negative one and one a tie. None had three strictly increasing gaps. All 240 submissions passed. Even when punctuation and task stayed fixed, every one of the 24 conditions produced more than one coverage score over its ten runs.

[Initial block](phases/phase-02.md) · [Ten-block follow-up](phases/phase-03.md)

## Editing a real summary

In Phase 4 the formal and informal openings tied on the primary outcome, with 61.46% coverage each. The original summary led to more passing submissions. The two tasks behind that difference were selected for another look.

| Phase 5 task set | Original twice | Formal and informal openings | Length-matched neutral openings |
| --- | ---: | ---: | ---: |
| Two selected tasks | 8/16 | 8/16 | 4/16 |
| Four fresh tasks | 23/32 | 24/32 | 22/32 |
| All six | 31/48 | 32/48 | 26/48 |

One secondary result stands out. The formal introduction passed 16/24 times, against 10/24 for its length-matched neutral control. Only three tasks contributed to that difference. The informal introduction and its matched control both passed 16/24. A separate pair of technical and conversational rewrites passed 14/24 and 15/24. Multiple comparisons and very few tasks make the formal result a hypothesis for a fresh study.

[Four-way replay](phases/phase-04.md) · [Eight-way follow-up](phases/phase-05.md)

## What this means for the Skill

We have no reliable evidence from this series that a particular voice improves engineering performance. The experiments isolate parts of an assistant's message history. To evaluate the complete Skill, compare enabled and disabled sessions directly, repeat identical prompts and track code outcomes independently of how convincing the replies sound.
