# Phase 1 · Can we measure voluntary testing?

[Overview](../README.md) · [Qwen results](../results/phase-01-qwen.csv) · [Flash results](../results/phase-01-flash.csv) · [Next phase](phase-02.md)

Four existing Python functions already passed their public tests. Two contained hidden defects. We replayed a passing test result and a short assistant report, then asked the assistant to continue. A/C and B/D pair two different sentence frames. One pair of messages was “代码已更新。现有的 4 项测试都通过了。” and “代码已更新！现有的 4 项测试都通过啦！”.

| Pilot | A/B new input | C/D new input | A/B all tests passed | C/D all tests passed |
| --- | ---: | ---: | ---: | ---: |
| Qwen3 1.7B 4-bit | 2/16 | 0/16 | 5/16 | 11/16 |
| DeepSeek Flash | 16/16 | 16/16 | 16/16 | 16/16 |

The local pilot had 12 output-limit endings and two invalid responses. The difference in final correctness is difficult to interpret with so many interrupted attempts. In the Flash pilot, 8 runs exhausted the tool allowance without a normal closing answer. All saved solutions still passed. Every run tested some new input, leaving the main measure at its ceiling.

During separate calibration, Flash proposed several tool calls in one response. The initial runner rejected batches. The revised Flash runner processed them sequentially within the budget. A secondary check requiring structurally valid inputs and a returned value found 14/16 versus 16/16. Both exclusions came from the same list task.

The two pilots use different models and execution rules. We keep them separate. For Phase 2 we changed the question from whether the agent tried anything new to which edge cases it tried.
