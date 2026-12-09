<sub>[Tools](README.md)</sub>

# 📡 Data sources

Good research starts with data you understand. Free data is fine for learning; know its limits before trusting a result.

## Stocks & ETFs

| Source | Cost | Notes |
|---|---|---|
| Yahoo Finance via [yfinance](https://github.com/ranaroussi/yfinance) | Free | Daily adjusted prices, decent history; unofficial, occasional gaps; **current** tickers only (survivorship bias) |
| [Alpha Vantage](https://quants.md/mcps/alpha-vantage-mcp/) | Free key / paid | Prices, fundamentals, options with Greeks, indicators; has an official MCP for DSH |
| [Massive (formerly Polygon)](https://quants.md/mcps/mcp-massive/) | Free tier / paid | Stocks, options, FX, crypto, news; official MCP |
| [Financial Datasets](https://quants.md/mcps/financial-datasets-mcp-server/) | Paid | Prices, statements and filings shaped for AI agents |
| [SEC EDGAR](https://www.sec.gov/edgar/search/) | Free | Official US filings; use [edgartools](https://github.com/dgunning/edgartools) or the [SEC EDGAR MCP](https://quants.md/mcps/sec-edgar-mcp/) |
| Broker APIs (Alpaca, IBKR, Zerodha…) | With account | Often the best free real-time data, see [brokers & APIs](brokers-and-apis.md) |
| [Indian markets on quants.md](https://quants.md/brokers/zerodha/) | Free / account | NSE/BSE via Kite MCP and community servers |

## Factors & academic data

| Source | Notes |
|---|---|
| [Ken French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) | Free factor returns (market, size, value, momentum, profitability, investment) back to 1926. Essential for checking “is my alpha just a factor?” |
| [AQR datasets](https://www.aqr.com/Insights/Datasets) | Free factor and strategy return series (value, momentum, quality, BAB, time-series momentum) |
| [Open Source Asset Pricing](https://www.openassetpricing.com/) | Free replications of 200+ published stock-return predictors |

## Macro

| Source | Notes |
|---|---|
| [FRED](https://fred.stlouisfed.org/) | 800k+ US and global macro series; there's a [FRED MCP](https://quants.md/mcps/fred-mcp-server/) for DSH. Beware revisions: use ALFRED vintages for point-in-time |
| [World Bank](https://data.worldbank.org/), [IMF](https://data.imf.org/), [OECD](https://data.oecd.org/) | Cross-country macro |

## Futures, FX & options

| Source | Notes |
|---|---|
| Broker APIs (IBKR) | Futures and options data with an account |
| [CBOE](https://www.cboe.com/) | VIX and index-option data, some free |
| [QuantConnect](https://quants.md/brokers/quantconnect/) | Large multi-asset dataset inside its platform; official MCP |

## Crypto & on-chain

| Source | Notes |
|---|---|
| Exchange APIs via [CCXT](https://github.com/ccxt/ccxt) | Free OHLCV, order books, funding rates from 100+ exchanges |
| [CoinGecko](https://quants.md/mcps/coingecko-mcp/) | Free, keyless market data; hosted MCP |
| [DexPaprika](https://quants.md/mcps/dexpaprika-mcp/) | DEX pools and trades across 30+ chains, no key |
| [DefiLlama](https://defillama.com/) | TVL, yields, fees, stablecoins; [DefiLlama skills](https://quants.md/skills/defillama-skills/) |
| [Bitquery](https://quants.md/mcps/bitquery-mcp/) | On-chain trading analytics |
| [0xArchive](https://quants.md/mcps/0xarchive-mcp/) | Historical Hyperliquid & Lighter order books, trades, funding |

See [on-chain data](../onchain/onchain-data.md) for what's worth measuring.

## Who's trading what (public filings)

13F holdings, insider trades, congressional trades, short interest and whale wallets: hft.md lists **[58 free trackers](https://hft.md/insider/)**, and the **[Jane Street live terminal](https://hft.md/js-live/)** shows what Jane Street reports holding.

## Data hygiene checklist

- [ ] Adjusted for splits/dividends (or you adjust yourself)
- [ ] Dead/delisted assets included, or survivorship bias acknowledged
- [ ] Timestamps and time zones aligned
- [ ] Point-in-time: fundamentals/macro as known **then**, not as revised later
- [ ] Spot-checked: plot it, look for spikes and flat lines

> 💬 **Paste into DSH:** I want to build a clean daily dataset for backtesting US equity strategies on a zero budget. Walk me through the best free sources, how to handle survivorship bias, splits, dividends and delistings, how to store it (parquet + DuckDB), and give me Python to download, validate and cache it.

> [!TIP]
> **Enjoying this?** I post a new free quant trading resource almost every day on 𝕏.  
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)** · **DSH** for trading at **[dsh/README.md](../dsh/README.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](../dsh/README.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-trading?style=flat-square&label=Star&logo=github)](https://github.com/RitOnchain/awesome-claude-trading)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition of awesome-claude-trading · educational only, not financial advice</sub>

</div>
