"""Check time-transport collar bounds using rational fundamental SU(2) rotations."""

from fractions import Fraction


def circle(tangent_half_angle):
    square = tangent_half_angle**2
    return ((1 - square) / (1 + square), 2 * tangent_half_angle / (1 + square))


def multiply(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g,
            a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)


def inverse(unit):
    return (unit[0], *(-coordinate for coordinate in unit[1:]))


def face_chord_squared(first, second):
    loop = multiply(multiply(first, second), multiply(inverse(first), inverse(second)))
    return 2 * (1 - loop[0])


def rotation(axis, cosine, sine):
    vector = [0, 0, 0]
    vector[axis] = sine
    return (cosine, *vector)


def main():
    ca, sa = circle(Fraction(3232, 100000))
    ce, se = circle(Fraction(7, 4000))
    cap_squared = Fraction(1, 120)**2 * (1 - Fraction(1, 480)**2)
    endpoint = []
    midpoint = []
    for axis, sign in enumerate((1, -1)):
        endpoint.append(rotation(axis, ca*ce - sign*sa*se, sa*ce + sign*ca*se))
        midpoint.append(rotation(axis, ca, sa))
        toward_next = rotation(axis, ce, -sign*se)
        assert multiply(toward_next, endpoint[axis]) == midpoint[axis]
    assert face_chord_squared(*endpoint) == (2*(sa*sa - se*se))**2
    assert face_chord_squared(*midpoint) == (2*sa*sa)**2
    assert max(face_chord_squared(*endpoint), (2*se)**2) < cap_squared
    assert cap_squared < face_chord_squared(*midpoint)
    for delta, expected in ((Fraction(1, 240), Fraction(31, 7200)),
                            (Fraction(1, 120), Fraction(2, 225))):
        assert delta + 8*delta**2 == expected
    assert Fraction(31, 7200) + Fraction(4, 3000) == Fraction(203, 36000) < Fraction(1, 160)
    assert 1 - 30*2*Fraction(2, 225) == Fraction(7, 15)
    print("Rational SU(2) endpoints inside and midpoint outside the exact convolution collar.")
    print("Core, smoothing and Wilson-kernel gap bounds passed in rational arithmetic.")


if __name__ == "__main__":
    main()
