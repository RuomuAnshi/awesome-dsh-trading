<sub>[Strategies](../README.md) › [🌍 Multi-asset](README.md)</sub>

# Time-series momentum (trend following)

> **Each market on its own: long if it's been going up, short if down.**

> 💬 **In DSH:** the four [copy-paste prompts](#-ask-dsh-copy-paste-prompts) at the bottom of this page cover explain / code / critique / variations.

| Level | Holding period | Markets | Runnable code |
|---|---|---|---|
| 🟢 Beginner | Monthly | Futures/ETFs across stocks, bonds, FX, commodities | [`code/strategies/time_series_momentum.py`](../../code/strategies/time_series_momentum.py) |

## 💡 The idea in plain English

Look at each asset alone. If its past-year return is positive, be long; if negative, be short. Size every position so each contributes similar risk. This is the core of what managed-futures (CTA) funds do, and it has historically done well in long bear markets.

## 🤔 Why might it work?

- Under-reaction then over-reaction to news creates trends.
- Central banks and hedgers trade slowly, and that leaves persistent moves.

## 📐 The rules

1. Signal: sign of the 12-month return (or a blend of 1, 3, 12 months).
2. Size: target ~10% annual volatility per asset using recent volatility (EWMA).
3. Average across 10+ diversified assets, rebalance monthly (or weekly).

## 🗂️ Data you need

- Daily prices of futures or liquid ETFs

## ⚠️ How it fails (read this twice)

- Choppy, trendless years are painful; trend following can underperform for years.
- Futures need proper roll-adjusted data.

## 🧪 Run it yourself

```bash
# from the repo root
pip install -r code/requirements.txt
python code/strategies/time_series_momentum.py            # real data from Yahoo Finance
python code/strategies/time_series_momentum.py --synthetic # offline, random data (a good strategy should NOT shine here)
python code/strategies/time_series_momentum.py --plot      # save an equity curve PNG
```

> 💬 **Paste into DSH:** Run `python code/strategies/time_series_momentum.py --synthetic`, then read strategies/multi-asset/time-series-momentum.md and explain the output table to me. Then suggest one honest robustness test, implement it, and run it.

## 💬 Ask DSH: copy-paste prompts

Paste any of these into a DSH session with this repo open.

- **Explain it simply + quiz me**
  > Read `strategies/multi-asset/time-series-momentum.md` and teach me the "Time-series momentum (trend following)" trading strategy like I'm a smart 15-year-old. Use one concrete numeric example, explain why it might work and how it fails, then quiz me with 3 questions one at a time and wait for my answers.
- **Write the full Python backtest**
  > Using `strategies/multi-asset/time-series-momentum.md` as the spec, write a complete, runnable Python backtest of "Time-series momentum (trend following)" with pandas and yfinance. Rules: signals use only past data, trades execute next bar, include 10 bps costs, report CAGR, Sharpe, max drawdown and turnover for the full sample and an untouched last-30% hold-out. Explain each block of code.
- **Tear it apart like a skeptical PM**
  > Act as a skeptical quant reviewer. For the "Time-series momentum (trend following)" strategy described in `strategies/multi-asset/time-series-momentum.md`: list the 7 most likely reasons a backtest of it would look better than reality (look-ahead, survivorship, costs, capacity, data-mining, regime change, crowding) and give me a concrete test for each.
- **Research variations worth testing**
  > Give me 5 sensible research variations of the "Time-series momentum (trend following)" strategy (`strategies/multi-asset/time-series-momentum.md`) that I could test, ranked by how likely they are to be robust rather than overfit, and say what result would make me reject each one.

## 📘 Learn the maths behind it (free, interactive 3D on hft.md)

- [Volatility scaling](https://hft.md/formulas/time-series/volatility-scaling/)
- [EWMA volatility](https://hft.md/formulas/time-series/ewma-volatility/)
- [Autocorrelation](https://hft.md/formulas/time-series/autocorrelation/)
- [How elite funds survive a crash](https://hft.md/crash/)
- [All 94 quant formulas](https://hft.md/formulas/) · [The full 21-lesson course](https://hft.md/learn/)

## 🧰 DSH tools for this

- [`backtest` skill](../../.dsh/skills/backtest/SKILL.md) — turn the idea into a spec, then an honest backtest with `qtlib`
- [`critique` skill](../../.dsh/skills/critique/SKILL.md) — hostile review before you risk any money
- [`explain` skill](../../.dsh/skills/explain/SKILL.md) · [`quiz` skill](../../.dsh/skills/quiz/SKILL.md) — learn it, then drill it
- Read-only data and broker tools: [DSH tools & agents](../../dsh/mcp-skills-agents.md)

## 📄 Original research

Moskowitz, T. J., Ooi, Y. H. & Pedersen, L. H. (2012). *Time Series Momentum.* Journal of Financial Economics, 104(2).

<sub>Search the title on Google Scholar or SSRN for a free version. Ask DSH to summarise it with the [strategy-from-paper workflow](../../dsh/workflows.md#2-paper--rules).</sub>

## 🔗 Related strategies

[Trend-filter asset allocation (10-month SMA)](trend-filter-asset-allocation.md) · [Dual momentum](dual-momentum.md) · [Value + momentum everywhere](value-and-momentum-everywhere.md) · [Risk parity](risk-parity.md) · [Volatility-managed portfolios](volatility-targeting.md) · [Halloween effect (“Sell in May”)](halloween-sell-in-may.md)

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
