"""Counterexample for three independent cycles. Standard Python 3.10+.
Each row gives the cyclic vertex order of a unit hexagon. No external data.
"""
from collections import Counter, defaultdict
from itertools import combinations
from math import comb, factorial
import sys

if not __debug__:
    raise RuntimeError("Run without -O")

A = (
    (0, 1, 2, 3, 6, 7),
    (0, 1, 4, 5, 10, 11),
    (2, 3, 13, 5, 4, 12),
    (6, 7, 9, 8, 15, 14),
    (8, 9, 17, 11, 10, 16),
    (18, 19, 21, 20, 15, 14),
    (20, 21, 23, 22, 29, 28),
    (22, 23, 25, 24, 31, 30),
    (24, 25, 32, 33, 27, 26),
    (26, 27, 35, 18, 19, 34),
)
B = (
    (0, 1, 2, 3, 6, 7),
    (0, 1, 4, 5, 13, 12),
    (2, 3, 5, 4, 15, 14),
    (6, 7, 9, 8, 17, 16),
    (8, 9, 19, 11, 10, 18),
    (10, 11, 13, 12, 21, 20),
    (22, 23, 25, 24, 17, 16),
    (24, 25, 27, 26, 31, 30),
    (26, 27, 33, 29, 28, 32),
    (28, 29, 34, 23, 22, 35),
)

def extend(cells, r):
    """Insert r hexagons with opposite seams in the single connecting bridge."""
    split=5 if cells==A else 6
    left,right=cells[:split],cells[split:]
    seam=sorted(set().union(*left) & set().union(*right))
    a,b=seam
    middle=[]
    for i in range(r):
        c=36+4*i
        middle.append((a,b,c,c+1,c+2,c+3))
        a,b=c+1,c+2
    new=dict(zip(seam,(a,b)))
    return left+tuple(middle)+tuple(tuple(new.get(v,v) for v in cell) for cell in right)


def graphs(cells):
    """Validate all physical identifications and extract G and H from the data."""
    vertices=set().union(*map(set,cells))
    N=len(cells)
    assert vertices==set(range(4*N-4))
    perimeters=[]
    for cycle in cells:
        assert len(set(cycle))==len(cycle)==6
        perimeters.append({tuple(sorted((v,w))) for v,w in zip(cycle,cycle[1:]+cycle[:1])})
    G=set().union(*perimeters)
    H=[]
    seams=set()
    for i,c in enumerate(cells):
        assert {e for e in G if e[0] in c and e[1] in c}==perimeters[i]
        for j in range(i):
            shared=set(c)&set(cells[j])
            if shared:
                assert len(shared)==2 and not shared&seams
                assert perimeters[i]&perimeters[j]=={tuple(sorted(shared))}
                H.append((j,i))
                seams.update(shared)
    assert len(G)==5*N-2 and len(H)==N+2
    seen={0}
    for _ in cells:
        for i,j in H:
            if i in seen or j in seen:
                seen.update((i,j))
    assert len(seen)==N and len(H)-len(cells)+1==3
    return sorted(G),sorted(H)

def series_count(E):
    """Alternative evaluation: series/parallel reductions and deletion/contraction."""
    m=len(E)
    width=m+1
    def pair(a,b):
        return (a,b) if a<b else (b,a)
    def solve(edges):
        weight=1
        while edges:
            simple={}
            for a,b,x,y in edges:
                if a==b:
                    weight*=x
                elif (a,b) in simple:
                    f,g=simple[a,b]
                    simple[a,b]=(x*f,x*g+y*f)
                else:
                    simple[a,b]=(x,y)
            if not simple:
                return weight
            adj=defaultdict(list)
            for a,b in simple:
                adj[a].append(b)
                adj[b].append(a)
            small=min(adj,key=lambda v:len(adj[v]))
            if len(adj[small])<=2:
                u=adj[small][0]
                x,y=simple.pop(pair(small,u))
                edges=[(a,b,f,g) for (a,b),(f,g) in simple.items()]
                if len(adj[small])==1:
                    weight*=x+y
                else:
                    v=adj[small][1]
                    w,z=simple[pair(small,v)]
                    edges=[e for e in edges if e[:2]!=pair(small,v)]
                    edges.append((*pair(u,v),x*w+x*z+y*w,y*z))
                continue
            u,v=max(simple,key=lambda p:len(set(adj[p[0]]).intersection(adj[p[1]])))
            x,y=simple.pop((u,v))
            deleted=[(a,b,f,g) for (a,b),(f,g) in simple.items()]
            contracted=[(*pair(u if a==v else a,u if b==v else b),f,g)
                        for a,b,f,g in deleted]
            return weight*(x*solve(deleted)+y*solve(contracted))
        return weight

    value=solve([(min(a,b),max(a,b),1,1<<width) for a,b in E])
    out=[]
    while value:
        out.append(value% (1<<width))
        value >>= width
    return tuple(out)

