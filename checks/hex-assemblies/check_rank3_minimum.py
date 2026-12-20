"""Finite proof for connected simple subcubic schemes with cycle rank 3 and N <= 9.
See the companion mathematical note for the reduction, coverage and signs.
No external packages. Run with Python 3.10+ without -O.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product, permutations, combinations, combinations_with_replacement
from math import comb
from time import perf_counter

if not __debug__:
    raise RuntimeError('Run without -O')

K = ((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
M = ((0,1),(0,1),(2,3),(2,3),(0,2),(1,3))
U = ((0,1),(0,1),(0,2),(1,2),(2,3),(3,3))
V = ((0,0),(1,1),(0,2),(1,3),(2,3),(2,3))
W = ((0,0),(1,1),(2,2),(0,3),(1,3),(2,3))
kern = dict(K=K,M=M,U=U,V=V,W=W)

def canonical(E):
    return tuple(sorted(tuple(sorted(e)) for e in E))

def check_kernels():
    found=set()
    for edges in combinations_with_replacement(combinations_with_replacement(range(4),2),6):
        deg=Counter(v for edge in edges for v in edge)
        if any(deg[j]!=3 for j in range(4)):
            continue
        seen={0}
        for _ in range(4):
            for i,j in edges:
                if i in seen or j in seen:seen.update((i,j))
        if len(seen)==4:
            found.add(min(canonical((p[i],p[j]) for i,j in edges) for p in permutations(range(4))))
    assert found=={min(canonical((p[i],p[j]) for i,j in E) for p in permutations(range(4))) for E in kern.values()}

@lru_cache(None)
def automorphisms(E):
    ans=set()
    for p in permutations(range(4)):
        F=tuple(tuple(sorted((p[i],p[j]))) for i,j in E)
        if sorted(F)!=sorted(E): continue
        for seq in product(*[tuple(i for i,e in enumerate(E) if e==f) for f in F]):
            if len(set(seq))==6:ans.add(seq)
    return sorted(ans)

def lengths(E,s):
    """One representative per length orbit, with the simple-graph constraints."""
    for cuts in combinations(range(1,s),5):
        L=tuple(b-a for a,b in zip((0,)+cuts,cuts+(s,)))
        if any(l<3 and i==j for (i,j),l in zip(E,L)):continue
        ones=[e for e,l in zip(E,L) if l==1]
        if len(ones)!=len(set(ones)):continue
        if all(L<=tuple(L[i] for i in perm) for perm in automorphisms(E)):
            yield L

def macro(E,L):
    edges=[];n=4
    for (i,j),r in zip(E,L):
        path=[i]+list(range(n,n+r-1))+[j]
        edges.extend(zip(path,path[1:]))
        n+=r-1
    return edges

def vertices(E):
    ports=defaultdict(list)
    for i,(u,v) in enumerate(E):
        ports[u].append(i*4)
        ports[v].append(i*4+2)
    return ports
def cornerlist(E):
    return [(v+1,A[(j+1)%len(A)]) for A in vertices(E).values() for j,v in enumerate(A)]
def reduced(kind,L,sign):
    """All seam rungs and both strands, with degree-two vertices suppressed."""
    E=kern[kind]
    edges=[];tag={};gaps=[]
    v=0
    for i,k in enumerate(L):
        flip=int(sign[i]<0)
        for side in [0,1]:
            tag[4*i+side]=v+side
            tag[4*i+2+side]=v+2*k-2+(side^flip)
        for j in range(k):
            edges.append((v,v+1))
            if j<k-1:
                gaps.append((i,j,len(edges)))
                edges.extend(((v,v+2),(v+1,v+3)))
            v+=2
    edges.extend([(tag[a],tag[b]) for a,b in cornerlist(E)])
    return edges,gaps

def edgeorder(e):
    def seq(i):
        d=Counter(u for t in e for u in t)
        todo=set(range(len(e)))
        seen=set(e[i])
        order=[]
        cost=0
        while todo:
            def weight(j):
                a,b=e[j]
                return (int(a not in seen)+int(b not in seen)-int(d[a]==1)-int(d[b]==1),d[a]+d[b],j)
            j=min(todo,key=weight)
            todo.remove(j);order.append(j);seen.update(e[j])
            for v in e[j]:d[v]-=1
            cost+=3**sum(d[v]>0 for v in seen)
        return cost,order
    return min(seq(j) for j in range(0,len(e),max(1,len(e)//2)))[1]

def first(edges):
    """Forward/backward partition sums give -F(-1) and every -F_{X-e}(-1)."""
    # For -F(-1), skip weight 1, take weight -1.
    order=edgeorder(edges)
    deg=Counter(v for t in edges for v in t)
    frontier=[]
    dp={():-1}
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
                out[inc]-=x
            pairs[st]=(exc,inc)
        steps.append((dp,pairs))
        dp=out;frontier=nxt
    B=dp[()]
    grad=[0]*len(edges)
    back={():1}
    for r in reversed(range(len(order))):
        dp,pairs=steps[r]
        grad[order[r]]=sum(dp[st]*back[exc] for st,(exc,inc) in pairs.items())
        back={st:back[exc]-back.get(inc,0) for st,(exc,inc) in pairs.items()}
    return B,grad

def possible(kind,L,sig):
    edges,gaps=reduced(kind,L,sig)
    b,v=first(edges)
    fixed=sum(v)-sum(v[j]+v[j+1] for i,t,j in gaps)
    vlist=tuple((v[j],v[j+1]) for _,_,j in gaps)
    return b,fixed,vlist

def raw(edges):
    # Kronecker encoding of the forest polynomial in ascending degree.
    width=len(edges)+1
    order=edgeorder(edges)
    deg=Counter(v for t in edges for v in t)
    frontier=[]
    dp={():1}
    for j in order:
        u,v=edges[j]
        deg[u]-=1;deg[v]-=1
        nxt=[w for w in sorted(set(frontier+[u,v])) if deg[w]]
        out=defaultdict(int)
        for st,x in dp.items():
            color=dict(zip(frontier,st))
            a=color.setdefault(u,-1)
            b=color.setdefault(v,-2)
            name={}
            exc=tuple(name.setdefault(color[w],len(name)) for w in nxt)
            out[exc]+=x
            if a!=b:
                name={}
                inc=tuple(name.setdefault(a if color[w]==b else color[w],len(name)) for w in nxt)
                out[inc]+=x<<width
        dp=out;frontier=nxt
    value=dp[()]
    mask=(1<<width)-1
    f=[]
    while value:
        f.append(value&mask)
        value>>=width
    return tuple(f)

def pad(f,h):
    for _ in range(h):
        f=tuple(a+b for a,b in zip((0,)+f,f+(0,)))
    return f

def search(S):
    start=perf_counter()
    check_kernels()
    table=defaultdict(set)
    rows=[]
    # Extend the pruning invariant and the target to a common 11 seams.
    for kind,E in kern.items():
        for s in range(6,S+1):
            for L in lengths(E,s):
                h=S-s
                target=pad(raw(macro(E,L)),h)
                for sig in product((1,-1),repeat=6):
                    b,c,steps=possible(kind,L,sig)
                    vals={0}
                    for v,w in steps:vals={x+d for x in vals for d in (0,v,w)}
                    for a in vals:
                        table[(b<<h,(2*(c+a)+h*b)<<h)].add(target)
                    rows.append((kind,L,sig,target,b,c,steps))
    keys={k for k,d in table.items() if len(d)>1}
    assert S==11 and len(rows)==5952 and len(keys)==5
    print('Reduced graphs',len(rows),'C keys',len(table),'mixed',len(keys),'time',round(perf_counter()-start,1),flush=True)
    return rows,keys

def conflicts(rows,keys,S):
    ct=Counter()
    for kind,L,sig,target,b,c,steps in rows:
        h=S-sum(L)
        for choice in product((0,1,-1),repeat=len(steps)):
            cc=c+sum((v if z==1 else w if z==-1 else 0) for z,(v,w) in zip(choice,steps))
            key=(b<<h,(2*cc+h*b)<<h)
            if key in keys:
                ct[kind,sum(L)]+=1
                yield kind,L,sig,target,b,cc,choice
    print('Layouts after filtering',dict(ct),flush=True)

def graphs(kind,L,sig,choice):
    """Every remaining geometry, optionally with one leaf in a legal position."""
    edges,gaps=reduced(kind,L,sig)
    sizes=[1]*len(edges)
    for (_,_,j),q in zip(gaps,choice):
        sizes[j]=2-q
        sizes[j+1]=2+q
    full=[]
    sites=[]
    n=2*sum(L)
    for (a,b),length in zip(edges,sizes):
        seq=[a]+list(range(n,n+length-1))+[b]
        if length==3:sites.append((n,n+1))
        n+=length-1
        full.extend(zip(seq,seq[1:]))
    yield full
    if sum(L)==10:
        for i,j in sites:
            p=[i,n,n+1,n+2,n+3,j]
            yield full+list(zip(p,p[1:]))

def data(f):
    return tuple(sum(comb(j,k)*v*(-1)**(j-k) for j,v in enumerate(f) if j>=k) for k in range(3))

def minimum():
    S=11
    rows,keys=search(S)
    totals=Counter()
    seen={}
    for kind,L,sig,target,b,c,choice in conflicts(rows,keys,S):
        s=sum(L)
        assert s>=10
        for g in graphs(kind,L,sig,choice):
            f=raw(g)
            n=len(f)
            assert n in (28,32) and len(g)==5*((n+4)//4)-2
            diff=(n+4)//4+2-s
            assert diff in (0,1)
            totals[s,diff]+=1
            j=data(f)
            assert -j[0]==b<<diff
            assert -2*(len(g)*j[0]+j[1])==(2*c+diff*b)<<diff
            assert seen.setdefault((n,j),target)==target,(n,j)
    assert totals==Counter({(10,0):224,(10,1):432,(11,0):408})
    print("Explicit recheck:",dict(totals),"different jets",len(seen))
    print("No counterexample with N < 10")

if __name__=="__main__":
    minimum()
