# Public Experiment Report — Issue #1: The Digital Nervous System

- **Experiment Date**: 2026-12-28 (JST)
- **Research Base**: Imazu, Ehime, Japan (AI to Washi — Samantha Project, non-commercial personal research)
- **Target Code**: `issues/01-nervous-system/` (`env_check.py`, `talker_cli.py`, `listener_cli.py`, `selftest_utf8.py`, `run_windows_pixi.ps1`)
- **Automated Run ID**: `0f1f9e36` (`2026-12-28T21:17:53+09:00`)

---

## 1. Verified vs. Unverified Environment Scope

| Platform / Runtime | Verification Status | Notes |
|---|---|---|
| **Windows 11 (AMD64) + Pixi ROS 2 (Python 3.12.3, Fast DDS, `LOCALHOST`)** | **Verified (10/10 items PASS)** | Tested on an everyday Windows 11 mini PC using existing Pixi ROS 2 environment with child-process-only variables |
| **Ubuntu Linux (Standard `apt` ROS 2)** | **Unverified** | Cross-platform Python stdlib + `rclpy` code; not yet executed by maintainers on Linux |
| **macOS / ARM64 / Multi-host LAN** | **Unverified** | Out of scope for Issue #1 (`LOCALHOST` only) |

---

## 2. Test Conditions

- **Dependencies used**: Python 3.12.3 standard library + ROS 2 `rclpy` + `std_msgs` (**no GUI, no PyQt6, no Graphviz, no camera/mic, no external APIs, zero paid usage**)
- **Isolation settings**:
  - `ROS_DOMAIN_ID=42`
  - `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`
  - `ROS_STATIC_PEERS=""`
  - `ROS_LOG_DIR` set to an ASCII temporary directory (`%TEMP%\samantha_ros_logs`)
  - `PYTHONUTF8=1`, `PYTHONNOUSERSITE=1`
- **Reproducible commands**:
  ```powershell
  .\run_windows_pixi.ps1 -Script env_check.py -DomainId 42 -ScriptArgs "--strict-localhost"
  .\run_windows_pixi.ps1 -Script selftest_utf8.py -DomainId 42 -ScriptArgs @("--burst-count", "25")
  ```

---

## 3. Verification Results (10 Required Items)

| # | Verification Item | Result | Measured Evidence (`run=0f1f9e36`) |
|---|---|---|---|
| **1** | **ROS 2 startup & communication** | **PASS** | `env_check.py` returned `READY` (`rclpy` / `std_msgs` import + node create/destroy). Multi-process publisher/subscriber discovery matched `samantha_selftest_receiver` cleanly. |
| **2** | **Arbitrary Japanese text delivery** | **PASS** | Japanese & Iyo-ben vectors (`ありがとう`, `おるけ？`, `ええんよ、もういっぺん`) and live CLI message (`今出から世界へ　Born in Imazu! 안녕하세요`) delivered 100%. |
| **3** | **Multilingual text (EN / KO / ZH / FR / Emoji)** | **PASS** | All 12 multilingual vectors (`ja`, `iyo-ben`, `en`, `ko`, `zh`, `fr` diacritics, symbols, emoji, structured JSON string) matched **12/12** across separate processes (`3,633.73 ms` total including process spawn; one-way latency: min `0.393 ms`, median `0.617 ms`, max `0.775 ms`). |
| **4** | **Exact UTF-8 byte integrity** | **PASS** | **12/12** (multilingual) + **25/25** (burst) + **1/1** (CLI E2E) = **38/38 messages** verified identical on both decoded `str` and UTF-8 `hex` bytes. |
| **5** | **Full-width space (`U+3000`) & symbols preservation** | **PASS** | Full-width spaces (`今出　愛媛　サマンサ`, `違う　もういっぺん`), em-dash (`—`), brackets, quotes, and JSON escapes preserved without lossy normalization. |
| **6** | **Continuous burst transmission** | **PASS** | **25/25** sequential multilingual burst messages received in order with zero drops (`3,491.40 ms` total; one-way latency: min `0.358 ms`, median `0.631 ms`, max `0.939 ms`). |
| **7** | **Abnormal termination & fault handling** | **PASS** | (a) Invalid topic rejected (`exit 2`), (b) non-`LOCALHOST` scope blocked (`exit 2`), (c) no-subscriber wait timed out safely (`exit 1`), (d) abrupt listener `terminate()` exited with `0` remaining processes. |
| **8** | **Clean shutdown & zero residual processes** | **PASS** | Both `tx` and `rx` exited with code `0` in normal runs; post-test OS process scan confirmed **0 residual Issue #1 `python.exe` / `pixi.exe` processes**. |
| **9** | **Localhost communication scope check** | **PASS** | `env_check.py --strict-localhost` passed (`ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`, `ROS_STATIC_PEERS` unset); `talker_cli.py` refused execution when tested with `SUBNET`. *(Note: packet-level NIC capture was not performed.)* |
| **10** | **Zero impact on existing research environment** | **PASS** | Staging folder kept completely separate; pre/post audit of all 4 existing local research directories confirmed identical file counts and zero files created, modified, or deleted by Issue #1. Existing background research processes on another domain remained undisturbed. |

---

## 4. Engineering Finding Discovered & Fixed During Testing

During the initial run (`dfcbd368`) on Windows Fast DDS:
1. **Launcher quoting under `pixi run`**: Passing nested quotes directly through `pixi run --as-is cmd.exe /d /c "..."` escaped inner quotes literally. Fixed in `run_windows_pixi.ps1` by writing a temporary ASCII `.cmd` file in `%TEMP%` and deleting it in `finally`.
2. **DDS endpoint vs. graph metadata race**: On Fast DDS, `pub.get_subscription_count() >= 1` can become true slightly before `node.get_subscriptions_info_by_topic(topic)` populates the subscriber's node name, causing an immediate node-name assertion to fail (`tx_returncode=4`). Fixed in `selftest_utf8.py` by looping until **both** `get_subscription_count() >= 1` **and** the expected subscriber node name appear in graph info before publishing. After this fix, run `0f1f9e36` passed 100% in ~16 seconds.

---

## 5. Remaining Unverified Items

- Execution on **Ubuntu Linux**, **WSL2**, and **macOS** has not yet been tested by the maintainers.
- **Packet-level network audit** (e.g., Wireshark confirmation of zero outbound LAN packets) was not performed; local scope was verified via ROS 2 environment variables and strict guard checks.
- **Long-duration soak stability** (hours/days of continuous pub/sub) and high-throughput stress (>1,000 msg/s) are outside Issue #1 scope.
- **Interactive human typing** across diverse international IMEs (beyond automated CLI/UTF-8 tests) will be expanded in Issue #3.
