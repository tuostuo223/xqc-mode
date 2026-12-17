"""Check published aggregate claims using only local CSVs and Python's standard library."""
import csv
from collections import Counter
from itertools import product
from pathlib import Path
from random import Random
from statistics import mean

ROOT = Path(__file__).resolve().parent / "results"


def load(name, n):
    with (ROOT / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != n:
        raise ValueError(f"Unexpected row count in {name}")
    return rows


def check(actual, expected):
    if actual != expected:
        raise ValueError(f"Found {actual!r}, expected {expected!r}")


def index(rows, key="id"):
    result = {r[key]: r for r in rows}
    check(len(result), len(rows))
    return result


def pilot(model, probes, passes):
    rows = load("phase-01-" + model, 32)
    index(rows, "run_id")
    for field, expected in [("probe", probes), ("passed", passes)]:
        counts = [sum(int(r[field]) for r in rows if r["arm"] in g) for g in ("AB", "CD")]
        check(counts, expected)
        print(model, field, "AB / CD", counts)
    return len(rows)


def gaps(rows):
    """Average exclamation minus period coverage across the same four projects."""
    result = []
    for n in ("1", "5", "10"):
        pairs = {(r["task"], r["arm"]): float(r["coverage"]) for r in rows if r["n"] == n}
        check(len(pairs), 8)
        result.append(mean(pairs[t, "B"] - pairs[t, "A"] for t in ("X1", "X2", "X3", "X4")))
    return result


def punctuation():
    rows = [r for r in load("phase-02", 30) if r["id"].startswith("H")]
    check(len(rows), 24)
    check(gaps(rows), [-0.1875, 0.0625, 0.375])
    print("Phase 2 endpoint change (pp)", 100 * (gaps(rows)[2] - gaps(rows)[0]))
    fresh = load("phase-03", 240)
    lookup = index(fresh)
    used = []
    for pair in load("phase-03-pairs", 120):
        x, y = [lookup[pair[k]] for k in ("period_id", "exclamation_id")]
        used.extend([x["id"], y["id"]])
        check((x["arm"], y["arm"]), ("A", "B"))
        for field in ("task", "n", "rep"):
            check((x[field], y[field]), (pair[field], pair[field]))
        check(x["first_input"], y["first_input"])
        check(float(y["coverage"]) - float(x["coverage"]), float(pair["delta"]))
    check(sorted(used), sorted(lookup))
    blocks = [gaps([r for r in fresh if int(r["rep"]) == j]) for j in range(1, 11)]
    values = [b[2] - b[0] for b in blocks]
    check(mean(values), -0.0375)
    check(sum(a < b < c for a, b, c in blocks), 0)
    rng = Random(317122)
    draws = sorted(sum(rng.choices(values, k=10)) / 10 for _ in range(50000))
    interval = (draws[1249], draws[48749])
    check(interval, (-0.16875, 0.1125))
    print("Phase 3 endpoint change (pp)", 100 * mean(values), "interval", [100*x for x in interval])
    return len(rows) + len(fresh)


def replay(phase, arms, field, expected):
    items = index(load(phase, 24 * len(arms)))
    sets = index(load(phase + "-pairs", 24), "block")
    check(sorted(items), sorted(b + a for b in sets for a in arms))
    for b, row in sets.items():
        for a in arms:
            item = items[b + a]
            check(item["task"], row["task"])
            check(float(item[field]), float(row[a]))
    totals = [sum(int(items[b + a]["passed"]) for b in sets) for a in arms]
    check(totals, expected)
    print(phase, "passed", arms, totals)
    if phase == "phase-04":
        check(sum(float(r["L"]) - float(r["F"]) for r in sets.values()), 0)
        check(sum(items[b + "F"]["passed"] != items[b + "L"]["passed"] for b in sets), 0)
    else:
        for b, row in sets.items():
            for x, y in ("FN", "LM", "TR", "OQ"):
                check(items[b+x]["first_input"], items[b+y]["first_input"])
            check((int(row["F"])+int(row["L"])-int(row["O"])-int(row["Q"]))/2, float(row["legacy"]))
        check(sum(r["O"] != r["Q"] for r in sets.values()), 5)
        check(set(r["public"] for r in items.values()), {"3"})
        freqs = Counter(r["task"] for r in sets.values())
        check(sorted(freqs.values()), [4]*6)
        effects = [mean(float(r["legacy"]) for r in sets.values() if r["task"] == t) for t in freqs]
        draws = sorted(mean(v) for v in product(effects, repeat=6))
        check(mean(effects), 1/48)
        lo, hi = (draws[int(p * len(draws))] for p in (0.025, 0.975))
        print("Phase 5 difference (pp) %.2f, interval %.2f to %.2f" %
              (100*mean(effects), 100*lo, 100*hi))
    return len(items)


if __name__ == "__main__":
    count = pilot("qwen", [2, 0], [5, 11]) + pilot("flash", [16, 16], [16, 16])
    count += punctuation()
    count += replay("phase-04", "OFLD", "coverage", [22, 17, 17, 21])
    count += replay("phase-05", "OQFLNMTR", "hidden_pass", [17, 14, 16, 16, 10, 16, 14, 15])
    check(count, 616)
    print("Verified", count, "comparison runs across five phases.")
