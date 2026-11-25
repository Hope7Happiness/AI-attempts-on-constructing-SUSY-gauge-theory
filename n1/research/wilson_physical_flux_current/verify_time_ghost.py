"""Wilson global-spinor source tests on periodic boson and antiperiodic spin grids."""
from itertools import product

import numpy as np
import sympy as sp


def temporal_shift(period, seam):
    shift = sp.zeros(period)
    for t in range(period - 1):
        shift[t, t + 1] = 1
    shift[-1, 0] = seam
    return shift


def finite_thermal_pairings(period, q):
    """Invert the time operators at both axial momenta; the two spin channels span all rows."""
    identity = sp.eye(period)
    q = sp.Integer(q)
    boson = temporal_shift(period, 1)
    gauge = ((2 + q) * identity - boson - boson.T).inv()[:, 0]
    fermion = temporal_shift(period, -1)
    b = 1 + q / 2
    sine_squared = q - q**2 / 4
    laplace = b * (fermion + fermion.T)
    inverse = ((b**2 + 1 + sine_squared) * identity - laplace).inv()
    scalar = b * identity - (fermion + fermion.T) / 2
    central = (fermion - fermion.T) / 2
    # After multiplying the inverse by gamma_0, the spatial vector cancels
    # between k and -k. The remaining matrix is diagonal in gamma_0.
    rows = [((sign * scalar - central) * inverse)[:, 0] for sign in (1, -1)]
    assert min(gauge) > 0
    assert all(min(row[1:]) > 0 for row in rows)
    return [v**2 for v in gauge], [[a * b for a, b in zip(gauge, row)] for row in rows]


def difference_polynomial(values, t, coefficients):
    start = t - len(coefficients) + 1
    band = values[start:t + len(coefficients)]
    result = 0
    for coefficient in coefficients:
        result += coefficient * band[len(band) // 2]
        band = [a - 2*b + c for a, b, c in zip(band, band[1:], band[2:])]
    return result


def thermal_filter():
    checks = 0
    for period, q in product((8, 9, 12, 15), (1, 2, 3)):
        even, odd = finite_thermal_pairings(period, q)
        for t in range(3, period - 2):
            assert difference_polynomial(even, t, (0, -4*q-q*q, 1)) == 0
            for row in odd:
                assert difference_polynomial(row, t, (sp.Rational(q**4, (2+q)**2), -4*q, 1)) == 0
            checks += 3
        if q == 2:
            for t in range(4, period - 3):
                # 49 h(D) = 396 D - 81 D² + 4 D³.
                assert difference_polynomial(even, t, (0, 396, -81, 4)) == 0
                for row in odd:
                    assert difference_polynomial(row, t, (0, 396, -81, 4)) == 49*row[t]
                checks += 3
        if period % 2 == 0 and period >= 10:
            t = period // 2
            # D's expectation at the midpoint is the arithmetic mean of the
            # two roots. Together with the annihilator this fixes both weights.
            assert 2*difference_polynomial(even, t, (0, 1)) == (4*q + q*q)*even[t]
            for row in odd:
                assert difference_polynomial(row, t, (0, 1)) == 2*q*row[t]
            for values, poly in [(even, (0, -4*q-q*q, 1))] + [
                    (row, (sp.Rational(q**4, (2+q)**2), -4*q, 1)) for row in odd]:
                squared = [sum(poly[i]*poly[k-i] for i in range(3) if 0 <= k-i <= 2)
                           for k in range(5)]
                assert difference_polynomial(values, t, squared) == 0
            checks += 6
    print(f"{checks} exact thermal recurrence, seven-time filter and midpoint spectral checks")


def quaternion_product(left, right):
    scalar = left[..., :1]*right[..., :1] - (left[..., 1:]*right[..., 1:]).sum(-1, keepdims=True)
    vector = left[..., :1]*right[..., 1:] + right[..., :1]*left[..., 1:] + np.cross(left[..., 1:], right[..., 1:])
    return np.concatenate((scalar, vector), axis=-1)


def inverse(q):
    return q * np.array([1, -1, -1, -1])


def sandwich(q, v):
    return quaternion_product(quaternion_product(q, v), inverse(q))


def imaginary(q):
    value = q.copy()
    value[..., 0] = 0
    return value


def noncommuting_clovers():
    rng = np.random.default_rng(6103)
    group = [tuple(x) for x in np.eye(4)] + list(product((-.5, .5), repeat=4))
    links = np.asarray(group)[rng.integers(len(group), size=(4, 3, 3, 3, 3))]
    # The four axes have period three. All temporal links are retained.
    def shift(field, axis, reverse=False):
        if reverse:
            return np.roll(sandwich(inverse(links[axis]), field), 1, axis)
        return sandwich(links[axis], np.roll(field, -1, axis))

    def average(field):
        return sum(shift(field, axis, rev) for axis in range(3) for rev in (False, True)) / 6

    n = 3
    def walk(field):
        # Integrand of p_n at u=1/2.
        layer = field
        result = 0
        r = 3/5
        for k in range(n):
            result = result + (1-r)*r**k*layer
            layer = average(layer)
        return result + r**n*layer

    for axis in range(3):
        central = links[axis]
        def shifts_at_end(other):
            far_time = np.roll(links[3], -1, axis)
            return quaternion_product(quaternion_product(links[3], other), inverse(far_time))

        next_link = shifts_at_end(np.roll(central, -1, 3))
        last_temporal = np.roll(links[3], 1, 3)
        last_link = quaternion_product(quaternion_product(inverse(last_temporal),
                                      np.roll(central, 1, 3)), np.roll(last_temporal, -1, axis))
        outgoing = imaginary(quaternion_product(next_link, inverse(central)) +
                             quaternion_product(central, inverse(last_link))) / 2
        incoming = np.roll(imaginary(quaternion_product(inverse(central), next_link) +
                                     quaternion_product(inverse(last_link), central)) / 2, 1, axis)
        assert np.array_equal(incoming, shift(outgoing, axis, True))
        clover = (outgoing + incoming)/2

        def x(field):
            return (2*field - shift(field, axis) - shift(field, axis, True))/4

        def series(field):
            total = field.copy()
            for _ in range(n):
                field = x(field)
                total += field
            return total

        field = series(walk(clover))
        tangent = (field + shift(field, axis))/2
        velocity = walk(outgoing)
        power = velocity
        for _ in range(n+1):
            power = x(power)
        commutator = walk(shift(outgoing, axis, True)) - shift(velocity, axis, True)
        assert np.linalg.norm(commutator) > .01
        correction = series(commutator)
        predicted = velocity - power + (correction + shift(correction, axis))/4
        np.testing.assert_allclose(tangent, predicted, rtol=0, atol=3e-15)
    print("Noncommuting compact clover endpoints and ordered walk on a periodic 3^4 grid")


def directional_coefficients():
    b2 = sp.Rational(5, 12)
    coeff = [(b2-(1+value)/4)/2 for value in (sp.Rational(1, 3), sp.Integer(1))]
    assert coeff == [sp.Rational(1, 24), -sp.Rational(1, 24)]
    q = sp.symbols('q', positive=True)
    b = 1 + q/2
    cosh_f = (b**2 + 1 + q - q**2/4)/(2*b)
    assert sp.factor(b-cosh_f - q**2/(4*b)) == 0
    assert sp.factor(4*(b*cosh_f-1) - 4*q) == 0
    print("Exact axial pole splitting and the two extremal cubic scalar errors")


if __name__ == "__main__":
    directional_coefficients()
    noncommuting_clovers()
    thermal_filter()
