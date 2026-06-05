#!/usr/bin/env python3
"""Generate static SVG visuals for the SANAET public records packet.

The visuals are intentionally simple and source-controlled. They are meant for
GitHub rendering and journalist review, not for hidden interactive analysis.
"""

from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

BG = "#ffffff"
INK = "#1f2933"
MUTED = "#52616b"
GRID = "#d9e2ec"
BLUE = "#1f77b4"
TEAL = "#2a9d8f"
ORANGE = "#f4a261"
RED = "#d1495b"
GREEN = "#3a7d44"
PURPLE = "#6d597a"
YELLOW = "#f2cc8f"
GRAY = "#eef2f6"


def wrap(text, width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        candidate = f"{current} {word}".strip()
        if len(candidate) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(x, y, text, size=16, color=INK, weight="400", width=None, line_gap=20):
    lines = text.split("\n")
    if width:
        expanded = []
        for line in lines:
            expanded.extend(wrap(line, width) or [""])
        lines = expanded
    out = []
    for i, line in enumerate(lines):
        out.append(
            f'<text x="{x}" y="{y + i * line_gap}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{escape(line)}</text>'
        )
    return "\n".join(out)


def card(x, y, w, h, title, body, fill=BG, stroke=GRID, title_color=INK):
    return "\n".join([
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" />',
        text_block(x + 16, y + 28, title, size=15, weight="700", color=title_color, width=28),
        text_block(x + 16, y + 58, body, size=13, color=MUTED, width=34, line_gap=17),
    ])


def arrow(x1, y1, x2, y2, color=INK, label=None):
    midx = (x1 + x2) / 2
    midy = (y1 + y2) / 2
    line = (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
        f'stroke-width="3" marker-end="url(#arrow)" />'
    )
    if label:
        line += "\n" + text_block(midx - 44, midy - 8, label, size=12, color=color, weight="700")
    return line


def svg(width, height, title, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="{INK}" />
  </marker>
  <style>
    text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif; }}
  </style>
