<sub>[Strategies](../README.md) › [🌍 Multi-asset](README.md)</sub>

# Trend-filter asset allocation (10-month SMA)

> **Own each asset class only while it's above its 10-month average.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟢 Beginner | Monthly | Asset-class ETFs | [`code/strategies/gtaa_trend_filter.py`](../../code/strategies/gtaa_trend_filter.py) |

## 💡 The idea in plain English

Split money equally across stocks, foreign stocks, bonds, real estate and commodities. Once a month, check each one: above its 10-month moving average, keep it; below, move that slice to cash. It's one of the simplest rules that historically cut the worst drawdowns roughly in half.

## 🤔 Why might it work?

- Same as trend following: big bear markets usually unfold over months, so a slow filter can step aside.

## 📐 The rules

1. Assets: e.g. SPY, EFA, IEF, VNQ, DBC, 20% each.
2. At month-end: invested if price > 10-month simple moving average, else cash.
3. Check only once a month, which keeps costs and whipsaws low.

## 🗂️ Data you need

- Monthly or daily ETF prices

## ⚠️ How it fails (read this twice)

- Whipsaws in sideways markets; you will sometimes sell the low and buy back higher.
- It is not designed to beat buy-and-hold in raw return; it aims for a smoother ride.

## 🧪 Run it yourself

```bash
# from the repo root
pip install -r code/requirements.txt
python code/strategies/gtaa_trend_filter.py            # real data from Yahoo Finance
python code/strategies/gtaa_trend_filter.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/gtaa_trend_filter.py --plot      # save an equity curve PNG
```

> 💬 **Paste into DSH:** Run `python code/strategies/gtaa_trend_filter.py --synthetic`, then read strategies/multi-asset/trend-filter-asset-allocation.md and explain the output table to me. Then suggest one honest robustness test, implement it, and run it.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/multi-asset/trend-filter-asset-allocation.md` and teach me the "Trend-filter asset allocation (10-month SMA)" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/multi-asset/trend-filter-asset-allocation.md` as the spec, write a complete, runnable Python backtest of "Trend-filter asset allocation (10-month SMA)" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Trend-filter asset allocation (10-month SMA)" strategy described in `strategies/multi-asset/trend-filter-asset-allocation.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Trend-filter asset allocation (10-month SMA)" strategy (`strategies/multi-asset/trend-filter-asset-allocation.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Max drawdown](https://hft.md/formulas/risk/max-drawdown/)
- [Loss recovery](https://hft.md/formulas/mental-math/loss-recovery/)
- [How elite funds survive a crash](https://hft.md/crash/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Faber, M. T. (2007). *A Quantitative Approach to Tactical Asset Allocation.* Journal of Wealth Management, 9(4).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Time-series momentum (trend following)](time-series-momentum.md) · [Dual momentum](dual-momentum.md) · [Value + momentum everywhere](value-and-momentum-everywhere.md) · [Risk parity](risk-parity.md) · [Volatility-managed portfolios](volatility-targeting.md) · [Halloween effect (“Sell in May”)](halloween-sell-in-may.md)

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
