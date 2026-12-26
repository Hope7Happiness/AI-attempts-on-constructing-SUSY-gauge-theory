"""Independent exact controls for issue 908. No random draws or floating tests."""
from itertools import combinations, product
from functools import lru_cache
from pathlib import Path
import subprocess
import json

from sympy import I, Matrix, Rational as Q, Symbol, diag, eye, zeros, expand, simplify, prod

PIN = "2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250"
m = Symbol("m", real=True)
J = Matrix([[0, 1], [-1, 0]])
J4 = diag(J, J)
G = diag(1, 1, -1, -1)
C = -J4 * G


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def check_sources():
    base = Path(__file__).resolve().parent
    pins = json.loads((base / "source_blobs.json").read_text())
    for path, blob in pins.items():
        got = subprocess.check_output(
            ["git", "rev-parse", "--verify", PIN + ":" + path], cwd=base, text=True
        ).strip()
        require(got == blob, path)
    print("SYM pinned source blobs", len(pins), PIN)


def pf(a):
    # Expand the ordered Berezin top by the partner of the first coordinate.
    require((a.T + a).applyfunc(expand) == zeros(a.rows), "skew")
    @lru_cache(None)
    def inner(indices):
        if not indices:
            return 1
        return sum((-1)**(j+1) * a[indices[0], indices[j]]
                   * inner(indices[1:j] + indices[j+1:])
                   for j in range(1, len(indices)) if a[indices[0], indices[j]] != 0)
    return expand(inner(tuple(range(a.rows))))


def bordered(A, rows, contact=None):
    F = Matrix.vstack(*rows)
    K = zeros(F.rows) if contact is None else contact
    return pf(A.row_join(-F.T).col_join(F.row_join(K)))


def test_quartet():
    # Rational parametrization of a full pair of quaternionic lines.
    t = Symbol("t", real=True)
    c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    D = Matrix([[c*c,0,c*s,0],[0,c*c,0,c*s],
                [-c*s,0,c*c,0],[0,-c*s,0,c*c]])
    require((D*G + G*D - 2*D*G*D).applyfunc(simplify) == zeros(4), "GW")
    A = C * (D + m*(eye(4)-D))
    # Work directly with complementary Pfaffians, including c=0.
    p = c*c + m*m*s*s
    require(simplify(pf(A)/pf(C)-p) == 0, "vacuum")
    expected = diag((c*c + m*s*s)*J, -(c*c + m*s*s)*J)
    expected += (1-m)*c*s*Matrix.vstack(zeros(2).row_join(J), J.row_join(zeros(2)))
    for i, j in combinations(range(4), 2):
        require(simplify(bordered(A,[eye(4)[i,:],eye(4)[j,:]])/pf(C)
                         - expected[i,j]) == 0, "massive minor")
    top = bordered(A.subs(m,0), [eye(4)[i,:] for i in range(4)], -C.inv())/pf(C)
    require(simplify(top + s*s) == 0, "centered top")
    print("symbolic massive quartet: GW, vacuum, 6 ordered minors, centered top")


