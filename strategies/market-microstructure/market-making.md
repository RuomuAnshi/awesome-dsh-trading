<sub>[Strategies](../README.md) › [⚡ Market microstructure & HFT](README.md)</sub>

# Market making (Avellaneda–Stoikov)

> **Quote both sides, earn the spread, manage your inventory.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🔴 Advanced | Seconds to minutes | Any order-book market | Ask DSH to build it ↓ |

## 💡 The idea in plain English

A market maker continuously posts a bid and an ask, earning the spread when both get filled. The danger is ending up holding a pile of inventory just before the price moves. The Avellaneda–Stoikov model shifts your quotes away from the side you're overloaded on and widens them when volatility rises.

## 🤔 Why might it work?

- Market makers are paid for providing immediacy to impatient traders.

## 📐 The rules

1. Reservation price = mid − q·γ·σ²·(T−t), where q = inventory and γ = risk aversion.
2. Optimal total spread = γσ²(T−t) + (2/γ)·ln(1 + γ/k), with k describing order-arrival intensity.
3. Quote around the reservation price; cap inventory; cancel quotes in fast markets.

## 🗂️ Data you need

- Level-2 order-book and trade data
- Low-latency connectivity for live trading

## ⚠️ How it fails (read this twice)

- Adverse selection: informed traders pick you off.
- Latency and fees decide everything in practice.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/market-microstructure/market-making.md` and teach me the "Market making (Avellaneda–Stoikov)" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/market-microstructure/market-making.md` as the spec, write a complete, runnable Python backtest of "Market making (Avellaneda–Stoikov)" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Market making (Avellaneda–Stoikov)" strategy described in `strategies/market-microstructure/market-making.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Market making (Avellaneda–Stoikov)" strategy (`strategies/market-microstructure/market-making.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Lesson 17 · Market making](https://hft.md/learn/market-making/)
- [Lesson 19 · Market-making dice game](https://hft.md/learn/market-making-game/)
- [Reservation price](https://hft.md/formulas/market-making/reservation-price/)
- [Optimal spread](https://hft.md/formulas/market-making/optimal-spread/)
- [Lesson 21 · High-frequency trading](https://hft.md/learn/hft/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Avellaneda, M. & Stoikov, S. (2008). *High-Frequency Trading in a Limit Order Book.* Quantitative Finance, 8(3).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Order-flow / order-book imbalance](order-book-imbalance.md) · [Optimal execution (VWAP / implementation shortfall)](optimal-execution.md) · [Prediction-market mispricing](prediction-market-mispricing.md)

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
