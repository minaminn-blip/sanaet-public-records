#!/usr/bin/env python3
"""Fetch public market-impact data for the SANAET Raydium pool.

Uses GeckoTerminal for OHLCV and pool data, plus DexScreener for a current
cross-check. No API key is required.
"""

import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone


POOL = "CuxLbyaZAC6X89me2unfuKRpy1H775rpVCE3i5L9Ztbi"
TOKEN = "2ieDnfWLzrat7zGFz4qFh5FMg75WkQrvmWaAHeSZoxHZ"
NETWORK = "solana"
SUPPLY = 999_997_440.362571


def get_json(url: str):
    request = urllib.request.Request(
        url,
        headers={
            "accept": "application/json",
            "user-agent": "sanaet-public-records/1.0",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode())


def iso(ts: int) -> str:
    return datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def gecko_pool():
    url = f"https://api.geckoterminal.com/api/v2/networks/{NETWORK}/pools/{POOL}"
    return get_json(url)


def gecko_ohlcv(timeframe="day", aggregate=1, limit=1000):
    params = urllib.parse.urlencode(
        {
            "aggregate": aggregate,
            "limit": limit,
            "currency": "usd",
            "token": "base",
        }
    )
    url = f"https://api.geckoterminal.com/api/v2/networks/{NETWORK}/pools/{POOL}/ohlcv/{timeframe}?{params}"
    return get_json(url)


def dexscreener_pair():
    url = f"https://api.dexscreener.com/latest/dex/pairs/{NETWORK}/{POOL}"
    return get_json(url)


def summarize_ohlcv(payload):
    rows = payload["data"]["attributes"]["ohlcv_list"]
    candles = [
        {
            "timestamp": int(row[0]),
            "time": iso(int(row[0])),
            "open": float(row[1]),
            "high": float(row[2]),
            "low": float(row[3]),
            "close": float(row[4]),
            "volume_usd": float(row[5]),
        }
        for row in rows
    ]
    # API returns newest first.
    candles_chrono = sorted(candles, key=lambda row: row["timestamp"])
    by_high = max(candles_chrono, key=lambda row: row["high"])
    by_volume = max(candles_chrono, key=lambda row: row["volume_usd"])
    first = candles_chrono[0]
    latest = candles_chrono[-1]
    total_volume = sum(row["volume_usd"] for row in candles_chrono)
    return {
        "count": len(candles_chrono),
        "first": first,
        "latest": latest,
        "peak_high": by_high,
        "peak_high_fdv_estimate": by_high["high"] * SUPPLY,
        "peak_volume": by_volume,
        "total_volume_usd": total_volume,
    }


def main() -> int:
    pool = gecko_pool()
    time.sleep(1)
    daily = summarize_ohlcv(gecko_ohlcv("day", 1, 1000))
    time.sleep(1)
    hourly = summarize_ohlcv(gecko_ohlcv("hour", 1, 1000))
    time.sleep(1)
    dex = dexscreener_pair()
    result = {
        "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "pool": POOL,
        "token": TOKEN,
        "assumed_supply_for_fdv_estimates": SUPPLY,
        "geckoterminal_pool": pool.get("data", {}).get("attributes", {}),
        "geckoterminal_daily_ohlcv_summary": daily,
        "geckoterminal_hourly_ohlcv_summary": hourly,
        "dexscreener_pair": dex.get("pair", {}),
        "source_urls": {
            "geckoterminal_pool_api": f"https://api.geckoterminal.com/api/v2/networks/{NETWORK}/pools/{POOL}",
            "geckoterminal_ohlcv_api": f"https://api.geckoterminal.com/api/v2/networks/{NETWORK}/pools/{POOL}/ohlcv/day",
            "dexscreener_pair_api": f"https://api.dexscreener.com/latest/dex/pairs/{NETWORK}/{POOL}",
        },
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
