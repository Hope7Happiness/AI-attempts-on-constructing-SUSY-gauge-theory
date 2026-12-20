"""Issue #305. Exact pole evaluation, both end spin projections and augmentation.
Li Botao, operator. OpenAI Codex GPT-6. No Haar quadrature.
"""
from collections import Counter
from itertools import combinations
from sympy import (I, Rational as R, Matrix, diag, eye, zeros, cancel,
                   sqrt, simplify, symbols, expand, Poly)
hits = Counter()


def test(label, ok):
    if not ok:
        raise AssertionError(label)
    hits[label] += 1


def eq(label, x, y):
    z = x-y
    for t in list(z) if hasattr(z, 'rows') else [z]:
        test(label, t == 0 or cancel(t) == 0 or simplify(t) == 0)


def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def poles():
    z = symbols('z')
    rs = [R(-3, 4), R(0), R(1, 6), R(-1, 2), R(1, 8)]
    for v in (R(5, 7), R(1), R(7), R(2), R(4, 3)):
        r = (1-v)/(1+v)
        for s in (1, -1):
            # z is exp(i theta/2)
            f = 2/(s*v*(z+1/z)+(z-1/z))
            eq("resolvent Fourier polarity", f,
               (2*s/(1+v))*z**(-s)/(1-r*z**(-2*s)))
            eq("endpoint", f.subs(z, I), -I)
    for k in range(1, 6):
        for nodes in combinations(rs, k):
            gram = Matrix(k, k, lambda a, b: 1/(1-nodes[a]*nodes[b]))
            basis, phase = [], 1
            for r in nodes:
                f = sqrt(1-r*r)*phase/(1-r*z)
                basis.append(f)
                phase *= (z-r)/(1-r*z)
                test("point evaluation", cancel(f.subs(z, -1)**2) <= 7)
                test("strip", 1-abs(r)*R(9, 8) >= R(5, 32))
                for a in nodes[:len(basis)-1]:
                    eq("previous evaluation", f.subs(z, a), 0)
            values = Matrix(k, k, lambda i, j: basis[j].subs(z, nodes[i]))
            eq("orthonormal expansion", (values*values.T).applyfunc(simplify), gram)
            endpoint = Matrix([1/(1+r) for r in nodes])
            eq("all endpoint norms", (endpoint.T*gram.inv()*endpoint)[0],
               sum(f.subs(z, -1)**2 for f in basis))


def spins():
    for p in (R(1, 2), R(-2, 3), R(5, 7)):
        a, b = (1-p*p)/(1+p*p), 2*p/(1+p*p)
        gamma = Matrix([[a, b], [b, -a]])
        l = Matrix([sqrt((1-a)/2), -b/sqrt(2*(1-a))])
        # Explicit time-spin basis from the eigenvectors of chirality.
        m = Matrix([b/sqrt(2*(1-a)), sqrt((1-a)/2)])
        l = (l+m)/sqrt(2)
        e = l.row_join(gamma*l)
        eq("both end spins", e.H*e, eye(2))
        for k in (R(3, 5), R(5, 13), R(-7, 25)):
            f = diag(sqrt(1-k*k), R(4, 5))
            z = diag(k, R(-3, 5))+I*f
            d = gamma+z
            di = d.inv()
            eq("opposite projection right", di*gamma*l, l-di*z*l)
            eq("opposite projection left", l.H*gamma*di, l.H-l.H*z*di)
            eq("opposite projection both", gamma*di*gamma, d-2*z+z*di*z)
            e1 = f.applyfunc(sqrt)
            w = e1*di*e1
            eq("contraction", w-w.H, -2*I*w.H*w)
            eq("rotated F", z*f.inv()*z.H, f.inv())


def augmented():
    for n in (1, 2, 3):
        for s in range(4):
            f = Matrix(n, n, lambda i, j: ((2*i+j+s) % 5-2)+I*(i-j))
            t = eye(n)+I*f/13
            a = f+f.H
            b = a+I*t*t.H
            c = 2*eye(n)-a+I*t.H*t
            base = diag(b, -c)
            tr = diag(t, t.H)
            vp = diag(*[((1+I*(i+s))/(1-I*(i+s))) for i in range(n)])
            vm = eye(n)
            cp = (vp+vm)/2
            l = eye(n).col_join(I*vm)
            p = cp.inv()*(-I*vp).row_join(eye(n))
            for r in range(1, 2*n+1):
                y = Matrix(2*n, r, lambda i, j: ((i+2*j+s) % 3)-1+I*(j-i))
                u = eye(2*n)[:, :r]
                big = base+tr*l*p*tr.H+y*u.H
                z = eye(n+r)+p.col_join(u.H*tr.H.inv())*tr.H*base.inv()*(tr*l).row_join(y)
                w = block(eye(n)+p*tr.H*base.inv()*tr*l,
                          p*tr.H*base.inv()*y, u.H*base.inv()*tr*l,
                          eye(r)+u.H*base.inv()*y)
                eq("block order", z, w)
                eq("complete update", big.det(), base.det()*w.det())
                rescale = diag(eye(n), eye(r)/3)
                eq("row restoration", 9**r*(rescale*w*rescale).det(), w.det())


def pfaffian(a):
    if not a.rows:
        return 1
    return sum((-1)**(j+1)*a[0, j]*pfaffian(a.minor_submatrix(0, 0)
                                            .minor_submatrix(j-1, j-1))
               for j in range(1, a.rows))


def rows():
    z = symbols('z')
    for d in (2, 4, 6):
        for r in range(2, d+1, 2):
            j = diag(*[Matrix([[0, 1], [-1, 0]]) for _ in range(r//2)])
            for idx in combinations(range(d), r):
                t = eye(d)[list(idx), :]
                other = [i for i in range(d) if i not in idx]
                parity = sum(i-j for j, i in enumerate(idx))
                for seed in (0, 1, 2):
                    h = Matrix(d, d, lambda i, j:
                               ((i+seed)*(j+1)) % 7 + I*(i+j) if i >= seed else 0)
                    m = h-h.T
                    if seed == 0:
                        m[:, 0] = zeros(d, 1)
                        m[0, :] = zeros(1, d)
                    p = Poly(expand(pfaffian(m+z*t.T*j*t)), z)
                    eq("saturated ordered insertion", p.nth(r//2),
                       (-1)**parity*pfaffian(m.extract(other, other)))
                    if seed == 0:
                        eq("singular original", p.nth(0), 0)


if __name__ == '__main__':
    poles()
    spins()
    augmented()
    rows()
    print(*sorted(hits.items()), sep='\n')
    print(sum(hits.values()), 'exact checks')
