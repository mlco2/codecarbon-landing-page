---
title: "CodeCarbon desktop app: your CO₂ footprint in the menu bar"
description: "The CodeCarbon desktop app lets you track your computer's energy use and CO2 emissions from the tray on macOS, Windows and Linux, with no code or terminal."
pubDate: "Dec 15 2026"
heroImage: "../../assets/images/202612-codecarbon-gui-dashboard.png"
tags: ["codecarbon"]
ogImage: "../../assets/images/202612-codecarbon-gui-card.png"
---

CodeCarbon is a Python package, and we wanted its numbers to reach people who never open a terminal.

You click the CodeCarbon icon in your menu bar, start a measurement, and watch the numbers move: power in watts, energy in watt-hours and emissions in grams of CO₂e. Your computer uses electricity, and making that electricity releases CO₂. Now you can see how much with one click, without writing any code.

The [CodeCarbon desktop app](https://github.com/mlco2/codecarbon-gui) is a free, open-source tray and menu-bar app for macOS, Windows and Linux that lets you track your computer's energy use and CO₂ emissions with one click. It uses [CodeCarbon](https://github.com/mlco2/codecarbon), our open source Python package that estimates the energy use and carbon emissions of a computer. You do not need a terminal or Python to use it.

_Part 2 of 3 in our series on measuring AI coding agents._

<video controls preload="none" playsinline poster="/videos/desktop-app-launch-poster.jpg" style="width:100%;border-radius:0.5rem" aria-label="23-second launch video for the CodeCarbon desktop app, with captions">
  <source src="/videos/desktop-app-launch.mp4" type="video/mp4" />
</video>

_Our 23-second launch video, with captions. Music generated with Stable Audio 2.5 by Stability AI._

Here is what you get:

- **One-click measurement:** you start and stop a measurement from the tray icon.
- **Live numbers and a history:** you see power, energy and emissions while a session runs, and totals over time after.
- **Your data on your machine:** every session goes to a local file, and uploading to the online dashboard is optional.
- **Coding agents too:** an Agents tab shows the tokens and estimated impact of four AI coding agents.

It is a public beta, and the current version is 0.1.9. The installers are not signed yet, so your system will warn you once on first launch. This post shows you how to install the app, what you see in it, and what we plan next.

> **Try it**
>
> 1. Download the file for your system from the [latest CodeCarbon desktop app release](https://github.com/mlco2/codecarbon-gui/releases/latest).
> 2. Open it. The first time, get past the one-time system warning with the steps below.
> 3. Click the CodeCarbon icon to open the panel and press **Start measuring**.
>
> The [CodeCarbon desktop app install guide](https://github.com/mlco2/codecarbon-gui/blob/main/docs/INSTALL.md) has every step.

## How to install the CodeCarbon desktop app

Download the file for your system from the [latest CodeCarbon desktop app release](https://github.com/mlco2/codecarbon-gui/releases/latest). The [CodeCarbon desktop app install guide](https://github.com/mlco2/codecarbon-gui/blob/main/docs/INSTALL.md) has the exact file names, checksum commands and uninstall steps.

The installers are not signed by Apple or Microsoft yet. We have no Apple notarization and no Windows Authenticode signature. Because of that, your system shows a one-time warning the first time you open the app. Nothing is wrong, and the steps below show how to get past it. Each release also lists `SHA256SUMS.txt`, so you can check your download.

### Install on Windows 10/11

1. Download the `.exe` or `.msi` file.
2. Double-click it. If SmartScreen says "Windows protected your PC", click **More info**, then **Run anyway**.
3. Click the CodeCarbon icon in the notification area to open the panel.

### Install on macOS

1. Download the `.dmg` for Apple silicon or for Intel.
2. Drag **CodeCarbon** into **Applications** and open it.
3. When macOS refuses to open it, go to **System Settings → Privacy & Security** and click **Open Anyway**. On macOS 14 and older, right-click the app and choose **Open**.
4. Look for the CodeCarbon icon in the menu bar. The app has no Dock icon.

### Install on Linux

1. Download the `.AppImage`, `.deb` or `.rpm` file.
2. Install it with your package manager, or make the AppImage executable and run it.
3. Open CodeCarbon from your application menu. On GNOME, install the AppIndicator extension to see the tray icon.

## What you see in the app

### Live power, energy and CO₂e

While a measurement runs, you see power in watts, energy in watt-hours and emissions in grams of CO₂e. CO₂e means CO₂ equivalent, a way to count all greenhouse gases in one unit. When you stop, you get a summary of the session.

This lets you link a task you just did to the energy it used, while it is still fresh.

### Your emissions history

The History tab shows totals for today, this week and all time, a 30-day chart, everyday equivalents such as car kilometres and phone charges, and a list of past sessions.

The History tab adds things up for you, and the equivalents turn grams of CO₂e into something easier to picture.

![The CodeCarbon desktop app History tab, with totals for today, this week and all time, a 30-day chart and everyday equivalents such as kilometres by car and phone charges.](../../assets/images/202612-codecarbon-gui-history.png)

_Screenshot from the app's documentation._

### Settings: interval, country and language

In Settings you can pick the measurement interval and your country, and choose whether to start on launch and launch at login. The app follows your system language, English or French, and you can change that in Settings too.

Your country matters because each country's electricity grid has a different carbon intensity: the same energy use leads to different emissions in different places.

### Your data stays local unless you upload it

Every session is written to a local `emissions.csv` file, in the same format as the CodeCarbon Python package. If you want your sessions online, you can sign in to the CodeCarbon dashboard and your stopped sessions appear there.

The upload is optional: nothing is uploaded unless you switch it on.

### The Agents tab for AI coding agents

The Agents tab is for AI coding agents, the assistants that write and run code for you. It shows the tokens and an estimated impact of four of them: Claude Code, Codex, OpenCode and Pi. Tokens are the small pieces of text a model reads and writes.

The numbers come from [Agentic Footprint (`afoot`)](/blog/agentic-footprint-coding-agent-energy/), a separate command-line tool with its own [Agentic Footprint documentation](https://mlco2.github.io/agentic-footprint/). The tab keeps measured and modelled values apart. Tokens are reported by the agents. Impacts are modelled for the model provider's servers, and they appear as a range, together with the number of calls that were estimated.

If `afoot` is missing, the tab offers an **Install afoot** button. The app checks the download against a pinned SHA-256 hash before it installs it. A hash is a fingerprint of the file, so a changed file will not match.

This puts agent impact in the same window as your machine's own numbers.

## How the CodeCarbon desktop app works

Under the hood, the CodeCarbon desktop app is a small Tauri 2 app written in Rust. Tauri is a framework for building desktop apps. The app bundles a frozen Python program that drives the real CodeCarbon library, so the numbers you see are the ones the Python package computes. The [CodeCarbon documentation](https://docs.codecarbon.io/) explains how it gets them.

On most laptops the CPU figure is an estimate based on CPU load and the processor's rated power. When your system exposes real measurements, the app uses those instead.

## What comes next

Code signing and notarization for macOS and Windows are on the [CodeCarbon desktop app roadmap](https://github.com/mlco2/codecarbon-gui/blob/main/docs/ROADMAP.md). Once they ship, the first-launch warnings should go away.

We also plan a per-process view and an optional helper for real power readings on Linux and macOS.

## Frequently asked questions

### Is the CodeCarbon desktop app free?

Yes. The code is MIT licensed, and you can download the installers from the latest release on GitHub. The app is a public beta, at version 0.1.9.

### Do I need Python or a terminal?

No. The app bundles a frozen Python program that drives the CodeCarbon library, so you install it like any other app and start a measurement from the tray icon.

### Why does my system warn me the first time I open the app?

The installers are not signed by Apple or Microsoft yet, so macOS and Windows show a one-time warning. The install steps above show how to get past it, and each release lists `SHA256SUMS.txt` so you can check your download.

### Does the app upload my data?

Only if you switch it on. Every session is written to a local `emissions.csv` file, and the app has no telemetry. Uploading to the CodeCarbon dashboard is optional.

## Tell us what you think

The CodeCarbon icon in your menu bar is one click away from your first measurement. The code is MIT licensed. It is a beta, so we would love to hear what breaks for you. Open an issue in the [CodeCarbon desktop app issue tracker](https://github.com/mlco2/codecarbon-gui/issues).

## Read next

- Part 1: [measure the energy bill of your AI coding agent with afoot](/blog/agentic-footprint-coding-agent-energy/)
- Part 3: how much GPU energy one coding-agent task uses, in a self-hosted pilot (coming soon)
