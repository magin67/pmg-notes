"""Exact checks for straightening a bend and for the two straight-arm recurrences.

Run with Python 3 and SymPy. The script reads no precomputed answers and
writes no files. The finite word checks supplement the proofs in the notes.
"""
from functools import lru_cache
from itertools import product

import sympy as sp

from verify_slr_bends import build, p, S, v


def reflect(word):
    return word.translate(str.maketrans("LR", "RL"))


@lru_cache(None)
def lap(word):
    return build(word)


@lru_cache(None)
def polynomial(word):
    """Coefficients of det(zI+L) in ascending order, directly from the graph."""
    return tuple(map(int, (-lap(word)).charpoly().all_coeffs()[::-1]))


def input_seam(prefix):
    # Local v0,v1 of the next cycle, in the vertex numbering of build().
    w, u, start = 1, 0, 6
    for ch in prefix:
        j = {"L": 2, "S": 3, "R": 4}[ch]
        w, u = start+j-1, start+j-2
        start += 4
    return w, u, start


def verify_edges(word, i, after):
    """Compare switching concrete edges with rebuilding the reflected suffix."""
    w, u, start = input_seam(word[:i])
    a, b, c, d = range(start, start+4)
    changed = lap(word).copy()
    if word[i] == "L":
        old, new = [(u,a), (c,d)], [(u,c), (a,d)]
        middle = [c,b,a,d]  # 0,1,4,3,2,5
    else:
        old, new = [(w,d), (a,b)], [(w,b), (a,d)]
        middle = [a,d,c,b]  # 0,1,2,5,4,3
    for x, y in old:
        assert changed[x,y] == -1
        changed[x,y] = changed[y,x] = 0
    for x, y in new:
        assert changed[x,y] == 0
        changed[x,y] = changed[y,x] = -1
    # Degrees stay fixed. All later faces are traversed in reverse.
    order = list(range(start)) + middle
    for j in range(start+4, changed.rows, 4):
        order.extend(range(j+3, j-1, -1))
    assert changed.extract(order, order) == lap(after), (word, i)


@lru_cache(None)
def cut_block(prefix):
    """Dirichlet block and column index on the left side of an L bend."""
    matrix = lap(prefix + "L")
    w, u, start = input_seam(prefix)
    interior = [j for j in range(start) if j != u]
    t, = [j for j in interior if matrix[u,j] == -1 and j != w]
    block = matrix.extract(interior, interior)
    d = len(interior)
    ones, identity = sp.ones(d, 1), sp.eye(d)
    assert block * ones == 2*identity[:,interior.index(w)] + identity[:,interior.index(t)]
    return block, interior.index(t)


def arm_factor(prefix):
    """Replace column t by ones in the affine block for the left arm."""
    block, t = cut_block(prefix)
    d, z = block.rows, sp.Symbol("z")
    affine = block + z*sp.eye(d)
    affine[:,t] = sp.ones(d, 1)
    coeff = sp.Poly(affine.det(method="domain-ge"), z).all_coeffs()
    assert len(coeff) == d and coeff[0] == 1 and min(coeff) > 0
    return tuple(map(int, coeff[::-1]))


def convolution(x, y):
    result = [0]*(len(x)+len(y)-1)
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            result[i+j] += a*b
    return tuple(result)


def switches():
    count = 0
    for length in range(1, 5):
        n = 4*(length+2)+2
        for letters in product("SLR", repeat=length):
            word = "".join(letters)
            for i, bend in enumerate(word):
                if bend == "S":
                    continue
                left, right = word[:i], word[i+1:]
                after = left + "S" + reflect(right)
                verify_edges(word, i, after)
                delta = tuple(a-b for a, b in zip(polynomial(after), polynomial(word)))
                assert len(delta) == n+1 and not any(delta[:2]+delta[n-3:])
                assert min(delta[2:n-3]) > 0 and delta[n-4] == 1
                # Normalize to L and read the second arm from its outer end.
                if bend == "R":
                    left, right = reflect(left), reflect(right)
                assert delta[2:n-3] == convolution(arm_factor(left), arm_factor(right[::-1]))
                count += 1
    assert count == 284
    assert sum(polynomial("LSR")) - sum(polynomial("LLL")) == 138297600
    assert sum(polynomial("LSL")) - sum(polynomial("LLL")) == 138165831
    print(count, "edge switches, full polynomials, factors and coefficient ranges verified")


