# ROS 2 Setup Guide (Issue #1: The Digital Nervous System)

> **Verification Status Transparency**:
> - **Windows 11 + Pixi ROS 2 (Lyrical Luth)**: **Verified** by the project maintainer on a Windows mini PC.
> - **Ubuntu Linux (Official `apt` ROS 2) / macOS**: **Not yet verified by the maintainers** (standard upstream instructions are provided below for community testing).

Issue #1 requires **only Python 3 + ROS 2 (`rclpy`, `std_msgs`)**. No GUI toolkit (`PyQt6`), no Graphviz, no camera/microphone, and no paid API keys are needed.

---

## Option A: Windows 11 with Pixi ROS 2 (**Verified Environment**)

1. Follow the official ROS 2 Windows binary installation guide using **Pixi** (e.g., ROS 2 Lyrical Luth / Kilted / Jazzy Windows release) into an **ASCII-only directory** such as `C:\ros2\lyrical`.
2. Keep ROS 2 isolated inside its Pixi environment — do **not** mix it with a separate global Python installation.
3. Open PowerShell in `issues/01-nervous-system/` and set session-only variables pointing to your Pixi ROS 2 folder:

```powershell
$env:ROS2_PIXI_DIR = "C:\ros2\lyrical"
$env:PIXI_EXE = "C:\ros2\tools\pixi.exe"   # omit if 'pixi' is already on PATH

# 1. Check environment readiness
.\run_windows_pixi.ps1 -Script env_check.py

# 2. Run automated multilingual & fault-handling self-test
.\run_windows_pixi.ps1 -Script selftest_utf8.py
```

### Windows-Specific Tips & Known Warnings
- **Use an ASCII path for `ROS_LOG_DIR`**: Non-ASCII characters (Japanese or em-dash `—`) in `ROS_LOG_DIR` can cause CP932 encoding errors on Windows. `run_windows_pixi.ps1` automatically routes `ROS_LOG_DIR` to `%TEMP%\samantha_ros_logs`.
- **Benign Fast DDS / RTI warnings**: You may see optional `RTI Connext` not-found notices or `foonathan::memory` allocator messages on process exit. These are known upstream Windows binary warnings and did not block Issue #1 communication in our trials.
- **No permanent system changes**: `run_windows_pixi.ps1` sets `ROS_DOMAIN_ID`, `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`, and `PYTHONUTF8=1` strictly inside the child process.

---

## Option B: Ubuntu Linux (**Unverified by Maintainers — Standard ROS 2 Flow**)

If you are on Ubuntu 24.04 (ROS 2 Jazzy/Kilted/Lyrical) or Ubuntu 22.04 (ROS 2 Humble):

```bash
# Source your installed ROS 2 distribution (example: jazzy)
source /opt/ros/jazzy/setup.bash

# Keep traffic strictly on localhost
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export ROS_STATIC_PEERS=""
export PYTHONUTF8=1

cd issues/01-nervous-system
python3 -B env_check.py
python3 -B selftest_utf8.py
```

*(Note: On older ROS 2 Humble, `ROS_LOCALHOST_ONLY=1` was used alongside or instead of `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST`. Setting `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` satisfies Issue #1's safety guard; add `export ROS_LOCALHOST_ONLY=1` on Humble as well.)*

---

## Quick Troubleshooting

| Symptom | Likely Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'rclpy'` | Running global Python instead of the ROS 2 environment | Activate ROS 2 (`local_setup.bat` via Pixi on Windows, or `source /opt/ros/<distro>/setup.bash` on Linux) |
| `Safety guard: ROS_AUTOMATIC_DISCOVERY_RANGE must be 'LOCALHOST'` | Local isolation variable not set | Set `ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST` and clear `ROS_STATIC_PEERS` |
| Garbled Japanese/Korean output in Windows terminal | Console codepage not UTF-8 | Set `PYTHONUTF8=1` (handled automatically by the scripts and launcher) |
| `Timed out waiting for a subscriber` | `listener_cli.py` not running or using a different `ROS_DOMAIN_ID` | Start `listener_cli.py` first with matching `--topic` and `ROS_DOMAIN_ID` |
