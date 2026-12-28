# Phased Publication Roadmap — Build Your Own Samantha

> **Provisional Schedule**: This publication order is provisional and may be adjusted based on experimental findings, safety reviews, and community feedback. Every issue is designed so that participants can run it independently on an everyday PC and gain value even if they stop partway through.

---

## 1. Visual Roadmap Diagrams

### English Version
![Build Your Own Samantha Roadmap (EN)](diagrams/samantha_roadmap_en.svg)

### 日本語版
![Build Your Own Samantha 段階的公開ロードマップ (JA)](diagrams/samantha_roadmap_ja.svg)

### Mermaid Summary

> **Status Distinction（研究実証状況と GitHub 公開状況の区別）**:
> - **Issue #1 (Teal solid fill)**: **Published on GitHub** ([`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01))
> - **Issue #2 (Amber highlighted dashed)**: **Next Preview** — Local AI Comparative Study (upcoming benchmark, not yet published)
> - **Teal solid outline (#3, #5, #8)**: Unit or mock verified in local lab research (**Not yet published on GitHub**)
> - **Amber dashed outline (#4, #6, #7, #9)**: Experimental in local lab research (**Not yet published on GitHub**)
> - **Slate dotted outline (#10+)**: Future vision — **Global Co-Creation** with participants worldwide

```mermaid
flowchart LR
    I1["#1 ROS 2: Digital Nervous System<br/>Published (v0.1.0-issue01)"] --> I2["#2 NEXT PREVIEW: Local AI Study<br/>Ollama • Liquid AI etc."]
    I2 --> I3["#3 Keyboard & Confirmation Gate<br/>Lab Unit Verified / Unpublished"]
    I3 --> I4["#4 ROS 2 + LLM & One Button<br/>Lab Experimental / Unpublished"]
    I4 --> I5["#5 Samantha Domino<br/>Lab Mock Verified / Unpublished"]
    I5 --> I6["#6 Camera & Face Switch<br/>Lab Experimental / Unpublished"]
    I6 --> I7["#7 Mic & Local ASR<br/>Lab Experimental / Unpublished"]
    I7 --> I8["#8 Music, Image & Creative<br/>Lab Unit Verified / Unpublished"]
    I8 --> I9["#9 Samantha Call<br/>Lab Experimental / Unpublished"]
    I9 --> I10["#10+ Assistive Tech &<br/>Global Co-Creation (Future)"]

    classDef readyCls fill:#0f766e,stroke:#115e59,stroke-width:3px,color:#ffffff
    classDef nextCls fill:#fffbeb,stroke:#d97706,stroke-width:3px,stroke-dasharray:6 3,color:#92400e
    classDef labOkCls fill:#ffffff,stroke:#0f766e,stroke-width:2px,color:#115e59
    classDef labExpCls fill:#ffffff,stroke:#b45309,stroke-width:2px,stroke-dasharray:6 3,color:#92400e
    classDef futureCls fill:#f1f5f9,stroke:#64748b,stroke-width:2px,stroke-dasharray:2 4,color:#475569

    class I1 readyCls
    class I2 nextCls
    class I3,I5,I8 labOkCls
    class I4,I6,I7,I9 labExpCls
    class I10 futureCls
```

---

## 2. Issue-by-Issue Plan（第1号〜第10号以降）

| Issue | Theme (EN) | テーマ（日本語） | Lab Research Status | GitHub Publication Status | Goal & Standalone Value |
|---|---|---|---|---|---|
| **#1** | **ROS 2 — The Digital Nervous System** | **ROS 2 — デジタル神経系** | **Built & Verified (Win 11)** | **Published（公開済・[`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01)）** | Send and receive multilingual UTF-8 text between independent Python processes over local ROS 2 without GUI or paid APIs. |
| **#2** | **Local AI Comparative Study (Ollama, Liquid AI, etc.)** | **ローカルAI比較研究 — Ollama・Liquid AIなど** | **Next Study（これから測定）** | **Next Preview（次回予告・未公開）** | Benchmark lightweight local models on an everyday PC for response speed, RAM usage, Japanese/dialect comprehension, and fragmented-intent reconstruction. |
| **#3** | **Keyboard Input & Human Confirmation Gate** | **キーボード入力・本人確認ゲート** | Unit Verified in Lab | Not Yet Published（未公開） | Combine clean text input with a fail-closed human approval/rejection/timeout gate (fixing pre-input buffering prior to release). |
| **#4** | **ROS 2 + LLM & Samantha One Button** | **ROS 2とLLM・Samantha One Button** | Experimental in Lab | Not Yet Published（未公開） | Connect local-first LLMs over ROS 2 to turn short input fragments into human-selectable candidates using a single switch or key. |
| **#5** | **Samantha Domino — Sequence Control** | **Samantha Domino — 順序制御** | Mock 21-Step Verified in Lab | Not Yet Published（未公開） | Publish the deterministic state machine and ROS 2 multi-node simulation for pausing, going back, choosing again, and independent stop. |
| **#6** | **Camera & Facial Expression Switch** | **カメラ・表情認識** | Experimental in Lab | Not Yet Published（未公開） | Refactor webcam facial-landmark detection into a generic, non-hardcoded `/samantha/virtual_switch` node (with explicit safety limits). |
| **#7** | **Microphone & Local Speech Recognition** | **マイク・ローカル音声認識** | Experimental in Lab | Not Yet Published（未公開） | Device-agnostic local ASR (`faster-whisper`) publishing UTF-8 utterances to `/samantha/input/speech` with zero cloud audio upload. |
| **#8** | **Music, Image & Creative Support Organs** | **音楽・画像・創作支援** | Unit Verified in Lab | Not Yet Published（未公開） | Modular ROS 2 local audio playback and image review/conversion nodes using clean open sample fixtures (no proprietary/copyrighted binaries). |
| **#9** | **Samantha Call — Voice Dialogue** | **Samantha Call — 音声対話** | Experimental in Lab | Not Yet Published（未公開） | Local wake-word standby, safe microphone lock/handoff, and swappable dialogue backends once detection reliability and stability are validated. |
| **#10+** | **Assistive Tech Integration & Global Co-Creation** | **既存支援技術との連携・世界の参加者による共創** | Future Vision | Future Vision（将来構想） | Bridge existing assistive software, external switches, smart home devices, and community-contributed organs built by participants worldwide. |

---

## 3. Preview of Issue #2: Local AI Comparative Study（第2号予告編）

> **Note on Unverified Performance**: No benchmark conclusions are claimed ahead of measurement. All model candidates will be evaluated transparently on identical local tasks, and both strengths and failure modes will be published.

### Why Issue #2 Comes Immediately After the Digital Nervous System
Once your PC has a working ROS 2 digital nervous system (Issue #1), the next question is: **which free, lightweight local AI can act as Samantha's "brain" on an ordinary PC without paid cloud APIs?**

### Planned Scope & Candidates
- **Runtime**: Existing local **Ollama** environment (zero paid API requirement, local-only inference).
- **Candidate Models (Provisional)**:
  - **Liquid AI** lightweight Japanese-focused models (e.g., LFM2 Japanese candidates, subject to local Ollama availability and license check)
  - Existing local baselines such as **Qwen3** (`0.6B` / `1.7B` / lightweight quantized variants) and other compact open-weight Japanese-capable models
- **Planned Evaluation Axes**:
  1. **Response Latency**: Time-to-first-token and end-to-end completion time on CPU / consumer mini-PC hardware
  2. **Memory Footprint**: Peak RAM / RSS consumption during load and inference
  3. **Japanese & Regional Dialect Understanding**: Natural handling of Japanese and regional expressions (such as Iyo-ben) without forcing rigid textbook phrasing
  4. **Fragmented-Intent Reconstruction & Safety Honesty**: Turning 2–3 short keywords into helpful candidate sentences while **respecting live negation/correction** and **avoiding hallucinated facts** (such as invented times or actions)

### What You Will Be Able to Do with Issue #2 Alone
Even without ROS 2 organs attached yet, anyone with an ordinary PC and Ollama will be able to run the reproducible local benchmark script, compare candidate models on their own hardware, and choose the right local "brain" for their Samantha.
