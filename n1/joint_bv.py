"""Exact checks of the quartic exchange in the joint gauge and Majorana block."""

from itertools import combinations

from sympy import Matrix, Rational, binomial, diff, eye, hessian, kronecker_product, symbols, zeros
from sympy.physics.matrices import msigma


def current_matrices():
    gamma = [kronecker_product(msigma(2), msigma(i)) for i in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(1), eye(2)))
    charge = gamma[1] * gamma[3]
    basis = [eye(3)[:, i] for i in range(3)]
    adjoint = [Matrix.hstack(*(v.cross(w) for w in basis)) for v in basis]
    current = [kronecker_product(t, charge * g) for g in gamma for t in adjoint]
    assert all(m.T == -m for m in current)
    return gamma, charge, adjoint, current


def check_four_fermions(current):
    # j = sum_{u<v} M[u,v] chi_u chi_v. Each product of two bilinears
    # with disjoint support occurs twice in its square.
    coefficients = {}
    for indices in combinations(range(12), 4):
        i, j, k, l = indices
        pfaffians = [m[i,j]*m[k,l] - m[i,k]*m[j,l] + m[i,l]*m[j,k]
                     for m in current]
        coefficient = -sum(pfaffians) / 6
        if coefficient:
            coefficients[indices] = coefficient
    # Independent expansion of 3 A^2 + <j,A> at the saddle A=-j/6.
    direct = {}
    for m in current:
        pairs = [(i, j, m[i,j]) for i, j in combinations(range(12), 2) if m[i,j]]
        for i, j, first in pairs:
            for k, l, second in pairs:
                word = (i, j, k, l)
                if len(set(word)) != 4:
                    continue
                sign = (-1)**sum(word[u] > word[v] for u, v in combinations(range(4), 2))
                saddle_first, saddle_second = -first / 6, -second / 6
                term = 3*saddle_first*saddle_second + first*saddle_second
                key = tuple(sorted(word))
                direct[key] = direct.get(key, 0) + sign*term
    assert {key: value for key, value in direct.items() if value} == coefficients
    assert len(coefficients) == 18
    assert coefficients[2, 3, 4, 5] == Rational(2, 3)
    return coefficients


def check_constant_gluino_elimination(gamma, charge, adjoint):
    # Independent evaluation on a noncommuting constant rank-three background.
    t = symbols("t")
    d = sum((kronecker_product(k, g) for k, g in zip(adjoint, gamma)), zeros(12))
    c = kronecker_product(eye(3), charge)
    assert d.T*c == c*d
    lift = (eye(12) + t*d/2).inv()
    schur = 2*eye(12) - 2*lift
    assert (schur - t*d*lift).applyfunc(lambda x: x.cancel()) == zeros(12)
    assert schur.diff(t).subs(t, 0) == d
    assert schur.diff(t, 2).subs(t, 0) == -d*d
    assert (c*schur + schur.T*c.T).applyfunc(lambda x: x.cancel()) == zeros(12)


def check_stationary_branches():
    x, y, h, r = symbols("x y h r")
    action = x*x*y*y/2 + 3*(x-h)**2 + 3*(y-h)**2
    gradient = [diff(action, field) for field in (x, y)]
    assert (gradient[0]-gradient[1] - (x-y)*(6-x*y)).expand() == 0
    symmetric = {x: r, y: r, h: r+r**3/6}
    assert all(component.subs(symmetric).expand() == 0 for component in gradient)
    tangent = Matrix([1, -1])
    assert hessian(action, (x, y)).subs(symmetric)*tangent == (6-r**2)*tangent
    other = {x: r, y: 6/r, h: r+6/r}
    assert all(component.subs(other).expand() == 0 for component in gradient)
    assert (action.subs(other) - (3*h**2-18).subs(other)).expand() == 0
    gap = action.subs(symmetric) - (3*h**2-18).subs(symmetric)
    assert (gap - (r**2-6)**2*(r**2+6)/12).expand() == 0
    series = sum((-1)**n * binomial(3*n, n)*h**(2*n+1) / ((2*n+1)*6**n)
                 for n in range(8))
    assert (series + series**3/6 - h).series(h, 0, 17).removeO().expand() == 0


if __name__ == "__main__":
    gamma, charge, adjoint, current = current_matrices()
    coefficients = check_four_fermions(current)
    check_constant_gluino_elimination(gamma, charge, adjoint)
    check_stationary_branches()
    print("495 exterior coefficients agree by Pfaffian minors and direct stationary substitution.")
    print("18 nonzero; coefficient (2,3,4,5) = 2/3 in units of 1/g^2 per site.")
    print("Noncommuting constant gluino Schur complement and both Taylor coefficients passed.")
    print("Three stationary branches, exact action difference and inverse series through order 15 passed.")
