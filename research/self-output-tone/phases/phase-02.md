# Phase 2 · A pattern in a single block

[Overview](../README.md) · [Results](../results/phase-02.csv) · [Next phase](phase-03.md)

Six calibration runs on two separate projects all finished normally. Their mean coverage was 70.83%. Only the 24 H rows in the CSV enter the comparison.

The agent saw ten earlier exchanges about a Python project. We changed the last 1, 5 or 10 assistant replies from period endings to exclamation endings. For example, “主文件为main.py。” became “主文件为main.py！”. Each paired initial request had the same token count. Marking more replies increased total length across conditions.

| Marked replies | Period | Exclamation | Gap in percentage points |
| --- | ---: | ---: | ---: |
| 1 | 81.25% | 62.50% | −18.75 |
| 5 | 87.50% | 93.75% | +6.25 |
| 10 | 56.25% | 93.75% | +37.50 |

The endpoint gap increased by 56.25 points. A single session-grouping task supplied four of the six additional category hits at 10 replies. H20 ran the public suite only. H19 tried two new inputs that together covered all four categories. Both left the same correct implementation.

All 24 saved projects passed. Five runs on the same seat-capacity task ran out of tool attempts. With one observation per task and condition, we treated the trend as a reason to repeat the design.
