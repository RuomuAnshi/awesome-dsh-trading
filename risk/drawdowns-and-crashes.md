<sub>[Risk](README.md)</sub>

# 📉 Drawdowns & crashes

## The asymmetry of losses

| Loss | Gain needed to recover |
|---|---|
| −10% | +11% |
| −20% | +25% |
| −30% | +43% |
| −50% | +100% |
| −75% | +300% |
| −90% | +900% |

> Gain needed = 1 / (1 − loss) − 1. 📘 [Loss recovery (3D)](https://hft.md/formulas/mental-math/loss-recovery/)

This is why avoiding big losses matters more than catching big gains.

## Crashes every systematic trader should know

| Year | Event | Lesson |
|---|---|---|
| 1987 | Black Monday, S&P −20% in a day | Fat tails are real; “portfolio insurance” amplified selling |
| 1998 | LTCM collapse | Leverage + crowded convergence trades + correlation spikes |
| 2007 | Quant quake (August) | Crowded stat-arb books de-leveraged at the same time |
| 2008 | Global financial crisis | Carry trades and short-volatility blew up; correlations → 1 |
| 2009 | Momentum crash | Beaten-down stocks rebounded violently and hurt the short leg |
| 2010 | Flash crash | Liquidity can vanish in minutes |
| 2018 | Volmageddon (February) | Short-VIX products lost most of their value in a day |
| 2020 | COVID crash | Fastest bear market on record; liquidity crunch even in bonds |
| 2022 | Stocks and bonds fall together; crypto collapses (Terra, FTX) | 60/40 and risk parity hurt; counterparty risk in crypto |

## How the pros protect themselves

hft.md's guide **[How elite funds survive a crash](https://hft.md/crash/)** breaks it into five levels: survival sizing, risk-balanced portfolios, trend following and volatility targeting, tail hedges with options, and combining them all, with live models and every crash since 1987.

In this repo:
- **Balance:** [risk parity](../strategies/multi-asset/risk-parity.md)
- **Adapt:** [time-series momentum](../strategies/multi-asset/time-series-momentum.md), [trend filter](../strategies/multi-asset/trend-filter-asset-allocation.md), [volatility targeting](../strategies/multi-asset/volatility-targeting.md)
- **Size:** [position sizing](position-sizing.md), [Kelly](kelly.md)

## Your crash drill

> 💬 **Paste into DSH:** Stress-test my portfolio. I'll paste my positions (ticker, weight, long/short). For each of these historical scenarios estimate the P&L using reasonable proxy moves: Oct 1987, Aug 2007 quant quake, Sep-Oct 2008, Feb 2018 Volmageddon, Mar 2020 COVID, 2022 rates shock. Show a table, the worst scenario, and 3 concrete changes that would reduce the worst loss. Wait for me to paste.

🧰 DSH: the [`critique` skill](../.dsh/skills/critique/SKILL.md) runs exposure, concentration, VaR, drawdown and stress tests on a backtest.

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
