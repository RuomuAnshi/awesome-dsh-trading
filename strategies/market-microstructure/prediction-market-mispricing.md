<sub>[Strategies](../README.md) › [⚡ Market microstructure & HFT](README.md)</sub>

# Prediction-market mispricing

> **Prices are probabilities: trade when your probability is better.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Event-driven | Polymarket, Kalshi | Ask DSH to build it ↓ |

## 💡 The idea in plain English

In a prediction market a contract paying $1 if an event happens trades at the crowd's implied probability. If your well-calibrated estimate differs enough to beat fees and spread, there's expected value. Cross-venue price gaps on the same event are another, purer form of arbitrage.

## 🤔 Why might it work?

- Markets with retail participants show biases (favourite–longshot bias, slow updating to new data).

## 📐 The rules

1. Write your probability before you look at the market price.
2. Edge = your p − market price; trade only if edge > fees + spread + a safety margin.
3. Size with fractional Kelly; track calibration of all past forecasts.

## 🗂️ Data you need

- Market prices via official APIs
- Base rates, polls, models for your own estimate

## ⚠️ How it fails (read this twice)

- Overconfidence, which is the trap; measure your calibration honestly.
- Resolution and platform rules differ, so read them.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/market-microstructure/prediction-market-mispricing.md` and teach me the "Prediction-market mispricing" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/market-microstructure/prediction-market-mispricing.md` as the spec, write a complete, runnable Python backtest of "Prediction-market mispricing" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Prediction-market mispricing" strategy described in `strategies/market-microstructure/prediction-market-mispricing.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Prediction-market mispricing" strategy (`strategies/market-microstructure/prediction-market-mispricing.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Lesson 01 · Bayes' theorem](https://hft.md/learn/bayes/)
- [Lesson 02 · Expected value](https://hft.md/learn/expectation/)
- [Lesson 20 · Kelly criterion](https://hft.md/learn/kelly/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Wolfers, J. & Zitzewitz, E. (2004). *Prediction Markets.* Journal of Economic Perspectives, 18(2).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Market making (Avellaneda–Stoikov)](market-making.md) · [Order-flow / order-book imbalance](order-book-imbalance.md) · [Optimal execution (VWAP / implementation shortfall)](optimal-execution.md)

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../../dsh/README.md)**

> [!CAUTION]
> Educational content, not financial advice. Past performance in papers and backtests does not guarantee future results. Paper-trade first.

---

<div align="center">

**[🗺️ Learning map](../../learning-map/README.md)** · **[🏠 Home](../../README.md)** · **[📈 Strategies](../../strategies/README.md)** · **[🤖 DSH for trading](../../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
