#!/usr/bin/env python3
"""
Verification for Proposition 3.1: S is a consequence of f and T.

This script works in the free associative algebra over F_2 and verifies the
identity

    S_12345 = F + G,

where F is the sum of the listed permutations of f and G is the sum of the
listed permutations of T.

No external dependencies are required.
"""


def add(p, q):
    """Add two polynomials over F_2."""
    result = p.copy()
    for word, coeff in q.items():
        result[word] = (result.get(word, 0) + coeff) % 2
        if result[word] == 0:
            del result[word]
    return result


def mul(p, q):
    """Multiply two polynomials in the free associative algebra."""
    result = {}
    for word_p, coeff_p in p.items():
        for word_q, coeff_q in q.items():
            new_word = word_p + word_q
            result[new_word] = (result.get(new_word, 0) + coeff_p * coeff_q) % 2
            if result[new_word] == 0:
                del result[new_word]
    return result


def x(i):
    """The variable x_i."""
    return {(i,): 1}


def comm(p, q):
    """
    Commutator [p,q] in characteristic 2.

    Since char(K)=2, we have [p,q]=pq-qp=pq+qp.
    """
    return add(mul(p, q), mul(q, p))


def lcomm(*args):
    """Left-normed commutator [a_1,...,a_n]."""
    poly = args[0]
    for q in args[1:]:
        poly = comm(poly, q)
    return poly


def S(sequence):
    """The polynomial S evaluated on the variables indexed by sequence."""
    x1, x2, x3, x4, x5 = [x(i) for i in sequence]
    return add(
        add(
            comm(mul(comm(x1, x2), comm(x3, x5)), x4),
            comm(mul(comm(x1, x3), comm(x4, x5)), x2),
        ),
        comm(mul(comm(x1, x4), comm(x2, x5)), x3),
    )


def T(sequence):
    """The polynomial T evaluated on the variables indexed by sequence."""
    x1, x2, x3, x4, x5 = [x(i) for i in sequence]
    return add(
        add(
            mul(lcomm(x1, x2, x3), comm(x4, x5)),
            mul(lcomm(x1, x2, x4), comm(x5, x3)),
        ),
        mul(lcomm(x1, x2, x5), comm(x3, x4)),
    )


def f(sequence):
    """
    The degree-5 identity f from Asparouhov--Drensky--Koev--Tsiganchev,
    evaluated on the variables indexed by sequence.
    """
    x1, x2, x3, x4, x5 = [x(i) for i in sequence]
    terms = [
        mul(comm(x5, x4), lcomm(x2, x1, x3)),
        mul(lcomm(x3, x1, x2), comm(x5, x4)),
        mul(lcomm(x4, x1, x3), comm(x5, x2)),
        mul(comm(x3, x1), lcomm(x4, x2, x5)),
        mul(comm(x4, x3), lcomm(x5, x1, x2)),
        mul(lcomm(x5, x3, x4), comm(x2, x1)),
    ]

    result = {}
    for term in terms:
        result = add(result, term)

    return result


def seq(string):
    """Convert a string such as '12345' into the tuple (1,2,3,4,5)."""
    return tuple(map(int, string))


def sum_polynomials(polys):
    """Sum a list of polynomials over F_2."""
    result = {}
    for poly in polys:
        result = add(result, poly)
    return result


def main():
    f_terms = [
        "12345", "12354", "12435", "12453", "12534", "12543",
        "13245", "13254", "13425", "13452", "13524", "13542",
        "14523", "15234", "15243", "23415", "23514",
    ]

    T_terms = ["12345", "13245", "15234", "23145"]

    rhs = sum_polynomials(
        [f(seq(term)) for term in f_terms]
        + [T(seq(term)) for term in T_terms]
    )

    lhs = S(seq("12345"))

    print("S_12345 equals the selected sum of permutations of f and T:", rhs == lhs)

    assert rhs == lhs


if __name__ == "__main__":
    main()
