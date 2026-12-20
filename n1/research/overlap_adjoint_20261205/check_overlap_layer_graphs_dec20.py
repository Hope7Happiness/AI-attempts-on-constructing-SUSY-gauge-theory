"""Issue #305. Site boundary projections. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from itertools import product
from sympy import I, Matrix, Rational as Q, diag, eye, zeros, cancel, expand

hits = Counter()


def tick(key, flag):
    if not flag:
        raise AssertionError(key)
    hits[key] += 1


def same(x, y):
    return (x-y).applyfunc(expand).is_zero_matrix


def square(x):
    return expand(x*x.conjugate())


one, z = eye(2), zeros(2)
j = Matrix([[0, -1], [1, 0]])
k = diag(-2, 3)
interiors = [z, Matrix([[3, 1-I], [1+I, 1]]), Matrix([[1, I], [-I, 1]])]
hops = [one, j, diag(1, I)]
for t, s in product((Q(1, 3), 1, 7), (diag(0, 2), Matrix([[1, I], [-I, 2]]), one)):
    boundary = s*s
    graphs, shifted = [], []
    for h, u in zip(interiors, hops):
        b = k-I*t*one-u.H*(h-I*t*one).inv()*u
        x = (s*b.inv(method="DM")*s).applyfunc(expand)
        a = one.col_join(x)
        p = (a*(a.H*a).inv(method="DM")*a.H).applyfunc(expand)
        tick('projection', same(p*p, p) and same(p.H, p))
        graphs.append((x, a, p))
        shifted.append(b)
    def full(i, l):
        f, g = hops[i], -hops[l]
        return Matrix.vstack(
            Matrix.hstack(k, boundary, f.H, z),
            Matrix.hstack(boundary, -k, z, g.H),
            Matrix.hstack(f, z, interiors[i], z),
            Matrix.hstack(z, g, z, -interiors[l]))-I*t*eye(8)
    dets = [full(i, i).det(method='domain-ge') for i in range(3)]
    for i, l in product(range(3), repeat=2):
        x, a, p = graphs[i]
        y, b, q = graphs[l]
        m = full(i, l)
        schur = shifted[i].row_join(boundary).col_join(boundary.row_join(-shifted[l].H))
        tick('Schur', same(m.inv(method='DM')[:4, :4], schur.inv(method="DM")))
        r = (diag(s, s)*schur.inv(method="DM")*diag(s, s)).applyfunc(expand)
        o = diag(one, z)+Matrix.vstack(-r[2:, :], r[:2, :])
        tick('oblique inverse', same(o, a*(b.H*a).inv(method="DM")*b.H))
        tick('oblique projection', same(o*o, o) and same(p*o, o) and same(o*q, o))
        if i == l:
            tick('self', same(o, p))
        cosine = square(expand((b.H*a).det()))/expand((a.H*a).det())/expand((b.H*b).det())
        ratio = cancel(square(m.det(method='domain-ge'))**2/square(dets[i]*dets[l]))
        tick('determinant power', ratio == cosine**2)
        tick('chord', cancel(((p-q).H*(p-q)).trace()-2*(2-(p*q).trace())) == 0)
        if s.det() == 0:
            tick('singular B', cosine > 0 and cosine <= 1)
        if interiors[i].det() == 0:
            tick('interior zero', cosine > 0 and cosine <= 1)

for upper in range(2, 120):
    for num in range(1, upper+1):
        x = Q(num, upper)
        # lower and upper Riemann sums for the integral of 1/u on [x,1]
        mid = (1+x)/2
        tick('log brackets', 1-x <= (1-x)*(1+1/mid)/2 <=
             (1-x)*(1/mid+1/x)/2 <= (1-x)/x)
print(dict(hits))
print('PASS', sum(hits.values()))
