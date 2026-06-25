"""Gaussian elimination over F_2 using integer rows."""


def rank_binary_rows(rows: list[int]) -> int:
    basis: dict[int, int] = {}

    for row in rows:
        x = row
        while x:
            pivot = x.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = x
                break
            x ^= basis[pivot]

    return len(basis)
