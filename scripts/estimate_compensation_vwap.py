#!/usr/bin/env python3
"""Estimate the SANAET compensation VWAP from GeckoTerminal minute OHLCV.

NoBorder/Japan is Back reportedly used a VWAP window of 2026-02-26 17:00 JST
through 2026-03-02 21:00 JST. Public GeckoTerminal OHLCV does not expose every
trade in this script, so this produces candle-based estimates:

- close VWAP: sum(close * volume_usd) / sum(volume_usd)
- typical-price VWAP: sum(((high + low + close) / 3) * volume_usd) / sum(volume_usd)

Those are approximations, not a substitute for trade-level VWAP.
"""

import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone


POOL = "CuxLbyaZAC6X89me2unfuKRpy1H775rpVCE3i5L9Ztbi"
NETWORK = "solana"
REPORTED_COMPENSATION_PRICE = 0.01331
WINDOW_START_UTC = int(datetime(2026, 2, 26, 8, 0, 0, tzinfo=timezone.utc).timestamp())
WINDOW_END_UTC = int(datetime(2026, 3, 2, 12, 0, 0, tzinfo=timezone.utc).timestamp())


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


def fetch_ohlcv(before_timestamp: int, limit: int = 1000):
    params = urllib.parse.urlencode(
        {
            "aggregate": 1,
            "before_timestamp": before_timestamp,
            "limit": limit,
            "currency": "usd",
            "token": "base",
        }
    )
    url = f"https://api.geckoterminal.com/api/v2/networks/{NETWORK}/pools/{POOL}/ohlcv/minute?{params}"
    payload = get_json(url)
    return payload["data"]["attributes"]["ohlcv_list"]


def collect_window():
    rows_by_ts = {}
    before = WINDOW_END_UTC + 60
    while True:
        rows = fetch_ohlcv(before)
        if not rows:
            break
        oldest = min(int(row[0]) for row in rows)
        for row in rows:
            ts = int(row[0])
            if WINDOW_START_UTC <= ts <= WINDOW_END_UTC:
                rows_by_ts[ts] = {
                    "timestamp": ts,
                    "open": float(row[1]),
                    "high": float(row[2]),
                    "low": float(row[3]),
                    "close": float(row[4]),
                    "volume_usd": float(row[5]),
                }
        if oldest <= WINDOW_START_UTC:
            break
        before = oldest
        time.sleep(1)
    return [rows_by_ts[ts] for ts in sorted(rows_by_ts)]


def weighted_average(candles, price_fn):
    volume = sum(row["volume_usd"] for row in candles)
    if volume == 0:
        return None
    return sum(price_fn(row) * row["volume_usd"] for row in candles) / volume


def main() -> int:
    candles = collect_window()
    nonzero = [row for row in candles if row["volume_usd"] > 0]
    close_vwap = weighted_average(nonzero, lambda row: row["close"])
    typical_vwap = weighted_average(
        nonzero,
        lambda row: (row["high"] + row["low"] + row["close"]) / 3,
    )
    result = {
        "fetched_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
        "pool": POOL,
        "window": {
            "reported_jst": "2026-02-26 17:00 JST through 2026-03-02 21:00 JST",
            "start_utc": iso(WINDOW_START_UTC),
            "end_utc": iso(WINDOW_END_UTC),
        },
        "reported_compensation_price_usd": REPORTED_COMPENSATION_PRICE,
        "minute_candles_returned": len(candles),
        "nonzero_volume_candles": len(nonzero),
        "first_candle": {**nonzero[0], "time": iso(nonzero[0]["timestamp"])} if nonzero else None,
        "last_candle": {**nonzero[-1], "time": iso(nonzero[-1]["timestamp"])} if nonzero else None,
        "total_volume_usd": sum(row["volume_usd"] for row in nonzero),
        "close_vwap_estimate_usd": close_vwap,
        "typical_price_vwap_estimate_usd": typical_vwap,
        "close_vwap_delta_from_reported": close_vwap - REPORTED_COMPENSATION_PRICE
        if close_vwap is not None
        else None,
        "typical_vwap_delta_from_reported": typical_vwap - REPORTED_COMPENSATION_PRICE
        if typical_vwap is not None
        else None,
        "method_caveat": "Candle-based approximation from minute OHLCV, not exact trade-level VWAP.",
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
