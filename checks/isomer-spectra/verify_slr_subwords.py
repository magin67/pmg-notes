"""Exact checks for Subwords of the SLR Code and Coefficients of the Vertex Toponome.

Run with Python -B, NetworkX and SymPy. No outputs on disk or external data.
Transfer matrices come from the earlier recurrence note. Distances, path counts
and example polynomials are recomputed from actual edges, without the transfer.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product

import networkx as nx
import sympy as sp

from verify_boundary_transfer import J, laplacian
from verify_slr_code import graph, orbit
from verify_slr_toponome_recurrences import W, seed, t


def evaluate(q):
    """Integer evaluation of the five-state recurrence at t=q."""
    matrices = {a: M.subs(t, q) for a, M in W.items()}
    z = matrices["S"] * seed.subs(t, q)
    row = matrices["S"][0, :]
    return matrices, z, row


@lru_cache(None)
def system(q):
    matrices, z, row = evaluate(q)
    mat = {a: [tuple(map(int, r)) for r in M.tolist()] for a, M in matrices.items()}
    initial, final = tuple(map(int, z)), tuple(map(int, row))

    def dot(v, w):
        return sum(a*b for a, b in zip(v, w))

    @lru_cache(14000)
    def state(u):
        if not u:
            return initial
        x = state(u[:-1])
        return tuple(dot(r, x) for r in mat[u[-1]])

    @lru_cache(14000)
    def polynomial(u):
        return initial[0] if u is None else dot(final, state(u))

    return polynomial


def packed(width, length, factors=1, multiplier=1):
    # Hadamard: every coefficient is bounded by P(1) <= 4**(4*m+10).
    # In a difference of two nonnegative polynomials the larger bound suffices.
    assert multiplier*4**(factors*(4*length+10)) < 2**(width-1)
    return system(1 << width)


BITS = 224
BASE = 1 << BITS
P = packed(BITS, 9, 2)
at_five = system(5)


def coefficients(x, length):
    """Unpack signed coefficients, carrying after each digit."""
    result = []
    for _ in range(length):
        digit = x % BASE
        if digit > BASE//2:
            digit -= BASE
        result.append(digit)
        x = (x-digit) // BASE
    return result


def difference(P, v):
    return P(v)*P(v[1:-1] if len(v) > 1 else None) - P(v[1:])*P(v[:-1])


def local(v, j):
    # Phi agrees with Q-1 through degree j+1 since j >= 4.
    num = difference(P, v)
    assert num % BASE**j == 0
    a, b = coefficients(num // BASE**j, 2)
    den = P(v[1:])*P(v[:-1])
    return a, b - a*coefficients(den, 2)[1]


def geometry(v):
    """Delete the two outer caps. BFS from each of the two left terminals."""
    G, cores, _, edges = graph(v)
    assert (len(G), len(edges)) == (4*len(v)+10, 5*len(v)+11)
    assert nx.is_connected(G) and nx.is_bipartite(G)
    assert all(len(set(A) & set(B)) == 2 for A, B in zip(cores, cores[1:]))
    assert all(set(A).isdisjoint(B) for i, A in enumerate(cores)
               for B in cores[i+2:])
    left, right = cores[1][:2], cores[-1][:2]
    inner = G.subgraph(set().union(*cores[1:-1])).copy()
    assert len(inner) == 4*len(v)+2 and inner.size() == 5*len(v)+1
    assert inner.has_edge(*left) and inner.has_edge(*right)
    paths = {(a, b): list(nx.all_shortest_paths(inner, a, b))
             for a in left for b in right}
    d = min(len(group[0])-1 for group in paths.values())
    groups = [group for group in paths.values() if len(group[0]) == d+1]
    weight = {x: inner.degree(x) for x in inner}
    first = -sum(len(group)**2 for group in groups)
    second = sum(4 + sum(weight[x] for x in p) + sum(weight[x] for x in q)
                 for group in groups for p in group for q in group)
    return d, first, second


TABLE = {
    "L": (4, -1, 12), "S": (6, -2, 32), "LL": (6, -1, 18),
    "LS": (8, -1, 22), "LR": (8, -1, 24), "LLL": (8, -1, 24),
    "SS": (10, -2, 52), "LLS": (10, -1, 28), "LSL": (10, -1, 28),
    "LLR": (10, -1, 30), "LLLL": (10, -1, 30),
    "LSR": (12, -4, 136), "LRL": (12, -4, 136),
}


def classes(limit):
    for m in range(1, limit+1):
        for u in map("".join, product("SLR", repeat=m)):
            if u == min(orbit(u)):
                yield u


def shortest():
    total = 0
    small = set()
    for v in classes(9):
        d, a, b = geometry(v)
        turns = v.replace("S", "")
        c = sum(x != y for x, y in zip(turns, turns[1:]))
        assert d == len(v) + v.count("S") + c
        assert local(v, 2*d+2) == (a, b), (v, d, a, b)
        if d <= 4:
            small.add(v)
        total += 1
    assert small == {min(orbit(v)) for v in TABLE if TABLE[v][0] <= 10}
    for v, (j, a, b) in TABLE.items():
        assert local(v, j) == (a, b)
    print("Both geodesic coefficients:", total, "classes and", len(TABLE), "table entries")


def examples():
    # Coefficients of det(xI+L), in descending order, are the p_j.
    for u, v, j, delta in [
        ("SLLRRS", "LLLSSL", 10, -11), ("LLLLRLL", "LLLRRRL", 12, 6),
        ("LLRLLLLL", "LRRRLLLL", 12, 5), ("LRRLRL", "LRLLRL", 14, 4),
    ]:
        results = []
        for w in (u, v):
            G, _, _, edges = graph(w)
            M = laplacian(edges, len(G))
            p = list(map(int, (-M).charpoly().all_coeffs()))
            assert p == coefficients(P(w), len(p))
            assert (sp.eye(len(G))+5*M).det(method="domain-ge") == at_five(w)
            results.append(p)
        x, y = results
        assert x[:j] == y[:j] and x[j]-y[j] == delta
        print(u, v, "first index", j, x[j], y[j])


def logarithmic_formula():
    @lru_cache(None)
    def log(u):
        # j [t^j] log(P) via the logarithmic derivative, no rational rounding.
        p = coefficients(P(u), 15)
        r = [0]
        for j in range(1, 15):
            r.append(j*p[j] - sum(r[i]*p[j-i] for i in range(1, j)))
        return r

    @lru_cache(None)
    def weight(v):
        rows = (log(v), log(v[1:]), log(v[:-1]), log(v[1:-1] if len(v)>1 else None))
        return tuple(a-b-c+d for a, b, c, d in zip(*rows))

    total = 0
    for u in classes(8):
        m = len(u)
        occ = Counter(min(orbit(u[i:j])) for i in range(m) for j in range(i+1, m+1))
        pred = [(m+1)*v-m*w for v, w in zip(log(""), log(None))]
        for v, c in occ.items():
            pred = [s+c*a for s, a in zip(pred, weight(v))]
        assert pred == log(u)
        total += 1
    print("Logarithmic formula through degree 14:", total, "classes")


def size_certificate():
    """All vertices of the rational box, and the rank-one identities at t=5."""
    M, z, row = evaluate(5)
    L, S = M["L"], M["S"]
    K = sp.Matrix([[0, 0, 0, 0, 1], [0, 0, 1, 0, -6], [0, 1, 0, 0, -6],
                   [0, 0, 0, -2, 10], [1, -6, -6, 10, 11]])
    D = sp.Matrix([[0, 1, -1, 0, 0]])
    h = sp.Matrix([[1, -6, 5, 0, -5]])
    assert z.T*K == row and J*z == z
    assert J*L*J == M["R"] and J*S == S*J
    assert all(A.T*K == K*A for A in M.values())
    assert K*(sp.eye(5)-J) == -D.T*D
    assert K*(S-J*L) == 25*J*h.T*h

    b = (185, 255)
    bounds = [b, b, (120, 180), (22, 34)]
    corners = [sp.Matrix([1000, *v]) for v in product(*bounds)]
    for v in [z]+[A*q for A in M.values() for q in corners]:
        assert v[0] > 0
        assert all(lo*v[0] <= 1000*u <= hi*v[0] for u, (lo, hi) in zip(v[1:], bounds))
    for x in corners:
        assert 40*(h*x)[0] >= 9*x[0]
        for y in corners:
            scale = x[0]*y[0]
            assert 0 < (x.T*K*S*y)[0] < 828*scale
            assert 34*scale < 1000*(x.T*K*y)[0] < 69*scale
    for v in [L*z]+[L*A*q for A in M.values() for q in corners]:
        assert 14*v[0] < -1000*(D*v)[0] < 20*v[0]
    lo = Fraction(14, 1000)**2 / Fraction(69, 1000)
    hi = Fraction(20, 1000)**2 / Fraction(34, 1000)
    assert 25*lo/(1+hi) > 2*hi
    assert 25*25*Fraction(9, 40)**2/828 > 2*hi
    print("Pairing, reflection, invariant box and real bounds: OK")


def shift_certificate():
    """Second compound matrix and the ten initial congruences for the correction."""
    L = W["L"]
    pairs = list(combinations(range(5), 2))
    B = sp.Matrix([[L.extract(i, j).det().expand() for j in pairs] for i in pairs])
    assert B.subs(t, 0).is_zero_matrix and B.diff(t).subs(t, 0).is_zero_matrix
    C = (B/t**2).applyfunc(sp.cancel)
    C0 = C.subs(t, 0)
    assert C0*C0 == C0 and C0.rank() == 1
    assert (C0-sp.eye(10)).det() == 0
    f = packed(400, 13, factors=2, multiplier=185)
    x = 1 << 400
    for h in range(1, 11):
        u, v = "L"*(h+3), "L"*(h+1)+"R"
        delta = difference(f, u) - (1+20*x+164*x*x)*difference(f, v)
        j = 2*h+10
        assert delta % x**(j+1) == 7*x**j
    print("Correction 7: compound matrix and initial values verified")


def word(lengths):
    return "".join("LR"[i % 2]*n for i, n in enumerate(lengths))


def last_case():
    M, _, _ = evaluate(5)
    assert (M["L"]-sp.eye(5)).det() % 25 == 0
    assert M["R"].charpoly() == M["L"].charpoly()
    for n in range(4, 10):
        u = at_five(word((2, 1, n+1)))
        v = at_five(word((1, 3, n)))
        w = at_five(word((1, n, 3)))
        assert (u-v) % 5**16 == 5**14*(10 if n == 4 else 9)
        assert (u-w) % 5**16 == 5**14*(11 if n == 4 else 10)
    print("Exceptional carry: recurrence at 1 and initial values verified")


def first(p, q):
    """First index and signed difference predicted by the run counts."""
    assert p != q and sum(p) == sum(q)
    k = min((r for r in p+q if p.count(r) != q.count(r)), default=sum(p)+1)
    if len(p) == 2 or p[1] == q[1]:
        assert k <= sum(p)
        return 2*k+6, q.count(k)-p.count(k)
    if p[1] > q[1]:
        j, c = first(q, p)
        return j, -c
    h = p[1]
    if k <= h:
        return 2*k+6, q.count(k)-p.count(k)
    gap = p.count(h+1)-q.count(h+1)
    if gap != 1:
        return 2*h+8, 1-gap
    assert p[0] == h+1 and q[0] == h and min(q[1:]) >= h+2
    return 2*h+10, 8+q.count(h+2)-(4 if h == 1 else 1)


def check_pairs():
    nums = Counter()
    f = packed(320, 28)
    for m in range(2, 29):
        pairs = [(a, m-a) for a in range(1, m//2+1)]
        triples = [(a, b, m-a-b) for a in range(1, m) for b in range(1, m-a)
                   if a <= m-a-b]
        for group in (pairs, triples):
            for p, q in combinations(group, 2):
                k, a = first(p, q)
                diff = f(word(p))-f(word(q))
                assert diff % (1 << (320*(k+1))) == (a % (1 << 320)) << (320*k)
                value = at_five(word(p))-at_five(word(q))
                assert value and value % 5**(k+1) == a % 5 * 5**k
                nums[len(p)] += 1
                if a % 5 == 0:
                    nums["carry"] += 1
    print("Positions and values at 5, by run count:", dict(nums))


def single_longer_run():
    f = packed(640, 75)
    total = 0
    for b in range(3, 19):
        for a in range(1, 5):
            for h in range(1, 4):
                variants = []
                for i in range(1, (b+1)//2+1):
                    w = word([a]*(i-1)+[a+h]+[a]*(b-i))
                    variants.append((i, f(w), at_five(w)))
                for (i, x, u), (_, y, v) in combinations(variants, 2):
                    j = 6+2*i*(a+1)
                    left, right = 0, 1
                    for _ in range(i):
                        left, right = right, left+right
                    c = 1 if a >= 2 else right**2
                    assert (x-y) % (1 << (640*(j+1))) == c << (640*j)
                    assert (u-v) % 5**(j+1) == c % 5 * 5**j
                    total += 1
    print("Pairs with one longer run:", total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all exact checks are enabled.")
    examples()
    logarithmic_formula()
    shortest()
    shift_certificate()
    size_certificate()
    last_case()
    check_pairs()
    single_longer_run()
