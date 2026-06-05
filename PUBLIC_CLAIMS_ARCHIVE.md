# Public Claims Archive

Purpose: compare public statements/reporting about SANAET against the public on-chain and market records summarized in this packet.

This archive is not a full legal analysis. It is a fact-checking map: what was said publicly, what public records show, and what remains unresolved.

## Claim vs Record

| Date | Source | Public claim / reported position | Public-record comparison | Status |
| --- | --- | --- | --- | --- |
| 2026-03-03 | Japan Times / Nippon.com-Jiji | Prime Minister Takaichi denied knowledge, approval, or involvement with SANAET. | On-chain records cannot prove or disprove Takaichi's knowledge. They show that SANAET had already been minted, renounced, and made tradeable through Raydium infrastructure before the denial. | Unresolved as to knowledge; supported as to token existence/trading. |
| Current project site | Japan is Back / SANAET site | SANAET is described as a NoBorder DAO / Japan is Back-related token and Web3/democracy incentive mechanism. | On-chain records support that a real Solana token and Raydium market existed. The public pages reviewed did not identify the `7WFJ...` launch operations wallet or the Bybit-labeled funding route. | Broadly supported; operational disclosure incomplete. |
| Current disclaimer page | Japan is Back / SANAET site | The site says the token was not affiliated with or approved by Takaichi, was informational/entertainment-like, and was not securities solicitation or investment advice. | Chain data cannot verify approval/affiliation. Market APIs show real trading, launch-day volume around `$1.495M`, and an estimated peak FDV around `$27.8M`, making buyer-impact questions relevant even if the site disclaimed investment intent. | Partly supported; legal meaning unresolved. |
| 2026-03-04 | ITmedia | NoBorder official X reportedly announced name change, holder compensation, a verification committee, and a holder snapshot. | By this time, on-chain records show the Raydium LP had already been locked and the RFK burned. Known reserves were still in reserve wallets until 2026-05-21. No public committee report addressing these operational facts was found in this packet. | Supported as reported promise; execution/output unresolved. |
| 2026-03-03 | Ken Matsui / neu X post | Matsui denied that operator-managed wallets had sold SANAET and listed project-side wallet categories, including distributor wallet `75Tp...`, derived wallets moved from the distributor, and external contributor wallets with no sale restrictions. | Manual capture verifies `7WFJ...` was listed as a derived wallet. On-chain review shows `7WFJ...` was the launch operations wallet that funded, created, and locked the Raydium market. | Supported by manual capture. |
| 2026-03-21 | Ken Matsui / neu X post | Matsui said neu planned/proposed SANAET after legal consultation, communicated repeatedly with Takaichi's office, and said suspected selling wallets were external KOL wallets rather than operator-side wallets. He acknowledged those KOL allocations lacked lockups and that explanations were insufficient. | This is consistent with the March 3 separation between operator/derived wallets and external wallets. It makes category `③` external wallets a high-value follow-up for selling analysis. | Supported by manual capture; KOL-wallet trading analysis still unresolved. |
| 2026-03-05/06 | Tokyo Weekender / ITmedia | NoBorder would rename/cancel the project, compensate holders, and establish a verification process; Japanese regulatory questions were reported. | On-chain records show the pool continued to exist and trade after cancellation. The May 21 reserve returns and May 27 incinerator transfer happened later. | Supported as public reporting; regulatory status unresolved. |
| 2026-03-10 | Sponichi | NoBorder official X reportedly asked users not to buy SANAET after cancellation and said third-party circulation could not be forcibly stopped. | This aligns with public DEX mechanics: the Raydium pool could continue to exist/trade without central shutdown. | Supported. |
| 2026-04-03/04 | JinaCoin | Japan is Back reportedly announced first-stage compensation criteria: buyback at `$0.01331` per SANAET, based on VWAP from 2026-02-26 17:00 to 2026-03-02 21:00, with eligibility based on two snapshots. | The included `estimate_compensation_vwap.py` produced candle-based estimates of about `$0.0132309` to `$0.0132544`, close to the reported `$0.01331`. This supports the plausibility of the price, but not payment execution. | Supported as reported criteria; execution unresolved. |
| Raydium docs / source | Raydium LP locking and Fee Key mechanics | Raydium describes LP locking / Burn & Earn and Fee Key NFT-based fee harvesting for locked liquidity. | The SANAET LP was transferred to Raydium's lock authority; Raydium metadata reported `100%` locked/burned LP; the Fee Key supply was later reported as `0`; live pool-state decode showed creator fees disabled. | Strongly supported, with normal caveats about current-state refresh before publication. |

## Main Disclosure Gap

Public materials reviewed for this packet did not appear to explain:

- who controlled `7WFJ9jvNbejgzrsK2BKpaBAy6XDFCXKNmeFRgLKqATNw`;
- who funded the roughly `800 SOL` launch liquidity;
- why the launch funding passed through a public Solscan-labeled Bybit wallet and routing wallet;
- why the Raydium Fee Key was burned;
- that Raydium CPMM creator fees were disabled;
- why reserve wallets returned `250M` SANAET on 2026-05-21;
- why `913,363,646.61898` SANAET was sent to an incinerator-owned token account on 2026-05-27;
- whether the promised verification committee reviewed any of those facts.

## Reporting-Safe Formulation

Use:

> Public statements and reporting show compensation and verification were promised. Public records show organized launch infrastructure and later reserve/incinerator movements. This packet did not find a public verification report addressing those operational facts.

Avoid:

> The public statements were false.

That would require more complete primary-source and legal review.
