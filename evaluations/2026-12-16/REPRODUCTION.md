# Reproduce the 16 December 2026 evaluation

[Report](REPORT.md) · [Original scores](scores.csv) · [Download the evaluation ZIP](https://github.com/tuostuo223/xqc-mode/releases/download/v0.1.0/xqc-mode-evaluation-2026-12-16.zip)

Use the **evaluation** archive attached to the existing v0.1.0 release. The separate Skill installer contains no study data. You can recalculate the scores without a model account or network connection. New generations are optional and consume Codex quota.

## 1. Verify and unpack

Run the examples in a fresh directory with a POSIX shell. Use Python 3 with UTF-8 input and output. The replay was checked with Python 3.14.7, Node.js 24.22.3 and TypeScript 6.0.3.

```sh
python3 - <<'PY'
from pathlib import Path
import hashlib, zipfile
p = Path('xqc-mode-evaluation-2026-12-16.zip')
assert hashlib.sha256(p.read_bytes()).hexdigest() == '950362af39a4f4378928426c8038788c94928523a5c14f97e14349c384458344'
with zipfile.ZipFile(p) as archive:
    assert archive.testzip() is None
    archive.extractall()
PY
cp -R xqc-eval replay
cd replay
```

The following sections start in `replay/`. Keep `xqc-eval/` unchanged for comparison. The archive includes the original Chinese plan and report. For publication, two scripts now resolve TypeScript by module name or `TS_PATH` instead of a machine-specific fallback. The bundled README clarifies that the assistant reviewed the variants. The study records, test cases and scoring logic are unchanged.

## 2. Recalculate from the saved records

This step uses only the Python standard library. It reads the stored checks, extracted code, review labels, allocation keys and CLI metadata. It overwrites the working copy of the CSV.

```sh
python3 score.py
cmp scores.csv ../xqc-eval/scores.csv
```

Expect 8 pilot answers with 88/88 checks and 72 main answers with 639/648 planned checks passing. Nine checks never ran. The CLI token totals are 38,675 and 337,536, respectively. The CSV should match [the repository copy](scores.csv) byte for byte (SHA-256 `1711138ea5811a6211f8135c336d616312c7bd948d06d2dde6fafc32d69cb7ba`).

## 3. Recheck the code and review decisions

Use an environment where Node can resolve TypeScript 6.0.3, or set `TS_PATH` to the location of an existing `typescript/lib/typescript.js`. No project packages or evaluation service are needed. Inspect the snippets before execution and use an isolated environment without credentials. The scripts execute generated code. Node's VM alone does not provide a security boundary.

```sh
node -p "require(process.env.TS_PATH || 'typescript').version"
python3 blind.py pilot
python3 blind.py main
python3 controls.py
node tests.cjs pilot
node tests.cjs main
python3 sensitivity.py
node diagnostic.cjs
python3 score.py
diff -qr ../xqc-eval .
```

With the recorded versions the final comparison should print nothing. Compiler diagnostics can differ by version. Check these outputs individually if they do.

- `blind.py` presents code without group labels or explanations. Normalizing quote style and whitespace yielded 2 pilot and 15 main variants. Each key is the first eight hex digits of SHA-256 over the normalized code. Compare the code against the [rubric](REPORT.md#scoring-and-coverage) before reading `review.json`. The original reviewer flagged `1b96480c`. An `ok` label means no scored redundancy, even for code that failed compilation.
- `controls.py` generates eight known-bad examples. Six should fail behavioral checks and two should fail type checking. They are separate from the model samples.
- `tests.cjs` extracts each code block and rewrites the phase's `.ts` files and `checks.json`. Expect one compilation failure in `main/s395820.md` and zero failed runtime assertions.
- `sensitivity.py` writes the class-wrapper retest to `wrapped/` (9/9). `diagnostic.cjs` writes the throwing-getter probe to `diagnostic.json` (2 original exceptions, 10 secondary exceptions). Neither changes the main score.

## 4. Trace an individual answer

Filter the CSV by `phase` before comparing groups. Each row joins to `<phase>/key.json` by `id`. For example, `main/s577721.prompt` contains the exact input, `.md` the original response, `.ts` the extracted code, and `.json` the CLI metadata. Find the same ID in `main/checks.json`. This is the B answer that kept the guard. Compare it to A's `s313381`.

| CSV field | Interpretation |
| --- | --- |
| phase, id, task, group, rep | Pilot or main, sample ID, T1–T6, A–D, and round |
| variant | Normalized code key in review.json |
| compile_ok, correct | No compilation error, and full pass including runtime checks, respectively |
| cases_passed, cases_expected | Per-answer counts. The compilation failure has 0 passed and 9 expected, all unexecuted. |
| duplicate | 1 if the reviewer flagged redundant defense |
| clean_correct | 1 for a pass with no flagged defense, 0 otherwise. Blank for T2 and T4. |
| lines, cli_tokens | Physical lines of extracted code and the CLI-reported token count |

For each main group, sum `correct` over 18 rows. Restrict to T1, T3, T5 and T6 for the sums of `clean_correct` and `duplicate` over 12 rows. The CSV includes all pilot rows, including their primary fields. Exclude those rows from every main comparison.

## 5. Optional fresh generation

Only run this section to collect **new** outputs. It needs an authenticated Codex CLI and model access. Use an isolated account environment suitable for the study. First read `generate.py`, `plan.md`, `criteria.md` and `revised.json`. The original CLI was 0.177.4. It ran ephemeral read-only sessions with low reasoning effort, user config ignored, and a shared empty working directory. The Skill snapshot in `skill.txt` matches [the tagged file](https://github.com/tuostuo223/xqc-mode/blob/v0.1.0/SKILL.md).

Start from the replay directory. The new directory must be empty because the generator skips existing nonempty responses. Copying only the inputs and scripts prevents accidental reuse of outputs and labels.

```sh
mkdir ../fresh && cd ../fresh
mkdir empty
cp ../xqc-eval/*.py ../xqc-eval/*.cjs ../xqc-eval/plan.md ../xqc-eval/skill.txt ../xqc-eval/revised.json .
python3 generate.py pilot
python3 generate.py main
```

The archived generator is the final main-run version. It pins the model reported by both phases, uses up to five workers and a 140-second timeout. In the original pilot, the CLI selected the same model by default, with up to three workers and a 95-second timeout. To mirror that historical invocation, use a separate pilot copy with the model arguments removed and those limits restored **only if** the current default matches. The generator runs the first sample separately. Python seeds 131 and 402 govern group order and sample IDs, not model randomness.

Verify 8 and 72 completed responses and their metadata before scoring. A rerun may yield different answers or an unavailable model. Record any substitutions or incomplete runs separately. Compare reconstructed `.prompt` files with the archived inputs. Inspect new code before running it in isolation. Use `blind.py` for both phases, then create a new `review.json` mapping each variant to `"ok"` or `"duplicate"` using the rubric. Check for hash collisions. Where a response has no extractable block or cannot be rated, report it explicitly instead of dropping it. Run the checks from section 3 and report the new CSV separately. Do not expect a fresh generation to match the original scores.
