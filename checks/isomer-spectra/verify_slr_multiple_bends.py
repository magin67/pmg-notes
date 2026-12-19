"""Verify the recovery rules for two and three bends. Python 3.10+, SymPy.

Run python -B checks/isomer-spectra/verify_slr_multiple_bends.py.
All arithmetic is exact. A direct graph Laplacian supplies the reference
coefficients. The equations for each family are tested separately.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb

import sympy as sp

from verify_boundary_transfer import hexagon_transfers, J, laplacian, xi as x
from verify_slr_code import graph, canonical, EXIT

t, y = sp.symbols("t y")
_, raw, s1, _, _ = hexagon_transfers()
U = {ch: raw[j]*J for ch, j in EXIT.items()}
M = U['S']
r = M[0, :]
u = sp.Matrix([0, x-2, 0, -1, 1])
h = sp.Matrix([[1, 1-x, -1, 0, x]])
e = sp.Matrix([0, 1, -1, 0, 0])
delta = sp.Poly((x-2)**2, x)
a0 = x**4-10*x**3+32*x**2-36*x+12
b0 = 2*x**4-20*x**3+68*x**2-88*x+38
quartic = y**4-a0*y**3+b0*y**2-a0*y+1


def arm_data(last):
    # Positive distances count edges of the core path. Position zero is unused.
    B, C = [None], [None]
    col, other, row = s1, J*u, r
    for j in range(1, last+1):
        B.append(sp.Poly(-(h*col)[0], x))
        C.append(sp.Poly((h*other)[0], x))
        assert sp.Poly(-(row*u)[0], x) == B[j]
        assert B[j].degree() == 4*j+1 and B[j].LC() == 1
        col, other, row = (M*col).expand(), (M*other).expand(), (row*M).expand()
    return B, C


def proof_checks():
    assert J*s1 == s1 and M*J == J*M and M*e == e and e.T*M == e.T and J*e == -e
    assert U['R'] == J*U['L']*J and all(r == p[0, :] for p in U.values())
    assert (M-U['L']-u*h-e*e.T).expand() == sp.zeros(5)
    assert (u-J*u).expand() == (x-2)*e and (h*e)[0] == 2-x and (e.T*u)[0] == x-2
    W = sp.Matrix([[1,0,0,0],[0,1,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
    reduced = (M*W)[[0,1,3,4], :]
    assert (M*W-W*reduced).expand() == sp.zeros(5, 4)
    assert sp.expand(reduced.charpoly(y).as_expr()-quartic) == 0
    assert sp.expand(M.charpoly(y).as_expr()-(y-1)*quartic) == 0
    for l, m in product((0, 1), repeat=2):
        hv, uv = (h if m else h*J), (u if l else J*u)
        assert sp.Poly((hv*e*e.T*uv)[0], x) == -(2*l-1)*(2*m-1)*delta


def verify_series(B, C):
    # t stands for 1/xi only in this function. Y=t^4*lambda.
    D = sp.Poly(sp.cancel(t**16*quartic.subs({x:1/t, y:y/t**4})), t, y).as_dict()
    Y = sp.Poly(1, t)
    for k in range(1, 17):
        powers = [Y**j for j in range(5)]
        c = -sum(a*powers[j].nth(k-i) for (i,j),a in D.items() if i <= k)
        Y += sp.Poly(c*t**k, t)
    assert [Y.nth(j) for j in range(8)] == [1,-10,32,-36,10,0,-4,-24]
    def residual(seq, j, lo, hi):
        # Coefficients in xi of seq[j+1] - lambda*seq[j].
        assert seq[j].degree()+4-lo <= Y.degree()
        def coefficient(d):
            return seq[j+1].nth(d)-sum(Y.nth(k)*seq[j].nth(d-4+k)
                                        for k in range(17) if d-4+k >= 0)
        assert all(coefficient(k) == 0 for k in range(hi+1, 4*j+10))
        return [coefficient(k) for k in range(hi, lo-1, -1)]
    for j in range(1, 4):
        assert residual(B, j, 2, 5) == [1,-10,2*j*j+4*j+35,-8*j*j-18*j-50]
    for j in range(1, 5):
        d = j*j-2
        assert residual(C, j, 3, 4) == [d,4-8*d]
    assert B[1] == sp.Poly(x*(x*x-5*x+5)**2, x) and C[1] == sp.Poly(2, x)
    j = sp.Symbol("j")
    F = 1+(2*j*j+4*j)*t**2+(12*j*j+22*j)*t**3
    b = 1-10*t+35*t**2-50*t**3
    assert sp.series(F*b,t,0,4).removeO().expand() == (
        1-10*t+(2*j*j+4*j+35)*t**2-(8*j*j+18*j+50)*t**3).expand()
    assert sp.series((1-2*t)**4/Y.as_expr(),t,0,2).removeO() == 1+2*t


@lru_cache(maxsize=256)
def direct(word):
    g, cores, _, edges = graph(word)
    n = len(g)
    assert n == 4*len(cores)+2 and len(edges) == 5*len(cores)+1
    for i, face in enumerate(cores):
        assert len(set(face)) == 6
        if i:
            k = EXIT[word[i-2]] if i > 1 else 0
            assert face[:2] == cores[i-1][k:k+2][::-1]
            for j in range(i):
                assert set(face).intersection(cores[j]) == (set(face[:2]) if i == j+1 else set())
    coeff = laplacian(edges, n).charpoly().all_coeffs()
    assert coeff[-1] == 0 and coeff[-2] != 0
    return sp.Poly.from_list(coeff, gens=x)


def candidates(N, bends):
    """Output one interior word per orbit, plus its positive lengths and flags."""
    if bends == 2:
        for a in range(1, N-2):
            for c in range(a, N-1-a):
                g = N-1-a-c
                for f in (0, 1):
                    w = 'S'*(a-1)+'L'+'S'*(g-1)+('L' if f else 'R')+'S'*(c-1)
                    yield w, (a, c, g, f)
    elif bends == 3:
        for a in range(1, N-3):
            for c in range(a, N-2-a):
                for g in range(1, N-1-a-c):
                    k = N-1-a-c-g
                    for l, m in product((0, 1), repeat=2):
                        if a == c and (g, l) > (k, m):
                            continue
                        w = ('S'*(a-1)+('L' if l else 'R')+'S'*(g-1)+'L'
                             +'S'*(k-1)+('L' if m else 'R')+'S'*(c-1))
                        yield w, (a, c, g, k, l, m)
    else:
        raise ValueError("use 2 or 3 bends")


def deviation(data, s, B, C):
    def R(j, f):
        return C[j]-int(f)*delta
    a, c, g = data[:3]
    outer = -B[a]*B[s-a]-B[c]*B[s-c]
    if len(data) == 4:
        return outer+B[a]*B[c]*R(g, data[3])
    k, l, m = data[3:]
    return (outer-(B[a+g]-B[a]*R(g,l))*(B[c+k]-B[c]*R(k,m))
            +B[a]*B[c]*R(g+k, l != m))


def counts(data):
    a, c, g = data[:3]
    if len(data) == 4:
        return {i: ((a==i)+(c==i), int(g==i), data[3]*(g==i), 0, 0, 0)
                for i in {a,c,g}}
    k, l, m = data[3:]
    return {i: ((a==i)+(c==i), (g==i)+(k==i), l*(g==i)+m*(k==i),
                (a+g==i)+(c+k==i), l*(a+g==i)+m*(c+k==i),
                g*g*(a+g==i)+k*k*(c+k==i)) for i in {a,c,g,k,a+g,c+k}}


def first(left, right):
    """First index and signed difference of the *vertex* coefficients."""
    L, R = counts(left), counts(right)
    for i in sorted(L.keys() | R.keys()):
        E,H,I,T,J,V = (a-b for a,b in zip(L.get(i, (0,)*6), R.get(i, (0,)*6)))
        if not any((E,H,I,T,J,V)):
            continue
        assert abs(V) < i*i
        if I != J:
            return 4*i+2, J-I, 1
        p = min(left[:2])
        correction = J*(2*p*p+4*p-int(i-p == 1))
        X = E-T+V-(i*i-2)*H+correction
        Y = 2*(V-i*i*H+correction-J*p)
        if X:
            return 4*i+4, X, 2
        assert Y != 0
        return 4*i+5, -Y, 3
    raise AssertionError((left, right))


def recover(poly):
    """Return one full code for a vertex toponome with 2 or 3 bends, else None."""
    P = sp.Poly(poly, t)
    if P.is_zero or P.degree() < 17 or P.degree()%4 != 1:
        return None
    n = P.degree()+1
    N = (n-2)//4
    straight = direct('S'*(N-2))
    b = straight.nth(n-4)-P.nth(4)
    if b not in (2, 3):
        return None
    target = sp.Poly.from_list([(-1)**j*P.nth(j) for j in range(n+1)], gens=x)
    B,C = arm_data(N)
    for w, data in candidates(N, int(b)):
        if target-straight == deviation(data, N-1, B, C):
            return 'S'+w
    return None


def exhaustive(N, bends):
    for positions in combinations(range(N-2), bends):
        for letters in product('LR', repeat=bends):
            w = ['S']*(N-2)
            for i, ch in zip(positions, letters):
                w[i] = ch
            yield canonical(''.join(w))


def check_cases(bends, last, B, C):
    cases = 0
    rows = Counter()
    for N in range(bends+2, last+1):
        group = {}
        words = set()
        straight = direct('S'*(N-2))
        for w, data in candidates(N, bends):
            assert canonical(w) not in words
            words.add(canonical(w))
            p = direct(w)
            assert p-straight == deviation(data,N-1,B,C), (N,w)
            co = tuple((-1)**j*int(k) for j,k in enumerate(p.all_coeffs()))
            assert straight.nth(4*N-2)-co[4] == bends
            for other, prev in group.items():
                j,d,row = first(data,other)
                ix = next(k for k,(a,b) in enumerate(zip(co,prev)) if a!=b)
                assert (j,d) == (ix,co[ix]-prev[ix]), (N,data,other)
                rows[row] += 1
            cases += 1
            group[data] = co
        assert words == set(exhaustive(N,bends))
        if bends == 3:
            assert len(group) == 2*comb(N-2,3)+(N%2)*((N-3)//2)
        else:
            assert len(group) == comb(N-2,2)+(N-2)//2
    print(bends, "bends through N =", last, "classes:", cases,
          "pairs:", sum(rows.values()), "by row:", dict(sorted(rows.items())),flush=True)


def examples():
    def P(w):
        return sp.Poly.from_list([(-1)**j*c for j,c in
                                 enumerate(direct(w).all_coeffs())][::-1], gens=t)
    assert [P(w).nth(9) for w in ('LSR','SLR')] == [451230320,451230322]
    assert [P(w).nth(6) for w in ('LLL','LLR','RLR')] == [9049502,9049503,9049504]
    assert [P(w).nth(13) for w in ('RSLRS','RLSRS')] == [2424116513932,2424116513930]
    for w in ('LSR','SLR','RSLRS','RLSRS'):
        assert canonical(recover(P(w))[1:]) == canonical(w)
        assert recover(P(w)+t**14) is None
    for g in range(1, 7):
        a,b = ['L'+'S'*(g-1)+ch for ch in 'LR']
        assert P(a).nth(4*g+2)-P(b).nth(4*g+2) == -1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    proof_checks()
    B,C = arm_data(12)
    verify_series(B,C)
    examples()
    print("Transfer, series, examples and recovery checked.", flush=True)
    for bends in (2,3):
        check_cases(bends,12,B,C)
