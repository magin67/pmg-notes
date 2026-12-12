"""Independent, exact small cases crossing several PMG series. No file output."""
from collections import Counter
from itertools import combinations, product
from math import prod
from sympy import Matrix, eye, ones, symbols, zeros


def components(n, edges):
    blocks = [{i} for i in range(n)]
    for i, j, _ in edges:
        a, b = [next(part for part in blocks if v in part) for v in (i, j)]
        if a is b:
            return None
        a.update(b)
        blocks.remove(b)
    return blocks


def b(n, i, j):
    return eye(n)[:, i] - eye(n)[:, j]


def symmetric(n, edges):
    lap = sum((w * b(n, i, j) * b(n, i, j).T for i, j, w in edges), zeros(n))
    if lap[:-1, :-1].det() == 0:
        return False
    p = ones(n) / n
    green = (lap + p).inv() - p
    tau = 0
    rooted = Counter()
    two_forests = []
    for k in range(n):
        for subset in combinations(edges, k):
            blocks = components(n, subset)
            if blocks is None:
                continue
            weight = prod(w for _, _, w in subset)
            rooted[k] += weight * prod(map(len, blocks))
            if k == n - 1:
                tau += weight
            elif k == n - 2:
                two_forests.append((blocks[0], weight))
    assert tau == lap[:-1, :-1].det()
    z = symbols("z")
    assert (eye(n) + z * lap).det().expand() == sum(v * z**k for k, v in rooted.items())
    assert rooted[n - 1] == n * tau
    r = zeros(n)
    for i, j in combinations(range(n), 2):
        v = b(n, i, j)
        r[i, j] = r[j, i] = (v.T * green * v)[0]
        assert tau * r[i, j] == sum(w for part, w in two_forests if (i in part) != (j in part))
    assert sum(r) / 2 == n * green.trace()
    assert -(eye(n) - p) * r * (eye(n) - p) / 2 == green
    assert sum(w * r[i, j] for i, j, w in edges) == n - 1
    if n >= 3:
        # Eliminate the final vertex by a Schur complement.
        reduced = lap[:-1, :-1] - lap[:-1, -1] * lap[-1, :-1] / lap[-1, -1]
        q = ones(n - 1) / (n - 1)
        v = b(n - 1, 0, 1)
        assert (v.T * (reduced + q).inv() * v)[0] == r[0, 1]
        v, u = b(n, 0, 1), b(n, 1, 2)
        transfer = (u.T * green * v)[0]
        for t in (1, 3):
            new_lap = lap + t * v * v.T
            h = (new_lap + p).inv() - p
            assert (u.T * h * v)[0] == transfer / (1 + t * r[0, 1])
            assert (u.T * h * u)[0] == r[1, 2] - t * transfer**2 / (1 + t * r[0, 1])
            assert new_lap[:-1, :-1].det() == tau * (1 + t * r[0, 1])
        frame = Matrix.hstack(v, u)
        assert (frame.T * green * frame).det() == r[0, 1] * r[1, 2] - transfer**2
    return True


def directed():
    # Build r from the response of the total rooted coefficient to one arc.
    def rooted(lap):
        return Matrix([lap.minor_submatrix(i, i).det() for i in range(lap.rows)])

    count = 0
    for n in (2, 3):
        arcs = [(i, j) for i in range(n) for j in range(n) if i != j]
        updates = {(i, j): eye(n)[:, i] * b(n, i, j).T for i, j in arcs}
        one = ones(n, 1)
        p = ones(n) / n
        for weights in product(range(3), repeat=len(arcs)):
            lap = sum((w * u for w, u in zip(weights, updates.values())), zeros(n))
            roots = rooted(lap)
            total = sum(roots)
            if total == 0:
                continue
            r = zeros(n)
            for (i, j), change in updates.items():
                # Adding i -> j gives the measurement with reversed roles, r_ji.
                r[j, i] = (sum(rooted(lap + change)) - total) / total
            k = (-(eye(n) - p) * r + p).inv() - p
            assert k == (eye(n) - p) * lap
            assert k - one * (roots.T * k) / total == lap
            count += 1
    assert count == 700


def combinatorics():
    # Cayley extension of a fixed two-vertex tree and two singletons.
    edges = [(i, j, 1) for i, j in combinations(range(4), 2)]
    assert sum(components(4, [edges[0], *pair]) is not None
               for pair in combinations(edges[1:], 2)) == 2 * 4
    # Gluing two triangles along the edge 01. The weight location matters.
    diamond = [e for e in edges if e[:2] != (2, 3)]
    for doubled, expected in ((None, 8), ((0, 1), 12), ((0, 2), 13)):
        graph = [(i, j, 2 if (i, j) == doubled else 1) for i, j, _ in diamond]
        assert sum(prod(w for i, j, w in tree) for tree in combinations(graph, 3)
                   if components(4, tree)) == expected
    # Independent color classes of a four-cycle. Two partitions into three blocks.
    for q in range(1, 6):
        actual = sum(all(c[i] != c[(i+1) % 4] for i in range(4))
                     for c in product(range(q), repeat=4))
        falling = lambda k: prod(q - i for i in range(k))
        assert actual == falling(2) + 2 * falling(3) + falling(4)
    # Parallel conductances add. Removing the last connection disconnects the graph.
    assert symmetric(2, [(0, 1, 2), (0, 1, 3)])
    assert not symmetric(2, [])


def main():
    count = 0
    for n in range(2, 5):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            edges = [(i, j, 1 + (2*i + 3*j) % 5) for k, (i, j) in enumerate(pairs) if mask >> k & 1]
            count += symmetric(n, edges)
    assert count == 43
    combinatorics()
    directed()
    print("OK: 43 weighted connected graphs, 700 digraphs, gluing and coloring")


if __name__ == "__main__":
    main()
