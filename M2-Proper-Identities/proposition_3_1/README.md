# Verification of Proposition 3.1

This folder contains the Python scripts used to verify the decompositions in Proposition 3.1.

All computations are performed in the free associative algebra over the field \(\mathbb{F}_2\). Monomials are represented as words, and polynomials are represented as dictionaries or counters whose coefficients are reduced modulo \(2\).

No external Python packages are required.

## Files

### `verify_f_in_S.py`

This script verifies that the polynomial \(f\) from Asparouhov--Drensky--Koev--Tsiganchev is a consequence of \(S\).

More precisely, it expands all multilinear permutations of \(S\), solves a linear system over \(\mathbb{F}_2\), prints the selected permutations, and verifies the equality

\[
f =
S_{12435}+S_{12453}+S_{12534}+S_{12543}+S_{13452}
+S_{21345}+S_{21453}+S_{23451}+S_{31245}
+S_{31524}+S_{31542}+S_{41235}+S_{41352}.
\]

Expected final output:

```text
f equals the selected sum of permutations of S: True
```

This proves, by direct expansion, that

\[
f\in \langle S\rangle^T.
\]

### `verify_S_in_f_T.py`

This script verifies the decomposition of \(S_{12345}\) exactly as it appears in the proof of Proposition 3.1.

It checks that

\[
S_{12345}=F+G,
\]

where

\[
\begin{aligned}
F={}&
f_{12345}+f_{12354}+f_{12435}+f_{12453}+f_{12534}+f_{12543}
+f_{13245}+f_{13254}\\
&+f_{13425}+f_{13452}+f_{13524}+f_{13542}
+f_{14523}+f_{15234}+f_{15243}
+f_{23415}+f_{23514},
\end{aligned}
\]

and

\[
G=
T_{12345}+T_{13245}+T_{15234}+T_{23145}.
\]

Expected final output:

```text
S_12345 equals the selected sum of permutations of f and T: True
```

This proves, by direct expansion, that

\[
S\in \langle f,T\rangle^T.
\]

### `verify_S_in_f_T_with_permutations.py`

This script performs an independent linear-algebra verification of the inclusion

\[
S\in \langle f,T\rangle^T.
\]

Instead of using the decomposition already written in the article, it expands all multilinear permutations of \(f\) and \(T\), solves the corresponding linear system over \(\mathbb{F}_2\), prints the selected permutations of \(f\) and \(T\), and verifies that their sum is equal to \(S_{12345}\).

The solution obtained by Gaussian elimination need not be unique. Therefore, the list of selected permutations printed by this script may differ from the decomposition displayed in the article. However, the final verification confirms that the obtained decomposition is correct.

Expected final output:

```text
S12345 = selected sum of permutations of f and T? True
```

## How to run

From this folder, run:

```bash
python3 verify_f_in_S.py
python3 verify_S_in_f_T.py
python3 verify_S_in_f_T_with_permutations.py
```

Alternatively, on some systems, use:

```bash
python verify_f_in_S.py
python verify_S_in_f_T.py
python verify_S_in_f_T_with_permutations.py
```

## Mathematical conclusion

The two identities verified by these scripts imply

\[
f\in \langle S\rangle^T
\qquad\text{and}\qquad
S\in \langle f,T\rangle^T.
\]

Consequently,

\[
\langle f,T\rangle^T=\langle S,T\rangle^T.
\]

These computations support Proposition 3.1 by direct expansion in the free associative algebra over \(\mathbb{F}_2\).
