"""Issue #305. Exact finite tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from fractions import Fraction as Q
from sympy import Matrix, Rational as R, I, eye, diag, zeros, cancel

hits = Counter()


def tick(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def equal(left, right):
    return (left-right).applyfunc(cancel) == zeros(left.rows, left.cols)


def compose():
    select = eye(6).extract([0, 5], range(6))
    inner = diag(0, 1, 1, 1, 1, 0)
    w = diag(Matrix([[I, 1], [1, -I]])/5,
             Matrix([[1, I], [I, 2]])/4, Matrix([[2, I], [-I, 0]])/6)
    for j in range(1, 14):
        l = zeros(6)
        l[1:5, 1:5] = Matrix([[R(2, j), I, 0, 0], [-I, 0, 1, 0],
                              [0, 1, 0, I], [0, 0, -I, R(1, j)]])
        r = select + R(1, 2**j)*Matrix([[0, 1, 1, 0, 1, 0], [0, 1, -1, 1, 0, 0]])
        g = eye(6)+l*w
        lhs = r*w*g.inv()*r.adjoint()
        rhs = r*w*r.adjoint()-r*w*inner*l*w*g.inv()*r.adjoint()
        tick('join order', equal(lhs, rhs))
        tick('noncommutation', not equal(lhs, r*g.inv()*w*r.adjoint()))
        tick('no middle', select*w*inner == select*w*diag(0, 1, 0, 0, 1, 0))
        h = Matrix([[2, 1, 0], [1, -2, I], [0, -I, 3]])
        k = h + diag(R(1, j), 1, -1)
        depth = diag(1, R(1, 2), R(1, 4))
        row = eye(3)[:1, :]
        z = I*j
        a, b = (h-z*eye(3)).inv(), (k-z*eye(3)).inv()
        tick('weighted outer row', equal(row*(a-b),
             row*depth*a*depth.inv()*depth*(k-h)*b))
        tick('wrong weight side', not equal(row*(a-b),
             row*depth*a*depth.inv()*(k-h)*b))


def sums():
    for n in range(2, 65):
        tau = Q(1, n)
        d, beta = n**5, n**8
        tick('minimum half', beta >= 4*d+4)
        tick('energy and rank', d*tau**8 == Q(d, beta) == tau**3)
        tick('rank cutoff', Q(1, d) <= tau**2)
        tick('distance loss', tau**2*(d-1) >= 1/(2*tau**3))
        tick('inverse loss', 1/(tau**2*d) == tau**3)
        tick('regular squared', 1/(beta*tau**5) == tau**3)
        length, u = 0, tau**2
        while u <= 1:
            length += (u.denominator+u.numerator-1)//u.numerator
            u *= 2
        tick('dyadic heights', length <= 4/tau**2)
        tick('end costs', (d+length)/beta <= 2*tau**3)
        # r^j in place of exp(-csj). Sum the full series at j > h.
        r = 1-tau
        for h in range(0, 5*n, 3):
            tail = r**(2*h+2)*((h+1)-h*r*r)/(1-r*r)**2
            tick('depth tail', tail <= 2*r**h/tau**2)
            if h < 6:
                rest = r**(2*h+4)*((h+2)-(h+1)*r*r)/(1-r*r)**2
                tick('depth increment', tail-rest == (h+1)*r**(2*h+2))
        for j in range(1, 21):
            length = 2**j
            tick('weighted shell fourth power',
                 Q((2*length*(j+2))**3, length**4) == Q(8*(j+2)**3, length))


def interlacing():
    for n in range(1, 13):
        a = [Q((7*i+n) % 9, 4) for i in range(2*n)]
        b = [Q((5*i+n) % 8, 4) for i in range(2*n)]
        # True values bounded by two. The first n remainders need no size bound.
        true = [Q(2) if i < n else min(2, a[i]+b[i]) for i in range(2*n)]
        remainder = sum(x*x for x in a[n:])
        rank = n+sum(x > 1 for x in b[n:])
        tick('squared interlacing', sum(x*x for x in true)
             <= 4*rank+2*remainder+2*sum(b[n:]))
        tick('trace to square', sum(x*x for x in true) <= 2*sum(true))


compose()
sums()
interlacing()
print(dict(hits))
print("PASS", sum(hits.values()))
