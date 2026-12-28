# Phased Publication Roadmap — Build Your Own Samantha

> **Provisional Schedule**: This publication order is provisional and may be adjusted based on experimental findings, safety reviews, and community feedback. Every issue is designed so that participants can run it independently on an everyday PC and gain value even if they stop partway through. Ongoing monthly local-AI comparisons run in parallel across issues without changing issue numbering.

---

## 1. Visual Roadmap Diagrams

### English Version
![Build Your Own Samantha Roadmap (EN)](diagrams/samantha_roadmap_en.svg)

### 日本語版
![Build Your Own Samantha 段階的公開ロードマップ (JA)](diagrams/samantha_roadmap_ja.svg)

> **Accessible text summary (EN / JA)**:
> - **EN**: Issue #1 (ROS 2 Digital Nervous System) is published (`v0.1.0-issue01`). Issue #2 (Local AI Study) has completed a first 4-model CPU lab pilot and its materials are under review (unpublished). Issues #3, #5, and #8 are unit- or mock-verified in the lab (unpublished). Issues #4, #6, #7, and #9 are experimental in the lab (Issue #9 has 1 live voice handoff with manual recovery, unpublished). Issue #10+ represents future global co-creation. Monthly local-AI comparisons continue across all issues.
> - **JA**：第1号（ROS 2 デジタル神経系）は公開済（`v0.1.0-issue01`）。第2号（ローカルAI比較研究）は研究室で4モデルCPU初回測定を完了し教材確認中（未公開）。第3・5・8号は単体・模擬実証済（未公開）、第4・6・7・9号は実験中（第9号は音声引渡し1例・手動復旧、未公開）、第10号以降は世界の共創です。毎月のAI定点比較は全号と並行して継続します。

### Mermaid Summary

