# Samantha Project — Build Your Own Samantha

**Open the door to creativity for everyone.**  
**Born in Imazu, nurtured by the world.**

*AI to Washi — Imazu, Ehime, Japan | Research initiated: December 17, 2026 | GitHub opened: December 27, 2026 | Non-commercial open assistive-technology & creative AI research*

**[日本語版 README はこちら (Japanese README)](README.ja.md)** · **[Discussions](https://github.com/masaru-szk/Samantha-Project/discussions)** · **[Founding Vision & Origin](docs/VISION_AND_ORIGIN.md)**

---

> **Learn. Connect. Experiment. Create.**
>
> Rather than presenting a finished black box, **Build Your Own Samantha** is a phased, partwork-style open research series. Starting from a single everyday PC — with **no expensive specialized hardware and no mandatory paid AI services** — anyone can build, test, and adapt Samantha piece by piece. Each issue is designed to work as independently as possible so you can gain practical value even if you only build partway.
>
> *Technology should adapt to people, rather than requiring people to adapt to technology.*  
> *If there is already a boat that can take us across the river, why build another one?*

> ⚠️ **Important Notice**: This project is an open experimental research prototype and is **NOT a medical device, life-support system, or emergency notification system**. See [`SAFETY.md`](SAFETY.md).

---

## 1. Overall System Vision

The **Human** is always the final decision-maker. AI assists by offering candidates and reducing operational burden, **ROS 2** serves as the local digital nervous system linking independent organs, and an **independent safety control path** (shown in red) protects human agency. Unit-verified prototypes, experimental components, and future integrated visions are clearly separated below.

![Build Your Own Samantha — Overall Architecture](docs/diagrams/samantha_architecture_en.svg)

> **Accessible text summary (for screen readers & mobile)**: The human sits at the top with final control over intent, selection, approval, rejection, and stop. On the left, sensory inputs (verified keyboard; experimental microphone/camera; future external switches) feed into the central **ROS 2 Digital Nervous System** (Issue #1, localhost-only). On the right, an **independent red safety control path** (confirmation gate, independent stop/cancel, disconnect watch) connects directly between the human and ROS 2. Below ROS 2 sit the Brain (local AI primary, optional cloud AI), user-owned Memory, and Samantha Domino sequence control (mock 21-step verified), leading to experimental communication/voice/creative organs and future community extensions.

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for the interactive Mermaid version (English & Japanese), the lab evidence boundary map, and the honest verification matrix.

---

## 2. Inaugural Issue #1 (Published — [`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01)): The Digital Nervous System

**Theme**: *The Digital Nervous System — Your First ROS 2 Connection*

Start here: [`issues/01-nervous-system/README.md`](issues/01-nervous-system/README.md) ([日本語版](issues/01-nervous-system/README.ja.md)) · **Release**: [`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01)

- Pure Python stdlib + ROS 2 (`rclpy`, `std_msgs`) — **zero GUI, zero camera/mic, zero paid API**
- `env_check.py`: Diagnose Python, UTF-8 stdio, `LOCALHOST` scope, and ROS 2 node lifecycle
- `talker_cli.py` & `listener_cli.py`: Send and receive arbitrary UTF-8 text between independent processes
- `selftest_utf8.py`: Automated multi-process test covering Japanese, Iyo-ben, English, Korean, Chinese, French, full-width spaces (`U+3000`), symbols, emoji, continuous bursts, and fault handling
- Measured Windows 11 mini PC results (10/10 items PASS, 38/38 UTF-8 byte-exact): [`docs/EXPERIMENT_REPORT_01.md`](docs/EXPERIMENT_REPORT_01.md)

---

## 3. Phased Publication Roadmap (Provisional)

> *Note*: Local research verification status and GitHub publication status are kept strictly separate.

![Build Your Own Samantha — Phased Roadmap](docs/diagrams/samantha_roadmap_en.svg)

> **Accessible text summary**: Issue #1 is published on GitHub (`v0.1.0-issue01`). Issue #2 has completed a first 4-model CPU lab pilot and its materials are under review (unpublished). Issues #3, #5, and #8 are unit- or mock-verified in the lab (unpublished); Issues #4, #6, #7, and #9 are experimental in the lab (unpublished); Issue #10+ represents future global co-creation alongside ongoing monthly local-AI comparisons.

| Issue | Theme | Lab Research Status | GitHub Release Status |
|---|---|---|---|
| **#1** | **ROS 2 — The Digital Nervous System** | **Built & Verified (Win 11)** | **Published ([`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01) · [`issues/01-nervous-system/`](issues/01-nervous-system/))** |
| **#2** | **Local AI Comparative Study — Ollama, Liquid AI, etc.** | **Hardware Benchmark Complete (4 models, 1 pass)** | **Reproduction Materials in Preparation (Not Yet Published)** |
| #3 | Keyboard Input & Human Confirmation Gate | Unit Verified in Lab | Not Yet Published |
| #4 | ROS 2 + LLM & Samantha One Button | Experimental in Lab | Not Yet Published |
| #5 | Samantha Domino — Sequence Control | Mock 21-Step Verified in Lab | Not Yet Published |
| #6 | Camera & Facial Expression Recognition | Experimental in Lab | Not Yet Published |
| #7 | Microphone & Local Speech Recognition | Experimental in Lab | Not Yet Published |
| #8 | Music, Image & Creative Support | Unit Verified in Lab | Not Yet Published |
| #9 | Samantha Call — Voice Dialogue | Lab: 1 Live Handoff, Manual Recovery | Not Yet Published |
| #10+ | Existing Assistive Tech Integration & Global Co-Creation | Future Vision | Future Vision (Global Community) |

### Issue #2 Preview — What should survive a change of AI?
1. **Four free local models on one everyday PC**: On one 16 GB mini PC (CPU-only, Ollama), we ran 14 synthetic Japanese prompts across four compact models — **Qwen3** (`1.7B`, `0.6B`; Apache-2.0) and **Liquid AI** (`LFM2.5-1.2B-JP`, `LFM3-1.7B`; LFM Open License v1.0). Rather than a single quality ranking, results showed **usage-pattern differences**: LFM models started responding in ~0.29–0.34 s during continued turns, but took ~2.4–3.2 s when conversation history was reset. Across all four models, explicit appointment-time phrasing and bare `STOP` formatting (`0/4`) remained open challenges.
2. **Switching AI without repeating your choice**: Imagine choosing a blue cover as your usual setting, then asking for yellow just for today. In three separate model switches — passing **only approved settings and the user's latest message, never the previous AI's reply** — all three switches preserved both colors, two also returned the name *Samantha*, and the third hit its output token limit.

We have **completed the initial local hardware comparison**, while the **third-party reproducible text benchmark package** (no microphone, ROS 2, or paid AI account required; standalone local runner and second-PC verification) is **currently in preparation and not yet published**. Model weights are not bundled; each model remains governed by its own license. Looking ahead, **investigating lightweight local AI models suited to regional dialects and accents around the world** is positioned as an open collaborative research theme alongside Issue #2 and our monthly comparisons. See [`docs/ROADMAP.md`](docs/ROADMAP.md).

**Separate voice-trial note (Issue #9 lab update)**: In an independent voice trial, a spoken local wake call handed off to a live conversation once. When the active-call indicator disappeared, the local handoff bridge stopped safely, and standby listening was restored manually. Keeping the user's stop path independent of any AI model remains mandatory. See [`SAFETY.md`](SAFETY.md).

---

## 4. Design Principles & Founding Story

Born from a care manager's non-commercial assistive-technology research in Imazu, Ehime, Japan — combining everyday care insight with PLC-inspired deterministic sequential control (*Samantha Domino*):

- **Human intention comes first**: AI proposes; humans decide.
- **Wait, stop, go back, choose again**: Even when every machine is ready, the system waits for human confirmation.
- **Reuse existing technologies**: Build modular ROS 2 organs rather than a monolithic black box.
- **Protect personal privacy**: Personal context, private memories, voice recordings, and raw logs stay out of public releases. The Issue #2 CPU pilot used synthetic text only. Optional cloud voice sessions transmit microphone audio to the provider and may store transcripts on the computer — review those boundaries before connecting.
- **Honest boundaries**: Clearly distinguish unit-verified prototypes from future integration goals.

Read the complete founding manifesto and *Samantha Domino Phase 01* baseline (21 mock steps, 15/15 tests, 10,000 stale-signal rejections) in [`docs/VISION_AND_ORIGIN.md`](docs/VISION_AND_ORIGIN.md).

---

## 5. Documentation & Verification Index

- [`docs/VISION_AND_ORIGIN.md`](docs/VISION_AND_ORIGIN.md) — Preserved founding manifesto (Dec 27, 2026) & Domino Phase 01 baseline
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — System architecture diagrams (SVG + Mermaid, EN/JA), lab evidence boundary map, and verification matrix
- [`docs/ROADMAP.md`](docs/ROADMAP.md) — Full phased publication plan & Issue #2 CPU pilot results (including continued vs. reset latency)
- [`docs/SETUP_ROS2.md`](docs/SETUP_ROS2.md) — ROS 2 setup (Windows Pixi verified; Ubuntu Linux unverified upstream guide)
- [`docs/TOPIC_CONTRACT.md`](docs/TOPIC_CONTRACT.md) — `/samantha/*` topic contract, Domain isolation, `LOCALHOST` rules, and offline observation boundary
- [`docs/EXPERIMENT_REPORT_01.md`](docs/EXPERIMENT_REPORT_01.md) — Issue #1 verification measurements & reproducible test procedure
- [`SAFETY.md`](SAFETY.md) — Human-centered safety principles, privacy boundaries, disclaimers, and known bugs/limitations
- [`LICENSE`](LICENSE) & [`NOTICE`](NOTICE) — Apache License 2.0 & attribution notice
- [`docs/SHA256_MANIFEST.txt`](docs/SHA256_MANIFEST.txt) — SHA-256 checksums for all published files

---

## 6. Join the Global Community & License

We are not presenting a finished Samantha — we are planting a seed. Engineers, researchers, artists, caregivers, assistive-technology users, people with disabilities, and curious builders around the world are welcome in [GitHub Discussions](https://github.com/masaru-szk/Samantha-Project/discussions) in **any language**.

### No Coding Required — Ways Anyone Can Participate
You do **not** need programming experience, ROS 2, or specialized hardware to shape this research:
- **Share a short fictional phrase or dialect expression**: Tell us a short phrase in your language, regional dialect, or local accent where dropping one word changes what a person wants (along with its intended meaning) — helping guide our future collaborative research on local AI models suited to dialects and accents worldwide.
- **Share what you never want to repeat**: Tell us which everyday preferences or temporary corrections should survive when an AI model changes.
- **Share real-world input friction**: Tell us which steps feel hardest with your current input method (voice, single switch, keyboard, eye gaze, etc.).
- *Privacy reminder*: Please share fictional examples only — do not post real names, voice recordings, medical details, or private situations.

### License & Third-Party Models
This project is conducted as non-commercial personal research, and its published code and documentation are licensed under the **[Apache License, Version 2.0](LICENSE)** (see also [`NOTICE`](NOTICE)). Individuals, universities, research institutions, and companies are welcome to use, modify, redistribute, and commercially apply these results within the terms of Apache-2.0. Contributions submitted to this repository are accepted under Apache-2.0 Section 5 unless explicitly stated otherwise.

External AI model weights referenced in comparative studies are **not** bundled in this repository and remain subject to their upstream licenses (for example, Qwen3 under Apache-2.0; Liquid AI LFM2.5-1.2B-JP and LFM3-1.7B under **LFM Open License v1.0**). Always review upstream model terms before commercial or redistributed use.

---

**AI to Washi — Samantha Project**  
Imazu, Ehime, Japan  
*Open the door to creativity for everyone.*  
*Born in Imazu, nurtured by the world.*  
*Zero contains infinity.*
