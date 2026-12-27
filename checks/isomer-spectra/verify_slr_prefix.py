"""Exact checks for the initial 4N-10 coefficients of SLR vertex toponomes.

Run python -B checks/isomer-spectra/verify_slr_prefix.py (small catalogue)
or append --max-n 20 (full catalogue). Reads only, including the expected
counts. Python integers are used except in the explicit uint64 filter.
"""
import argparse
import json
from functools import lru_cache
from itertools import product
from pathlib import Path

import numpy as np
import sympy as sp

from verify_slr_code import mirror as opposite, orbit
from verify_slr_toponome_recurrences import W, seed, t


@lru_cache(None)
def transfer(value):
    """Specialize the published recurrence and check the pairing for halves."""
    matrices = {c: A.subs(t, value) for c, A in W.items()}
    start = matrices["S"] * seed.subs(t, value)
    end = matrices["S"][0, :]
    h = 1 + value
    K = sp.Matrix([
        [0, 0, 0, 0, 1], [0, 0, 1, 0, -h], [0, 1, 0, 0, -h],
        [0, 0, 0, -2, 2*value], [1, -h, -h, 2*value, 1+2*value]])
    assert start.T*K == end
    assert all(A.T*K == K*A for A in matrices.values())
    return matrices, start, end, K


def packed(bits):
    """Evaluate P at 2**bits, leaving space for a signed difference per digit."""
    matrices, start, end, _ = transfer(1 << bits)
    rows = {c: tuple(tuple(map(int, row)) for row in A.tolist())
            for c, A in matrices.items()}
    last = tuple(map(int, end))

    def dot(row, state):
        return sum(x*y for x, y in zip(row, state))

    @lru_cache(15000)
    def state(u):
        if not u:
            return tuple(map(int, start))
        prev = state(u[:-1])
        return tuple(dot(row, prev) for row in rows[u[-1]])

    @lru_cache(200000)
    def P(u):
        assert 2*(4*len(u)+10) < bits-1
        return dot(last, state(u))
    return P


def word(index, length):
    digits = []
    for _ in range(length):
        index, d = divmod(int(index), 3)
        digits.append("SLR"[d])
    return "".join(reversed(digits))


