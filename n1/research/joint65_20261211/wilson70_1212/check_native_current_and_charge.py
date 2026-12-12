"""Exact native Wilson signs, full source identities and charge contacts.

Run with python3 -I -B. Requires SymPy. These are finite algebra checks;
no original Haar integral, scaling-limit or operator-domain proof is run.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import json

import sympy as s


counts = Counter()
pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
one = s.eye(4)
gamma = [s.kronecker_product(pauli[1], x) for x in pauli]
gamma.append(s.kronecker_product(pauli[0], s.eye(2)))
C = s.diag(-s.I*pauli[1], s.I*pauli[1])
reflection = -C*gamma[3]
axes = range(4)
planes = tuple(combinations(axes, 2))
blade = {(i, j): (gamma[i]*gamma[j]-gamma[j]*gamma[i])/2
         for i, j in product(axes, repeat=2)}


def check(label, actual, expected):
    difference = actual-expected
    if isinstance(difference, s.MatrixBase):
        difference = difference.applyfunc(s.simplify)
        passed = difference == s.zeros(*difference.shape)
    else:
        difference = s.simplify(difference)
        passed = difference == 0
    if not passed:
        raise AssertionError((label, difference))
    counts[label] += 1


def slash(vector):
    return sum((x*g for x, g in zip(vector, gamma)), s.zeros(4))


def spin_contacts():
    check('native reflection', C*C, -one)
    check('native reflection', reflection*reflection, one)
    check('native reflection', reflection.T, reflection)
    for mu in axes:
        check('charge transpose', gamma[mu].T*C, -C*gamma[mu])
        for nu in axes:
            check('Clifford', gamma[mu]*gamma[nu]+gamma[nu]*gamma[mu],
                  2*one*int(mu == nu))
    for i, j in planes:
        b = blade[i, j]
        # Native negative-exponent equation and positive current integral.
        check('Ward spin shift', C*b*C.inv(), -b.T)
        check('operator spin shift', (C*b*gamma[3]*(-C*gamma[3])).T, b)
        for mu in axes:
            check('native kinetic calibration', (-b).T*C*gamma[mu], C*b*gamma[mu])
        curvature_sign = -1 if j == 3 else 1
        check('current adjoint', curvature_sign*(C*b*gamma[3]).conjugate()*reflection,
              reflection.T*C*b*gamma[3])
    for j in range(3):
        check('mixed coefficient two', -2*s.I*C*gamma[j]*reflection,
              2*s.diag(-pauli[j].T, pauli[j].T))
    check('positive Hamiltonian two', -2*C*gamma[3]*reflection, 2*one)


def stress_and_closure():
    for first, second in combinations_with_replacement(planes, 2):
        def form(pair):
            i, j = pair
            return one[:, i]*one[:, j].T-one[:, j]*one[:, i].T
        f, h = form(first), form(second)
        b, d = blade[first], blade[second]
        stress = f*h.T+h*f.T-s.trace(f*h.T)*one/2
        for mu in axes:
            check('all six-plane stress', b*gamma[mu]*d+d*gamma[mu]*b,
                  2*slash(stress[mu, :]))
    for i, j in product(axes, repeat=2):
        xi, eta = one[:, i], one[:, j]
        v = [(xi.T*C*g*eta)[0] for g in gamma]
        dyad = (xi*eta.T+eta*xi.T)*C
        check('symmetric Clifford dyad',
              sum((g*dyad*g for g in gamma), s.zeros(4)), -slash(v))
        if (i < 2) == (j < 2):
            check('same chirality vector', s.Matrix(v), s.zeros(4, 1))
        for rho in axes:
            actual = -sum((blade[rho, mu]*dyad*gamma[mu] for mu in axes), s.zeros(4))
            expected = 2*v[rho]*one-(slash(v)-dyad)*gamma[rho]
            check('native off-shell closure', actual, expected)
        for mu, k in product(axes, range(3)):
            derivative = [one if rho == k else s.zeros(4) for rho in axes]
            derivative[3] = -gamma[3]*gamma[k]
            actual = s.zeros(4)
            for rho, nu in product((k, 3), axes):
                actual -= (derivative[rho].T*C*gamma[nu]*dyad
                           *blade[rho, nu]*gamma[mu]/2)
            expected = -(v[k]*one+v[3]*derivative[3].T)*C*gamma[mu]
            check('native fermionic stress', actual, expected)
            if (i < 2) == (j < 2):
                check('same chirality current contact', actual, s.zeros(4))
    for pair in planes:
        f = one[:, pair[0]]*one[:, pair[1]].T-one[:, pair[1]]*one[:, pair[0]].T
        for mu in axes:
            check('native curvature response', blade[pair]*gamma[mu]-gamma[mu]*blade[pair],
                  2*slash(f[:, mu]))


def reflected_modes():
    vectors = [(1, 0, 0), (0, -1, 0), (0, 0, 1), (3, 4, 0),
               (1, 2, 2), (-6, 2, -3), (4, 4, 7), (-4, 4, 7)]
    for vector in vectors:
        p = s.Matrix(vector)
        r = s.sqrt(p.dot(p))
        spin = slash(p)
        gram = reflection*(gamma[3]+s.I*spin/r)*C/2
        check('positive native Gram', gram, gram.H)
        check('native Gram eigenvalues', gram*gram, gram)
        check('native Gram rank', gram.trace(), 2)
        check('direct native Gram', gram, C*(one+s.I*gamma[3]*spin/r)*C.H/2)
        for seed in (s.Matrix([1, 0, 0]), s.Matrix([0, 1, 0]),
                     s.Matrix([0, 0, 1]), s.Matrix([1, 2, -1])):
            # All tested intrinsic physical polarizations; no change to a field.
            e = p.cross(seed)
            if e == s.zeros(3, 1):
                continue
            check('curvature wave constraint', p.dot(e), 0)
            M = C*(s.I*spin+r*gamma[3])*slash(e)*gamma[3]/s.sqrt(2*r)
            L = M.conjugate()*gram*M.T
            check('independent native mixed mode', L+reflection*L.T*reflection,
                  -2*(e.H*e)[0]*(C*(r*gamma[3]+s.I*spin)*reflection).T)
            for sign in (-1, 1):
                derivative = list(-s.I*p)+[sign*r]
                fermion = slash(list(s.I*p)+[sign*r])
                curvature = sum(((derivative[i]*(list(e)+[0])[j]
                                  -derivative[j]*(list(e)+[0])[i])*blade[i, j]
                                 for i, j in planes), s.zeros(4))
                check('native pair cancellation', curvature*gamma[3]*fermion, s.zeros(4))
        for sign in (-1, 1):
            derivative = list(s.I*p)+[sign*r]
            on_shell = slash(derivative)
            check('full Dirac wave', on_shell*on_shell, s.zeros(4))
            # Direct curl identities remove the gradient in every component.
            for mu, nu, rho in product(axes, repeat=3):
                lhs = (derivative[mu]*(derivative[rho]*one[:, nu]-derivative[nu]*one[:, rho])
                       -derivative[nu]*(derivative[rho]*one[:, mu]-derivative[mu]*one[:, rho]))
                rhs = derivative[rho]*(derivative[mu]*one[:, nu]-derivative[nu]*one[:, mu])
                check('curvature translation all indices', lhs, rhs)


def multiply(left, right):
    answer = {}
    for a, x in left.items():
        for b, y in right.items():
            if a & b:
                continue
            inversions = sum((b & ((1 << i)-1)).bit_count()
                             for i in range(6) if a & (1 << i))
            mask = a | b
            answer[mask] = answer.get(mask, 0)+(-1)**inversions*x*y
    return {k: s.expand(v) for k, v in answer.items() if v != 0}


def derivative(poly, i):
    answer = {}
    for mask, value in poly.items():
        if mask & (1 << i):
            sign = (-1)**(mask & ((1 << i)-1)).bit_count()
            answer[mask ^ (1 << i)] = sign*value
    return answer


def negative_exponent(A):
    count = A.rows
    quadratic = {(1 << i) | (1 << j): -A[i, j]
                 for i, j in combinations(range(count), 2) if A[i, j] != 0}
    exponential = {0: s.Integer(1)}
    term = {0: s.Integer(1)}
    for degree in range(1, count//2+1):
        term = multiply(term, quadratic)
        for mask, value in term.items():
            exponential[mask] = exponential.get(mask, 0)+value/s.factorial(degree)
    return exponential


def all_source_contacts():
    for size in (4, 6):
        for singular in (False, True):
            A = s.zeros(size)
            for i, j in combinations(range(size), 2):
                if singular and (i >= size-2 or j >= size-2):
                    continue
                A[i, j] = (i+2)*(j+3)+(j-i)**2
                A[j, i] = -A[i, j]
            weight = negative_exponent(A)
            top = (1 << size)-1
            vacuum = weight.get(top, 0)
            for mask in range(1 << size):
                O = {mask: s.Integer(1)}
                for i in range(size):
                    row = {1 << j: A[i, j] for j in range(size) if A[i, j] != 0}
                    lhs = multiply(multiply(row, O), weight).get(top, 0)
                    rhs = multiply(derivative(O, i), weight).get(top, 0)
                    check('undivided native all-source equation', lhs, rhs)
            check('complete saturation retained', multiply({top: 1}, weight).get(top, 0), 1)
            if singular:
                check('singular vacuum', vacuum, 0)
            else:
                if vacuum == 0:
                    raise AssertionError('unexpected singular fixture')
                for i, j in product(range(size), repeat=2):
                    moment = multiply(multiply({1 << i: 1}, {1 << j: 1}), weight).get(top, 0)
                    check('native inverse sign', moment/vacuum, A.inv()[i, j])


def kernels_and_integrals():
    # pi^2 |z|^4 times the scalar Hessian on the fourth axis.
    hessian = s.diag(-s.Rational(1, 2), -s.Rational(1, 2),
                      -s.Rational(1, 2), s.Rational(3, 2))
    plane_kernel = s.zeros(6)
    for a, (i, j) in enumerate(planes):
        for b, (k, l) in enumerate(planes):
            plane_kernel[a, b] = (-int(j == l)*hessian[i, k]
                                  +int(j == k)*hessian[i, l]
                                  +int(i == l)*hessian[j, k]
                                  -int(i == k)*hessian[j, l])
    check('all-plane calibration matrix', plane_kernel, s.diag(1, 1, -1, 1, -1, -1))
    check('calibration nondegenerate', plane_kernel.det(), -1)
    t = s.symbols('t')
    check('pair radial first', s.integrate(t**2*(1-t)**2, (t, 0, 1)), s.Rational(1, 30))
    check('pair radial second', s.integrate(t**3*(1-t), (t, 0, 1)), s.Rational(1, 20))
    # Principal Wilson coefficient from its exact sin/cos symbol on axes.
    q = s.symbols('q', real=True)
    for mu in axes:
        scalar = 1-s.cos(q)
        numerator = scalar*one-s.I*s.sin(q)*gamma[mu]
        check('exact Wilson axis inverse',
              (scalar*one+s.I*s.sin(q)*gamma[mu])*numerator,
              (scalar**2+s.sin(q)**2)*one)
        limit = ((numerator/(scalar**2+s.sin(q)**2)+s.I*gamma[mu]/q)
                 .applyfunc(lambda x: s.limit(x, q, 0)))
        check('Wilson contact one half', limit, one/2)


if __name__ == '__main__':
    spin_contacts()
    stress_and_closure()
    reflected_modes()
    all_source_contacts()
    kernels_and_integrals()
    print(json.dumps({'groups': dict(sorted(counts.items())),
                      'exact_assertions': sum(counts.values()),
                      'physical_Haar_integrations': 0}, indent=2))
