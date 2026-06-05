# Evidence Table

## Key Addresses

| Label | Address | Evidence / role |
| --- | --- | --- |
| SANAET mint | `2ieDnfWLzrat7zGFz4qFh5FMg75WkQrvmWaAHeSZoxHZ` | SPL token mint. |
| Creator / authority wallet | `XkW4p5pnoLm2BYwMW4NHcXPPaZUbttb1QSggwJreLVy` | Created/minted token, then renounced mint/freeze authority. |
| Distributor | `75TpF4mDTC888MJC5Y7GFriibSQvGKePAhLrnZP9mwPx` | Received full token supply and later controlled the large May 27 incinerator transfer. |
| Launch operations wallet | `7WFJ9jvNbejgzrsK2BKpaBAy6XDFCXKNmeFRgLKqATNw` | Received `100M` SANAET, received about `800 SOL`, created and locked Raydium liquidity, burned RFK. |
| Funding route wallet | `CNwDF3pM1h4VuwytyjojGGefu1gKBkPT2m23wgWv8R3x` | Intermediate wallet that funded `7WFJ...`. |
| Bybit-labeled upstream wallet | `iGdFcQoyR2MwbXMHQskhmNsqddZ6rinsipHc4TNSdwu` | Public Solscan label: `Bybit Wallet 10`. This does not identify the customer. |
| Raydium pool | `CuxLbyaZAC6X89me2unfuKRpy1H775rpVCE3i5L9Ztbi` | SANAET/SOL Raydium CPMM pool. |
| Raydium LP mint | `7jXYM1YbzSu3wLV4jA8pH9XEG9KYQwdHwWBrL3ppaM1o` | LP token for SANAET/SOL pool. |
| Raydium lock authority | `3f7GcQFG397GAaEnv51zR6tsTVihYRydnydDD1cXekxH` | Public label: `Raydium: Lock CPMM LP Authority`. |
| Incinerator owner | `1nc1nerator11111111111111111111111111111111` | Owner of token account receiving `913,363,646.61898` SANAET. |

## Timeline

| Date/time UTC | Event | Evidence posture |
| --- | --- | --- |
| 2026-02-22 07:28 | NEAR Intents-linked funding sent `0.6876 SOL` to relay wallet used for genesis funding. | Confirmed on-chain. |
| 2026-02-23 04:37 | SANAET mint created, `1B` tokens minted, supply sent to distributor, mint/freeze authority renounced. | Confirmed on-chain. |
| 2026-02-24 11:20 | `7WFJ...` received `100,000,000` SANAET from distributor. | Confirmed on-chain. |
| 2026-02-25 07:24-08:01 | Bybit-labeled `iGdFc...` funded `CNw...`, which funded `7WFJ...` with about `800 SOL`. | Confirmed on-chain plus public Solscan label. |
| 2026-02-25 09:00 | `7WFJ...` supplied `80M` SANAET and `640 wSOL` to Raydium CPMM pool. | Confirmed on-chain. |
| 2026-02-26 08:11-08:14 | `7WFJ...` added more liquidity and locked the full LP balance through Raydium lock authority. | Confirmed on-chain. |
| 2026-02-26 08:26 | `7WFJ...` burned the Raydium Fee Key NFT. | Confirmed via transaction parsing and metadata. |
| 2026-03-03/04 | Public reporting: Takaichi denied involvement; NoBorder announced compensation/verification steps. | Public reporting. |
| 2026-04-03 | Reported compensation price of `$0.01331` per SANAET. | Public reporting; candle-based VWAP check is close. |
| 2026-05-21 | Two reserve wallets returned `250M` SANAET to distributor through Squads-executed transactions. | Confirmed on-chain. |
| 2026-05-27 | Distributor transferred `913,363,646.61898` SANAET to an incinerator-owned token account. | Confirmed on-chain; not an SPL burn. |

## Technical Findings

| Claim | Evidence | Caveat |
| --- | --- | --- |
| The pool was seeded with serious launch liquidity. | `7WFJ...` supplied `80M` SANAET and `640 wSOL`, then added more liquidity. | Does not identify who controlled `7WFJ...`. |
| The LP was locked. | LP tokens transferred to public Raydium Lock CPMM LP Authority; Raydium metadata reported `burnPercent: 100`. | "Permanent" language should follow Raydium docs/source carefully. |
| The RFK fee key was burned. | Helius/Raydium metadata reported RFK supply `0` after burn transaction. | Avoid claiming no conceivable future value path exists. |
| CPMM creator fees were disabled. | Pool-state decode returned `enable_creator_fee: false` and `creator_fees_token_0/1: 0`. | Refresh before publication. |
| The May 27 action was not a protocol burn. | Parsed instruction was transfer to an incinerator-owned token account; mint supply did not decrease. | It is still burn-like because the owner address is intended to be inaccessible. |
| The compensation price was plausible. | Minute-OHLCV estimates were `$0.0132309` to `$0.0132544` vs reported `$0.01331`. | Exact VWAP requires trade-level data. |

## Prior Public Flagging

| Item | Evidence | Caveat |
| --- | --- | --- |
| `7WFJ...` was publicly flagged before this packet. | March 2026 public commentary and community analysis identified `7WFJ...` as receiving `100M` SANAET and appearing in SANAET-related wallet lists. | Some early analyses appear to have misclassified Raydium liquidity-add transactions as cash-out sales. |
| The external-wallet cluster was partly public before this packet. | X posts reportedly discussed `5by5...`, `7bPF...`, `43tmb...`, and `AQm8...` in late February/March 2026, including some screenshots and Solscan links. See `PRIOR_PUBLIC_ANALYSES.md`. | This packet should be framed as synthesis/correction plus added `BUC9...`/Binance-endpoint tracing, not as first discovery of those wallets. |
| Ken Matsui / neu published operator wallet categories. | Manual capture of the original March 3 X post shows `75Tp...` under distributor wallet and `7WFJ...` under derived wallets moved from the distributor. | Preserve the PDF/screenshot because X availability can change. |
