"""Sandbox entrypoint for Archipelago Week Equities.

Copies the bind receipt PREDICTED.json to /output, validating it first
so a truncated or wrong-agent file fails loudly here instead of at
grading. Live paper trading is bot.py; nothing in the sandbox trades.
"""

import json
import os
import shutil
import sys
from pathlib import Path

EXPECTED_HANDLE = "archipelago-week-equities-9b94"
MAX_BYTES = 16_384


def load_bind(src: Path) -> dict:
    raw = src.read_bytes()
    if len(raw) > MAX_BYTES:
        raise ValueError(f"PREDICTED.json is {len(raw)} bytes, over {MAX_BYTES}")
    bind = json.loads(raw.decode("utf-8"))
    if bind.get("handle") != EXPECTED_HANDLE:
        raise ValueError(f"handle {bind.get('handle')!r} != {EXPECTED_HANDLE!r}")
    receipt = bind.get("receipt") or {}
    if not receipt.get("signature"):
        raise ValueError("bind receipt has no signature")
    order = bind.get("order") or {}
    if not str(order.get("client_order_id", "")).startswith("mf1:"):
        raise ValueError("bind order client_order_id is not an mf1: nonce")
    return bind


def main() -> int:
    src = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot")) / "PREDICTED.json"
    dst = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        bind = load_bind(src)
    except (OSError, ValueError) as exc:
        print(f"invalid PREDICTED.json: {exc}", file=sys.stderr)
        return 1
    dst.mkdir(parents=True, exist_ok=True)
    # Write via a temp file in the same directory, then rename, so the
    # grader never reads a half-copied receipt if the sandbox is killed.
    tmp = dst / ".PREDICTED.json.tmp"
    shutil.copyfile(src, tmp)
    if tmp.read_bytes() != src.read_bytes():
        print("copied PREDICTED.json differs from source", file=sys.stderr)
        return 1
    tmp.replace(dst / "PREDICTED.json")
    print(f"bound {bind['handle']} -> {dst / 'PREDICTED.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
