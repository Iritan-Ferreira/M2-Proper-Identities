from itertools import permutations
from collections import Counter

# ------------------------------------------------------------
# Free associative algebra over F_2 on x1,...,x5
# Monomials are represented by tuples, e.g. (1,2,3,4,5)
# ------------------------------------------------------------

def clean(p):
    return Counter({w: c % 2 for w, c in p.items() if c % 2})

def add(*polys):
    r = Counter()
    for p in polys:
        for w, c in p.items():
            r[w] += c
    return clean(r)

def prod(p, q):
    r = Counter()
    for w, c in p.items():
        for v, d in q.items():
            r[w + v] += c * d
    return clean(r)

def x(i):
    return Counter({(i,): 1})

def comm(p, q):
    # characteristic 2: [p,q] = pq + qp
    return add(prod(p, q), prod(q, p))

def c2(a, b):
    return comm(x(a), x(b))

def c3(a, b, c):
    return comm(c2(a, b), x(c))

# ------------------------------------------------------------
# Polynomials S, T, f
# ------------------------------------------------------------

def S(a, b, c, d, e):
    return add(
        prod(c2(a, b), c3(c, e, d)),
        prod(c3(a, b, d), c2(c, e)),
        prod(c2(a, c), c3(d, e, b)),
        prod(c3(a, c, b), c2(d, e)),
        prod(c2(a, d), c3(b, e, c)),
        prod(c3(a, d, c), c2(b, e))
    )

def T(a, b, c, d, e):
    return add(
        prod(c3(a, b, c), c2(d, e)),
        prod(c3(a, b, d), c2(e, c)),
        prod(c3(a, b, e), c2(c, d))
    )

def f(a, b, c, d, e):
    return add(
        prod(c2(e, d), c3(b, a, c)),
        prod(c3(c, a, b), c2(e, d)),
        prod(c3(d, a, c), c2(e, b)),
        prod(c2(c, a), c3(d, b, e)),
        prod(c2(d, c), c3(e, a, b)),
        prod(c3(e, c, d), c2(b, a))
    )

# ------------------------------------------------------------
# Build the linear system over F_2:
# S(1,2,3,4,5) = sum alpha_sigma f(sigma) + sum beta_tau T(tau)
# ------------------------------------------------------------

target = S(1, 2, 3, 4, 5)

perms = list(permutations([1, 2, 3, 4, 5]))

f_perms = [f(*p) for p in perms]
T_perms = [T(*p) for p in perms]
all_cols = f_perms + T_perms
all_labels = [("f", p) for p in perms] + [("T", p) for p in perms]

# Basis = all associative words appearing in target or in the columns
basis = sorted(
    set(target.keys()).union(*[set(p.keys()) for p in all_cols])
)

def vec(p):
    return [p.get(w, 0) % 2 for w in basis]

A = [[vec(all_cols[j])[i] for j in range(len(all_cols))] for i in range(len(basis))]
b = vec(target)

# ------------------------------------------------------------
# Gaussian elimination over F_2
# ------------------------------------------------------------

m, n = len(A), len(A[0])
rows = [A[i] + [b[i]] for i in range(m)]

pivot_cols = []
r = 0

for c in range(n):
    pivot = None
    for i in range(r, m):
        if rows[i][c] == 1:
            pivot = i
            break
    if pivot is None:
        continue

    rows[r], rows[pivot] = rows[pivot], rows[r]

    for i in range(m):
        if i != r and rows[i][c] == 1:
            rows[i] = [a ^ bb for a, bb in zip(rows[i], rows[r])]

    pivot_cols.append(c)
    r += 1

# Check consistency
for i in range(m):
    if all(rows[i][j] == 0 for j in range(n)) and rows[i][n] == 1:
        raise ValueError("The system has no solution.")

# One solution: free variables = 0
sol = [0] * n
for row_index, col in enumerate(pivot_cols):
    sol[col] = rows[row_index][n]

selected_f = [all_labels[i][1] for i, coeff in enumerate(sol[:len(perms)]) if coeff == 1]
selected_T = [all_labels[i][1] for i, coeff in enumerate(sol[len(perms):], start=len(perms)) if coeff == 1]

print("Selected permutations of f:")
print(selected_f)
print(["".join(map(str, p)) for p in selected_f])
print()

print("Selected permutations of T:")
print(selected_T)
print(["".join(map(str, p)) for p in selected_T])
print()

rhs = add(
    *[f(*p) for p in selected_f],
    *[T(*p) for p in selected_T]
)

print("S12345 = selected sum of permutations of f and T?", rhs == target)
