"""Exact finite checks of the filled-state dilation and ordered source expansion."""
from itertools import product
from sympy import Matrix, I, Rational, eye, zeros, diag, kronecker_product as kron

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


def multiply(mats, dim):
    out = eye(dim)
    for m in mats:
        out = out*m
    return out


def select(bitmap, q):
    return [j for j in range(q) if bitmap & (1 << (q-1-j))]


def annihilators(q):
    return [kron(*([diag(1, -1)]*j + [Matrix([[0, 1], [0, 0]])] +
                   [eye(2)]*(q-1-j))) for j in range(q)]


def word(ops, a, b):
    q = len(ops)
    return multiply([ops[i] for i in select(a, q)] +
                    [ops[j].H for j in select(b, q)], ops[0].rows)


# Generate each matrix unit through the fully occupied projection, then
# independently expand that projection in the empty-mode projectors.
for q in (1, 2, 3):
    cs = annihilators(q)
    n = 2**q
    empty = [c*c.H for c in cs]
    full = multiply([eye(n)-p for p in empty], n)
    check(full[n-1, n-1] == 1 and full.trace() == 1)
    for a, b in product(range(n), repeat=2):
        u = word(cs, n-1-a, 0)
        v = word(cs, n-1-b, 0)
        direct = u*full*v.H
        check(direct[a, b]**2 == 1)
        check(sum(abs(t) for t in direct) == 1)
        pieces = zeros(n)
        for t in range(n):
            piece = u*multiply([empty[i] for i in select(t, q)], n)*v.H
            if t & (n-1-a) or t & (n-1-b):
                check(piece == zeros(n))
            else:
                w = word(cs, (n-1-a) | t, (n-1-b) | t)
                check(piece == w or piece == -w)
            pieces += (-1)**t.bit_count()*piece
        check(pieces == direct)
    check(n**3 == 8**q)


def lincomb(U, ops, i):
    return sum((U[i, j]*ops[j] for j in range(len(ops))), zeros(ops[0].rows))


def compress(B, at=3):
    return B[at:16:4, at:16:4].expand()


c = annihilators(2)
parity = diag(1, -1, -1, 1)
d = [kron(parity, a) for a in c]
# Mix a creator into the physical linear space by a CAR rotation.
b = [(3*c[0]+4*c[1].H)/5, (3*c[1]-4*c[0].H)/5]
for phase in (1, I, -1, -I):
    U = Matrix([[3, 4*phase], [-4*phase.conjugate(), 3]])/5
    check(U*U.H == eye(2))
    L = U*diag(Rational(3, 5), Rational(5, 13))*U.H
    D = U*diag(Rational(4, 5), Rational(12, 13))*U.H
    check(L*L+D*D == eye(2))
    A = [lincomb(L, b, i).expand() for i in range(2)]
    C = [(kron(A[i], eye(4))+lincomb(D, d, i)).expand() for i in range(2)]
    for i, j in product(range(2), repeat=2):
        check((C[i]*C[j]+C[j]*C[i]).expand() == zeros(16))
        check((C[i]*C[j].H+C[j].H*C[i]).expand() == int(i == j)*eye(16))
        check((A[i]*A[j].H+A[j].H*A[i]).expand() == (L*L)[i, j]*eye(4))
    for a, k in product(range(4), repeat=2):
        check(compress(word(C, a, k)) == word(A, a, k).expand())
    check(compress(C[0]*C[0].H, 0) != A[0]*A[0].H)
    check(compress(C[0].H*C[0]) == (eye(4)-A[0]*A[0].H).expand())
    check(compress(C[0].H*C[0]) != A[0].H*A[0])
    E = [(t*t.H).expand() for t in C]
    check(E[0]*E[1] == E[1]*E[0])
    check(compress(E[0]*E[1]) == -(A[0]*A[1]*A[0].H*A[1].H).expand())
    check(compress(E[0]*E[1]) != compress(E[0])*compress(E[1]))
    for y in (Rational(1, 3), Rational(-1, 2), Rational(3, 2)):
        # Symmetric involutions on distinct modes.
        factors = [eye(16)+I*y*(2*e-eye(16)) for e in E]
        T = (factors[0]*factors[1]).expand()
        check((T.H*T).expand() == (1+y*y)**2*eye(16))
        S = compress(T)
        gram = sum((T[j:16:4, 3:16:4].H*T[j:16:4, 3:16:4] for j in range(3)), zeros(4))
        check((gram+S.H*S).expand() == (1+y*y)**2*eye(4))


# Disjoint translated source supports and extra retained links on a line.
for N in range(7, 31):
    for length in range(2, (N-1)//2+1):
        tested = set(range(length))
        retained = {length, N-1}
        support = {(j*j+1) % N for j in range(1, 5)}
        bad = lambda X, Y: {(x-y) % N for x in X for y in Y}
        forbidden = (bad(support, support) | bad(tested, tested)
                     | bad(retained, tested) | bad(tested, retained))
        check(len(forbidden) <= len(bad(support, support))+2*length+2*length*len(retained))
        allowed = set(range(N))-forbidden
        for i in allowed:
            shift = lambda X: {(x+i) % N for x in X}
            check(shift(support).isdisjoint(support))
            check(shift(tested).isdisjoint(retained | tested))
            check(shift(retained).isdisjoint(tested))
print(f"{passed} finite assertions passed")
