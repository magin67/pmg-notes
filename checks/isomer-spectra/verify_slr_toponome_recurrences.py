"""Exact checks for the two toponome recurrences. Run with Python -B and SymPy.

The checks use the series graph constructor (NetworkX) and compare with
full Laplacians, edge-subset enumeration and the original spectral transfer.
No file is written. The argument u of vertex() is the interior word.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, prod

import networkx as nx
import sympy as sp

from verify_boundary_transfer import J, hexagon_transfers, laplacian, passport, xi
from verify_slr_bends import steps
from verify_slr_code import EXIT, graph

t = sp.Symbol("t")
h = 1 + 2*t
p5 = (1 + 5*t + 5*t**2)**2
seed = sp.Matrix([h, 1+t, 1+t, t, 1])


def vector(n):
    """F_0 is the extra starting edge. A hexagonal chain has n >= 1 cores."""
    f, g = 1+t, (1+t)**6-t**6
    a = (1+t)**5-t**5+t**4
    for _ in range(n):
        f, g = g, sp.expand(a*g-t**4*(1+t)**4*f)
    return sp.Poly(f, t)


def transfers():
    """Build the three 5 by 5 matrices from the path continuants in the note."""
    U = [sp.Integer(1), h]
    for _ in range(3):
        U.append(sp.expand(h*U[-1]-t**2*U[-2]))
    V = [t] + [sp.expand(t*U[i]-t**2*U[i-1]) for i in range(1, 5)]
    def cut(i, j):
        return sp.Matrix([[U[i]*U[j], V[i]*U[j], U[i]*V[j], 0, V[i]*V[j]]])
    assert sp.expand(U[4]-(1+3*t+t*t)*(1+5*t+5*t*t)) == 0
    assert sp.expand(V[4]-t*(1+t)*(1+6*t+9*t*t+t**3)) == 0
    c = t**2*h*(1+4*t+2*t**2)
    assert sp.expand(c-t**2*U[4]+2*t**3*U[3]-t**4*U[2]) == 0
    first = sp.Matrix([[U[4], V[4], V[4], -2*t**5, c]])
    out = {}
    for i, letter in enumerate("LSR"):
        last = cut(i, 2-i)
        d = t*last + sp.Matrix([[0, 0, 0, t**4, 0]])
        out[letter] = sp.Matrix.vstack(first, cut(i, 3-i), cut(i+1, 2-i), d, last).expand()
    return out


W = transfers()


def vertex(u):
    """None denotes one hexagon. An empty interior word denotes two."""
    state = (W['S']*seed).expand()
    for ch in ('' if u is None else u+'S'):
        state = (W[ch]*state).expand()
    return sp.Poly(state[0], t)


def recognize(Q, kind="P"):
    """Whether Q belongs to the F or P family; no assumption of uniqueness."""
    if kind not in {"F", "P"}:
        raise ValueError("use F for the vector or P for the vertex toponome")
    Q = sp.Poly(Q, t)
    if Q.is_zero or Q.nth(0) != 1 or Q.degree() < 5 or Q.degree() % 4 != 1:
        return False
    N = (Q.degree()-1)//4
    if kind == "F":
        return Q == vector(N)
    if N == 1:
        return Q == vertex(None)
    if Q.nth(1) != 10*N+2:
        return False
    b = vertex('S'*(N-2)).nth(4)-Q.nth(4)
    if not b.is_Integer or not 0 <= b <= N-2:
        return False
    for positions in combinations(range(N-2), int(b)):
        for letters in product("LR", repeat=int(b)):
            word = ["S"]*(N-2)
            for i, letter in zip(positions, letters):
                word[i] = letter
            if Q == vertex("".join(word)):
                return True
    return False


def check_transfers():
    # Input a=v1, b=v0. Use the actual path order a,v2,v3,v4,v5,b.
    alpha, beta, delta = sp.symbols("alpha beta delta")
    Q = sp.diag(alpha+t, h, h, h, h, beta+t)
    Q[0, 5] = Q[5, 0] = -delta
    for j in range(5):
        Q[j, j+1] = Q[j+1, j] = -t
    old = sp.Matrix([alpha*beta-delta**2, beta, alpha, delta, 1])
    _, T, initial, _, _ = hexagon_transfers()
    # H(t) = -t M(-1/t). The sizes of the minors are n,n-1,n-1,n-1,n-2.
    scale = sp.diag(t**2, -t, -t, -t, 1)
    for i, letter in enumerate("LSR"):
        direct = passport(Q, (i+1, i+2))
        assert (W[letter]*old-direct).expand() == sp.zeros(5, 1)
        assert W[letter].subs(t, 1) == steps[letter]
        U = T[EXIT[letter]]*J
        assert (W[letter]-t**4*scale*U.subs(xi, -1/t)*scale.inv()).applyfunc(sp.cancel) == sp.zeros(5)
    assert J*W['L']*J == W['R'] and J*W['S']*J == W['S']
    s1 = (W['S']*seed).expand()
    assert (s1-t**4*scale*initial.subs(xi, -1/t)).applyfunc(sp.cancel) == sp.zeros(5, 1)
    assert all((M*seed).expand() == s1 for M in W.values())
    assert s1.subs(t, 1) == sp.Matrix([320, 144, 144, 56, 55])
    expected = {'L': [28435, 12331, 12694, 4763, 4707],
                'S': [28435, 12694, 12694, 4884, 4828],
                'R': [28435, 12694, 12331, 4763, 4707]}
    for ch in W:
        assert (W[ch]*s1).subs(t, 1) == sp.Matrix(expected[ch])
    diff = (W['S']-W['L'])*s1
    assert (diff-t**3*p5*sp.Matrix([0, h, 0, t, 1])).expand() == sp.zeros(5, 1)
    assert sp.expand((W['S'][0,:]*diff)[0]-t**4*p5**2) == 0
    assert sp.expand((W['S'][0,:]*sp.Matrix([0,h,0,t,1]))[0]-t*p5) == 0


def check_vector_step():
    H = (1+t)**4
    M = sp.Matrix([[t*H+(1-t)*t**4, t*H], [H-t**4, H]])
    assert sp.expand(M.trace()-((1+t)**5-t**5+t**4)) == 0
    assert sp.expand(M.det()-t**4*H) == 0
    for i in (1, 2, 3):
        for state in range(2):
            col = [0, 0]
            for mask in range(32):
                g = nx.Graph()
                g.add_nodes_from(range(6))
                if state == 0:
                    g.add_edge(0, 5)
                for j in range(5):
                    if mask & (1 << j):
                        g.add_edge(j, j+1)
                if nx.is_forest(g):
                    col[int(not nx.has_path(g, i, i+1))] += t**mask.bit_count()
            assert (M[:, state]-sp.Matrix(col)).expand() == sp.zeros(2, 1)
    pair = sp.Matrix([t, 1])
    for n in range(9):
        assert sp.Poly(sum(pair), t) == vector(n)
        pair = (M*pair).expand()


def forest_counts(g):
    """All forests from the edge set, with and without a root in each tree."""
    edges = list(g.edges)
    n = len(g)
    f, p = Counter(), Counter()
    # Each entry is the bit mask of the tree containing that vertex.
    def visit(i, blocks, k):
        if i == len(edges):
            f[k] += 1
            p[k] += prod(b.bit_count() for b in set(blocks))
            return
        visit(i+1, blocks, k)
        u, v = edges[i]
        a, b = blocks[u], blocks[v]
        if a != b:
            visit(i+1, [a | b if x in (a, b) else x for x in blocks], k+1)
    visit(0, [1 << i for i in range(n)], 0)
    return [sp.Poly.from_dict({(k,): v for k, v in counts.items()}, t) for counts in (f, p)]


def check_graphs():
    # Count both kinds of forests independently on C5 and C6.
    for n in (5, 6):
        g = nx.cycle_graph(n)
        f, p = forest_counts(g)
        assert f == sp.Poly((1+t)**n-t**n, t)
        assert p == (sp.Poly(p5, t) if n == 5 else vertex(None))
        L = laplacian({edge: 1 for edge in g.edges}, n)
        assert p == sp.Poly((sp.eye(n)+t*L).det(method='domain-ge'), t)
    assert vector(1).all_coeffs()[::-1] == [1,6,15,20,15,6]
    assert vector(2).all_coeffs()[::-1] == [1,11,55,165,330,462,460,320,145,35]
    assert vertex(None).all_coeffs()[::-1] == [1,12,54,112,105,36]
    assert vertex('').all_coeffs()[::-1] == [1,22,206,1072,3395,6734,8290,6040,2325,350]
    assert [int(vector(i).eval(1)) for i in range(4)] == [2,63,1984,62480]
    assert vector(3).nth(4) == comb(16, 4) and vector(3).nth(13) == 204
    assert vertex('S')-vertex('L') == sp.Poly(t**4*p5**2, t)
    assert [vertex(w).eval(1) for w in ('S','L','R')] == [2518737,2504096,2504096]
    assert [vertex(w).all_coeffs()[::-1][:5] for w in ('S','L')] == [
        [1,32,458,3872,21509], [1,32,458,3872,21508]]
    count = 1
    tau0, tau = 1, 6
    for N in range(2, 8):
        tau0, tau = tau, 6*tau-tau0
        expected, p4 = set(), vertex('S'*(N-2)).nth(4)
        for letters in product('SLR', repeat=N-2):
            word = ''.join(letters)
            g, cores, contacts, edges = graph(word)
            n = 4*N+2
            assert len(g) == n and len(edges) == 5*N+1 and nx.is_connected(g)
            for i, face in enumerate(cores):
                assert len(set(face)) == 6
                for j in range(i):
                    common = set(face).intersection(cores[j])
                    assert common == (set(face[:2]) if i == j+1 else set())
                if i:
                    pos = 0 if i == 1 else EXIT[word[i-2]]
                    assert face[:2] == cores[i-1][pos:pos+2][::-1]
            L = laplacian(edges, n)
            poly = vertex(word)
            direct = sp.Poly.from_list([(-1)**j*a for j, a in
                                         enumerate(L.charpoly().all_coeffs())][::-1], t)
            assert direct == poly
            assert poly.degree() == n-1 and poly.nth(1) == 10*N+2 and poly.LC() == n*tau
            assert p4-poly.nth(4) == len(word)-word.count('S')
            if N <= 3:
                assert forest_counts(g) == [vector(N), poly]
            if N <= 4:
                H = sp.eye(n)+t*L
                state = (W['S']*seed).expand()
                for ch in word+'S':
                    state = (W[ch]*state).expand()
                assert (state-passport(H, contacts)).expand() == sp.zeros(5, 1)
            expected.add(poly)
            count += 1
        assert len(expected) >= N-1
        if N == 3:
            assert len(expected) == 2 and vertex("S")+sp.Poly(t**12,t) not in expected
    assert recognize(vector(3), "F") and not recognize(vector(3)+sp.Poly(t**9,t), "F")
    assert recognize(vertex(None)) and recognize(vertex('')) and recognize(vertex('LR'))
    assert not recognize(vertex('S')+sp.Poly(t**12,t))
    assert not recognize(0) and not recognize(1+t)
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    check_vector_step()
    check_transfers()
    count = check_graphs()
    print(f"PASS: 3 vector exits, 15 symbolic minors, {count} C6 chains (N=1..7).")
    print("Both forest counts for C5 and all chains through N=3, boundary minors through N=4,")
    print("full Laplacian polynomials through N=7, including every interior word.")
