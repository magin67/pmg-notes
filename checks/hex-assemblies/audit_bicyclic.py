"""Independent check of the rank-two forest reconstruction proof.
No import from the original proof or recovery programs. Python 3.10+.
The mathematical bounds underlying finite loops are in the audit note.
"""
from collections import Counter,defaultdict
from itertools import permutations
from bisect import bisect_left,bisect_right
from itertools import combinations_with_replacement as multisets,product
from functools import lru_cache
from fractions import Fraction
from math import gcd

if not __debug__:
    raise RuntimeError("Run without -O")


def large_first():
    # m is the least first length (at least 32); cap shifted lengths at J.
    J=30
    Q=3**J
    powx=[2**i*3**(J-i) for i in range(J)]+[0]
    assert 1000*(6*2**J*3**(32-J)+8*2**32)<3**32
    def vectors(r):
        return sorted((sum(powx[i] for i in v),v)
                      for v in multisets(range(J+1),r) if v[0]==0)
    checked=Counter()
    for r,s in product((2,3),repeat=2):
        right=sorted((sum(powx[i] for i in v),v)
                     for v in multisets(range(1,J+1),s))
        sums=[q for q,w in right]
        for t,v in vectors(r):
            margin=Q//1000+1
            L=bisect_left(sums,t-margin)
            U=bisect_right(sums,t+margin)
            for _,w in right[L:U]:
                checked[r,s]+=1
                # A capped value J can be replaced by any integer >=J.
                # Same type => equal sums. Otherwise sum(pair)-sum(triple)=m-2>=30.
                if r==s:
                    assert (max(v)<J and sum(v)<sum(w)) or (max(w)<J and sum(w)<sum(v)),(v,w)
                else:
                    p,t3=(v,w) if r==2 else (w,v)
                    assert max(p)<J and sum(p)-sum(t3)<30,(v,w)
    print("Large unequal minima: excluded truncated near matches",dict(checked))


# Outward integer intervals for ln, scaled by a binary integer.
S=1<<1500


def lniv(a,b):
    if a<b:
        lo,hi=lniv(b,a)
        return -hi,-lo
    assert b>0 and a<=3*b
    # z=1-b/a, ln(a/b)=sum_{k>=1} z^k/k.
    # term=floor recursion for S*z^k is low by <3. The next tail
    # after m terms is < 3*(term+3)/(m+1).
    term=S
    total=0
    z=a-b
    for m in range(1,2701):
        term=term*z//a
        total+=term//m
        if not term:break
    return total,total+4*m+(3*(term+3))//(m+1)+1

l3,h3=lniv(3,1)


def log3iv(a,b):
    if a<b:
        l,h=log3iv(b,a)
        return -h,-l
    l,h=lniv(a,b)
    return l*S//h3,-((-h*S)//l3)


def certificate(bound):
    al,ah=log3iv(2,1)
    z=Fraction(al+ah,2*S).limit_denominator(10**bound)
    p,q=z.numerator,z.denominator
    assert gcd(p,q)==1 and q*max(abs(q*al-p*S),abs(q*ah-p*S))<S
    return q


def gap(q,a,b=(0,0)):
    lo=q*(a[0]+b[0])
    hi=q*(a[1]+b[1])
    v=lo//S
    return min(lo-v*S,(v+1)*S-hi)


