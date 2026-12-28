# Overall System Architecture — Build Your Own Samantha

> **Core Principle**: The **Human** is always the final decision-maker. AI proposes and assists; **ROS 2** acts as the local digital nervous system connecting independent, replaceable organs.

---

## 1. Visual Architecture Diagrams (SVG)

### English Version
![Build Your Own Samantha Overall Architecture (EN)](diagrams/samantha_architecture_en.svg)

### 日本語版
![Build Your Own Samantha 全体構想図 (JA)](diagrams/samantha_architecture_ja.svg)

---

## 2. Interactive Mermaid Diagrams (GitHub-Native)

> **Legend (Color & Line Style)**:
> - **Teal solid (`-->`)**: Unit / partial verified path（単体・部分検証済み）
> - **Red solid (`<==>` / red nodes)**: Independent safety control path（独立安全制御経路）
> - **Amber dashed (`-.->`)**: Experimental / in-progress path（実験中）
> - **Slate dotted (`-.->` to gray nodes)**: Future integration / vision（将来統合・将来構想）

### English Mermaid View

```mermaid
flowchart TB
    human["HUMAN (Final Decision-Maker)<br/>Intent • Selection • Approval • Rejection • Stop"]

    subgraph input["Sensory Organs (Input)"]
        kb["Keyboard [Unit Verified]"]
        mic["Mic / Local ASR [Experimental]"]
        cam["Camera / Face Switch [Experimental]"]
        extsw["External Switches [Future Vision]"]
    end

    subgraph safety["Safety Control (Independent Red Safety Path)"]
        gate["Human Confirmation Gate [v0.1.1 Unit Verified]"]
        estop["Independent Stop / Cancel / Heartbeat Watch"]
    end

    bus[["ROS 2 — Digital Nervous System [Issue #1 • Unit Verified]<br/>LOCALHOST • Domain Isolation • /samantha/* UTF-8 & JSON"]]

    subgraph cognition["Cognition & Sequence"]
        brain["Brain: Local AI (Ollama / Liquid AI etc.) & Optional Cloud AI [Experimental]"]
        memory["Memory: User-Owned Personal Context [Experimental]"]
        domino["Sequence Control: Samantha Domino [Mock 21-Step Verified / Real Integration Future]"]
    end

    subgraph organs["Assistance, Dialogue & Creation (Full Integration: Future Vision)"]
        onebtn["Communication: Samantha One Button [Experimental]"]
        call["Voice Dialogue: Samantha Call [Experimental / Handoff Future]"]
        create["Creation & Work: Music & Image Unit Verified / Orchestration Future"]
        future["Future Extensions: Existing Assistive Software & External Devices [Future Vision]"]
    end

    human --> kb
    human -.-> mic
    human -.-> cam
    human -.-> extsw
    human <==> safety

    kb --> bus
    mic -.-> bus
    cam -.-> bus
    extsw -.-> bus
    safety <==> bus

    bus <-.-> brain
    bus <-.-> memory
    bus <--> domino

    brain -.-> onebtn
    onebtn -.-> human
    bus <-.-> call
    domino -.-> create
    domino -.-> future

    linkStyle 4 stroke:#be123c,stroke-width:3px
    linkStyle 9 stroke:#be123c,stroke-width:3px

    classDef humanCls fill:#eff6ff,stroke:#1d4ed8,stroke-width:3px,color:#1e3a8a
    classDef verifiedCls fill:#f0fdfa,stroke:#0f766e,stroke-width:2px,color:#115e59
    classDef busCls fill:#0f766e,stroke:#134e4a,stroke-width:3px,color:#ffffff
    classDef expCls fill:#fffbeb,stroke:#b45309,stroke-width:2px,stroke-dasharray:5 3,color:#78350f
    classDef futureCls fill:#f1f5f9,stroke:#64748b,stroke-width:2px,stroke-dasharray:2 4,color:#475569
    classDef safetyCls fill:#fff1f2,stroke:#be123c,stroke-width:2.5px,color:#881337

    class human humanCls
    class kb,domino verifiedCls
    class bus busCls
    class mic,cam,brain,memory,onebtn,call,create expCls
    class extsw,future futureCls
    class gate,estop safetyCls
```

### 日本語 Mermaid 図

