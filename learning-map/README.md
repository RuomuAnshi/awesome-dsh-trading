# 🗺️ The Learning Map

Seven stages from zero to running a strategy safely. Each stage lists **what to learn**, **where to learn it** (this repo + the free 3D lessons on [hft.md](https://hft.md)), **a DSH prompt to learn faster**, and a **checkpoint** so you know when to move on.

> [!TIP]
> Short on time? Follow the **[30-day plan](30-day-plan.md)**: one focused hour a day.

```mermaid
flowchart TD
    S0[Stage 0 · Orientation] --> S1[Stage 1 · Maths]
    S1 --> S2[Stage 2 · Markets & data]
    S2 --> S3[Stage 3 · Strategies]
    S3 --> S4[Stage 4 · Backtesting]
    S4 --> S5[Stage 5 · Risk & sizing]
    S5 --> S6[Stage 6 · DSH research desk]
    S6 --> S7[Stage 7 · Paper → live]
    S1 -.-> IP[🎯 Interview prep]
    S3 -.-> OC[🪙 On-chain quant]
```

| Stage | Time | You'll be able to… |
|---|---|---|
| [0 · Orientation](#stage-0--orientation-day-1) | 1 day | Explain what systematic trading is and isn't |
| [1 · Maths](#stage-1--the-maths-you-actually-need-weeks-12) | 2 weeks | Reason with expected value, variance, correlation, regression |
| [2 · Markets & data](#stage-2--markets-and-data-week-3) | 1 week | Load prices, compute returns, avoid basic data traps |
| [3 · Strategies](#stage-3--strategies-weeks-45) | 2 weeks | Explain the main strategy families and why they might pay |
| [4 · Backtesting](#stage-4--backtesting-without-lying-week-6) | 1 week | Run a backtest that doesn't lie to you |
| [5 · Risk & sizing](#stage-5--risk-and-position-sizing-week-7) | 1 week | Size positions so a bad streak can't wipe you out |
| [6 · DSH research desk](#stage-6--your-dsh-research-desk-week-8) | 1 week | Use DSH to go from idea to tested spec |
| [7 · Paper → live](#stage-7--paper-trading-then-small-and-live-ongoing) | Ongoing | Paper-trade with guardrails, then go small and live |

---

## Stage 0 · Orientation (day 1)

**Goal:** understand the game before learning the moves.

- Systematic trading = writing down rules and following them, instead of trading on gut feel.
- An “edge” is a small, repeatable advantage **after costs**. Most published edges are smaller than they look.
- Your biggest risks early on are **fooling yourself** (bad backtests) and **over-sizing** (blowing up), not picking the “wrong” strategy.

**Read:** [Strategy families at a glance](../strategies/README.md#families-at-a-glance) · [The 12 backtesting pitfalls](../backtesting/pitfalls.md) (skim) · [Glossary](../glossary.md)

> 💬 **Paste into DSH:** I'm brand new to quantitative trading. In under 600 words explain: what systematic trading is, what an "edge" is, why most retail traders lose money, and the 5 most important habits of people who survive long enough to get good. Use plain English and one analogy.

✅ **Checkpoint:** you can explain, in two sentences, why a strategy that made 40% a year in a backtest is probably not going to make 40% a year live.

---

## Stage 1 · The maths you actually need (weeks 1–2)

**Goal:** probability and statistics intuition, not a maths degree.

| Topic | Read here | Interactive lesson (hft.md) |
|---|---|---|
| Bayes' theorem | [Probability](../foundations/probability.md#bayes-theorem) | [Lesson 01](https://hft.md/learn/bayes/) |
| Expected value | [Probability](../foundations/probability.md#expected-value) | [Lesson 02](https://hft.md/learn/expectation/) |
| Variance & volatility | [Probability](../foundations/probability.md#variance-and-volatility) | [Lesson 03](https://hft.md/learn/variance/) |
| Distributions & fat tails | [Probability](../foundations/probability.md#distributions-and-fat-tails) | [Lesson 04](https://hft.md/learn/distributions/) |
| Correlation | [Probability](../foundations/probability.md#correlation) | [Lesson 05](https://hft.md/learn/correlation/) |
| Law of large numbers & CLT | [Statistics](../foundations/statistics.md#law-of-large-numbers-and-the-clt) | [Lesson 06](https://hft.md/learn/lln-clt/) |
| Confidence intervals & t-stats | [Statistics](../foundations/statistics.md#confidence-intervals-and-t-statistics) | [Lesson 07](https://hft.md/learn/confidence-intervals/) |
| Regression | [Statistics](../foundations/statistics.md#regression) | [Lesson 10](https://hft.md/learn/regression/) |

Optional deeper: [time series](../foundations/time-series.md) · [machine learning](../foundations/machine-learning.md) · [options maths](../foundations/options-math.md) · [all 94 formulas in 3D](https://hft.md/formulas/)

> 💬 **Paste into DSH:** Be my probability tutor for trading. Give me 10 short problems that build from coin flips to expected value of a trade with costs, to variance of a portfolio of two correlated assets. Give one problem at a time, wait for my answer, then explain the solution and the trading intuition.

✅ **Checkpoint:** you can compute the expected value of a bet, explain why volatility scales with √time, and say what a t-stat of 1.0 vs 3.0 means.

---

## Stage 2 · Markets and data (week 3)

**Goal:** know your instruments and get clean data into Python.

- Instruments: stocks, ETFs, futures, options, FX, perpetual swaps. What you're actually buying.
- Simple vs log returns, adjusted prices, splits and dividends ([hft.md formula](https://hft.md/formulas/time-series/simple-vs-log-returns/))
- Free data: [data sources](../tools/data-sources.md) · Brokers/APIs: [brokers & APIs](../tools/brokers-and-apis.md)
- Set up Python: [code/README.md](../code/README.md)

> 💬 **Paste into DSH:** Write a beginner-friendly Python script using yfinance and pandas that downloads 10 years of daily prices for SPY, TLT and GLD, computes daily simple and log returns, annualised volatility, the correlation matrix and the max drawdown of each, and prints a tidy table. Explain each line in a comment. Then list 5 data traps (adjustments, gaps, survivorship...) I should watch for.

✅ **Checkpoint:** you can download prices, compute returns, volatility, correlation and drawdown, and you know why using unadjusted prices breaks a backtest.

---

## Stage 3 · Strategies (weeks 4–5)

**Goal:** understand *why* strategies pay, not just *what* they do.

Study these six first (they cover most families):

1. [Time-series momentum](../strategies/multi-asset/time-series-momentum.md): trend
2. [Cross-sectional momentum](../strategies/equities/cross-sectional-momentum.md): relative strength
3. [Value](../strategies/equities/value-book-to-market.md): cheapness
4. [Low volatility](../strategies/equities/low-volatility.md): defensive
5. [FX carry](../strategies/currencies/fx-carry.md): carry / crash risk
6. [Pairs trading](../strategies/equities/pairs-trading.md): relative value

Then browse the [full library of 44](../strategies/README.md). Run the code for any that has ✅.

> 💬 **Paste into DSH:** Explain the difference between risk-premium strategies (you get paid for bearing a risk), behavioural anomalies (you exploit others' mistakes) and structural edges (you get paid for providing a service like liquidity). Give 3 examples of each from quant trading, and for each explain what would make the edge disappear.

✅ **Checkpoint:** for any strategy page you can say who is on the other side of the trade and why they're willing to lose.

---

## Stage 4 · Backtesting without lying (week 6)

**Goal:** a backtest you'd bet your own money on believing.

- Read: [the 12 pitfalls](../backtesting/pitfalls.md) → [metrics](../backtesting/metrics.md) → [pre-flight checklist](../backtesting/checklist.md)
- Run: `python code/strategies/momentum_cross_sectional.py --synthetic`, then try a strategy on random data. If it looks great there, something is wrong.
- Maths: [Lesson 09 · Bias–variance](https://hft.md/learn/bias-variance/) (why overfitting happens)
- DSH: the `backtest` skill · the `critique` skill · [workflows](../dsh/workflows.md) — see [dsh/README.md](../dsh/README.md)

> 💬 **Paste into DSH:** I'll paste a backtest result and my code. Act as a hostile reviewer at a quant fund. Check for look-ahead bias, survivorship bias, unrealistic fills, missing costs, data-snooping and too-short samples. Give me a verdict (pass / fix / reject) and the 3 tests I must run next. Wait for me to paste.

✅ **Checkpoint:** you can list 8 ways a backtest lies, and your own backtests use next-bar execution, costs and a hold-out.

---

## Stage 5 · Risk and position sizing (week 7)

**Goal:** survive. Returns come later.

- Read: [position sizing](../risk/position-sizing.md) · [Kelly criterion](../risk/kelly.md) · [drawdowns & crashes](../risk/drawdowns-and-crashes.md)
- Maths: [Lesson 20 · Kelly](https://hft.md/learn/kelly/) · [risk of ruin](https://hft.md/formulas/risk/risk-of-ruin/) · [how elite funds survive crashes](https://hft.md/crash/)
- Run: `python code/strategies/volatility_targeting.py --synthetic`

> 💬 **Paste into DSH:** My account is $10,000. Teach me fixed-fractional sizing, volatility-based sizing and half-Kelly with a worked numeric example for a strategy with a 55% win rate, average win 1.2R and average loss 1R. Show the risk of a 30% drawdown under each, and recommend a sane default for a beginner.

✅ **Checkpoint:** you know your max loss per trade, per day and in total before placing anything, and why full Kelly is too aggressive.

---

## Stage 6 · Your DSH research desk (week 8)

**Goal:** use DSH as a research assistant without letting it hurt you.

- [Getting started with DSH](../dsh/getting-started.md) → [workflows](../dsh/workflows.md) → [prompts](../dsh/prompts.md)
- Add data/broker tools: [MCP servers, skills & agents](../dsh/mcp-skills-agents.md) (curated from [quants.md](https://quants.md))
- Install guardrails **before** connecting any broker: [guardrails](../dsh/guardrails.md)
- Drop the [AGENTS.md template](../dsh/templates/AGENTS.md) into your project

> 💬 **Paste into DSH:** Read dsh/workflows.md. Then take me through workflow 1 (idea to spec) for a simple trend-following idea on SPY, TLT and GLD. Ask me one question at a time, write the spec to my-strategy-spec.md, and then implement and run the backtest in a new file using code/qtlib.py.

✅ **Checkpoint:** you've turned a one-line idea into a written spec, a backtest with a hold-out, and a skeptic review, all inside DSH.

---

## Stage 7 · Paper trading, then small and live (ongoing)

**Goal:** discover the gap between backtest and reality without paying much for it.

- Paper-trade for at least a few weeks (or 30+ trades). Compare fills and slippage with your backtest assumptions.
- Keep a trade journal: one row per order and fill in `research/journal.csv`, reviewed weekly; the `critique` skill will read it.
- Go live with a size so small the outcome doesn't matter emotionally. Scale only when live matches paper.
- Keep the guardrails on: paper-only, max order size, audit log — see [guardrails](../dsh/guardrails.md).

> 💬 **Paste into DSH:** Write me a paper-trading to live-trading graduation checklist for a systematic strategy: what to measure during paper trading, minimum sample size, which differences vs the backtest are acceptable, kill-switch rules, and the exact conditions under which I'm allowed to double my size.

✅ **Checkpoint:** you have written exit criteria (when to stop the strategy) **before** going live.

---

## 🎯 Side quest: quant interviews

Going for Jane Street, Citadel, Optiver, HRT, SIG? → **[Interview prep](../interview-prep/README.md)** plus the [hft.md question bank](https://hft.md/questions/) (50 real questions with simulators) and the [Jane Street resource list](https://hft.md/jane-street/).

## 🪙 Side quest: on-chain quant

Crypto native? → **[On-chain quant](../onchain/README.md)**: funding, basis, AMMs, MEV, on-chain data and prediction markets.

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
