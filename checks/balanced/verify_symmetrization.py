"""Exact checks for Resistance Symmetrization of a Balanced Graph."""
from sympy import Matrix, Rational, eye, ones, zeros


def centered_inverse(matrix):
    n = matrix.rows
    p = ones(n) / n
    return (matrix + p).inv() - p


def check(lap):
    n = lap.rows
    assert lap * ones(n, 1) == lap.T * ones(n, 1) == zeros(n, 1)
    green = centered_inverse(lap)
    h = (green + green.T) / 2
    resistance = Matrix(n, n, lambda i, j: h[i, i] + h[j, j] - 2 * h[i, j])
    j = eye(n) - ones(n) / n
    assert -j * resistance * j / 2 == h
    s, a = (lap + lap.T) / 2, (lap - lap.T) / 2
    k = centered_inverse(h)
    assert k == lap * centered_inverse(s) * lap.T == s - a * centered_inverse(s) * a
    return resistance, k


def main():
    triangle = Matrix([[1, -1, 0], [0, 1, -1], [-1, 0, 1]])
    for t in (0, 1, 2, 5):
        for u in (1, 2, 3):
            lap = t * triangle + u * triangle.T + Matrix([[2, -2, 0], [-2, 2, 0], [0, 0, 0]])
            _, k = check(lap)
            s = (lap + lap.T) / 2
            assert k == s * (k[0, 0] / s[0, 0])
            assert all(k[i, j] <= 0 for i in range(3) for j in range(i + 1, 3))

    lap = Matrix([[2, -2, 0, 0], [0, 2, -1, -1], [-1, 0, 1, 0], [-1, 0, 0, 1]])
    resistance, k = check(lap)
    assert resistance == Matrix([[0, 1, 2, 2], [1, 0, 2, 2], [2, 2, 0, 4], [2, 2, 4, 0]]) / 2
    assert k == Matrix([[16, -8, -4, -4], [-8, 16, -4, -4], [-4, -4, 7, 1], [-4, -4, 1, 7]]) / 6
    assert k[2, 3] == Rational(1, 6)
    print("OK: 12 balanced triangles and the four-vertex obstruction")


if __name__ == "__main__":
    main()
