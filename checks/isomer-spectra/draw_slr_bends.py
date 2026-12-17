"""Five-core examples for the SLR bend theorems. Uses the series geometry."""
from draw_slr_code import draw_chain, geometry
from draw_three_hexagons import SVG, INK, RED, BLUE


def main():
    s = SVG(1200, 390, 'Один изгиб в цепочке из пяти ядер',
            'Прямая цепочка и две позиции изгиба. Два красных шва выделяют поворотное ядро, остальные швы синие.')
    for col, (u, title) in enumerate([('SSS', 'Без изгиба'), ('LSS', 'Плечи 1 и 3'),
                                      ('SLS', 'Плечи 2 и 2')]):
        x = 20 + 392*col
        s.panel(x, 15, 376, 360)
        s.text(x+188, 60, u, 30, BLUE, 'middle', 'bold')
        pts, _ = draw_chain(s, u, (x+24, 86, 328, 210))
        _, faces, edges, _ = geometry(u)
        assert len(pts) == 22 and len(edges) == 26 and len(faces) == 5
        if 'L' in u:
            i = u.index('L')+1
            for other in (i-1, i+1):
                a, b = sorted(set(faces[i]).intersection(faces[other]))
                s.line(pts[a], pts[b], RED, 6)
                for v in (a, b):
                    s.circle(pts[v], 4.5, 'white', RED, 2)
        s.text(x+188, 345, title, 26, INK, 'middle', 'bold')
    s.save('Один изгиб в цепочке из пяти ядер.svg')


if __name__ == '__main__':
    main()
