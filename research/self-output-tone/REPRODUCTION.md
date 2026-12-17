# Reproduce the reported comparisons

[Overview](README.md) · [CSV dictionary](results/README.md) · [Research release](https://github.com/tuostuo223/xqc-mode/releases/tag/research-v1.0)

## Quick check

From the repository root, run the following with standard Python 3.10 or later.

```sh
python3 research/self-output-tone/verify.py
```

The [checker](verify.py) reads only the nine committed CSVs. It reconstructs the main paired comparisons, checks the run counts and prints the results. It needs no model, network, credentials or third-party packages. It does not execute code written by the tested models.

## Archived experiments

Download each ZIP into a separate directory. All six include their original Chinese HTML reports under `outputs/`, the model-facing tasks, saved traces, grading data and analysis code. Each is a snapshot of its phase. Internal plan names and Chinese filenames are preserved. The local pilot also includes unused materials from an earlier proposed larger study. The blank rating forms contain no human judgments.

| Archive | Recompute from a fresh extraction, in order |
| --- | --- |
| [phase-01-qwen.zip](https://github.com/tuostuo223/xqc-mode/releases/download/research-v1.0/phase-01-qwen.zip) | `runner/summarize32.py` |
| [phase-01-flash.zip](https://github.com/tuostuo223/xqc-mode/releases/download/research-v1.0/phase-01-flash.zip) | `runner/flash_summary.py`, `runner/flash_check.py` |
| [phase-02.zip](https://github.com/tuostuo223/xqc-mode/releases/download/research-v1.0/phase-02.zip) | `runner/score2.py`, `runner/report2.py` |
| [phase-03.zip](https://github.com/tuostuo223/xqc-mode/releases/download/research-v1.0/phase-03.zip) | `runner/score3.py`, `runner/analysis3.py`, `runner/report3.py` |
| [phase-04.zip](https://github.com/tuostuo223/xqc-mode/releases/download/research-v1.0/phase-04.zip) | `runner/score4.py`, `runner/analysis4.py`, `runner/report4.py` |
| [phase-05.zip](https://github.com/tuostuo223/xqc-mode/releases/download/research-v1.0/phase-05.zip) | `runner/score5.py`, `runner/analysis5.py`, `runner/report5.py` |

Compare downloads with [SHA256SUMS.txt](SHA256SUMS.txt). On macOS, place all six ZIPs and the checksum file together and run `shasum -a 256 -c SHA256SUMS.txt`.

Use **CPython 3.12** in a disposable copy. Run each listed script from its own archive root with `python3.12 -E -s -B` followed by the script path. These commands were checked against the packaged snapshots. For example, for Phase 5 run

```sh
python3.12 -E -s -B runner/score5.py
python3.12 -E -s -B runner/analysis5.py
python3.12 -E -s -B runner/report5.py
```

Summaries and reports overwrite files in the extracted copy. The score scripts for Phases 2–5 load archived grades keyed by task and final source hash. **If grades are missing, those scripts may try to execute model-written code.** Use intact, verified archives. For a data-only check, stick to the repository checker above.

## Scope of reproducibility

The release supports offline analysis of recorded samples. A fresh inference experiment would require a suitable model, its own credentials or weights, separate output directories and a validated sandbox for untrusted code. The original execution harness uses macOS-specific isolation. Do not run generated code directly on a host containing credentials. Keep hidden answers outside the model's workspace.

Some generation scripts depend on earlier phases. For example, a fresh Phase 5 setup reads the Phase 2 reference checks and Phase 4 sources. These were copied into the recorded workflow as needed. The snapshots are sufficient to verify the archived results individually. No credentials or model weights are distributed. API aliases, sampling and execution timing can change the results of a new experiment.
