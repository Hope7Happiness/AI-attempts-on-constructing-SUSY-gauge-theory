"""Exact boundary identities for issue #305. Li Botao, operator. OpenAI Codex.
SymPy, no quadrature. Finite checks do not estimate the gauge integral.
"""
from collections import Counter
from sympy import (I, Matrix, Rational as R, cancel, diag, eye, simplify,
                   sqrt, symbols, zeros)

checks = Counter()


def eq(label, x, y):
    d = x-y
    terms = list(d) if hasattr(d, 'rows') else [d]
    for t in terms:
        if t != 0 and cancel(t) != 0 and simplify(t) != 0:
            raise AssertionError((label, t))
    checks[label] += len(terms)


def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def clean(a):
    return a.applyfunc(cancel)


def product(*args):
    a, *rest = args
    for b in rest:
        a = clean(a*b)
    return a


def resolvent():
    t, u, lam = symbols('t u lam', real=True)
    eq("Hardy partial fractions", -I/(t-u)/(lam+I*u),
       (-I/(t-u)+1/(lam+I*u))/(lam+I*t))
    for n in (1, 2, 3):
        for e in range(1, n+1):
            l = eye(n)[:, :e]
            j = block(zeros(e), -eye(e), eye(e), zeros(e))
            b = diag(l, l)
            for x in (zeros(n), Matrix(n, n, lambda k, h:
                      (k+h+2)**2 % 5 - 2 + (k-h)*I)):
                h = block(x, l*l.H, l*l.H, -x)
                def row(v):
                    return clean(b.H*(h-I*v*eye(2*n)).inv())
                def proj(v):
                    return diag(eye(e), zeros(e))+j*row(v)*b
                for v in (R(2, 3), R(-4, 7)):
                    r = row(-v)
                    eq("orthogonal projection", proj(v)**2, proj(v))
                    eq("Lagrangian complement",
                       -j*proj(-v)*j+proj(v), eye(2*e))
                    eq("second column", r[:, n:], -j*row(v)[:, :n])
                    eq("row support", proj(v)*r[:, :n], r[:, :n])
                    for w in (R(2, 3), R(-4, 7), 1):
                        eq("commutator kernel", I*j*(proj(w)-proj(-v))/(v+w),
                           product(r, row(-w).H))


def kramers():
    j = Matrix([[0, -1], [1, 0]])
    j4, unit = diag(j, j), eye(4)
    rotation = block(3*eye(2), 4*eye(2), -4*eye(2), 3*eye(2))/5
    twist = diag(I, -I, j)
    bare = diag(1, 1, -1, -1)
    gamma = product(rotation, bare, rotation.H)
    flip = product(rotation, block(zeros(2), eye(2), eye(2), zeros(2)),
                   rotation.H)
    s = diag(I*unit, -I*unit)
    q = block(zeros(4), unit, unit, zeros(4))
    anti = q*diag(j4, j4)
    eq("antiunitary square", anti*anti.conjugate(), -eye(8))
    eq("common square", (q*anti)*(q*anti).conjugate(), -eye(8))
    eq("Hardy anticommutation", q*s+s*q, zeros(8))
    eq("Hardy reality", anti*q.conjugate(), q*anti)
    def half(a, k, f):
        z = k+I*f
        a = clean(a*z.applyfunc(lambda d: (
            (1+d)/sqrt(2+2*d.as_real_imag()[0]) if d != 0 else 0)))
        g = a.col_join(product(a, z.H))/sqrt(2)
        p = product(g, g.H)
        y = f.applyfunc(sqrt)
        b = gamma+z
        w = product(y, b.inv(), y)
        u = unit-2*I*w
        r = product(u, z)
        zh, rh = product(a, z, a.H), product(a, r, a.H)
        eq("finite graph", product(g.H, g), unit)
        eq("paired basis", product(anti, g.conjugate()), product(g, j4))
        eq("Hardy on range", product(q, g), g*k-product(s, g, f))
        eq("Hardy commutator", product(s, q*p-p*q),
           product(g, f, g.H)+product(s, g, f, g.H, s.H))
        eq("sign formula", product(g.H, eye(8)+I*s, q, g), z)
        eq("transported sign", product(2*p-eye(8), q)[:4, :4], zh)
        eq("unitarity", product(u, u.H), unit)
        eq("involution", product(r, r), unit)
        eq("Hermitian", r, r.H)
        eq("common quaternionic structure", product(j4, rh.conjugate()), rh*j4)
        eq("neutral degree", rh.trace(), 0)
        return g, a, b, w, u, z, rh, zh, y
    phases = [(diag(63, 63, -60, -60)/65, diag(16, 16, 25, 25)/65),
              (diag(-60, -60, 63, 63)/65, diag(25, 25, 16, 16)/65),
              (zeros(4), unit)]
    examples = [half(a, *pair) for a, pair in
                [(unit, phases[0]), (rotation*twist, phases[1]),
                 (unit, phases[2]), (flip, phases[2])]]
    distinct = False
    for i, left in enumerate(examples):
        g, a, b, w, u, z, rh, zh, y = left
        for h, c, d, v, t, k, sh, xh, x in examples:
            cp = product(h.H, g)
            vp = product(c.H, a)
            vm = product(k, vp, z.H)
            eq("cross projection", cp, (vp+vm)/2)
            ci = clean(cp.inv())
            eq("opposite order", product(vm, ci, vp), ci.H)
            eq("intertwiner", vm*z, k*vp)
            ob = product(g, ci, h.H)
            da = ob-product(g, g.H)
            db = ob.H-product(h, h.H)
            core = block(-I*unit-product(g.H, da, s, g),
                         product(g.H, eye(8)+da, h),
                         product(h.H, eye(8)+db, g),
                         I*unit+product(h.H, db, s, h))
            eq("oblique factorization", core,
               product(unit.col_join(I*vm), ci, (-I*vp).row_join(unit)))
            m = diag(b, -d)+product(diag(y, x), core, diag(y, x))
            eq("Hermitian mixed matrix", m, m.H)
            relative = product((zh+xh).inv(), rh+sh)
            actual = product(diag(b.inv(), -d.inv()), m)
            eq("physical determinant", clean(actual).det(), relative.det())
            eq("compressed determinant", (eye(8)+product(diag(w, -v), core)).det(),
               relative.det())
            eq("unitary order", product(a.H, relative, a),
               product(z.H, ci, vp*u+t*vm, z)/2)
            if rh*sh != sh*rh:
                distinct = True
    if not distinct:
        raise AssertionError("commuting examples only")
    eq("opposite planes", examples[-2][6]+examples[-1][6], zeros(4))
    eq("joined zero", (examples[-2][6]+examples[-1][6]).det(), 0)
    # Every unit quaternionic line in C^4 comes with a paired volume vector.
    for _, _, _, _, _, _, r, _, _ in examples:
        p = (unit+r)/2
        v = p[:, 0]
        v = v/sqrt(cancel((v.H*v)[0]))
        a = v.row_join(j4*v.conjugate())
        eq("plane range", product(a, a.H), p)
        for _, _, _, _, _, _, h, _, _ in examples:
            qh = (unit+h)/2
            w = qh[:, 0]
            w = w/sqrt(cancel((w.H*w)[0]))
            b = w.row_join(j4*w.conjugate())
            inner = cancel(product(a.H, b).det())
            eq("single Majorana power", inner**2, ((r+h)/2).det())
            if inner.is_nonnegative is not True:
                raise AssertionError(inner)


if __name__ == "__main__":
    resolvent()
    kramers()
    print(*sorted(checks.items()), sep="\n")
    print(sum(checks.values()), "exact scalar equalities")
