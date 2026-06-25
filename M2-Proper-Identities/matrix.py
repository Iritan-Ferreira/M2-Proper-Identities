"""Readable 2x2 matrix operations in characteristic 2."""

Matrix = tuple[tuple[int, int], tuple[int, int]]

E11: Matrix = ((1, 0), (0, 0))
E12: Matrix = ((0, 1), (0, 0))
E21: Matrix = ((0, 0), (1, 0))
E22: Matrix = ((0, 0), (0, 1))

IDENTITY: Matrix = ((1, 0), (0, 1))
BASIS_M2 = (E11, E12, E21, E22)


def add(A: Matrix, B: Matrix) -> Matrix:
    return (
        ((A[0][0] + B[0][0]) % 2, (A[0][1] + B[0][1]) % 2),
        ((A[1][0] + B[1][0]) % 2, (A[1][1] + B[1][1]) % 2),
    )


def mul(A: Matrix, B: Matrix) -> Matrix:
    return (
        (
            (A[0][0] * B[0][0] + A[0][1] * B[1][0]) % 2,
            (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % 2,
        ),
        (
            (A[1][0] * B[0][0] + A[1][1] * B[1][0]) % 2,
            (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % 2,
        ),
    )


def comm(A: Matrix, B: Matrix) -> Matrix:
    # [A,B] = AB - BA. In characteristic 2, minus equals plus.
    return add(mul(A, B), mul(B, A))


def encode(A: Matrix) -> int:
    """Encode a matrix as four bits, used internally for rank computation."""
    return A[0][0] | (A[0][1] << 1) | (A[1][0] << 2) | (A[1][1] << 3)
