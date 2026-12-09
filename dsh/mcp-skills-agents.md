<sub>[DSH for trading](README.md)</sub>

# 🧩 Skills, tools & agents for trading in DSH

DSH has the same four levers as Claude Code, with different names: **skills** (packaged know-how in `.dsh/skills/`), **tools** (MCP servers and built-in capabilities), **subagents** (independent reviewers), and **preset plugins** (guards and policies). This repo ships read-only by default; every component below is tagged by what it can do with your money.

**Money tags:** 🟢 Read-only · 🟡 Paper first · 🔴 Can trade live

> [!IMPORTANT]
> Install [guardrails](guardrails.md) **before** anything tagged 🔴.

---

## 📡 Data MCP servers (start here: all read-only)

Connect one with a configuration-only bundle: a `package.json` declaring `dsh.bundle.patch` plus a `cordis.patch.yml` that inserts `@deepseek-ai/dsh-mcp-client` with `serverName`, `transport` (`streamable-http` or `stdio`), `url`/`command`, and `failOnStartupError: true`. Verify by calling a `mcp__<serverName>__<tool>` tool. Never put keys in the patch file — reference existing credentials with Loader `!!js` expressions or environment variables.

| Server | What you get | Tag |
|---|---|---|
| [Alpha Vantage MCP](https://quants.md/mcps/alpha-vantage-mcp/) | Stocks, options with Greeks, fundamentals, FX, crypto, indicators, macro; free key | 🟢 |
| [Financial Datasets MCP](https://quants.md/mcps/financial-datasets-mcp-server/) | Prices, statements and filings for 30k+ tickers | 🟢 |
| [Massive (ex-Polygon) MCP](https://quants.md/mcps/mcp-massive/) | Stocks, options, FX, crypto, futures, news | 🟢 |
| [yahoo-finance-mcp](https://quants.md/mcps/yahoo-finance-mcp/) | Free Yahoo data: prices, statements, options, news | 🟢 |
| [FRED MCP](https://quants.md/mcps/fred-mcp-server/) | 800k+ macro series for regime and rates research | 🟢 |
| [SEC EDGAR MCP](https://quants.md/mcps/sec-edgar-mcp/) | Filings, XBRL financials, insider transactions | 🟢 |
| [CoinGecko MCP](https://quants.md/mcps/coingecko-mcp/) | Keyless crypto prices and markets, the easiest crypto start | 🟢 |
| [DexPaprika MCP](https://quants.md/mcps/dexpaprika-mcp/) | DEX trades, pools, tokens across 30+ chains, no key | 🟢 |
| [Bitquery MCP](https://quants.md/mcps/bitquery-mcp/) | On-chain trading analytics incl. Hyperliquid & Polymarket flows | 🟢 |
| [hedge-fund-tracker](https://quants.md/mcps/hedge-fund-tracker/) | 13F/13D filings with summaries | 🟢 |

The full catalogue (100+ MCP servers, each tagged read-only / paper / live) lives on **[quants.md](https://quants.md)**. None of these is enabled by this repo's preset.

## 🏦 Brokers & venues (paper first!)

| Venue | Notes |
|---|---|
| Alpaca (US) | Free paper account: the best place to start |
| Interactive Brokers (global) | Official connector + community servers |
| Zerodha (India) | Kite MCP: holdings, orders, quotes |
| QuantConnect | Run LEAN backtests from DSH |
| TradingView | Compile Pine Script, run indicators |
| CCXT (100+ crypto exchanges) | Keys stay local; live is opt-in with caps |
| Hyperliquid | On-chain perps |
| Polymarket / Kalshi | Prediction markets |

## 🧠 Skills shipped in this repo

| Skill | Use it to | Tag |
|---|---|---|
| `learn` (`.dsh/skills/learn/`) | Guided walk through the learning map | 🟢 |
| `explain` (`.dsh/skills/explain/`) | Plain-English strategy explanation + synthetic run + quiz | 🟢 |
| `backtest` (`.dsh/skills/backtest/`) | Idea → spec → qtlib backtest with checklist | 🟢 |
| `quiz` (`.dsh/skills/quiz/`) | 8-question interview drill | 🟢 |
| `critique` (`.dsh/skills/critique/`) | Hostile PM review against the 12 pitfalls | 🟢 |

External skill catalogues (honest-backtest, strategy-from-paper, position-sizing, …) are listed on **[quants.md](https://quants.md/skills/)**; drop any `<name>/SKILL.md` directory into `.dsh/skills/` (or `~/.dsh/skills/` for user scope) and it appears in the session catalog without a restart.

## 🕵️ Agents (specialist reviewers)

| Role | DSH form | Tag |
|---|---|---|
| backtest-skeptic | fresh `subagent` + `critique` skill | 🟢 |
| pre-trade-checker | fresh `subagent` with GO / NO-GO checklist | 🟢 |
| post-trade-reviewer | `subagent` end-of-day review | 🟢 |
| TradingAgents / ai-hedge-fund | multi-agent desks; education only | 🟡 |

> Paste into a DSH session to set up a research stack: *I want to set up DSH for trading research. My market is [US stocks / Indian stocks / crypto / prediction markets] and I want [research only / paper trading]. Using the catalogue at https://quants.md/llms.txt, recommend a minimal stack of at most 6 components (MCP servers, skills, agents, guards), explain what each does, its money-risk tag, and give me the install order with the guardrails first.*

## 🔧 Built-in DSH tools this repo uses

| Tool | Role here |
|---|---|
| `skill` | Load `learn` / `explain` / `backtest` / `quiz` / `critique` |
| `pwsh` / `bash` | Run `code/strategies/*.py`, pip, tests |
| `read` / `write` / `edit` / `glob` / `grep` | Syllabus navigation and spec/code authoring |
| `subagent` / `subagent_fork` | Independent skeptic review (`critique`) |
| `ask_user_question` | One-question-at-a-time tutoring intake |
| `web_search` / `web_fetch` | Paper lookups; prefer repo pages first |

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](README.md)**

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · educational only, not financial advice</sub>

</div>
