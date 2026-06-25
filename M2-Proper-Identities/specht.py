"""Specht basis for Gamma_n.

A basis element is represented as a tuple of blocks. Each block
(i1, i2, ..., ik) represents the left-normed commutator

    [x_i1, x_i2, ..., x_ik].

The product of blocks represents the product of the corresponding
commutators.
"""

from itertools import permutations
from math import factorial
from fractions import Fraction

Block = tuple[int, ...]
BasisElement = tuple[Block, ...]


def gamma_dimension_formula(n: int) -> int:
    """Return dim Gamma_n = n! * sum_{k=0}^n (-1)^k/k!."""
    s = sum(Fraction((-1) ** k, factorial(k)) for k in range(n + 1))
    return int(factorial(n) * s)


def compositions_with_parts_at_least_two(n: int):
    """Generate all compositions of n with parts >= 2."""
    if n == 0:
        yield ()
        return

    for first_part in range(2, n + 1):
        for rest in compositions_with_parts_at_least_two(n - first_part):
            yield (first_part,) + rest


def is_specht_commutator(block: Block) -> bool:
    """Check the Specht condition i1 > i2 < i3 < ... < ik."""
    return (
        len(block) >= 2
        and block[0] > block[1]
        and all(block[j] < block[j + 1] for j in range(1, len(block) - 1))
    )


def specht_basis(n: int) -> list[BasisElement]:
    """Construct the Specht basis of Gamma_n.

    We split a permutation of 1,...,n into consecutive blocks according
    to a composition of n. A block is accepted when it satisfies the
    Specht condition i1 > i2 < i3 < ... < ik.
    """
    basis: list[BasisElement] = []

    for composition in compositions_with_parts_at_least_two(n):
        for perm in permutations(range(1, n + 1)):
            position = 0
            blocks: list[Block] = []
            ok = True

            for size in composition:
                block = perm[position : position + size]
                position += size

                if not is_specht_commutator(block):
                    ok = False
                    break

                blocks.append(block)

            if ok:
                basis.append(tuple(blocks))

    return basis


def basis_element_to_string(element: BasisElement) -> str:
    """Human-readable form, for example [x2,x1][x5,x3,x4]."""
    return "".join(
        "[" + ",".join(f"x{i}" for i in block) + "]"
        for block in element
    )


def basis_element_to_latex(element: BasisElement) -> str:
    """LaTeX form, for example [x_2,x_1][x_5,x_3,x_4]."""
    return "".join(
        "[" + ",".join(f"x_{{{i}}}" for i in block) + "]"
        for block in element
    )
