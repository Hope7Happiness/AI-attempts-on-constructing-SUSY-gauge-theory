"""Intrinsic rank after trimming, reversible orientation and translated lengths.
Issue #305. Li Botao, operator. OpenAI Codex GPT-6. Finite checks only.
"""
from collections import Counter
from sympy import I, Matrix, diag, eye, zeros, Rational as R, cancel

hits = Counter()


def test(label, flag):
    if not flag:
        raise AssertionError(label)
    hits[label] += 1


def eq(label, left, right):
    for term in left-right:
        test(label, cancel(term) == 0)


def clean(m):
    return m.applyfunc(cancel)


def algebra():
    singular = 0
    for n in (2, 3, 4):
        for seed in range(8):
            f = diag(*[R((k+1)**2) for k in range(n)])
            t = diag(*[k+1 for k in range(n)])
            large = (seed % n)+1
            p = diag(*[int(k < large) for k in range(n)])
            b = f*(100*(eye(n)-p)+I*eye(n))
            w = clean(t.H*b.inv()*t)
            w0, w1 = w*(eye(n)-p), w*p
            test("tail rank", w1.rank() == large)
            test("energy budget", w1.rank() <= (w.H*w).trace().expand())
            for q in (1, 2):
                l = Matrix(n, n, lambda i, j: R((i+j+seed) % 5, 20))
                if seed % 3 == 0:
                    l[0, :] = zeros(1, n)
                    l[:, 0] = zeros(n, 1)
                    l[0, 0] = -I
                    test("singular test", (eye(n)+w*l).det() == 0)
                    singular += 1
                u = Matrix(n, q, lambda k, j: 1+(k+j+seed) % 3+I*(k-2*j))
                y = (b+t*l*t.H).row_join(u).col_join(
                        u.H.row_join((2+I)*eye(q)))
                v = clean(y.inv())
                g = clean(t.H*v[:n, :n]*t)
                e = clean(-t.H*b.inv()*u*v[n:, :n]*t)
                eq("compression", (eye(n)+w*l)*g, w+e)
                test("edge rank", e.rank() <= q)
                gi = clean((eye(n)+w0*l).inv()*w)
                eq("bounded inversion", (eye(n)+w0*l)*(g-gi), e-w1*l*g)
                test("correction rank", clean(g-gi).rank() <= q+large)
                h = Matrix(q, n, lambda i, j: i-j+1)
                z = R(1, 8192)*eye(n)
                r = (t*z.H).col_join(h)
                outer = clean(r.H*v*r)
                test("two trimmings", clean(outer-z*g*z.H).rank() <= 2*q)
                test("final rank", clean(outer-z*gi*z.H).rank() <= 3*q+large)
            # Reversal negates the Hermitian part, preserving singular values.
            a = Matrix(n, n, lambda k, j: (k+j+seed) % 3+I*(j-k))
            u = eye(n)[:, ::-1]
            w = clean(t*(a+I*f).inv()*t)
            wr = clean(u*t*(-a+I*f).inv()*t*u.H)
            eq("opposite signed adjoint", wr, -u*w.H*u.H)


def offsets():
    for n, width in ((192, 96), (324, 81), (512, 128), (648, 108),
                     (864, 216), (2592, 162)):
        for d in (1, width//20):
            seen = [set(), set()]
            for m in range((width+2)//3, 2*width//3+1):
                lengths = (m-d, width-m-d)
                test("exact omissions", sum(lengths)+2*d == width)
                for j, k in enumerate(lengths):
                    test("length range", 5*k >= width and 5*k <= 4*width)
                    test("distinct lengths", k not in seen[j])
                    seen[j].add(k)
                    center = (d if j == 0 else m)+k//2
                    counts = Counter((x+center) % n for off in range(width)
                                     for x in range(off, n, width))
                    test("uniform centers", counts == Counter(range(n)))
            test("averaging cost", 4*len(seen[0]) >= width)


if __name__ == '__main__':
    algebra()
    offsets()
    print(*sorted(hits.items()), sep='\n')
    print(sum(hits.values()), 'exact checks')
