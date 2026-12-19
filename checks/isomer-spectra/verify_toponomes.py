"""Verify the toponome calculations in Spectra of Isomers, using exact integers.

Run with Python, SymPy and NetworkX. Nothing is written to the vault.
"""
from collections import Counter
from itertools import combinations, product
from math import comb, prod

import networkx as nx

from verify_slr_code import graph
from verify_three_hexagons import laplacian


def types(edges, grade):
    """Count positive types directly. Singleton components contribute a factor of one."""
    counts = Counter()
    for chosen in combinations(edges, grade):
        # Merge vertex sets. Reject a choice as soon as the next edge closes a cycle.
        blocks = []
        for u, v in chosen:
            left = next((b for b in blocks if u in b), None)
            right = next((b for b in blocks if v in b), None)
            if left is not None and left is right:
                break
            if left is None and right is None:
                blocks.append({u, v})
            elif right is None:
                left.add(v)
            elif left is None:
                right.add(u)
            else:
                left.update(right)
                blocks.remove(right)
        else:
            counts[tuple(sorted((len(b) - 1 for b in blocks), reverse=True))] += 1
    return counts


def vertex(counts):
    return sum(c * prod(k + 1 for k in shape) for shape, c in counts.items())


def check(g):
    edges = list(g.edges)
    n = len(g)
    chi = laplacian(edges, n).charpoly().all_coeffs()
    p = [(-1)**j * chi[j] if j <= n else 0 for j in range(5)]
    counts = [types(edges, j) for j in range(5)]
    assert [vertex(row) for row in counts] == p
    # Each common neighbor of two adjacent vertices gives a triangle.
    # Two distinct common neighbors give a 4-cycle.
    if all(len(set(g[u]) & set(g[v])) <= (0 if g.has_edge(u, v) else 1)
           for u, v in combinations(g, 2)):
        d = dict(g.degree())
        e = [sum(prod(d[v] for v in group) for group in combinations(g, j))
             for j in range(5)]
        pairs = comb(len(edges), 2) - sum(comb(k, 2) for k in d.values())
        for j in range(2, 5):
            bad = sum(prod(d[v] for v in group) for a, b in edges
                      for group in combinations(set(g) - {a, b}, j - 2))
            assert e[j] - bad + (pairs if j == 4 else 0) == p[j]
    return counts, p


def main():
    for n in range(5, 11):
        path = comb(2*n - 5, 4)
        cycle, remainder = divmod(n * path, n - 4)
        assert not remainder
        for g, expected in ((nx.path_graph(n), path), (nx.cycle_graph(n), cycle),
                            (nx.complete_graph(n), comb(n - 1, 4) * n**4)):
            _, p = check(g)
            assert p[4] == expected
        if n == 6:
            assert (path, cycle, p[4]) == (35, 105, 6480)

    checked = 0
    for N in range(2, 6):
        for letters in product('SLR', repeat=N-2):
            u = ''.join(letters)
            b = len(u) - u.count('S')
            g, cores, _, edges = graph(u)
            assert len(g) == 4*N+2 and len(edges) == 5*N+1 and nx.is_connected(g)
            assert all(len(set(a) & set(c)) == (2 if j == i+1 else 0)
                       for (i, a), (j, c) in combinations(enumerate(cores), 2))
            counts, p = check(g)
            checked += 1
            if b == 0:
                straight, base = counts, p
            assert counts[:3] == straight[:3]
            assert counts[3][(3,)] == 14*N - 8 + b
            for shape, sign in [((3,), 1), ((2, 1), -2), ((1, 1, 1), 1)]:
                assert counts[3][shape] - straight[3][shape] == b * sign
            assert p[:4] == base[:4] and p[4] == base[4] - b
            assert all(sum(counts[j].values()) == comb(len(edges), j) for j in range(5))
            if N == 3:
                assert sum(counts[4].values()) == 1820 and p[4] == 21509 - b
    print(f'PASS: 18 paths, cycles and complete graphs, {checked} SLR words. Grades 0 through 4.')


if __name__ == '__main__':
    main()
