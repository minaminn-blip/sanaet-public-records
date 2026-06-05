# huni_crypto Statement

Purpose: record the X statement referenced by Ken Matsui's March 21 post regarding alleged insider trading / external KOL wallets.

## Source

- Account referenced: `@huni_crypto`
- Date shown in copied post: 2026-03-04 17:38
- Context: response to `@onchain_det` / "闇ポメラニアン" allegations about SANAET insider trading.
- Evidence type: manually copied text from X.

## Key Points In The Statement

The statement says, in substance:

- The author apologizes for concern caused.
- The author says they were not an internal project member, but only a limited external collaborator.
- Their role was introducing overseas KOLs and supporting those activities based on a request from a third-party intermediary.
- They say they had no direct transaction or contract relationship with project operators such as neu.
- They say they did not receive SANAET from the operator side and had no future plan to receive SANAET.
- They say they knew about the launch, but did not receive specific unpublished information such as exact listing time.
- They say their trades were based on public on-chain information and personal judgment.
- They identify two wallets that received gas-fee support:
  - `3fh5ZHsXfWukY3pimVJhBhrfPmYKpt2PS7LhQKJu2CQn`
  - `7CeAJRrQe6c86JFesiesnE9edwGwtepS99kdNDetj9tA`
- They say those wallets were managed/operated by overseas KOLs they introduced, not owned by them personally.
- They threatened legal action over privacy violations and alleged defamation.

## Relation To Matsui March 21 Statement

Matsui's March 21 post says that wallets accused of insider trading were external KOL wallets rather than operator-side wallets, and points to the `huni_crypto` statement.

The `huni_crypto` statement identifies two concrete wallets:

- `3fh5...`
- `7Ce...`

Both appear in the category `③外部のウォレット` list in Matsui's March 3 wallet-list post.

## Why This Matters

This materially reframes the "insider selling" lane:

- The main operator/derived wallet `7WFJ...` still looks like launch infrastructure, not a cash-out wallet.
- The external KOL wallets had no sale restrictions according to Matsui's March 3 post.
- The `huni_crypto` statement identifies two external KOL wallets that were publicly accused.

The next on-chain task was therefore:

> Analyze `3fh5...` and `7Ce...` for receipt, sale timing, profit/loss, and whether their trades occurred before/after public information was available.

The compact public result is now summarized in `EXTERNAL_KOL_WALLET_SCREEN.md`: both wallets received SANAET allocations, but the current screen did not find SANAET sales by those owner addresses. This should still be treated as a screen, not a final exhaustive proof that no sale ever occurred through another path.

## Publication-Safe Framing

Use:

> A wallet holder publicly disputed insider-trading allegations and said two accused wallets were operated by overseas KOLs, not by the operators. Those two wallets also appear in Matsui's external-contributor wallet category, where he said no sale restrictions had been imposed.

Avoid:

> huni_crypto admitted insider trading.

The statement denies that allegation.
