# Matsui Wallet-List Capture

Purpose: record the manually verified contents of the original Ken Matsui / neu X post that listed SANAET wallet categories.

## Source

- URL: `https://x.com/neu_ken_matsui/status/2028767839210053633`
- Account: `Ken Matsui` / `@neu_ken_matsui`
- Post time shown in capture: 2026-03-03 18:42
- Manual capture time shown in filename supplied to the working investigation: 2026-06-05 14:08:47 JST
- Evidence type: manually captured PDF / copied text from live X page.

## Key Verified Text

The post says, in substance:

- Matsui denied that operator-managed wallets had sold SANAET.
- He then listed wallet categories controlled or disclosed by the project side.
- Category `①` is the distributor wallet.
- Category `②` is wallets moved from the distributor, described as derived wallets for reasons such as hacking countermeasures.
- Category `③` is external contributor wallets; the post says these contributors were promised six-part distributions and that no sale restrictions were imposed on each allocation.

## Key Addresses Verified In The Post

| Category | Address | Why it matters |
| --- | --- | --- |
| `①ディストリビューターウォレット` | `75TpF4mDTC888MJC5Y7GFriibSQvGKePAhLrnZP9mwPx` | Main distributor wallet. Later returned reserves and sent `913,363,646.61898` SANAET to the incinerator-owned token account. |
| `②ディストリビューターウォレットから移動させた派生ウォレット` | `7WFJ9jvNbejgzrsK2BKpaBAy6XDFCXKNmeFRgLKqATNw` | Listed as a derived wallet. On-chain review shows it was also the launch operations wallet that received `100M` SANAET, received about `800 SOL`, created/locked Raydium liquidity, burned the RFK, and had creator fees disabled. |
| `②ディストリビューターウォレットから移動させた派生ウォレット` | `Eu3ZE6Q7dsV1xDSAV67tTFoBYXgYGaaTNdvFjEE1kjyS` | Later returned `200M` SANAET to the distributor on 2026-05-21. |
| `②ディストリビューターウォレットから移動させた派生ウォレット` | `BzCDkgjrvmpMciSkrCsnQkRJBUmPcip27174ifPXtmWe` | Later returned `50M` SANAET to the distributor on 2026-05-21. |

## Why This Changes The Evidence Posture

Before this capture, the claim that `7WFJ...` appeared in a team-published derived-wallet list rested on secondary sources such as Note and Togetter.

After this capture, the packet can say:

> The original Matsui X post was manually verified and it lists `7WFJ...` under category `②`, the derived wallets moved from the distributor.

That does not prove who personally controlled `7WFJ...`, but it does mean the project-side public disclosure itself placed `7WFJ...` in the derived-wallet category.

## Important Interpretation

The post's denial was narrowly framed around whether operator-managed wallets had sold SANAET.

The current on-chain review supports a more specific correction:

- `7WFJ...` does not look like a simple sell/cash-out wallet.
- It looks like the launch operations wallet:
  - received `100M` SANAET;
  - received about `800 SOL`;
  - created the Raydium CPMM pool;
  - locked the LP;
  - burned the RFK;
  - had CPMM creator fees disabled.

This means the better question is not simply whether `7WFJ...` sold tokens. It is:

> Did the later compensation/verification process explain that a project-disclosed derived wallet was also the wallet that funded, created, and locked the SANAET Raydium market?

