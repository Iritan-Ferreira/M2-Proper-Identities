"""Rank computation for Gamma_n."""

from itertools import product

from evaluation import evaluate_as_int
from gaussian import rank_binary_rows
from matrix import BASIS_M2
from specht import specht_basis, gamma_dimension_formula


def compute(n: int) -> dict[str, int]:
    basis = specht_basis(n)
    dim_gamma = gamma_dimension_formula(n)

    rows: list[int] = []

    for substitution in product(BASIS_M2, repeat=n):
        row_11 = 0
        row_12 = 0
        row_21 = 0
        row_22 = 0

        for j, element in enumerate(basis):
            value = evaluate_as_int(element, substitution)

            if value & 1:
                row_11 |= 1 << j
            if value & 2:
                row_12 |= 1 << j
            if value & 4:
                row_21 |= 1 << j
            if value & 8:
                row_22 |= 1 << j

        for row in (row_11, row_12, row_21, row_22):
            if row:
                rows.append(row)

    rank = rank_binary_rows(rows)

    return {
        "n": n,
        "basis_size": len(basis),
        "dim_gamma_formula": dim_gamma,
        "rank": rank,
        "identity_dim": dim_gamma - rank,
        "num_equations": len(rows),
    }
