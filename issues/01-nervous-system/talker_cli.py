#!/usr/bin/env python3
"""Minimal ROS 2 CLI text publisher for Issue #1: The Digital Nervous System.

Publishes arbitrary UTF-8 strings (Japanese, English, Korean, symbols, etc.)
to a ROS 2 topic using only Python stdlib + rclpy + std_msgs.
"""

from __future__ import annotations

import argparse
import os
import re
import signal
import sys
import time
from typing import Iterable

TOPIC_RE = re.compile(r"^/[A-Za-z0-9_/]+$")


def _configure_utf8_stdio() -> None:
    for stream in (sys.stdin, sys.stdout, sys.stderr):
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


def _publish_messages(
    node,
    pub,
    messages: Iterable[str],
    interval_sec: float,
    show_hex: bool,
    stop_flag: list[bool],
) -> int:
    import rclpy  # type: ignore
    from std_msgs.msg import String  # type: ignore

    count = 0
    for text in messages:
        if stop_flag[0]:
            break
        pub.publish(String(data=text))
        count += 1
        raw = text.encode("utf-8")
        suffix = f" | utf8={raw.hex()}" if show_hex else ""
        print(f"[SENT #{count}] ({len(raw)} bytes) {text}{suffix}", flush=True)
        rclpy.spin_once(node, timeout_sec=max(0.01, interval_sec))
    return count


def main(argv: list[str] | None = None) -> int:
    _configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Publish UTF-8 text messages over ROS 2 (Issue #1)."
    )
    parser.add_argument(
        "--topic",
        default="/samantha/text",
        help="ROS 2 topic name (default: /samantha/text).",
    )
    parser.add_argument(
        "--node-name",
        default="samantha_talker_cli",
        help="ROS 2 node name.",
    )
    parser.add_argument(
        "--message",
        action="append",
        help="Send one or more messages non-interactively and exit.",
    )
    parser.add_argument(
        "--wait-subscriber",
        type=float,
        default=5.0,
        help="Seconds to wait for at least one subscriber before non-interactive send (0 to skip).",
    )
    parser.add_argument(
        "--interval",
        type=float,
        default=0.1,
        help="Seconds between non-interactive messages.",
    )
    parser.add_argument(
        "--show-hex",
        action="store_true",
        help="Display UTF-8 hex bytes alongside each sent string.",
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
        pub = node.create_publisher(String, topic, qos)

        if args.message:
            if args.wait_subscriber > 0:
                deadline = time.monotonic() + args.wait_subscriber
                while not stop_flag[0] and pub.get_subscription_count() < 1:
                    if time.monotonic() >= deadline:
                        print(
                            f"[ERROR] Timed out after {args.wait_subscriber:.1f}s waiting "
                            f"for a subscriber on '{topic}'.",
                            file=sys.stderr,
                            flush=True,
                        )
                        return 1
                    rclpy.spin_once(node, timeout_sec=0.05)
                # Brief settle window after DDS match to avoid first-message drop.
                rclpy.spin_once(node, timeout_sec=0.1)

            _publish_messages(node, pub, args.message, args.interval, args.show_hex, stop_flag)
            rclpy.spin_once(node, timeout_sec=0.15)
        else:
            print(
                f"[READY] Talker publishing to '{topic}' "
                f"(domain={os.environ.get('ROS_DOMAIN_ID', '0')}, "
                f"range={os.environ.get('ROS_AUTOMATIC_DISCOVERY_RANGE', 'unset')}).",
                flush=True,
            )
            print("Type any UTF-8 text and press Enter. Type '/quit' or Ctrl+C to stop.", flush=True)
            count = 0
            while not stop_flag[0]:
                try:
                    line = input("> ")
                except (EOFError, KeyboardInterrupt):
                    break
                if line.strip() == "/quit":
                    break
                if pub.get_subscription_count() < 1:
                    print("[WARN] No subscriber detected yet; message sent anyway.", file=sys.stderr, flush=True)
                pub.publish(String(data=line))
                count += 1
                raw = line.encode("utf-8")
                suffix = f" | utf8={raw.hex()}" if args.show_hex else ""
                print(f"[SENT #{count}] ({len(raw)} bytes) {line}{suffix}", flush=True)
                rclpy.spin_once(node, timeout_sec=0.02)
            print(f"[STOP] Talker stopped cleanly (total sent: {count}).", flush=True)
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
