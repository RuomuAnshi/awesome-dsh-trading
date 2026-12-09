# 🪙 On-chain & crypto quant

Crypto markets run 24/7, publish their order books and transactions openly, and have instruments that don't exist elsewhere (perpetual swaps, AMMs, on-chain prediction markets). That makes them the best playground for a new quant, and the easiest place to blow up.

| Page | What's inside |
|---|---|
| [🔄 DeFi & AMMs](defi-and-amms.md) | How automated market makers price trades, impermanent loss, LPing as short volatility, MEV |
| [🔎 On-chain data](onchain-data.md) | What you can measure on-chain, free sources, which signals have any evidence |
| [🎲 Prediction markets](prediction-markets.md) | Polymarket & Kalshi: prices as probabilities, calibration, sizing |

## Crypto strategies in the library

- [Crypto trend following](../strategies/crypto/crypto-trend-following.md) (with [runnable code](../code/strategies/crypto_trend.py))
- [Crypto factors: size & momentum](../strategies/crypto/crypto-cross-sectional-factors.md)
- [Funding-rate carry / cash-and-carry basis](../strategies/crypto/funding-rate-basis.md)
- [Market making](../strategies/market-microstructure/market-making.md) · [Order-book imbalance](../strategies/market-microstructure/order-book-imbalance.md) · [Prediction-market mispricing](../strategies/market-microstructure/prediction-market-mispricing.md)

## How crypto is different (read before trading)

| Difference | What it means for you |
|---|---|
| 24/7 markets | Annualise with 365 days; gaps happen on weekends too; you need automation or limits |
| Volatility 3–5× stocks | Position sizes must be much smaller for the same risk |
| Perpetual swaps + funding | Leverage is easy and liquidation is automatic, so your stop may be the exchange's liquidation engine |
| Exchange / counterparty risk | Mt. Gox, FTX: your edge means nothing if the venue fails. Spread across venues, withdraw profits |
| Survivorship bias is extreme | Thousands of dead coins vanish from today's lists |
| Smart-contract risk | DeFi code can be exploited; audits reduce but don't remove risk |
| Data quality varies | Wash trading and fake volume on some venues: use reputable exchanges' data |

## DSH tools for crypto (quants.md catalogue)

- Data: [CoinGecko MCP](https://quants.md/mcps/coingecko-mcp/) (keyless) · [DexPaprika MCP](https://quants.md/mcps/dexpaprika-mcp/) · [Bitquery MCP](https://quants.md/mcps/bitquery-mcp/) · [0xArchive MCP](https://quants.md/mcps/0xarchive-mcp/) (Hyperliquid/Lighter history)
- Venues: [CCXT](https://quants.md/brokers/ccxt/) · [Hyperliquid](https://quants.md/brokers/hyperliquid/) · [OKX](https://quants.md/brokers/okx/) · [Binance](https://quants.md/brokers/binance/) · [Kraken](https://quants.md/brokers/kraken/) · [Coinbase AgentKit](https://quants.md/brokers/coinbase/)
- Skills: [defillama-skills](https://quants.md/skills/defillama-skills/) · [onchainos-skills](https://quants.md/skills/onchainos-skills/) · [tokenomist-cli](https://quants.md/skills/tokenomist-cli/) (unlocks & vesting)
- Track whales and smart money for free: [hft.md/insider](https://hft.md/insider/)

> 💬 **Paste into DSH:** I'm a crypto trader who wants to become systematic. Give me a 4-week plan to learn crypto quant: week 1 data and returns, week 2 trend and volatility sizing, week 3 funding and basis trades, week 4 risk and exchange safety. For each week list concepts, a Python mini-project using ccxt or free data, and one common mistake to avoid.

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
