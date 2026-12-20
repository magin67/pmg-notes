"""Cross-check the port identities and the inverse with independent forest counts.
Python 3.10+ with NetworkX and SymPy. Use python -B verify_bicyclic.py.
"""
import sympy as sp
from random import Random
from math import comb
from recover_bicyclic import (kernel,theta_signature,theta_value,ring,
                              recover,core_polynomial,recover_stats)

if not __debug__:
    raise RuntimeError("Run without -O")

def symbolic():
    p,q,r,x,y,z=sp.symbols('p q r x y z')
    def term(s,L,mode=''):
        v,w=L
        if mode=='gap':
            return {2:v/9,3:-v/9}
        if mode=='end':
            return {2:v/3-w/2,3:-v/3}
        if mode=='seam':
            v,w=v/3,w/2
        return {int(s<0):1,2:(v+1)/2-w,3:(1-v)/2}
    def evalw(rows,skip=-1):
        return sp.expand(-sum(kernel((i,j,k),skip)*rows[0][i]*rows[1][j]*rows[2][k]
                          for i,j,k in product(*rows)))
    for e,d,h in product((1,-1),repeat=3):
        v=evalw([term(e,(p,x)),term(d,(q,y)),term(h,(r,z))])
        assert sp.expand(4*v-(9*p*q*r-4*(p*q*z+p*r*y+q*r*x)+4*x*y*z-e*q*r-d*p*r-h*p*q
                      +d*h*(4*x-3*p)+e*h*(4*y-3*q)+e*d*(4*z-3*r)+3*e*d*h))==0
        if e==-1:
            continue
        L=[(sp.Integer(3),sp.Integer(2)),(p/3,x/2),(q/3,y/2)]
        def val(action,who,skip=-1):
            return evalw([term(s,L[i],action if i in who else '')
                         for i,s in enumerate((1,d,h))],skip)
        B=val('',[])
        V=[val('seam',[i]) for i in range(3)]
        corners=sum(val('end',[j%3,(j+1)%3],j) for j in range(6))
        assert sp.expand(2*B-(p-x-d)*(q-y-h))==0
        assert sp.expand(2*V[1]-(p/3-x/2-d)*(q-y-h))==0
        assert sp.expand(2*V[2]-(p-x-d)*(q/3-y/2-h))==0
        assert sp.expand(val('gap',[1])-p*(q-y-h)/9)==0
        assert sp.expand(val('gap',[2])-q*(p-x-d)/9)==0
        J=2*(corners+V[0]-V[1]-V[2])+B
        assert sp.expand(2*J-(185*p*q/81-8*(p*y+q*x)/9-5*(h*p+d*q)/9+d*h))==0
    print("Port identities, fused pair and derivative residue verified.")

from collections import defaultdict, Counter
import networkx as nx
def forest(g):
    # Edge-by-edge states are partitions on the current boundary, storing F at a large base.
    edges=list(g.edges())
    def sequence(start):
        order=[];todo=edges[:];degree=Counter(i for e in todo for i in e)
        seen={start};frontier=set();cost=0
        while todo:
            x,y=min(todo,key=lambda e:(sum(1-2*(v in seen and degree[v]==1)-(v in seen and degree[v]!=1) for v in e),sum(degree[v] for v in e)))
            order.append((x,y));todo.remove((x,y))
            for z in [x,y]:
                seen.add(z)
                frontier.add(z)
                degree[z]-=1
                if not degree[z]:frontier.remove(z)
            cost+=4**len(frontier)
        return cost,order
    _,order=min(sequence(i) for i in list(g)[:4])
    left=Counter(i for e in order for i in e)
    stride=g.number_of_edges()+1
    dp={():1}
    for x,y in order:
        left[x]-=1
        left[y]-=1
        new=defaultdict(int)
        for k,a in dp.items():
            color=dict(k)
            top=len(k)
            color.setdefault(x,top)
            color.setdefault(y,top+1)
            for take in [0,1]:
                r,s=color[x],color[y]
                if take:
                    if r==s: continue
                    color={v:(r if c==s else c) for v,c in color.items()}
                name={}; key=tuple((v,name.setdefault(color[v],len(name))) for v in sorted(color) if left[v]>0)
                new[key]+=a<<(stride*take)
        dp=new
    a=dp[()]
    mask=(1<<stride)-1
    return tuple((a>>(stride*i))&mask for i in range(len(g)))

from itertools import product

