"""Rational certificate for the signed angular integration-by-parts kernel."""
from fractions import Fraction as Q
from itertools import product
from math import factorial
from pathlib import Path
from runpy import run_path


# Reuse the cosine, hyperbolic and cyclic weight enclosures from #668.
ref = run_path(str(Path(__file__).with_name("check_overlap_cyclic_toron_haar_dec20.py")))
pi_lo = ref["PI_LO"]
constants, weight = ref["constants"], ref["weight"]
down, up = ref["down"], ref["up"]


def preliminary():
    assert pi_lo < (16 * ref["arctan_sum"](Q(1, 5), 12)
                    - 4 * ref["arctan_sum"](Q(1, 239), 13))
    assert ref["PI_HI"] > (16 * ref["arctan_sum"](Q(1, 5), 13)
                            - 4 * ref["arctan_sum"](Q(1, 239), 12))
    # Bound the spatial tail of the logarithmic derivative of W(0,u).
    for r, denom in ((1, 530), (Q(1414, 1000), 7000), (Q(1732, 1000), 50000)):
        assert sum((2*pi_lo*r)**j / factorial(j) for j in range(32)) > denom
    assert 1414**2 < 2*10**6 and 1732**2 < 3*10**6
    assert 9*Q(1, 4*530) < Q(1, 2)
    tail = Q(6, 530) + Q(12, 7000) + Q(8, 50000) + Q(196, 530**2)
    assert 12 * tail / (1-Q(1, 530))**2 < Q(1, 5)

    # 3-dimensional sum |k|^-6 over the first two max-norm shells
    # and integral upper tail for the remaining shells.
    zeta = Q(8, 2**3) + Q(2, 5*2**5)
    for k in product(range(-2, 3), repeat=3):
        m = sum(x*x for x in k)
        if m:
            zeta += Q(1, m**3)
    assert zeta < 11


def lower_response(c_lo, c_hi, data):
    h_lo, h_hi = zip(*[(b_lo / (a_hi-c_lo), b_hi / (a_lo-c_hi))
                       for ((a_lo, a_hi), (b_lo, b_hi)) in data])
    return max(0, down(9*h_lo[0] + 18*h_lo[1] - 27*h_hi[2]))


def cells(radius, upper, grid):
    left = constants(upper) if upper is not None else None
    right = constants(Q(0))
    response = constants(radius)
    for (_, c_hi), (c_lo, _) in zip(grid, grid[1:]):
        a, b = weight(c_lo, c_hi, left)
        d, e = weight(c_lo, c_hi, right)
        d, e = (4-c_hi)*d, (4-c_lo)*e
        f = lower_response(c_lo, c_hi, response)
        g = ref["upper_response"](c_lo, c_hi, response)
        assert 0 <= f <= g and 0 < a <= b and 0 < d <= e
        yield ((1+c_lo)*a, (1+c_hi)*b, (1+c_lo)*d, (1+c_hi)*e,
               f, g, e/d)


def kernel_bound(radius, upper, grid):
    rows = list(cells(radius, upper, grid))
    step = Q(1, 2*len(rows))
    tail = (Q(11*2187, 512) / pi_lo**6
            * ((1-radius)**(-6) + (1+radius)**(-6)))
    l_lo = l_hi = l_d = 0
    r_lo = sum(row[2] for row in rows)
    r_hi = sum(row[3] for row in rows)
    r_d = sum(row[2]*row[4] for row in rows)
    right_prefix = 0
    left_suffix = sum(row[0] for row in rows)
    largest = second = 0
    for i, (a, b, d, e, f, g, e_over_d) in enumerate(rows):
        # Bounds on left and right integrated density divided by density at u.
        # At the final cell, cancel the decreasing (1+c) in the right ratio.
        right = step*r_hi/d if d else step*e_over_d
        assert (d == 0) == (i == len(rows)-1)
        # Conditional D averages decrease as the dividing point increases.
        left_mean = l_d/l_lo if i else g
        r_lo, r_hi, r_d = r_lo-d, r_hi-e, r_d-d*f
        right_mean = r_d/r_hi if r_hi else 0
        l_lo, l_hi, l_d = l_lo+a, l_hi+b, l_d+b*g
        if a:
            left = step*l_hi/a
            common = left*right/(left+right)
        else:
            common = right
        assert common >= 0 and left_mean >= right_mean
        ceiling = up(common*(2*(left_mean-right_mean)+tail))
        largest = max(largest, ceiling)
        # Pointwise bound on normalized reference cell mass from reverse ratios.
        left_suffix -= a
        cell_mass = up(Q(1) / (right_prefix/e + left_suffix/b))
        right_prefix += d
        second += cell_mass*ceiling**2
    assert r_hi == r_lo == r_d == 0
    return largest, second


def polynomial_fixture():
    # On [0,1], q=(1-x^2)^2, Y=1-x^2, m=6/7, K=x(1-x^2)/7.
    # Raw derivative test against x^(2j), including densities with interior zeros.
    def moment(j):
        return Q(1, 2*j+1) - Q(2, 2*j+3) + Q(1, 2*j+5)

    def sides(j):
        value = moment(j)/7 - moment(j+1)
        force = -2*j*(moment(j)-moment(j+1))/7
        return value, force

    for j in range(30):
        value, force = sides(j)
        assert value == force and force <= 0
    for j in range(1, 16):
        # Nonnegative (x^2 - j/16)^2 vanishes in the interior.
        coeff = (Q(j, 16)**2, -Q(j, 8), 1)
        lhs, rhs = [sum(coeff[i]*sides(i)[k] for i in range(3))
                    for k in range(2)]
        assert lhs == rhs
    assert sides(0)[1]-sides(1)[1] > 0


def check():
    preliminary()
    polynomial_fixture()
    grid = list(ref["cosine_grid"](1024))
    radii = (0, 10, 16, 22, 28, None)
    expected = ((220701, 26488), (224035, 30715), (211389, 30380),
                (196094, 28169), (186380, 29269))
    for lower, upper, radius, target in zip(radii[:-1], radii[1:],
                                            (0, 5, 9, 12, 16), expected, strict=True):
        assert 3*radius**2 <= lower**2
        h = None if upper is None else Q(upper, 100)
        value, second = kernel_bound(Q(radius, 100), h, grid)
        bounds = (value*10**6).__ceil__(), (second*10**6).__ceil__()
        print("radius in hundredths", lower, upper, "bounds in millionths",
              *bounds)
        assert bounds == target
        assert value < Q(9, 40) and second < Q(22, 125)**2
    assert Q(186, 100) + Q(9, 40)*Q(3, 5) + Q(1, 200) == 2
    print("PASS uniform angular kernel bound.")


if __name__ == "__main__":
    check()
