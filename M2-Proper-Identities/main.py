import argparse

from computation import compute
from specht import (
    specht_basis,
    gamma_dimension_formula,
    basis_element_to_string,
    basis_element_to_latex,
)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Proper multilinear identities of M2 in characteristic 2."
    )
    parser.add_argument("--n", type=int, default=7, help="degree")
    parser.add_argument("--show-basis", action="store_true", help="print the Specht basis")
    parser.add_argument("--max-print", type=int, default=None, help="maximum number of basis elements to print")
    parser.add_argument("--save-basis", type=str, default=None, help="save the Specht basis to a file")
    parser.add_argument("--latex", action="store_true", help="use LaTeX notation for the basis")
    parser.add_argument("--basis-only", action="store_true", help="only show/save the basis; do not compute the rank")
    args = parser.parse_args()

    n = args.n
    basis = specht_basis(n)
    formatter = basis_element_to_latex if args.latex else basis_element_to_string

    print(f"Degree n = {n}")
    print(f"|Specht basis of Gamma_{n}| = {len(basis)}")
    print(f"Dimension formula          = {gamma_dimension_formula(n)}")

    if args.show_basis:
        print(f"\nSpecht basis of Gamma_{n}:\n")
        limit = len(basis) if args.max_print is None else min(args.max_print, len(basis))

        for i, element in enumerate(basis[:limit], start=1):
            print(f"{i:4d}: {formatter(element)}")

        if limit < len(basis):
            print(f"\n... {len(basis) - limit} more basis elements not printed.")

    if args.save_basis:
        with open(args.save_basis, "w", encoding="utf-8") as f:
            for i, element in enumerate(basis, start=1):
                f.write(f"{i}: {formatter(element)}\n")
        print(f"\nBasis saved to: {args.save_basis}")

    if args.basis_only:
        return

    print("\nComputing the evaluation rank...")
    result = compute(n)

    print(f"Number of nonzero equations = {result['num_equations']}")
    print(f"rank                        = {result['rank']}")
    print(f"dim Gamma_{n}(M2)            = {result['rank']}")
    print(f"dim(Gamma_{n} cap Id(M2))    = {result['identity_dim']}")


if __name__ == "__main__":
    main()
