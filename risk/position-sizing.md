<sub>[Risk](README.md)</sub>

# 📐 Position sizing

Two traders with the same signals can end up with completely different results because of sizing alone.

## 1. Fixed-fractional (risk per trade)

Risk a fixed % of equity on each trade, measured as the loss if your stop is hit.

> **Position size = (equity × risk %) / (entry − stop)**

Example: $20,000 account, 1% risk = $200. Buy at $50 with a stop at $46 → $4 risk per share → **50 shares**.

Typical risk %: 0.25–1% per trade for systematic strategies.

## 2. Volatility sizing (risk parity per position)

Give each position the same expected volatility, not the same dollar amount.

> **Weight = target volatility / asset volatility**

Example: target 10% annual vol per position. Bonds at 6% vol → weight 1.67 (needs leverage) or capped at 1; Bitcoin at 60% vol → weight 0.17. This is how [time-series momentum](../strategies/multi-asset/time-series-momentum.md) and [risk parity](../strategies/multi-asset/risk-parity.md) size positions.

📘 [EWMA volatility](https://hft.md/formulas/time-series/ewma-volatility/) · [Volatility scaling](https://hft.md/formulas/time-series/volatility-scaling/)

## 3. ATR-based stops and sizes

Average True Range measures typical daily movement including gaps. Placing the stop at k × ATR (e.g. 2 ATR) and sizing with the fixed-fractional formula automatically shrinks positions in volatile markets.

## 4. Volatility targeting the whole portfolio

Scale the entire portfolio so its estimated volatility stays near a target (say 10–15%). See [volatility-managed portfolios](../strategies/multi-asset/volatility-targeting.md) and run `python code/strategies/volatility_targeting.py`.

## 5. Kelly (and why you shouldn't use full Kelly)

The mathematically growth-optimal size, but it's brutal on drawdowns and very sensitive to errors in your edge estimate. Read the [Kelly page](kelly.md).

## Portfolio-level limits

| Limit | Sensible starting point |
|---|---|
| Max risk per trade | 0.5–1% of equity |
| Max loss per day | 2–3% → stop trading for the day |
| Max single position | 10–20% of equity (unlevered) |
| Max gross leverage | 1–2× until you've been live a year |
| Max drawdown before review | 15–20% → stop, review, resize |

> 💬 **Paste into DSH:** Build me a position-size calculator in Python that takes equity, risk percent, entry, stop, and optionally ATR and target volatility, and prints the size under fixed-fractional, ATR-stop, volatility-target and half-Kelly methods side by side, with the dollar loss at the stop for each. Add input validation and clear comments.

🧰 In DSH: the [position-sizing skill](https://quants.md/skills/position-sizing/) on quants.md (fixed-fractional, ATR and half-Kelly side by side) — drop it into `.dsh/skills/`, or ask the `learn` skill to size a trade with you

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
