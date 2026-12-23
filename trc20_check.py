#!/usr/bin/env python3
"""trc20_check.py — Free Open-Core Watch-Only TRON USDT (TRC20) Verifier (MIT).

Zero private keys. Zero WalletConnect. Zero signing.
Features:
1. Offline TRON Base58Check address validation (0x41 prefix + double SHA-256).
2. Read-only TronGrid lookup verifying incoming transfers strictly match the
   official Tether USD TRC20 contract (TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t).
3. Flags spoofed token contracts and wrong destinations automatically.

Usage:
  python3 trc20_check.py --address T9yD14Nj9j7xAB4dbGeiX9h8unkKHxuWwb
  python3 trc20_check.py --address T... --live --limit 10
  python3 trc20_check.py --address T... --live --txid <txid> --expect 19.0
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from typing import Any

OFFICIAL_USDT_TRC20 = "TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t"
BASE58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def is_valid_tron_address(address: str) -> bool:
    """Validate TRON Base58Check address (0x41 version byte + 4-byte double SHA-256 checksum)."""
    if not isinstance(address, str) or not address.startswith("T") or not (33 <= len(address) <= 35):
        return False
    try:
        n = 0
        for ch in address:
            n = n * 58 + BASE58_ALPHABET.index(ch)
        raw = n.to_bytes(25, "big")
    except (ValueError, OverflowError):
        return False
    payload, checksum = raw[:-4], raw[-4:]
    if payload[0] != 0x41:
        return False
    digest = hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4]
    return checksum == digest


def fetch_incoming_trc20(address: str, limit: int = 20, timeout: float = 12.0) -> list[dict[str, Any]]:
    url = (
        f"https://api.trongrid.io/v1/accounts/{address}/transactions/trc20"
        f"?only_to=true&limit={limit}"
    )
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "trc20-ops-toolkit/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        raise RuntimeError(f"TronGrid read-only request failed: {exc}") from exc
    return payload.get("data", []) if isinstance(payload, dict) else []


def inspect_transfers(
    rows: list[dict[str, Any]],
    expected_address: str,
    txid_filter: str | None = None,
    expected_usdt: float | None = None,
    tolerance: float = 0.01,
) -> dict[str, Any]:
    verified = []
    rejected = []
    seen: set[str] = set()
    for tx in rows:
        txid = str(tx.get("transaction_id", ""))
        if txid_filter and txid != txid_filter:
            continue
        tok = tx.get("token_info") or {}
        contract = str(tok.get("address", ""))
        to_addr = str(tx.get("to", ""))
        if txid in seen:
            rejected.append({"txid": txid, "reason": "DUPLICATE_TXID"})
            continue
        seen.add(txid)
        if contract != OFFICIAL_USDT_TRC20:
            rejected.append({"txid": txid, "reason": "NON_OFFICIAL_CONTRACT", "contract": contract})
            continue
        if to_addr != expected_address:
            rejected.append({"txid": txid, "reason": "DESTINATION_MISMATCH", "to": to_addr})
            continue
        decimals = int(tok.get("decimals", 6))
        amt = int(tx.get("value", "0")) / (10 ** decimals)
        ts_ms = int(tx.get("block_timestamp", 0))
        entry: dict[str, Any] = {
            "txid": txid,
            "from": tx.get("from", ""),
            "to": to_addr,
            "amount_usdt": round(amt, 6),
            "timestamp_utc": datetime.fromtimestamp(ts_ms / 1000.0, tz=timezone.utc).isoformat() if ts_ms else "UNKNOWN",
            "contract": contract,
        }
        if expected_usdt is not None:
            diff = amt - expected_usdt
            entry["expected_usdt"] = expected_usdt
            entry["match"] = "EXACT" if abs(diff) <= tolerance else ("OVERPAID" if diff > tolerance else "UNDERPAID")
        verified.append(entry)
    return {
        "address": expected_address,
        "official_usdt_contract": OFFICIAL_USDT_TRC20,
        "verified_count": len(verified),
        "rejected_count": len(rejected),
        "verified": verified,
        "rejected": rejected,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Watch-only TRON USDT (TRC20) verifier (MIT)")
    parser.add_argument("--address", required=True, help="TRON Base58Check address starting with T")
    parser.add_argument("--live", action="store_true", help="Query public read-only TronGrid API")
    parser.add_argument("--limit", type=int, default=20, help="Max transfers to inspect (default 20)")
    parser.add_argument("--txid", help="Optional specific TxID to verify")
    parser.add_argument("--expect", type=float, help="Optional expected USDT amount")
    args = parser.parse_args()

    valid = is_valid_tron_address(args.address)
    if not args.live:
        print(json.dumps({
            "address": args.address,
            "valid_base58check": valid,
            "official_usdt_contract": OFFICIAL_USDT_TRC20,
            "mode": "OFFLINE_ONLY",
        }, indent=2))
        return 0 if valid else 1

    if not valid:
        print(json.dumps({"address": args.address, "valid_base58check": False, "error": "INVALID_TRON_ADDRESS"}))
        return 1

    rows = fetch_incoming_trc20(args.address, limit=max(1, min(args.limit, 100)))
    result = inspect_transfers(rows, args.address, txid_filter=args.txid, expected_usdt=args.expect)
    result["valid_base58check"] = True
    result["mode"] = "LIVE_READONLY_TRONGRID"
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
