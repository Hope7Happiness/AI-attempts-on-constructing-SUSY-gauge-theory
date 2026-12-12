"""Independent exact finite checks. Run python3 -I -B check_wilson.py."""
from collections import Counter
from itertools import combinations, product

import sympy as s


I = s.I
eye = s.eye(4)
zero = s.zeros(4)
eps = s.Matrix([[0, 1], [-1, 0]])
C = (s.zeros(2).row_join(eps)).col_join(eps.row_join(s.zeros(2)))
t = s.diag(1, 1, -1, -1)
pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -I], [I, 0]]), s.diag(1, -1)]
gamma = [t] + [s.zeros(2).row_join(I*x).col_join(
    (-I*x).row_join(s.zeros(2))) for x in pauli]
R = -C*t
counts = Counter()


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def equal(group, x, y):
    diff = x-y
    if isinstance(diff, s.MatrixBase):
        diff = diff.applyfunc(s.expand)
        check(group, diff == s.zeros(*diff.shape))
    else:
        check(group, s.expand(diff) == 0)


def slash(k):
    return sum((x*g for x, g in zip(k, gamma)), zero)


def pf(matrix):
    """Expand in the first row, respecting the supplied order of positions."""
    n = matrix.rows
    if n == 0:
        return s.Integer(1)
    result = 0
    for j in range(1, n):
        if matrix[0, j]:
            keep = [k for k in range(1, n) if k != j]
            result += (-1)**(j+1)*matrix[0, j]*pf(matrix.extract(keep, keep))
    return result


def saturated_rows():
    # An accretive two-block matrix with the same transpose relation.
    # Lower the mass on the first block from h=0 to h=2. Its Schur
    # complement is (2-h)I. The endpoint kernel has dimension four.
    D = (3*eye/2).row_join(t).col_join((-t).row_join(2*eye))
    Pi = s.diag(eye, zero)
    charge = s.diag(C, C)
    vac = pf(-charge*D)
    for h in [0, 1, 2]:
        A = D-h*Pi
        skew = -charge*A
        equal("skew", skew, -skew.T)
        equal("determinant", pf(skew)**2, A.det())
        equal("Schur", pf(skew)/vac, (2-s.Integer(h))**2/4)
        ratio = A*D.inv()
        block = ratio[:4, :4]
        off = ratio[:4, 4:]
        check("compression", (eye-block.H*block).is_positive_semidefinite)
        check("shear", (4*eye-off.H*off).is_positive_semidefinite)
        if h != 2:
            cov = (charge*A).inv()
            equal("equation", A*cov, charge.inv())
            equal("right equation", cov*A.T, charge.inv())
        for k in range(5):
            for rows in combinations(range(8), 2*k):
                rest = [i for i in range(8) if i not in rows]
                sign = (-1)**sum(x-j for j, x in enumerate(rows))
                numerator = sign*pf(skew.extract(rest, rest))
                check("minor bound", abs(numerator/vac) <= 3**k)
                if h != 2:
                    equal("ordered Wick", numerator,
                          pf(skew)*pf(cov.extract(rows, rows)))
                elif k < 2:
                    equal("zero below corank", numerator, 0)
                elif rows == (0, 1, 2, 3):
                    check("saturated", numerator != 0)