</defs>
<rect width="{width}" height="{height}" fill="{BG}" />
{text_block(32, 44, title, size=24, weight="800")}
{body}
</svg>
'''


def launch_funding_flow():
    body = []
    body.append(text_block(32, 76, "Confirmed on-chain path for launch liquidity. Exchange labels do not identify the customer.", size=14, color=MUTED))
    nodes = [
        (40, 130, 190, 110, "Bybit-labeled wallet", "iGdFc...\nPublic Solscan label:\nBybit Wallet 10", BLUE),
        (285, 130, 190, 110, "Routing wallet", "CNw...\nReceived about 801 SOL\nSent about 800 SOL", TEAL),
        (530, 130, 210, 110, "Launch operations", "7WFJ...\nReceived 100M SANAET\nReceived about 800 SOL", ORANGE),
        (795, 130, 210, 110, "Raydium CPMM pool", "80M SANAET + 640 wSOL\nLP minted, then locked", GREEN),
    ]
    for x, y, w, h, t, b, c in nodes:
        body.append(card(x, y, w, h, t, b, fill="#f8fafc", stroke=c, title_color=c))
    body.extend([
        arrow(230, 185, 285, 185, BLUE, "SOL"),
        arrow(475, 185, 530, 185, TEAL, "SOL"),
        arrow(740, 185, 795, 185, ORANGE, "liquidity"),
        card(530, 300, 210, 110, "LP lock", "LP tokens transferred to Raydium Lock CPMM authority.", fill="#f8fafc", stroke=GREEN, title_color=GREEN),
        card(795, 300, 210, 110, "RFK + fees", "Raydium Fee Key burned. CPMM creator fees decoded as disabled.", fill="#f8fafc", stroke=PURPLE, title_color=PURPLE),
        arrow(635, 240, 635, 300, GREEN, "LP"),
        arrow(740, 355, 795, 355, PURPLE, "fee key"),
    ])
    return svg(1060, 460, "SANAET Launch Funding And Liquidity Flow", "\n".join(body))


def external_kol_flow():
    body = []
    body.append(text_block(32, 76, "Category ③ external wallets: some sold/routed, two huni-identified wallets had no SANAET sale found in this screen.", size=14, color=MUTED, width=120))
    body.extend([
        card(50, 125, 190, 92, "5by5...", "Received 250k SANAET.\nConfirmed sales.", fill="#fff7ed", stroke=ORANGE, title_color=ORANGE),
        card(310, 125, 190, 92, "7bPF...", "Sent gas + 44,869 SANAET.\nReceived USDC + leftover SANAET.", fill="#fff7ed", stroke=ORANGE, title_color=ORANGE),
        card(570, 125, 190, 92, "43tmb...", "Received 21.887 SOL after 5by5 sales.", fill="#fff7ed", stroke=ORANGE, title_color=ORANGE),
        arrow(240, 170, 310, 170, ORANGE, "coord"),
        arrow(500, 170, 570, 170, ORANGE, "proceeds"),
        card(50, 280, 190, 92, "AQm8...", "Received 1,666,667 SANAET.\nRouted sale-like chunks.", fill="#f0fdfa", stroke=TEAL, title_color=TEAL),
        card(310, 280, 190, 92, "BUC9...", "Received USDC/SANAET remnants.", fill="#f0fdfa", stroke=TEAL, title_color=TEAL),
        card(570, 280, 190, 92, "54UP... / relays", "Short-lived forwarding wallets.", fill="#f0fdfa", stroke=TEAL, title_color=TEAL),
        card(830, 280, 190, 92, "5tzFki...", "Public labels: Binance Hot Wallet 2 / Binance 2.", fill="#f0fdfa", stroke=TEAL, title_color=TEAL),
        arrow(240, 325, 310, 325, TEAL, "USDC + SANAET"),
        arrow(500, 325, 570, 325, TEAL, "SOL"),
        arrow(760, 325, 830, 325, TEAL, "exchange endpoint"),
        card(50, 420, 190, 92, "3fh5...", "Received 583,333 SANAET.\nNo SANAET sale found in screen.", fill="#f8fafc", stroke=BLUE, title_color=BLUE),
        card(310, 420, 190, 92, "7Ce...", "Received 500,000 SANAET.\nNo SANAET sale found in screen.", fill="#f8fafc", stroke=BLUE, title_color=BLUE),
        card(570, 420, 190, 92, "AQMp...", "Received 833,333 SANAET.\nReturned allocation.", fill="#f8fafc", stroke=BLUE, title_color=BLUE),
        card(830, 420, 190, 92, "G5mZ...", "Received 833,333 SANAET.\nNo sale found in screen.", fill="#f8fafc", stroke=BLUE, title_color=BLUE),
    ])
    return svg(1060, 560, "External Contributor Wallet Flow", "\n".join(body))


def claim_status_matrix():
    rows = [
        ("Token existed/traded", "Supported", GREEN),
        ("Takaichi involvement", "Unresolved", YELLOW),
        ("No simple LP rug", "Supported against rug theory", GREEN),
        ("Operator-side dumping", "Not shown", YELLOW),
        ("External KOL sales/routing", "Supported", GREEN),
        ("BUC9 -> Binance endpoint", "Supported as endpoint", GREEN),
        ("May 27 protocol burn", "Contradicted", RED),
        ("Compensation execution", "Unverified", YELLOW),
        ("Illegality", "Unresolved/legal", YELLOW),
    ]
    body = [text_block(32, 76, "A compact map of what the packet can and cannot safely claim.", size=14, color=MUTED)]
    x0, y0 = 70, 115
    body.append(f'<rect x="{x0}" y="{y0}" width="920" height="360" rx="8" fill="#f8fafc" stroke="{GRID}" />')
    body.append(text_block(x0 + 24, y0 + 34, "Claim / question", size=15, weight="700"))
    body.append(text_block(x0 + 570, y0 + 34, "Current posture", size=15, weight="700"))
    y = y0 + 65
    for i, (claim, status, color) in enumerate(rows):
        if i:
            body.append(f'<line x1="{x0}" y1="{y - 22}" x2="{x0 + 920}" y2="{y - 22}" stroke="{GRID}" />')
        body.append(text_block(x0 + 24, y, claim, size=14))
        body.append(f'<rect x="{x0 + 565}" y="{y - 20}" width="290" height="28" rx="14" fill="{color}" opacity="0.14" stroke="{color}" />')
        body.append(text_block(x0 + 585, y, status, size=13, weight="700", color=color))
        y += 36
    return svg(1060, 520, "Claim Status Matrix", "\n".join(body))


def market_impact():
    metrics = [
        ("Launch-day volume", 1.495, "$1.495M", BLUE),
        ("Returned-history volume", 3.376, "$3.376M", TEAL),
        ("Peak FDV estimate", 27.8, "$27.8M", ORANGE),
        ("Current FDV fetched Jun 5", 1.79, "$1.79M", RED),
    ]
    max_value = max(v for _, v, _, _ in metrics)
    body = [text_block(32, 76, "Public API values from MARKET_IMPACT.md. FDV is estimated/comparable, not audited market cap.", size=14, color=MUTED, width=120)]
    x_label, x_bar, y = 70, 310, 135
    for label, value, display, color in metrics:
        bar_w = int((value / max_value) * 600)
        body.append(text_block(x_label, y + 20, label, size=14, weight="700"))
        body.append(f'<rect x="{x_bar}" y="{y}" width="600" height="28" rx="6" fill="{GRAY}" />')
        body.append(f'<rect x="{x_bar}" y="{y}" width="{bar_w}" height="28" rx="6" fill="{color}" />')
        body.append(text_block(x_bar + bar_w + 12, y + 20, display, size=14, weight="700", color=color))
        y += 70
    body.append(text_block(70, 435, "Peak-to-current FDV drawdown estimate: about -93.6% from returned GeckoTerminal high to Jun 5 fetch.", size=15, weight="700", color=RED, width=110))
    return svg(1060, 500, "SANAET Market Impact Snapshot", "\n".join(body))


def timeline():
    events = [
        ("Feb 22", "NEAR-linked genesis funding"),
        ("Feb 23", "Mint created; authorities renounced"),
        ("Feb 25", "Bybit-labeled route funds 7WFJ; Raydium pool created"),
        ("Feb 26", "LP locked; RFK burned"),
        ("Mar 3-4", "Public denial/response; external wallet controversy"),
        ("Apr 3", "Reported compensation price"),
        ("May 21", "250M reserves returned"),
        ("May 27", "913.36M incinerator transfer"),
    ]
    body = [text_block(32, 76, "A high-level timeline of verified chain events and public-reporting milestones.", size=14, color=MUTED)]
    x0, x1, y = 80, 980, 230
    body.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="3" />')
    gap = (x1 - x0) / (len(events) - 1)
    for i, (date, label) in enumerate(events):
        x = x0 + i * gap
        color = [BLUE, BLUE, ORANGE, GREEN, RED, TEAL, PURPLE, RED][i]
        body.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{color}" />')
        body.append(text_block(x - 36, y - 34, date, size=13, weight="800", color=color))
        body.append(text_block(x - 52, y + 38, label, size=12, color=MUTED, width=16, line_gap=15))
    return svg(1060, 420, "SANAET Timeline", "\n".join(body))


def one_page_brief():
    body = []
    body.append(text_block(32, 76, "What is supported, what is unresolved, and why the story matters.", size=14, color=MUTED))
    body.extend([
        card(45, 120, 300, 130, "Supported", "Organized launch infrastructure; Bybit-labeled funding path; Raydium liquidity; LP lock; RFK burn; disabled creator fees; external KOL sales/routing.", fill="#f0fdf4", stroke=GREEN, title_color=GREEN),
        card(380, 120, 300, 130, "Unresolved", "Who controlled 7WFJ, 7bPF, BUC9, and exchange deposit accounts; whether buyers were adequately informed; whether compensation was completed.", fill="#fffbeb", stroke=ORANGE, title_color=ORANGE),
        card(715, 120, 300, 130, "Not Proven", "Takaichi involvement; illegality; operator-side dumping; simple LP rug; Bybit/Binance customer identity.", fill="#fef2f2", stroke=RED, title_color=RED),
        card(45, 310, 455, 140, "Core Flow", "iGdFc/Bybit-labeled -> CNw -> 7WFJ -> Raydium LP lock + RFK burn. This is launch infrastructure, not a clean cash-out path.", fill="#f8fafc", stroke=BLUE, title_color=BLUE),
        card(560, 310, 455, 140, "External KOL Flow", "5by5 sold with 7bPF coordination. AQm8 routed allocation through BUC9 and toward Binance-labeled 5tzFki.", fill="#f8fafc", stroke=TEAL, title_color=TEAL),
        text_block(60, 515, "Best framing: public records raise disclosure and accountability questions. They do not prove fraud, criminality, Takaichi involvement, or a rug pull.", size=18, weight="800", color=INK, width=100, line_gap=24),
    ])
    return svg(1060, 620, "SANAET One-Page Visual Brief", "\n".join(body))


def main():
    ASSETS.mkdir(exist_ok=True)
    outputs = {
        "launch_funding_flow.svg": launch_funding_flow(),
        "external_kol_flow.svg": external_kol_flow(),
        "claim_status_matrix.svg": claim_status_matrix(),
        "market_impact.svg": market_impact(),
        "timeline.svg": timeline(),
        "one_page_brief.svg": one_page_brief(),
    }
    for name, content in outputs.items():
        (ASSETS / name).write_text(content, encoding="utf-8")
        print(f"wrote assets/{name}")


if __name__ == "__main__":
    main()