def chunks(m, bits):
    """Enumerate unordered pairs of halves from the ends towards the centre.

    uint64 overflow gives exactly reduction modulo 2**64. When the middle
    is a bend we fix L and allow both orientations on each half. Otherwise
    take a representative of each mirror pair and both relative signs,
    except when a straight half makes the two choices equivalent.
    """
    matrices, start, _, K = transfer(2)

    def arr(A):
        return np.array(A.applyfunc(lambda a: int(a) % (1 << 64)).tolist(),
                        dtype=np.uint64)

    h = m//2
    step = np.concatenate([arr(matrices[c]).T for c in "SLR"], axis=1)
    states = arr(start).T
    for _ in range(h):
        states = (states @ step).reshape(-1, 5)
    idx = np.arange(3**h, dtype=np.int64)
    bar = np.zeros_like(idx)
    for k in range(h):
        bar += (-(idx // 3**k) % 3) * 3**k
    assert np.all(bar[bar] == idx)
    reps = idx[idx <= bar]
    mask = np.uint64((1 << bits)-1)
    for mid in (("S", "L") if m % 2 else ("",)):
        A = K if not mid else K * matrices[mid]
        assert A == A.T
        left = states @ arr(A)
        blocks = [(idx, idx)] if mid == "L" else [
            (reps[:1], reps), (reps[1:], reps[1:]), (reps[1:], bar[reps[1:]])]
        for I, J in blocks:
            if not len(I):
                continue
            right = np.ascontiguousarray(states[J].T)
            batch = max(1, 1500000//len(J))
            for a in range(0, len(I), batch):
                b = min(len(I), a+batch)
                block = (left[I[a:b]] @ right[:, a:]) & mask
                yield np.concatenate([row[j:] for j, row in enumerate(block)]), (I, J, mid, a, b)


def names(meta, where, h):
    """Undo triangular packing for each candidate pair of halves."""
    I, J, mid, a, b = meta
    ends = np.cumsum(len(J) - np.arange(a, b, dtype=np.int64))
    for k in where:
        j = int(np.searchsorted(ends, k, side="right"))
        right = j + a + int(k) - (int(ends[j-1]) if j else 0)
        yield word(I[j+a], h) + mid + word(J[right], h)[::-1]


def catalogue(N):
    m, d = N-2, 4*N-10
    bits = min(64, d+1)
    width = 8*N+8
    modulus = 1 << (width*(d+1))

    def value(u, at):
        matrices, state, end, _ = transfer(at)
        for c in u:
            state = matrices[c]*state
        return int((end*state)[0])

    def prefix(u):
        return value(u, 1 << width) % modulus

    # A sharp pair at each size, compared through coefficient d.
    assert prefix("L"+"S"*(m-2)+"R")-prefix("L"+"S"*(m-2)+"L") == 1 << (width*d)
    count = (3**m+1+3**((m+1)//2)+3**(m//2))//4
    residues = np.empty(count, dtype=np.uint64)
    cur = 0
    small = set()
    for block, meta in chunks(m, bits):
        residues[cur:cur+len(block)] = block
        if N <= 8:
            for val, u in zip(block, names(meta, range(len(block)), m//2), strict=True):
                assert int(val) == value(u, 2) % (1 << bits)
                assert min(orbit(u)) not in small
                small.add(min(orbit(u)))
                if N <= 6:
                    coeff = cycle_chain(6, 1, u)
                    assert value(u, 1 << width) == sum(y << (j*width) for j, y in enumerate(coeff))
        cur += len(block)
    assert cur == count
    residues.sort()
    repeated = np.unique(residues[1:][residues[1:] == residues[:-1]])
    del residues
    candidates = {}
    if len(repeated):
        for block, meta in chunks(m, bits):
            hits = np.flatnonzero(np.isin(block, repeated, kind="sort"))
            for u in names(meta, hits, m//2):
                x = prefix(u)
                assert x not in candidates, (u, candidates.get(x), N)
                candidates[x] = u
        assert len(candidates) >= 2*len(repeated)
        for u in candidates.values():
            assert value(u, 2) % (1 << bits) in repeated
    return [N, count, bits, len(repeated), len(candidates)]


def check_transfer():
    """Check every identity used for a long straight end over Q(z)."""
    x, Y = sp.symbols("x Y")
    H = sp.diag(1, x, x, x, x**2)
    A = {c: (x**4*H.inv()*mat.subs(t,1/x)*H).applyfunc(sp.cancel)
         for c, mat in W.items()}
    T = sp.Matrix([[1,0,0,0,0],[0,1,1,0,0],[0,0,0,1,0],[0,0,0,0,1]])
    M = T*A["S"][:, [0,1,3,4]]
    assert (T*A["S"]-M*T).expand().is_zero_matrix
    w = sp.Matrix([0,x+2,1,1])
    v = sp.Matrix([[1,-x-1,1,0,-x]])
    for c in "LR":
        assert (T*(A["S"]-A[c])-w*v).expand().is_zero_matrix
        v.col_swap(1,2)
    a = x**4+10*x**3+32*x**2+36*x+12
    b = 2*x**4+20*x**3+68*x**2+88*x+38
    p = Y**4-a*(Y**3+Y)+b*Y**2+1
    assert sp.expand(M.charpoly(Y).as_expr()-p) == 0
    assert sp.Poly(p.subs(x,1),Y).is_irreducible
    assert sp.expand(p.subs(Y,1)-4*(x+2)**2) == 0
    G = x*((x*x+5*x+5)**2*Y**2-(x**4+10*x**3+33*x**2+40*x+14)*Y+1)
    assert sp.expand(((Y*sp.eye(4)-M).adjugate()*w)[0]-G) == 0
    print("Straight transfer, projected differences, denominator and numerator OK")


def ranks():
    rows = [cycle_chain(6,1,w)[:-1] for w in map("".join,product("SLR",repeat=5))
            if min(orbit(w)) == w]
    A = sp.Matrix([[x-y for x,y in zip(row,rows[0])] for row in rows[1:]])
    assert (A.rows,A.cols) == (69,30)
    assert (A.to_DM().rank(),A[:,:19].to_DM().rank()) == (23,13)
    print("Affine dimensions at N = 7: all 23, initial segment 13")


def cycle_chain(size, shift, word):
    """Independent edge construction. Return coefficients of det(zI + L)."""
    half = size // 2
    assert size % 2 == 0 and 1 <= shift <= half - 2
    cores = []
    edges = set()
    a, b = (0, 1)
    n = 2
    for letter in 'S' + word + 'S':
        face = [b, a, *range(n, n + size - 2)]
        n += size - 2
        for i, previous in enumerate(cores):
            assert set(face) & previous == ({a, b} if i == len(cores) - 1 else set())
        edges.update((tuple(sorted(e)) for e in zip(face, face[1:] + face[:1])))
        cores.append(set(face))
        k = half + {'S': 0, 'L': -shift, 'R': shift}[letter]
        a, b = face[k:k + 2]
    assert n == 2 + len(cores) * (size - 2) and len(edges) == 1 + len(cores) * (size - 1)
    A = sp.zeros(n)
    for a, b in edges:
        A[a, a] -= 1
        A[b, b] -= 1
        A[a, b] = A[b, a] = 1
    p = list(map(int, A.charpoly().all_coeffs()))
    assert p[0] == 1 and p[-1] == 0 and (p[-2] > 0)
    return p


def check_cycles():
    count = 0
    for size in (6, 8, 10, 12):
        for shift in range(1, size // 2 - 1):
            for g in (0, 1, 2):
                a, b = [cycle_chain(size, shift, 'L' + 'S' * g + c) for c in 'LR']
                diffs = [v - u for u, v in zip(a, b)]
                i = next((i for i, d in enumerate(diffs) if d))
                degree = len(a) - 1 - i
                assert diffs[i] == 1 and degree == 2 * size - 4 + 4 * shift
                if size == 6:
                    z = sp.Symbol('z')
                    assert sp.Poly.from_list(diffs, gens=z) == sp.Poly(z ** 2 * (z + 2) ** 2 * (z * z + 5 * z + 5) ** 4, z)
                count += 1
            print('M, shift, degree', size, shift, degree)
    assert count == 30
    for u, v, h, c in [('LRRSL', 'LLRSR', 12, -6), ('RLLRS', 'RLRRS', 11, 2), ('LRLSRR', 'LLRSLR', 11, -2), ('LSRR', 'LSLL', 10, 1)]:
        a, b = [cycle_chain(6, 1, w) for w in (u, v)]
        assert a[:h] == b[:h] and a[h] - b[h] == c
    print('Independent cycle pairs', count, 'and four coefficient examples OK')


@lru_cache(None)
def paths(z):
    """Count shortest paths by keeping a second state for a long side at the last turn."""
    turns = [(i, c) for i, c in enumerate(z) if c != 'S']
    assert turns
    a, b = (1, 0)
    for (i, c), (j, d) in zip(turns, turns[1:]):
        if c == d:
            a, b = (a, 0)
        else:
            a, b = ((j - i) * a + b, a)
    return a


def degree(z):
    v = z.replace('S', '')
    return len(z) + z.count('S') + sum((a != b for a, b in zip(v, v[1:])))


def flip(u, v):
    """Predict the first signed coefficient of P(uLv) minus P(uRv)."""
    a, b = (u, opposite(v[::-1]))
    r = 0
    while r < min(len(a), len(b)) and a[-r - 1] == b[-r - 1]:
        r += 1
    z = a[len(a) - r:]
    a = a[:len(a) - r]
    b = b[:len(b) - r]
    if a == b:
        return None
    if not z.replace('S', ''):
        if not a or not b:
            r += len(a + b) - len((a + b).rstrip('S'))
            a = a.rstrip('S')
            b = b.rstrip('S')
            if not a and (not b):
                return None
        sign = {'': 0, 'S': 0, 'L': -1, 'R': 1}
        A = sign[a[-1:]] - sign[b[-1:]]
        assert A
        return (4 * r + 6, A)
    first, last = (z.replace('S', '')[0], z.replace('S', '')[-1])
    s = -1 if last == 'L' else 1
    A = a[-1:]
    B = b[-1:]
    j = 2 * degree(z) + 6
    if first in (A, B):
        return (j, s * (1 if A == first else -1) * paths(z) ** 2)
    alt = opposite(first)
    if {A, B} == {'', 'S'}:
        return (j + 2, s * (1 if A == 'S' else -1) * paths(z) ** 2)
    assert alt in (A, B)
    q = s * (1 if A == alt else -1)
    if '' in (A, B):
        return (j + 2, q * paths(alt + z) ** 2)
    delta = paths(alt + z) ** 2 - paths(z) ** 2
    if delta:
        return (j + 2, q * delta)
    return (j + 3, -q * 2 * paths(z) ** 2)


def intervals(max_m, P, width):
    """Normalize the first turn of each marked interval to L."""
    pairs = 0
    ties = 0
    bylength = {}
    for m in range(1, max_m + 1):
        for w in map(''.join, product('LR' + 'S', repeat=m)):
            for left in range(m):
                if w[left] != 'L':
                    continue
                for right in range(left, m):
                    if w[right] == 'S':
                        continue
                    y = w[left:right + 1]
                    if y[::-1] != y and opposite(y[::-1]) != y:
                        continue
                    v = w[:left] + opposite(y) + w[right + 1:]
                    b = w[right + 1:] if w[right] == 'L' else opposite(w[right + 1:])
                    pred = flip(w[:left], b)
                    assert (pred is None) == (v in orbit(w)), (w, v, y, pred)
                    pairs += 1
                    bylength[len(y)] = bylength.get(len(y), 0) + 1
                    d = P(w) - P(v)
                    if not d:
                        assert pred is None
                        continue
                    j = ((abs(d) & -abs(d)).bit_length() - 1) // width
                    c = (d >> j * width) % (1 << width)
                    if c >> width - 1:
                        c -= 1 << width
                    if j % 2:
                        ties += 1
                    assert pred == (j, c) and j <= 4 * m - 2, (w, v, y, pred, j, c)
    assert (pairs, ties, bylength[1]) == (630625, 18024, 280483)
    print('reflected intervals', pairs, 'odd first index', ties, 'by length', bylength)


def tail_tests(P, bits):
    """Test k = 4h for the first four lengths h up to a global reflection."""
    for m in range(1, 5):
        k = 4 * m
        n = m + k
        assert 8 * n + 20 < bits - 1
        seen = set()
        for u in map(''.join, product('SLR', repeat=m)):
            if u > opposite(u):
                continue
            a = P(u + 'S' * k) % (1 << bits * (4 * n - 2 + 1))
            assert a not in seen
            seen.add(a)
        assert len(seen) == (3 ** m + 1) // 2
        print('Tail family', m, k, len(seen))


def four_fixed(P, bits, max_s):
    """Verify the three changed labels in orders (d, d, e) and (d, e, d)."""

    def code(A, C, gaps, f):
        u = 'S' * (A - 1) + 'L'
        for r, same in zip(gaps, f):
            u += 'S' * (r - 1) + (u[-1] if same else opposite(u[-1]))
        return u + 'S' * (C - 1)
    count = late = 0
    for d in range(1, max_s):
        for e in range(d + 1, max_s - 2 * d - 1):
            for A in range(1, max_s - 2 * d - e):
                for C in range(1, max_s - 2 * d - e - A + 1):
                    for inside, omega in product((False, True), (-1, 1)):
                        f = int(omega == 1)
                        gaps, labels = ((d, e, d), (1, f, 0)) if inside else ((d, d, e), (1, 0, f))
                        u = code(A, C, gaps, labels)
                        v = code(A, C, gaps, [1 - i for i in labels])
                        R = A if not inside else min(A, C)
                        sig = 1 if not inside else int(A < C) - int(C < A)
                        if sig == 0 or e < d + R:
                            j, coef = (4 * e + 2, -omega)
                        elif e > d + R:
                            j, coef = (4 * (d + R) + 2, sig)
                        elif sig != omega:
                            j, coef = (4 * e + 2, sig - omega)
                        else:
                            j, coef = (4 * e + 4, sig * (2 * R * R + 4 * R - int(inside and d == 1)))
                            late += 1
                        assert j <= 4 * len(u) - 2
                        assert (P(u) - P(v) - (coef << j * bits)) % (1 << (j + 1) * bits) == 0, (u, v, j, coef)
                        count += 1
    assert (count, late) == (14056, 706)
    print('Four fixed bends, alternating label changes', count, 'delayed', late)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=13)
    args = parser.parse_args()
    if not __debug__ or not 4 <= args.max_n <= 20:
        parser.error("Use 4 <= max-n <= 20 and enable assertions")
    check_transfer()
    check_cycles()
    ranks()
    P = packed(192)
    intervals(10, P, 192)
    tail_tests(P, 192)
    four_fixed(packed(336), 336, 25)
    expected = json.loads(Path(__file__).with_name("slr-prefix-results.json").read_text(encoding="utf8"))
    print(*expected["fields"])
    for n in range(4, args.max_n+1):
        row = catalogue(n)
        print(*row, flush=True)
        assert row == expected["rows"][n-4]
    assert len(expected["rows"]) == 17
    assert sum(r[1] for r in expected["rows"]) == 145307288


if __name__ == "__main__":
    main()
