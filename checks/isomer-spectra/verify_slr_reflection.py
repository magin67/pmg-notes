"""Check the two-bend gap, suffix reflection and extremal vertex toponomes.

Run python -B checks/isomer-spectra/verify_slr_reflection.py with NetworkX
and SymPy. Words omit the marker. In sweep() and direct() a, b, c count
straight letters, so the distances of the two-bend note are a+1, b+1, c+1.
No files are written. Use exact integers except for the rounding example.
"""
from functools import lru_cache
from itertools import product

import networkx as nx
import sympy as sp

from verify_slr_toponome_recurrences import W, seed, t
from verify_slr_code import graph
from verify_boundary_transfer import laplacian


def dot(row, x):
    return sum(u*v for u, v in zip(row, x))


def mv(M, x):
    return tuple(dot(row, x) for row in M)


def vm(x, M):
    return tuple(dot(x, col) for col in zip(*M))


def sweep(limit):
    # Integer transfer from the recurrence of the vertex toponome. Evaluate
    # each orientation separately, before computing any differences.
    mats = {k: tuple(tuple(map(int, r)) for r in v.subs(t, 1).tolist())
            for k, v in W.items()}
    S, L, R = (mats[k] for k in "SLR")
    z0 = mv(S, tuple(map(int, seed.subs(t, 1))))
    row = S[0]
    states, rows = [z0], [row]
    for _ in range(limit):
        states.append(mv(S, states[-1]))
        rows.append(vm(rows[-1], S))
    end = [(vm(x, L), vm(x, R)) for x in rows]
    arm = [0]+[x[0]-x[1]-x[4] for x in states]
    assert arm[1:4] == [121, 10913, 966948]
    values = {N: set() for N in range(4, limit+1)}
    rounded = {N: set() for N in values}
    gaps = {}
    first_float_tie = limit+1
    for a in range((limit-4)//2+1):
        x = mv(L, states[a])
        for b in range(limit-3-2*a):
            for c in range(a, limit-3-a-b):
                N = a+b+c+4
                p, q = (dot(r, x) for r in end[c])
                assert p != q and p not in values[N] and q not in values[N]
                values[N].update((p, q))
                for y in (p, q):
                    if float(y) in rounded[N]:
                        first_float_tie = min(first_float_tie, N)
                    rounded[N].add(float(y))
                # Get the one-bend loss from the shorter chain of a+c+3 hexagons.
                straight = dot(row, states[a+c+1])
                bent = dot(rows[c], mv(L, states[a]))
                assert (q-p) == 9*(straight-bent) == 9*arm[a+1]*arm[c+1] > 0
                assert gaps.setdefault(q-p, (a, c)) == (a, c)
                if a == c == 0 and b == 7:
                    assert float(p) == float(q)
                    print("N=11:", p, q, "gap", q-p)
            x = mv(S, x)
    if limit == 110:
        assert sum(map(len, values.values())) == 212850 and len(gaps) == 2916
        assert first_float_tie == 11
    assert all(len(xs) == 2*((N-2)**2//4) for N, xs in values.items())
    print("N=4..%d: %d classes, no within-length ties" % (limit, sum(map(len, values.values()))))
    print("First binary64 tie at N =", first_float_tie)
    print("Unordered arm pairs distinguished by the gap alone:", len(gaps))


@lru_cache(None)
def Q(w):
    G, faces, _, edges = graph(w)
    n = G.number_of_nodes()
    assert (n, len(edges)) == (4*len(w)+10, 5*len(w)+11)
    assert nx.is_connected(G)
    for i, f in enumerate(faces):
        for j in range(i):
            common = set(f) & set(faces[j])
            if j == i-1:
                assert len(common) == 2 and G.has_edge(*common)
            else:
                assert not common
    return (-laplacian(edges, n)).charpoly(z).as_poly(z)

z = sp.Symbol("z")


def direct():
    total = 0
    for a, b, c in [(0, i, 0) for i in (0, 1, 2, 3, 7)]+[
        (0, 2, 1), (1, 0, 1), (1, 1, 2), (1, 3, 2), (2, 1, 2), (2, 2, 3)]:
        A, C = a+1, c+1
        left = "S"*a+"L"+"S"*b
        gap = Q(left+"R"+"S"*c)-Q(left+"L"+"S"*c)
        loss = Q("S"*(a+c+1))-Q("S"*a+"L"+"S"*c)
        assert gap == loss*sp.Poly((z+2)**2, z)
        if A == C == 1:
            assert gap == sp.Poly(z**2*(z+2)**2*(z*z+5*z+5)**4, z)
        assert gap.degree() == 4*(A+C)+4
        assert gap.LC() == 1 and gap.nth(0) == gap.nth(1) == 0
        assert all(gap.nth(k) > 0 for k in range(2, gap.degree()+1))
        total += 1
    print("Polynomial gap against one-bend loss on directly assembled graphs:", total)


def seam_test():
    """Build each open fragment by edges, omitting the closing hexagon."""
    def minors(u):
        # graph() appends the last hexagon. Its entry is reversed.
        G, cores, _, edges = graph(u)
        right, left = cores[-1][:2]
        n = len(G) - 4
        part = {e: weight for e, weight in edges.items() if max(e) < n}
        assert len(part) == 5*len(u)+6 and n == 4*len(u)+6
        L = laplacian(part, n)
        return ((-L.minor_submatrix(left, left)).charpoly(z).as_poly(z)
                - (-L.minor_submatrix(right, right)).charpoly(z).as_poly(z))

    mirror = str.maketrans("LR", "RL")
    for u, v in [("L", "LL"), ("LR", "RSL"), ("SRL", "RLS"), ("LSR", "LR")]:
        f = minors(u)
        h = minors(v[::-1])
        for g in (0, 1, 2):
            w = u + "S"*g
            assert minors(w) == f
            assert Q(w+v.translate(mirror))-Q(w+v) == f*h
    print("Direct seam minors and determinants: 12 reflections with 3 or 4 bends")


def examples():
    def check_table(w, total, **coefficients):
        poly = Q(w)
        assert poly.eval(1) == total, w
        for key, value in coefficients.items():
            assert poly.nth(poly.degree()-int(key[1:])) == value, w

    check_table("SLSLS", 153155122867896)
    check_table("SLSRS", 153156194710017)
    check_table("SSS", 19759932457)
    check_table("SLS", 19640838888)
    assert Q("SLSRS").eval(1)-Q("SLSLS").eval(1) == 9*10913**2 == 1071842121
    assert Q("SSS").eval(1)-Q("SLS").eval(1) == 119093569
    assert Q("SSS").eval(1) < 210*119093569 and 120*119093569 < Q("SSS").eval(1)
    check_table("L"+"S"*7+"L", 9428295370159201870215)
    check_table("L"+"S"*7+"R", 9428295370159202001984)
    edge = Q("LR")-Q("LL")
    assert [int(edge.nth(i)) for i in range(12, 1, -1)] == [
        1, 24, 254, 1560, 6155, 16300, 29350, 35500, 27625, 12500, 2500]
    assert edge.eval(1) == 131769
    check_table("LSLL", 1718212826520, p6=31428623, p10=12079731824, p24=34824231)
    check_table("LSRR", 1718225501391, p6=31428623, p10=12079731825, p24=34855331)
    check_table("LSRL", 1719272446389, p6=31428624)
    check_table("LLLL", 1705952988831, p4=430791, p5=4172446, p6=31427455)
    check_table("LRLR", 1709242570740, p4=430791, p5=4172446, p6=31427458)
    check_table("SSSS", 1750195109835, p4=430795, p5=4172646, p6=31432122)
    d = Q("LSRR")-Q("LSLL")
    assert d == Q("LRR")-Q("LLL") and d.eval(1) == 12674871
    assert d.degree() == 16 and all(d.nth(i)>0 for i in range(2, 17))
    assert d.nth(1) == d.nth(0) == 0
    assert (Q("LSRL")-Q("LSLL")).degree() == 20
    print("All numerical examples independently verified from graph Laplacians")


def sign_identity():
    # Eliminate the old interior before attaching the new five-edge path.
    # alpha,beta,-delta are entries of the Schur complement at (a,b).
    a, b, d = sp.symbols("alpha beta delta")
    X = sp.zeros(6)
    X[0, 0], X[1, 1] = b+1, a+1
    X[0, 1] = X[1, 0] = -d
    for i in range(2, 6):
        X[i, i] = z+2
    for i in range(1, 6):
        X[i, (i+1)%6] = X[(i+1)%6, i] = -1
    def D(i):
        return X.minor_submatrix(i, i).det(method="domain-ge")
    # Direction L compares v2 and v3. S compares v3 and v4.
    # Paths left after deleting an output vertex, split at the entry edge.
    K1 = z+2
    K2 = K1**2-1
    K3 = K1*K2-K1
    A, B = a+1, b+1
    assert sp.expand(D(3)-((K2*B-K1)*(K1*A-1)-d*d*K2*K1)) == 0
    assert sp.expand(D(4)-((K2*A-K1)*(K1*B-1)-d*d*K2*K1)) == 0
    assert sp.expand(D(2)-((K3*B-K2)*A-d*d*K3)) == 0
    DL = D(2)-D(3)
    assert sp.expand(D(3)-D(4)-(b-a)) == 0
    assert sp.expand(D(4)-D(5)+DL.xreplace({a:b, b:a})) == 0
    H = a*b-d*d-z*b-z
    assert sp.expand(DL+(z+2)*H-(z+1)*(b-a)) == 0
    p, q, w = sp.symbols("p q w")
    subst = {a:z+2-p, b:z+2-q, d:1+w}
    U, V = 1-p-w, 1-q-w
    F = (1-p)*(1-q)-w*w
    assert sp.expand(-DL.subs(subst) - ((z+2)*(F+z*w)+(z+1)*(z+3)*U+V)) == 0
    # Verify the same rows with the independent transfer of the vertex toponome.
    J = sp.eye(5)
    J.row_swap(1, 2)
    e = sp.Matrix([0, 1, -1, 0, 0])
    K = sp.Matrix([[0,0,0,0,1], [0,0,1,0,-1-t], [0,1,0,0,-1-t],
                  [0,0,0,-2,2*t], [1,-1-t,-1-t,2*t,1+2*t]])
    assert all((M.T*K-K*M).expand() == sp.zeros(5) for M in W.values())
    assert (K*(sp.eye(5)-J)) == -e*e.T
    assert (e.T*W['S']).expand() == t**4*e.T
    assert (W["R"]-J*W["L"]*J).expand() == sp.zeros(5)
    assert ((W["S"]*seed).T*K-W["S"][0,:]).expand() == sp.zeros(1,5)
    row = (e.T*W["L"]).subs(t, 1/z) * sp.diag(z**3,z**4,z**4,z**4,z**5)
    assert sp.expand((row*sp.Matrix([a*b-d*d,b,a,d,1]))[0]-DL) == 0
    # On a common ordered seam swap one summand's two boundary vertices.
    c, f, b12 = sp.symbols("gamma phi eta")
    A = sp.Matrix([[a, -d], [-d, b]])
    B = sp.Matrix([[c, -b12], [-b12, f]])
    edge = sp.Matrix([[z+1, -1], [-1, z+1]])
    swap = sp.Matrix([[0, 1], [1, 0]])
    assert sp.expand((A+swap*B*swap-edge).det()-(A+B-edge).det()-(b-a)*(f-c)) == 0
    # Convert to det(zI+L). Signs here are cofactor signs, not unsigned minors.
    H = sp.diag(1, 1/z, 1/z, 1/z, 1/z**2)
    R = {c: (z**4*H*M.subs(t, 1/z)*H.inv()).applyfunc(sp.cancel)
         for c, M in W.items()}
    v = (z**6*H*(W["S"]*seed).subs(t, 1/z)).applyfunc(sp.cancel)
    Kz = sp.Matrix([[0,0,0,0,1], [0,0,1,0,-1-z], [0,1,0,0,-1-z],
                    [0,0,0,-2,2], [1,-1-z,-1-z,2,z*(z+2)]])
    assert Kz*e == -e and R["S"]*e == e
    assert (v.T*Kz-R["S"][0,:]).expand() == sp.zeros(1,5)
    assert all((M.T*Kz-Kz*M).expand() == sp.zeros(5) for M in R.values())
    assert (J*R["L"]*J-R["R"]).expand() == sp.zeros(5)
    print("Exact symbolic sign formula, seam minors and pairing in both conventions: OK")


def orientation_sweep(nmax):
    # All words of length <= nmax-2, no symmetry reduction. A packed polynomial
    # is exact since each p_j <= P(1) <= 4**n (Hadamard, maximum degree 3).
    width = 2*(4*nmax+2)+3
    base = 1 << width
    assert 4**(4*nmax+2) < base//2
    mats = {k: tuple(tuple(map(int, r)) for r in v.subs(t, base).tolist())
            for k, v in W.items()}
    row = mats["S"][0]
    z0 = mv(mats["S"], tuple(map(int, seed.subs(t, base))))
    @lru_cache(None)
    def state(w):
        return z0 if not w else mv(mats[w[-1]], state(w[:-1]))
    @lru_cache(None)
    def P(w):
        return dot(row, state(w))
    def asym(w):
        x = state(w)
        return x[1]-x[2]
    def check(x, low, high):
        assert x > 0 and x % (1 << (width*low)) == 0
        x >>= width*low
        assert x % base == 1
        for _ in range(high-low+1):
            assert 0 < x % base < base//2
            x >>= width
        assert x == 0
    mirror = str.maketrans("LR", "RL")
    cnt = num = minima = 0
    for m in range(1, nmax-1):
        n = 4*m+10
        for w in map("".join, product("SLR", repeat=m)):
            if m >= 2 and w not in ("L"*m, "R"*m):
                gap0 = P(w) - P("L"*m)
                for j in range(6, n-1):
                    assert 0 < (gap0 >> (width*j)) % base < base//2
                minima += 1
            loc = [i for i, letter in enumerate(w) if letter != "S"]
            if not loc:
                continue
            if loc[-1] == m-1:
                # Deleting one terminal vertex gives a minor, bounded by the
                # product of diagonal entries as well.
                check(asym(w) * (1 if w[-1]=="R" else -1), 3, 4*m+4)
                num += 1
            for i, j in zip(loc, loc[1:]):
                k = j-i-1
                flip = w[:j]+w[j:].translate(mirror)
                gap = P(flip)-P(w)
                assert gap == base**(4*k)*asym(w[:i+1])*asym(w[j:][::-1])
                check(gap*(1 if w[i]==w[j] else -1), 4*k+6, n-2)
                cnt += 1
    print("Strict coefficient minima for p_6 through p_(n-2):", minima, "competing words")
    print("Signs and full coefficient ranges through N=%d: %d end minors and %d suffix reflections" %
          (nmax, num, cnt))


def all_extrema(nmax):
    """Compare full coefficient vectors directly, grouped by the bend positions."""
    width = 2*(4*nmax+2)+3
    base = 1 << width
    assert 4**(4*nmax+2) < base//2
    mats = {k: tuple(tuple(map(int, r)) for r in v.subs(t, base).tolist())
            for k, v in W.items()}
    row = mats["S"][0]
    z0 = mv(mats["S"], tuple(map(int, seed.subs(t, base))))

    @lru_cache(None)
    def state(w):
        return z0 if not w else mv(mats[w[-1]], state(w[:-1]))

    @lru_cache(None)
    def coefficients(w):
        p = dot(row, state(w))
        return [(p >> (width*j)) % base for j in range(4*len(w)+10)]

    total = 0
    for m in range(2, nmax-1):
        low, high = coefficients("L"*m), coefficients("S"*m)
        for w in map("".join, product("SLR", repeat=m)):
            loc = [j for j, c in enumerate(w) if c != "S"]
            same, alt = ["S"]*m, ["S"]*m
            for r, j in enumerate(loc):
                same[j], alt[j] = "L", "LR"[r % 2]
            lo, hi = coefficients("".join(same)), coefficients("".join(alt))
            p = coefficients(w)
            pairs = [(w[a] == w[b], 4*(b-a)+2) for a, b in zip(loc, loc[1:])]
            lower = min((d for equal, d in pairs if not equal), default=len(p))
            upper = min((d for equal, d in pairs if equal), default=len(p))
            assert p[:4] == high[:4] == low[:4] and p[-1] == high[-1] == low[-1]
            for j in range(4, len(p)-1):
                assert low[j] <= lo[j] <= p[j] <= hi[j] <= high[j]
                assert (p[j] == high[j]) == (not loc)
                assert (p[j] == low[j]) == (len(loc)==m and (j<6 or len(set(w))==1))
                assert (p[j] > lo[j]) == (j >= lower)
                assert (p[j] < hi[j]) == (j >= upper)
            total += 1
    print("All coefficient extrema, including ties at fixed positions:", total, "words")


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("Enable assertions")
    sign_identity()
    examples()
    sweep(110)
    seam_test()
    direct()
    orientation_sweep(10)
    all_extrema(10)
