<sub>[Strategies](../README.md) › [🎢 Options & volatility](README.md)</sub>

# Dispersion trading

> **Sell index volatility, buy single-stock volatility: a bet on correlation.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🔴 Advanced | Monthly | Index and single-stock options | Ask DSH to build it ↓ |

## 💡 The idea in plain English

Index volatility depends on how volatile the members are and how correlated they are. Index options usually price in more correlation than later shows up. Dispersion traders sell index options and buy options on the members, earning the 'correlation risk premium'.

## 🤔 Why might it work?

- Investors pay a premium to hedge market-wide crashes, when correlations jump.

## 📐 The rules

1. Sell index straddles; buy straddles on the largest members, weighted by index weight.
2. Delta-hedge daily; hold to expiry or roll monthly.

## 🗂️ Data you need

- Implied volatilities for an index and its members

## ⚠️ How it fails (read this twice)

- Correlation spikes in crashes cause big losses.
- Many legs mean high transaction costs. This is a professional desk strategy.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/options-volatility/dispersion-trading.md` and teach me the "Dispersion trading" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/options-volatility/dispersion-trading.md` as the spec, write a complete, runnable Python backtest of "Dispersion trading" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Dispersion trading" strategy described in `strategies/options-volatility/dispersion-trading.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Dispersion trading" strategy (`strategies/options-volatility/dispersion-trading.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Lesson 05 · Correlation](https://hft.md/learn/correlation/)
- [Gamma](https://hft.md/formulas/options/gamma/)
- [Gamma scalping](https://hft.md/formulas/options/gamma-scalping/)
- [Implied volatility](https://hft.md/formulas/options/implied-volatility/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Driessen, J., Maenhout, P. J. & Vilkov, G. (2009). *The Price of Correlation Risk: Evidence from Equity Options.* Journal of Finance, 64(3).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Volatility risk premium (put writing)](volatility-risk-premium.md) · [VIX futures basis](vix-futures-basis.md)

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
