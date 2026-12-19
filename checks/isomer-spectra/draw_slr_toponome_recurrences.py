"""Draw the three choices for the second hexagon. Standard library only."""
from math import hypot

from draw_three_hexagons import BLUE, EDGE, FILLS, INK, MUTED, RED, SVG, vertex_label


def directed(s, a, b, color):
    """The arrow gives the order of the contacts on the undirected seam."""
    s.line(a, b, color, 7)
    x, y = (a[0]+b[0])/2, (a[1]+b[1])/2
    dx, dy = b[0]-a[0], b[1]-a[1]
    d = hypot(dx, dy)
    u, v = dx/d, dy/d
    s.polygon([(x+13*u, y+13*v), (x-7*u-10*v, y-7*v+10*u),
               (x-7*u+10*v, y-7*v-10*u)], color)


def view(s, x, letter, j, b, c, value):
    s.panel(x-194, 80, 388, 528)
    s.text(x, 117, f'{letter}  ·  ({vertex_label(j)}, {vertex_label(j+1)})',
           30, INK, 'middle', 'bold')
    y = 290
    old = [(x-156,y-32), (x-100,y-64), (x-44,y-32),
           (x-44,y+32), (x-100,y+64), (x-156,y+32)]
    face = [old[3], old[2], (x+12,y-64), (x+68,y-32),
            (x+68,y+32), (x+12,y+64)]
    mx, my = [(x+68, y-96), (x+124, y), (x+68, y+96)][j-2]
    third = [(mx+dx, my+dy) for dx, dy in
             [(-56,32), (-56,-32), (0,-64), (56,-32), (56,32), (0,64)]]
    assert set(face) & set(third) == set(face[j:j+2])
    s.polygon(old, FILLS[0])
    s.polygon(face, FILLS[1])
    for a0, b0 in zip(third, third[1:]+third[:1]):
        if {a0,b0} != set(face[j:j+2]):
            s.parts.append(f'<line x1="{a0[0]}" y1="{a0[1]}" x2="{b0[0]}" '
                           f'y2="{b0[1]}" stroke="#8495a9" stroke-width="3" '
                           'stroke-dasharray="7 6" stroke-linecap="round"/>')
    for cell in (old, face):
        for a0, b0 in zip(cell, cell[1:]+cell[:1]):
            s.line(a0, b0, EDGE, 3)
    directed(s, face[1], face[0], RED)
    directed(s, face[j], face[j+1], BLUE)
    for p in sorted(set(old+face)):
        color = RED if p in face[:2] else BLUE if p in face[j:j+2] else EDGE
        s.circle(p, 5, 'white', color, 3)
    for cx, cy, label in [(x-100, y, '1'), (x+12, y, '2'), (mx, my, '3')]:
        s.text(cx, cy+9, label, 26, MUTED, 'middle', 'bold')
    s.text(x-63, y-52, 'a', 24, RED, 'middle', 'bold')
    s.text(x-63, y+66, 'b', 24, RED, 'middle', 'bold')
    s.text(x-89, 482, f'B₊ = {b}', 22, INK, 'middle')
    s.text(x+89, 482, f'C₊ = {c}', 22, INK, 'middle')
    s.line((x-164, 499), (x+164, 499), '#d5e0ed', 2)
    s.text(x, 539, 'После третьего гекса', 22, MUTED, 'middle')
    s.text(x, 582, f'P(1) = {value}', 28, BLUE, 'middle', 'bold')


def main():
    s = SVG(1240, 628, 'Три выхода и два значения вершинного топонома',
            'На двух гексах P(1) одинаково. Выходы L и R меняют местами B и C. '
            'После добавления третьего гекса прямой выход S даёт большее значение P(1).')
    s.text(620, 48, 'Два гекса при t = 1     ·     P(1) = 28 435', 30, INK, 'middle', 'bold')
    view(s, 214, 'L', 2, '12 331', '12 694', '2 504 096')
    view(s, 620, 'S', 3, '12 694', '12 694', '2 518 737')
    view(s, 1026, 'R', 4, '12 694', '12 331', '2 504 096')
    s.save('Граница и топономы гексагональной цепочки.svg')


if __name__ == '__main__':
    main()
