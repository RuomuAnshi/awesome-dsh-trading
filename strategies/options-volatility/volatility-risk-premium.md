<sub>[Strategies](../README.md) › [🎢 Options & volatility](README.md)</sub>

# Volatility risk premium (put writing)

> **Options are usually priced for more movement than actually happens; sellers collect the gap.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟡 Intermediate | Monthly | Index options | Ask DSH to build it ↓ |

## 💡 The idea in plain English

Implied volatility (what option prices predict) has usually been higher than the volatility that actually followed. Selling options, for example cash-secured index puts, collects that difference over time. It is like being an insurance company.

## 🤔 Why might it work?

- Investors pay up for crash protection, just like insurance buyers do.

## 📐 The rules

1. Each month, sell one-month at-the-money (or slightly out-of-the-money) index puts.
2. Hold cash equal to the strike so the position is fully collateralised (no hidden leverage).
3. Let them expire or roll before expiry; size small.

## 🗂️ Data you need

- Option prices and implied volatility (CBOE data, broker APIs)

## ⚠️ How it fails (read this twice)

- Small steady gains, rare huge losses (Feb 2018, Mar 2020).
- Selling naked options with leverage is how accounts blow up. Check risk of ruin first.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/options-volatility/volatility-risk-premium.md` and teach me the "Volatility risk premium (put writing)" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/options-volatility/volatility-risk-premium.md` as the spec, write a complete, runnable Python backtest of "Volatility risk premium (put writing)" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Volatility risk premium (put writing)" strategy described in `strategies/options-volatility/volatility-risk-premium.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Volatility risk premium (put writing)" strategy (`strategies/options-volatility/volatility-risk-premium.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Implied volatility](https://hft.md/formulas/options/implied-volatility/)
- [Black–Scholes call](https://hft.md/formulas/options/black-scholes-call/)
- [Vega](https://hft.md/formulas/options/vega/)
- [Theta](https://hft.md/formulas/options/theta/)
- [Risk of ruin](https://hft.md/formulas/risk/risk-of-ruin/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Carr, P. & Wu, L. (2009). *Variance Risk Premiums.* Review of Financial Studies, 22(3).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[VIX futures basis](vix-futures-basis.md) · [Dispersion trading](dispersion-trading.md)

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
