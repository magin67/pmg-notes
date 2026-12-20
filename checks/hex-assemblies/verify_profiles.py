"""Arithmetic part of the proof for the bicyclic case, Python 3.10+.
Run without -O. No third-party packages, no input files.
See the accompanying note for the infinite ranges covered by each test.
"""
from functools import lru_cache
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from collections import Counter
from math import gcd

assert __debug__
if not __debug__:
    raise RuntimeError("Run without -O")

# Fixed-point logarithms. For u/v in [1/3,3] use the atanh series.
# The absolute error for ln is < 10000/SCALE, for log base 3 < ERR/SCALE.
SCALE = 10**400
ERR = 100000

def ln_scaled(u, v):
    assert u <= 3*v and v <= 3*u
    if u < v:
        return -ln_scaled(v, u)
    w = SCALE*(u-v)//(u+v)
    w2 = w*w//SCALE
    term, total = w, 0
    for i in range(750):
        total += term//(2*i+1)
        term = term*w2//SCALE
    return 2*total

LOG3 = ln_scaled(3, 1)
def log3_scaled(u, v):
    return SCALE*ln_scaled(u,v)//LOG3

ALPHA = log3_scaled(2, 1)

def denominator(exponent):
    u,v = ALPHA,SCALE
    p0,p,q0,q = 0,1,1,0
    while q < 10**exponent:
        a,r = divmod(u,v)
        u,v=v,r
        p0,p=p,a*p+p0
        q0,q=q,a*q+q0
    assert q < 10**(exponent+4) and gcd(p,q)==1
    assert q*(abs(q*ALPHA-p*SCALE)+q*ERR)<SCALE
    return q

def distance(q, y):
    w = q*y % SCALE
    return min(w,SCALE-w) - 2*q*ERR