```mermaid
flowchart TB
    human["人間（最終的な意思決定者）<br/>意思 ・ 選択 ・ 承認 ・ 拒否 ・ 停止"]

    subgraph input["感覚器官（入力）"]
        kb["キーボード［単体検証済］"]
        mic["マイク・音声認識［実験中］"]
        cam["カメラ・表情スイッチ［実験中］"]
        extsw["外部スイッチ［将来構想］"]
    end

    subgraph safety["安全制御（独立安全制御経路・赤色実線）"]
        gate["本人確認ゲート［v0.1.1 単体検証済］"]
        estop["独立停止・取消・切断監視"]
    end

    bus[["ROS 2 — デジタル神経系［第1号・単体検証済］<br/>LOCALHOST原則 ・ Domain分離 ・ /samantha/* UTF-8 / JSON"]]

    subgraph cognition["頭脳・記憶・順序制御"]
        brain["頭脳：ローカルAI（Ollama・Liquid AI等）／任意クラウドAI［実験中］"]
        memory["記憶：本人が管理する個人コンテキスト［実験中］"]
        domino["順序制御：Samantha Domino［模擬21工程検証済／実機統合は将来］"]
    end

    subgraph organs["意思伝達・音声対話・創作・拡張（全体統合は将来構想）"]
        onebtn["意思伝達：Samantha One Button［実験中］"]
        call["音声対話：Samantha Call［実験中／対話引渡し統合は将来］"]
        create["創作・作業器官：音楽・画像 単体検証済／実機統合は将来"]
        future["将来の拡張：既存自立支援ソフト・外部機器［将来構想］"]
    end

    human --> kb
    human -.-> mic
    human -.-> cam
    human -.-> extsw
    human <==> safety

    kb --> bus
    mic -.-> bus
    cam -.-> bus
    extsw -.-> bus
    safety <==> bus

    bus <-.-> brain
    bus <-.-> memory
    bus <--> domino

    brain -.-> onebtn
    onebtn -.-> human
    bus <-.-> call
    domino -.-> create
    domino -.-> future

    linkStyle 4 stroke:#be123c,stroke-width:3px
    linkStyle 9 stroke:#be123c,stroke-width:3px

    classDef humanCls fill:#eff6ff,stroke:#1d4ed8,stroke-width:3px,color:#1e3a8a
    classDef verifiedCls fill:#f0fdfa,stroke:#0f766e,stroke-width:2px,color:#115e59
    classDef busCls fill:#0f766e,stroke:#134e4a,stroke-width:3px,color:#ffffff
    classDef expCls fill:#fffbeb,stroke:#b45309,stroke-width:2px,stroke-dasharray:5 3,color:#78350f
    classDef futureCls fill:#f1f5f9,stroke:#64748b,stroke-width:2px,stroke-dasharray:2 4,color:#475569
    classDef safetyCls fill:#fff1f2,stroke:#be123c,stroke-width:2.5px,color:#881337

    class human humanCls
    class kb,domino verifiedCls
    class bus busCls
    class mic,cam,brain,memory,onebtn,call,create expCls
    class extsw,future futureCls
    class gate,estop safetyCls
```

---

## 3. Honest Verification Matrix（実証状況の区分）

Do **not** mistake future vision or single-module prototypes for a finished integrated system.

| Layer / Component | Current Status | What Has Been Verified vs. What Remains |
|---|---|---|
| **ROS 2 — Digital Nervous System** | **Verified (Issue #1)** | Multi-process UTF-8 & multilingual communication, burst transmission, fault handling, and zero-orphan shutdown verified on Windows 11 Pixi ROS 2. Linux/macOS unverified by maintainers. |
| **Keyboard Input & Confirmation Gate** | **Verified (Unit)** | Keyboard ROS 2 transmission and Confirmation Gate v0.1.1 (50 tests + 10,000-seed fuzz) verified separately. CLI pre-input buffering ("Fix B") remains before OS command execution. |
| **Samantha Domino (Sequence Control)** | **Verified (Mock 21-Step)** | Real ROS 2 11-node simulation (21 steps, pause/back/redo/stop/restore, 10,000 stale-token rejections) verified offline. Real-organ binding and separate-process stop watchdog are next. |
| **Brain (Local / Cloud AI)** | **Experimental** | Ollama and optional Gemini API tested on small self-trials. Lightweight Japanese model benchmarks (including Liquid AI candidates) are planned for Issue #2. |
| **Memory (Personal Context)** | **Experimental** | Local read-only context and dialect notes explored privately; live negation override remains an active research challenge. Never included in public releases. |
| **Samantha One Button** | **Experimental** | Eyebrow selection & regeneration observed in prototype `ROS-03C`; retry-after-negation bug and user burden evaluation remain open. |
| **Camera / Mic / Samantha Call** | **Experimental** | Preliminary self-trials completed with hardware-specific paths; eyebrow switch (1/3) and wake detection (1/3) need accuracy & cross-device refactoring before public release. |
| **Creation & Work Organs** | **Partial Verified** | Local ROS 2 music playback and image review/conversion nodes verified independently; full end-to-end orchestration and generic cross-platform packaging remain planned. |
| **Existing Assistive Software & External Devices** | **Future Vision** | Conceptual roadmap only (e.g., existing assistive tools, smart home / Matter). No live integration implemented yet. |
