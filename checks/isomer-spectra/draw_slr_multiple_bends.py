"""Reproduce the two Russian multiple-bend figures with the series drawing tools."""
from draw_slr_code import geometry
from draw_three_hexagons import SVG, INK, BLUE, RED, MUTED, GREEN

ARM = '#2468ac'
GAP = '#aa5316'


def chain(s, w, cx, cy, width, height):
    points, faces, edges, _ = geometry(w)
    assert len(set((round(p.real, 6), round(p.imag, 6)) for p in points.values())) == len(points)
    lo, hi = min(p.real for p in points.values()), max(p.real for p in points.values())
    top, bot = max(p.imag for p in points.values()), min(p.imag for p in points.values())
    scale = min(width/(hi-lo), height/(top-bot))
    pts = {i: (cx+(p.real-(lo+hi)/2)*scale, cy+((top+bot)/2-p.imag)*scale)
           for i,p in points.items()}
    codes = [''] + list(w) + ['']
    for face, ch in zip(faces, codes):
        s.polygon([pts[i] for i in face], '#d7f2e7' if ch in ('L','R') else '#edf3fa')
    for a,b in sorted(edges):
        s.line(pts[a], pts[b], MUTED, 2.8)
    turns = [i for i,ch in enumerate(codes) if ch in ('L','R')]
    for j in range(len(faces)-1):
        a,b = sorted(set(faces[j]) & set(faces[j+1]))
        s.line(pts[a], pts[b], ARM if j<turns[0] or j>=turns[-1] else GAP, 6)
    for p in pts.values():
        s.circle(p,3.8,INK)
    for i,face in enumerate(faces):
        x,y = (sum(pts[v][k] for v in face)/6 for k in (0,1))
        s.text(x,y+8,codes[i] or str(i+1),24,GREEN if i in turns else MUTED,'middle','bold')
    return [b-a for a,b in zip([0]+turns,turns+[len(faces)-1])]


def distances(s, cx, y, distances, names):
    total = sum(distances)
    x = cx-39*total
    for i,(d,name) in enumerate(zip(distances,names)):
        color = ARM if i in (0,len(distances)-1) else GAP
        xx = x+78*d
        s.line((x,y),(xx,y),color,6)
        for k in range(d):
            s.circle((x+78*k,y),8 if not k else 4,'white',color if k or not i else INK,3)
        s.text((x+xx)/2,y+41,f'{name}={d}',21,color,'middle','bold')
        x=xx
    s.circle((x,y),8,'white',ARM,3)


def two():
    s=SVG(1220,535,'Два изгиба на одних и тех же местах',
          'В словах SLSLS и SLSRS плечи имеют длину два. Между изгибами один прямой гекс. '
          'Синим выделены плечи, охрой выделен промежуток. Различие появляется в десятом коэффициенте.')
    for x,w,label in [(310,'SLSLS','Одинаковые направления'),(910,'SLSRS','Разные направления')]:
        s.panel(x-289,15,578,500)
        s.text(x,58,w,32,INK,'middle','bold')
        ds=chain(s,w,x,223,493,279)
        assert ds==[2,2,2]
        distances(s,x,401,ds,'ajc')
        s.text(x,488,label,25,INK,'middle','bold')
    s.save('Два изгиба и промежуток между ними.svg')


def three():
    s=SVG(1220,555,'Какой промежуток примыкает к короткому плечу',
          'У слов RSLRS и RLSRS одинаковы длины плеч и набор промежутков. '
          'Порядок промежутков различен. В первом случае средний изгиб находится ровно посередине.')
    for x,w,ds,val in [(310,'RSLRS',[1,2,1,2],'2 424 116 513 932'),
                       (910,'RLSRS',[1,1,2,2],'2 424 116 513 930')]:
        s.panel(x-289,15,578,520)
        s.text(x,61,w,32,INK,'middle','bold')
        assert chain(s,w,x,222,500,266)==ds
        distances(s,x,397,ds,'ajkc')
        s.text(x,501,'p₁₃ = '+val,28,INK,'middle','bold')
    s.save('Три изгиба и порядок промежутков.svg')


if __name__ == '__main__':
    two()
    three()