def reduce_large():
    q0,q1,q2 = map(denominator, (82,105,140))
    X = Q(2,3)
    assert 120*X**520*q0 < Q(1,2)
    assert 120*X**700*q1 < Q(1,10**11)
    assert 120*X**1000*q2 < Q(1,10**11)
    assert 10**80+2 < q0//2 and (10**80+2)*10**11 < min(q1,q2)
    minus = {j:log3_scaled(3**j-2**j,3**j) for j in range(1,700)}
    plus = {j:log3_scaled(3**j+2**j,3**j) for j in range(1,520)}
    gap1 = min(distance(q1,z) for z in list(plus.values())+[minus[i] for i in range(2,520)])
    gap2 = min(distance(q2,minus[d]+minus[j]) for d in range(1,520)
               for j in range(d,700) if (d,j)!=(1,1))
    assert min(gap1,gap2)*10**10 > SCALE
    print("Logarithmic bounds: digits of q =",[len(str(q)) for q in (q0,q1,q2)],
          "gaps >=",[g*10**10//SCALE for g in (gap1,gap2)],"times 10^-10")

def reduce_small():
    # 32 <= b < 1000. Rounding x^d or x^j to zero for exponents >= b
    # changes the tested expression by <22*x^b. Use tolerance 70*x^b.
    twos = [2**i for i in range(1001)]
    threes = [3**i for i in range(1001)]
    tests=0
    for b in range(32,1000):
        q,p = threes[b],twos[b]
        num = 2*p
        # All values 1-x^j and 1+x^j with common denominator q;
        # last value stands for exponent infinity.
        step = [twos[j]*threes[b-j] for j in range(b)] + [0]
        low,high = q-70*p,q+70*p
        for t in range(b+1):
            den=threes[t]
            if not den<=3*num or num>11*den:
                continue
            tests+=1
            for z in step:
                if num*(q+z) < low*den: break
                assert num*(q+z) > high*den
            for d in range(1,b+1):
                m=num*(q-step[d])
                if m < low*den: continue
                if m*(q-step[d]) > high*den*q: break
                lo,hi=d,b
                while lo<hi:
                    mid=(lo+hi)//2
                    if m*(q-step[mid]) < low*den*q:
                        lo=mid+1
                    else:
                        hi=mid
                assert m*(q-step[lo]) > high*den*q
    print("Small logarithmic cases:",tests,"pairs (b,t)")

X,Y,R = Q(2,3),Q(1,3),Q(3,2)
@lru_cache(None)
def x(i):
    return X**i
@lru_cache(None)
def y(i):
    return Y**i
def coef(i,e):
    return x(i)+e*y(i)/4

# A profile is a tuple of 2 or 3 (length,sign) pairs.
# Its last length is allowed to be infinite when taking limits.
@lru_cache(None)
def limit(p):
    v=Q(9,4)-sum(coef(i,e) for i,e in p)
    if len(p)==2:
        (a,e),(b,d)=p
        v-=3*e*d*y(a+b)/4
    return v

@lru_cache(None)
def tail(p,h):
    if len(p)==1:
        return limit(p),-4*limit(p)/9,-h*limit(p)/9
    (a,e),(b,d)=p
    return (limit(p),-1+x(a+b)+e*d*y(a+b),
            h*(-Q(1,4)+e*y(a)*(x(b)-Q(3,4))+d*y(b)*(x(a)-Q(3,4))+3*e*d*y(a+b)/4))

def shifts(p,size):
    return sum(i for i,e in p)+(2 if size==2 else 0)

def signs(p,n,m):
    if not p and n==3 and m==1:
        return (-1,)
    return (1,-1) if not p or m>p[-1][0] or p[-1][1]==1 else (-1,)

def length(p):
    return tuple(i for i,e in p)

def profiles():
    stats=Counter()
    hits=set()
    # L_left-L_right=delta, so R^delta * P_left = P_right.
    def finish(p,q,m,n,k,l,delta,scale):
        # Unknown last lengths are i+u and j+u with u>=0.
        off=shifts(p,k)-shifts(q,l)-delta
        i=max(m,n-off)
        j=i+off
        if k==l and length(p)==length(q) and i==j:
            return
        stats["rays"]+=1
        for g,h in product((1,-1),repeat=2):
            A,B,C=tail(p,g)
            D,E,F=tail(q,h)
            z=(scale*A-D,scale*B*x(i)-E*x(j),scale*C*y(i)-F*y(j))
            den=z[0].denominator*z[1].denominator*z[2].denominator
            a,b,c=[int(v*den) for v in z]
            assert a or b or c, (p,q,i,j,g,h)
            u=0
            while True:
                if a and abs(a)>abs(b)+abs(c):break
                if not a and abs(b)>abs(c):break
                if not a and not b:break
                if a+b+c==0:
                    hit=tuple(sorted((p+((i+u,g),),q+((j+u,h),))))
                    hits.add(tuple(tuple(sorted(z,key=lambda t:(t[0],-t[1]))) for z in hit))
                a*=3;b*=2;u+=1
            stats["last"] = max(stats["last"],u)
    def visit(p,q,m,n,k,l,delta,scale):
        stats["nodes"]+=1
        kp,lq=k-len(p),l-len(q)
        if delta==0:
            if not p and not q and min(m,n)>=32:
                stats["large_min"]+=1
                return
            if len(p)==len(q)==1 and p[0][0]==q[0][0] and min(m,n)>=32:
                stats["large_second"]+=1
                return
        if kp==lq==1:
            finish(p,q,m,n,k,l,delta,scale)
            return
        if kp==1:
            m=max(m,shifts(q,l)+lq*n+delta-shifts(p,k))
        if lq==1:
            n=max(n,shifts(p,k)+kp*m-delta-shifts(q,l))
        A,B=scale*limit(p),limit(q)
        if A-6*scale*x(m)>B or B-6*x(n)>A:
            return
        # Same limit. One last exponent grows faster than all the
        # exponents on the opposite side can start. Compare deficits.
        if A==B:
            if kp==1 and lq>1 and 6*scale*x(shifts(q,l)+lq*n+delta-shifts(p,k))<x(n)/5:return
            if lq==1 and kp>1 and 6*x(shifts(p,k)+kp*m-delta-shifts(q,l))<scale*x(m)/5:return
        assert m<400 and n<400,(p,q,m,n,k,l,delta,A,B)
        if lq==1 or (kp>1 and scale*x(m)>=x(n)):
            for e in signs(p,k,m):
                visit(p+((m,e),),q,max(m,2) if k==3 else m,n,k,l,delta,scale)
            visit(p,q,m+1,n,k,l,delta,scale)
        else:
            for e in signs(q,l,n):
                visit(p,q+((n,e),),m,max(n,2) if l==3 else n,k,l,delta,scale)
            visit(p,q,m,n+1,k,l,delta,scale)
    for k,l in product((2,3),repeat=2):
        for d in range(6):
            visit((),(),1,1,k,l,d,R**d)
    print("Prefix proof:",dict(stats),"equalities:",hits)
    return hits

def big_minimum():
    # Bound for comparing three terms with different minima.
    # In the only delicate case the lists are (0,u,v) and (1,e,u+v-1-e)
    # with e=1 or 2 and u>=e+2. The cases u>=10 or v>=20
    # are certified by truncating the decreasing tails.
    for e in [1,2]:
        gap=x(1)+x(e)-1
        assert gap-2*x(10)>Q(1,1000)
        for u in range(e+2,10):
            assert abs(x(u)-gap)-x(20)>Q(1,1000)
            for v in range(u,20):
                assert abs(x(u)+x(v)-x(u+v-1-e)-gap)>Q(1,1000)
    # Comparing a pair with a triple: truncate exponents >=26 to infinity.
    w=[x(i) for i in range(1,26)]+[Q(0)]
    gap=min(abs(1-sum(t)) for t in combinations_with_replacement(w,3))
    assert gap-3*x(26)-x(33)>Q(1,1000)
    assert 8*x(32)<Q(1,1000)
    print("Different long minima: strict gap confirmed.")

if __name__=="__main__":
    big_minimum()
    reduce_large()
    reduce_small()
    HITS=profiles()
    assert HITS=={(((1,-1),(2,1),(4,1)),((2,1),(2,1),(3,-1)))}
    print("Arithmetic verification passed.")