def continuants(trace, first):
    seq = [1, first]
    for _ in range(2, 15):
        seq.append(trace*seq[-1]-seq[-2])
    return seq


def contribution(d, e, f, g):
    return (8*d-7*e)*f+(2*e-3*d)*g


def arms():
    def C(x):
        return sp.Matrix([[x, -1], [1, 0]])

    plus, minus = C(3)*C(3), C(3)*C(5)
    assert (plus.trace(), minus.trace(), plus.det(), minus.det()) == (7, 13, 1, 1)
    T = sp.Matrix([[55,68,-2,21], [24,31,0,10], [9,12,1,4], [9,12,0,4]])
    poly = sp.kronecker_product(plus, minus).charpoly()
    assert poly == T.charpoly() and poly.all_coeffs() == [1, -91, 216, -91, 1]
    columns = [continuants(t, d) for t,d in [(7,5), (7,2), (13,11), (13,4)]]
    A = []
    for m, (d,e,f,g) in enumerate(zip(*columns)):
        assert plus**m * sp.ones(2,1) == sp.Matrix([d,e])
        assert minus**m * sp.ones(2,1) == sp.Matrix([f,g])
        A.append(contribution(d,e,f,g))
        if m:
            assert A[m] == 2*(p*S**(m-1)*v)[0]
    assert A[:3] == [0, 242, 21826]

    # Specialize the cut factor itself at 0 and 1, using the original block.
    trees, previous = 1, 0
    for m in range(1, 13):
        trees, previous = 6*trees-previous, trees
        prefix = "S"*(m-1)
        block, t = cut_block(prefix)
        for z, value in [(0, 4*m*trees+previous), (1, A[m]//2)]:
            W = block + z*sp.eye(block.rows)
            W[:,t] = sp.ones(block.rows, 1)
            assert W.det(method="domain-ge") == value

    def count(word):
        L = build(word)
        return (L + sp.eye(L.rows)).det(method="domain-ge")

    cases = 0
    for N in range(3, 15):
        base, previous = count("S"*(N-2)), 0
        for m in range(1, (N-1)//2+1):
            k = N-1-m
            loss = base-count("S"*(m-1)+"L"+"S"*(k-1))
            assert 4*loss == A[m]*A[k] and loss > previous
            previous = loss
            cases += 1
    assert cases == 42
    print(cases, "one-bend positions through 14 cores, both factor values, recurrences and transfer verified")


def radicals():
    alpha, beta = (7+3*sp.sqrt(5))/2, (13+sp.sqrt(165))/2

    def coefficient(i, d, root):
        return (d-1/root if i == 0 else root-d)/(root-1/root)

    a, b, c = 8*sp.sqrt(33)/33, sp.sqrt(5)/2, 7*sp.sqrt(165)/330
    expected = [[a+b+c, -a+b-c], [-a-b+c, a-b-c]]
    for i, j in product(range(2), repeat=2):
        terms = [coefficient(i, d, alpha) for d in (5, 2)]
        terms += [coefficient(j, d, beta) for d in (11, 4)]
        exact = sp.radsimp(sp.expand(contribution(*terms)))
        assert sp.simplify(exact - expected[i][j]) == 0
    assert sp.Rational(9,4) > a*a > b*b > 1 > c*c > 0
    assert sp.Rational(24,25)**2 > sp.Rational(1,2)
    print("All four exact radical coefficients and bounds verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    radicals()
    switches()
    arms()
