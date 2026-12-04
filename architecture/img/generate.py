#!/usr/bin/env python3
"""Vẽ sơ đồ nền tảng thành file SVG thuần (bản sáng và bản tối).

Run: python3 architecture/img/generate.py
Output: architecture/img/platform-light.svg and platform-dark.svg

Same style rules as the author's blog and the matching-engine README diagrams:
editorial, thin lines, sentence-case labels, one accent colour (the project that
is next), plain polygon arrowheads, no gradients, pills or emoji.
"""
import math
import pathlib

HERE = pathlib.Path(__file__).parent
THEMES = {
    "light": dict(text="#262421", body="#55524B", muted="#6B665F", border="#EAE6DF",
                  alt="#FAFAF8", red="#B3402F", tint="#F6E4DF"),
    "dark": dict(text="#EFECE5", body="#D2CCC0", muted="#A39A8C", border="#37312A",
                 alt="#1E1A14", red="#E2685A", tint="#362520"),
}
FONT = "'Noto Sans', -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
W, H = 900, 366


def build(theme):
    c = THEMES[theme]
    out = []

    def text(x, y, s, size=14, weight=400, color="body", anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
                   f'fill="{c[color]}" text-anchor="{anchor}">{s}</text>')

    def box(x, y, w, h, fill="alt", stroke="muted", sw=1.2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{c[fill]}" '
                   f'stroke="{c[stroke]}" stroke-width="{sw}"{d}/>')

    def arrow(pts, color="muted", sw=1.5):
        """Polyline with a plain triangle head on the last segment."""
        col = c[color]
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        a = math.atan2(y2 - y1, x2 - x1)
        ex, ey = x2 - 7 * math.cos(a), y2 - 7 * math.sin(a)
        d = "M " + " L ".join(f"{x} {y}" for x, y in pts[:-1]) + f" L {ex:.1f} {ey:.1f}"
        p1 = (x2 - 9 * math.cos(a - 0.45), y2 - 9 * math.sin(a - 0.45))
        p2 = (x2 - 9 * math.cos(a + 0.45), y2 - 9 * math.sin(a + 0.45))
        out.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        out.append(f'<polygon points="{x2},{y2} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{col}"/>')

    # Boxes: key -> (name lines, sub, x, y, width, state)
    BH = 76
    nodes = {
        "P1": (["Matching Engine"], "Go · đã xong", 20, 170, 150, "done"),
        "P2": (["Market Data"], "Go · tiếp theo", 215, 60, 150, "next"),
        "P4": (["Backtesting"], "Python · chưa làm", 215, 278, 150, "todo"),
        "P3": (["Paper Trading"], "Go · chưa làm", 395, 170, 150, "todo"),
        "P5": (["FIX Gateway"], "Go · chưa làm", 580, 170, 120, "todo"),
        "P6": (["Risk và", "Observability"], "Go · chưa làm", 730, 170, 150, "todo"),
    }
    for key, (names, sub, x, y, w, state) in nodes.items():
        if state == "next":
            box(x, y, w, BH, fill="tint", stroke="red", sw=1.8)
        elif state == "done":
            box(x, y, w, BH, fill="alt", stroke="muted", sw=1.8)
        else:
            box(x, y, w, BH, fill="alt", stroke="muted", sw=1.2, dash="5 4")
        text(x + 12, y + 19, key, 12, 700, "red" if state == "next" else "muted")
        for i, n in enumerate(names):
            text(x + 12, y + 36 + i * 16, n, 14, 700, "text")
        text(x + 12, y + 68, sub, 12, 400, "muted")

    # Edges (from the roadmap): P1->P2 contract, P1->P3, P2->P3, P1->P4, P2->P4, P3->P5, P3->P6, P5->P6
    arrow([(95, 170), (95, 96), (215, 96)])                      # P1 -> P2
    arrow([(170, 206), (395, 206)])                              # P1 -> P3
    arrow([(365, 96), (470, 96), (470, 170)])                    # P2 -> P3
    arrow([(95, 246), (95, 314), (215, 314)])                    # P1 -> P4
    arrow([(290, 136), (290, 278)])                              # P2 -> P4
    arrow([(545, 206), (580, 206)])                              # P3 -> P5
    arrow([(470, 246), (470, 280), (805, 280), (805, 246)])      # P3 -> P6
    arrow([(700, 206), (730, 206)])                              # P5 -> P6

    # Edge notes
    text(102, 86, "hợp đồng sự kiện", 12, 400, "muted")
    text(300, 199, "lệnh, giao dịch", 12, 400, "muted")
    text(300, 262, "lịch sử để phát lại", 12, 400, "muted")
    text(482, 274, "giới hạn rủi ro cần luồng lệnh", 12, 400, "muted")

    # Legend
    text(20, 24, "Thứ tự xây theo mũi tên. Viền liền: đã xong. Màu đỏ: tiếp theo. Viền đứt: chưa làm.", 13, 400, "muted")

    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="Sáu project và mỗi project phụ thuộc vào gì. Matching Engine đã xong và cấp dữ liệu cho Market Data, Paper Trading và Backtesting. Market Data là bước tiếp theo. Paper Trading cấp dữ liệu cho FIX Gateway và Risk và Observability." '
            f'font-family="{FONT}">\n' + "\n".join(out) + "\n</svg>\n")


if __name__ == "__main__":
    for theme in THEMES:
        (HERE / f"platform-{theme}.svg").write_text(build(theme))
        print("wrote", f"platform-{theme}.svg")
