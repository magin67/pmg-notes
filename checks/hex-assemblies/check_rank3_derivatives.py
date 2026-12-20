"""Two reconstruction tests at cycle rank 3. Python 3.10+, no packages.
Run without -O. All comparisons use exact integers, including all derivatives.
See the companion note for model, formulas, coverage and stopping point.
"""
from check_rank3_minimum import (K,M,kern,check_kernels,canonical,lengths,cornerlist,
                                 first,raw,reduced,edgeorder)
from recover_bicyclic import theta_signature,theta_value,ring
from itertools import product,combinations,combinations_with_replacement
from collections import Counter,defaultdict
from functools import lru_cache
from math import comb,gcd
from time import perf_counter
import sys

if not __debug__:
    raise RuntimeError('Run without -O')

THETA=((0,1),(0,1),(0,1))


@lru_cache(None)
def val(e):
    # F(-1) for unweighted multigraphs, loops already discarded
    if not e:return 1
    deg=Counter(v for edge in e for v in edge)
    v=min(deg,key=deg.get)
    if deg[v]==1:return 0
    if deg[v]==2:
        ab=[i+j-v for i,j in e if v in (i,j)]
        f=[(i,j) for i,j in e if i!=v and j!=v]
        if ab[0]!=ab[1]:f.append(tuple(ab))
        return -val(canonical(f))
    a,b=e[0]
    sub=tuple(pair for pair in e if pair!=(a,b))
    k=len(e)-len(sub)
    p=canonical(tuple(a if j==b else j for j in pair) for pair in sub)
    return val(sub)-k*val(p)


def small(E,st,missing=None):
    """Negative forest value of the four-hub graph in the six chosen states."""
    labels=list(range(24))
    es=[p for p in cornerlist(E) if p!=missing]
    for j,d in enumerate(st):
        a=4*j
        if d<2:
            es.extend([(a,a+2+d),(a+1,a+3-d)])
        else:
            labels[a+1]=a
            labels[a+2]=labels[a+3]=a+2 if d==2 else a
    return -val(canonical((labels[i],labels[j]) for i,j in es if labels[i]!=labels[j]))


@lru_cache(None)
def basis(E):
    return tuple(small(E,st) for st in product(range(4),repeat=6))


def weights(k):
    z=(3**k-1)//2
    return z+1-2**k,-z


