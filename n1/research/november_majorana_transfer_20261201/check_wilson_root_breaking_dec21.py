"""Root partitions, CAR sum counts, charged hopping signs and signed EOM."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from runpy import run_path

import sympy as sp

api = run_path(str(Path(__file__).parent.parent /
    "joint65_20261209/wilson/check_equation_surplus_defect_dec09.py"))
rho, word, row, integral = (api[t] for t in ("weight", "prod", "row_poly", "integral"))
gamma, C, adj = (api[t] for t in ("gamma", "charge", "adj"))
count = Counter()


def check(group, passed):
    if not passed:
        raise AssertionError(group)
    count[group] += 1


def groups(n):
    if not n:
        yield ()
        return
    for part in groups(n-1):
        yield part+((n-1,),)
        for i in range(len(part)):
            yield part[:i]+(part[i]+(n-1,),)+part[i+1:]


def powers():
    for n in range(1, 10, 2):
        for part in groups(n):
            if min(map(len, part)) < 2:
                continue
            for q in range(min(n, 3)+1):
                p = n-q
                free = [len(g) for g in part if min(g) >= q]
                f = len(free)
                odd_gain = int(q == 0)
                check("root selection", p+q == sum(map(len, part)))
                if q == 0:
                    check("odd group", p >= 3 and any(d % 2 for d in free))
                    fmax, bound, degree = (p-1)//2, p-2, 2
                elif q == 1:
                    check("pinned", p >= 2 and any(max(g) >= q and min(g) < q for g in part))
                    fmax, bound, degree = p//2-1, p+2, 2
                elif q == 2:
                    if p == 1:
                        check("single triple", len(part) == 1)
                        check("projected power", -1+6+5-2*4 == 2)
                        continue
                    fmax, bound, degree = (p-1)//2, p+1, 1
                else:
                    fmax, bound, degree = p//2, p, 0
                check("number of free roots", f <= fmax)
                check("doubled a-power", -9+3*q+5*p-8*f+3*odd_gain == bound+8*(fmax-f))
                check("doubled M-power", p-2*f+odd_gain == degree+2*(fmax-f))
                check("macroscopic loss", (8-3*2)*(fmax-f) >= 0)
                if q > p:
                    check("arbitrary size", q >= 2 and bound-3*degree >= 0)
    for k, ell in product(range(40), repeat=2):
        if not (k+ell) % 2:
            continue
        for q in range(max(0, k-ell), min(k, 3)+1):
            p = ell-k+q
            check("parity", (p+q) % 2 == 1)
            check("ordinary pair", 3*(k-q)+5*(ell-p) == 8*(k-q))
            if k > ell:
                check("surplus", (q, p) in ((1, 0), (2, 1), (3, 0), (3, 2)))
    # The shell in max norm has exactly this cardinality.
    for t in range(1, 201):
        shell = (2*t+1)**3-(2*t-1)**3
        check("summable shell", Q(shell, (1+t*t)**2) <= Q(26, t*t))
    for sites in range(3, 9):
        for roots in product(range(3), repeat=sites):
            total = Counter(roots)
            joint = Counter(roots[x] for x in range(sites)
                            if roots[x] == roots[(x+1) % sites])
            check("Cauchy sizes", sum(joint.values())*sum(total.values()) <= sites**2)
            for d in (3, 5, 7):
                M = max(total.values())
                check("cross anticommutator count",
                      sum(total[z]**((d-1)//2)*total[w]**((d-1)//2)
                          for z, w in zip(roots, roots[1:]+roots[:1])) <= sites*M**(d-1))


def hop():
    I = sp.eye(4)
    R = sp.Matrix([[3, -4, 0], [4, 3, 0], [0, 0, 5]])/5
    check("adjoint rotation", R.T*R == sp.eye(3) and R.det() == 1)
    for i in range(3):
        du = sum((R.T[i, j]*(-R.T*adj[j]) for j in range(3)), sp.zeros(3))
        check("incoming generator", du == -adj[i]*R.T)
        for mu, seam in product(range(4), (1, -1)):
            P, H = (I-gamma[mu])/2, (I+gamma[mu])/2
            check("completeness", P+H == I and P*H == H*P == sp.zeros(4))
            check("idempotents", P*P == P and H*H == H)
            for orientation in (1, -1):
                U = R if orientation == 1 else R.T
                left = P if orientation == 1 else H
                right = I-left
                dU = adj[i]*R if orientation == 1 else du
                reverse = -U.T*dU*U.T
                A = -seam*sp.kronecker_product(C*left, dU)
                B = -seam*sp.kronecker_product(C*right, reverse)
                check("derivative", A == -orientation*seam*sp.kronecker_product(
                    C*left, adj[i]*U))
                check("swapped coefficient", B == -A.T and A != sp.zeros(12))
                check("two orders", (A-B.T)/4 == A/2)


def contact():
    # Three time slices in a charge-paired temporal spin block.
    # The last test has a parallel section and vanishing undivided vacuum.
    N = 3
    spin = sp.diag(1, -1)
    charge = sp.kronecker_product(sp.eye(N), sp.Matrix([[0, 1], [-1, 0]]))
    I = sp.eye(2*N)
    for holonomy, b in ((1, 1), (1, 2), (-1, 1), (-1, 3)):
        shift = sp.Matrix([[0, 1, 0], [0, 0, 1], [-holonomy, 0, 0]])
        check("thermal seam", shift**3 == -holonomy*sp.eye(N))
        P = sp.kronecker_product(sp.eye(N), (sp.eye(2)-spin)/2)
        T = sp.kronecker_product(shift, sp.eye(2))
        D = b*I-P*T-(I-P)*T.T
        check("skew charge", D.T*charge == charge*D)
        w = rho(charge*D)
        vac = integral(w, 2*N)
        check("null stratum", (vac == 0) == (b == 1 and holonomy == -1))
        def two(u, v):
            return integral(word([w, row(u), row(v)]), 2*N)
        for projector, transport in ((P, T), (I-P, T.T)):
            check("projected hop", projector*transport == projector*(b*I-D))
            seen = set()
            for i, j in product(range(2*N), repeat=2):
                u = (projector*transport)[i, :]
                v = I[j, :]
                rhs = two((b*projector)[i, :], v)
                contact = (projector*charge.inv())[i, j]*vac
                check("ordered contact", two(u, v) == rhs-contact)
                check("opposite order", two(v, u) == -rhs+contact)
                if contact:
                    seen.add(i//2)
            check("contact sensitive", len(seen) == (N if vac else 0))


if __name__ == "__main__":
    powers()
    hop()
    contact()
    print(dict(count))
    print("PASS", sum(count.values()), "exact assertions")