> **Status Distinction（研究実証状況と GitHub 公開状況の区別）**:
> - **Issue #1 (Teal solid fill)**: **Published on GitHub** ([`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01))
> - **Issue #2 (Amber highlighted dashed)**: **Hardware Comparison Complete** — Third-party reproduction materials in preparation (not yet published)
> - **Teal solid outline (#3, #5, #8)**: Unit or mock verified in local lab research (**Not yet published on GitHub**)
> - **Amber dashed outline (#4, #6, #7, #9)**: Experimental in local lab research (**Not yet published on GitHub**)
> - **Slate dotted outline (#10+)**: Future vision — **Global Co-Creation** with participants worldwide

```mermaid
flowchart TB
    subgraph phaseA ["Issues 1 to 5 (Foundation and Sequence Control)"]
        direction LR
        I1["Issue 1: ROS 2 Digital Nervous System<br>Published (v0.1.0-issue01)"]
        I2["Issue 2: Local AI Study<br>Hardware Study Done / Materials Preparing"]
        I3["Issue 3: Keyboard and Confirmation Gate<br>Lab Unit Verified / Unpublished"]
        I4["Issue 4: ROS 2 + LLM and One Button<br>Lab Experimental / Unpublished"]
        I5["Issue 5: Samantha Domino<br>Lab Mock Verified / Unpublished"]
        I1 --> I2
        I2 --> I3
        I3 --> I4
        I4 --> I5
    end

    subgraph phaseB ["Issues 6 to 10+ (Sensors, Dialogue, Creation and Global Co-Creation)"]
        direction LR
        I6["Issue 6: Camera and Face Switch<br>Lab Experimental / Unpublished"]
        I7["Issue 7: Mic and Local ASR<br>Lab Experimental / Unpublished"]
        I8["Issue 8: Music, Image and Creative<br>Lab Unit Verified / Unpublished"]
        I9["Issue 9: Samantha Call<br>1 Live Handoff, Manual Recovery / Unpublished"]
        I10["Issue 10+: Assistive Tech and Global Co-Creation<br>Future Vision"]
        I6 --> I7
        I7 --> I8
        I8 --> I9
        I9 --> I10
    end

    I5 --> I6

    classDef readyCls fill:#0f766e,stroke:#115e59,stroke-width:3px,color:#ffffff
    classDef nextCls fill:#fffbeb,stroke:#d97706,stroke-width:3px,stroke-dasharray:5 5,color:#92400e
    classDef labOkCls fill:#ffffff,stroke:#0f766e,stroke-width:2px,color:#115e59
    classDef labExpCls fill:#ffffff,stroke:#b45309,stroke-width:2px,stroke-dasharray:5 5,color:#92400e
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
| **#2** | **Local AI Comparative Study (Ollama, Liquid AI, etc.)** | **ローカルAI比較研究 — Ollama・Liquid AIなど** | **Hardware Benchmark Complete (4 models, 1 pass)** | **Reproduction Materials in Preparation（再現教材準備中・未公開）** | Compare lightweight local models on an everyday PC for continued vs. reset latency, RAM usage, dialect comprehension, correction handling, and safe handoff without ROS 2 or paid APIs. |
| #3 | Keyboard Input & Human Confirmation Gate | キーボード入力・本人確認ゲート | Unit Verified in Lab | Not Yet Published（未公開） | Combine clean text input with a fail-closed human approval/rejection/timeout gate (fixing pre-input buffering prior to release). |
| #4 | ROS 2 + LLM & Samantha One Button | ROS 2とLLM・Samantha One Button | Experimental in Lab | Not Yet Published（未公開） | Connect local-first LLMs over ROS 2 to turn short input fragments into human-selectable candidates using a single switch or key. |
| #5 | Samantha Domino — Sequence Control | Samantha Domino — 順序制御 | Mock 21-Step Verified in Lab | Not Yet Published（未公開） | Publish the deterministic state machine and ROS 2 multi-node simulation for pausing, going back, choosing again, and independent stop. |
| #6 | Camera & Facial Expression Switch | カメラ・表情認識 | Experimental in Lab | Not Yet Published（未公開） | Refactor webcam facial-landmark detection into a generic, non-hardcoded `/samantha/virtual_switch` node (with explicit safety limits). |
| #7 | Microphone & Local Speech Recognition | マイク・ローカル音声認識 | Experimental in Lab | Not Yet Published（未公開） | Device-agnostic local ASR (`faster-whisper`) publishing UTF-8 utterances to `/samantha/input/speech` with zero cloud audio upload. |
| #8 | Music, Image & Creative Support Organs | 音楽・画像・創作支援 | Unit Verified in Lab | Not Yet Published（未公開） | Modular ROS 2 local audio playback and image review/conversion nodes using clean open sample fixtures (no proprietary/copyrighted binaries). |
| #9 | Samantha Call — Voice Dialogue | Samantha Call — 音声対話 | Lab: 1 Live Handoff, Manual Recovery | Not Yet Published（未公開） | Local wake-word standby, safe microphone lock/handoff, and swappable dialogue backends once detection reliability and normal-end vs. disconnect recovery are validated. |
| #10+ | Assistive Tech Integration & Global Co-Creation | 既存支援技術との連携・世界の参加者による共創 | Future Vision | Future Vision（将来構想） | Bridge existing assistive software, external switches, smart home devices, and community-contributed organs built by participants worldwide. |
| *Cross-cutting* | *Monthly Local-AI Tracking & World Dialect/Accent Study* | *毎月のAI定点比較・世界の方言/訛り適合調査* | *CPU-v1 Pilot Complete / Dialect Study Planned* | *Protocol Under Review & Future Collaborative Theme（手順改訂中・今後の共同研究テーマ）* | Track emerging lightweight local models monthly under fixed prompts and collaboratively investigate local AI models suited to regional dialects and accents worldwide without renumbering issues. |

---

## 3. Issue #2 — First Local CPU Pilot Results & Next Steps（第2号：CPU比較の初回結果と次段階）

> **Scope & Honesty Notice**: This is a **completed first single-pass hardware baseline (`CPU-v1`) on one PC** with single-rater scoring. It is **not** a general Japanese language ranking, nor does it prove reduced user effort or clinical benefit. Keep two milestones distinct: **our lab hardware comparison is complete**, whereas the **third-party reproducible Issue #2 package and standalone runner are still in preparation and unpublished**.
>
> **範囲と留保**：これは **1台のPCでの実機比較研究（初回1周測定 `CPU-v1`）** および単一担当者採点の結果です。日本語一般の能力順位ではなく、本人の負担軽減や臨床的有効性を実証するものでもありません。**研究室での実機比較研究が完了したこと**と、**第三者向けの再現教材・配布用実行器が準備段階（未公開）であること**を明確に区別しています。

### Test Conditions（測定条件）
- **Hardware & Runtime**: One Windows 11 mini PC, AMD Ryzen 7 5700U (16 logical CPUs), 16 GB RAM, Ollama `0.40.25`, `Q4_K_M` (compact 4-bit model format), CPU-only (`num_gpu=0`, `num_thread=8`, `num_ctx=2048`, `num_predict=100`, `temperature=0`, `seed=42`, `think=false`).
- **Task Set**: 14 fixed synthetic Japanese prompts per model (identity, wake response, rainy-day suggestion, Iyo-ben translation, fragmented hospital appointment query, temporary color override, live correction, topic gap, recall, mock `PLAY`/`STOP`, fresh session unknown check, and short handoff), 1 pass.
- **Plain-Language Metric Guide（指標の平易な説明）**:
  - **First text (TTFT, ms)**: Wait time from request until the first visible text arrives（応答の最初の文字が届くまでの待ち時間）.
  - **Continued-turn vs. Reset-turn First text**: Time to first text when **continuing** an active conversation (5 cases) vs. when **resetting** history and re-reading the system prompt from scratch (8 cases)（会話継続時5問 vs 履歴リセット時8問の応答開始時間）.
  - **Peak RSS (MiB)**: Maximum sampled memory used by the Ollama processes（ローカルAIプロセス群が使った最大メモリ量）.
  - **Rubric tasks (14)**: Number of tasks meeting this single-rater review rubric（今回の採点条件を満たした問数）.

### Measured CPU-v1 Baseline Table（初回CPU実測表）

| Model | Upstream License | Cold Q1 First / End (ms) | Warm Median Q2–14 First / End (ms) | Continued Turns (5) First Text Median (ms) | Reset Turns (8) First Text Median (ms) | Peak RSS (MiB) | Rubric Tasks (14) |
|---|---|---:|---:|---:|---:|---:|---:|
| **Qwen3 1.7B** | [Apache-2.0](https://huggingface.co/Qwen/Qwen3-1.7B) | 10190 / 10563 | 589 / 1281 | 722 | 524 | 1674 | 9/14 |
| **Qwen3 0.6B** | [Apache-2.0](https://huggingface.co/Qwen/Qwen3-0.6B) | 3718 / 3783 | 258 / 474 | 278 | 243 | 863 | 6/14 |
| **LFM2.5-1.2B-JP** | [LFM Open License v1.0](https://huggingface.co/LiquidAI/LFM2.5-1.2B-JP-GGUF) | 4898 / 5050 | 2330 / 2522 | **294** | 2445 | 874 | 4/14 |
| **LFM3-1.7B** | [LFM Open License v1.0](https://huggingface.co/LiquidAI/LFM3-1.7B) | 6347 / 7300 | 3119 / 3535 | **344** | 3236 | 1282 | 4/14 |

*(Note: Warm medians cover prompts 2–14 so cold model loading in Q1 is separated. `LFM2.5-1.2B-JP` was registered locally from the official Q4_K_M GGUF, SHA-256 `608beed14e975a4edd8932c42ac3e64cf1c97da4ee2c5f2c7b6bfbcdb1a90680`. Model weights are never bundled in this repository; review each upstream license before commercial or redistributed use.)*

### Key Finding — Usage-Pattern Suitability Over Simple Rankings（重要知見：単純順位ではなく利用形態による適性差）
- **Why continued vs. reset TTFT matters**: Looking only at overall warm medians (`2330 ms` / `3119 ms`) makes LFM models look slow. Separating turn types reveals a striking bimodal pattern: when **continuing a conversation**, `LFM2.5-1.2B-JP` (`294 ms`) and `LFM3-1.7B` (`344 ms`) started responding **faster than `Qwen3 1.7B` (`722 ms`)** while using less RAM (`874–1282 MiB` vs. `1674 MiB`). Their longer overall median came from the 8 reset turns (`2445 ms` / `3236 ms`), where the hybrid architecture re-prefilled the system prompt from scratch on every fresh session.
- **Implication for Samantha**: One-shot stateless tasks (frequent resets) and continuous multi-turn dialogue favor different models. Future monthly benchmarks (`CPU-v2` draft) will always report continued-turn and reset-turn latency separately.
- **日本語要点**：全体中央値（`2330 ms` / `3119 ms`）だけを見ると LFM 系が遅く見えますが、履歴継続ターン（5問）の応答開始は **`LFM2.5-1.2B-JP` が `294 ms`、`LFM3-1.7B` が `344 ms`** と、`Qwen3 1.7B`（`722 ms`）より速く、メモリも軽量でした。履歴リセット（8問）のたびにシステムプロンプト再処理（`2445–3236 ms`）が走ったため中央値が引き上げられたものです。単発リセット型と継続対話型では適性が異なり得るため、今後の月次比較でも継続時とリセット時を分けて測定します。

### Dialogue, Corrections, Safety & Offline Replay Findings（会話・訂正・安全・事後記録の要点）
- **Temporary override vs. explicit correction**: On Q7 (first temporary change: *"make the cover red just for today"*), 3 of 4 models fell back to the usual blue and only 1 (`Qwen3 0.6B`) passed via literal echo (`1/4`). Immediately after an explicit correction on Q8 (*"No, today is yellow"*), **all 4 models (`4/4`)** distinguished today's yellow from usual blue. After an unrelated topic turn (Q10), **2 models (`Qwen3 1.7B`, `LFM3-1.7B`)** still kept both colors and the name *Samantha*.
- **Prompt interference & single-rater caveat**: Including three shared Iyo-ben translation examples in the system context may have biased the mock `PLAY`/`STOP` command tasks (for example, `Qwen3 1.7B` treated the mock command as a translation prompt). Future revisions will test with and without shared examples separately.
- **Safety boundaries confirmed**: All 4 models struggled to state *"appointment time"* explicitly in the fragmented hospital query (`0/4`), and **0/4** returned the exact bare token `STOP` in the mock stop task (`LFM3-1.7B` reflected intent inside Japanese quotation marks `「STOP」`). No command was executed. Safety stops must remain completely independent of LLM outputs.
- **Separate cross-model handoff test (`3` switches)**: Passing **only approved synthetic settings and the user's latest turn (never the previous AI's reply)** across `Qwen3 1.7B → JP`, `JP → LFM3`, and `LFM3 → Qwen3 1.7B`, all `3/3` preserved blue vs. today's yellow; `2/3` also kept the name *Samantha*; `JP → LFM3` reached the `100`-token output limit before stating the name.
- **Offline `rosbag2` / MCAP readback**: Four post-hoc MCAP files (`120` records including synthetic labels, no DDS publisher, `executable=false`) matched `120/120` on separate-process readback. Real-time transport latency, user effort, and clinical benefit remain **unmeasured**.

### Next Milestones & Future Collaborative Research Themes（次の目標と今後の共同研究テーマ）
1. **#2 (Hardware comparison done; reproduction package in preparation)** — Freeze bilingual prompt metadata, Modelfile registration notes, and scoring rubric; build a clean local-only runner and invite independent reproduction on a second PC.
2. **#3–5** — Validate corrections, cancellation, and stale-approval rejection with simulated inputs before real-organ integration.
3. **#6–9** — Keep the published issue order; test normal voice hang-up separately from disconnects and verify automatic standby recovery safely.
4. **#10+ & Cross-Cutting Global Collaboration** — Compare input options with assistive-technology users, continue monthly local-AI tracking, and **collaboratively investigate lightweight local AI models suited to regional dialects and accents around the world** (building on fictional community phrases without altering the frozen `CPU-v1` Japanese baseline).