def test_strata():
    count = 0
    for rp, rm in [(0,0),(4,0),(0,4),(2,2),(4,4),(6,2),(2,6)]:
        # Pair order is used, with the local Pf(C) divided out.
        c, s = Q(3,5), Q(4,5)
        D = diag(Matrix([[c*c,0,c*s,0],[0,c*c,0,c*s],
                         [-c*s,0,c*c,0],[0,-c*s,0,c*c]]), zeros(rp+rm))
        n = D.rows
        jmat = diag(*([J]*(n//2)))
        gam = diag(1,1,-1,-1,*([1]*rp+[-1]*rm))
        charge = -jmat*gam
        A = charge*(D+m*(eye(n)-D))
        orient = pf(charge)
        p = expand(m**((rp+rm)//2)*(c*c+m*m*s*s))
        require(pf(A)/orient == p, "saturation vacuum")
        basis = eye(n)
        def partner(f):
            return f.conjugate()*jmat
        def signed_pair(f, e):
            rows = [f, partner(f), e, partner(e)]
            F = Matrix.vstack(*rows)
            sig = next(gam[i,i] for i in range(n) if f[i] != 0)
            tau = next(gam[i,i] for i in range(n) if e[i] != 0)
            return sig*tau*bordered(A.subs(m,0),rows,-F*charge.inv()*F.T)/orient
        tr = 0
        for i in range(0,n,2):
            tr += gam[i,i]*bordered(A,[basis[i,:],basis[i+1,:]])/orient
        require(expand((tr-tr.subs(m,-m))/2 - p.diff(m)) == 0, "odd pressure trace")
        for sig in [1,-1]:
            f = Matrix([[i+1+I*(i-3) if gam[i,i] == sig else 0 for i in range(n)]])
            F = sig*bordered(A,[f,partner(f)])/orient
            sq = [signed_pair(f,basis[i,:]) for i in range(0,n,2)]
            require(all(u >= 0 for u in sq), "positive line")
            require(sum(sq) == F.coeff(m,1), "derivative with both zero orientations")
            h = (rp+rm)//4
            mass_odd = expand((F-F.subs(m,-m))/2)
            predicted = m**(2*h+1)*s*s*sum(abs(z)**2 for z in f[:4])
            if h:
                predicted += m**(2*h-1)*(c*c+m*m*s*s)*sum(abs(z)**2 for z in f[4:])
            require(expand(mass_odd-predicted)==0,"all odd coefficients")
            g = Matrix([[i+2-I if gam[i,i] == -sig else 0 for i in range(n)]])
            B = bordered(A,[f,g])/orient
            require(expand(B-(1-m)*m**(2*h)*c*s*(f[0]*g[3]-f[1]*g[2]
                          +f[2]*g[1]-f[3]*g[0]))==0,"mixed coefficient")
            count += 1
        # P(E,...,E) and the distinguished-line version in (16).
        # Selecting all coordinates on one mismatched half is allowed.
        for k in range(2,n//2+1,2):
            centered, only_zero, zero_hits = 0,0,0
            for ids in combinations(range(0,n,2),k):
                rows = [basis[i+t,:] for i in ids for t in (0,1)]
                block = Matrix.vstack(*rows)
                minor = (prod(gam[i,i] for i in ids) *
                         bordered(A.subs(m,0),rows,-block*charge.inv()*block.T)/orient)
                require(minor >= 0,"multi-line positivity")
                centered += minor
                hits = sum(i>=4 for i in ids)
                if hits==k:
                    only_zero += minor
                zero_hits += hits * minor
            require(centered == p.coeff(m,k),"all line expansion")
            require(only_zero == (c*c if k==(rp+rm)//2 else 0),"all zero line expansion")
            require(zero_hits == ((rp+rm)//2)*p.coeff(m,k),"one distinguished zero line")
        if rp+rm:
            kernel = [basis[i,:] for i in range(4,n)]
            value = bordered(A.subs(m,0),kernel)/orient
            require(value == c*c*(-1)**(rm//2), "forced top sign")
            if len(kernel)>2:
                require(bordered(A.subs(m,0),kernel[:-2])==0,"missing kernel")
    print("complementary Pfaffians: 7 kernel strata,",count,"ordered mixed tests")


def test_marks():
    count = 0
    z = Symbol("z")
    # Repetitions, forced zeros and unit modes included.
    for vs in product([Q(0), Q(1,25), Q(9,25), Q(1)], repeat=4):
        factors = [v+m*m*(1-v) for v in vs]
        p = expand(prod(factors))
        h = vs.count(0)
        require(p.coeff(m,2*h) == prod(v for v in vs if v), "leading forced zeros")
        trace = sum(2*m*(1-v)*prod(factors[:i]+factors[i+1:]) for i,v in enumerate(vs))
        require(expand(trace-p.diff(m)) == 0, "polarized trace")
        low = {i for i,v in enumerate(vs) if v<=Q(1,25)}
        q = expand(prod(v + (m*m*(1-v) if i in low else 0) for i,v in enumerate(vs)))
        dq = expand(sum(2*m*(1-vs[i])*prod(factors[:i]+factors[i+1:]) for i in low))
        for j in range(1,5):
            only, any_hit, multi = 0,0,0
            for marks in combinations(range(4), j):
                cost = prod(1-v if i in marks else v for i,v in enumerate(vs))
                hits = len(low.intersection(marks))
                if hits==j:
                    only += cost
                if hits:
                    any_hit += cost
                multi += hits*cost
            require(only==q.coeff(m,2*j),"low only generating function")
            require(2*multi==dq.coeff(m,2*j-1),"distinguished low trace")
            require(0<=only<=any_hit<=multi<=j*any_hit,"trace sandwich")
        # Squared centered exterior norms from direct slot choices.
        # One variable z counts two-slot selections. Low removal sets these
        # slots to zero. A zero factor has only its forced top.
        choices = [v**2 + 2*z*v*(1-v)+z**2*(1-v)**2 for v in vs]
        norm = expand(prod(choices))
        hardnorm = expand(prod(v**2 if i in low else choices[i]
                               for i,v in enumerate(vs)))
        hard = expand(prod(v if i in low else factors[i] for i,v in enumerate(vs)))
        for k in range(9):
            a = [p.coeff(m,2*j) for j in range(k+1)]
            b = [hard.coeff(m,2*j) for j in range(k+1)]
            require(norm.coeff(z,k)==sum(a[i]*a[k-i] for i in range(k+1)),
                    "squared full centered norm")
            loss = (norm-hardnorm).coeff(z,k)
            require(loss==sum(a[i]*a[k-i]-b[i]*b[k-i] for i in range(k+1)),
                    "squared low projection")
            require(loss<=2*sum((a[i]-b[i])*a[k-i] for i in range(k+1)),
                    "truncated norm bound")
        count += 1
    print("four-quartet repeated-height Taylor lists", count)


def test_flat():
    # Last-axis vs first-axis detuning. The transverse real color plane is
    # represented by J with eigenvalues ±i. Spin conventions are literal.
    gamma0 = Matrix([[0,0,0,-I],[0,0,-I,0],[0,I,0,0],[I,0,0,0]])
    gamma3 = Matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
    for gamma, expected in [(gamma3,1),(gamma0,0)]:
        K = -gamma*C.inv()
        require(K[0,3]==expected,"selected spin")
        require(sum(abs(K[0,j])**2 for j in (2,3))==1,"paired square")
        require((J.T*J).trace()*K[0,3] == 2*expected, "antisymmetric readout")
        require(J.trace()*K[0,3]==0, "plain color sum")
    # exp(i t)= (1+i r)/(1-i r), no floating trigonometry.
    r = Symbol("r", positive=True)
    z = (1+I*r)/(1-I*r)
    for gamma in [gamma0,gamma3]:
        D = ((1-(z+1/z)/2)*eye(4)+((z-1/z)/2)*gamma)/2
        require((D*(eye(4)-I*gamma/r)-eye(4)).applyfunc(simplify)==zeros(4), "exact pole")
    for h in [1,3,9,27]:
        z0 = (1+I*Q(1,97))/(1-I*Q(1,97))
        direct = sum(z0**k for k in range(h))/h
        nested = Q(1)
        k = 1
        while k<h:
            nested *= (1+z0**k+z0**(2*k))/3
            k *= 3
        require(simplify(nested-direct)==0,"digit-path phase")
    print("flat AP pole, spin/color distinction and 4 ternary digit means")


def test_grid():
    # Exact counts of the sup-distance R tube via independence of the four
    # coordinates. Check the counting formula on the entire small torus.
    for H,r in [(3,0),(6,1),(9,1),(9,2)]:
        n = 2*H
        good = lambda x: min(x%H, H-(x%H))<=r
        actual = sum(sum(map(good,y))>=3 for y in product(range(n), repeat=4))
        b = 2*r+1
        require(actual == (n//H)**4*(b**4 + 4*(H-b)*b**3), "skeleton count")
    print("four exact periodic edge-tube counts")


def test_union():
    # Projection onto a delocalized real quaternionic line in four cells.
    # Work on one real copy. Tensoring with a paired spin gives the same order.
    E = Matrix.ones(4)/4
    for pins in product((0,1),repeat=4):
        U = diag(*pins)
        c = Q(sum(pins),4)
        require((2*c*U + 2*(eye(4)-U) - E).is_positive_semidefinite,"near compression")
    count = 0
    for xs in product(range(4),repeat=6):
        near = lambda i,j: min((xs[i]-xs[j])%4,(xs[j]-xs[i])%4)<=1
        hits = {i for i in range(6) if any(near(i,j) for j in range(i))}
        for perm in [(0,1,2,3,4,5),(0,4,3,1,2,5),(5,3,1,0,4,2)]:
            close = {max(i,j) for i,j in zip(perm[::2],perm[1::2]) if near(i,j)}
            require(close <= hits,"distinct later endpoints")
            count += 1
    print("16 projected union bounds and",count,"ordered near-pair cases")


if __name__ == "__main__":
    check_sources()
    test_quartet()
    test_strata()
    test_marks()
    test_flat()
    test_grid()
    test_union()
