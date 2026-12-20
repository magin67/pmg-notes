"""Recover the forest polynomial of a connected simple bicyclic core graph.
Input is promised to come from an admissible assembly of unit C6 cores.
Python 3.10+, standard library. Coefficients in ascending degree.
"""
from functools import lru_cache
from itertools import product
from math import comb
import json
import sys


def ring(a, sign):
    return 3**a - 2**a - sign


def theta_value(lengths, signs):
    a,b,c = lengths
    e,d,h = signs
    p,q,r = 3**a,3**b,3**c
    x,y,z = 2**a,2**b,2**c
    v = (9*p*q*r - 4*(p*q*z+p*r*y+q*r*x) + 4*x*y*z
         - e*q*r - d*p*r - h*p*q + d*h*(4*x-3*p)
         + e*h*(4*y-3*q) + e*d*(4*z-3*r) + 3*e*d*h)
    assert v%4==0
    return v//4


# States 0,1: no rung selected, direct or crossed strands.
# State 2: two ends separate. State 3: ends identified.
@lru_cache(None)
def kernel(states, missing=-1):
    """F(-1) for the residual graph on at most 12 ports, including loops."""
    def node(end, i, side):
        return 6*end + 2*i + side

    labels = tuple(range(12))
    def merge(ids, a, b):
        return tuple(ids[a] if v==ids[b] else v for v in ids)

    edges = [(node(t,i,1),node(t,(i+1)%3,0))
             for t in (0,1) for i in range(3) if 3*t+i != missing]
    for i,st in enumerate(states):
        if st<2:
            edges.extend((node(0,i,v),node(1,i,v^st)) for v in (0,1))
        else:
            for t in (0,1):
                labels=merge(labels,node(t,i,0),node(t,i,1))
            if st==3:
                labels=merge(labels,node(0,i,0),node(1,i,0))

    def count(k, ids):
        if not k:
            return 1
        a,b = edges[k-1]
        term=count(k-1,ids)
        if ids[a]!=ids[b]:
            term-=count(k-1,merge(ids,a,b))
        return term
    return count(len(edges),labels)


def weights(k, sign, mode="full"):
    if mode=="gap":
        if k<2:
            return {}
        v=3**(k-2)
        return {2:v,3:-v}
    if mode=="end":
        return {2:3**(k-1)-2**(k-1),3:-3**(k-1)}
    k-=int(mode=="seam")
    v=(3**k-1)//2
    return {int(sign==-1):1,2:v+1-2**k,3:-v}


def contract(ws,missing=-1):
    return -sum(kernel((i,j,k),missing)*ws[0][i]*ws[1][j]*ws[2][k]
                for i,j,k in product(*ws))


@lru_cache(None)
def theta_signature(lengths,signs):
    """Return B, C at zero bends, and the increments of C per bend."""
    ws=[weights(n,e) for n,e in zip(lengths,signs)]
    B=contract(ws)
    assert B==theta_value(lengths,signs)
    def substitute(i,mode):
        w=ws[:]
        w[i]=weights(lengths[i],signs[i],mode)
        return contract(w)
    C=sum(n*substitute(i,"seam") for i,n in enumerate(lengths))
    for j in range(6):
        w=ws[:]
        for i in (j%3,(j+1)%3):
            w[i]=weights(lengths[i],signs[i],"end")
        C+=contract(w,j)
    return B,C,tuple(substitute(i,"gap") for i in range(3))


def candidates(s,B):
    for total in range(6,s):
        for a in range(3,total//2+1):
            b=total-a
            for e,h in product((1,-1),repeat=2):
                if a==b and e<h:
                    continue
                if ring(a,e)*ring(b,h)*2**(s-total)==B:
                    yield "D",(a,b),(e,h)
    for total in range(5,s+1):
        for a in range(1,total//3+1):
            for b in range(max(a,2),(total-a)//2+1):
                c=total-a-b
                for e,d,h in product((1,-1),repeat=3):
                    if (a==b and e<d) or (b==c and d<h):
                        continue
                    if theta_value((a,b,c),(e,d,h))*2**(s-total)==B:
                        yield "T",(a,b,c),(e,d,h)


def compatible(s,B,C,kind,ls,signs):
    # Allow every bend count in the necessary ranges. This can only
    # enlarge the set; the proof separates the enlarged sets as well.
    m=s-sum(ls)
    if kind=="D":
        a,b=ls
        e,d=signs
        u,v=ring(a,e),ring(b,d)
        base=a*ring(a-1,e)*v + b*ring(b-1,d)*u
        inc=(2*3**(a-2)*v,2*3**(b-2)*u)
        ranges=[range(1,i+1) for i in ls]
    else:
        _,base,inc=theta_signature(ls,signs)
        ranges=[range(i) for i in ls]
    value,rem=divmod(2*C-m*B,2**(m+1))
    if rem:
        return False
    for ns in product(*ranges[:-1]):
        diff=value-base-sum(k*w for k,w in zip(ns,inc))
        if (inc[-1]==0 and diff==0) or (inc[-1]!=0 and diff%inc[-1]==0
                                        and diff//inc[-1] in ranges[-1]):
            return True
    return False


def core_polynomial(s,kind,ls):
    def term(n,j):
        return comb(n,j) if 0<=j<=n else 0
    a=sum(ls)
    cycles=ls if kind=="D" else [a-i for i in ls]
    return [comb(s,j)-sum(term(s-i,j-i) for i in cycles)
            + len(ls[:-1])*term(s-a,j-a) for j in range(s-1)]


def recover_stats(N,B,C):
    if N<4 or B<=0:
        raise ValueError("Invalid size or alternating sum")
    s=N+1
    options={(kind,ls) for kind,ls,signs in candidates(s,B)
             if compatible(s,B,C,kind,ls,signs)}
    if len(options)!=1:
        raise ValueError("Incompatible input or unresolved candidates: "+str(options))
    kind,ls=options.pop()
    f=core_polynomial(s,kind,ls)
    return dict(N=N,kind=kind,lengths=ls,bridges=s-sum(ls),F_H=f,tau_H=f[-1])


def recover(f):
    if len(f)%4!=2 or len(f)<14 or any(type(c)!=int or c<=0 for c in f):
        raise ValueError("Expected integer coefficients f_0,...,f_(4N-3)")
    N=(len(f)+2)//4
    m=5*N-1
    if f[0]!=1 or f[1]!=m:
        raise ValueError("Expected f_0=1 and f_1=5N-1")
    B=sum(f[1::2])-sum(f[::2])
    derivative=sum((1 if j%2 else -1)*j*val for j,val in enumerate(f))
    return recover_stats(N,B,m*B-derivative)


if __name__=="__main__":
    if len(sys.argv)==2:
        print(json.dumps(recover(json.loads(sys.argv[1]))))
    elif len(sys.argv)==4:
        print(json.dumps(recover_stats(*map(int,sys.argv[1:]))))
    else:
        for B,C in [(648,1620),(648,2872)]:
            print(json.dumps(recover_stats(6,B,C)))
