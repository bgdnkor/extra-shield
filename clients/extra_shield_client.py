"""Minimal x402 client for Extra Shield (Base mainnet USDC, no KYC).

pip install "x402[evm]" eth-account httpx
Export EXTRA_SHIELD_KEY (hex private key of a funded Base wallet) to make paid calls.
"""
from __future__ import annotations

import os

import httpx

BASE = "https://extra-shield.gangkor1991.workers.dev"


def free_token(address: str, chain: str = "base") -> dict:
    """No payment needed (rate-limited)."""
    r = httpx.get(f"{BASE}/api/free/token", params={"address": address, "chain": chain}, timeout=30)
    r.raise_for_status()
    return r.json()


def price_of(path: str, **params) -> dict:
    """Unpaid request -> HTTP 402 body describing price, payTo and network."""
    r = httpx.get(f"{BASE}{path}", params=params, timeout=30)
    return r.json()


def paid_token(address: str, chain: str = "base") -> dict:
    """Paid call, $0.002 USDC, settled by an x402 facilitator."""
    key = os.environ.get("EXTRA_SHIELD_KEY")
    if not key:
        raise RuntimeError("set EXTRA_SHIELD_KEY to a funded Base wallet key")

    from eth_account import Account
    from x402.clients.httpx import x402HttpxClient

    with x402HttpxClient(account=Account.from_key(key)) as client:
        r = client.get(f"{BASE}/api/x402/token-audit", params={"address": address, "chain": chain}, timeout=60)
        r.raise_for_status()
        return r.json()


if __name__ == "__main__":
    print(free_token("0x532f27101965dd16442E59d40670FaF5eBB142E4")["verdict"])
