# Issue #1: The Digital Nervous System — Your First ROS 2 Connection

**[日本語版はこちら (Japanese Version)](README.ja.md)** · **Release**: [`v0.1.0-issue01`](https://github.com/masaru-szk/Samantha-Project/releases/tag/v0.1.0-issue01)

> *Build Your Own Samantha — Born in Imazu, nurtured by the world.*

---

## 1. Goal of Issue #1

Before adding AI, cameras, microphones, or creative tools, Samantha needs a reliable **digital nervous system** so that small, independent programs can talk to each other safely on your own PC.

In **Issue #1**, you will:
1. Verify your Python + ROS 2 environment (`env_check.py`).
2. Run an automated multilingual UTF-8 & safety self-test across separate OS processes (`selftest_utf8.py`).
3. Send and receive arbitrary UTF-8 messages interactively between two terminals (`talker_cli.py` and `listener_cli.py`).

### What You Do **NOT** Need in Issue #1
- No GUI libraries (`PyQt6`, etc.)
- No camera, microphone, or special assistive hardware
- No paid AI services or external API keys
- No permanent changes to your OS environment variables

---

## 2. Files Included

| File | Role | Dependencies |
|---|---|---|
| [`env_check.py`](env_check.py) | Checks Python version, UTF-8 stdio, `LOCALHOST` scope, ASCII log path, and `rclpy` node lifecycle | Python stdlib + `rclpy` + `std_msgs` |
| [`talker_cli.py`](talker_cli.py) | Publishes arbitrary UTF-8 strings (interactive or `--message`) to `/samantha/text` | Python stdlib + `rclpy` + `std_msgs` |
| [`listener_cli.py`](listener_cli.py) | Subscribes to `/samantha/text` and displays received text (optional `--show-hex` / `--jsonl`) | Python stdlib + `rclpy` + `std_msgs` |
| [`selftest_utf8.py`](selftest_utf8.py) | Automated multi-process test: Japanese, Iyo-ben, English, Korean, Chinese, French, full-width spaces (`U+3000`), symbols, emoji, burst mode, fault handling, and clean exit | Python stdlib + `rclpy` + `std_msgs` |
| [`run_windows_pixi.ps1`](run_windows_pixi.ps1) | Optional Windows Pixi helper (scopes env vars to child process only; no hardcoded paths) | Windows PowerShell + Pixi ROS 2 |

---

## 3. Quick Start

First ensure ROS 2 is installed (see [`docs/SETUP_ROS2.md`](../../docs/SETUP_ROS2.md)).

### Step 1 — Diagnose Your Environment
**Windows (Pixi ROS 2 — Verified):**
```powershell
$env:ROS2_PIXI_DIR = "C:\ros2\lyrical"
$env:PIXI_EXE = "C:\ros2\tools\pixi.exe"
.\run_windows_pixi.ps1 -Script env_check.py
```

**Linux (Standard ROS 2 — Unverified by maintainers):**
```bash
source /opt/ros/<distro>/setup.bash
export ROS_DOMAIN_ID=42 ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST ROS_STATIC_PEERS=""
python3 -B env_check.py
```

Expected final line: `Overall  : READY`

### Step 2 — Run the Automated Self-Test
```powershell
.\run_windows_pixi.ps1 -Script selftest_utf8.py
```
This spawns separate publisher and subscriber processes on `LOCALHOST` and verifies:
- 12 multilingual & special-character UTF-8 vectors (exact byte-for-byte hex match)
- 25-message continuous burst transmission
- Invalid topic rejection, non-`LOCALHOST` safety block, subscriber timeout, abrupt termination recovery, and `talker_cli` ↔ `listener_cli` end-to-end delivery.

Expected final line: `Overall Self-Test: PASS`

### Step 3 — Try Live Two-Terminal Communication
**Terminal 1 (Listener):**
```powershell
.\run_windows_pixi.ps1 -Script listener_cli.py -ScriptArgs "--show-hex"
```

**Terminal 2 (Talker):**
```powershell
.\run_windows_pixi.ps1 -Script talker_cli.py -ScriptArgs "--show-hex"
```

Type anything — Japanese (`ありがとう`, `おるけ？`), English (`Hello Samantha`), Korean (`안녕하세요`), or full-width spaces (`今出　愛媛`) — and watch it travel across your local ROS 2 nervous system in real time. Type `/quit` or press `Ctrl+C` in both terminals to stop cleanly.

---

## 4. Safety & Local-Only Guard

- Both `talker_cli.py` and `listener_cli.py` **refuse to run** unless `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` and `ROS_STATIC_PEERS` is empty (unless you deliberately pass `--allow-non-localhost`).
- See [`SAFETY.md`](../../SAFETY.md) for disclaimers and known limitations, and [`docs/EXPERIMENT_REPORT_01.md`](../../docs/EXPERIMENT_REPORT_01.md) for our measured verification results.

---

## 5. Next Up — Issue #2 Preview

In **Issue #2**, we will compare lightweight local AI models (such as **Ollama** + **Liquid AI** Japanese candidates and compact open-weight baselines) on everyday PCs — measuring speed, RAM usage, Japanese/dialect understanding, and fragmented-intent reconstruction before connecting them to this nervous system. See [`docs/ROADMAP.md`](../../docs/ROADMAP.md).
