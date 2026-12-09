<sub>[DSH for trading](README.md)</sub>

# 🚀 Getting started with DSH for trading

## Step 1: Open this repo in DSH

Open the repository root as the DSH workspace. The skills in `.dsh/skills/` and `AGENTS.md` are picked up automatically.

## Step 2: Install the Trading tutor preset

Install the bundle in `dsh/bundle/` (**Plugins > Add plugin** → choose that directory), then start a **new session** with the **Trading tutor** preset. The preset only adds a persona prompt section and standard tools (fs, shell, skill, todo, ask-user, web, subagent) — it grants no broker access and places no orders.

## Step 3: Run your first backtest offline

```powershell
python -m pip install -r code/requirements.txt
python code/strategies/time_series_momentum.py --synthetic
```

`--synthetic` runs on random data with no internet. A good strategy should *not* look brilliant there; if one does, suspect a bug.

Then ask the tutor to `teach me Stage 1` or load the `learn` skill (the `skill` tool with name `learn`, or describe your goal and the model triggers it).

## Step 4: Start your own research project

1. Create a new folder for your strategy research.
2. Copy the **[AGENTS.md template](templates/AGENTS.md)** into it. It sets research rules the agent will follow (no look-ahead, costs, hold-out, paper-only).
3. Copy `code/qtlib.py` in, or let the agent build your own engine.
4. Add guardrails **before** any broker connection: [guardrails](guardrails.md).
5. Add data tools: [skills, tools & agents](mcp-skills-agents.md).

## Step 5: Use the workflows

Follow the [research workflows](workflows.md): idea → spec → backtest → walk-forward → skeptic review → paper.

## Tips that make a big difference

- **Ask for the plan first.** "Before coding, write the plan and wait for my OK."
- **Make it test itself.** "Run the script and show me the output", not "write a script".
- **Ask it to disagree.** "What's the strongest argument this strategy doesn't work?"
- **Keep a spec file.** The agent does better when the rules live in a file it can re-read (`research/<name>-spec.md`).
- **Never paste secrets.** Use environment variables / `.env` files.

> [!TIP]
> **Enjoying this?** The upstream author posts a new free quant resource almost every day on 𝕏.
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) · maths in 3D at **[hft.md](https://hft.md)**

---

<div align="center">

**[🗺️ Learning map](../learning-map/README.md)** · **[🏠 Home](../README.md)** · **[📈 Strategies](../strategies/README.md)** · **[🤖 DSH for trading](README.md)**

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · learn the maths at <a href="https://hft.md">hft.md</a> · educational only, not financial advice</sub>

</div>