@lru_cache(None)
def corner_basis(E):
    # Aggregate deletions at a hub. Each forced end is scaled by 6.
    terms=[0]*4096
    end=((0,0,-1,-2),(0,0,-1,-2),(0,0,3,0),(0,0,-1,4))
    for missing in cornerlist(E):
        i,j=(x//4 for x in missing)
        assert i!=j
        for st in product(range(4),repeat=6):
            if st[i]<2 or st[j]<2:continue
            val0=small(E,st,missing)
            ind=sum(x*4**(5-q) for q,x in enumerate(st) if q not in (i,j))
            for z in range(4):
                for w in range(4):
                    terms[ind+z*4**(5-i)+w*4**(5-j)]+=val0*end[z][st[i]]*end[w][st[j]]
    return tuple(terms)


@lru_cache(4096)
def transform(E,L,corner=False):
    # Contract the next of six path indices; keep both choices of sign.
    if not L:return corner_basis(E) if corner else basis(E)
    a=transform(E,L[:-1],corner)
    u,v=weights(L[-1])
    n=4**(6-len(L))
    out=[]
    for i in range(0,len(a),4*n):
        row=[x*u+y*v for x,y in zip(a[i+2*n:i+3*n],a[i+3*n:i+4*n])]
        out.extend(x+y for x,y in zip(a[i:i+n],row))
        out.extend(x+y for x,y in zip(a[i+n:i+2*n],row))
    return tuple(out)


@lru_cache(None)
def cycle_terms(E):
    terms=[]
    for mask in range(1<<len(E)):
        ee=[e for i,e in enumerate(E) if mask>>i&1]
        f=val(canonical(ee))
        if f:terms.append((tuple(i for i in range(len(E)) if mask>>i&1),(-1)**len(ee)*f))
    return terms


def target(E,L):
    """Nonzero coefficients of F_H(t)/(1+t)^s in z=t/(1+t)."""
    h=Counter()
    for I,v in cycle_terms(E):
        h[sum(L[i] for i in I)]+=v
    return tuple(sorted((i,r) for i,r in h.items() if r))


def target_multi(ls,ring_lengths):
    out={0:1}
    if ls:
        for a in ls:out[sum(ls)-a]=out.get(sum(ls)-a,0)-1
        out[sum(ls)]=2
    for b in ring_lengths:
        tmp=out.copy()
        for i,k in out.items():tmp[i+b]=tmp.get(i+b,0)-k
        out=tmp
    return tuple(sorted((i,r) for i,r in out.items() if r))

signs=tuple(product((1,-1),repeat=6))


@lru_cache(None)
def oriented(E):
    """Exactly the signings in which each simple ring is untwisted."""
    return {tuple(-g0[i]*g0[j] for i,j in E) for g in product((1,-1),repeat=3) for g0 in [(1,)+g]}


def no_twists(r):
    m,L,sg=r
    if m in ('K','M'):return sg in oriented(kern[m])
    if m=='U':return sg[0]==sg[1]==sg[2] and sg[3]==1
    return min(sg)==1


def records(S):
    # Limit the total number of non-bridge edges to S-2 in all types.
    cap=S-2
    for K0,E in [('K',K),('M',M)]:
        for s in range(6,cap+1):
            for L in lengths(E,s):
                tg=target(E,L)
                for sig,b in zip(signs,transform(E,L)):
                    yield b<<(S-s),tg,(K0,L,sig)
    for a,b,c in combinations_with_replacement(range(1,S-5),3):
        L=a+b+c
        if b<2 or L>cap-3:continue
        for e,d,f in product((1,-1),repeat=3):
            if a==b and e<d or b==c and d<f:continue
            x=theta_value((a,b,c),(e,d,f))
            for k in range(3,cap+1-L):
                h=S-L-k
                for z in [1,-1]:
                    v=x*ring(k,z)<<h
                    yield v,target_multi((a,b,c),(k,)),('U',(a,b,c,k),(e,d,f,z))
    for L in combinations_with_replacement(range(3,S-7),3):
        h=S-sum(L)
        if h<2:continue
        a,b,c=L
        for sig in product((1,-1),repeat=3):
            e,d,f=sig
            if a==b and e<d or b==c and d<f:continue
            q=ring(a,e)*ring(b,d)*ring(c,f)<<h
            yield q,target_multi((),L),('R',L,sig)


def mixed(S):
    # Retain exactly those B groups with at least two normalized targets.
    d={}
    more=set()
    num=0
    oriented_count=0
    for b,t,r in records(S):
        num+=1
        oriented_count+=int(no_twists(r))
        if b not in d:d[b]=t
        elif d[b]!=t:more.add(b)
    print("B: records, untwisted records, keys, mixed keys:",
          num,oriented_count,len(d),len(more),flush=True)
    del d
    table=defaultdict(list)
    for b,t,r in records(S):
        if b in more:table[b].append((t,r))
    return table


@lru_cache(15000)
def result(E,L,corner=False):
    return transform(E,L,corner)


@lru_cache(300)
def formulas(E,L):
    """B, the constant term of C and one increment per bend per path."""
    B=result(E,L)
    w=result(E,L,True)
    base=[v//36 for v in w]
    assert all(v%36==0 for v in w)
    inc=[]
    for i,k in enumerate(L):
        prev=result(E,L[:i]+(k-1,)+L[i+1:])
        base=[a+k*b for a,b in zip(base,prev)]
        if k>=2:
            prev2=result(E,L[:i]+(k-2,)+L[i+1:])
            inc.append(tuple(a-3*b+2*c for a,b,c in zip(B,prev,prev2)))
        else:inc.append((0,)*64)
    return list(zip(B,base,zip(*inc)))


def info(R):
    m,L,sg=R
    if m in ('K','M'):
        ix=signs.index(sg)
        b,c,q=formulas(kern[m],L)[ix]
        return b,c,q,tuple(range(n) for n in L)
    if m=='U':
        b,c,q=theta_signature(L[:3],sg[:3])
        v=ring(L[3],sg[3])
        base=c*v+b*L[3]*ring(L[3]-1,sg[3])
        return b*v,base,tuple([w*v for w in q]+[b*2*3**(L[3]-2)]),(*map(range,L[:3]),range(1,L[3]+1))
    u,v,w=[ring(n,e) for n,e in zip(L,sg)]
    b=u*v*w
    return b, sum(n*ring(n-1,e)*(b//ring(n,e)) for n,e in zip(L,sg)),tuple(2*3**(n-2)*(b//ring(n,e)) for n,e in zip(L,sg)),tuple(range(1,n+1) for n in L)


def cdata(t,r,S,b):
    # The full set lies in [lo,hi] and a single residue class modulo g.
    z,c,j,rg=info(r)
    h=S-sum(r[1])
    assert z<<h==b and min(j)>=0
    start=(2*c+h*z)<<h
    inc=tuple(w<<(h+1) for w in j)
    lo=start+sum(w*rr.start for w,rr in zip(inc,rg))
    hi=start+sum(w*(rr.stop-1) for w,rr in zip(inc,rg))
    g=gcd(*(w for w,rr in zip(inc,rg) if len(rr)>1))
    return t,r,lo,hi,g,start,inc,rg


def compatible(p,q):
    if p[0]==q[0] or p[3]<q[2] or q[3]<p[2]:return False
    g=gcd(p[4],q[4])
    return p[2]==q[2] if not g else (p[2]-q[2])%g==0


def conflicts(S):
    table=mixed(S)
    orient_b=sum(len({t for t,r in group if no_twists(r)})>1 for group in table.values())
    print("Untwisted: mixed B keys:",orient_b,flush=True)
    coll=[]
    for b,opts in sorted(table.items(),key=lambda z:z[1][0][1]):
        group=[cdata(t,r,S,b) for t,r in opts]
        d=defaultdict(list)
        for p in group:
            if not any(compatible(p,q) for q in group):continue
            t,r,lo,hi,g,start,inc,rg=p
            for bc in product(*rg):
                if r[0]=='U' and not any(bc[:3]):continue
                key=start+sum(w*i for w,i in zip(inc,bc))
                d[key].append((t,r,bc))
        for key,z in d.items():
            if len({t for t,r,bc in z})>1:coll.append((b,key,z))
    print("Mixed (B,2C) groups:",len(coll),Counter(
        ''.join(sorted({r[0] for t,r,bc in rows})) for b,c,rows in coll),flush=True)
    umix=[(b,c,z) for b,c,z in coll if len({t for t,r,bc in z if no_twists(r)})>1]
    print('Untwisted mixed (B,2C) groups:',len(umix),flush=True)
    assert not umix
    return coll


def taylor(f):
    return tuple(sum(comb(j,k)*v*(-1)**(j-k) for j,v in enumerate(f) if j>=k) for k in range(4))


def derivatives_at_marks(edges,marks):
    # Forward and backward partition sums for F_G, F_{G-e} for each marked edge
    width=len(edges)+1
    order=edgeorder(edges)
    deg=Counter(v for t in edges for v in t)
    frontier=[]
    dp={():1}
    steps=[]
    for j in order:
        u,v=edges[j]
        deg[u]-=1;deg[v]-=1
        nxt=[w for w in sorted(set(frontier+[u,v])) if deg[w]]
        pairs={};out=defaultdict(int)
        for st,x in dp.items():
            color=dict(zip(frontier,st))
            a=color.setdefault(u,-1)
            b=color.setdefault(v,-2)
            name={}
            exc=tuple(name.setdefault(color[w],len(name)) for w in nxt)
            out[exc]+=x
            inc=None
            if a!=b:
                name={}
                inc=tuple(name.setdefault(a if color[w]==b else color[w],len(name)) for w in nxt)
                out[inc]+=x<<width
            pairs[st]=(exc,inc)
        steps.append((dp,pairs))
        dp=out;frontier=nxt
    mask=(1<<width)-1
    def series(z):
        f=[]
        while z:
            f.append(z&mask)
            z>>=width
        return taylor(f)
    base=series(dp[()])
    D={}
    back={():1}
    for r in reversed(range(len(order))):
        dp,pairs=steps[r]
        j=order[r]
        if j in marks:
            a,b,c,d=series(sum(dp[st]*back[exc] for st,(exc,inc) in pairs.items()))
            assert a==b==0
            # 4 * (F_{X-e} / (t-1)) in degrees 2 and 3
            D[j]=(-2*c,-2*d-c)
        back={st:back[exc]+(back.get(inc,0)<<width) for st,(exc,inc) in pairs.items()}
    return base,D


def choices(n,i):
    for idx in combinations(range(n),i):
        for v in product((-1,1),repeat=i):
            q=[0]*n
            for j,z in zip(idx,v):q[j]=z
            yield tuple(q)


def strips(kind,L,sig,bc):
    if kind=='O':
        k=L[0]
        downs=(-1 if sig[0]==-1 else 1)
        for seq in choices(k,bc[0]):
            if seq[0]!=1:continue # rotate and exchange both sides to put a bend first
            # rotations of a twisted ring reverse the sides on the wrapped part
            if any(tuple(a*seq[i] for a in seq[i:])+tuple(a*seq[i]*downs for a in seq[:i])>seq for i in range(1,k) if seq[i]):
                continue
            yield (seq,)
    else:
        yield from product(*(choices(n-1,i) for n,i in zip(L,bc)))


def theta_reduced(L,sig):
    ports={};edges=[];gaps=[]
    v=0
    for i,k in enumerate(L):
        for j in (0,1):
            ports[4*i+j]=v+j
            ports[4*i+2+j]=v+2*k-2+(j^(sig[i]<0))
        for w in range(k):
            edges.append((v,v+1))
            if w<k-1:
                gaps.append((i,w,len(edges)))
                edges.extend(((v,v+2),(v+1,v+3)))
            v+=2
    edges.extend((ports[a],ports[b]) for a,b in cornerlist(THETA))
    return edges,gaps


def drawing(kind,L,sig,layout):
    if kind=='O':
        k=L[0]
        edges=[(2*i,2*i+1) for i in range(k)]
        gaps=[]
        for i in range(k):
            flip=int(sig[0]<0 and i==k-1)
            gaps.append((0,i,len(edges)))
            edges.extend((2*i+q,2*((i+1)%k)+(q^flip)) for q in range(2))
    else:
        if kind=='T':
            edges,gaps=theta_reduced(L,sig)
        else:
            edges,gaps=reduced(kind,L,sig)
    sizes=[1]*len(edges)
    for i,k,j in gaps:
        v=layout[i][k]
        sizes[j]=2-v
        sizes[j+1]=2+v
    n=2*sum(L)
    full=[];marks=[]
    for (a,b),length in zip(edges,sizes):
        seq=[a]+list(range(n,n+length-1))+[b]
        if length==3:marks.append(len(full)+1)
        n+=length-1
        full.extend(zip(seq,seq[1:]))
    return full,marks


def prod4(f,g):
    return tuple(sum(f[j]*g[i-j] for j in range(i+1)) for i in range(4))


@lru_cache(None)
def options(kind,L,sig,bc):
    """All possible corrected series of a cyclic block, multiplied by 4."""
    result=set()
    for layout in strips(kind,L,sig,bc):
        graph,marks=drawing(kind,L,sig,layout)
        (a,b,c,d),delta=derivatives_at_marks(graph,marks)
        if kind in ('M','K'):
            x,y,q,_=info((kind,L,sig))
        elif kind=='O':
            x=ring(L[0],sig[0]);y=L[0]*ring(L[0]-1,sig[0]);q=(2*3**(L[0]-2),)
        elif kind=='T':
            x,y,q=theta_signature(L,sig)
        assert x==-a and y+sum(j*i for j,i in zip(bc,q))==len(graph)*x-b
        # A nonempty set of sites is necessary at each end of a bridge
        # between cyclic blocks. Single blocks may have no bridge at all.
        changes=set()
        for j in marks:
            v,w=delta[j]
            changes |= {(p+v,r+w) for p,r in changes}
            changes.add((v,w))
        if kind in ('M','K'):changes.add((0,0))
        for dc,dd in changes:
            result.add((4*a,4*b,4*c+dc,4*d+dd))
    return result


@lru_cache(None)
def components(r,bc):
    kind,L,sig=r
    if kind=='U':
        return (options('T',L[:3],sig[:3],bc[:3]),options('O',L[3:],sig[3:],bc[3:]))
    if kind=='R':
        return tuple(options('O',(m,),(e,),(b,)) for m,e,b in zip(L,sig,bc))
    return (options(kind,L,sig,bc),)


def classify(r,bc,S):
    """Combine the blocks, allowing formal padding to S edge identifications."""
    # All series are scaled by 64 to keep each term integral.
    sets=components(r,bc)
    m=len(sets)
    fac=(4**(3-m),0,0,0)
    for _ in range(m-1):fac=prod4(fac,(-2,-3,-4,-5)) # (t-1)/t^2
    for _ in range(S-sum(r[1])-m+1):fac=prod4(fac,(2,-9,16,-14)) # t^4(1-t)
    for combo in product(*sets):
        F=fac
        for f in combo:F=prod4(F,f)
        yield F


def high(coll,S):
    count=0
    keys=0
    seconds=0
    thirds=0
    for idx,(b,c,opts) in enumerate(coll):
        seen={}
        second={}
        for t,r,bc in opts:
            for F in classify(r,bc,S):
                count+=1
                assert F[0]==-64*b and (2*(5*(S-2)-2)*b-F[1]//32)==c
                assert F[1]%32==0
                second.setdefault(F[2],set()).add(t)
                # A branching core off the cyclic blocks changes the last
                # scaled coefficient by -8*b. Allow every integer multiple.
                key=(F[2],F[3]%(8*b))
                seen.setdefault(key,set()).add(t)
        keys+=len(seen)
        seconds+=sum(len(group)>1 for group in second.values())
        thirds+=sum(len(group)>1 for group in seen.values())
        if any(len(group)>1 for group in seen.values()):
            print("Remaining ambiguity, group",idx)
    print("Series, distinct reduced signatures:",count,keys,flush=True)
    print("Mixed signatures through degree 2 / degree 3:",seconds,thirds,flush=True)
    assert thirds==0


def crosscheck():
    from check_rank3_minimum import macro
    from verify_three_cycles import A,B,graphs,series_count
    check_kernels()
    def direct_target(t,s):
        return tuple(sum(c*comb(s-i,j-i) for i,c in t if i<=j) for j in range(s-2))
    for k,E in [('K',K),('M',M)]:
        for L in ((1,2,1,3,2,2),(2,2,2,2,2,2)):
            assert direct_target(target(E,L),sum(L))==raw(macro(E,L))
            for ix in range(0,64,7):
                sg=signs[ix]
                edges,gaps=reduced(k,L,sg)
                b,v=first(edges)
                c=sum(v)-sum(v[j]+v[j+1] for a,t,j in gaps)
                x,y,q=formulas(E,L)[ix]
                assert (b,c)==(x,y)
                assert all(q[a]==v[j]==v[j+1] for a,t,j in gaps)
    # Compare one or more marked sites with explicit glued graphs.
    def glue(g,e):
        u,v=e
        n=1+max(max(t) for t in g)
        walk=(u,n,n+1,n+2,n+3,v)
        g.extend(zip(walk,walk[1:]))
        return (n,n+1),(n+2,n+3)
    for k,L,sig,bc in [('M',(1,2,1,3,2,2),signs[10],(0,1,0,2,0,1)),
                        ('K',(1,2,2,1,2,2),signs[42],(0,1,0,0,1,1)),
                        ('T',(1,2,4),(1,1,-1),(0,1,2)),
                        ('O',(5,),(-1,),(4,))]:
        layout=next(strips(k,L,sig,bc))
        g,marks=drawing(k,L,sig,layout)
        base,d=derivatives_at_marks(g,marks)
        assert base==taylor(series_count(g))
        for j in marks:
            a,b,c,z=taylor(series_count(g[:j]+g[j+1:]))
            assert (a,b)==(0,0) and d[j]==(-2*c,-2*z-c)
        for indices in (marks[:1],marks):
            # One new trivalent core and the other new cores all leaves.
            full=g[:]
            for j in indices:
                e,f=glue(full,g[j])
            glue(full,e)
            glue(full,f)
            a,b,c,z=base
            pred=(4*a,4*b,4*c+sum(d[j][0] for j in indices),
                   4*z+sum(d[j][1] for j in indices))
            for _ in range(2+len(indices)):
                pred=prod4(pred,(2,-9,16,-14))
            assert prod4(pred,(8,0,0,1))==tuple(32*i for i in taylor(series_count(full)))
    # Seven-core witness: the value alone is insufficient without twists.
    for k,L,sig,tau,d1 in [('K',(1,1,1,1,1,4),(1,-1,1,1,-1,1),40,568214),
                          ('M',(1,2,2,2,1,1),(1,1,1,1,1,1),44,577418)]:
        assert no_twists((k,L,sig))
        g,_=drawing(k,L,sig,next(strips(k,L,sig,(0,)*6)))
        h=macro(kern[k],L)
        assert raw(h)==series_count(h) and raw(h)[-1]==tau
        f=raw(g)
        assert f==series_count(g) and len(f)==24
        assert taylor(f)[:2]==(-20682,d1)
    # Earlier ten-core pair, with the paths, signs and bends found by the filter.
    for cells,L,sig,bc in [(A,(1,2,3,5),(1,1,1,-1),(0,0,1,4)),
                           (B,(1,2,4,4),(1,1,-1,1),(0,1,2,2))]:
        g,h=graphs(cells)
        assert direct_target(target_multi(L[:3],L[3:]),12)==raw(h)
        actual=tuple(64*x for x in taylor(raw(g)))
        assert actual in set(classify(('U',L,sig),bc,12))
    print("Independent sample checks passed.",flush=True)


if __name__=="__main__":
    start=perf_counter()
    crosscheck()
    if "--samples" not in sys.argv:
        S=26 # number of cyclic edges <=24, plus 2 formal bridges
        groups=conflicts(S)
        high(groups,S)
        assert len(groups)==28
    print("Done. Elapsed seconds:",round(perf_counter()-start,1))
