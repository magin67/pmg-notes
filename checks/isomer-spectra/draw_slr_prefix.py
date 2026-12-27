"""Draw the two bent cores after removing both end cycles. Run draw_english.py for EN."""
from draw_three_hexagons import SVG, INK, MUTED, GREEN, RED, BLUE


def panel(s, x, size, shift):
    half = size // 2 - 1
    short = half - shift
    long = half + shift
    s.panel(x, 10, 360, 416)
    s.text(x+180, 51, f"M = {size}     a = {shift}", 26, INK, "middle", "bold")
    # Each seam is one vertical edge. Intermediate points are distinct vertices.
    for i in range(2):
        start = x+40+140*i
        top = [(start+140*j/short, 116-24*(0 < j < short)) for j in range(short+1)]
        bottom = [(start+140*j/long, 222+29*(0 < j < long)) for j in range(long+1)]
        assert len(top)+len(bottom) == size
        s.polygon(top+bottom[::-1], "#e3edfc")
        for pts, color, width in [(top, GREEN, 7), (bottom, MUTED, 3)]:
            for p, q in zip(pts, pts[1:]):
                s.line(p, q, color, width)
            for p in pts[1:-1]:
                s.circle(p, 5, INK)
        s.text(start+70, 180, "L", 28, BLUE, "middle", "bold")
    for j in range(3):
        cx = x+40+140*j
        color = RED if j != 1 else BLUE
        s.line((cx, 116), (cx, 222), color, 5)
        for y in (116, 222):
            s.circle((cx,y), 6, "white", color, 3)
    d = 2*short
    j = 2*d+2
    n = 4*(size-2)+2
    assert n-j == 2*size-4+4*shift
    s.text(x+180, 308, f"d = {short} + {short} = {d}", 24, GREEN, "middle", "bold")
    s.text(x+180, 353, f"j = {j}      n = {n}", 23, MUTED, "middle")
    s.text(x+180, 397, f"n − j = {n-j}", 26, INK, "middle", "bold")


def main():
    s = SVG(1136, 497, "Кратчайший путь между крайними швами",
            "У двух одинаковых поворотов кратчайший путь проходит по обеим коротким сторонам. "
            "В трёх примерах его длина равна 2, 4 и 2.")
    for x, size, shift in [(12,6,1), (388,8,1), (764,8,2)]:
        panel(s, x, size, shift)
    for x, color, label in ((50, RED, "Крайние швы"), (383, BLUE, "Общий шов"), (720, GREEN, "Кратчайший путь")):
        s.line((x,463), (x+44,463), color, 6)
        s.text(x+60, 471, label, 22, INK)
    s.save("Кратчайший путь и степень разности.svg")


if __name__ == "__main__":
    main()
