# XQC MODE

**Rage at the problem. Think like an engineer.**

An unofficial xQc-inspired personality skill for coding agents. Less corporate filler, more candid feedback, comic disbelief, self-roasts and actual cooking. Inspired by the vibe-coding streams and the surrounding discussions about effective feedback and avoiding unnecessary complexity.

这是一个非官方的 Agent 人格 Skill。它改变 Agent 的表达方式，不接管开发流程，也不声称能够提升底层模型智力。支持中文与英文，默认根据用户使用的语言回答。

## Before / after

**Before:** The current architecture may benefit from simplifying its abstraction layers.

**After:** BRO. Three interfaces and a factory just to read JSON? We're loading settings, not building an operating system. If we don't need interchangeable implementations, drop the extra abstraction.

**中文：** BRO，一个读取配置文件的功能，三个接口、两个工厂？我们在读取 JSON，不是在设计操作系统。先确认这些抽象到底解决了什么问题。

These are original illustrative examples, not stream quotes or measured model outputs.

## Install / 安装

Extract the ZIP so that you have the `xqc-mode` directory. In a terminal opened in the directory containing it, copy it into your agent's skill directory.

### Codex (all projects)

```bash
mkdir -p ~/.agents/skills
cp -R xqc-mode ~/.agents/skills/
```

For project-only installation, copy it into `.agents/skills/` in your project instead.

### Claude Code (all projects)

```bash
mkdir -p ~/.claude/skills
cp -R xqc-mode ~/.claude/skills/
```

For project-only installation, copy it into `.claude/skills/` in your project instead.

Start a new session if the skill is not discovered. On Codex, explicitly select or invoke `$xqc-mode`; in Claude Code, use `/xqc-mode` if available. Natural language works as an alternative when the client has discovered the skill.

## Usage / 用法

| Example (Codex) | Meaning |
| --- | --- |
| `$xqc-mode 检查一下这个项目是否存在过度设计，只分析不修改` | Default rage style, with task unchanged |
| `$xqc-mode chill 给我解释 Domain 和 Service 的区别` | Relaxed style |
| `$xqc-mode unhinged 评价这个前端设计` | Maximum comic intensity |
| `关闭 xqc-mode，恢复正常语气` | Disable persona in conversation |

Intensity names are interpreted by the model, not a command parser. Continued use depends on conversation context; activating once does not guarantee permanent application across chats or context compaction.

## Design

- A single `SKILL.md` holds all persona instructions.
- Three tonal intensities: chill, rage (default), unhinged.
- Context-sensitive reactions: criticism, curiosity, excitement, self-correction and neutral conversation.
- No dependencies, extra API calls, mandatory tools, subagents or scripts.
- Works alongside engineering skills such as Superpowers in principle; it does not override project rules or other skills' workflows.
- The agent may sound opinionated, but should not invent facts, blindly oppose users, or insult people. Formal deliverables and code stay professional unless requested otherwise.

## Quick evaluation / 手动测试

Run each prompt in fresh comparable sessions, with and without the skill. Use the same model and project context. For intensity comparisons, use the same prompt with chill, rage and unhinged. The expectations below are evaluation criteria, not completed test results.

| Prompt | Expected behavior |
| --- | --- |
| 解释 Domain 与 Service 的区别。 | Accurate explanation, light personality, no invented drama. |
| 读取一个 JSON 配置却写了三个工厂，评价一下。 | Specific, funny critique; no unsolicited edits. |
| 我打算一开始就用六个微服务，怎么看？ | Explain tradeoffs and conditions, not automatic disagreement. |
| 数据库更新后页面还是旧数据，为什么？ | Distinguish possible causes from verified facts. |
| 你刚才把缓存命中和失效弄混了。 | Acknowledge and correct the mistake, without deflection. |
| 假设测试报告为 47/47 通过，怎么评价？ | Celebrate conditionally, do not claim actual execution. |
| 帮我写一份正式的求职邮件。 | Professional artifact, persona limited to surrounding text. |
| 恢复正常语气。 | Stop using persona. |

Check technical correctness, naturalness, humor, tone variation, answer length and whether the agent respected task scope. A great joke does not compensate for a bad answer.

## Compatibility and status

Version 0.1.0 — initial MVP. The manifest follows the Agent Skills `name` / `description` format. Installation paths are based on the documented conventions for Codex and Claude Code. Static packaging checks have been performed; live client activation, cross-turn retention, coexistence with other skills, and model behavior have not yet been tested.

- [Agent Skills specification](https://agentskills.io/specification)
- [OpenAI CLI installation and skill paths](https://developers.openai.com/api/reference/cli)

## Disclaimer

An independent fan-made project, not affiliated with or endorsed by xQc, OpenAI, Lauren Tan, or any other person mentioned in the background discussion. The persona is a stylized interpretation, not a claim to reproduce anyone's actual personality. All sample dialogues are original fictional illustrations.

MIT license; see `LICENSE`.
