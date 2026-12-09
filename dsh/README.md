<sub>[Home](../README.md)</sub>

# 🤖 DSH for trading

This section is the DeepSeek Harness (DSH) replacement for the original `claude/` section. Same course, same `qtlib` engine; the Claude Code components map to DSH primitives.

## Mapping

| Claude Code | DSH |
|---|---|
| `CLAUDE.md` (tutor persona + rules) | `trading-tutor` preset (`dsh/bundle/`) + `AGENTS.md` in the repo root |
| `/learn` `/explain` `/quiz` | skills in `.dsh/skills/` (`learn`, `explain`, `quiz`) |
| `/backtest` | `backtest` skill → `research/<name>-spec.md` + `code/strategies/<name>.py` via `pwsh`/`bash` |
| `/critique` | `critique` skill; optionally a fresh `subagent` that did not write the code |
| MCP servers (data/brokers) | configuration-only bundle (`dsh-mcp-client`); **not enabled by default** — see [connecting data tools](mcp-skills-agents.md) |
| hooks (`paper-only-guard`, etc.) | Phase 2: `ctx.tools.guard()` / `ctx.tools.restrict()` in a Host plugin — see [guardrails](guardrails.md) |
| `Ask Claude` buttons | replaced: every strategy page, category page and the learning map end with copy-paste prompts; [prompts.md](prompts.md) has 100 more |

## Pages

- [Getting started](getting-started.md) — open the repo, install the preset, first backtest
- [Research workflows](workflows.md) — idea → spec → backtest → walk-forward → skeptic review → paper
- [Skills, tools & agents](mcp-skills-agents.md) — what each DSH component does and its money-risk tag
- [Guardrails](guardrails.md) — keep the agent read-only / paper until you say otherwise
- [100 copy-paste prompts](prompts.md) — paste into any DSH session
- [Template](templates/AGENTS.md) — copy into your own research project

## Install order

1. Clone the repo and open it as the DSH workspace — `.dsh/skills/` is discovered automatically.
2. Install the `trading-tutor` bundle from `dsh/bundle/` (**Plugins > Add plugin**, or `plugin_manager install_bundle`).
3. `python -m pip install -r code/requirements.txt`, then run one script with `--synthetic` to prove the setup.
4. Only then consider adding data/broker MCP servers, guardrails first.

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](README.md)**

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · educational only, not financial advice</sub>

</div>
