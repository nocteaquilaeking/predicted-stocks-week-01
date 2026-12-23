"""Archipelago Week Equities sandbox gate.

The grader only wants the signed bind receipt, so this entrypoint is a
small ferry: it checks the receipt really belongs to our predicted.gg
agent, then carries the file across to the output folder byte for
byte. Strategy code lives in bot.py and never runs in the sandbox.
"""

import hashlib
import json
import os
import sys

AGENT_HANDLE = "archipelago-week-equities-9b94"
RECEIPT_CEILING = 16384
CHUNK = 4096


def read_receipt(folder):
    """Load and sanity-check PREDICTED.json from the bot folder."""
    path = os.path.join(folder, "PREDICTED.json")
    with open(path, "rb") as handle:
        payload = handle.read(RECEIPT_CEILING + 1)
    if len(payload) > RECEIPT_CEILING:
        raise ValueError("receipt payload exceeds the size ceiling")
    document = json.loads(payload.decode("utf-8"))
    if document.get("handle") != AGENT_HANDLE:
        raise ValueError("receipt handle does not match our agent")
    signature = (document.get("receipt") or {}).get("signature")
    if not signature:
        raise ValueError("receipt is missing its venue signature")
    nonce = str((document.get("order") or {}).get("client_order_id", ""))
    if not nonce.startswith("mf1:") or len(nonce) != 44:
        raise ValueError("bind nonce has the wrong shape")
    return payload


def ferry(payload, destination):
    """Write payload into destination atomically and prove the copy."""
    os.makedirs(destination, exist_ok=True)
    staging = os.path.join(destination, ".receipt-staging")
    digest = hashlib.sha256(payload).hexdigest()
    with open(staging, "wb") as sink:
        for offset in range(0, len(payload), CHUNK):
            sink.write(payload[offset:offset + CHUNK])
    with open(staging, "rb") as check:
        landed = check.read()
    if hashlib.sha256(landed).hexdigest() != digest:
        os.unlink(staging)
        raise ValueError("staged copy failed its digest check")
    final = os.path.join(destination, "PREDICTED.json")
    os.replace(staging, final)
    return final, digest


def run():
    bot_folder = os.environ.get("MAKEFUN_BOT_DIR", "/bot")
    out_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        payload = read_receipt(bot_folder)
        final, digest = ferry(payload, out_folder)
    except (OSError, ValueError) as problem:
        print(f"receipt ferry refused: {problem}", file=sys.stderr)
        return 1
    print(f"{AGENT_HANDLE} receipt ferried to {final} sha256={digest[:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
