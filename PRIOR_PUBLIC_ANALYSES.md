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
