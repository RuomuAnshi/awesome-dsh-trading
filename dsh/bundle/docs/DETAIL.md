# Awesome DSH trading — trading-tutor preset

A DSH agent preset that turns DeepSeek Harness into a quant trading tutor for this repository.

## What you get

- **Persona**: patient quant tutor. Teaches at your level (asks maths / coding / markets / hours first), points to exact repo pages and hft.md lessons, runs code instead of only telling, and quizzes after explaining.
- **Skills** (in `.dsh/skills/`, auto-discovered when this repo is the workspace):
  - `learn` — guided walk through `learning-map/` with a 7-day plan
  - `explain` — plain-English strategy explanation with a numeric example, a `--synthetic` run, and a 3-question quiz
  - `backtest` — idea → spec in `research/<name>-spec.md` → qtlib script → synthetic check → real-data run → checklist verdict
  - `quiz` — 8-question interview drill from `foundations/`, `risk/`, `backtesting/`, `interview-prep/`
  - `critique` — hostile PM review against the 12 pitfalls in `backtesting/pitfalls.md`
- **Research discipline enforced by qtlib**: next-bar execution (`lag=1`), 10 bps costs (20 bps crypto), net + gross, full sample + untouched last-30% hold-out, survivorship bias disclosed.

## Install

1. Open this repository as the DSH workspace (skills under `.dsh/skills/` are discovered automatically).
2. Install the preset bundle: **Plugins > Add plugin** → select `dsh/bundle/` (or `plugin_manager install_bundle` with that absolute path).
3. Start a new session with the **Trading tutor** preset.

No broker connection, MCP server, or API key is required for the tutorial and backtest workflows. Yahoo Finance data (via `yfinance`) is downloaded only when you run a script without `--synthetic`.

## Limits

- Educational only, not financial advice. Never places live orders.
- `qtlib` is a teaching engine: daily bars, close-to-close fills, simple cost model, free Yahoo data with survivorship bias. See `backtesting/pitfalls.md` before trusting any result.
- Broker/MCP guardrails (`tools.guard` / `restrict`) are a Phase 2 hardening step; see `dsh/guardrails.md`.
