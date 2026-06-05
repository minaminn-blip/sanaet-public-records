# Prior Public Analyses And Wallet-List Claim

Purpose: record public analyses and media summaries that identified SANAET operator/derived wallets before this packet, and separate useful source leads from interpretations that this packet does not adopt.

## Why This Matters

The most useful lead from prior public commentary is not that `7WFJ...` was newly identified by this packet. It appears to have been present in public SANAET wallet discussions as early as 2026-03-03.

The stronger accountability question is:

> If `7WFJ...` appeared in a team-published or team-referenced derived-wallet list, did the later compensation/verification process explain that this same wallet received about `800 SOL`, created the Raydium pool, locked the LP, burned the Fee Key, and had CPMM creator fees disabled?

## Key Public Sources

| Source | Date | What it contributes | Caveat |
| --- | --- | --- | --- |
| Ken Matsui / neu X post, manually captured | 2026-03-03 | Denied sales from operator-managed wallets and published wallet categories including `①ディストリビューターウォレット`, `②ディストリビューターウォレットから移動させた派生ウォレット`, and `③外部のウォレット`. The captured list includes `75Tp...` and `7WFJ...`. | Manual capture of the live X page verifies the key wallet-list claim. Publication should preserve screenshot/PDF evidence because X availability can change. |
| gamefi.town timeline | 2026-03-14 | Reproduces the Matsui statement that operator-managed wallets did not sell and that wallet lists were published. It explicitly shows `75Tp...` as the distributor wallet and summarizes the categories. | It does not reproduce the full derived-wallet list in the visible text reviewed. |
| Note: `サナエトークンを追跡してみた` | 2026-03-03 | States that `7WFJ...` appeared at the end of the SANAET team's published `②派生ウォレット` list, and notes `CNw...` funded it with `800 SOL`. | The author appears to misinterpret Raydium liquidity-add transactions as market sells/cash-outs. This packet corrects that interpretation. |
| Qiita: `SANAE TOKEN（Solana）のオンチェーン分析` | 2026-03-03 | Lists `7WFJ...` among top holders at `18,696,989` SANAET after initial distribution/liquidity activity. | It classifies `7WFJ...` as a general holder in the visible table, not as the later-confirmed pool creator. |
| Togetter thread `2670406` | 2026-03-03 | Archives community analysis identifying distributor flows, including `7WFJ...` receiving `100,000,000` SANAET. | It is an archive of social posts and should be treated as secondary unless linked posts/screenshots are independently preserved. |

## X Prior Art: External Wallet Cluster

Follow-up X searches show that several external-wallet leads were already being discussed publicly in late February and March 2026. This packet should not claim first discovery of the `5by5...`, `7bPF...`, `43tmb...`, or `AQm8...` cluster.

| X source | Date | Wallet(s) mentioned | What it contributes | Caveat |
| --- | --- | --- | --- | --- |
| `@one_wan_inu` | 2026-02-28 | `5by5...`, `43tmb...` | Described a transfer chain from `5by5...` to `43tmb...` and further addresses, with Solscan transaction links. | Needs screenshot/URL archive. Treat as prior wallet tracing, not identity proof. |
| `@NNNS_GGGS_NNNS` | 2026-03-03 | `7bPFysd...`, `5by5...` | Discussed `7bPF...` in the context of `5by5...` activity and questioned identity/timing relative to official denials. | No media/transaction links reported in the Grok summary. Needs direct capture. |
| `@doramikan_ldoe` | 2026-03-04 | `7bPFysd...`, `43tmb...` | Posted screenshots and Solscan transaction links indicating sell proceeds/funds sent to `7bPF...` and `43tmb...`. | High-value prior-art item; archive screenshots and tx links before relying on it. |
| `@onchain_det` | 2026-03-11 | `AQm8...`, `5by5...` | Posted timing/activity references for external contributor wallets. | Grok summary reports no media/tx links. Needs direct capture and context. |
| `@9waCwAtgEx19897` | 2026-05-18 to 2026-06-02 | `7WFJ...` | Repeatedly discussed `7WFJ...` as a derived/distributor/ecosystem wallet and questioned trading/movement claims. Some posts included screenshots. | Useful as later public controversy context. Some interpretation may conflate liquidity creation with selling. |

