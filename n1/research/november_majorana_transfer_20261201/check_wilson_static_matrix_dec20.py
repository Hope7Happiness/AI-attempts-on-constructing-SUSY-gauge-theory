"""Exact tests for the adjoint probe of an arbitrary Wilson electric current."""
from collections import Counter
from itertools import product
from sympy import I, Matrix, eye, zeros, LeviCivita, kronecker_product

counts = Counter()


def check(name, truth):
    if not truth:
        raise AssertionError(name)
    counts[name] += 1


sig = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), Matrix.diag(1, -1))
spin = [Matrix(3, 3, lambda j, k: -I * LeviCivita(i, j, k)) for i in range(3)]


def ad(u):
    return Matrix(3, 3, lambda j, k: ((sig[j]*u*sig[k]*u.H).trace()/2).expand())


def frames():
    yield eye(2)
    for i, j in product(range(3), repeat=2):
        yield (3*eye(2)+4*I*sig[i])*(5*eye(2)-12*I*sig[j])/65


def columns():
    for t, k in product(range(-4, 5), range(3)):
        m = (2*sig[(k+1)%3]+sig[(k+2)%3]*I**(2*t)+t*eye(2))/3
        a = [zeros(2) for _ in range(3)]
        a[(k+1)%3] = eye(2)
        a[(k+2)%3] = I*m/2
        a = Matrix.vstack(*a)
        check("square", (a.H*a-eye(2)-m*m/4).expand() == zeros(2))
        for l in range(3):
            j = kronecker_product(spin[l], eye(2))
            check("compressed", a.H*j*a == (m if k == l else zeros(2)))
        for u in frames():
            b = kronecker_product(ad(u), eye(2))*a
            for l in range(3):
                j = kronecker_product(spin[l], eye(2))
                check("rotated", (b.H*j*b - ad(u)[l, k]*m).expand() == zeros(2))


def loops():
    # Based forward link U_ij = g_i g_j^*, transport U_ij^*.
    # The second and last examples include reverse traversals.
    g = list(frames())
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 4), (4, 5), (5, 2)]
    walks = [[1, 2, 3, 4], [1, 5, 6, 7, -2, -1],
             [1, 5, 6, 7, 3, 4, 1, 2, 3, 4], [-4, -3, -2, -1]]
    for off, walk in product(range(4), walks):
        group = g[off:]+g[:off]
        for e, i in product(range(len(edges)), range(3)):
            m, dm = eye(2), zeros(2)
            for step in walk:
                j = abs(step)-1
                x, y = edges[j]
                p = (group[y]*group[x].H).expand()
                dp = (p*I*sig[i]/2 if j == e else zeros(2))
                if step < 0:
                    p, dp = p.H, dp.H
                dm = (dp*m+p*dm).expand()
                m = (p*m).expand()
            check("closed", m == eye(2))
            times = walk.count(e+1)-walk.count(-e-1)
            x = edges[e][0]
            for k in range(3):
                predicted = times*ad(group[x]*group[0].H)[i,k]
                check("oriented derivative", ((sig[k]*dm).trace()/I).expand() == predicted)


def currents():
    jx = [kronecker_product(s/2, eye(2)) for s in sig]
    jy = [kronecker_product(eye(2), s/2) for s in sig]
    # Track the real part of O J, including imaginary ordered contributions.
    n = 7
    edges = [(k,(k+1)%n) for k in range(n)] + [(0, 4), (1, 5), (3, 6)]
    incidence = zeros(n, len(edges))
    for e,(i,j) in enumerate(edges):
        incidence[i,e], incidence[j,e] = 1, -1
    # Ground a separate node so a nonzero total source is allowed.
    d = incidence[:-1,:]
    green = (d*d.T).inv()
    for s in range(1, 8):
        z = Matrix([1, I*s, 1-I, -s])
        rho = z*z.H/(z.H*z)[0]
        a = [jx[(k+1)%3]+s*jy[k]*jx[(k+2)%3] for k in range(3)]
        f = zeros(n-1,1)
        for j, J in [(0,jx), (3,jy)]:
            val = sum((rho*a[k]*J[k]).trace() for k in range(3)).expand()
            f[j] = val.as_real_imag()[0]
            check("real current", f[j] == sum((rho*(a[k]*J[k]+J[k]*a[k])).trace()/2
                                              for k in range(3)).expand())
            counts["imaginary present"] += int(val.as_real_imag()[1] != 0)
        potentials = green*f
        current = -d.T*potentials
        check("Gauss", d*current == -f)
        for o,t in product(range(n-1), repeat=2):
            e = eye(n-1)[:,o]-eye(n-1)[:,t]
            flow = d.T*green*e
            check("opposite sign", (flow.T*current)[0] == potentials[t]-potentials[o])
            check("path cost", (flow.T*flow)[0] == (e.T*green*e)[0])
            # The grounded box needs the diagonal Green term as well.
            tiled = sum((green[y,t]-green[y,o])*f[y] for y in range(n-1))
            check("Green difference", tiled == potentials[t]-potentials[o])
    check("noncommuting", counts["imaginary present"] > 0)


if __name__ == "__main__":
    columns()
    loops()
    currents()
    print(dict(counts))
    print("PASS", sum(counts.values()))
