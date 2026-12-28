# Safety Principles, Disclaimers, and Known Limitations

## 1. Non-Medical / Non-Emergency Disclaimer（重要な免責事項）

**This project is NOT a medical device, life-support system, or emergency notification system.**
Do not rely on any component of *Build Your Own Samantha* for clinical care, emergency calling, physical safety interlocks, or life-critical operations. All code and documentation are shared as non-commercial open research prototypes provided "AS IS" without warranty.

**本プロジェクトは、医療機器・生命維持装置・緊急通報装置としての利用を目的とするものではありません。**
生命や身体の安全に関わる用途、緊急時の通報手段、医療・看護判断の代替には使用しないでください。

---

## 2. Core Human-Centered Safety Principles（安全設計の基本原則）

1. **Human as Final Decision-Maker**：AI proposes candidates and assists operations; the human always owns selection, approval, rejection, correction, and cancellation.
2. **Wait, Stop, Go Back, Choose Again（待つ・止める・戻る・選び直す）**：
   - Elapsed time **never** counts as implicit approval.
   - An independent stop mechanism must always take priority over ongoing execution.
3. **Fail-Closed & Local-First**：
   - ROS 2 nodes default to `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` with empty `ROS_STATIC_PEERS`.
   - `ROS_DOMAIN_ID` isolates experiments by namespace/domain, **but is NOT a security or authentication boundary**.
   - Never auto-retry external/paid/irreversible actions whose outcome is unknown.
   - Never route LLM replies or replayed offline observation records directly to real devices, OS commands, or safety-stop circuits.
4. **Privacy by Separation（公開と私生活の分離・ローカル優先）**：
   - Personal context, private memories, voice recordings, photos, credentials, and raw logs are never included in this public repository.
   - Issue #1 and the Issue #2 CPU text study run strictly locally using synthetic test strings only.
   - **Optional cloud features are separate opt-in trials**: Connecting optional cloud AI or cloud voice services transmits audio or text to the service provider and may retain conversation transcripts on the local PC. Review provider terms, transmission scope, and local transcript retention before enabling any cloud session.
   - **日本語補足**：公開資料には個人記憶・録音・写真・認証情報・未加工ログを含めません。第1号および第2号のCPU文字比較は架空文のみを用いたローカル実行です。任意のクラウドAI・クラウド音声機能を利用する場合は、音声やテキストが提供元へ送信され、PC側にも文字起こし履歴が残る場合があります。接続前に本人が送信範囲と保存条件を確認してください。

---

## 3. Known Bugs and Limitations（既知の不具合と制約の透明な開示）

We disclose known issues honestly rather than hiding prototypes behind optimistic claims.

### Issue #1 (Published Release — Digital Nervous System)
- **Windows Fast DDS / `foonathan::memory` shutdown warnings**: On Windows Pixi ROS 2 environments, ROS 2 nodes may print optional RTI Connext warnings or `foonathan::memory` allocator warnings on exit, and Fast DDS shared memory (SHM) registration may report access denied in some configurations (forcing `UDPv4` or standard fallback).
- **Non-ASCII paths on Windows**: Including non-ASCII characters (such as em-dash `—` or Japanese folder names) in `ROS_LOG_DIR` can trigger CP932 encoding errors in ROS 2 tooling on Windows. Always point `ROS_LOG_DIR` to an ASCII path (e.g., system temp folder).
- **DDS discovery race (first-message drop)**: Earlier single-shot tests (`ROS-01D`) observed dropping the very first message when publishing before subscriber discovery completed. Issue #1 mitigates this by waiting for `get_subscription_count() >= 1` plus a brief settle window, and recommends explicit handshake/acknowledgement for critical commands.
- **Cross-platform verification scope**: Issue #1 has been experimentally verified on **Windows 11 (Pixi ROS 2 Lyrical)**. Linux (Ubuntu) and macOS executions are **not yet verified** by the maintainers.

