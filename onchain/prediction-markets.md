<sub>[On-chain quant](README.md)</sub>

# 🎲 Prediction markets

A contract that pays $1 if an event happens trades between $0 and $1. Its price is the crowd's implied probability. Polymarket (crypto-based) and Kalshi (US-regulated) are the largest venues.

## The only question that matters

> Is my probability estimate **better calibrated** than the market's, by more than fees + spread?

Expected value per $1 contract bought at price q when you believe probability p: **EV = p − q** (before fees).

## A disciplined process

1. **Write your probability first**, before looking at the price (avoid anchoring).
2. Start from **base rates** (how often does this kind of event happen?), then update with evidence. That's [Bayes](../foundations/probability.md#bayes-theorem).
3. Trade only when |p − q| exceeds costs plus a safety margin.
4. Size with **fractional Kelly**: for a binary contract, f\* = (p − q) / (1 − q) when buying “yes”. Use a quarter to half of that. See [Kelly](../risk/kelly.md).
5. **Track calibration**: of all events you called 70%, did ~70% happen? Without this you don't know if you have skill.
6. Read the **resolution rules**; many losses come from misunderstanding what counts.

## Known patterns

- **Favourite–longshot bias:** long shots tend to be overpriced in betting-style markets.
- **Slow updating** on thin markets after news.
- **Cross-venue gaps** on the same event (pure arbitrage, if resolution rules match exactly).

📘 [Lesson 01 · Bayes](https://hft.md/learn/bayes/) · [Lesson 02 · Expected value](https://hft.md/learn/expectation/) · [Lesson 20 · Kelly](https://hft.md/learn/kelly/)

## DSH tools (quants.md catalogue)

[Polymarket tools](https://quants.md/brokers/polymarket/) · [Kalshi tools](https://quants.md/brokers/kalshi/) · [kalshi-ai-trading-bot](https://quants.md/agents/kalshi-ai-trading-bot/) (measures whether an edge is real first) · [prediction-market-mcp](https://quants.md/mcps/prediction-market-mcp/) (odds from several venues) · [DepthFeed MCP](https://quants.md/mcps/depthfeed-mcp/) (order-book depth)

Strategy page: [Prediction-market mispricing](../strategies/market-microstructure/prediction-market-mispricing.md)

> 💬 **Paste into DSH:** Be my forecasting coach for prediction markets. Give me a forecasting worksheet: base rate, key evidence for and against, my probability, the market price, edge after a 2% fee, and quarter-Kelly size for a $1,000 bankroll. Then walk me through it with a hypothetical event of your choice and score my calibration over 5 practice questions.

> [!CAUTION]
> Check that prediction markets are legal where you live. Never trade on information you're not allowed to use.

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
