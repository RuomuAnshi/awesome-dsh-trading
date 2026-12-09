<sub>[DSH for trading](README.md)</sub>

# 🛡️ Guardrails: keep the agent on paper until you say otherwise

AI agents connected to brokers are powerful and can make expensive mistakes fast. Set up guardrails **before** you connect any tool that can place orders.

## The principles

1. **Read-only first.** Start with data-only MCP servers. Add trading tools later.
2. **Paper by default.** Live trading should require a deliberate, explicit switch.
3. **Hard limits in code, not in prompts.** A prompt can be ignored or misunderstood; a `tools.guard()` denial can't.
4. **Ask before every broker call.** At least until you trust the setup.
5. **Log everything.** Every order the agent sends and every broker reply, append-only.
6. **No secrets in code or chat.** Use environment variables.
7. **Separate account.** If you go live, use a dedicated sub-account with a small balance and no withdrawal permissions for API keys.

## DSH equivalents

| Claude Code hook | DSH mechanism | Status |
|---|---|---|
| `paper-only-guard` (blocks order tools without a live flag) | `ctx.tools.guard()` denying broker write tools unless `TRADING_LIVE=1` | Phase 2 Host plugin |
| `max-order-size` (notional cap) | `ctx.tools.guard()` checking `notional <= cap` from plugin `Config` | Phase 2 |
| `market-hours-guard` | `ctx.tools.guard()` + session clock context | Phase 2 |
| `api-key-leak-guard` | `ctx.tools.guard()` on `write`/`edit`/`pwsh` scanning for secret patterns | Phase 2 |
| `trade-audit-log` | append-only file via a `tools/result` observer | Phase 2 |
| `lookahead-bias-check` | `critique` skill + `backtest` skill checklist (text-level) | Available now |
| `broker-ask-first` setting | approval policy (`ask the user for approval`) for broker tools | Session setting |
| `pre-trade-checker` agent | fresh `subagent` running the `critique` skill before any order | Available now |

Phase 1 (this repo as shipped) relies on the last two rows plus the safety rules in `AGENTS.md`: the preset grants **no broker tools at all**, so there is nothing to guard until you deliberately add an MCP broker bundle. Install that bundle only after reading the money-risk tags in [mcp-skills-agents.md](mcp-skills-agents.md) and, ideally, after Phase 2 guards exist.

> [!WARNING]
> No guardrail is perfect. Never connect an account holding money you can't afford to lose to an autonomous agent.

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](README.md)**

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · educational only, not financial advice</sub>

</div>
