"""Rational chiral circle tests. Each real entry stands for two spin partners."""
import itertools
import sympy as sp

I = sp.eye(4)
J = sp.eye(2)
gamma = sp.diag(1, 1, -1, -1)
U = I[[0, 2], :]
R = I[[1, 3], :]


def hs2(A):
    return 2 * sum(v**2 for v in A)


def histories():
    # The involution has trace 0 or ±4 before spin duplication.
    for signs in itertools.product((1, -1), repeat=4):
        if sum(signs) not in (-4, 0, 4):
            continue
        for line in ([1, 0, 0, 0], [1, 2, 0, -3], [1, 2, 3, 4],
                     [0, 1, 0, 1], [-2, 3, 4, 1], [3, 0, 1, 0]):
            z = sp.Matrix(line)
            W = I - 2*z*z.T/z.dot(z)
            A = (I+gamma*W*sp.diag(*signs)*W.T)/2
            assert A+A.T == 2*A.T*A
            assert gamma*A*gamma == A.T
            assert 2*(4-A.rank()) % 4 == 0
            yield A


def step(A, t):
    F = A+t*U.T*U*(I-A)
    rho = abs(F.det())  # determinant square root after spin duplication
    assert 0 <= rho <= 1
    D = R*A*R.T
    assert bool(rho) == bool(D.det())
    if not rho:
        return None
    S = U*A*U.T-U*A*R.T*D.inv()*R*A*U.T
    H = t*J+(1-t)*S
    out = U*A*F.inv()*U.T
    assert out == S*H.inv()
    assert rho == abs(D.det()*H.det())
    assert S+S.T == 2*S.T*S
    assert out+out.T == 2*out.T*out
    assert A.rank()-2 == out.rank()
    return A, out, rho, max(0, (4-A.rank())//2-1)


def variance(values):
    mass = sum(w for w, _ in values)
    mean = sum((w*a for w, a in values), sp.zeros(values[0][1].rows))/mass
    assert sum(w*hs2(a-mean) for w, a in values) == mass*(2*sp.trace(mean)-hs2(mean))
    return mass**2*(2*sp.trace(mean)-hs2(mean))


def verify():
    cases = list(histories())
    cases.extend([sp.zeros(4), I])
    count = skipped = unmatched = 0
    for b, c in [(3, 9), (3, 27), (9, 243), (3, 3)]:
        t = sp.Rational(b+1, c+1)
        live = [r for A in cases if (r := step(A, t)) is not None]
        skipped += len(cases)-len(live)
        for (A, out, rho, k), (B, other, sigma, m) in itertools.combinations_with_replacement(live, 2):
            assert rho*sigma*hs2(out-other) <= t**(2+2*k+2*m)*hs2(A-B)
            if sp.trace(gamma*A) != sp.trace(gamma*B):
                unmatched += 1
            count += 1
        fine = [(i+1, A) for i,A in enumerate(cases)]
        coarse = [(i*rho, out) for i,A in fine if (r := step(A,t)) is not None
                  for _,out,rho,_ in [r]]
        assert variance(coarse) <= t*t*variance(fine)
    # Two full-rank quaternionic examples with scalar shrink only.
    # Near the zero eigenvalue the normalized two-copy variance expands.
    q = sp.Rational(1,100)
    t = sp.Rational(1,3)
    def circle(x):
        return sp.Matrix([[x*x,x],[-x,x*x]])/(1+x*x)
    def shrink(A):
        return A*(t*J+(1-t)*A).inv()
    assert hs2(shrink(circle(q))-shrink(circle(-q))) > hs2(circle(q)-circle(-q))
    # Retain an entire chiral pair from the first system and the
    # opposite pair from a second system. The complement in each is
    # identically one. This gives balanced retained spin multiplicities
    # and allows a surviving index four, impossible on just one plus
    # and one minus line with the fourfold index condition.
    for blocks in (1, 2, 3):
        for t in (sp.Rational(2,5), sp.Rational(1,7)):
            mixed = sp.diag(*([0,0,1,1]*blocks))
            identity = sp.eye(mixed.rows)
            H = t*identity+(1-t)*mixed
            rho = abs(H.det())
            out = mixed*H.inv()
            assert rho == t**(2*blocks)
            assert rho*hs2(out-identity) == t**(2+2*(blocks-1))*hs2(mixed-identity)
            count += 1
            unmatched += 1
    assert skipped and unmatched
    print(f"PASS: {count} pairs ({unmatched} unequal indices), {skipped} null cases, "
          "4 variance comparisons, normalized expansion witness")


if __name__ == "__main__":
    verify()
