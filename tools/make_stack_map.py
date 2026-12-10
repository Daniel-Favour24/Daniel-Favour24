#!/usr/bin/env python3
"""Generate assets/stack-map.svg from the GROUPS table below.

Edit GROUPS, then run:  python3 tools/make_stack_map.py
Chip marker:  filled dot = used regularly,  hollow dot = learning / growing.
"""
from html import escape
from pathlib import Path

# (title, accent colour, [(name, level)])   level: "use" | "learn"
GROUPS = [
    ("Platform & Cloud", "#58a6ff", [
        ("Kubernetes", "use"), ("Talos Linux", "use"), ("Cilium / eBPF", "use"),
        ("Helm", "use"), ("Terraform / OpenTofu", "use"), ("Proxmox", "use"),
        ("Docker", "use"), ("Docker Compose", "use"), ("Open Telekom Cloud (S3)", "learn"),
    ]),
    ("Observability", "#f0883e", [
        ("Prometheus", "use"), ("Grafana", "use"), ("Loki", "use"),
        ("Alertmanager", "use"), ("OpenNMS", "use"), ("Anomaly detection (ML)", "learn"),
    ]),
    ("CI/CD & Security", "#3fb950", [
        ("Jenkins", "use"), ("GitLab", "use"), ("Git", "use"),
        ("Dependency scans", "use"), ("Supply-chain gates", "use"),
        ("TLS / certificates", "use"), ("Network policies", "use"), ("VLANs & firewalls", "use"),
    ]),
    ("Backend & Automation", "#d2a8ff", [
        ("Python", "use"), ("FastAPI", "use"), ("Bash", "use"),
        ("PowerShell", "use"), ("YAML", "use"), ("AI agents", "use"), ("MCP", "learn"),
    ]),
    ("Frontend", "#ff7b72", [
        ("TypeScript", "use"), ("React", "use"), ("Tailwind CSS", "use"),
        ("shadcn/ui", "use"), ("Vite", "use"), ("Framer Motion", "learn"),
    ]),
    ("Data, Docs & Decisions", "#39c5cf", [
        ("SQL", "use"), ("Prisma", "use"), ("ADRs", "use"),
        ("LaTeX", "use"), ("Markdown", "use"), ("Mermaid", "use"),
    ]),
    ("Systems & IT-Ops", "#8b949e", [
        ("Linux (Debian, CentOS)", "use"), ("Windows", "use"), ("Active Directory", "use"),
        ("Citrix XenServer", "use"), ("ServiceNow", "use"),
    ]),
]

W = 820
PAD = 20
GAP = 16
COL_W = (W - 2 * PAD - GAP) // 2          # two columns
CHAR_W = 7.9                              # approx. width of one char at 13px monospace
CHIP_H = 26
CHIP_GAP = 8
HEAD_H = 40
FONT = '"SFMono-Regular", Menlo, Consolas, "Liberation Mono", monospace'


def chip_width(name: str) -> int:
    return int(len(name) * CHAR_W + 38)


def layout(items, width):
    """Flow chips into rows inside `width`; return positions and used height."""
    x = y = 0
    out = []
    for name, level in items:
        cw = chip_width(name)
        if x and x + cw > width:
            x, y = 0, y + CHIP_H + CHIP_GAP
        out.append((name, level, x, y, cw))
        x += cw + CHIP_GAP
    return out, y + CHIP_H


def card(title, accent, items, x0, y0, width):
    placed, used = layout(items, width - 32)
    h = HEAD_H + used + 18
    s = [f'<rect x="{x0}" y="{y0}" width="{width}" height="{h}" rx="10" fill="#161b22" stroke="#30363d"/>',
         f'<rect x="{x0}" y="{y0 + 10}" width="4" height="22" rx="2" fill="{accent}"/>',
         f'<text x="{x0 + 18}" y="{y0 + 26}" fill="#e6edf3" font-size="15" font-weight="600" font-family="system-ui,sans-serif">{escape(title)}</text>']
    for name, level, cx, cy, cw in placed:
        ax, ay = x0 + 16 + cx, y0 + HEAD_H + cy
        s.append(f'<rect x="{ax}" y="{ay}" width="{cw}" height="{CHIP_H}" rx="13" fill="#0d1117" stroke="{accent}" stroke-opacity="0.55"/>')
        if level == "use":
            s.append(f'<circle cx="{ax + 14}" cy="{ay + CHIP_H / 2}" r="4" fill="{accent}"/>')
        else:
            s.append(f'<circle cx="{ax + 14}" cy="{ay + CHIP_H / 2}" r="3.5" fill="none" stroke="{accent}" stroke-width="1.5"/>')
        s.append(f'<text x="{ax + 26}" y="{ay + 17.5}" fill="#c9d1d9" font-size="13" font-family=\'{FONT}\'>{escape(name)}</text>')
    return "\n".join(s), h


def main():
    parts, heights = [], []
    # two-column masonry: place each card in the currently shorter column
    col_y = [PAD + 44, PAD + 44]
    for title, accent, items in GROUPS:
        c = 0 if col_y[0] <= col_y[1] else 1
        x0 = PAD + c * (COL_W + GAP)
        svg, h = card(title, accent, items, x0, col_y[c], COL_W)
        parts.append(svg)
        col_y[c] += h + GAP
    total_h = max(col_y) + 30

    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {total_h}" width="{W}" height="{total_h}" '
            f'role="img" aria-label="Technology map">'
            f'<rect x="1" y="1" width="{W - 2}" height="{total_h - 2}" rx="14" fill="#0d1117" stroke="#30363d"/>'
            f'<text x="{PAD}" y="{PAD + 22}" fill="#e6edf3" font-size="18" font-weight="700" font-family="system-ui,sans-serif">Stack map</text>'
            f'<circle cx="{W - 250}" cy="{PAD + 17}" r="4" fill="#8b949e"/>'
            f'<text x="{W - 240}" y="{PAD + 22}" fill="#8b949e" font-size="12" font-family="system-ui,sans-serif">used regularly</text>'
            f'<circle cx="{W - 120}" cy="{PAD + 17}" r="3.5" fill="none" stroke="#8b949e" stroke-width="1.5"/>'
            f'<text x="{W - 110}" y="{PAD + 22}" fill="#8b949e" font-size="12" font-family="system-ui,sans-serif">learning</text>')
    out = head + "\n" + "\n".join(parts) + "\n</svg>\n"
    target = Path(__file__).resolve().parent.parent / "assets" / "stack-map.svg"
    target.write_text(out, encoding="utf-8")
    print(f"wrote {target} ({W}x{total_h})")


if __name__ == "__main__":
    main()
