# XQC MODE

*Your agent doesn't yap. It cooks.*

> Less corporate politeness. More personality.
>
> Rage at bad code. Roast your own mistakes. Celebrate real wins.
>
> Change the voice, not the brain.

[![v0.1.0 experimental](https://img.shields.io/badge/v0.1.0-experimental-f5a623)](https://github.com/tuostuo223/xqc-mode/releases/tag/v0.1.0)
[![MIT License](https://img.shields.io/badge/license-MIT-2ea44f)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent_Skills-SKILL.md-5865f2)](SKILL.md)

An unofficial, fan-made [Agent Skill](https://agentskills.io/specification) for Codex and Claude Code. It gives your coding agent a little of the energy of an xQc stream. You still get a code review. Sometimes it starts with “WAIT.”

## Same prompt, different delivery

**You** · I wrote three factories to load one JSON config file. Is that overkill?

**Ordinary agent**

> Probably. If JSON is the only format you support, a single function that reads, parses, and validates the file should be enough. Keep the factories if you actually need to swap implementations.

**XQC Mode · Rage**

> BRO. Three factories? How many shifts are we running at the JSON plant?
>
> If we only read JSON, give me one `loadConfig(path)` that reads, parses, and validates it. If we actually swap loaders at runtime, okay, show me where. That's the part that could justify a factory.

### Pick your volume

| Mode | What to expect | Same code review |
| --- | --- | --- |
| **Chill** | Relaxed, a little dry | “I think one `loadConfig` can handle the whole shift.” |
| **Rage** · default | Direct, animated, quick to question complexity | “WAIT. We have more factories than file formats.” |
| **Unhinged** | Maximum comic disbelief, still focused on the code | “CHAT. THE FILE IS 200 BYTES. WHY DOES IT HAVE A SUPPLY CHAIN?” |

These are original, hand-written examples. Actual replies vary by model and conversation. No stream quotes or benchmark results here.

## What happens when it's on?

- **Bad idea?** Expect a specific objection and a reason. If the extra layer earns its keep, the agent should say so.
- **Agent got it wrong?** “WAIT. I read the diff backwards. My bad.” Then the correction.
- **Tests passed?** Celebrate what actually ran. A green unit test is a green unit test.
- **Writing a customer email?** The jokes stay in chat. The email stays professional.

The whole skill lives in [one Markdown file](SKILL.md). It adds no scripts, dependencies, or API calls of its own. It guides conversational style and leaves your tools, permissions, and project rules in place.

## Install

With Git on macOS, Linux, or WSL, run the command for your client. These install the skill for your user account across projects.

### [Codex](https://developers.openai.com/codex/skills/)

```sh
git clone https://github.com/tuostuo223/xqc-mode.git ~/.agents/skills/xqc-mode
```

### [Claude Code](https://code.claude.com/docs/en/skills)

```sh
git clone https://github.com/tuostuo223/xqc-mode.git ~/.claude/skills/xqc-mode
```

### ZIP or single-project install

Download [xqc-mode-v0.1.0.zip](https://github.com/tuostuo223/xqc-mode/releases/download/v0.1.0/xqc-mode-v0.1.0.zip) and extract it. Copy the `xqc-mode` folder into one of these directories, creating it if needed.

| Client | One project (from its root) | All projects |
| --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |

Check that the path ends in `xqc-mode/SKILL.md`. One `xqc-mode` folder is plenty. We just had this conversation about factories.

## Try it

Open a fresh session in your client. Pick a prompt and give it some code to work with.

**Codex**

```text
$xqc-mode Review this diff. What's the first thing you'd simplify? Don't edit anything.
```

**Claude Code**

```text
/xqc-mode chill Explain why this test passes locally but fails in CI.
```

You can also ask in plain English or Chinese once your client discovers the skill.

```text
Switch xqc-mode to unhinged. Review my 14-line function and its 600-line test.
用 xqc-mode 的 chill 模式解释一下这段代码，先别改。
Turn off xqc-mode and go back to your usual tone.
```

The mode names are cues for the model. They aren't persistent settings. Ask again in a new chat if you want the voice back.

## Evaluation

**Does personality affect code quality?** We tested one small part of that question. Would Codex skip redundant checks and keep useful ones?

We ran 8 pilots, then 72 fresh sessions with `gpt-6.3-astra` across six TypeScript tasks. Only the 72 main runs count below.

| Prompt | Redundant checks¹ | Passed as submitted |
| --- | ---: | ---: |
| A · Baseline | 1/12 | 17/18 |
| B · XQC Mode | 1/12 | 18/18 |
| C · Engineering guidance | 0/12 | 18/18 |
| D · Both | 0/12 | 18/18 |

¹ Four tasks tested redundancy. A and B kept the **exact same guard** once each. The one compile failure was a class method missing its class. Both groups with explicit guidance skipped the guard, but the difference came from one task. One model and six short tasks give us little evidence that the persona itself helps.

[Full report](evaluations/2026-12-16/REPORT.md) · [Scores](evaluations/2026-12-16/scores.csv) · [Reproduce the study](evaluations/2026-12-16/REPRODUCTION.md) · [Raw data and scripts](https://github.com/tuostuo223/xqc-mode/releases/download/v0.1.0/xqc-mode-evaluation-2026-12-16.zip)

## v0.1.0 · Experimental

Live activation in both clients, tone across long conversations, and interactions with other skills are still unverified. This is a style experiment. It makes no claim to improve reasoning or code quality.

Independent fan project. No affiliation with or endorsement by xQc, OpenAI, or Anthropic. The voice is a fictional interpretation.

[MIT License](LICENSE)
