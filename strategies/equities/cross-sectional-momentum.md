<sub>[Strategies](../README.md) › [📊 Equities](README.md)</sub>

# Cross-sectional momentum

> **Buy the recent winners, sell the recent losers.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟢 Beginner | Monthly rebalance | Stocks, sectors, countries | [`code/strategies/momentum_cross_sectional.py`](../../code/strategies/momentum_cross_sectional.py) |

## 💡 The idea in plain English

Rank a group of stocks by how much they rose over the past year, ignoring the most recent month. Own the top slice, short the bottom slice, and repeat every month. Winners have tended to keep winning for a few more months.

## 🤔 Why might it work?

- Investors under-react to slow-moving good or bad news, so prices drift instead of jumping.
- Herding and trend-chasing can push the drift further before it reverses.
- The most recent month is skipped because very short-term moves tend to reverse (see short-term reversal).

## 📐 The rules

1. Universe: liquid stocks (or sector/country ETFs).
2. Signal: return from 12 months ago to 1 month ago (the classic “12-1”).
3. Long the top 20%, short the bottom 20%, equal weight, rebalance monthly.
4. Long-only variant: just hold the top 20%.

## 🗂️ Data you need

- Daily or monthly adjusted prices
- A point-in-time list of index members (to avoid survivorship bias)

## ⚠️ How it fails (read this twice)

- **Momentum crashes**: after sharp market rebounds (2009 is the famous case) the short leg of beaten-down stocks can explode upward.
- Turnover is high, so trading costs eat a big share of the gross return.
- Small, illiquid stocks look great on paper and are hard to trade in practice.

## 🧪 Run it yourself

```bash
# from the repo root
pip install -r code/requirements.txt
python code/strategies/momentum_cross_sectional.py            # real data from Yahoo Finance
python code/strategies/momentum_cross_sectional.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/momentum_cross_sectional.py --plot      # save an equity curve PNG
```

> 💬 **Paste into DSH:** Run `python code/strategies/momentum_cross_sectional.py --synthetic`, then read strategies/equities/cross-sectional-momentum.md and explain the output table to me. Then suggest one honest robustness test, implement it, and run it.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/equities/cross-sectional-momentum.md` and teach me the "Cross-sectional momentum" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/equities/cross-sectional-momentum.md` as the spec, write a complete, runnable Python backtest of "Cross-sectional momentum" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Cross-sectional momentum" strategy described in `strategies/equities/cross-sectional-momentum.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Cross-sectional momentum" strategy (`strategies/equities/cross-sectional-momentum.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Autocorrelation](https://hft.md/formulas/time-series/autocorrelation/)
- [Lesson 10 · Regression](https://hft.md/learn/regression/)
- [Sharpe ratio](https://hft.md/formulas/risk/sharpe-ratio/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Jegadeesh, N. & Titman, S. (1993). *Returns to Buying Winners and Selling Losers: Implications for Stock Market Efficiency.* Journal of Finance, 48(1).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Short-term reversal](short-term-reversal.md) · [Value (book-to-market)](value-book-to-market.md) · [Size (small-cap premium)](size-small-caps.md) · [Low-volatility anomaly](low-volatility.md) · [Betting against beta](betting-against-beta.md) · [Quality / gross profitability](quality-profitability.md) · [Piotroski F-score](piotroski-f-score.md) · [Accrual anomaly](accrual-anomaly.md) · [Asset-growth effect](asset-growth.md) · [52-week-high momentum](52-week-high.md) · [Post-earnings announcement drift (PEAD)](post-earnings-drift.md) · [Earnings-announcement premium](earnings-announcement-premium.md) · [Residual momentum](residual-momentum.md) · [Industry / sector momentum](industry-momentum.md) · [Turn-of-the-month effect](turn-of-the-month.md) · [Overnight vs intraday returns](overnight-vs-intraday.md) · [Pairs trading](pairs-trading.md) · [Statistical arbitrage with PCA](pca-statistical-arbitrage.md) · [Short-interest signal](short-interest.md)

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
