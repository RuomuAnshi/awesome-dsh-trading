<sub>[On-chain quant](README.md)</sub>

# 🔎 On-chain data

Blockchains are public databases: every transfer, swap and liquidation is recorded. That's a unique data source, but most “on-chain alpha” you see online is untested storytelling. Treat it like any other signal: hypothesis → honest backtest.

## What you can measure

| Category | Examples | Typical use |
|---|---|---|
| Flows | Exchange inflows/outflows, stablecoin minting, bridge flows | Supply/demand pressure, risk-on/risk-off |
| Holders | Whale wallet balances, holder concentration, smart-money wallets | Positioning, crowding |
| Derivatives | Funding rates, open interest, liquidations, basis | Leverage and crowding; carry trades |
| DeFi | TVL, DEX volume, lending utilisation, yields | Sector rotation, carry |
| Supply | Token unlocks, vesting schedules, emissions | Predictable sell pressure |
| Network | Active addresses, fees, transactions | Long-horizon valuation stories (weak evidence) |

## Evidence check

- **Some evidence / clear mechanism:** funding & basis (carry), liquidation cascades (short-term), token unlocks (supply events), stablecoin flows (liquidity).
- **Weak or mixed:** “active addresses predict price”, most on-chain “valuation ratios”, single-whale tracking.
- Always check: is the data available **at the time** (no revisions)? Are labels (e.g. “exchange wallet”) assigned **after** the fact?

## Free sources

- DEX/pool data: [DexPaprika MCP](https://quants.md/mcps/dexpaprika-mcp/) (no key)
- Market data: [CoinGecko MCP](https://quants.md/mcps/coingecko-mcp/) (keyless)
- DeFi metrics: [defillama-skills](https://quants.md/skills/defillama-skills/)
- Cross-chain analytics: [Bitquery MCP](https://quants.md/mcps/bitquery-mcp/)
- Perp history: [0xArchive MCP](https://quants.md/mcps/0xarchive-mcp/)
- Raw contract state: [onchain-mcp](https://quants.md/mcps/onchain-mcp/)
- Whale & smart-money trackers, crypto included: [hft.md/insider](https://hft.md/insider/)

More in [data sources](../tools/data-sources.md#crypto--on-chain).

> 💬 **Paste into DSH:** Help me test one on-chain signal honestly: "large stablecoin inflows to exchanges predict higher BTC returns over the next 7 days". Write the research plan (data source, how to avoid look-ahead in wallet labels, the exact signal, the test, the baseline, and what result would reject it), then the Python skeleton.

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
