# ROS 2 Topic & Communication Contract

This document defines the shared communication rules for **Build Your Own Samantha** so that independent issues and community-built organs can interconnect cleanly.

---

## 1. Local Isolation Rules（ローカル通信の原則）

All issues default to **local-machine-only** communication:

```text
ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
ROS_STATIC_PEERS=
```

- **Never** expose experimental assistive-control topics to a public or shared LAN unless you deliberately design network authentication and encryption.
- `ROS_DOMAIN_ID` separates independent trials and subsystems, **but does not provide authentication or encryption**.

---

## 2. Domain Allocation Guidelines（Domain ID 区分）

| `ROS_DOMAIN_ID` | Intended Scope | Notes |
|---|---|---|
| **`42`** | Standard interactive organs & Issue #1 default | Nervous system tests, keyboard/speech/camera inputs, live assistant trials |
| `43`–`45` | Isolated offline LLM benchmark trials | Kept separate from live inputs during automated evaluation |
| `47` | Isolated local creative/media organs | Local audio playback & image review nodes |
| `83` | Samantha Domino simulation trials | Strictly isolated from real organs during mock validation |
| `84` | Samantha Call standby trials | Isolated wake-word standby & single-trial handoff testing |
| `96` | Offline lab observation & MCAP readback only | File-scoped `rosbag2` verification only; discovery off, no live DDS publisher or actuator subscriber |

---

## 3. Topic Naming Convention（トピック命名規約）

All operational Samantha topics use lowercase ASCII under the `/samantha/` prefix:

### Issue #1 (Published & Active)
| Topic | ROS 2 Message Type | Payload Format | Purpose |
|---|---|---|---|
| `/samantha/text` | `std_msgs/msg/String` | Plain UTF-8 text | General Issue #1 CLI talker/listener text exchange |
| `/samantha/selftest_<run_id>/*` | `std_msgs/msg/String` | Plain UTF-8 text | Ephemeral topics used by `selftest_utf8.py` to avoid cross-run collisions |

### Reserved Topics for Future Issues (Provisional)
| Topic | Type | Format | Planned Issue |
|---|---|---|---|
| `/samantha/input/keyboard` | `std_msgs/msg/String` | Plain UTF-8 text | Issue #3 (Keyboard Input) |
| `/samantha/llm/request` | `std_msgs/msg/String` | JSON (`id`, `text`, `model`, `turn`) | Issue #4 (LLM + One Button) |
| `/samantha/llm/candidate` | `std_msgs/msg/String` | JSON (`id`, `kind`, `text`, `ms`) | Issue #4 (LLM + One Button) |
| `/samantha/virtual_switch` | `std_msgs/msg/String` | JSON (`seq`, `hit`, `stamp`) | Issues #4, #6 (One Button / Camera) |
| `/samantha/input/speech` | `std_msgs/msg/String` | Plain UTF-8 text | Issue #7 (Local ASR) |
| `/samantha/music/*`, `/samantha/image/*` | `std_msgs/msg/String` | JSON (`cmd`, `state`, `emergency_stop`) | Issue #8 (Creative Organs) |
| `/samantha/call/*` | `std_msgs/msg/String` | JSON (`wake`, `stop`, `heartbeat`) | Issue #9 (Samantha Call) |

### Offline Research Observation Only (File-Scoped, Non-Executable / 観測・照合専用)
| Topic | Type | Format | Safety Boundary |
|---|---|---|---|
| `/sc_lab/v1/synthetic_observations` | `std_msgs/msg/String` | JSON (`executable: false`, synthetic prompt/reply/label) | **Offline MCAP file readback only (`ROS_DOMAIN_ID=96`).** Must never be replayed via `ros2 bag play` onto live `/samantha/*` domains or connected to any actuator, model, or approval handler. |

> **Rule on Offline Observation Bags（オフライン記録バッグの運用禁止則）**:
> - Synthetic MCAP archives are written and verified via file-only `rosbag2` reader/writer calls for reproducibility checks.
> - Timestamps in `CPU-v1` offline archives are reconstructed post-hoc from serialized durations and do **not** represent live ROS 2 transport latency.
> - **Never** re-publish synthetic approval/rejection labels or historical AI replies to operational nodes.

---

## 4. UTF-8 & QoS Baseline

- **Encoding**: All `std_msgs/msg/String` payloads are strictly **UTF-8**. Full-width spaces (`U+3000`), diacritics, CJK/Hangul scripts, symbols, and structured JSON strings must pass without lossy normalization.
- **QoS**: `ReliabilityPolicy.RELIABLE`, `DurabilityPolicy.VOLATILE`, `depth >= 20`.
- **Discovery Handshake**: Publishers running in non-interactive/scripted mode should wait for `pub.get_subscription_count() >= 1` plus a short settle pause (`~100–150 ms`) before sending the first message to avoid DDS discovery-race drops.
- **Future ROS 2 Interfaces**: Short request/response queries may adopt ROS 2 **Services**, and long-running cancellable tasks (e.g., local generation/super-resolution) may adopt ROS 2 **Actions** in later issues.
