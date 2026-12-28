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

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for the interactive Mermaid version (English & Japanese) and honest verification status of every component.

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

| Issue | Theme | Lab Research Status | GitHub Release Status |
|---|---|---|---|
| **#1** | **ROS 2 — The Digital Nervous System** | **Built & Verified (Win 11)** | **Published ([`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01) · [`issues/01-nervous-system/`](issues/01-nervous-system/))** |
| **#2** | **Local AI Comparative Study — Ollama, Liquid AI, etc.** | **Upcoming Study** | **Next Preview (Not Yet Published)** |
| #3 | Keyboard Input & Human Confirmation Gate | Unit Verified in Lab | Not Yet Published |
| #4 | ROS 2 + LLM & Samantha One Button | Experimental in Lab | Not Yet Published |
| #5 | Samantha Domino — Sequence Control | Mock 21-Step Verified in Lab | Not Yet Published |
| #6 | Camera & Facial Expression Recognition | Experimental in Lab | Not Yet Published |
| #7 | Microphone & Local Speech Recognition | Experimental in Lab | Not Yet Published |
| #8 | Music, Image & Creative Support | Unit Verified in Lab | Not Yet Published |
| #9 | Samantha Call — Voice Dialogue | Experimental in Lab | Not Yet Published |
| #10+ | Existing Assistive Tech Integration & Global Co-Creation | Future Vision | Future Vision (Global Community) |

### Next Preview — Issue #2: Local AI Comparative Study
Coming next, we will benchmark lightweight local AI models using **Ollama** — including **Liquid AI** Japanese-focused candidates alongside compact open-weight baselines — comparing response latency, memory consumption, Japanese/regional dialect understanding, and fragmented-intent reconstruction on an ordinary PC. Unverified performance is never claimed ahead of measurement. See [`docs/ROADMAP.md`](docs/ROADMAP.md).

---

## 4. Design Principles & Founding Story

Born from a care manager's non-commercial assistive-technology research in Imazu, Ehime, Japan — combining everyday care insight with PLC-inspired deterministic sequential control (*Samantha Domino*):

- **Human intention comes first**: AI proposes; humans decide.
- **Wait, stop, go back, choose again**: Even when every machine is ready, the system waits for human confirmation.
- **Reuse existing technologies**: Build modular ROS 2 organs rather than a monolithic black box.
- **Protect personal privacy**: Personal context, memories, and raw logs stay on the user's device.
- **Honest boundaries**: Clearly distinguish unit-verified prototypes from future integration goals.

Read the complete founding manifesto and *Samantha Domino Phase 01* baseline (21 mock steps, 15/15 tests, 10,000 stale-signal rejections) in [`docs/VISION_AND_ORIGIN.md`](docs/VISION_AND_ORIGIN.md).

---

## 5. Documentation & Verification Index

- [`docs/VISION_AND_ORIGIN.md`](docs/VISION_AND_ORIGIN.md) — Preserved founding manifesto (Dec 27, 2026) & Domino Phase 01 baseline
- [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) — System architecture diagrams (SVG + Mermaid, EN/JA) and verification boundaries
- [`docs/ROADMAP.md`](docs/ROADMAP.md) — Full phased publication plan & Issue #2 preview
- [`docs/SETUP_ROS2.md`](docs/SETUP_ROS2.md) — ROS 2 setup (Windows Pixi verified; Ubuntu Linux unverified upstream guide)
- [`docs/TOPIC_CONTRACT.md`](docs/TOPIC_CONTRACT.md) — `/samantha/*` topic contract, Domain isolation, and `LOCALHOST` rules
- [`docs/EXPERIMENT_REPORT_01.md`](docs/EXPERIMENT_REPORT_01.md) — Issue #1 verification measurements & reproducible test procedure
- [`SAFETY.md`](SAFETY.md) — Human-centered safety principles, disclaimers, and known bugs/limitations
- [`LICENSE`](LICENSE) & [`NOTICE`](NOTICE) — Apache License 2.0 & attribution notice
- [`docs/SHA256_MANIFEST.txt`](docs/SHA256_MANIFEST.txt) — SHA-256 checksums for all published files

---

## 6. Join the Global Community & License

We are not presenting a finished Samantha — we are planting a seed. Engineers, researchers, artists, caregivers, people with disabilities, and curious builders around the world are welcome to share ideas and feedback in [GitHub Discussions](https://github.com/masaru-szk/Samantha-Project/discussions).

This project is conducted as non-commercial personal research, and its published code and documentation are licensed under the **[Apache License, Version 2.0](LICENSE)** (see also [`NOTICE`](NOTICE)). Individuals, universities, research institutions, and companies are welcome to use, modify, redistribute, and commercially apply these results within the terms of Apache-2.0. Contributions submitted to this repository are accepted under Apache-2.0 Section 5 unless explicitly stated otherwise.

---

**AI to Washi — Samantha Project**  
Imazu, Ehime, Japan  
*Open the door to creativity for everyone.*  
*Born in Imazu, nurtured by the world.*  
*Zero contains infinity.*
