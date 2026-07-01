#!/usr/bin/env python3
"""
Verification for Proposition 3.1: f is a consequence of S.

This script works in the free associative algebra over F_2.
It expands the polynomial f and all multilinear permutations of S, solves the
corresponding linear system over F_2, and verifies the identity

    f = sum S_sigma,

where the selected permutations are printed at the end.

No external dependencies are required.
"""

from itertools import permutations
from collections import Counter


def clean(poly):
    """Remove zero coefficients modulo 2."""
    return Counter({word: coeff % 2 for word, coeff in poly.items() if coeff % 2})


def add(*polys):
    """Add polynomials over F_2."""
    result = Counter()
    for poly in polys:
        for word, coeff in poly.items():
            result[word] += coeff
    return clean(result)


def prod(p, q):
    """Multiply two polynomials in the free associative algebra."""
    result = Counter()
    for word_p, coeff_p in p.items():
        for word_q, coeff_q in q.items():
            result[word_p + word_q] += coeff_p * coeff_q
    return clean(result)


def x(i):
    """The variable x_i."""
    return Counter({(i,): 1})


def comm(p, q):
    """
    Commutator [p,q] in characteristic 2.

    Since char(K)=2, we have [p,q]=pq-qp=pq+qp.
    """
    return add(prod(p, q), prod(q, p))


def c2(a, b):
    """The commutator [x_a,x_b]."""
    return comm(x(a), x(b))


def c3(a, b, c):
    """The left-normed commutator [[x_a,x_b],x_c]."""
    return comm(c2(a, b), x(c))


def S(a, b, c, d, e):
    """
    Expanded form of S(a,b,c,d,e).

    This is obtained from
        [[x_a,x_b][x_c,x_e],x_d]
      + [[x_a,x_c][x_d,x_e],x_b]
      + [[x_a,x_d][x_b,x_e],x_c]

    by using [uv,w]=u[v,w]+[u,w]v in characteristic 2.
    """
    return add(
        prod(c2(a, b), c3(c, e, d)),
        prod(c3(a, b, d), c2(c, e)),
        prod(c2(a, c), c3(d, e, b)),
        prod(c3(a, c, b), c2(d, e)),
        prod(c2(a, d), c3(b, e, c)),
        prod(c3(a, d, c), c2(b, e)),
    )


def f_polynomial():
    """The degree-5 identity f from Asparouhov--Drensky--Koev--Tsiganchev."""
    return add(
        prod(c2(5, 4), c3(2, 1, 3)),
        prod(c3(3, 1, 2), c2(5, 4)),
        prod(c3(4, 1, 3), c2(5, 2)),
        prod(c2(3, 1), c3(4, 2, 5)),
        prod(c2(4, 3), c3(5, 1, 2)),
        prod(c3(5, 3, 4), c2(2, 1)),
    )


def vector(poly, basis):
    """Convert a polynomial to a coordinate vector over F_2."""
    return [poly.get(word, 0) % 2 for word in basis]


def solve_over_f2(matrix, rhs):
    """
    Solve a linear system over F_2.

    The matrix is given by rows. A solution is returned with all free variables
    equal to zero. Raises ValueError if the system is inconsistent.
    """
    m = len(matrix)
    n = len(matrix[0]) if matrix else 0

    rows = [matrix[i][:] + [rhs[i]] for i in range(m)]

    pivot_cols = []
    row = 0

    for col in range(n):
        pivot = None
        for i in range(row, m):
            if rows[i][col] == 1:
                pivot = i
                break

        if pivot is None:
            continue

        rows[row], rows[pivot] = rows[pivot], rows[row]

        for i in range(m):
            if i != row and rows[i][col] == 1:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[row])]

        pivot_cols.append(col)
        row += 1

    for i in range(m):
        if all(rows[i][j] == 0 for j in range(n)) and rows[i][n] == 1:
            raise ValueError("The system has no solution over F_2.")

    solution = [0] * n
    for row_index, col in enumerate(pivot_cols):
        solution[col] = rows[row_index][n]

    return solution


def main():
    perms = list(permutations([1, 2, 3, 4, 5]))
    S_perms = [S(*perm) for perm in perms]
    f = f_polynomial()

    basis = sorted(set().union(*(set(poly.keys()) for poly in S_perms), set(f.keys())))

    # Matrix columns are the coordinates of the permutations of S.
    matrix = [
        [vector(S_perms[j], basis)[i] for j in range(len(perms))]
        for i in range(len(basis))
    ]
    rhs = vector(f, basis)

    solution = solve_over_f2(matrix, rhs)
    selected = [perms[i] for i, coeff in enumerate(solution) if coeff == 1]

    reconstructed = add(*(S(*perm) for perm in selected))

    print("Selected permutations:")
    print(["".join(map(str, perm)) for perm in selected])
    print()
    print("f equals the selected sum of permutations of S:", reconstructed == f)

    assert reconstructed == f


if __name__ == "__main__":
    main()
