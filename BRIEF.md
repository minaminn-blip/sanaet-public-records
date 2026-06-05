# SANAET Public Brief

Date: 2026-06-05

## Summary

SANAET was publicly described as a NoBorder DAO / Japan is Back-related political meme or incentive token connected to the controversy around Prime Minister Sanae Takaichi's name and image.

Public on-chain records show a more organized launch than a casual meme coin:

- SANAET was launched on Solana with `1,000,000,000` tokens.
- Mint and freeze authority were renounced.
- A dedicated launch operations wallet, `7WFJ9jvNbejgzrsK2BKpaBAy6XDFCXKNmeFRgLKqATNw`, received `100,000,000` SANAET.
- A manually captured March 3 X post by Ken Matsui / neu lists `7WFJ...` under derived wallets moved from the distributor.
- That same wallet received about `800 SOL` through a route that included a public Solscan-labeled Bybit wallet and an intermediate wallet.
- `7WFJ...` created the Raydium SANAET/SOL market by supplying `80,000,000` SANAET and `640 wSOL`, then adding more liquidity.
- The resulting Raydium LP tokens were transferred to Raydium's CPMM LP-lock authority.
- The Raydium Fee Key NFT associated with the locked position was burned, and Helius/Raydium metadata later reported no live RFK supply for that fee key.
- A live decode of the Raydium CPMM pool showed `enable_creator_fee: false` and `creator_fees_token_0/1: 0`.
- Known reserve wallets later returned `250,000,000` SANAET to the distributor on 2026-05-21.
- On 2026-05-27, `913,363,646.61898` SANAET was sent to a token account owned by Solana's canonical incinerator address. This was burn-like in practical effect, but not an SPL burn instruction and did not reduce mint supply.

Public market APIs show the token had real market activity:

- Launch-day GeckoTerminal volume: about `$1.495M`.
- Returned-history GeckoTerminal volume: about `$3.376M`.
- Peak daily high in returned GeckoTerminal data: about `$0.0278046`.
- Estimated peak FDV using checked supply: about `$27.8M`.
- Current fetched FDV on 2026-06-05: about `$1.79M`.

Public reporting shows that compensation and a verification committee were promised after the controversy. A later reported buyback price of `$0.01331` appears directionally plausible against public minute-candle VWAP estimates. This packet did not find public evidence that compensation was completed or that a verification committee published findings addressing the on-chain operational facts.

## Prior Public Work

This packet does not claim first discovery of all relevant wallets. Japanese X users and on-chain analysts had already discussed `7WFJ...`, `5by5...`, `7bPF...`, `43tmb...`, and `AQm8...`.

The added value here is narrower:

- correcting `7WFJ...` from a suspected seller/cash-out wallet to launch liquidity infrastructure;
- documenting the anti-rug architecture around locked LP, burned RFK, and disabled creator fees;
- separating operator/derived wallets from unlocked external KOL allocations;
- summarizing the `3fh5...` / `7Ce...` no-sale-found screen;
- adding the `AQm8... -> BUC9... -> Binance-labeled 5tzFki...` follow-on path as an unresolved proceeds question.

## What This Does Not Prove

This packet does not prove:

- that Prime Minister Takaichi knew of or approved SANAET;
- that the operators committed fraud;
- that there was a rug pull;
- that there was a criminal coverup;
- who controlled the `7WFJ...` launch operations wallet;
- who the Bybit customer was, if the Bybit-labeled funding reflected a customer withdrawal.

## Best Framing

The defensible framing is:

> Public records raise unanswered disclosure and accountability questions about who funded and controlled SANAET's launch infrastructure, and whether the promised verification/compensation process addressed those facts.

The strongest open question is:

> Who controlled `7WFJ...`, the wallet that received both the `100M` SANAET allocation and about `800 SOL`, created and locked the Raydium pool, burned the Fee Key, and later returned unused SANAET?