### Upstream / Prototype Limitations in Future Issues (Not Yet Published)
These limitations were identified during internal pre-publication audits and will be addressed or clearly gated before each corresponding issue is published:
- **Local AI Comparative Study (Upcoming Issue #2 — Hardware Comparison Complete; Reproduction Materials in Preparation, Not Yet Published)**:
  - The initial `CPU-v1` pilot ran one pass of 14 synthetic Japanese prompts on a single 16 GB Windows 11 mini PC with single-rater scoring. It does **not** establish a general Japanese model ranking, clinical benefit, or reduced user effort.
  - None of the four tested models returned the exact bare token `STOP` in the mock stop task (`0/4`; one returned it inside Japanese quotation marks `「STOP」`), and all four lacked explicit appointment-time wording in the fragmented-input task. Model output must **never** replace an independent stop circuit.
  - External model weights are not bundled and carry separate upstream licenses (e.g., Qwen3: Apache-2.0; Liquid AI LFM2.5-1.2B-JP and LFM3-1.7B: **LFM Open License v1.0**).
  - Offline MCAP replay checks (`120/120` readback match) used post-hoc reconstructed timestamps and file-only comparison with no DDS publisher. Do **not** replay synthetic observation bags onto live operational topics.
- **Confirmation Gate (Future Issue #3)**: Interactive CLI pre-input buffering ("Fix B": text entered before the prompt appears) must be resolved before connecting any real OS execution.
- **LLM & One Button (Future Issue #4)**: In separate internal prototype `ROS-03C` (distinct from the Issue #2 `CPU-v1` text pilot), retrying after an error during a correction/negation turn could drop the negation context (`fsm.turn`); small local models (`0.6B`–`1.7B`) also struggled with habit negation (`0/4` in `ROS-03C` self-tests) and time hallucination. This retry bug must be fixed before Issue #4 release.
- **Domino Orchestration (Future Issue #5)**: Phase 01 verified 21 steps with mock organs inside a single Python process. Same-process stop signals cannot guard against process freeze; real-organ integration requires separate-process watchdogs.
- **Camera Eyebrow Switch (Future Issue #6)**: In preliminary self-trials, intentional eyebrow raises triggered 1/3 times (2/3 missed) under hold thresholds. Facial/single-switch input **must never** be the sole emergency stop mechanism.
- **Voice Wake-Word & Call (Future Issue #9)**:
  - An early trial detected `1/3` live wake calls. A subsequent test confirmed that Windows Voice Access and the local listener could open the same microphone simultaneously, so device contention is not assumed to be the sole cause — however, missed wake calls still occurred.
  - A separate voice trial (`SC-03F`) completed one live conversation handoff from a local wake call, but when the active-call UI indicator disappeared (~166 s into the session), the local handoff bridge stopped safely and standby listening was restored **manually**. Automatic return to standby, distinguishing normal hang-up from disconnect, and long-duration stability remain unverified.
  - Cloud voice sessions transmit microphone audio to the provider and may retain local transcripts on the PC. Check transmission and retention settings before connecting, and never route voice replies directly to real actuators.
  - **日本語補足**：初期試験の応答は3回中1回でした。後続試験で Windows 音声アクセスと待機側による同一マイクの同時取得を確認したため、競合を唯一の原因とは断定しませんが、聞き逃しは残りました。別の試験で呼びかけから会話開始まで1例成立したものの、通話中表示の消失により接続管理側が安全停止し、待機復帰は手動で行いました。自動復帰や正常終了と切断の識別は未検証です。クラウド音声は提供元へ音声を送信し、PC側にも履歴が残る場合があるため、利用前に確認し、返答や再生ラベルを実機に直結しないでください。
- **No external disability-cohort validation yet**: All experiments to date are small-scale self-trials by the researcher and cannot be generalized to all users or disabilities without further collaborative evaluation.
