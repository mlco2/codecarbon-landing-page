---
title: "How much GPU energy does one coding-agent task use?"
description: "Draft pilot: GPU energy per coding-agent task for four harnesses on two self-hosted open models, measured on one H100 and compared with EcoLogits."
pubDate: "Jan 12 2027"
tags: ["codecarbon", "ecologits"]
ogImage: "../../assets/images/202612-harness-footprint-card.png"
---

> **Draft pilot.** The study behind this post is a pilot by Amine Saboni, and this post covers its first block. It shows an approach for measuring the GPU energy of coding-agent tasks, not exact results: treat every number below as an indication from a small pilot, and expect it to change.

What does one coding-agent task cost the GPU when you host the model yourself? We ran a small pilot to find out, and this post shares what it found so far.

In short: the harness footprint pilot is a draft study that measured the GPU energy per coding-agent task for four harnesses (the programs that run the agent) and two self-hosted open models on one H100 GPU, and compared it with [EcoLogits](https://ecologits.ai/latest/) and [CodeCarbon](https://github.com/mlco2/codecarbon). In this pilot, we measured the GPU energy of 40 coding-agent trials. In this pilot the two models landed in different ranges: one attempted Terminal-Bench 2.1 task used 0.9 to 2.4 Wh of GPU energy on gpt-oss-120b, and 5.2 to 17.4 Wh on Qwen3.8-27B. On the same model, the harness changed energy by about 2.6 to 3.4 times. EcoLogits, an estimator built for API traffic, came out 7.5 to 27 times below the measured energy for this small, self-hosted setup.

_Part 3 of 3 in our launch series._

## Why GPU energy per coding-agent task matters

If you host the model behind your coding agent yourself, every task uses GPU energy. This pilot measured how much, and how far the usual estimates are from that measurement.

A coding agent is an AI model that works on a codebase on its own: it reads files, runs commands and edits code. The harness is the program around the model that gives it tools and runs this loop. Claude Code, Codex, Pi and OpenCode are harnesses.

## The Hugging Face Harness Leaderboard counts tasks, not energy

Joel Niklaus at Hugging Face runs the [Hugging Face Harness Leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard). It ranks coding-agent harnesses, such as Claude Code, Codex, Pi and OpenCode, by how many tasks they resolve on open models.

Its benchmarks are Terminal-Bench 2.1 and DeepSWE, run through Harbor. Terminal-Bench is a set of tasks an agent must complete in a terminal. The leaderboard reports token usage and time per trial. It does not report energy or CO₂.

So the leaderboard tells you which harness solves the most tasks, but not what one task costs in energy when you host the model yourself. A [harness footprint study](https://claude.ai/artifact/WEzjbUSNkWDtcZY7nvx284) by Amine Saboni set out to measure that, and this post summarizes its first block.

## Pilot setup: one H100, two open models, four harnesses

| Part           | In this pilot                                                                                                |
| -------------- | ------------------------------------------------------------------------------------------------------------ |
| GPU            | One H100 80GB HBM3 on Modal, in Norway (Bulk N01)                                                            |
| Serving        | vLLM 0.33.0, prefix caching on, one container per model                                                      |
| Models         | Qwen3.8-27B (dense) and gpt-oss-120b (mixture of experts)                                                    |
| Harnesses      | pi, OpenCode, Codex and Claude Code, using the leaderboard's runner and settings                             |
| Tasks          | Five Terminal-Bench 2.1 tasks, one attempt each, run concurrently: 20 attempts per model, 40 trials in total |
| Energy reading | The NVML energy counter, read once a second over each harness's window                                       |

Modal is a cloud platform that rents out GPUs. vLLM is an open source server for running language models. Prefix caching reuses work when many requests start with the same text.

A dense model uses all its weights for every token. A mixture-of-experts model uses only a part of them each time.

NVML is NVIDIA's library for reading GPU sensors, and the window is the time span when that harness was running. The study compared this reading with CodeCarbon and EcoLogits for the same calls.

## Read the caveats first

Please read these before the results, because they limit what the numbers can tell you.

- The sample is small: five tasks per cell, with no confidence intervals. The leaderboard runs three attempts per task, and this pilot runs one.
- Only the GPU is measured. Host CPU, DRAM, network, cooling, sandbox CPU and memory are left out, and they are not zero. No PUE is applied. PUE is the factor data centres use to add cooling and other building overhead to the energy of the computers.
- Embodied emissions from manufacturing are not counted.
- The server was lightly loaded. Five agents on a GPU that can batch 64 is light work, and a busier shared server would batch more. Batching means the GPU handles many requests together, which makes each one cheaper.
- The setup deviates from the leaderboard. The study used its own endpoint, Modal sandboxes and a patched chat template for Codex and Claude Code on Qwen.
- Neither model is on the leaderboard, so these are not leaderboard entries.
- This is the first block of a pilot. Later blocks may change the numbers.

## What the pilot found

All findings below are from this pilot only.

### The model sets the scale

The chart shows GPU energy per attempted task for each harness, on both models:

![Harness footprint pilot chart of GPU energy per attempted coding-agent task by harness: gpt-oss-120b ranges from 0.9 to 2.4 Wh, Qwen3.8-27B from 5.2 to 17.4 Wh, and the harness order differs between the two models.](../../assets/images/202612-harness-footprint-energy.png)

In our runs, GPU energy per attempted task, measured with NVML on one H100, was 0.9 to 2.4 Wh on gpt-oss-120b, and 5.2 to 17.4 Wh on Qwen3.8-27B. "Per attempted task" means the GPU energy is divided over all attempts, failed ones included.

The two models landed in different ranges. They also differ in size and setup (Qwen needed a patched chat template), so this is not a clean comparison of models. On the same model and GPU, harnesses differed by about 2.6 to 3.4 times.

We made this chart from the study's data. The [chart script and data](https://github.com/mlco2/codecarbon-landing-page/tree/main/scripts/charts/202612-harness-footprint) are in the website repository. One caveat: each dot rests on five tasks, with no confidence intervals.

### The harness ranking flips

In this pilot, Claude Code is the most expensive harness on Qwen and the cheapest on gpt-oss.

So the cheapest harness on one model can be the most expensive on the other. Harness efficiency may depend on how the model behaves inside the harness. That is a hypothesis: the pilot did not test it.

The caveat: Codex and Claude Code ran with a patched chat template on Qwen, and each task had one attempt where the leaderboard runs three.

### Idle GPU power is a cost in its own right

In our measurements on one H100, the loaded idle floor is about 120 W, and it accounts for 24 to 39% of active-window energy. The idle floor is the power the GPU draws with a model loaded but no work to do. The active window is the time the harness was running.

A large share of the energy goes to a GPU that is waiting, so idle draw is a cost in its own right.

The server was lightly loaded. A busier shared server would batch more requests, so treat this as a light-load case.

### Most tokens are input

Across the runs, 88 to 98% of the tokens were input. Tokens are the small pieces of text a model reads (input) and writes (output).

In this pilot, power stayed nearly flat while the server worked, so energy seemed to track busy time more than token count. Harnesses that kept the model busy longer used more energy.

This is a GPU-only measurement. Host CPU, memory and network are left out.

### Carbon is modelled only

At Norway's grid mix (28.1 g/kWh), the modelled carbon comes to 0.03 to 0.07 g CO₂e per task on gpt-oss and 0.14 to 0.49 g on Qwen.

These numbers come from a grid factor, not from a measurement. Also, no PUE is applied and embodied emissions are not counted.

## What this means for energy estimates of self-hosted agents

### EcoLogits estimates against measured GPU energy

EcoLogits is an open source tool that estimates the energy and emissions of calls to hosted AI models. In this pilot, EcoLogits came out 7.5 to 27 times below the measured GPU energy. The study suggests three likely reasons, not yet tested one by one:

1. Batching: EcoLogits assumes a well-batched provider, while this server ran five agents at once.
2. Idle floor: EcoLogits has no term for the idle draw of a loaded GPU.
3. Input tokens: most tokens were input, and a per-output-token model misses most of that prefill work. Prefill is the step where the model reads the input before it writes anything.

EcoLogits is built for API traffic, and for that use this gap is not a flaw. A self-hosted, lightly loaded agent box is a different case, and it may need a measured factor or one made for that setting.

We are also adding missing open models to the EcoLogits registry (the model registry behind EcoLogits).

### CodeCarbon GPU energy against NVML

CodeCarbon is our open source tool that measures the energy a computer uses, as the [CodeCarbon documentation](https://docs.codecarbon.io/) explains. In this pilot, its GPU figure matched the study's NVML integration within 1% on every window. We expected that, because both read the same counter.

The match checks the integration and the window alignment, but it does not check the sensor.

### If you use coding agents rather than host models

[Agentic Footprint (`afoot`)](https://mlco2.github.io/agentic-footprint/) attributes energy per session. The study's next step is to use it inside the task sandbox, with the remote model priced from these measurements.

## Frequently asked questions

### How much GPU energy does a coding-agent task use?

In this pilot, one attempted Terminal-Bench 2.1 task used 0.9 to 2.4 Wh of GPU energy on gpt-oss-120b and 5.2 to 17.4 Wh on Qwen3.8-27B, on one H100. Each figure rests on five tasks with no confidence intervals. The study is a draft, so these numbers may change.

### Does the harness change the energy use?

In this pilot, harnesses on the same model and GPU differed by about 2.6 to 3.4 times, and the ranking flipped between the two models. The two models landed further apart than the harnesses did, though the models also differ in size and setup. These results come from a draft study with one attempt per task.

### Why are EcoLogits estimates lower than the measured energy?

In this pilot, EcoLogits came out 7.5 to 27 times below the measured GPU energy. The draft study suggests three likely reasons: a lightly batched server, the idle draw of a loaded GPU, and the many input tokens. EcoLogits is built for API traffic, where this gap is not a flaw.

### Does the pilot measure the full carbon footprint?

No. In this pilot only the GPU is measured: host CPU, memory, network and cooling are left out, no PUE is applied and embodied emissions are not counted. The carbon figures are modelled from Norway's grid mix, and the study is still a draft.

## Next steps

The study is still in progress. The next block runs Agentic Footprint inside the task sandbox, so energy is attributed per session and per tool.

The first measured energy profiles, still indicative, are about 1.34 J per output token for gpt-oss-120b and 4.54 J per output token for Qwen3.8-27B. They carry error bands of 30% and 20%, and they are not yet in a release.

We set out to learn what one coding-agent task costs the GPU when you host the model yourself. To follow along, read the [harness footprint study draft](https://claude.ai/artifact/WEzjbUSNkWDtcZY7nvx284) and keep an eye on this blog. We will update this post as the study measures more. Thanks to Amine Saboni for running the study, and to Joel Niklaus for the [Hugging Face Harness Leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard) and its open runner, which this pilot reuses.

## Read next

- Part 1: [measure the energy bill of your AI coding agent with afoot](/blog/agentic-footprint-coding-agent-energy/)
- Part 2: [CodeCarbon desktop app: your CO₂ footprint in the menu bar](/blog/codecarbon-desktop-app/)
