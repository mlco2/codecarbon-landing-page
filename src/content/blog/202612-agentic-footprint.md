---
title: "Agentic Footprint: measure the energy of your coding agents"
description: "Agentic Footprint (afoot) measures local machine energy and estimates remote inference impact for Claude Code, Codex, OpenCode and Pi sessions."
pubDate: "Dec 08 2026"
tags: ["codecarbon", "ecologits"]
---

Coding agents run long sessions. One session can read files, run tests, call a model hundreds of times and run shell commands. The energy for that work is split in two places. Part of it is used on your machine. The rest is used by the model provider's servers. Most tools show you neither number.

Today we release **Agentic Footprint**, or `afoot`. It is a command line tool that measures the first part and estimates the second part, for each coding-agent session. It is beta software. Interfaces, schemas and results may change between releases.

# What it measures

`afoot` reports three things:

- **Local energy, measured.** A CodeCarbon sampler measures the energy of your machine and attributes it to the agent's processes.
- **Agent actions, attributed.** `afoot` records tool calls and shell commands as spans. You can see energy by session, task and tool.
- **Remote inference, modelled.** `afoot` turns the token count of each model call into energy and emission estimates with EcoLogits.

# Measured and modelled stay apart

We keep the local measurement and the remote estimate in separate fields. They are not the same kind of number. CodeCarbon samples real hardware. EcoLogits models a server `afoot` cannot see, so each remote figure is a range with a minimum and a maximum. Adding the two into one total would hide that difference.

Some calls have no estimate, for example when the estimator does not know the model. `afoot` still counts their tokens. It lists the models under `models_not_estimated`. A total that includes such calls is a lower bound.

# Supported agents

| Agent       | How `afoot` collects                       |
| ----------- | ------------------------------------------ |
| Claude Code | OpenTelemetry logs, plus hooks for actions |
| Codex       | OpenTelemetry logs                         |
| OpenCode    | A plugin that `afoot setup` installs       |
| Pi          | An extension that `afoot setup` installs   |

`afoot setup` detects which of these agents you have and configures them.

# Install

`afoot` runs on macOS, Linux (x86-64) and Windows 11 (x86-64). All data stays on your machine, in a local store.

1. Download a signed binary from the [releases page](https://github.com/mlco2/agentic-footprint/releases), or build from a checkout. The [install guide](https://mlco2.github.io/agentic-footprint/get-started/installation/) covers both.
2. Run the installer. It sets up the managed CodeCarbon and EcoLogits runtime and starts the receiver.
3. Run `afoot setup` so it configures your agents, then start a new agent session.

# What a report shows

After a session, run `afoot report` for per-session results. For totals over a period, run `afoot summary --period 7d`. It prints tokens and estimated impacts as JSON. The estimates cover energy, greenhouse gas emissions, water, abiotic resource depletion and primary energy. `afoot status` shows what is installed and running, and `afoot doctor` explains why an agent's data is not arriving.

# Known limits

The [known limitations page](https://mlco2.github.io/agentic-footprint/reference/known-limitations/) lists everything `afoot` does not do yet. Three that matter most:

- Remote impacts are estimates from EcoLogits. `afoot` does not measure them.
- Only Claude Code currently supports CPU-weighted local attribution. Codex, OpenCode and Pi fall back to a wall-clock and baseline method.
- Results can lag a live session by up to a minute, because `afoot` writes to its store once a minute.

# Desktop app

The CodeCarbon desktop app can show these results in its Agents tab. You can find it at [mlco2/codecarbon-gui](https://github.com/mlco2/codecarbon-gui).

# Try it and tell us what breaks

The code is MIT licensed. Read the [documentation](https://mlco2.github.io/agentic-footprint/) and find the [source](https://github.com/mlco2/agentic-footprint) on GitHub. This is a beta, so we need your reports. Open an issue in the [repository](https://github.com/mlco2/agentic-footprint/issues) with what you ran and what you saw.
