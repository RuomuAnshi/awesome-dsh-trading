<div align="center">

<a href="https://github.com/RuomuAnshi/awesome-dsh-trading">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.png">
    <img alt="Awesome DSH Trading: learn quant trading from zero, with DSH as your tutor, coder and risk manager" src="assets/banner-light.png" width="100%">
  </picture>
</a>

<br/>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://github.com/RuomuAnshi/awesome-dsh-trading)
[![Stars](https://img.shields.io/github/stars/RuomuAnshi/awesome-dsh-trading?style=flat-square&logo=github&color=D97757)](https://github.com/RuomuAnshi/awesome-dsh-trading/stargazers)
[![Strategies](https://img.shields.io/badge/strategies-44-D97757?style=flat-square)](strategies/README.md)
[![Backtests](https://img.shields.io/badge/runnable_backtests-13-D97757?style=flat-square&logo=python&logoColor=white)](code/README.md)
[![Prompts](https://img.shields.io/badge/DSH_prompts-100-D97757?style=flat-square)](dsh/prompts.md)
[![License](https://img.shields.io/badge/license-MIT_%2B_CC_BY_4.0-1F1E1D?style=flat-square)](LICENSE)

<br/>

**[🗺️ Learning map](learning-map/README.md)** &nbsp;·&nbsp;
**[📈 Strategies](strategies/README.md)** &nbsp;·&nbsp;
**[🧪 Code](code/README.md)** &nbsp;·&nbsp;
**[🤖 DSH](dsh/README.md)** &nbsp;·&nbsp;
**[🧯 Backtesting](backtesting/README.md)** &nbsp;·&nbsp;
**[🪙 On-chain](onchain/README.md)** &nbsp;·&nbsp;
**[🎯 Interviews](interview-prep/README.md)**

<sub>DSH edition of <a href="https://github.com/RitOnchain/awesome-claude-trading">awesome-claude-trading</a> by @RitOnchain. Same course, same qtlib engine; Claude Code components replaced with DSH skills, the trading-tutor preset, and repository-local workflows.</sub>

</div>

---

## 来源说明 / Provenance

本仓库是模仿（adapted from）[@RitOnchain 的 awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) 制作的 DSH（DeepSeek Harness）版本，原版是面向 Claude Code 的量化交易课程与工具箱。教程正文与 `qtlib` 回测代码沿用原项目（代码 MIT、内容 CC BY 4.0，见 [LICENSE](LICENSE)），Claude Code 的 slash 命令、`CLAUDE.md` 与按钮入口则替换为 DSH 的 skill、`trading-tutor` 预设与 `AGENTS.md`。本项目为非官方移植，与 Anthropic、DeepSeek 无隶属关系；原仓库位于工作区根目录的 `awesome-claude-trading/`，已在根目录 `.gitignore` 中忽略、不提交。

---

## ⚡ What is this?

A free, open-source **course + toolkit** that takes you from “what is a Sharpe ratio?” to designing, testing and safely running systematic trading strategies, **inside GitHub**, with **DeepSeek Harness (DSH)** as your tutor, coder and risk manager.

- 🗺️ **A learning map** with 7 stages, a 30-day plan and checkpoints so you always know what to learn next
- 📈 **44 strategies** from published research, rewritten in plain English: idea → why → rules → how it fails → original paper
- 🧪 **13 runnable Python backtests** with no look-ahead, real costs and a hold-out (they even run offline)
- 🤖 **DSH for trading**: 5 skills (`learn` · `explain` · `backtest` · `quiz` · `critique`), the `trading-tutor` preset, 100 copy-paste prompts and guardrails
- 🧯 **Honest backtesting and risk**: the stuff that keeps you from fooling yourself and blowing up
- 🪙 **On-chain & crypto quant**: funding, basis, AMMs, MEV, prediction markets
- 📘 **The maths in interactive 3D** on **[hft.md](https://hft.md)**, linked exactly where you need it

> [!TIP]
> **Start in DSH:** open this repo as the workspace, install the `trading-tutor` preset from `dsh/bundle/`, then ask any question in the session — or copy a prompt from [`dsh/prompts.md`](dsh/prompts.md). Skills in `.dsh/skills/` are discovered automatically.

---

## 🧭 Start here: pick your path

| I am… | Start with | Then |
|---|---|---|
| 🌱 **Total beginner** | [Learning map → Stage 0](learning-map/README.md#stage-0--orientation-day-1) | [30-day plan](learning-map/30-day-plan.md) |
| 🧑‍💻 **A coder new to markets** | [Foundations](foundations/README.md) | [Run your first backtest](code/README.md) |
| 📊 **A trader new to quant** | [Strategy library](strategies/README.md) | [Backtesting pitfalls](backtesting/pitfalls.md) |
| 🤖 **Here for DSH + trading** | [DSH for trading](dsh/README.md) | [Getting started](dsh/getting-started.md) |
| 🎯 **Preparing for quant interviews** | [Interview prep](interview-prep/README.md) | [hft.md question bank](https://hft.md/questions/) |
| 🪙 **Crypto / on-chain native** | [On-chain quant](onchain/README.md) | [Crypto strategies](strategies/crypto/README.md) |

---

## 🚀 Quick start (DSH)

```powershell
# clone your fork, or copy this repo folder
git clone https://github.com/RuomuAnshi/awesome-dsh-trading awesome-dsh-trading
cd awesome-dsh-trading
python -m pip install -r code/requirements.txt
python code/strategies/time_series_momentum.py --synthetic
```

Then open the repo root as the DSH workspace, install the preset bundle in `dsh/bundle/` (**Plugins > Add plugin**), start a new **Trading tutor** session, and type e.g. `teach me Stage 1` or load the `learn` skill. No broker connection or API key is needed for the course and backtests.

Details: [DSH getting started](dsh/getting-started.md) · [Research workflows](dsh/workflows.md) · [Guardrails](dsh/guardrails.md)

---

## 🗺️ The map

```mermaid
flowchart LR
    A[0 · Orientation] --> B[1 · Maths<br/>probability & stats]
    B --> C[2 · Markets<br/>& data]
    C --> D[3 · Strategies<br/>44 ideas]
    D --> E[4 · Backtesting<br/>without lying]
    E --> F[5 · Risk &<br/>position sizing]
    F --> G[6 · DSH<br/>research desk]
    G --> H[7 · Paper → live<br/>with guardrails]
    B -.-> I[🎯 Interview prep]
    D -.-> J[🪙 On-chain quant]
```

Full details, checkpoints and links: **[🗺️ learning-map/README.md](learning-map/README.md)**

---

## 📚 Everything in this repo

### 🗺️ Learn
- [Learning map](learning-map/README.md): 7 stages, what to learn, where, and how to know you're done
- [30-day plan](learning-map/30-day-plan.md): one focused hour a day
- [Foundations](foundations/README.md): [probability](foundations/probability.md) · [statistics](foundations/statistics.md) · [time series](foundations/time-series.md) · [machine learning](foundations/machine-learning.md) · [options maths](foundations/options-math.md)
- [Glossary](glossary.md): 90+ terms in plain English, each linked to its formula on hft.md

### 📈 Strategies ([full library](strategies/README.md))
| | | |
|---|---|---|
| [📊 Equities](strategies/equities/README.md) (20) | [🌍 Multi-asset](strategies/multi-asset/README.md) (7) | [🛢️ Commodities](strategies/commodities/README.md) (3) |
| [💱 Currencies](strategies/currencies/README.md) (4) | [🎢 Options & volatility](strategies/options-volatility/README.md) (3) | [🪙 Crypto](strategies/crypto/README.md) (3) |
| [⚡ Microstructure & HFT](strategies/market-microstructure/README.md) (4) | [🧪 Runnable code](code/README.md) (13) | |

### 🧯 Don't fool yourself
- [Backtesting](backtesting/README.md): [the 12 pitfalls](backtesting/pitfalls.md) · [metrics that matter](backtesting/metrics.md) · [pre-flight checklist](backtesting/checklist.md)
- [Risk](risk/README.md): [position sizing](risk/position-sizing.md) · [Kelly criterion](risk/kelly.md) · [drawdowns & crashes](risk/drawdowns-and-crashes.md)

### 🤖 DSH for trading
- [DSH overview](dsh/README.md) · [Getting started](dsh/getting-started.md) · [100 copy-paste prompts](dsh/prompts.md)
- [Research workflows](dsh/workflows.md): idea → spec → backtest → walk-forward → paper → live
- [Skills, tools & agents](dsh/mcp-skills-agents.md) · [Guardrails](dsh/guardrails.md) · [AGENTS.md template](dsh/templates/AGENTS.md)
- Built-in skills when you open this repo in DSH: `learn` `explain` `backtest` `quiz` `critique` (see `.dsh/skills/`)
- `trading-tutor` preset bundle: `dsh/bundle/` (install via **Plugins > Add plugin**)

### 🪙 On-chain & crypto
- [On-chain quant overview](onchain/README.md) · [DeFi & AMMs](onchain/defi-and-amms.md) · [On-chain data](onchain/onchain-data.md) · [Prediction markets](onchain/prediction-markets.md)

### 🧰 Tools & resources
- [Open-source libraries](tools/README.md) · [Data sources](tools/data-sources.md) · [Brokers & APIs](tools/brokers-and-apis.md) · [Free alternatives to paid terminals](tools/free-alternatives.md)
- [Books](learn/books.md) · [Courses & videos](learn/courses-and-videos.md) · [Blogs, newsletters & podcasts](learn/blogs-and-podcasts.md)
- [🎯 Quant interview prep](interview-prep/README.md)

---

## 🌐 The companion sites

| | What it is | Best pages |
|---|---|---|
| **[hft.md](https://hft.md)** | Quant finance in interactive 3D: probability → HFT, 21 lessons, 94 formulas, interview bank | [Course](https://hft.md/learn/) · [Formulas](https://hft.md/formulas/) · [Questions](https://hft.md/questions/) · [Quant shelf (216 books)](https://hft.md/quant-books/) · [Quant Tube](https://hft.md/quant-tube/) · [1,569 AI trading prompts](https://hft.md/prompts/) |
| **[quants.md](https://quants.md)** | Catalogue of MCP servers, skills, agents and broker tools for traders; how to use them from DSH is in [dsh/mcp-skills-agents.md](dsh/mcp-skills-agents.md) | [MCP servers](https://quants.md/mcps/) · [Skills](https://quants.md/skills/) · [Agents](https://quants.md/agents/) · [Brokers](https://quants.md/brokers/) · [Starter stacks](https://quants.md/collections/) |
| **[The Claude Quant Playbook](https://hft.md/claude-quant/)** | Ebook + code: build, test and run trading systems with Claude. 118 pages, a tested Python project, 150 prompts, a trade journal | [Get it](https://hft.md/claude-quant/) |

---

## 🙌 Contribute

Found a great paper, tool or mistake? See [CONTRIBUTING.md](CONTRIBUTING.md). PRs that add a strategy page, fix a fact or add a runnable example are very welcome.

## ⚖️ License & disclaimer

Code: MIT. Written content: CC BY 4.0. Share it, remix it, just credit **@RitOnchain** with a link back. See [LICENSE](LICENSE) and [DISCLAIMER.md](DISCLAIMER.md). **Nothing here is financial advice.** Trading involves risk of loss; paper-trade first.

<sub>Unofficial community project. DSH edition of awesome-claude-trading by @RitOnchain; not affiliated with Anthropic or DeepSeek. Claude and the Claude logo are trademarks of Anthropic, PBC.</sub>

---

<div align="center">

**[🗺️ Learning map](learning-map/README.md)** · **[🏠 Home](README.md)** · **[📈 Strategies](strategies/README.md)** · **[🤖 DSH for trading](dsh/README.md)**

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · DSH edition in this repo · educational only, not financial advice</sub>

</div>
