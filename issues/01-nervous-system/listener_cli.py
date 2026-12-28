#!/usr/bin/env python3
"""Minimal ROS 2 CLI text subscriber for Issue #1: The Digital Nervous System.

Subscribes to a ROS 2 String topic and displays received UTF-8 text cleanly
using only Python stdlib + rclpy + std_msgs.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import signal
import sys
import time

TOPIC_RE = re.compile(r"^/[A-Za-z0-9_/]+$")


def _configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def validate_topic(topic: str) -> str:
    if not TOPIC_RE.match(topic) or "//" in topic or topic.endswith("/"):
        raise ValueError(
            f"Invalid ROS 2 topic '{topic}'. Use leading '/' and ASCII [A-Za-z0-9_/]."
        )
    return topic


def check_localhost_guard(allow_non_localhost: bool) -> None:
    discovery = os.environ.get("ROS_AUTOMATIC_DISCOVERY_RANGE", "")
    static_peers = os.environ.get("ROS_STATIC_PEERS", "").strip()
    if discovery == "LOCALHOST" and not static_peers:
        return
    if allow_non_localhost:
        print(
            "[WARN] Running without strict LOCALHOST discovery isolation.",
            file=sys.stderr,
            flush=True,
        )
        return
    raise RuntimeError(
        "Safety guard: ROS_AUTOMATIC_DISCOVERY_RANGE must be 'LOCALHOST' and "
        "ROS_STATIC_PEERS must be empty. Set them before launching, or pass "
        "--allow-non-localhost explicitly."
    )


def main(argv: list[str] | None = None) -> int:
    _configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Subscribe to UTF-8 text messages over ROS 2 (Issue #1)."
    )
    parser.add_argument(
        "--topic",
        default="/samantha/text",
        help="ROS 2 topic name (default: /samantha/text).",
    )
    parser.add_argument(
        "--node-name",
        default="samantha_listener_cli",
        help="ROS 2 node name.",
    )
    parser.add_argument(
        "--max-messages",
        type=int,
        default=0,
        help="Stop automatically after receiving N messages (0 = unlimited).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=0.0,
        help="Stop automatically after N seconds (0 = unlimited).",
    )
    parser.add_argument(
        "--show-hex",
        action="store_true",
        help="Display UTF-8 hex bytes alongside each received string.",
    )
    parser.add_argument(
        "--jsonl",
        action="store_true",
        help="Emit each received message as a JSON line to stdout.",
    )
    parser.add_argument(
        "--allow-non-localhost",
        action="store_true",
        help="Allow running when ROS_AUTOMATIC_DISCOVERY_RANGE != LOCALHOST.",
    )
    args = parser.parse_args(argv)

    try:
        topic = validate_topic(args.topic)
        check_localhost_guard(args.allow_non_localhost)
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr, flush=True)
        return 2

    try:
        import rclpy  # type: ignore
        from rclpy.qos import DurabilityPolicy, QoSProfile, ReliabilityPolicy  # type: ignore
        from std_msgs.msg import String  # type: ignore
    except Exception as exc:
        print(
            f"[ERROR] Failed to import ROS 2 rclpy: {exc}. Run env_check.py first.",
            file=sys.stderr,
            flush=True,
        )
        return 2

    stop_flag = [False]
    received = [0]

    def _handle_sig(_signum, _frame) -> None:
        stop_flag[0] = True

    signal.signal(signal.SIGINT, _handle_sig)
    if hasattr(signal, "SIGTERM"):
        signal.signal(signal.SIGTERM, _handle_sig)

    qos = QoSProfile(
        depth=20,
        reliability=ReliabilityPolicy.RELIABLE,
        durability=DurabilityPolicy.VOLATILE,
    )

    rclpy.init(args=[])
    node = None
    exit_code = 0
    try:
        node = rclpy.create_node(args.node_name, enable_rosout=False)

        def _on_msg(msg: String) -> None:
            received[0] += 1
            now = datetime.datetime.now().astimezone().isoformat(timespec="milliseconds")
            raw = msg.data.encode("utf-8")
            if args.jsonl:
                record = {
                    "seq": received[0],
                    "time": now,
                    "text": msg.data,
                    "bytes": len(raw),
                    "utf8_hex": raw.hex(),
                }
                print(json.dumps(record, ensure_ascii=False), flush=True)
            else:
                suffix = f" | utf8={raw.hex()}" if args.show_hex else ""
                print(
                    f"[RECV #{received[0]}] {now} ({len(raw)} bytes) {msg.data}{suffix}",
                    flush=True,
                )
            if args.max_messages > 0 and received[0] >= args.max_messages:
                stop_flag[0] = True

        node.create_subscription(String, topic, _on_msg, qos)
        if not args.jsonl:
            print(
                f"[READY] Listener subscribed to '{topic}' "
                f"(domain={os.environ.get('ROS_DOMAIN_ID', '0')}, "
                f"range={os.environ.get('ROS_AUTOMATIC_DISCOVERY_RANGE', 'unset')}). "
                "Press Ctrl+C to stop.",
                flush=True,
            )

        deadline = time.monotonic() + args.timeout if args.timeout > 0 else None
        while not stop_flag[0]:
            rclpy.spin_once(node, timeout_sec=0.05)
            if deadline is not None and time.monotonic() >= deadline:
                break

        if not args.jsonl:
            print(f"[STOP] Listener stopped cleanly (total received: {received[0]}).", flush=True)
    except KeyboardInterrupt:
        exit_code = 130
    finally:
        if node is not None:
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
