# Overall System Architecture — Build Your Own Samantha

> **Core Principle**: The **Human** is always the final decision-maker. AI proposes and assists; **ROS 2** acts as the local digital nervous system connecting independent, replaceable organs.

---

## 1. Visual Architecture Diagrams (SVG)

### English Version
![Build Your Own Samantha Overall Architecture (EN)](diagrams/samantha_architecture_en.svg)

### 日本語版
![Build Your Own Samantha 全体構想図 (JA)](diagrams/samantha_architecture_ja.svg)

> **Accessible text summary (EN / JA)**:
> - **EN**: The Human owns intent, selection, approval, rejection, and stop. Sensory inputs (verified keyboard; experimental mic/camera; future external switches) connect to the central localhost **ROS 2 Digital Nervous System** (Issue #1). An **independent red safety control path** (confirmation gate, independent stop/cancel, heartbeat watch) links directly between the Human and ROS 2. Below ROS 2 sit the Brain (local AI primary, optional cloud AI), user-owned Memory & Core policy, and Samantha Domino sequence control (mock 21-step verified), leading to experimental communication/voice/creative organs and future extensions.
> - **JA**：最上部の人間（本人）が意思・選択・承認・拒否・停止の最終決定権を持ちます。左の感覚器官（単体検証済キーボード、実験中マイク・カメラ、将来構想の外部スイッチ）が中央の **ROS 2 デジタル神経系**（第1号・ローカル限定）へ入力し、右の**独立安全制御経路（赤）**（本人確認ゲート・独立停止・切断監視）が人間と ROS 2 を直結します。下部に頭脳（ローカルAI優先・任意クラウドAI）、本人管理の記憶・Core方針、Samantha Domino（模擬21工程検証済）が並び、各器官・将来拡張へつながります。

---

## 2. Interactive Mermaid Diagrams — Overall Vision (GitHub-Native)

> **Legend (Color & Line Style)**:
> - **Teal solid (`-->`)**: Unit / partial verified path（単体・部分検証済み）
> - **Red thick solid (`<-->` in red / red nodes)**: Independent safety control path（独立安全制御経路）
> - **Amber dashed (`-.->`)**: Experimental / in-progress path（実験中）
> - **Slate dotted (`-.->` to gray nodes)**: Future integration / vision（将来統合・将来構想）

### English Mermaid View

```mermaid
flowchart TB
    human["HUMAN (Final Decision-Maker)<br>Intent - Selection - Approval - Rejection - Stop"]

    subgraph input ["Sensory Organs (Input)"]
        kb["Keyboard [Unit Verified]"]
        mic["Mic / Local ASR [Experimental]"]
        cam["Camera / Face Switch [Experimental]"]
        extsw["External Switches [Future Vision]"]
    end

    subgraph safety ["Safety Control (Independent Red Safety Path)"]
        gate["Human Confirmation Gate [v0.1.1 Unit Verified]"]
        estop["Independent Stop / Cancel / Heartbeat Watch"]
    end

    bus["ROS 2 - Digital Nervous System [Issue 1 Published]<br>LOCALHOST - Domain Isolation - /samantha/* UTF-8 and JSON"]

    subgraph cognition ["Cognition, Core Policy and Sequence"]
        brain["Brain: Local AI (Hardware Study Done) and Optional Cloud AI [Experimental]"]
        memory["Core Policy and User-Owned Memory [Experimental / Local Only]"]
        domino["Sequence Control: Samantha Domino [Mock 21-Step Verified / Real Integration Future]"]
    end

    subgraph organs ["Assistance, Dialogue and Creation (Full Integration: Future Vision)"]
        onebtn["Communication: Samantha One Button [Experimental]"]
        voicecall["Voice Dialogue: Samantha Call [1 Live Handoff / Manual Recovery]"]
        create["Creation and Work: Music and Image Unit Verified / Orchestration Future"]
        future["Future Extensions: Existing Assistive Software and External Devices [Future Vision]"]
    end

    human <--> safety
    safety <--> bus

    human --> kb
    human -.-> mic
    human -.-> cam
    human -.-> extsw

    kb --> bus
    mic -.-> bus
    cam -.-> bus
    extsw -.-> bus

    bus <-.-> brain
    bus <-.-> memory
    bus <--> domino

    brain -.-> onebtn
    onebtn -.-> human
    bus <-.-> voicecall
    domino -.-> create
    domino -.-> future

    linkStyle 0 stroke:#be123c,stroke-width:3px
    linkStyle 1 stroke:#be123c,stroke-width:3px

    classDef humanCls fill:#eff6ff,stroke:#1d4ed8,stroke-width:3px,color:#1e3a8a
    classDef verifiedCls fill:#f0fdfa,stroke:#0f766e,stroke-width:2px,color:#115e59
    classDef busCls fill:#0f766e,stroke:#134e4a,stroke-width:3px,color:#ffffff
    classDef expCls fill:#fffbeb,stroke:#b45309,stroke-width:2px,stroke-dasharray:5 5,color:#78350f
    classDef futureCls fill:#f1f5f9,stroke:#64748b,stroke-width:2px,stroke-dasharray:2 4,color:#475569
    classDef safetyCls fill:#fff1f2,stroke:#be123c,stroke-width:2.5px,color:#881337

    class human humanCls
    class kb,domino verifiedCls
    class bus busCls
    class mic,cam,brain,memory,onebtn,voicecall,create expCls
    class extsw,future futureCls
    class gate,estop safetyCls
```

### 日本語 Mermaid 図

```mermaid
flowchart TB
    human["人間（最終的な意思決定者）<br>意思・選択・承認・拒否・停止"]

    subgraph input ["感覚器官（入力）"]
        kb["キーボード［単体検証済］"]
        mic["マイク・音声認識［実験中］"]
        cam["カメラ・表情スイッチ［実験中］"]
        extsw["外部スイッチ［将来構想］"]
    end

    subgraph safety ["安全制御（独立安全制御経路・赤色実線）"]
        gate["本人確認ゲート［v0.1.1 単体検証済］"]
        estop["独立停止・取消・切断監視"]
    end

    bus["ROS 2 — デジタル神経系［第1号・公開済］<br>LOCALHOST原則・Domain分離・/samantha/* UTF-8 / JSON"]

    subgraph cognition ["頭脳・Core方針・記憶・順序制御"]
        brain["頭脳：ローカルAI（実機比較完了）／任意クラウドAI［実験中］"]
        memory["Core方針・本人管理の記憶［実験中／端末内限定］"]
        domino["順序制御：Samantha Domino［模擬21工程検証済／実機統合は将来］"]
    end

    subgraph organs ["意思伝達・音声対話・創作・拡張（全体統合は将来構想）"]
        onebtn["意思伝達：Samantha One Button［実験中］"]
        voicecall["音声対話：Samantha Call［引渡し1例・手動復旧］"]
        create["創作・作業器官：音楽・画像 単体検証済／実機統合は将来"]
        future["将来の拡張：既存自立支援ソフト・外部機器［将来構想］"]
    end

    human <--> safety
    safety <--> bus

    human --> kb
    human -.-> mic
    human -.-> cam
    human -.-> extsw

    kb --> bus
    mic -.-> bus
    cam -.-> bus
    extsw -.-> bus

    bus <-.-> brain
    bus <-.-> memory
    bus <--> domino

    brain -.-> onebtn
    onebtn -.-> human
    bus <-.-> voicecall
    domino -.-> create
    domino -.-> future

    linkStyle 0 stroke:#be123c,stroke-width:3px
    linkStyle 1 stroke:#be123c,stroke-width:3px

    classDef humanCls fill:#eff6ff,stroke:#1d4ed8,stroke-width:3px,color:#1e3a8a
    classDef verifiedCls fill:#f0fdfa,stroke:#0f766e,stroke-width:2px,color:#115e59
    classDef busCls fill:#0f766e,stroke:#134e4a,stroke-width:3px,color:#ffffff
    classDef expCls fill:#fffbeb,stroke:#b45309,stroke-width:2px,stroke-dasharray:5 5,color:#78350f
    classDef futureCls fill:#f1f5f9,stroke:#64748b,stroke-width:2px,stroke-dasharray:2 4,color:#475569
    classDef safetyCls fill:#fff1f2,stroke:#be123c,stroke-width:2.5px,color:#881337

    class human humanCls
    class kb,domino verifiedCls
    class bus busCls
    class mic,cam,brain,memory,onebtn,voicecall,create expCls
    class extsw,future futureCls
    class gate,estop safetyCls
```

---

## 2.5. Lab Evidence Boundary Map (Dec 29, 2026) / 個別試験の境界図

> **Important**: The three lab tracks below ran **separately at different times**. Do not read them as one continuously connected live system.
> **重要**：以下3つの試験は**それぞれ別個に実施**しました。一列につながって常時稼働する統合システムではありません。

```mermaid
flowchart TB
    U["Person / 本人"]
    S["Independent Stop / 独立停止<br>(Never delegated to AI)"]

    subgraph trackA ["Trial A: Voice Handoff (SC-03F - 1 Live Trial / 音声引渡し1例)"]
        C["Call / ローカル呼びかけ"]
        R["ROS 2 Domain 84 / 起動通知"]
        H["Mic Handoff / マイク解放・引渡し"]
        V["Optional Cloud Voice / 音声会話 1例"]
        W["Auto Return / 自動復帰は未検証<br>(Manual recovery used)"]
    end

    subgraph trackB ["Trial B: Local Text Study and Offline Replay (Local-AI-02 - Synthetic Only)"]
        F["Synthetic Choices / 架空設定"]
        K["Core Policy / 名前・話し方・方針"]
        M["User-Owned Memory / 実記憶権限管理<br>(Design stage / 設計段階)"]
        L["Local Text AI / 4 Models CPU-v1<br>(14 prompts + 3 switches)"]
        J["Synthetic Records / 合成試験記録"]
        B["rosbag2 MCAP Offline / 事後記録<br>(Domain 96, No Publisher)"]
        X["File Readback Match / 120件照合終了<br>(No actuator link)"]
    end

    subgraph trackC ["Trial C: Sequence Control (Domino Phase 01 - Mock Only)"]
        D["Samantha Domino / 模擬21工程<br>(Domain 83, 11 mock nodes)"]
    end

    A["External Assistive Apps / 外部支援アプリ<br>(ACAT, PlayAbility - Future)"]

    U <--> S
    S <--> C
    S <--> H

    U -.-> C
    C -.-> R
    R -.-> H
    H -.-> V
    V -.-> W

    F --> K
    M -.-> K
    K --> L
    L --> J
    J --> B
    B --> X

    S -.-> D
    K -.-> V
    D -.-> H
    A -.-> U

    linkStyle 0 stroke:#be123c,stroke-width:3px
    linkStyle 1 stroke:#be123c,stroke-width:3px
    linkStyle 2 stroke:#be123c,stroke-width:3px

    classDef humanCls fill:#eff6ff,stroke:#1d4ed8,stroke-width:3px,color:#1e3a8a
    classDef verifiedCls fill:#f0fdfa,stroke:#0f766e,stroke-width:2px,color:#115e59
    classDef expCls fill:#fffbeb,stroke:#b45309,stroke-width:2px,stroke-dasharray:5 5,color:#78350f
    classDef futureCls fill:#f1f5f9,stroke:#64748b,stroke-width:2px,stroke-dasharray:2 4,color:#475569
    classDef safetyCls fill:#fff1f2,stroke:#be123c,stroke-width:2.5px,color:#881337

    class U humanCls
    class S safetyCls
    class F,K,L,J,B,X,D verifiedCls
    class C,R,H,V expCls
    class W,M,A futureCls
```

> **Accessible text summary (EN / JA)**:
> - **EN**: Three isolated lab trials are shown under one independent red stop path. Trial A (SC-03F) tested one spoken wake-to-cloud-voice handoff over ROS 2 Domain 84 with manual standby recovery (auto-return unverified). Trial B (Local-AI-02) ran four local CPU text models on synthetic choices and verified 120 offline MCAP records by file readback only (no DDS publisher, no actuator link). Trial C (Domino Phase 01) verified 21 simulated sequence steps on Domain 83. Real personal-memory permission sync and external assistive apps (ACAT, PlayAbility) remain future work.
> - **JA**：独立した赤の停止経路のもとに、別個実施した3系統の試験を示しています。試験A（SC-03F）は ROS 2 Domain 84 を介した呼びかけ→クラウド音声引渡し1例（待機復帰は手動、自動復帰未検証）。試験B（Local-AI-02）は架空設定と Core 方針によるローカル文字4モデル比較および事後構成 MCAP 120件のファイル読み戻し照合（Publisherなし・実機接続なし）。試験C（Domino Phase 01）は Domain 83 の模擬21工程。実記憶の権限同期や外部支援アプリ接続は将来課題です。

---

## 3. Honest Verification Matrix（実証状況の区分）

Do **not** mistake future vision or single-module prototypes for a finished integrated system.

| Layer / Component | Current Status | What Has Been Verified vs. What Remains |
|---|---|---|
| **ROS 2 — Digital Nervous System** | **Published (Issue #1)** | Multi-process UTF-8 & multilingual communication (`38/38`), burst transmission, fault handling, and zero-orphan shutdown verified on Windows 11 Pixi ROS 2 (`v0.1.0-issue01`). Linux/macOS unverified by maintainers. |
| **Keyboard Input & Confirmation Gate** | **Verified (Unit)** | Keyboard ROS 2 transmission and Confirmation Gate v0.1.1 (50 tests + 10,000-seed fuzz) verified separately. CLI pre-input buffering ("Fix B") remains before OS command execution. |
| **Samantha Domino (Sequence Control)** | **Verified (Mock 21-Step)** | Real ROS 2 11-node simulation (21 steps, pause/back/redo/stop/restore, 10,000 stale-token rejections) verified offline on Domain 83. Real-organ binding and separate-process stop watchdog remain next. |
| **Brain (Local Text AI & Optional Cloud AI)** | **Lab CPU Pilot Complete (Text) / Experimental (Cloud)** | Four local models (`Qwen3 1.7B/0.6B`, `LFM2.5-1.2B-JP`, `LFM3-1.7B`) measured on 14 synthetic Japanese prompts + 3 cross-model switches (`CPU-v1`, 1 pass). Revealed continued-turn vs. reset-turn TTFT differences on LFM models; explicit appointment-time phrasing and bare `STOP` (`0/4`) remain open. Voice input, Radeon Vulkan GPU, and independent PC reproduction remain unverified. |
| **Core Policy & Memory** | **Partial Verified (Synthetic) / Design Stage (Live Memory)** | Non-personal Core policy separated and tested across model switches using synthetic settings (passing approved settings + user's latest turn only; never prior AI replies). Real personal-memory permission controls and selective sync remain in the design stage and are never included in public releases. |
| **Offline Observation (`rosbag2` / MCAP)** | **Verified (Post-Hoc Readback)** | Four offline MCAP files (`120` records including synthetic labels on Domain 96, no DDS publisher, `executable=false`) matched `120/120` on separate-process readback; unexpected topic and executable-flag rejection passed `2/2`. Real-time ROS 2 latency recording remains unverified. |
| **Samantha One Button** | **Experimental** | Eyebrow selection & regeneration observed in prototype `ROS-03C`; retry-after-negation bug (`fsm.turn`) and user burden evaluation remain open. |
| **Camera / Mic / Samantha Call** | **Experimental (1 Live Handoff, Manual Recovery)** | Eyebrow switch (`1/3`) and early wake calls (`1/3`) need accuracy improvements. Later tests confirmed simultaneous mic access with Windows Voice Access (missed calls remained) and one live wake-to-conversation handoff (`SC-03F`) that stopped safely when the UI call indicator disappeared, followed by manual recovery. Auto-return and disconnect-vs-hang-up separation remain unverified. |
| **Creation & Work Organs** | **Partial Verified** | Local ROS 2 music playback and image review/conversion nodes verified independently; full end-to-end orchestration and generic cross-platform packaging remain planned. |
| **Existing Assistive Software & External Devices** | **Future Vision** | Conceptual roadmap only (e.g., ACAT, PlayAbility, smart home / Matter). No live integration implemented yet. |
