# M2-Proper-Identities

Simple Python code for computing dimensions of spaces of multilinear proper
polynomial identities of \(M_2(K)\), where \(K\) is an infinite field of
characteristic 2.

The code also prints the elements of the Specht basis of \(\Gamma_n\).

## Run

```bash
py main.py --n 7
```

or

```bash
python main.py --n 7
```

## Show the basis

Show the first 30 elements:

```bash
py main.py --n 7 --show-basis --max-print 30 --basis-only
```

Show the whole basis:

```bash
py main.py --n 7 --show-basis --basis-only
```

Save the whole basis:

```bash
py main.py --n 7 --save-basis specht_basis_degree7.txt --basis-only
```

Save the whole basis in LaTeX notation:

```bash
py main.py --n 7 --save-basis specht_basis_degree7.tex --latex --basis-only
```

## Output

The program prints:

- the size of the Specht basis of \(\Gamma_n\);
- the value of the formula
  \[
  \dim \Gamma_n = n!\sum_{k=0}^{n}\frac{(-1)^k}{k!};
  \]
- the rank of the evaluation matrix;
- \(\dim \Gamma_n(M_2(K))\);
- \(\dim(\Gamma_n \cap \operatorname{Id}(M_2(K)))\).

## Method

The program constructs the Specht basis of \(\Gamma_n\), evaluates a generic
element on all substitutions of the basis matrices \(E_{11},E_{12},E_{21},E_{22}\),
and computes the rank of the resulting homogeneous linear system over
characteristic 2.
