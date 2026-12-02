---
title: "Your AI coding agent has an energy bill. See it with afoot"
description: "Agentic Footprint (afoot) is a free, open-source tool to measure the energy use and carbon footprint of AI coding agents like Claude Code and Codex."
pubDate: "Dec 08 2026"
tags: ["codecarbon", "ecologits"]
heroImage: "../../assets/images/202612-agentic-footprint-flow.png"
ogImage: "../../assets/images/202612-agentic-footprint-card.png"
---

We use coding agents every day and had no idea what one session costs in energy. You ask a coding agent to fix a failing test. In one session it reads files, runs the tests, calls a model hundreds of times and runs shell commands along the way. When it is done, you see the diff. You do not see the energy behind it: some of it used on your own computer, the rest on the model provider's servers. Most tools show you neither number, so we built one that does.

So we measured ourselves. On the afternoon we prepared this launch with Claude Code, `afoot` counted 1,579 model calls across our sessions. [EcoLogits](https://ecologits.ai/latest/) puts their remote energy at 2.3 to 4.4 kWh, or 0.9 to 1.7 kg of CO₂e. That is about the CO₂ of driving 5 to 10 km in an average car, using the [UK government's conversion factor](https://www.gov.uk/government/publications/greenhouse-gas-reporting-conversion-factors-2023) of 0.17 kg CO₂e per km that the CodeCarbon desktop app also uses. These are estimates for the remote model calls only, which is why they come as a range.

[Agentic Footprint (`afoot`)](https://mlco2.github.io/agentic-footprint/) is a free, open-source command-line tool from [CodeCarbon](https://github.com/mlco2/codecarbon) that measures the energy your computer uses during each coding-agent session and estimates the energy and emissions of the remote model calls, for Claude Code, Codex, OpenCode and Pi. We are releasing it today, so you can measure the energy use and carbon footprint of AI coding agents session by session. A coding agent is an AI assistant that works in your project on its own.

_Part 1 of 3 in our launch series._

<video controls preload="none" playsinline poster="/videos/afoot-launch-poster.jpg" style="width:100%;border-radius:0.5rem" aria-label="26-second launch video for Agentic Footprint, with captions">
  <source src="/videos/afoot-launch.mp4" type="video/mp4" />
</video>

_Our 26-second launch video, with captions. Music generated with Stable Audio 2.5 by Stability AI._

Here is what you get:

- **Local energy, measured:** a CodeCarbon sampler measures the energy your computer uses and attributes it to the agent's processes.
- **Remote impact, estimated:** EcoLogits turns the tokens of each model call into a range of energy and emission estimates.
- **A breakdown by step:** tool calls and shell commands are recorded, so you can see energy by session, by task and by tool.
- **Data that stays with you:** everything is kept in a local store on your machine.

It is beta software, so interfaces, schemas and results may change between releases. In this post you will learn what `afoot` measures, how to try it in a few commands, and where its numbers stop.

> **Try it**
>
> 1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then paste the [install command below](#how-to-install-and-run-afoot) into your terminal.
> 2. Run `afoot setup` to start the receiver and configure the agents you have.
> 3. Work with your agent as usual, then run `afoot report` to see your per-session results.

## What afoot measures in a coding-agent session

`afoot` builds on two open-source projects. CodeCarbon measures the electricity your computer uses, as the [CodeCarbon documentation](https://docs.codecarbon.io/) explains. EcoLogits estimates the energy and emissions of a call to a hosted AI model.

### Local energy on your machine

On your machine, a CodeCarbon sampler measures the energy your computer uses and attributes it to the agent's processes. This number comes from real hardware, not from a model.

The trade-off is in the split between processes. It is most precise for Claude Code, as the known limits below explain.

### Energy per tool call and shell command

`afoot` also records the agent's tool calls and shell commands as spans. A span is one timed step, with a start and an end, such as one test run. That way you can see energy by session, by task and by tool.

The trade-off is timing. `afoot` writes to its store once a minute, so the breakdown can trail a live session.

### Remote inference energy, estimated with EcoLogits

For the remote side, `afoot` takes the token count of each model call and uses EcoLogits to turn it into energy and emission estimates. Tokens are the small pieces of text a model reads and writes, so more tokens usually means more work on the server.

The trade-off is certainty. EcoLogits models a server that `afoot` cannot see, so each remote figure is a range with a minimum and a maximum.

## Why we keep measured and modelled apart

The local measurement and the remote estimate live in separate fields, because they are different kinds of number. CodeCarbon samples real hardware, and EcoLogits models a server. If we added the two into one total, you would lose sight of that difference.

Sometimes there is no estimate at all, for example when the estimator does not know the model. `afoot` still counts the tokens for those calls and lists the models under `models_not_estimated`. Any total that includes such calls is a lower bound: the real figure is at least that high.

## Supported coding agents: Claude Code, Codex, OpenCode and Pi

| Agent       | How `afoot` collects                       |
| ----------- | ------------------------------------------ |
| Claude Code | OpenTelemetry logs, plus hooks for actions |
| Codex       | OpenTelemetry logs                         |
| OpenCode    | A plugin that `afoot setup` installs       |
| Pi          | An extension that `afoot setup` installs   |

OpenTelemetry is an open standard that many tools use to send logs and traces. Hooks are small scripts the agent runs at set moments, such as before a tool call.

You do not have to wire these up by hand: `afoot setup` detects which of these agents you have and configures them.

## How to install and run afoot

`afoot` runs on macOS, Linux (x86-64) and Windows 11 (x86-64). On macOS or Linux, install [uv](https://docs.astral.sh/uv/getting-started/installation/) first, then paste this into your terminal. It picks the binary for your machine from the [latest afoot release](https://github.com/mlco2/agentic-footprint/releases/latest), checks it against the release's SHA-256 checksum, and runs the installer:

```sh
case "$(uname -sm)" in
  "Darwin arm64")  TARGET=aarch64-apple-darwin ;;
  "Darwin x86_64") TARGET=x86_64-apple-darwin ;;
  *)               TARGET=x86_64-unknown-linux-gnu ;;
esac
BASE=https://github.com/mlco2/agentic-footprint/releases/latest/download
SHA=$(curl -LsSf "$BASE/SHA256SUMS" | awk -v f="afoot-$TARGET" '$2 == f {print $1}')
curl -LsSf https://raw.githubusercontent.com/mlco2/agentic-footprint/main/install.sh | \
  AFOOT_BINARY_URL="$BASE/afoot-$TARGET" AFOOT_BINARY_SHA256="$SHA" \
  sh -s -- --yes
```

On Windows, or to build from source, follow the [Agentic Footprint install guide](https://mlco2.github.io/agentic-footprint/get-started/installation/).

The installer sets up the managed CodeCarbon and EcoLogits runtime. By default it also starts a background receiver, a small process that collects the data your agents send. It also configures the agents it detects, such as the Claude Code settings and the Codex config. Pass `--no-setup` if you only want the binary.

Once it is installed, configure your agents and check that data can arrive:

```sh
afoot setup          # start the receiver and configure the agents you have
afoot doctor         # check that data can arrive
```

Run `afoot setup` again whenever you want to reconfigure your agents. Then start a new session with Claude Code, Codex, OpenCode or Pi and work as usual. When the session is done, print the per-session results:

```sh
afoot report         # per-session results, printed as JSON
```

For totals over a period, ask for a summary:

```sh
afoot summary --period 7d   # totals as JSON
```

The summary has tokens and estimated impacts. The estimates cover energy, greenhouse gas emissions, water, abiotic resource depletion and primary energy. Abiotic resource depletion is the use of non-living resources such as metals and minerals.

Here is what `afoot summary --period 7d` prints, trimmed. The data comes from a replayed Codex fixture, not from a real working session:

```json
{
  "period": { "name": "7d" },
  "totals": {
    "calls": 3,
    "estimated_calls": 3,
    "sessions": 1,
    "tokens": { "input": 41147, "output": 48, "total": 67435 },
    "remote": {
      "energy": { "total": { "min": 0.0011359441592407944, "max": 0.0018706247328983932 }, "unit": "kWh" },
      "gwp": { "total": { "min": 0.0005765890000295527, "max": 0.0008590002125435337 }, "unit": "kgCO2eq" },
      ...
    }
  },
  ...
}
```

The token total also counts cached tokens, which this trimmed output leaves out. Notice that each remote value has a `min` and a `max`. That is the range from EcoLogits, kept apart from anything measured.

To watch sessions and events live, open the debug console with `afoot console`. Its timeline shows the local energy samples for one session:

![The Agentic Footprint (afoot) debug console timeline, showing CodeCarbon local energy samples for one coding-agent session.](../../assets/images/202612-agentic-footprint-console.png)

_Data from a replayed Codex fixture plus real CodeCarbon samples._

The samples on this timeline come from CodeCarbon, so this view shows the measured half of the picture.

If something looks off, `afoot status` shows what is installed and running, and `afoot doctor` explains why an agent's data is not arriving.

## Known limits of afoot

The [afoot known limitations page](https://mlco2.github.io/agentic-footprint/reference/known-limitations/) lists everything `afoot` does not do yet. These are the ones you are most likely to run into:

- Remote impacts are estimates from EcoLogits. `afoot` does not measure them.
- Only Claude Code currently splits local energy by how much CPU each process uses. Codex, OpenCode and Pi fall back to a simpler method based on elapsed time and a baseline.
- Results can lag a live session by up to a minute, because `afoot` writes to its store once a minute.

## See agent energy in the CodeCarbon desktop app

If you would rather look at these results in a window, the CodeCarbon desktop app can show them in its Agents tab. You can find the [CodeCarbon desktop app on GitHub](https://github.com/mlco2/codecarbon-gui).

## Frequently asked questions

### How much energy does an AI coding agent use?

It depends on the session, the agent and the model. `afoot` measures the part your own computer uses with CodeCarbon and estimates the part on the provider's servers with EcoLogits. Run `afoot report` after a session to see the figures for your own work.

### Does afoot send my data anywhere?

`afoot` keeps everything it collects in a local store on your machine, so your measurements stay with you.

### Why are the remote figures ranges?

EcoLogits models a server that `afoot` cannot see, so each remote figure has a minimum and a maximum. Local energy is measured on your hardware, and `afoot` keeps the two in separate fields.

### Which coding agents and systems does afoot support?

`afoot` supports Claude Code, Codex, OpenCode and Pi. It runs on macOS, Linux (x86-64) and Windows 11 (x86-64), and `afoot setup` configures the agents it finds.

## Tell us what breaks

Next time an agent fixes a test for you, you can see what that session used on your machine, plus an estimated range for the server. The code is MIT licensed. Read the [Agentic Footprint documentation](https://mlco2.github.io/agentic-footprint/) and find the [afoot source code](https://github.com/mlco2/agentic-footprint) on GitHub.

Since this is a beta, your reports make a big difference to us. Open an issue in the [afoot issue tracker](https://github.com/mlco2/agentic-footprint/issues) and tell us what you ran and what you saw.

## Read next

- Part 2: [CodeCarbon desktop app: your CO₂ footprint in the menu bar](/blog/codecarbon-desktop-app/)
- Part 3: how much GPU energy one coding-agent task uses, in a self-hosted pilot (coming soon)
