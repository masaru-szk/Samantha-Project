#!/usr/bin/env python3
"""Environment diagnostics for Issue #1: The Digital Nervous System.

Checks Python version, UTF-8 console support, ROS 2 (rclpy / std_msgs),
localhost discovery settings, and ASCII log-directory safety without
modifying any system configuration or requiring a GUI.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import sys
import tempfile
from pathlib import Path
from typing import Any


def _configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _is_ascii(text: str) -> bool:
    try:
        text.encode("ascii")
        return True
    except UnicodeEncodeError:
        return False


def run_checks() -> dict[str, Any]:
    checks: list[dict[str, Any]] = []
    warnings: list[str] = []
    errors: list[str] = []

    py_ver = platform.python_version()
    py_ok = sys.version_info >= (3, 10)
    checks.append({
        "name": "python_version",
        "ok": py_ok,
        "detail": py_ver,
    })
    if not py_ok:
        errors.append(f"Python 3.10+ is recommended (detected {py_ver}).")

    stdout_enc = getattr(sys.stdout, "encoding", "unknown") or "unknown"
    utf8_ok = "utf" in stdout_enc.lower()
    checks.append({
        "name": "utf8_stdio",
        "ok": utf8_ok,
        "detail": stdout_enc,
    })
    if not utf8_ok:
        warnings.append(
            f"stdout encoding is '{stdout_enc}'. Set PYTHONUTF8=1 for reliable multilingual output."
        )

    discovery = os.environ.get("ROS_AUTOMATIC_DISCOVERY_RANGE", "")
    static_peers = os.environ.get("ROS_STATIC_PEERS", "")
    domain_id = os.environ.get("ROS_DOMAIN_ID", "")
    rmw_impl = os.environ.get("RMW_IMPLEMENTATION", "(default)")
    ros_log_dir = os.environ.get("ROS_LOG_DIR", "")

    localhost_ok = discovery == "LOCALHOST" and static_peers.strip() == ""
    checks.append({
        "name": "localhost_scope",
        "ok": localhost_ok,
        "detail": {
            "ROS_AUTOMATIC_DISCOVERY_RANGE": discovery or "(unset)",
            "ROS_STATIC_PEERS": static_peers or "(unset)",
            "ROS_DOMAIN_ID": domain_id or "(default: 0)",
            "RMW_IMPLEMENTATION": rmw_impl,
        },
    })
    if not localhost_ok:
        warnings.append(
            "Recommend setting ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST and leaving "
            "ROS_STATIC_PEERS empty to keep traffic strictly on this machine."
        )

    cwd_str = str(Path.cwd())
    log_target = ros_log_dir or cwd_str
    ascii_log_ok = _is_ascii(log_target)
    checks.append({
        "name": "ascii_log_path",
        "ok": ascii_log_ok,
        "detail": "ASCII-safe" if ascii_log_ok else "contains non-ASCII characters",
    })
    if not ascii_log_ok and platform.system() == "Windows":
        warnings.append(
            "Non-ASCII characters (such as em-dash '—' or Japanese) in ROS_LOG_DIR or "
            "working directory can trigger CP932/Fast DDS log errors on Windows. "
            "Set ROS_LOG_DIR to an ASCII path (e.g., system temp directory)."
        )

    rclpy_ok = False
    rclpy_detail = ""
    node_ok = False
    node_detail = ""
    try:
        import rclpy  # type: ignore
        from std_msgs.msg import String  # type: ignore

        _ = String
        rclpy_ok = True
        rclpy_detail = "rclpy and std_msgs imported successfully"

        # Verify minimal node creation and clean teardown using an ASCII temp log dir if needed.
        if not ros_log_dir and platform.system() == "Windows":
            os.environ["ROS_LOG_DIR"] = str(Path(tempfile.gettempdir()) / "samantha_ros_logs")
            Path(os.environ["ROS_LOG_DIR"]).mkdir(parents=True, exist_ok=True)

        rclpy.init(args=[])
        node = None
        try:
            node = rclpy.create_node("samantha_env_check", enable_rosout=False)
            node_ok = True
            node_detail = f"Created and destroyed node '{node.get_name()}'"
        finally:
            if node is not None:
                node.destroy_node()
            if rclpy.ok():
                rclpy.shutdown()
    except Exception as exc:
        rclpy_detail = f"{type(exc).__name__}: {exc}"
        errors.append(
            "ROS 2 Python libraries (rclpy / std_msgs) could not be initialized. "
            "Activate your ROS 2 environment first (see docs/SETUP_ROS2.md)."
        )

    checks.append({"name": "ros2_import", "ok": rclpy_ok, "detail": rclpy_detail})
    checks.append({"name": "ros2_node_lifecycle", "ok": node_ok, "detail": node_detail})

    return {
        "os": platform.system(),
        "os_release": platform.release(),
        "machine": platform.machine(),
        "python": py_ver,
        "checks": checks,
        "warnings": warnings,
        "errors": errors,
        "overall_ok": len(errors) == 0 and rclpy_ok and node_ok,
    }


def main(argv: list[str] | None = None) -> int:
    _configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Diagnose Python and ROS 2 readiness for Samantha Issue #1."
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print diagnostic summary as JSON.",
    )
    parser.add_argument(
        "--strict-localhost",
        action="store_true",
        help="Exit non-zero if ROS_AUTOMATIC_DISCOVERY_RANGE is not LOCALHOST.",
    )
    args = parser.parse_args(argv)

    result = run_checks()

    if args.strict_localhost:
        lh = next(c for c in result["checks"] if c["name"] == "localhost_scope")
        if not lh["ok"]:
            result["overall_ok"] = False
            result["errors"].append("Strict localhost check failed.")

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print("=== Samantha Issue #1 | Environment Check ===")
        print(f"Platform : {result['os']} {result['os_release']} ({result['machine']})")
        print(f"Python   : {result['python']}")
        for item in result["checks"]:
            mark = "PASS" if item["ok"] else "WARN/FAIL"
            print(f"[{mark:9s}] {item['name']}: {item['detail']}")
        if result["warnings"]:
            print("\nWarnings:")
            for w in result["warnings"]:
                print(f"  - {w}")
        if result["errors"]:
            print("\nErrors:")
            for e in result["errors"]:
                print(f"  - {e}")
        print(f"\nOverall  : {'READY' if result['overall_ok'] else 'NOT READY'}")

    return 0 if result["overall_ok"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
