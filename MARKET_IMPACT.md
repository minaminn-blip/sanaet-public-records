# Market Impact Snapshot

Data source: public GeckoTerminal and DexScreener APIs queried by `scripts/fetch_market_impact.py`.

Fetch time for the figures below: 2026-06-05 03:02:36 UTC.

## Current Pool Snapshot

GeckoTerminal reported:

- Pool created: 2026-02-25 09:00:55 UTC.
- SANAET price: about `$0.0017856`.
- FDV: about `$1.785M`.
- Pool reserve/liquidity: about `$169.5K`.
- Locked liquidity percentage: `100.0`.
- 24h pool volume: about `$0.34`.
- 24h transactions: `1` buy and `1` sell.

DexScreener cross-check reported:

- SANAET price: about `$0.001789`.
- FDV / market-cap field: about `$1.789M`.
- Liquidity: about `$171.1K`.
- Pool balances: about `47,809,422` SANAET and `1,247.6008` SOL.
- 24h volume: about `$0.34`.
- 24h transactions: `1` buy and `1` sell.

## Historical OHLCV Summary

GeckoTerminal returned `100` daily candles from 2026-02-25 through 2026-06-04.

Key figures:

- Launch-day volume: about `$1.495M`.
- Returned-history daily volume: about `$3.376M`.
- First daily open: about `$0.0007264`.
- First daily high: about `$0.0278046`.
- First daily close: about `$0.0214484`.
- Latest daily close in the returned data: about `$0.0017856`.
- Estimated peak FDV using checked supply: about `$27.8M`.

Estimated drawdowns:

- From peak daily high to latest close: about `-93.6%`.
- From first daily close to latest close: about `-91.7%`.

## Why It Matters

These numbers show SANAET was economically meaningful enough for disclosure questions to matter. It was not merely a zero-liquidity symbolic token.

At the same time, these numbers do not prove fraud, retail losses, or illegal conduct.

Important caveats:

- FDV estimates use current checked supply multiplied by public price data.
- Pool OHLCV does not identify unique buyers or realized losses.
- DEX volume may include bots, routers, arbitrage, and repeated activity by the same wallets.
- Exact holder counts at compensation snapshot times require historical token-account data or an indexed provider.