def geometry():
    u = s.Matrix(s.symbols("u0:3", real=True))
    v = s.Matrix(s.symbols("v0:3", real=True))
    w = s.Symbol("w", real=True)
    # The quaternion commutator before dividing by the group norm.
    def mul(a, x, b, y):
        return a*b-x.dot(y), a*y+b*x+x.cross(y)

    a, x = mul(w, u, 0, v)
    b, y = mul(0, v, w, u)
    equal("axis", a-b, 0)
    equal("axis", x-y, 2*u.cross(v))
    c, z = mul(a-b, x-y, w, -u)
    equal("axis", c*c+z.dot(z), 4*u.cross(v).dot(u.cross(v))*(w*w+u.dot(u)))
    for width in (2, 4, 6, 8):
        lap = s.zeros(width)
        for j in range(width-1):
            edge = s.eye(width)[:, j]-s.eye(width)[:, j+1]
            lap += edge*edge.T
        # With z a primitive 4*width root, reduce the doubled cosine
        # modes modulo its cyclotomic polynomial, avoiding radical forms.
        z = s.Symbol("z")
        order = 4*width
        poly = s.cyclotomic_poly(order, z)
        for j in range(width):
            def twice_cos(k):
                return z**((k*j) % order)+z**((-k*j) % order)
            mode = s.Matrix([twice_cos(2*x+1) for x in range(width)])
            diff = lap*mode-(2-twice_cos(2))*mode
            check("Neumann", all(s.rem(c, poly, z) == 0 for c in diff))
    vertices = list(product(range(2), repeat=4))
    edges = sum(sum(v) for v in vertices)
    equal("cube chords", edges-len(vertices)+1, 17)


def ward():
    x = s.symbols("x0:4")
    y = s.symbols("y0:4")
    b = s.Symbol("b")
    norm = sum(c*c for c in x)
    equal("Wilson symbol", (b*eye+I*slash(x))*(b*eye-I*slash(x)),
          (b*b+norm)*eye)
    equal("Dirac contact", (I*slash(x))*(-I*slash(x))*(-C), -norm*C)
    for r, j in combinations(range(4), 2):
        blade = gamma[r]*gamma[j]
        equal("variation sign", C*blade*(-C), -blade.T)
        for mu in range(4):
            equal("shift calibration", -blade.T*C*gamma[mu], C*blade*gamma[mu])
        curl = x[r]*gamma[j]-x[j]*gamma[r]
        force = sum(((norm*int(k == j)-x[k]*x[j])*x[r]*gamma[k]
                     -(norm*int(k == r)-x[k]*x[r])*x[j]*gamma[k]
                     for k in range(4)), zero)
        equal("curl contact", force, norm*curl)
        # Centered clover of a shifted link wave, four leaves in the
        # original orientation. The y's are the four link amplitudes.
        def leaf(a, d):
            i, l = a-1, d-1
            steps = [(i, 1), (l, 1), (i, -1), (l, -1)]
            total = 0
            for shift in range(4):
                phase = 1
                for k, sign in steps[shift:]+steps[:shift]:
                    if sign < 0:
                        phase /= x[k]
                    total += phase*sign*y[k]*(1+x[k])/2
                    if sign > 0:
                        phase *= x[k]
                equal("closed clover", phase, 1)
            return total/4

        rhs = (1+1/x[r])*(1+1/x[j])/4*(
            (x[r]-1)*(1+x[j])*y[j]/2-(x[j]-1)*(1+x[r])*y[r]/2)
        equal("four leaves", leaf(r+1, j+1), rhs)


def gluino_conversion():
    # Start with an arbitrary gluino row f and sum over outgoing projected
    # photon polarizations, independently of the action checker's direction.
    for p in [s.Matrix([0, 0, 1]), s.Matrix([3, -4, 0]), s.Matrix([2, 1, -2])]:
        r = s.sqrt(p.dot(p))
        g = slash([0, *p])
        W = R*(t+I*g/r)*C/2
        P = s.eye(3)-p*p.T/r**2
        for f in [*eye.columnspace(), s.Matrix([1+I, 2, -I, 3])]:
            gram = s.zeros(4)
            for e in [P[:, i] for i in range(3)]:
                row = -f.T*(r*t+I*g)*slash([0, *e])/s.sqrt(2*r)
                gram += row.H*row
            equal("converted gluino", gram+R*gram.T*R,
                  -2*(f.H*W*f)[0]*(C*(r*t+I*g)*R).T)


if __name__ == "__main__":
    saturated_rows()
    geometry()
    ward()
    gluino_conversion()
    for name, n in sorted(counts.items()):
        print(name, n)
    print("passed", sum(counts.values()))

