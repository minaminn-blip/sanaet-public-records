# External KOL Wallet Screen

Purpose: summarize the category `③外部のウォレット` wallets from Ken Matsui's March 3 wallet-list post and separate confirmed on-chain behavior from unresolved control/intent questions.

## Source Context

Matsui's March 3 post listed six external contributor wallets under category `③外部のウォレット`. The post said these external contributors had been promised six-part distributions and that no particular sale restriction had been imposed on each allocation.

Matsui's March 21 statement later said wallets accused of insider selling were external KOL wallets rather than operator-side wallets, and acknowledged that the distinction between operator-held tokens and external allocations had been insufficiently explained.

The `huni_crypto` statement identified two accused wallets, `3fh5...` and `7Ce...`, as wallets operated by overseas KOLs, not by the statement author personally.

## Bottom Line

The currently reviewed on-chain screen supports a narrow conclusion:

> Some publicly listed external contributor wallets did sell or route SANAET allocations. The clearest sale path is `5by5...`; the largest routed path is `AQm8...`. The two huni-identified wallets, `3fh5...` and `7Ce...`, received allocations but no SANAET sale by those owner addresses was found in this screen.

This does not prove who controlled the wallets. It also does not prove insider trading or operator-side dumping.

## Category `③` Wallet Table

| Wallet | Allocation / receipt found | Sale or routing found in screen | Status | Notes |
| --- | ---: | --- | --- | --- |
| `G5mZGbVYgkqgoa6K8kqdVuMaescmQYZUAB3H9HcFnwey` | `833,333 SANAET` from `75Tp...` on 2026-02-25 08:40:06 UTC | No SANAET sale or value event found in owner-address screen. | No sale found in screen | This is not proof the wallet never traded through another owner/path. |
| `5by5VsZVecJuZ28mEKaJ6r8fhMpJHgBQEVfX5UXhxLwQ` | `250,000 SANAET` from `75Tp...` on 2026-02-25 08:41:10 UTC | Sold multiple chunks shortly after allocation; also received extra SANAET/gas from `7bPF...` and returned USDC/leftover SANAET to `7bPF...`. | Confirmed sale / coordination lead | Cleanest external-wallet sale path found. |
| `3fh5ZHsXfWukY3pimVJhBhrfPmYKpt2PS7LhQKJu2CQn` | `583,333 SANAET` from `75Tp...` on 2026-02-25 08:43:27 UTC | No SANAET outflow found in the checked DFLOW event; raw transfer data showed USDC -> SOL routing, not SANAET sale by `3fh5...`. | No SANAET sale found in screen | One of the two wallets identified in the huni statement. Needs publication-grade raw tx appendix before making stronger claims. |
| `7CeAJRrQe6c86JFesiesnE9edwGwtepS99kdNDetj9tA` | `500,000 SANAET` from `75Tp...` on 2026-02-25 08:44:13 UTC | No SANAET outflow found in the checked DFLOW event; raw transfer data showed USDC -> SOL routing, not SANAET sale by `7Ce...`. | No SANAET sale found in screen | One of the two wallets identified in the huni statement. Needs publication-grade raw tx appendix before making stronger claims. |
| `AQm8A3xdYQsW6zQvMQCNQdZobEEkMADgdJTW7v92hAzK` | `1,666,667 SANAET` from `75Tp...` on 2026-02-25 08:45:34 UTC | Routed large chunks through sale-like Jupiter/Raydium paths; generated roughly `11,280 USDC`; forwarded USDC/SANAET remnants to `BUC9...`. | Confirmed routing / sale-like path | Strongest large-allocation routing path found. |
| `AQMpByPZtBAUBKLiEQLH6HZtuLqebJPXvunBHtAGFzAB` | `833,333 SANAET` from `75Tp...` on 2026-02-25 08:47:19 UTC | Returned `833,333 SANAET` to `75Tp...` on 2026-03-02 16:51:11 UTC. No sale found in owner-address screen. | Returned allocation | Clean return path in current screen. |

## `5by5...` Sale Path

`5by5...` is the clearest confirmed external-wallet sale path:

- 2026-02-25 08:41:10 UTC: received `250,000 SANAET` from distributor `75Tp...`.
- 2026-02-25 22:58:41 UTC: received `44,869.185967 SANAET` from unlisted wallet `7bPFysd...`.
- 2026-02-25 23:03:04 UTC: swapped `73,783.969457 SANAET` for `1,610.925241 USDC` through Jupiter.
- 2026-02-25 23:54:40 UTC: swapped `72,265.111774 SANAET`, receiving roughly `17.414746235 SOL`.
- 2026-02-26 08:13:19 UTC: swapped `37,205.026184 SANAET`, receiving roughly `4.478339809 SOL`.
- 2026-02-26 08:31-08:34 UTC: sent `1,610.926341 USDC` and `111,615.078552 SANAET` back to `7bPFysd...`.
- 2026-02-26 08:37:20 UTC: sent `21.887467452 SOL` to `43tmb...`.

