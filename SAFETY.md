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
4. **Privacy by Separation**：
   - Personal context, private memories, voice recordings, photos, credentials, and raw logs stay strictly on the user's local device and are never included in this public repository.

---

## 3. Known Bugs and Limitations（既知の不具合と制約の透明な開示）

We disclose known issues honestly rather than hiding prototypes behind optimistic claims.

### Issue #1 (Current Release — Digital Nervous System)
- **Windows Fast DDS / `foonathan::memory` shutdown warnings**: On Windows Pixi ROS 2 environments, ROS 2 nodes may print optional RTI Connext warnings or `foonathan::memory` allocator warnings on exit, and Fast DDS shared memory (SHM) registration may report access denied in some configurations (forcing `UDPv4` or standard fallback).
- **Non-ASCII paths on Windows**: Including non-ASCII characters (such as em-dash `—` or Japanese folder names) in `ROS_LOG_DIR` can trigger CP932 encoding errors in ROS 2 tooling on Windows. Always point `ROS_LOG_DIR` to an ASCII path (e.g., system temp folder).
- **DDS discovery race (first-message drop)**: Earlier single-shot tests (`ROS-01D`) observed dropping the very first message when publishing before subscriber discovery completed. Issue #1 mitigates this by waiting for `get_subscription_count() >= 1` plus a brief settle window, and recommends explicit handshake/acknowledgement for critical commands.
- **Cross-platform verification scope**: Issue #1 has been experimentally verified on **Windows 11 (Pixi ROS 2 Lyrical)**. Linux (Ubuntu) and macOS executions are **not yet verified** by the maintainers.

### Upstream / Prototype Limitations in Future Issues (Not Yet Published)
These limitations were identified during internal pre-publication audits and will be addressed or clearly gated before each corresponding issue is published:
- **Confirmation Gate (Future Issue #3)**: Interactive CLI pre-input buffering ("Fix B": text entered before the prompt appears) must be resolved before connecting any real OS execution.
- **LLM & One Button (Future Issue #4)**: In internal prototype `ROS-03C`, retrying after an error during a correction/negation turn could drop the negation context (`fsm.turn`); small local models (`0.6B`–`1.7B`) also struggled with habit negation (0/4 in small self-tests) and time hallucination. This retry bug must be fixed before Issue #4 release.
- **Domino Orchestration (Future Issue #5)**: Phase 01 verified 21 steps with mock organs inside a single Python process. Same-process stop signals cannot guard against process freeze; real-organ integration requires separate-process watchdogs.
- **Camera Eyebrow Switch (Future Issue #6)**: In preliminary self-trials, intentional eyebrow raises triggered 1/3 times (2/3 missed) under hold thresholds. Facial/single-switch input **must never** be the sole emergency stop mechanism.
- **Voice Wake-Word & Call (Future Issue #9)**: Preliminary `SC-03` trials detected 1/3 live calls and observed microphone contention when co-running with Windows Voice Access; long-duration stability and automated conversation handoff remain unverified.
- **No external disability-cohort validation yet**: All experiments to date are small-scale self-trials by the researcher and cannot be generalized to all users or disabilities without further collaborative evaluation.
