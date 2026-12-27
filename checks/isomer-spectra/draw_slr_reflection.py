"""Draw both chains directly from the SLR geometry. Run draw_english.py to translate."""
from cmath import exp, pi

from draw_slr_code import geometry
from draw_three_hexagons import SVG, INK, MUTED, BLUE, GREEN, RED


def panel(s, x, word, title):
    s.panel(x, 12, 506, 462)
    s.text(x+253, 51, title, 26, INK, "middle", "bold")
    s.text(x+238, 94, word[:2], 29, BLUE, "end", "bold")
    s.text(x+253, 94, "|", 29, RED, "middle", "bold")
    s.text(x+268, 94, word[2:], 29, GREEN, "start", "bold")
    raw, cores, edges, _ = geometry(word)
    # Rotate both drawings so that the straight segment is horizontal.
    rot = exp(-1j*pi/3)
    p = {i: z*rot for i, z in raw.items()}
    assert len({(round(z.real, 7), round(z.imag, 7)) for z in p.values()}) == 26
    assert len(cores) == 6 and len(edges) == 31
    assert all(set(A).isdisjoint(B) for i, A in enumerate(cores) for B in cores[i+2:])
    pairs = []
    for a, b in zip(cores, cores[1:]):
        common = sorted(set(a) & set(b))
        assert len(common) == 2 and tuple(common) in edges
        pairs.append(common)
    left, right = min(z.real for z in p.values()), max(z.real for z in p.values())
    top, bottom = max(z.imag for z in p.values()), min(z.imag for z in p.values())
    scale = min(438/(right-left), 308/(top-bottom))
    points = {i: (x+253+(z.real-(left+right)/2)*scale, 285+((top+bottom)/2-z.imag)*scale)
              for i, z in p.items()}
    for i, face in enumerate(cores):
        s.polygon([points[v] for v in face], "#e0eeff" if i < 3 else "#d9f3e8")
    for a, b in sorted(edges):
        s.line(points[a], points[b], MUTED, 2.8)
    for k, (a, b) in enumerate(pairs):
        color = RED if k == 2 else BLUE if k < 2 else GREEN
        s.line(points[a], points[b], color, 8 if k == 2 else 4)
    for i, pt in points.items():
        if i in pairs[2]:
            s.circle(pt, 6, "white", RED, 3)
        else:
            s.circle(pt, 4, INK)
    for k, symbol in enumerate(word, 1):
        cx, cy = (sum(points[j][i] for j in cores[k])/6 for i in range(2))
        s.text(cx, cy+9, symbol, 27, BLUE if k <= 2 else GREEN, "middle", "bold")


def main():
    s = SVG(1056, 545, "Отражение хвоста цепочки LSLL",
            "После прямого гекса S хвост LL заменяется на RR. "
            "Отмеченный шов и все гексы слева от него сохранены.")
    panel(s, 12, "LSLL", "До отражения")
    panel(s, 538, "LSRR", "После отражения")
    for x, color, label in [(70, BLUE, "Сохранённая часть"), (455, RED, "Шов отражения"),
                            (824, GREEN, "Хвост")]:
        s.line((x, 508), (x+38, 508), color, 7)
        s.text(x+54, 516, label, 22, INK)
    s.save("Отражение хвоста цепочки LSLL.svg")


if __name__ == "__main__":
    main()
