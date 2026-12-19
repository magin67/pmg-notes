"""Draw the switch in local vertex coordinates. Uses only the standard library."""
from draw_three_hexagons import BLUE, GREEN, INK, MUTED, RED, SVG


def draw_cycle(s, cx, cy, mode):
    # The third view relocates 2 and 4 without changing the switched edge set.
    labels = [0,1,4,3,2,5] if mode == "redrawn" else list(range(6))
    layout = [(-158,0), (-87,-88), (87,-88), (158,0), (87,88), (-87,88)]
    pos = {k: (cx+x, cy+y) for k,(x,y) in zip(labels, layout)}
    for a,b in [(0,5), (3,4)]:
        s.line(pos[a], pos[b], MUTED, 5)
    for a,b in [(0,1), (2,3)]:
        s.line(pos[a], pos[b], BLUE, 10)
    if mode == "before":
        s.line(pos[1], pos[2], RED, 8)
        s.line(pos[4], pos[5], RED, 8)
    else:
        s.line(pos[1], pos[4], GREEN, 8)
        if mode == "switched":
            s.line(pos[2], pos[5], "#f7f9fc", 24)
        s.line(pos[2], pos[5], GREEN, 8)
    for k,(x,y) in pos.items():
        color = BLUE if k in (0,1,2,3) else INK
        s.circle((x,y), 22, "white", color, 3)
        s.text(x, y+10, str(k), 28, color, "middle", "bold")


def main():
    s = SVG(1080, 707, "Двухрёберное переключение в SLR-цепочке",
            "Синие швы сохраняются. Рёбра 1–2 и 4–5 заменены на 1–4 и 2–5. Пересечение не является вершиной. После переключения выход читается от 3 к 2.")
    for x, mode, title, caption, color in [
        (268, "before", "До переключения", "Удаляем 1–2 и 4–5", RED),
        (812, "switched", "После переключения", "Добавляем 1–4 и 2–5", GREEN),
    ]:
        s.panel(x-251, 13, 502, 346)
        s.text(x, 58, title, 30, INK, "middle", "bold")
        draw_cycle(s, x, 186, mode)
        s.text(x, 336, caption, 27, color, "middle", "bold")

    s.panel(17, 379, 1046, 315)
    draw_cycle(s, 540, 535, "redrawn")
    s.text(540, 410, "Новый обход", 26, INK, "middle", "bold")
    s.text(540, 672, "0 → 1 → 4 → 3 → 2 → 5 → 0", 25, MUTED, "middle")
    for x, label, seam in [
        (185, "Вход", "0 → 1"),
        (895, "Выход", "3 → 2"),
    ]:
        s.text(x, 520, label, 26, BLUE, "middle", "bold")
        s.text(x, 570, seam, 35, BLUE, "middle", "bold")
    s.text(487, 547, "L", 34, RED, "middle", "bold")
    s.arrow((515,535), (565,535))
    s.text(593, 547, "S", 34, GREEN, "middle", "bold")
    s.save("Двухрёберное переключение в SLR-цепочке.svg")


if __name__ == "__main__":
    main()
