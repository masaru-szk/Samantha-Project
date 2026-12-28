#!/usr/bin/env python3
"""Automated multilingual UTF-8 & fault-handling self-test for Issue #1.

Derived from the ROS-01E UTF-8 communication experiment, expanded into a
cross-platform, zero-GUI, multi-process verification suite covering:
  1. ROS 2 startup & localhost-scoped discovery
  2. Arbitrary Japanese & regional (Iyo-ben) UTF-8 strings
  3. Multilingual strings (English, Korean, Chinese, French, emoji)
  4. Exact UTF-8 byte-for-byte integrity (hex comparison)
  5. Full-width space (U+3000) & punctuation/symbol preservation
  6. Continuous burst transmission & latency statistics
  7. Abnormal termination handling (peer loss, subscriber timeout, bad args)
  8. Clean shutdown & zero orphan child processes
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import platform
import statistics
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any

MULTILINGUAL_VECTORS: list[dict[str, str]] = [
    {"id": "ja_word", "category": "Japanese", "text": "ありがとう"},
    {"id": "ja_iyo_1", "category": "Japanese (Iyo-ben)", "text": "おるけ？"},
    {"id": "ja_iyo_2", "category": "Japanese (Iyo-ben)", "text": "ええんよ、もういっぺん"},
    {"id": "ja_fw_space", "category": "Full-width space (U+3000)", "text": "今出\u3000愛媛\u3000サマンサ"},
    {"id": "ja_fw_space_2", "category": "Full-width space (U+3000)", "text": "違う\u3000もういっぺん"},
    {"id": "en_phrase", "category": "English", "text": "Born in Imazu, nurtured by the world."},
    {"id": "ko_phrase", "category": "Korean", "text": "안녕하세요 사만사"},
    {"id": "zh_phrase", "category": "Chinese", "text": "你好，萨曼莎"},
    {"id": "fr_accent", "category": "French (diacritics)", "text": "Bonjour, ça va très bien !"},
    {"id": "symbols", "category": "Symbols & punctuation", "text": "A—B / [ok] {1:2} <tag> \"q\" 's' !?@#%&*+=-_~"},
    {"id": "mixed_emoji", "category": "Mixed + Emoji", "text": "ROS 2 神経系 🌐 → OK!"},
    {"id": "json_payload", "category": "Structured JSON string", "text": '{"op":"ping","lang":"ja/en/ko","space":"　"}'},
]


def _configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def _run_receiver_role(topic: str, expected: int, workdir: Path, timeout_sec: float) -> int:
    import rclpy  # type: ignore
    from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy  # type: ignore
    from std_msgs.msg import String  # type: ignore

    qos = QoSProfile(
        depth=max(32, expected + 10),
        reliability=ReliabilityPolicy.RELIABLE,
        durability=DurabilityPolicy.VOLATILE,
    )
    out_file = workdir / "receiver.jsonl"
    ready_file = workdir / "receiver.ready"
    records: list[dict[str, Any]] = []

    rclpy.init(args=[])
    node = None
    try:
        node = rclpy.create_node("samantha_selftest_receiver", enable_rosout=False)

        def _on_msg(msg: String) -> None:
            recv_ns = time.perf_counter_ns()
            raw = msg.data.encode("utf-8")
            records.append({
                "seq": len(records) + 1,
                "recv_ns": recv_ns,
                "text": msg.data,
                "utf8_hex": raw.hex(),
            })

        sub = node.create_subscription(String, topic, _on_msg, qos)
        ready_file.write_text("ready", encoding="ascii")

        deadline = time.monotonic() + timeout_sec
        while len(records) < expected and time.monotonic() < deadline:
            rclpy.spin_once(node, timeout_sec=0.02)
            _ = sub

        with out_file.open("w", encoding="utf-8") as f:
            for rec in records:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return 0 if len(records) == expected else 1
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


def _run_sender_role(
    topic: str,
    payloads_file: Path,
    workdir: Path,
    interval_sec: float,
    timeout_sec: float,
) -> int:
    import rclpy  # type: ignore
    from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy  # type: ignore
    from std_msgs.msg import String  # type: ignore

    payloads: list[str] = json.loads(payloads_file.read_text(encoding="utf-8"))
    qos = QoSProfile(
        depth=max(32, len(payloads) + 10),
        reliability=ReliabilityPolicy.RELIABLE,
        durability=DurabilityPolicy.VOLATILE,
    )
    out_file = workdir / "sender.jsonl"
    records: list[dict[str, Any]] = []

    rclpy.init(args=[])
    node = None
    try:
        node = rclpy.create_node("samantha_selftest_sender", enable_rosout=False)
        pub = node.create_publisher(String, topic, qos)

        deadline = time.monotonic() + timeout_sec
        while True:
            matched = [info.node_name for info in node.get_subscriptions_info_by_topic(topic)]
            if pub.get_subscription_count() >= 1 and "samantha_selftest_receiver" in matched:
                break
            if time.monotonic() >= deadline:
                return 3 if pub.get_subscription_count() < 1 else 4
            rclpy.spin_once(node, timeout_sec=0.05)

        # Allow DDS reader/writer endpoints to finish handshake.
        rclpy.spin_once(node, timeout_sec=0.15)

        for idx, text in enumerate(payloads, start=1):
            if pub.get_subscription_count() < 1:
                return 5
            send_ns = time.perf_counter_ns()
            pub.publish(String(data=text))
            raw = text.encode("utf-8")
            records.append({
                "seq": idx,
                "send_ns": send_ns,
                "text": text,
                "utf8_hex": raw.hex(),
            })
            rclpy.spin_once(node, timeout_sec=max(0.005, interval_sec))

        rclpy.spin_once(node, timeout_sec=0.25)
        with out_file.open("w", encoding="utf-8") as f:
            for rec in records:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return 0
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


def _base_env(domain_id: int, log_dir: Path) -> dict[str, str]:
    env = os.environ.copy()
    env["ROS_DOMAIN_ID"] = str(domain_id)
    env["ROS_AUTOMATIC_DISCOVERY_RANGE"] = "LOCALHOST"
    env["ROS_STATIC_PEERS"] = ""
    env["ROS_LOG_DIR"] = str(log_dir)
    env["PYTHONUTF8"] = "1"
    env["PYTHONNOUSERSITE"] = "1"
    return env


def _run_roundtrip(
    script_path: Path,
    topic: str,
    payloads: list[str],
    env: dict[str, str],
    interval_sec: float,
    timeout_sec: float,
) -> dict[str, Any]:
    with tempfile.TemporaryDirectory(prefix="samantha_rt_") as td:
        workdir = Path(td)
        payloads_file = workdir / "payloads.json"
        payloads_file.write_text(json.dumps(payloads, ensure_ascii=False), encoding="utf-8")

        rx_cmd = [
            sys.executable, "-B", str(script_path),
            "--role", "receiver",
            "--topic", topic,
            "--expected", str(len(payloads)),
            "--workdir", str(workdir),
            "--timeout", str(timeout_sec),
        ]
        tx_cmd = [
            sys.executable, "-B", str(script_path),
            "--role", "sender",
            "--topic", topic,
            "--payloads-file", str(payloads_file),
            "--workdir", str(workdir),
            "--interval", str(interval_sec),
            "--timeout", str(timeout_sec),
        ]

        t0 = time.perf_counter()
        rx = subprocess.Popen(rx_cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        tx = None
        try:
            ready_deadline = time.monotonic() + 10.0
            while not (workdir / "receiver.ready").exists():
                if rx.poll() is not None:
                    break
                if time.monotonic() >= ready_deadline:
                    break
                time.sleep(0.05)

            tx = subprocess.Popen(tx_cmd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            tx_out, tx_err = tx.communicate(timeout=timeout_sec + 5.0)
            rx_out, rx_err = rx.communicate(timeout=timeout_sec + 5.0)
            elapsed_ms = round((time.perf_counter() - t0) * 1000.0, 2)
        finally:
            for proc in (tx, rx):
                if proc is not None and proc.poll() is None:
                    proc.terminate()
                    try:
                        proc.wait(timeout=3.0)
                    except subprocess.TimeoutExpired:
                        proc.kill()
                        proc.wait(timeout=3.0)

        sent_path = workdir / "sender.jsonl"
        recv_path = workdir / "receiver.jsonl"
        sent = [json.loads(line) for line in sent_path.read_text(encoding="utf-8").splitlines()] if sent_path.exists() else []
        recv = [json.loads(line) for line in recv_path.read_text(encoding="utf-8").splitlines()] if recv_path.exists() else []

        exact_matches = 0
        utf8_matches = 0
        latencies_ms: list[float] = []
        for s_rec, r_rec in zip(sent, recv):
            if s_rec["text"] == r_rec["text"]:
                exact_matches += 1
            if s_rec["utf8_hex"] == r_rec["utf8_hex"]:
                utf8_matches += 1
            # perf_counter_ns is process-local on some platforms, so only record non-negative sane deltas.
            delta_ms = (r_rec["recv_ns"] - s_rec["send_ns"]) / 1e6
            if 0.0 <= delta_ms < 10_000.0:
                latencies_ms.append(round(delta_ms, 3))

        ok = (
            tx.returncode == 0
            and rx.returncode == 0
            and len(sent) == len(payloads)
            and len(recv) == len(payloads)
            and exact_matches == len(payloads)
            and utf8_matches == len(payloads)
        )

        return {
            "ok": ok,
            "expected": len(payloads),
            "sent": len(sent),
            "received": len(recv),
            "text_exact_matches": exact_matches,
            "utf8_hex_exact_matches": utf8_matches,
            "tx_returncode": tx.returncode,
            "rx_returncode": rx.returncode,
            "elapsed_ms": elapsed_ms,
            "child_processes_remaining": sum(1 for p in (tx, rx) if p.poll() is None),
            "latency_ms_summary": {
                "samples": len(latencies_ms),
                "min": min(latencies_ms) if latencies_ms else None,
                "median": round(statistics.median(latencies_ms), 3) if latencies_ms else None,
                "max": max(latencies_ms) if latencies_ms else None,
            },
            "tx_stderr_nonempty": bool(tx_err.strip()),
            "rx_stderr_nonempty": bool(rx_err.strip()),
            "tx_stdout_lines": len(tx_out.splitlines()),
            "rx_stdout_lines": len(rx_out.splitlines()),
        }


def _run_fault_tests(script_dir: Path, env: dict[str, str], topic_prefix: str) -> dict[str, Any]:
    talker = script_dir / "talker_cli.py"
    listener = script_dir / "listener_cli.py"
    results: dict[str, Any] = {}

    # Fault 1: Invalid topic rejection
    p_bad = subprocess.run(
        [sys.executable, "-B", str(talker), "--topic", "invalid topic!", "--message", "x"],
        env=env,
        capture_output=True,
        text=True,
        timeout=15.0,
    )
    results["invalid_topic_rejected"] = {
        "ok": p_bad.returncode == 2,
        "returncode": p_bad.returncode,
    }

    # Fault 2: Safety guard rejects non-LOCALHOST scope by default
    bad_env = env.copy()
    bad_env["ROS_AUTOMATIC_DISCOVERY_RANGE"] = "SUBNET"
    p_scope = subprocess.run(
        [sys.executable, "-B", str(talker), "--topic", f"{topic_prefix}/scope", "--message", "x"],
        env=bad_env,
        capture_output=True,
        text=True,
        timeout=15.0,
    )
    results["non_localhost_guard_blocked"] = {
        "ok": p_scope.returncode == 2,
        "returncode": p_scope.returncode,
    }

    # Fault 3: Subscriber wait timeout (no listener running)
    p_timeout = subprocess.run(
        [
            sys.executable, "-B", str(talker),
            "--topic", f"{topic_prefix}/nobody",
            "--message", "hello",
            "--wait-subscriber", "0.5",
        ],
        env=env,
        capture_output=True,
        text=True,
        timeout=15.0,
    )
    results["no_subscriber_timeout_handled"] = {
        "ok": p_timeout.returncode == 1,
        "returncode": p_timeout.returncode,
    }

    # Fault 4: Abrupt termination of listener (SIGTERM / terminate) -> clean exit, 0 orphans
    rx = subprocess.Popen(
        [sys.executable, "-B", str(listener), "--topic", f"{topic_prefix}/abort", "--timeout", "10"],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    time.sleep(0.8)
    rx.terminate()
    try:
        rx.communicate(timeout=5.0)
        terminated_cleanly = rx.poll() is not None
    except subprocess.TimeoutExpired:
        rx.kill()
        rx.communicate(timeout=3.0)
        terminated_cleanly = False

    results["abrupt_listener_termination"] = {
        "ok": terminated_cleanly and rx.poll() is not None,
        "returncode": rx.returncode,
        "remaining": 0 if rx.poll() is not None else 1,
    }

    # Fault 5: talker_cli + listener_cli interactive/CLI end-to-end check
    cli_topic = f"{topic_prefix}/cli"
    sample_msg = "今出から世界へ　Born in Imazu! 안녕하세요"
    rx_cli = subprocess.Popen(
        [
            sys.executable, "-B", str(listener),
            "--topic", cli_topic,
            "--max-messages", "1",
            "--timeout", "10",
            "--jsonl",
        ],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    )
    time.sleep(0.8)
    tx_cli = subprocess.run(
        [
            sys.executable, "-B", str(talker),
            "--topic", cli_topic,
            "--message", sample_msg,
            "--wait-subscriber", "6",
        ],
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        timeout=15.0,
    )
    rx_stdout, _ = rx_cli.communicate(timeout=10.0)
    cli_match = False
    if rx_stdout.strip():
        try:
            rec = json.loads(rx_stdout.strip().splitlines()[-1])
            cli_match = (
                rec.get("text") == sample_msg
                and rec.get("utf8_hex") == sample_msg.encode("utf-8").hex()
            )
        except Exception:
            cli_match = False
    results["cli_talker_listener_e2e"] = {
        "ok": tx_cli.returncode == 0 and rx_cli.returncode == 0 and cli_match,
        "tx_returncode": tx_cli.returncode,
        "rx_returncode": rx_cli.returncode,
        "utf8_exact_match": cli_match,
    }

    results["all_ok"] = all(v["ok"] for v in results.values() if isinstance(v, dict))
    return results


def main(argv: list[str] | None = None) -> int:
    _configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Run automated multilingual UTF-8 & safety verification for Issue #1."
    )
    parser.add_argument("--domain-id", type=int, default=42, help="ROS_DOMAIN_ID (default: 42).")
    parser.add_argument("--burst-count", type=int, default=25, help="Continuous burst message count.")
    parser.add_argument("--json-report", type=str, default="", help="Optional path to save JSON report.")
    # Internal worker arguments
    parser.add_argument("--role", choices=["sender", "receiver"], default=None, help=argparse.SUPPRESS)
    parser.add_argument("--topic", default="", help=argparse.SUPPRESS)
    parser.add_argument("--expected", type=int, default=0, help=argparse.SUPPRESS)
    parser.add_argument("--payloads-file", default="", help=argparse.SUPPRESS)
    parser.add_argument("--workdir", default="", help=argparse.SUPPRESS)
    parser.add_argument("--interval", type=float, default=0.05, help=argparse.SUPPRESS)
    parser.add_argument("--timeout", type=float, default=20.0, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)

    if args.role == "receiver":
        return _run_receiver_role(args.topic, args.expected, Path(args.workdir), args.timeout)
    if args.role == "sender":
        return _run_sender_role(
            args.topic, Path(args.payloads_file), Path(args.workdir), args.interval, args.timeout
        )

    script_path = Path(__file__).resolve()
    script_dir = script_path.parent
    run_id = uuid.uuid4().hex[:8]
    topic_prefix = f"/samantha/selftest_{run_id}"

    with tempfile.TemporaryDirectory(prefix="samantha_roslog_") as log_td:
        env = _base_env(args.domain_id, Path(log_td))

        print(f"=== Samantha Issue #1 Self-Test (run={run_id}, domain={args.domain_id}, LOCALHOST) ===")

        # 1. Multilingual & UTF-8 / full-width space / symbols round-trip
        vectors = [v["text"] for v in MULTILINGUAL_VECTORS]
        multi_res = _run_roundtrip(
            script_path, f"{topic_prefix}/multilingual", vectors, env, interval_sec=0.05, timeout_sec=20.0
        )
        print(
            f"[{'PASS' if multi_res['ok'] else 'FAIL'}] Multilingual UTF-8 round-trip: "
            f"{multi_res['utf8_hex_exact_matches']}/{multi_res['expected']} exact "
            f"({multi_res['elapsed_ms']} ms)"
        )

        # 2. Continuous burst transmission
        burst_payloads = [
            f"seq={i:03d} | 今出\u3000Imazu | 안녕 | #{i * 7}"
            for i in range(1, args.burst_count + 1)
        ]
        burst_res = _run_roundtrip(
            script_path, f"{topic_prefix}/burst", burst_payloads, env, interval_sec=0.015, timeout_sec=25.0
        )
        print(
            f"[{'PASS' if burst_res['ok'] else 'FAIL'}] Continuous burst transmission: "
            f"{burst_res['utf8_hex_exact_matches']}/{burst_res['expected']} exact "
            f"({burst_res['elapsed_ms']} ms)"
        )

        # 3. Fault handling & CLI end-to-end
        fault_res = _run_fault_tests(script_dir, env, topic_prefix)
        for key, val in fault_res.items():
            if isinstance(val, dict):
                print(f"[{'PASS' if val['ok'] else 'FAIL'}] {key}: {val}")

        overall = multi_res["ok"] and burst_res["ok"] and fault_res["all_ok"]
        summary = {
            "run_id": run_id,
            "timestamp_jst": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
            "platform": {
                "os": platform.system(),
                "release": platform.release(),
                "machine": platform.machine(),
                "python": platform.python_version(),
            },
            "ros2_scope": {
                "ROS_DOMAIN_ID": args.domain_id,
                "ROS_AUTOMATIC_DISCOVERY_RANGE": "LOCALHOST",
                "ROS_STATIC_PEERS": "",
            },
            "multilingual_test": multi_res,
            "burst_test": burst_res,
            "fault_and_cli_tests": fault_res,
            "overall_pass": overall,
        }

        if args.json_report:
            Path(args.json_report).write_text(
                json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
            )

        print(f"\nOverall Self-Test: {'PASS' if overall else 'FAIL'}")
        return 0 if overall else 1


if __name__ == "__main__":
    raise SystemExit(main())