def direct_H(edges):
    """Independent enumeration of all 4096 subsets for each ten-core scheme."""
    n=len({v for pair in edges for v in pair})
    coeff=[0]*n
    for r in range(len(edges)+1):
        for chosen in combinations(edges,r):
            ids=list(range(n))
            for u,v in chosen:
                if ids[u]==ids[v]:
                    break
                x,y=ids[u],ids[v]
                ids=[x if k==y else k for k in ids]
            else:
                coeff[r]+=1
    return tuple(coeff)


def twisted_ring(cells, indices):
    """A boundary cycle with five antipodal rungs contains a subdivision of K3,3."""
    edges=Counter(tuple(sorted((u,v))) for i in indices
                  for u,v in zip(cells[i],cells[i][1:]+cells[i][:1]))
    rungs={e for e,count in edges.items() if count==2}
    ends={v for e in rungs for v in e}
    boundary=defaultdict(list)
    for (u,v),count in edges.items():
        if count==1:
            boundary[u].append(v)
            boundary[v].append(u)
    assert len(ends)==10 and all(len(row)==2 for row in boundary.values())
    order=[min(ends)]
    while True:
        nxt=[v for v in boundary[order[-1]] if v not in order]
        if not nxt:
            break
        order.append(nxt[0])
    assert len(order)==len(boundary) and order[0] in boundary[order[-1]]
    out=[v for v in order if v in ends]
    assert {tuple(sorted(e)) for e in zip(out[:5],out[5:])}==rungs
    return out


def derivatives(f):
    return tuple(factorial(k)*sum((-1)**(j-k)*comb(j,k)*f[j] for j in range(k,len(f)))
                 for k in range(4))


def check(r=0, crosscheck=False, print_all=False):
    first,second=[],[]
    for name,cells in zip(("A","B"),(A,B)):
        G,H=graphs(extend(cells,r))
        f,h=series_count(G),series_count(H)
        assert len(f)==36+4*r and len(h)==10+r
        if not r:
            assert h==direct_H(H)
            indices=(5,6,7,8,9) if name=="A" else (0,1,3,4,5)
            print(name, "twisted ring",twisted_ring(cells,indices))
        if crosscheck:
            from check_rank3_minimum import raw
            assert raw(G)==f and raw(H)==h
        first.append(derivatives(f))
        second.append(h)
        if not r or print_all:
            print(name, "extra cores",r,"H edges",H)
            print("F_H",h,"F_G derivatives 0..3 at -1",first[-1])
            print("f_4(G), tau(G)",f[4],f[-1])
            if print_all:
                print("F_G",f)
    assert first[0][:3]==first[1][:3]
    assert first[1][3]-first[0][3]==347064*2**r
    diff=tuple(v-u for u,v in zip(*second))
    assert diff==(0,)*5+tuple(comb(4+r,i) for i in range(5+r))
    assert [f[-1] for f in second]==[55,56]
    if not r:
        assert first==[(-244224,10166048,-412220560,16269384600),
                       (-244224,10166048,-412220560,16269731664)]
    return first


if __name__=="__main__":
    check(0,"--crosscheck" in sys.argv,"--full" in sys.argv)
    for n in range(1,5):
        check(n,"--crosscheck" in sys.argv)
    print("Counterexample and extensions with 1 to 4 added cores verified.")
