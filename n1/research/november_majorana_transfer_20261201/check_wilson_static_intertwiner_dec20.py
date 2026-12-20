"""Spin channels and the unscaled current in finite Wilson comparisons."""
from collections import Counter
from itertools import product
from math import comb
from sympy import I, Matrix, Rational as Q, eye, zeros, kronecker_product as kron

counts = Counter()


def check(key, cond):
    if not cond:
        raise AssertionError(key)
    counts[key] += 1


pauli = (Matrix([[0,1],[1,0]]), Matrix([[0,-I],[I,0]]), Matrix.diag(1,-1))


def fundamentals(n):
    return [[kron(*(s/2 if k == x else eye(2) for k in range(n))) for s in pauli]
            for x in range(n)]


def swap(n, a, b):
    # Swap two tensor places in the computational basis.
    out = zeros(2**n)
    for x in range(2**n):
        y = list(format(x, f"0{n}b"))
        y[a], y[b] = y[b], y[a]
        out[int("".join(y), 2), x] = 1
    return out


def hamiltonian(g, J):
    n = len(J)
    d = J[0][0].rows
    return 2*sum((g[x,y]*J[x][i]*J[y][i] for x,y,i in
                  product(range(n), range(n), range(3))), zeros(d))


def diag_real(z):
    return z.expand().as_real_imag()[0]


def test_forms(n):
    d = 2**n
    J = fundamentals(n)
    P, Q1 = swap(n,0,1), swap(n,1,2)
    A = eye(d) + I*P + 2*Q1 + P*Q1
    u = Matrix([k+1+I*(k*k % 7) for k in range(d)])
    U = (A*u).expand()
    out = J[-1:]+J[:-1]
    for i in range(3):
        total = sum((v[i] for v in J),zeros(d))
        check("intertwines", (A*total-total*A).expand() == zeros(d))
    for t in range(3):
        # Positive symmetric arrays need not be translation invariant.
        B = Matrix(n,n,lambda x,y: ((x+2*y+t)**2+3*x+1) % 11)
        g = B.T*B+eye(n)
        a = Matrix([i*t-3 for i in range(n)])
        v = Matrix.ones(n,1)
        g2 = g+a*v.T+v*a.T+7*v*v.T
        h, k = hamiltonian(g,J), hamiltonian(g,out)
        check("ordered input", (h*A.H*A-A.H*A*h).expand() != zeros(d))
        grad = 0
        current = 0
        grad_o = 0
        current_o = 0
        reverse = 0
        for i in range(3):
            M = [(A*J[x][i]-out[x][i]*A).expand() for x in range(n)]
            O = [((A.H*M[x]+M[x].H*A)/2).expand() for x in range(n)]
            check("current sum", sum(O,zeros(d)) == zeros(d))
            check("gradient sum", sum(M,zeros(d)) == zeros(d))
            X = [(m*u).expand() for m in M]
            Y = [(o*u).expand() for o in O]
            Z = [(r[i]*u).expand() for r in J]
            for x,y in product(range(n),repeat=2):
                dx = diag_real(X[x].dot(X[y],hermitian=True))
                dy = diag_real(Y[x].dot(Z[y],hermitian=True))
                grad += 2*g[x,y]*dx
                grad_o += 2*g2[x,y]*dx
                current -= 4*g[x,y]*dy
                current_o -= 4*(g[x,y]-a[y])*dy
                reverse += 4*g[x,y]*dy
                check("gradient norm", x != y or dx >= 0)
        target = diag_real((U.H*k*U)[0]-(U.H*A*h*u)[0])
        check("kinetic term", grad >= 0)
        check("root cancels", grad_o == grad and current_o == current)
        check("thermal energy", grad + current == target)
        check("wrong sign detected", grad + reverse != target)


def endpoints():
    J = fundamentals(2)
    singlet = Matrix([0,1,-1,0])
    triplet = (eye(4)[:,0], Matrix([0,1,1,0]), eye(4)[:,3])
    for m in range(1,15):
        for n in range(m):
            a,b = Q(m,17), Q(n,17)
            h = hamiltonian(Matrix([[a,b],[b,a]]),J)
            r = 2*(a-b)
            check("singlet", h*singlet == Q(3,2)*r*singlet)
            for v in triplet:
                check("triplet", h*v == (4*a-r/2)*v)
            check("gap", 4*a-r/2-Q(3,2)*r == 4*b)


def irreps():
    old = Counter({0:1})
    for n in range(1,33):
        cur = Counter()
        for k in old:
            cur[k+1] += old[k]
            if k:
                cur[k-1] += old[k]
        check("full product", sum(c*(j+1) for j,c in cur.items())==2**n)
        for k,c in cur.items():
            b = (n-k)//2
            check("multiplicity", c == comb(n,b)-(comb(n,b-1) if b else 0))
            check("parity", k%2 == n%2)
        old = cur


if __name__ == "__main__":
    for n in (3,4):
        test_forms(n)
    endpoints()
    irreps()
    print(dict(counts))
    print("PASS", sum(counts.values()))