def sketch(kind,ls,signs,modes,trees={}):
    # modes records length of strand 0, each core interior of each path
    g=nx.Graph();tag={};seams=set()
    def link(a,b):g.add_edge(a,b)
    def rung(a,b):
        link(a,b);seams.add(frozenset((a,b)))
    def chain(a,b,l):
        v=[a]+list(range(len(g),len(g)+l-1))+[b]
        nx.add_path(g,v)
        return v
    def add(a,b,T):
        v=chain(a,b,5)
        seams.add(frozenset((a,b)))
        for j,t in T:add(v[j],v[j+1],t)
    pairings= [((0,0),(0,1)),((1,0),(1,1)),((0,2),(1,2))] if kind=='D' else [((0,i),(1,i)) for i in range(3)]
    for i,((u,j),(v,k)) in enumerate(pairings):
        flip=int(signs[i]<0) if kind!='D' else int(i!=2 and signs[i]>0)
        poles=[]
        for _ in range(ls[i]):
            a=len(g)
            poles.append((a,a+1))
            rung(a,a+1)
        for side in range(2):
            tag[u,j,side]=poles[0][side];tag[v,k,side]=poles[-1][side^flip]
        for r,(left,right) in enumerate(zip(poles,poles[1:])):
            m=modes[i][r]
            for z,L in enumerate((m,4-m)):
                path=chain(left[z],right[z],L)
                if (i,r) in trees and L==3:add(path[1],path[2],trees[i,r])
    for u in (0,1):
        for j in range(3):link(tag[u,j,1],tag[u,(j+1)%3,0])
    assert len(g)==4*(len(seams)-1)-2 and g.size()==5*(len(seams)-1)-1
    return g,seams


def macro(kind,ls,trees):
    g=nx.Graph()
    g.add_nodes_from((0,1))
    def path(u,v,t):
        nodes=list(range(len(g),len(g)+t-1))
        nx.add_path(g,[u]+nodes+[v])
        return nodes
    def add(parent,T):
        v=len(g)
        g.add_edge(parent,v)
        for _,child in T:
            add(v,child)
    for i,t in enumerate(ls):
        a,b=((i,i) if kind=='D' and i!=2 else (0,1))
        for j,v in enumerate(path(a,b,t)):
            if (i,j) in trees:
                add(v,trees[i,j])
    return g

def check(kind,ls,signs,modes,trees,verbose=False):
    G,seams=sketch(kind,ls,signs,modes,trees)
    H=macro(kind,ls,trees)
    assert nx.is_connected(G) and len(H)==len(seams)-1
    assert len(G)==4*len(H)-2 and G.size()==5*len(H)-1
    f=forest(G)
    B=sum(f[1::2])-sum(f[::2])
    C=sum((j-G.size())*(-1)**j*t for j,t in enumerate(f))
    bends=[sum(y!=2 for y in row) for row in modes]
    if kind=='D':
        a,b=ls[:2]
        e,h=signs
        u,v=ring(a,e),ring(b,h)
        B0=u*v
        C0=sum((length*ring(length-1,sg)+2*3**(length-2)*(1+count))*other
               for length,sg,count,other in zip((a,b),signs,bends,(v,u)))
        bridges=H.size()-a-b
        short=ls[:2]
    else:
        B0,Cbase,steps=theta_signature(ls,signs)
        C0=Cbase+sum(r*v for r,v in zip(bends,steps))
        bridges=H.size()-sum(ls)
        short=ls
    assert B==2**bridges*B0
    assert 2*C==2**(bridges+1)*C0+bridges*B, (kind,ls,signs,modes,trees,C,C0)
    inv=recover(f)
    expected=tuple(t for t in forest(H))
    assert tuple(inv["F_H"])==expected and inv["kind"]==kind and inv["lengths"]==short
    if verbose:
        print(kind,ls,"B C F' tau(G) =",B,C,G.size()*B-C,f[-1],"F_H =",expected)
    return B,C

def examples():
    check('D',(3,3,1),(1,1),((2,2),(2,2),()),{},True)
    check('T',(1,2,2),(1,1,1),((),(1,),(1,)),{(1,0):(),(2,0):()},True)
    sets=[]
    for ls,sg in [((1,2,4),(-1,1,1)),((2,2,3),(1,1,-1))]:
        B,C,D=theta_signature(ls,sg)
        assert B==2348
        vals={C+sum(z*w for z,w in zip(D,counts)) for counts in product(*map(range,ls))}
        sets.append(vals)
        check('T',ls,sg,tuple((2,)*(n-1) for n in ls),{},True)
    assert not sets[0]&sets[1]
    print("Exceptional derivative sets:",[sorted(s) for s in sets])

def direct_test(max_s=10):
    rng=Random(1701)
    counts=Counter()
    for m in range(5,max_s+1):
        for kind in ('T','D'):
            for a in range(1,m-1):
                for b in range(max(a,2),m-a):
                    c=m-a-b
                    if (kind=='D' and a<3) or (kind=='T' and b>c):
                        continue
                    ls=(a,b,c)
                    for sg in product((1,-1),repeat=2 if kind=='D' else 3):
                        modes=tuple(tuple(rng.choice((1,2,3)) for _ in range(z-1)) for z in ls)
                        trees={}
                        for i,row in enumerate(modes):
                            for j,length in enumerate(row):
                                if length!=2 and rng.random()<0.23 and not trees:
                                    trees[i,j]=rng.choice(((),((2,()),(4,())),((3,()),)))
                        check(kind,ls,sg,modes,trees)
                        counts[kind]+=1
                        if trees:counts["with trees"]+=1
    print("Direct comparison, one placement per signed ordered core:",dict(counts))

if __name__=="__main__":
    symbolic()
    examples()
    direct_test()
