"""Exact scalar masses and finite quaternionic occupation checks for #305.

OpenAI Codex GPT-6 /root under Li Botao. Requires SymPy.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from sympy.polys.domains import QQ_I as C
from sympy.polys.matrices import DomainMatrix as DM


def check(test):
    if not test:
        raise AssertionError
    global count
    count += 1


def conj(z):
    return C(z.x, -z.y)


def square(z):
    return F(str(z.x*z.x + z.y*z.y))


def det(mat):
    return DM(mat, (len(mat), len(mat)), C).det()


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def adj(a):
    return [[conj(z) for z in col] for col in zip(*a)]


def masses():
    for i in range(8):
        b = 3**i
        x = F(2, b+1)
        for m in (8, 9, 32, 125, 729):
            s = x/m
            last = C(x, s*(1-x))/C(-s*(1-x), 1)
            check(x*x <= square(last) <= x*x+2*s*s)
            for j in range(65):
                t = F(j, 65-j)
                num = C(s+x*t, s*(1-x)*t)
                den = C(1-s*(1-x)*t, s+t)
                el = num/den
                check(square(den)-square(num) == 1+(1-x*x)*t*t)
                check(square(el) <= x*x+2*s*s)
                check(el.x >= 0 and el.y <= 0)
                check(square(el-C(x*t)/C(1,t)) <= s*s)
                # y >= x. Square the real part before dividing by y.
                a = F(str((C(1,s)*el).x))
                check(a >= 0 and 16*a*a <= 9*(1+s*s)*x*x)


def projection(slopes, mix):
    # W = [H diag(a) ; diag(b)] with H a quaternionic reflection.
    # The complement is as large as the terminal set in this test.
    r = len(slopes)
    w = 2*r
    rows = []
    for i in range(r):
        x, y = C(1+i, mix-i), C(mix+i, 2-i)
        rows += [[x,y],[-conj(y),conj(x)]]
    norm = sum(square(z) for z in (row[0] for row in rows))
    h = [[C(int(i==j))-C(2/norm)*z for j,z in enumerate(row)]
         for i,row in enumerate(mul(rows,adj(rows)))]
    a = [(1-t*t)/(1+t*t) for t in slopes]
    b = [2*t/(1+t*t) for t in slopes]
    mat = [[z*C(a[j//2]) for j,z in enumerate(row)] for row in h]
    mat += [[C(b[j//2] if i==j else 0) for j in range(w)] for i in range(w)]
    check(mul(adj(mat),mat) == [[C(int(i==j)) for j in range(w)] for i in range(w)])
    pi = mul(mat,adj(mat))
    k = [row[:w] for row in pi[:w]]
    weights = {}
    for subset in combinations(range(w),r):
        z = det([mat[2*i+j] for i in subset for j in (0,1)])
        check(z.y==0 and z.x>=0)
        weights[subset] = F(str(z.x))
    check(sum(weights.values())==1)
    eigen = [t*t for t in a]
    var = sum(t*(1-t) for t in eigen)
    cross = sum(square(z) for row in pi[:w] for z in row[w:])/2
    first,second = [sum(p*sum(i<r for i in sub)**j for sub,p in weights.items())
                    for j in (1,2)]
    check(first == sum(eigen) and var == cross == second-first*first)
    # Reverse the tilt and reweight every mismatch, including when
    # the vacuum minor is zero. No inverse of the vacuum is taken.
    def mass(sub):
        return prod((F(3,5) if i<r else F(1,11))
                    for i in range(w) if ((i in sub) != (i%2==0)))
    before = {sub:p/mass(sub) for sub,p in weights.items()}
    total = sum(before.values())
    positive = sum(p*mass(sub)/total for sub,p in before.items())
    check(positive > 0 and positive*total==1)
    for sub,p in before.items():
        check(p*mass(sub)/total/positive == weights[sub])
    unit = (C(0,1), C(0,-1), C(F(3,5),F(4,5)), C(F(3,5),-F(4,5)))
    for phases in product(unit, repeat=r):
        cols = [[C(int(i==j))+(conj(phases[i//2])-C(1))*z
                 for j,z in enumerate(row)] for i,row in enumerate(k)]
        value = sum(C(p)*prod((conj(phases[i]) for i in sub if i<r),start=C(1))
                    for sub,p in weights.items())
        check(value*value == det(cols))
        check(square(value) <= prod(1-t*(1-t)/2 for t in eigen))
        if len(set(phases))==1:
            q = F(str(phases[0].x))
            check(square(value) == prod(1-2*(1-q)*t*(1-t) for t in eigen))
        marked = sum(C(p)*prod((z if i%2==0 else conj(z)
                     for i,z in enumerate(phases) if (i in sub)!=(i%2==0)),
                     start=C(1)) for sub,p in weights.items())
        check(marked == value*prod(phases[::2], start=C(1)))
    for j in range(5):
        # A nonunitary point from independent upper and lower endpoints.
        z = [C(F(3,5), F(2*(j-2)*(-1)**i,5)) for i in range(r)]
        marked = sum(C(p)*prod((v if i%2==0 else conj(v)
                     for i,v in enumerate(z) if (i in sub)!=(i%2==0)),
                     start=C(1)) for sub,p in weights.items())
        check(square(marked) <= prod(1-t*(1-t)/2 for t in eigen))


if __name__ == "__main__":
    count = 0
    masses()
    for a,b in product((0, F(1,2), F(1,3), 1), repeat=2):
        projection((F(a),F(b)), 3)
    for c in range(1,5):
        projection((F(1,2), F(c,5), F(2,3)), c)
    print(f"Overlap contact variance: {count:,} exact checks passed")
