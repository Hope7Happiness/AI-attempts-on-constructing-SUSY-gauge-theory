"""Exact rotation, orientation and torus checks for the Wilson trial unitary."""
from itertools import product
from sympy import I, Matrix, Rational, diag, eye, kronecker_product, sqrt, zeros

checks = 0


def check(test):
    global checks
    if not test:
        raise AssertionError(checks)
    checks += 1


def geometry():
    # Angles in units of pi/L. Seam jumps have size L, hence no
    # residual after the spin sign. The data factor by coordinates.
    for length in range(2, 10):
        width = length**2
        for period in (length**4, length**4 + length,
                       length**4 + length + width - 1, length**4 + 3*width + 1):
            count, rem = divmod(period-length, width)
            check(0 <= rem < width and count*width+length <= period)
            check((length*period**2-length*(count*width)**2)
                  <= 2*length*period*(width+length))
            check(length**2*(width+length) <= 2*period)
            check(count**2*length*width*length <= period**2)
            distances = [min(j+1, width-j) for j in range(width)]
            check(sum(Rational(1, j*j) for j in distances) <= 4)
            for x in range(length):
                check(min(x, length-x) <= min(x+1, length-x))
            for j in range(period):
                h = max(0, length-j)
                k = max(0, length-(j+1) % period)
                check(abs(k-h-length*(j+1 == period)) <= 1)
                check((k != h) == (j < length or j+1 == period))
                check(0 <= h <= length)
            # Only the seam and the ramp matter for the three-axis intersections.
            points = (0, 1, length-1, length, period-1)
            for signs in product((0, 1), repeat=3):
                for x in product(points, repeat=3):
                    theta = sum(s*max(0, length-j) for s, j in zip(signs, x))
                    retained = sum(s*(j < length)*all(
                        length <= x[k] < period-rem for k in range(3) if k != i)
                        for i, (s, j) in enumerate(zip(signs, x)))
                    check(retained <= 1)
                    for i in range(3):
                        y = list(x)
                        y[i] = (x[i]+1) % period
                        phi = sum(s*max(0, length-j) for s, j in zip(signs, y))
                        check(abs(phi-theta-signs[i]*length*(y[i] == 0)) <= 1)


def real_kernel():
    # Fixed real Majorana basis. J = iQ.
    a, b = Rational(3, 5), Rational(4, 5)
    rotation = Matrix([[a, -b], [b, a]])
    j = zeros(4)
    j[:2, 2:] = rotation
    j[2:, :2] = -rotation.T
    q = -I*j
    check(q.H == q and q*q == eye(4) and q.conjugate() == -q)
    s = Rational(5, 4)*eye(4)+Rational(3, 4)*q
    check(s.is_positive_definite and s.conjugate()*s == eye(4))
    for angles in product(((1, 0), (-1, 0), (a, b), (-b, -a)), repeat=4):
        c = diag(*(x for x, _ in angles))
        d = diag(*(y for _, y in angles))
        r = c + I*d*q
        check(r == r.conjugate())
        check(r*r.H-eye(4) == Matrix(4, 4, lambda i, k:
              I*(d[i, i]*c[k, k]-c[i, i]*d[k, k])*q[i, k]))
        sign = diag(-1, 1, -1, 1)
        t = sign*s*sign
        check(t*r-r*s == t*c-c*s+I*(t*d-d*s)*q)
    for singular in (0, Rational(1, 10), Rational(9, 10), 1, Rational(3, 2), 2):
        check((singular-1)**2 <= (singular**2-1)**2)


def implement():
    c = Matrix([[0, 1], [0, 0]])
    z = diag(1, -1)
    modes = [kronecker_product(c, eye(2)), kronecker_product(z, c)]
    rows = [(x+x.H)/sqrt(2) for x in modes]+[(x-x.H)/(I*sqrt(2)) for x in modes]
    parity = kronecker_product(z, z)
    for i, j in product(range(4), repeat=2):
        check(rows[i].H == rows[i])
        check(rows[i]*rows[j]+rows[j]*rows[i] == int(i == j)*eye(4))

    def plane(i, j):
        # half-angle cosine and sine 3/5, 4/5
        unitary = (3*eye(4)+8*rows[i]*rows[j])/5
        matrix = eye(4)
        matrix[i, i] = matrix[j, j] = -Rational(7, 25)
        matrix[j, i] = Rational(24, 25)
        matrix[i, j] = -matrix[j, i]
        check((unitary.H*unitary).expand() == eye(4))
        check(parity*unitary == unitary*parity)
        check(matrix.det() == 1 and matrix*matrix.T == eye(4))
        return unitary, matrix

    def acts(unitary, matrix):
        for i, row in enumerate(rows):
            check((unitary*row*unitary.H -
                   sum((matrix[i, j]*x for j, x in enumerate(rows)), zeros(4))).expand() == zeros(4))

    for i, j, k in product(range(4), repeat=3):
        if len({i, j, k}) != 3:
            continue
        u, r = plane(i, j)
        v, t = plane(j, k)
        acts(u, r)
        acts(v, t)
        acts(u*v, t*r)
        acts(u.H*v*u, r*t*r.H)
        check(t*r != r*t)


if __name__ == "__main__":
    geometry()
    real_kernel()
    implement()
    print(checks, "exact checks")
