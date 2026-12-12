"""Exact finite tests of the common-frame gluino reduction, including singular strata."""
import itertools
import sympy as s

count = 0


def check(a, b):
    global count
    if isinstance(a, s.MatrixBase):
        assert (a-b).applyfunc(s.simplify).is_zero_matrix, (a, b)
    else:
        assert s.simplify(a-b) == 0, (a, b)
    count += 1


# Real quaternion blocks give normal, self-dual half overlaps.  Mix one
# kernel block and two nontrivial blocks in a non-coordinate frame.
I = s.eye
Z = s.zeros
R = s.Rational
C = s.diag(*([s.Matrix([[0, -1], [1, 0]])]*6))
U = I(12)
for a, b in ((0, 3), (2, 4), (1, 5), (3, 4)):
    V = I(12)
    for j in (0, 1):
        x, y = 2*a+j, 2*b+j
        V[x, x] = V[y, y] = R(3, 5)
        V[x, y] = -R(4, 5)
        V[y, x] = R(4, 5)
    U = U*V
check(U.T*C*U, C)


def pf(A):
    # Shared subminors are cached by the surviving coordinate mask.
    from functools import cache

    @cache
    def minor(idx):
        if not idx:
            return s.Integer(1)
        i, *rest = idx
        return sum((-1)**k*A[i, j]*minor(tuple(rest[:k]+rest[k+1:]))
                   for k, j in enumerate(rest) if A[i, j] != 0)

    return minor(tuple(range(A.rows)))


def rotor(a, b):
    return a*I(4) + b*s.kronecker_product(s.Matrix([[0, -1], [1, 0]]), s.diag(1, -1))


# Four-coordinate skew blocks with ± complex phases in pairs.
for sign in (-1, 1):
    V = s.diag(sign*I(4), rotor(R(3, 5), R(4, 5)), rotor(0, 1))
    D = U*(I(12)+V)*U.T/2
    check(D.T*C, C*D)
    check(D.T*D, (D+D.T)/2)
    body = pf(C*D)
    check(body, 0 if sign == -1 else R(2, 5))
    for degree in (1, 2, 5):
        M = I(12)-D.T*D
        P = I(12)-M**degree
        K = D.T * sum((M**j for j in range(degree)), Z(12))*C
        check(P*C, D*K)
        check(K.T, -K)
        check(P*K, K*P.T)
        if sign == 1:
            check(K, P*D.inv()*C)
        else:
            check(P*U[:, :4], Z(12, 4))
        for k in (2, 4, 6):
            for start in (0, 2, 5):
                ids = [(start+j*5) % 12 for j in range(k)]
                for bare in (0, 1):
                    A = P[ids, :]
                    G = (P*K).extract(ids, ids)
                    if bare:
                        A[0, :] = I(12)[ids[0], :]
                        G[0, :] = K.extract([ids[0]], ids)
                        G[:, 0] = -G[0, :].T
                    # Pf of joint skew block contracts sources against
                    # (CD)^-1. Each ordered two-row reading uses its negative.
                    J = (C*D).row_join(A.T).col_join((-A).row_join(Z(k)))
                    check((-1)**(k//2)*pf(J), body*pf(G))

# Direct geometric sum at a periodic four-dimensional torus momentum,
# comparing the unit curl image and the clover four-corner multiplier.
for phase in itertools.product((1, -1, s.I, -s.I), repeat=4):
    d = s.Matrix([z-1 for z in phase])
    L = (d.H*d)[0].expand()
    if L == 0:
        continue
    for i, j in itertools.combinations(range(4), 2):
        leaf = d[i]*I(4)[j, :]-d[j]*I(4)[i, :]
        avg = sum((leaf*s.conjugate(phase[i])**a*s.conjugate(phase[j])**b
                   for a, b in itertools.product((0, 1), repeat=2)), Z(1, 4))/4
        w = (2+phase[i]+s.conjugate(phase[i]))*(2+phase[j]+s.conjugate(phase[j]))/16
        check((avg*avg.H)[0]/L, w*(abs(d[i])**2+abs(d[j])**2)/L)
        check((avg*d)[0], 0)
print("passed", count)
