# SANAET Public Records Packet

This repository summarizes public on-chain records, public market data, and public reporting related to the SANAET token.

The core finding is narrow:

> SANAET was not just a symbolic political meme coin. Public records show that it had organized launch infrastructure, real DEX liquidity, locked Raydium LP, a burned Raydium Fee Key, disabled Raydium CPMM creator fees, later reserve consolidation, and a large incinerator transfer. Public compensation and verification were promised, but this packet did not find a public verification report addressing those on-chain operational facts.

This packet does not allege fraud, criminality, official authorization, or a proven coverup. It is a source-backed set of facts and open questions.

## Files

- `BRIEF.md`: public-facing summary.
- `VISUAL_BRIEF.md`: one-page visual brief.
- `VISUAL_SUMMARY.md`: visual walkthrough of launch funding, KOL wallets, claims, market impact, and timeline.
- `VISUAL_SUMMARY.ja.md`: Japanese visual summary.
- `dashboard.html`: dependency-free local dashboard for the visual packet.
- `EVIDENCE_TABLE.md`: key records, transactions, sources, and caveats.
- `PUBLIC_CLAIMS_ARCHIVE.md`: public claims/reporting mapped against public records.
- `PRIOR_PUBLIC_ANALYSES.md`: earlier public wallet analyses, X prior art, and the corrected interpretation of `7WFJ...`.
- `MATSUI_WALLET_LIST_CAPTURE.md`: summary of the manually verified Matsui X wallet-list capture.
- `MATSUI_MAR21_STATEMENT.md`: summary of Matsui's later statement about neu's role and external KOL wallets.
- `HUNI_CRYPTO_STATEMENT.md`: summary of the referenced statement disputing insider-trading allegations and identifying two external KOL wallets.
- `EXTERNAL_KOL_WALLET_SCREEN.md`: compact category `③` external contributor wallet screen.
- `MARKET_IMPACT.md`: saved market-impact snapshot from public APIs.
- `OPEN_QUESTIONS.md`: questions for reporters, researchers, NoBorder, neu, Raydium, and regulators.
- `SOURCES.md`: public URLs and transaction references.
- `scripts/`: small standard-library scripts for reproducing public market/pool checks.

## Reproduction

The scripts use public APIs and require no API keys:

```bash
python3 scripts/decode_raydium_cpmm_pool.py
python3 scripts/fetch_market_impact.py
python3 scripts/estimate_compensation_vwap.py
python3 scripts/generate_visual_assets.py
```

Outputs are point-in-time and should be refreshed before publication.
