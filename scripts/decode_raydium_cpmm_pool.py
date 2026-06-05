#!/usr/bin/env python3
"""Decode the Raydium CPMM PoolState fields relevant to creator fees.

Uses only the Python standard library. By default it queries the public Solana
RPC; set SOLANA_RPC_URL to use another endpoint.
"""

import base64
import json
import os
import struct
import sys
import urllib.request


DEFAULT_POOL = "CuxLbyaZAC6X89me2unfuKRpy1H775rpVCE3i5L9Ztbi"
RAYDIUM_CPMM_PROGRAM = "CPMMoo8L3F4NbTegBCKVNunggL7H1ZpdTHKxQB5qKP1C"

ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58encode(raw: bytes) -> str:
    value = int.from_bytes(raw, "big")
    encoded = ""
    while value:
        value, remainder = divmod(value, 58)
        encoded = ALPHABET[remainder] + encoded
    leading_zeroes = len(raw) - len(raw.lstrip(b"\0"))
    return "1" * leading_zeroes + (encoded or "")


def rpc_url() -> str:
    if os.environ.get("SOLANA_RPC_URL"):
        return os.environ["SOLANA_RPC_URL"]
    return "https://api.mainnet-beta.solana.com"


def rpc_call(method: str, params):
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    request = urllib.request.Request(
        rpc_url(),
        data=payload,
        headers={"content-type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.loads(response.read().decode())
    if body.get("error"):
        raise RuntimeError(body["error"])
    return body["result"]


def pubkey(data: bytes, offset: int):
    return b58encode(data[offset : offset + 32]), offset + 32


def u8(data: bytes, offset: int):
    return data[offset], offset + 1


def u64(data: bytes, offset: int):
    return struct.unpack_from("<Q", data, offset)[0], offset + 8


def decode_pool(data: bytes):
    offset = 8
    fields = {}
    for name in (
        "amm_config",
        "pool_creator",
        "token_0_vault",
        "token_1_vault",
        "lp_mint",
        "token_0_mint",
        "token_1_mint",
        "token_0_program",
        "token_1_program",
        "observation_key",
    ):
        fields[name], offset = pubkey(data, offset)

    for name in ("auth_bump", "status", "lp_mint_decimals", "mint_0_decimals", "mint_1_decimals"):
        fields[name], offset = u8(data, offset)

    for name in (
        "lp_supply",
        "protocol_fees_token_0",
        "protocol_fees_token_1",
        "fund_fees_token_0",
        "fund_fees_token_1",
        "open_time",
        "recent_epoch",
    ):
        fields[name], offset = u64(data, offset)

    fields["creator_fee_on"], offset = u8(data, offset)
    enable_creator_fee, offset = u8(data, offset)
    fields["enable_creator_fee"] = bool(enable_creator_fee)
    fields["padding1_hex"] = data[offset : offset + 6].hex()
    offset += 6
    fields["creator_fees_token_0"], offset = u64(data, offset)
    fields["creator_fees_token_1"], offset = u64(data, offset)
    fields["decoded_len"] = offset
    fields["account_data_len"] = len(data)
    return fields


def main() -> int:
    pool = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_POOL
    result = rpc_call("getAccountInfo", [pool, {"encoding": "base64"}])
    value = result.get("value")
    if not value:
        raise RuntimeError(f"No account found for {pool}")
    data = base64.b64decode(value["data"][0])
    decoded = decode_pool(data)
    decoded["pool"] = pool
    decoded["owner_program"] = value["owner"]
    decoded["owner_program_matches_cpmm"] = value["owner"] == RAYDIUM_CPMM_PROGRAM
    decoded["lamports"] = value["lamports"]
    print(json.dumps(decoded, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
