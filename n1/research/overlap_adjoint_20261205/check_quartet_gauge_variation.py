"""Exact ranks of quaternionic color variations and the thermal Weyl seed."""

from itertools import product

from sympy import I, Matrix, Poly, Rational, Symbol, diag, eye, factorial, kronecker_product, simplify, sqrt, zeros


def conjugate(u):
    return diag(1, -1, -1, -1)*u


def multiply(u, v):
    a, b, c, d = u
    return Matrix([[a, -b, -c, -d], [b, a, -d, c],
                   [c, d, a, -b], [d, -c, b, a]])*v


def variation(u, w):
    columns = []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        for basis in range(4):
            vector = eye(4)[:, basis]
            columns.append(multiply(multiply(conjugate(u[i]), vector), w[j])
                           - multiply(multiply(conjugate(u[j]), vector), w[i]))
    return Matrix.hstack(*columns)


def color_rank(u, w):
    first = Matrix.hstack(*u)
    second = Matrix.hstack(*w)
    gram_u = first.T*first
    gram_w = second.T*second
    if gram_u.trace()*gram_w.trace() == 0:
        return 0
    if gram_u*gram_w.trace() == gram_w*gram_u.trace():
        return {1: 0, 2: 2, 3: 4}[gram_u.rank()]
    return 4


def rank_tests():
    one, i, j, k = [eye(4)[:, col] for col in range(4)]
    zero = zeros(4, 1)
    profiles = [(zero, zero, zero), (one, zero, zero), (zero, one, one),
                (one, i, one-i), (j, k, j-k), (i, 2*j, zero),
                (one, i, j), (k, j, i), (one+i, i+j, 2*k)]
    counts = {0: 0, 2: 0, 4: 0}
    for u, w in product(profiles, repeat=2):
        rank = variation(u, w).rank()
        assert rank == color_rank(u, w)
        counts[rank] += 1
    assert all(counts.values())
    return counts


def wilson_derivative():
    wilson = diag(1, 3, -2, -4)
    sign = diag(1, 1, -1, -1)
    # An exact analytic similarity has derivative [generator,H].
    generator = Matrix([[0, 1, -2, 3], [-1, 0, 1, 4],
                        [2, -1, 0, -3], [-3, -4, 3, 0]])
    change = generator*wilson - wilson*generator
    derivative = generator*sign - sign*generator
    for row, col in product(range(2), range(2, 4)):
        assert derivative[row, col] == 2*change[row, col]/(wilson[row,row]-wilson[col,col])


def constant_seed():
    # Divide momenta and potentials by pi. The center pair has p4=+pi.
    sx, sy = Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]])
    spin = [Matrix([[0, 0, 0], [0, 0, -I], [0, I, 0]]),
            Matrix([[0, 0, I], [0, 0, 0], [-I, 0, 0]]),
            Matrix([[0, -I, 0], [I, 0, 0], [0, 0, 0]])]
    a = Rational(1, 16)
    t = 1+2*a*a
    mixing = a*(kronecker_product(sx, spin[0])+kronecker_product(sy, spin[1]))
    for temporal in (1, -1):
        chiral = mixing + I*kronecker_product(eye(2), temporal*eye(3)+t*spin[2])
        assert chiral.rank() == 5
        for profile in (chiral.nullspace()[0], chiral.H.nullspace()[0]):
            # Each fixed-color two-spinor is one quaternion, with a real
            # isometric identification of C² with four real coordinates.
            columns = [Matrix([profile[c].as_real_imag()[0], profile[c].as_real_imag()[1],
                               profile[c+3].as_real_imag()[0], profile[c+3].as_real_imag()[1]])
                       for c in range(3)]
            assert Matrix.hstack(*columns).rank() == 3
        spectrum = (chiral.H*chiral).eigenvals()
        assert spectrum[0] == 1 and spectrum[(t-1)**2] == 1
        assert all(simplify(v-(t-1)**2).is_positive for v in spectrum if v not in (0, (t-1)**2))
    assert 2*a+(t-1)<1 and 2*a+t<sqrt(5)


def holonomy_shift():
    # Re-expand the *scalar* polar equation, independently of the Dirac
    # matrix Taylor proof. e here measures pi/N and t measures t_N/pi.
    e = Symbol("e")
    a = Rational(1, 16)
    c2 = 2*a*a

    def truncate(expr):
        return Poly(expr, e).rem(Poly(e**7, e)).as_expr()

    def trig(argument, odd):
        value = 0
        for degree in range(int(odd), 7, 2):
            value += (-1)**(degree//2)*truncate(argument**degree)/factorial(degree)
        return truncate(value)

    def sqrt_jet(polynomial):
        target = Poly(polynomial, e)
        result = sqrt(target.nth(0))
        constant = result
        for degree in range(1, 7):
            remainder = target.nth(degree) - Poly(result**2, e).nth(degree)
            result += e**degree*remainder/(2*constant)
        return result

    def determinant_equation(second, fourth):
        temporal = 1+c2 + second*e**2 + fourth*e**4
        phase = e*(1-temporal)
        r = 1-trig(e*a, False)
        left, right = r-trig(phase, False), 2*r-trig(e, False)
        u, v = trig(phase, True), -trig(e, True)
        mixing_sq = truncate(2*trig(e*a, True)**2)
        real_det = truncate(left*right-u*v+mixing_sq)
        imag_det = truncate(left*v+right*u)
        modulus = sqrt_jet(truncate(real_det**2+imag_det**2))
        norm = sqrt_jet(truncate(left**2+right**2+u**2+v**2+2*mixing_sq+2*modulus))
        return Poly(truncate((norm+left+right)*(modulus+real_det) + imag_det*(u+v)), e)

    predicted = c2*(1-c2+c2*c2)/6
    without_shift = determinant_equation(0, 0)
    corrected = determinant_equation(predicted, 0)
    assert without_shift.nth(4) != 0 and all(corrected.nth(i)==0 for i in range(6))
    unit_fourth = determinant_equation(predicted, 1).nth(6) - corrected.nth(6)
    fourth = -corrected.nth(6)/unit_fourth
    assert unit_fourth != 0 and determinant_equation(predicted, fourth).is_zero
    return predicted, fourth


if __name__ == "__main__":
    counts = rank_tests()
    wilson_derivative()
    constant_seed()
    second, fourth = holonomy_shift()
    print(f"PASS: {sum(counts.values())} color profiles {counts}, four Wilson divided "
          f"differences and both thermal seed kernels, cokernels and singular gaps; "
          f"holonomy shift coefficients in pi units {second}, {fourth}")
