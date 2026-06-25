"""Evaluation of Specht basis elements."""

from matrix import Matrix, IDENTITY, comm, mul, encode
from specht import BasisElement


def left_normed_commutator(values: list[Matrix]) -> Matrix:
    result = values[0]
    for value in values[1:]:
        result = comm(result, value)
    return result


def evaluate_basis_element(element: BasisElement, substitution: tuple[Matrix, ...]) -> Matrix:
    """Evaluate one basis element.

    The tuple substitution stores the values of x_1, ..., x_n.
    """
    result = IDENTITY

    for block in element:
        values = [substitution[i - 1] for i in block]
        result = mul(result, left_normed_commutator(values))

    return result


def evaluate_as_int(element: BasisElement, substitution: tuple[Matrix, ...]) -> int:
    return encode(evaluate_basis_element(element, substitution))
