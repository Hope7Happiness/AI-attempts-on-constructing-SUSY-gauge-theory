"""Issue #305. Joint thermal transfer tests. Li Botao, operator. OpenAI Codex GPT-6."""
from collections import Counter
from itertools import product
from math import prod
from sympy import eye, diag, Matrix, Rational as Q, expand

hits = Counter()


def tick(key, value):
    if not value:
        raise AssertionError(key)
    hits[key] += 1


# A two-element gauge average on links and a nontrivial Fock rotation.
u = Matrix([[0, 1], [1, 0]])
z = Matrix([[0, 0], [0, 0]])
unit = eye(2)
action = z.row_join(u).col_join(u.row_join(z))
projection = (eye(4)+action)/2
kernel = (2*unit).row_join(unit).col_join(unit.row_join(2*unit))
tick('projection', projection*projection == projection)
tick('convolution', kernel*projection == projection*kernel)
test = [eye(4), diag(1, 0, -1, 1), diag(u, -u), diag(1, 1, 0, 0)]
for scale in (1, 2):
    f = Matrix([[1, 1], [1, scale]])
    sq = diag(f, u*f*u)
    t = sq*kernel*projection*sq
    tick('centrality', sq*action == action*sq)
    tick('positive', t.is_positive_semidefinite)
    tick('time projection', t*projection == t)
    for n in (2, 3, 4):
        for word in product(range(4), repeat=n):
            ordered = prod((test[j]*t for j in word), start=eye(4))
            tick('Holder', abs(ordered.trace()) <= (t**n).trace())
            if n <= 3:
                raw = sum(prod((sq*test[j]*sq*kernel*action**v
                          for j, v in zip(word, signs)), start=eye(4)).trace()
                          for signs in product(range(2), repeat=n))
                tick('gauge averaging', raw == 2**n*ordered.trace())
            if scale == 1:
                tick('singular slice', t.det() == 0)
# Orthogonalizing paired columns keeps the alternating mixed contact.
def pf(m):
    return expand(m[0, 1]*m[2, 3]-m[0, 2]*m[1, 3]+m[0, 3]*m[1, 2])


j = Matrix([[0, 1], [-1, 0]])
a = diag(j, j)
m = (2*j).row_join(unit).col_join((-unit).row_join(3*j))
for v, w in product(range(-6, 7), repeat=2):
    rows = unit.row_join(z).col_join((v*j).row_join(w*unit))
    tick('pairs', rows*a == a*rows)
    tick('full centered', pf(rows*(m-a)*rows.T) == w*w*pf(m-a))
    tick('coincident contacts', pf(rows*a*rows.T) == w*w)
    if not w:
        tick('dependent', pf(rows*(m-a)*rows.T) == 0)
    if v or w:
        # Normalize the second pair before retaining just diagonal contacts.
        partial = diag(j, (v*v+w*w)*j)
        tick('diagonal error', pf(rows*(m-a)*rows.T)-pf(rows*m*rows.T-partial) == 3*v*v+2*v*w)
for n in range(2, 10):
    for k in range(5):
        # L=n*k in this scalar product test.
        static = [Q(i+2, i+3) for i in range(n)]
        whole = Q(1, 2)
        delta = prod(static)**k/whole**(n*k)
        tick('scalar split', whole**(n*k)*delta == prod(s**k for s in static))
print(dict(hits))
print('PASS', sum(hits.values()))