No substantive exact-string hits were reported for `BUC9YgD...` or `54UPBsd...` in the targeted Grok/X search. That makes the `AQm8... -> BUC9... -> relay -> Binance-labeled 5tzFki...` path a stronger candidate for added contribution, pending direct archive/search confirmation.

## Novelty / Contribution After X Search

The current contribution is best framed as synthesis and correction, not first discovery of every wallet.

Already public or partially public:

- `7WFJ...` was discussed in March 2026 public analyses and later X posts.
- `5by5...`, `7bPF...`, `43tmb...`, and `AQm8...` had public X discussion.
- External contributor wallet selling/insider allegations were already part of Japanese X discourse.

Added or clarified by this packet:

- `7WFJ...` is better interpreted as launch liquidity infrastructure, not simply a seller wallet.
- The launch setup included LP locking, RFK burn, and disabled CPMM creator fees, which weaken a simple rug-pull theory.
- The two huni-identified wallets, `3fh5...` and `7Ce...`, received allocations, but this screen did not find SANAET sales by those owner addresses.
- `AQm8...` proceeds/remnants route through `BUC9...`, and follow-on value reaches a Binance-labeled `5tzFki...` endpoint.
- The overall public-interest question is disclosure and accountability, not a proven operator rug.

## Important Correction To Earlier Public Interpretation

Some early public analyses described `7WFJ...` transactions such as:

- `xQEJcMRC4gaevRHVi5SuzUUkvzYnEVXsr1KBvKKHiQnegsj2Kxcb9UZHk74ocPEVgmzUGbpkrhmMyEL4cMMAmZj`
- `2x7adktQLfCx8BRqzRBfp271v98zFuvZZisN5Y5JAgdExBNJ2F7DP1oaWuavxeRPxhSiWdzLpS4DYSx1RhsTPyg2`

as SANAET sales or cash-outs.

This packet's on-chain review interprets those transactions differently:

- They invoked Raydium CPMM liquidity functions.
- They supplied SANAET and wSOL into the Raydium pool.
- They minted LP tokens to `7WFJ...`.
- The full LP balance was later transferred to Raydium's CPMM LP-lock authority.
- The associated Raydium Fee Key was later burned.
- A live pool-state decode shows CPMM creator fees were not enabled.

So the better formulation is:

> Prior public analysts correctly flagged `7WFJ...` as a relevant operator/derived wallet, but some appear to have misclassified liquidity creation as selling. The corrected chain interpretation makes the wallet more important, not less: it was the launch operations wallet that made SANAET tradeable and then locked the resulting liquidity.

## Source-Confidence Update

Earlier public-web search looked for:

- the original X status ID `2028767839210053633`;
- exact phrase matches from the reported Matsui post;
- archive.org / archive.today / web.archive.org captures;
- `neu_ken_matsui` plus `7WFJ...`;
- exact wallet-pair matches for `75Tp...` and `7WFJ...`.

Earlier result:

- Primary source: not found in that automated search pass.
- Full derived-wallet list: not found in this pass.
- Secondary support: found in the Note article, gamefi.town timeline, and Togetter/community analysis.

Manual update:

- The original X post was later opened and captured manually.
- The capture verifies `75Tp...` under category `①`.
- The capture verifies `7WFJ...` under category `②`.
- The post also lists category `③` external contributor wallets and states those allocations had no sale restrictions.

Publication implication:

> Treat the Matsui wallet-list claim as primary-source verified if the manual PDF/screenshot capture is retained with the evidence packet.

## Publication-Safe Finding

Use:

> Public commentary from March 2026 already identified `7WFJ...` as appearing in SANAET-related wallet lists. Later on-chain review indicates this wallet was not merely a holder or seller: it was the wallet that funded, created, and locked the Raydium liquidity position.

Avoid:

> Earlier analysts proved the team rugged through `7WFJ...`.

That is not supported by the corrected Raydium transaction interpretation.
