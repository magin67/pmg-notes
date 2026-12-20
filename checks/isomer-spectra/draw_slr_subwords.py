"""Reproduce the two paths in LRL, using the series SVG primitives."""
from draw_three_hexagons import SVG, INK, BLUE, GREEN, MUTED


def panel(s, x, switch):
    color = GREEN if switch else BLUE
    s.panel(x, 12, 496, 336)
    heading = "Два перехода между сторонами" if switch else "Вдоль одной стороны"
    s.text(x+248, 50, heading, 23, color, "middle", "bold")
    top = [(x+53+130*i, 136) for i in range(4)]
    bottom = [(u, 227) for u, _ in top]
    points = top + bottom
    paths = [[top[0], top[1], (x+226, 94), (x+270, 94), top[2], top[3]],
             [bottom[0], (x+96, 269), (x+140, 269), bottom[1], bottom[2],
              (x+356, 269), (x+400, 269), bottom[3]]]
    for i, letter in enumerate("LRL"):
        s.text(x+118+130*i, 191, letter, 26, MUTED, "middle", "bold")
    for a, b in zip(top, bottom):
        s.line(a, b, MUTED, 3.5)
    for path in paths:
        for a, b in zip(path, path[1:]):
            s.line(a, b, MUTED, 3.5)
        points.extend(p for p in path if p not in points)
    selected = [top[0], top[1], bottom[1], bottom[2], top[2], top[3]] if switch else paths[0]
    for a, b in zip(selected, selected[1:]):
        s.line(a, b, color, 8)
    for p in points:
        s.circle(p, 7 if p in selected else 5.5, color if p in selected else INK)
    for p, label in [(top[0], "x"), (top[3], "y")]:
        s.circle(p, 9, "white", color, 4)
        s.text(p[0], p[1]-22, label, 23, INK, "middle", "bold")
    line = "1 + 1 + 1 + 1 + 1 = 5" if switch else "1 + 3 + 1 = 5"
    s.text(x+248, 320, line, 24, color, "middle", "bold")


def main():
    s = SVG(1032, 360, "Два кратчайших пути в LRL",
            "От x до y пять рёбер. Слева путь идёт по длинной стороне среднего гекса. "
            "Справа он дважды переходит по шву и проходит короткую сторону каждого гекса.")
    panel(s, 12, False)
    panel(s, 524, True)
    s.save("Два кратчайших пути в LRL.svg")


if __name__ == "__main__":
    main()