Interpretation:

> `5by5...` should not be described as a detached external recipient acting entirely alone. The timing of gas/token support from `7bPF...`, followed by proceeds/leftover token returns, makes `7bPF...` a coordination lead.

## `3fh5...` And `7Ce...`

These two wallets are important because the huni statement specifically identified them as overseas-KOL wallets.

Current screen:

- `3fh5...` received `583,333 SANAET`.
- `7Ce...` received `500,000 SANAET`.
- Both were associated with small SOL receipts in DFLOW-routed events shortly after launch.
- Targeted raw transfer checks for those DFLOW events did not show SANAET outflows by `3fh5...` or `7Ce...`; they looked like USDC -> SOL routing, not SANAET selling by those wallet owners.

Publication-safe wording:

> The two huni-identified external KOL wallets received SANAET allocations, but this screen did not find SANAET sales by those owner addresses.

Avoid:

> The two huni wallets definitely never sold.

## `AQm8...` Routed Allocation

`AQm8...` received the largest category `③` allocation found in this screen:

- 2026-02-25 08:45:34 UTC: received `1,666,667 SANAET` from `75Tp...`.
- 2026-02-25 11:04:14 UTC: transferred `67,000 SANAET` to an intermediate wallet.
- 2026-03-02 to 2026-03-03: moved large chunks through sale-like routing paths.
- The path generated roughly `11,280 USDC` to `AQm8...`.
- `AQm8...` forwarded `11,280 USDC`, `249,916.75 SANAET`, and gas to `BUC9...`.
- Follow-on tracing found `BUC9...` sent value through short-lived wallets toward `5tzFki...`, which public labels identify as Binance Hot Wallet 2 / Binance 2.

Publication-safe wording:

> The `AQm8...` allocation did not simply sit. It was routed through sale-like paths and proceeds/remnants were forwarded through follow-on wallets, eventually reaching a Binance-labeled exchange endpoint.

Avoid:

> We know who owned the Binance account.

## Deeper Wallet Leads

These wallets should be treated as follow-up leads, not standalone identity attribution:

| Wallet | Why it matters | Current posture |
| --- | --- | --- |
| `7bPFysd6FcPLrAK9Z2PrhFxXtAZ8HsU5XZFZUhimDLE4` | Sent gas and extra SANAET to `5by5...`; received USDC and leftover SANAET back. | Coordination lead around listed external wallet `5by5...`. |
| `43tmb44H4X9Q9vNJyakSRvgkqpeJ62KykGn45KUEKWqw` | Received `21.887467452 SOL` from `5by5...` after sales. | Proceeds/consolidation lead. |
| `BUC9YgDWrMnvARgcKBXECTRjJCpniXBDGYwYdXFYSvMH` | Received `AQm8...` USDC/SANAET remnants. | AQm8 proceeds/remnant relay. |
| `54UPBsdUej2inHqnBf7tWEjrYLkN2kgbFt3RRFhTwyZB` | Received `11.45 SOL` from `BUC9...`; forwarded almost all to `5tzFki...`. | Short-lived relay toward exchange-labeled endpoint. |
| `5tzFkiKscXHK5ZXCGbXZxdw7gTjjD1mBwuoFbhUvuAi9` | Public labels identify it as Binance Hot Wallet 2 / Binance 2. | Exchange/KYC boundary; customer identity not public from chain data. |

## Current Reporting Value

This screen supports the current reframing:

> The strongest wallet question is not whether the launch wallet `7WFJ...` rugged liquidity. It appears to have built and locked liquidity infrastructure. The stronger question is whether unlocked external KOL allocations, their sale/routing behavior, and any follow-on proceeds paths were adequately disclosed and addressed in compensation/verification materials.

## Remaining Work

1. Produce a raw transaction appendix for `3fh5...` and `7Ce...` before publishing any strong profit/loss claim.
2. Archive the March 3 Matsui wallet-list post, March 21 Matsui statement, and huni statement as PDFs/screenshots.
3. Search for a public verification committee report or compensation execution proof addressing category `③` wallets.
4. Search X/archives for exact deeper-wallet strings: `7bPF...`, `43tmb...`, `BUC9...`, `54UP...`, and `5tzFki...`.
