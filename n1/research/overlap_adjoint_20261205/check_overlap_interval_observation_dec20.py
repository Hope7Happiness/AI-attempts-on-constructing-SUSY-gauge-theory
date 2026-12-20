"""Issue #305. Exact resolvents with touching intervals and reflected ends.
Li Botao, operator. OpenAI Codex GPT-6. Gaussian rational arithmetic.
The finite fixtures test the operator identities, not the uniform estimates.
"""
from collections import Counter
from sympy import I, QQ_I, Rational as R, Matrix, diag, eye, zeros

hits = Counter()


def mat(x):
    return x.to_DM().convert_to(QQ_I).to_sparse()


def adj(x):
    return mat(x.to_Matrix().H)


def eq(label, x, y):
    d = x-y
    if not d.is_zero_matrix:
        raise AssertionError((label, d.to_Matrix()))
    hits[label] += d.shape[0]*d.shape[1]


def block(a, b, c, d):
    return a.row_join(b).col_join(c.row_join(d))


def local(n, seed, closed=False):
    h = zeros(2*n)
    for k in range(n):
        x = (k+seed+2) % 5
        y = R(k+2, k+1)
        h[2*k:2*k+2, 2*k:2*k+2] = Matrix([[x, y+I], [y-I, -x]])
    for k in range(n if closed else n-1):
        j = (k+1) % n
        u = (3+4*I)/5 if (k+seed) % 2 else R(1)
        if j == 0:
            u = -u
        h[2*k, 2*j+1] = -u
        h[2*j+1, 2*k] = -u.conjugate()
    return h


def ends(n):
    return eye(2*n)[:, [1, 2*n-2]]


def double(h):
    l = ends(h.rows//2)
    return block(h, l*l.H, l*l.H, -h)


def fixture(n, spans, mirrored, seed):
    h = local(n, seed, not mirrored)
    phys = double(h) if mirrored else h
    size = phys.rows
    indices = [[i for k in range(a, b) for i in (2*k, 2*k+1)]
               for a, b in spans]
    flat = sum(indices, [])
    total = size+len(flat)
    h1 = diag(phys, eye(len(flat)))
    h0 = eye(total)
    proj = eye(total)
    read = zeros(total, 4*len(spans))
    co = 0
    for u, ix in enumerate(indices):
        d = len(ix)
        l = ends(d//2)
        p = l*l.H
        mi = list(range(size+co, size+co+d))
        co += d
        hx = phys.extract(ix, ix)
        for i, ii in enumerate(ix):
            for j, jj in enumerate(ix):
                h0[ii, jj] = hx[i, j]
                h0[mi[i], mi[j]] = -hx[i, j]
                h0[ii, mi[j]] = h0[mi[j], ii] = p[i, j]
                proj[ii, jj] = p[i, j]
        for i, ii in enumerate(ix):
            for j in range(2):
                read[ii, 4*u+j] = l[i, j]
                read[mi[i], 4*u+2+j] = l[i, j]
    inc = mat(eye(total)[:, flat])
    ed = mat(read)
    first = mat(read[:, [4*u+i for u in range(len(spans)) for i in (0, 1)]])
    pick = mat(eye(4*len(spans))[[4*u+i for u in range(len(spans))
                                 for i in (0, 1)], :])
    rest = mat(eye(total)[:, [i for i in range(size) if i not in flat]])
    mirror = mat(eye(total)[:, size:])
    delta, p = mat(h1-h0), mat(proj)
    eq("difference support", delta, p*delta*p)
    eq("doubled Hermitian", mat(h0), adj(mat(h0)))
    for t in (R(2, 3), R(-3, 2)):
        r = mat(h0-I*t*eye(total)).inv()
        s = mat(h1-I*t*eye(total)).inv()
        a = adj(ed)*r*inc
        b = adj(ed)*adj(r)*inc
        beta = first*pick+mirror*adj(a)
        beta_minus = first*pick+mirror*adj(b)
        eq("mirror square", adj(mirror)*r*inc, adj(a)*a)
        eq("observation", p*r*inc, beta*a)
        eq("adjoint observation", p*adj(r)*inc, beta_minus*b)
        eq("compressed resolvent", adj(inc)*(s-r)*inc,
           adj(b)*adj(beta_minus)*(delta*s*delta-delta)*beta*a)
        eq("exterior", adj(rest)*s*inc, -adj(rest)*s*delta*beta*a)
        if mirrored:
            end = mat(eye(total)[:, :size]*diag(ends(n), ends(n)))
            mask = adj(end)*ed
            eq("touching or strict", adj(end)*s*inc, (mask-adj(end)*s*delta*beta)*a)


if __name__ == '__main__':
    for seed in (0, 1):
        for mirrored in (False, True):
            for n, spans in [(4, [(0, 2), (2, 4)]),
                             (6, [(1, 5)]),
                             (7, [(1, 3), (4, 6)]),
                             (7, [(0, 2), (3, 5)]),
                             (7, [(1, 3), (3, 5), (5, 7)])]:
                fixture(n, spans, mirrored, seed)
    print(*sorted(hits.items()), sep='\n')
    print(sum(hits.values()), 'exact scalar equalities')
