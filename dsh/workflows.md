<sub>[DSH for trading](README.md)</sub>

# 🔁 Research workflows with DSH

A repeatable pipeline from a loose idea to a strategy you're allowed to paper-trade. Each step names the DSH skill or tool that carries it out.

```mermaid
flowchart LR
    A[1 · Idea → spec] --> B[3 · Backtest]
    P[2 · Paper → rules] --> B
    B --> C[4 · Walk-forward]
    C --> D[5 · Skeptic review]
    D -->|fix| B
    D -->|pass| E[6 · Paper trading]
    E --> F[7 · Review & journal]
    F -->|meets criteria| G[Small & live]
```

---

## 1. Idea → spec

Turn “buy stuff that's going up” into exact, testable rules: universe, signal, entry, exit, sizing, rebalance, costs, and what would prove it wrong.

> Paste into a DSH session with this repo open: *Help me turn a trading idea into a one-page strategy spec. Ask me one question at a time about: universe, signal (exact formula), entry, exit, position sizing, rebalance frequency, costs, data source, benchmark, and what result would make me reject the idea. When done, write the spec to `research/<short-name>-spec.md`.*

🧰 The `backtest` skill (`.dsh/skills/backtest/`) does this inside DSH.

## 2. Paper → rules

Read a research paper (or a viral thread) and extract exact rules, labelled assumptions and a replication plan.

> Paste into a DSH session: *I'll paste a quant research paper (or its abstract and method section). Extract: the exact trading rules, the data and universe used, the sample period, reported performance (Sharpe, returns, t-stats), every assumption I'd have to make to replicate it, the economic story for why it works, and a replication plan with an out-of-sample test. Flag anything that smells like data mining. Wait for me to paste.*

## 3. Backtest

Implement the spec with honest defaults: next-bar execution, costs, hold-out.

> Paste into a DSH session: *Read `backtesting/checklist.md` and `code/qtlib.py`. Ask me for my strategy spec (or use `research/<short-name>-spec.md` if it exists). Implement the strategy as a new script in `code/strategies/` using qtlib, run it with `--synthetic` first and then with real data, and show me the results table.*

🧰 The `backtest` skill. Run scripts with the `pwsh` tool on Windows or `bash` elsewhere.

## 4. Walk-forward

Pick parameters using only past data, step forward, repeat, and stitch the out-of-sample pieces into one curve.

> Paste into a DSH session: *Write a walk-forward optimisation in Python for a moving-average crossover strategy: train window 3 years, test window 1 year, rolling forward; at each step choose the fast/slow lengths that maximised Sharpe in the train window, then apply them to the next test window only. Stitch all test windows into one equity curve and compare it with the in-sample optimised curve. Explain the gap.*

## 5. Skeptic review

A separate, hostile reviewer, ideally a fresh DSH subagent that didn't write the code.

> Paste into a DSH session (or spawn a `subagent` with this prompt): *You are a skeptical PM at a quant fund. I will paste a strategy spec, code and results. Hunt for look-ahead, survivorship, missing costs, impossible fills, overfitting, regime dependence and hidden beta. Output: verdict (pass / fix / reject), the top 5 issues ranked by severity, and the exact tests to run. Do not be polite. Wait for me to paste.*

🧰 The `critique` skill. In DSH, prefer a fresh `subagent` for independence — it must not have written the backtest.

## 6. Paper trading

Wire the strategy to a paper account with idempotent orders, a daily-loss kill switch and logs.

> Paste into a DSH session: *Design a paper-trading setup for my daily-rebalanced strategy using a broker's paper account API (e.g. Alpaca). Include: a daily scheduler, computing target weights, diffing against current positions, idempotent order submission, a daily-loss kill switch, logging every order and fill to a CSV, and an end-of-day report. Give me the Python skeleton with clear TODOs and explain the failure modes.*

🧰 Read [guardrails](guardrails.md) first. No broker tool is enabled by the `trading-tutor` preset; connecting one is a deliberate, separate step.

## 7. Review & journal

Compare live/paper fills with the backtest, track slippage and mistakes, and write one lesson a day.

> Paste into a DSH session: *Create a trade-journal template (CSV columns + a markdown daily review) for a systematic trader: planned vs actual entry, slippage in bps, R-multiple, rule followed yes/no, mistake category, emotion, and one lesson. Then write the Python that summarises win rate, expectancy, average slippage and my 3 most costly mistakes from that CSV.*

---

## Graduation rule (write yours before you start)

> I go live only after **≥ 30 paper trades** (or 2 months), with paper Sharpe within half of the backtest, average slippage below my cost assumption, zero rule-breaks in the last 2 weeks, and with size small enough that a full kill-switch loss is less than 2% of my net worth.

> [!TIP]
> **Enjoying this?** The upstream author posts a new free quant resource almost every day on 𝕏.
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](README.md)**

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · educational only, not financial advice</sub>

</div>