def big_second():
    # 1.4 * 30^7 * 4^(9/2) * 1 * 2 * 2 * 2
    constant=7*30**7*512*8//5
    assert constant<10**15
    a,b=lniv(3,2)
    assert a*5>2*S and l3>S
    assert lniv(2,1)[1]<S and h3<2*S
    # 1+log(10^80+2)<246; follows from log 10<3.
    assert 3*lniv(2,1)[1]+lniv(5,4)[1]<3*S and 10**80+2<10**81
    assert h3+lniv(2,1)[1]<2*S
    assert 246**4*10**64 < 10**80
    print('Matveev constant <=',constant,'times product of exponents')
    r0,r1,r2=530,730,960
    q0,q1,q2=(certificate(k) for k in (87,108,146))
    assert 2*(10**80+2)<q0
    assert 240*q0*2**r0<3**r0
    for q,r in [(q1,r1),(q2,r2)]:
        assert 120*q*2**r*10**11<3**r
        assert (10**80+2)*10**11<q
    neg={j:log3iv(3**j-2**j,3**j) for j in range(1,r1)}
    pos={j:log3iv(3**j+2**j,3**j) for j in range(1,r0)}
    g1=min(gap(q1,z) for z in [*pos.values(),*(neg[d] for d in range(2,r0))])
    g2=min(gap(q2,neg[d],neg[j]) for d in range(1,r0) for j in range(d,r1)
           if d>1 or j>1)
    assert min(g1,g2)*10**10>S
    print('q0, q1, q2:',q0,q1,q2)
    print('Gaps, rounded down in units of 10^-10:',g1*10**10//S,g2*10**10//S)


def small_second():
    # Fixed lattice 3^1000, replacing every exponent >=1000 by infinity.
    # Cover the original range to 999, overlapping the new argument from 960.
    H=1000
    Q=3**H
    Z=[(2**j)*(3**(H-j)) for j in range(H)]+[0]
    A=[Q-z for z in Z[1:]]
    sq=[v*v for v in A]
    plus=sorted(Q+z for z in Z)
    count=0
    near=0
    for b in range(32,H):
        n=1<<(b+1)
        for t in range(b+1):
            den=3**t
            if den>3*n or n>11*den:continue
            count+=1
            L=(Q-70*Z[b])*den
            U=(Q+70*Z[b])*den
            lo=-(-L//n)
            hi=U//n
            assert bisect_left(plus,lo)==bisect_right(plus,hi)
            # If d<=j then (1-x^d)^2 <= W <= 1-x^d.
            # Only d whose band intersects [L/n,U/n]/Q can contribute.
            for i in range(bisect_left(A,lo),bisect_right(sq,U*Q//n)):
                near+=1
                w=n*A[i]
                lower,upper=-(-L*Q//w),U*Q//w
                assert not any(lower<=v<=upper for v in A[i:]),(b,t,i+1)
    print("Finite b: eligible (b,t), admitted first factors",count,near)


# Sweep both lists by a common new length j. Leave the last element
# of each list as an exact variable, even when it repeats its predecessor.


def value(v):
    # 4 * Omega * 2^K in the two normal forms, without denominators.
    if len(v)==2:
        (a,e),(b,d)=v
        return (3**(a+2)-2**(a+2)-e)*(3**(b+2)-2**(b+2)-d)
    (a,e),(b,d),(c,h)=v
    s=a+b+c
    w=9*3**s+4*2**s+3*e*d*h
    for i,sign in v:
        w-= (4*2**i+sign)*3**(s-i)
        w+= e*d*h*sign*(4*2**i-3*3**i)
    return w


@lru_cache(None)
def head(v):
    # Return the two integers in 4*U = numerator / denominator.
    h=sum(i for i,e in v)
    den=3**h
    num=9*den-sum((4*2**i+e)*3**(h-i) for i,e in v)
    if len(v)==2:num-=3*v[0][1]*v[1][1]
    return num,den


@lru_cache(32768)
def fill(v,r,j):
    # r pending slots. If r==1 the last length remains variable.
    if r==1:return (v,)
    out=[v]
    if j==1 and r==3:return (v,v+((1,-1),))
    for k in range(1,r):
        for ss in multisets((-1,1),k):
            out.append(v+tuple((j,e) for e in ss))
    return tuple(out)


def sweep():
    seen=set()
    counts=Counter()
    def last(p,q,i,j,delta):
        if i==j and [a for a,_ in p]==[a for a,_ in q]:return
        counts["terminal pairs"]+=1
        for e,h in product((-1,1),repeat=2):
            def at(u):
                return value(p+((i+u,e),))-(value(q+((j+u,h),))<<delta)
            f0,f1,f2=at(0),at(1),at(2)
            a,r=divmod(f2-3*f1+2*f0,2)
            assert not r
            b=f1-f0-2*a
            c=f0-b-a
            # A root with a!=0 satisfies (3/2)^u <= (|b|+|c|)/|a|.
            if a:cut=2*((abs(b)+abs(c))//abs(a)).bit_length()
            elif b:cut=(abs(c)//abs(b)).bit_length()
            else:
                assert c
                continue
            counts["max cut"]=max(counts["max cut"],cut)
            for u in range(cut):
                if a*3**u+b*2**u+c==0:
                    assert at(u)==0
                    hit=tuple(sorted((tuple(sorted(p+((i+u,e),))),tuple(sorted(q+((j+u,h),))))))
                    seen.add(hit)
    for n,m,delta in product((2,3),(2,3),range(5)):
        if delta==0 and n>m:continue
        queue=[((),())]
        j=0
        while queue:
            j+=1
            assert j<500 # permits no unclassified truncations
            counts["max level"]=max(counts["max level"],j)
            following=[]
            for p,q in queue:
                counts["prefixes"]+=1
                r,t=n-len(p),m-len(q)
                sp=(2 if n==2 else 0)+sum(i for i,e in p)
                sq=(2 if m==2 else 0)+sum(i for i,e in q)
                offset=sq+delta-sp # sum of remaining left minus remaining right
                if r==t==1:
                    jj=max(q[-1][0],p[-1][0]-offset)
                    last(p,q,jj+offset,jj,delta)
                    continue
                lp=j if r>1 else max(p[-1][0],offset+t*j)
                lq=j if t>1 else max(q[-1][0],-offset+r*j)
                if delta==0 and min(lp,lq)>=32:
                    if not p and not q:
                        counts["large first"]+=1
                        continue
                    if len(p)==len(q)==1 and p[0][0]==q[0][0]:
                        counts["large second"]+=1
                        continue
                a,x=head(p)
                b,y=head(q)
                dif=a*y*3**delta-b*x*2**delta
                # 1/2 x^j <= U-P < 4 x^j with x=2/3.
                if dif>0 and dif*3**lp>=16*x*y*3**delta*2**lp:continue
                if dif<0 and -dif*3**lq>=16*x*y*2**(lq+delta):continue
                if not dif:
                    # 8*(2/3)^6<1. Compare defects for the ACTUAL next
                    # length i>=j. The exponent difference grows with i.
                    if r==1 and offset+(t-1)*j-delta>=6:continue
                    if t==1 and -offset+(r-1)*j+delta>=6:continue
                following.extend(product(fill(p,r,j),fill(q,t,j)))
            queue=following
    print("Synchronous sweep:",dict(counts))
    print("Only exception:",sorted(seen))
    assert seen=={(((1,-1),(2,1),(4,1)),((2,1),(2,1),(3,-1)))}


def norm(nodes):
    d={}
    return tuple(d.setdefault(i,len(d)) for i in nodes)


def edge(v,a,b):
    # select, with weight -1, or leave unused
    out=defaultdict(int)
    for s,w in v.items():
        out[s]+=w
        if s[a]!=s[b]:
            out[norm(s[a] if t==s[b] else t for t in s)]-=w
    return {i:j for i,j in out.items() if j}


def adv(v,mode='normal'):
    v={p+(4,5):q for p,q in v.items()}
    for i in range(2):
        if mode!=i:v=edge(v,2+i,4+i)
    v=edge(v,4,5)
    out=defaultdict(int)
    for p,w in v.items():out[norm(p[:2]+p[4:])]+=w
    return {i:j for i,j in out.items() if j}


def add(*args):
    out=defaultdict(int)
    for c,v in args:
        for i,j in v.items():out[i]+=c*j
    return {i:j for i,j in out.items() if j}
e0={(0,1,0,1):1}
V=[edge(e0,2,3)]
for i in range(7):V.append(adv(V[-1]))


def extend(v,j):
    # one new leaf in place of each marked port
    tmp={p+(4,):w for p,w in v.items()}
    out=defaultdict(int)
    for p,w in edge(tmp,j,4).items():
        out[norm(p[:j]+p[4:]+p[j+1:4])]+=w
    return {i:j for i,j in out.items() if j}


def proj(v,missing=-1):
    for j in range(4):
        if j!=missing:v=extend(v,j)
    if missing!=-1:
        acc=defaultdict(int)
        for k,r in v.items():acc[norm(k[:missing]+k[missing+1:])]+=r
        v={k:r for k,r in acc.items() if r}
    return v


def flip(p,sg):
    return norm(p[:2]+p[2:][::sg])
# With terminals already carrying pendant edges, endpoints are glued
# by adding *forced* links and contracting them (never by arbitrary identification).


def connect(p,a,b):
    if p[a]==p[b]:return None
    return norm(p[a] if t==p[b] else t for t in p)


@lru_cache(None)
def ok(states,missing):
    ports={}
    labels=[]
    for i,st in enumerate(states):
        start=len(labels)
        for k,t in enumerate(st):
            if t==-1:continue
            ports[i,k]=len(labels)
            labels.append(t+start)
    for i in range(3):
        for k in (0,2):
            if (i,k)==missing:continue
            labels=connect(labels,ports[i,k+1],ports[(i+1)%3,k])
            if labels is None:return False
    return True


def mont(v,sig,missing=None):
    rows=[]
    for i,(vect,sg) in enumerate(zip(v,sig)):
        if missing and i in (missing[0],(missing[0]+1)%3):
            loc=missing[1]+int(i==missing[0])
            short={}
            for p,w in vect.items():
                tmp=iter(p)
                short[tuple(-1 if k==loc else next(tmp) for k in range(4))]=w
            rows.append(short)
        else:
            rows.append({flip(p,sg):w for p,w in vect.items()})
    return sum(a*b*c for (p,a),(q,b),(r,c) in product(*(row.items() for row in rows))
               if ok((p,q,r),missing))


def u(i,e):
    return 3**i-2**i-e


def theta(L,sig):
    z,r=divmod(value(tuple(zip(L,sig))),4)
    assert not r
    return z


def ring_closed(P,e):
    total=0
    for p,w in P.items():
        p=connect(flip(p,e),0,2)
        if p is not None and connect(p,1,3) is not None:
            total-=w
    return total


def transfer_identities():
    # The universal relation holds on every partition, not just on a
    # state reachable from one rung. This supplies the induction step.
    partitions={norm(p) for p in product(range(4),repeat=4)}
    assert len(partitions)==15
    for p in partitions:
        a={p:1}
        b=adv(a)
        c=adv(b)
        d=adv(c)
        r=add((1,d),(-6,c),(11,b),(-6,a))
        assert not adv(r) and not proj(r)
    W=list(map(proj,[e0]+V))
    assert not add((1,W[3]),(-6,W[2]),(11,W[1]),(-6,W[0]))
    # Deleting one of the boundary attachments of a ladder.
    corner=proj(V[0],0)
    assert all(corner.get(norm(p[i] for i in perm))==w
               for p,w in corner.items() for perm in permutations(range(3)))
    for i in range(4):
        for j in range(4):
            assert proj(V[i],j)==add((3**i,corner))
    # A missing rail link between rungs p and p+1, p,q>=1.
    # After the first term in either variable we have a cubic recurrence.
    for side in range(2):
        for p in range(1,5):
            test=adv(V[p-1],side)
            for q in range(1,5):
                k=p+q
                assert proj(test)==add((1,W[k]),(-3,W[k-1]),(2,W[k-2]))
                test=adv(test)
    # A(w_1,w_2,w_3) is trilinear. Testing lengths 0,1,2 in every
    # variable proves the formulas for all lengths by the recurrence.
    for s in (-1,1):
        for k in range(3):
            assert ring_closed(W[k],s)==u(k,s)
    for sg in product((-1,1),repeat=3):
        for L in product(range(3),repeat=3):
            graph_value=-mont([W[j] for j in L],sg)
            assert graph_value==theta(L,sg)
        for i,k in product(range(3),(0,2)):
            for a in range(3):
                j=(i+2)%3
                states=[corner]*3
                states[j]=W[a]
                # Five corner edges have been subdivided (odd parity).
                assert mont(states,sg,(i,k))==u(a+1,sg[j])
    print("Transfer: 15 partitions, 32 cut positions, 216 theta and 144 corner identities OK")


def stats(L,sg):
    base=theta(L,sg)
    c=0
    inc=[]
    for i,a in enumerate(L):
        prev=list(L)
        prev[i]-=1
        z=theta(prev,sg)
        c+=a*z+2*3**(sum(L)-a-2)*u(a+1,sg[i])
        if a==1:inc.append(0)
        else:
            prev[i]-=1
            inc.append(base-3*z+2*theta(prev,sg))
    return base,c,inc


def separation():
    # The two sides of the first identity satisfy the order-3
    # recurrence in a and b. After it is used, all linear factors a,b
    # cancel in 2J, so the same nine samples per sign pair suffice.
    for e,d in product((-1,1),repeat=2):
        for a,b in product(range(2,5),repeat=2):
            x,y=u(a,e),u(b,d)
            assert 2*theta((1,a-1,b-1),(1,e,d))==x*y
            r=theta((0,a-1,b-1),(1,e,d))
            twice=x*y+4*r-2*(u(a-1,e)*y+u(b-1,d)*x)
            twice+=8*(4*3**(a+b-4)+3**(b-2)*x+3**(a-2)*y)
            orig=(185*3**(a+b-4)-8*(3**(a-2)*2**b+3**(b-2)*2**a)
                  -5*(d*3**(a-2)+e*3**(b-2))+e*d)
            assert twice==orig
    sets=[]
    for L,sg in [((1,2,4),(-1,1,1)),((2,2,3),(1,1,-1))]:
        b,c,inc=stats(L,sg)
        assert b==2348
        vals={c+sum(x*y for x,y in zip(counts,inc)) for counts in product(*map(range,L))}
        sets.append(vals)
        print("Exceptional lists:",L,sg,b,c,inc,sorted(vals))
    assert sets[0].isdisjoint(sets[1])
    gap_min=min((abs(i-j),i,j) for i in sets[0] for j in sets[1])
    print("Minimum C separation and closest pair:",gap_min)
    assert gap_min[0]==114


def coverage():
    # Check the convention for repeated lengths and the end-of-list rule
    # directly, by comparison with all admissible signed lists up to 7.
    for n in (2,3):
        all_rows=set()
        prefixes=[()]
        for j in range(1,8):
            pending=[]
            for p in prefixes:
                for q in fill(p,n-len(p),j):
                    if len(q)<n-1:
                        pending.append(q)
                    else:
                        for k in range(q[-1][0],8):
                            for e in (-1,1):
                                all_rows.add(tuple(sorted(q+((k,e),))))
            prefixes=pending
        exact={tuple(sorted(zip(L,s))) for L in multisets(range(1,8),n)
               for s in product((-1,1),repeat=n)
               if n==2 or (L[1]>1 and (L[0]>1 or s[0]<0))}
        assert all_rows==exact
        print("Signed lists through 7:",n,len(exact))


if __name__=="__main__":
    transfer_identities()
    separation()
    large_first()
    big_second()
    small_second()
    coverage()
    sweep()
    print("All independent checks passed.")
