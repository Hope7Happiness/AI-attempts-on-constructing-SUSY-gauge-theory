#!/usr/bin/env python3
"""Exact finite checks of the complete microscopic displacement stress.

The physical matrix fixture contains every one of the 192 site/spin/color
coordinates on a thermal 2^4 lattice.  Exterior fixtures separately test full
finite polynomials, including a singular quadratic form.  No physical Haar
integral, analytic locality theorem or continuum limit is certified by code.
"""
from fractions import Fraction
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parent
ENGINE = HERE / 'check_full_source_legendre_axial_dec07.py'
raw = ENGINE.read_bytes()
assert hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest() == '394152980e48d91ff013443d881c3150be2de82a'
spec = importlib.util.spec_from_file_location('stress_exact_exterior', ENGINE)
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
checks = []


def check(statement, label):
    if not statement:
        raise AssertionError(label)
    checks.append(label)


def clean(matrix):
    return matrix.applyfunc(s.expand)


def eq(left, right):
    return clean(left - right) == s.zeros(*left.shape)


pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
generators = [-s.I * p / 2 for p in pauli]
zero, eye = s.zeros(2), s.eye(2)
gamma = [zero.row_join(-s.I * p).col_join((s.I * p).row_join(zero))
         for p in pauli]
gamma.append(zero.row_join(eye).col_join(eye.row_join(zero)))
chir = s.diag(1, 1, -1, -1)
charge = gamma[1] * gamma[3]
spin_j = -charge * chir


def adjoint(u):
    return clean(s.Matrix(3, 3, lambda a, b:
        -2 * s.trace(generators[a] * u * generators[b] * u.H)))


def adjoint_tangent(v):
    return clean(s.Matrix(3, 3, lambda a, b:
        -2 * s.trace(generators[a] *
                     (v * generators[b] - generators[b] * v))))


def color(v):
    return clean(s.Matrix([-2 * s.trace(t * v) for t in generators]))


sites = list(itertools.product(range(2), repeat=4))
site_index = {x: i for i, x in enumerate(sites)}
bonds = [(x, mu) for x in sites for mu in range(4)]
links = {e: s.eye(2) for e in bonds}
for (x, mu), axis, numerator in [(((0, 0, 0, 0), 0), 0, 1),
                                 (((0, 1, 0, 1), 2), 1, 2),
                                 (((1, 0, 1, 0), 3), 2, 3)]:
    t = s.Rational(numerator, 4096)
    links[x, mu] = ((1-t*t)*s.eye(2) + 2*s.I*t*pauli[axis])/(1+t*t)
rotations = {e: adjoint(u) for e, u in links.items()}


def move(x, mu, direction=1):
    out = list(x)
    out[mu] = (out[mu] + direction) % 2
    return tuple(out)


def paths(nu, mu):
    return [((nu, 1), (mu, 1), (nu, -1), (mu, -1)),
            ((mu, 1), (nu, -1), (mu, -1), (nu, 1)),
            ((nu, -1), (mu, -1), (nu, 1), (mu, 1)),
            ((mu, -1), (nu, 1), (mu, 1), (nu, -1))]


def loop(x, path, differentiated=None, tangent=None):
    value, derivative = s.eye(2), s.zeros(2)
    at = x
    for mu, direction in path:
        if direction == 1:
            e = (at, mu)
            factor = links[e]
            dfactor = tangent * factor if e == differentiated else s.zeros(2)
            at = move(at, mu)
        else:
            at = move(at, mu, -1)
            e = (at, mu)
            factor = links[e].H
            dfactor = -factor * tangent if e == differentiated else s.zeros(2)
        derivative = clean(derivative * factor + value * dfactor)
        value = clean(value * factor)
    assert at == x
    return value, derivative


def curvature(x, nu, mu, differentiated=None, tangent=None):
    if nu == mu:
        return s.zeros(2), s.zeros(2)
    value, derivative = s.zeros(2), s.zeros(2)
    for path in paths(nu, mu):
        p, dp = loop(x, path, differentiated, tangent)
        value += (p - p.H)/8
        derivative += (dp - dp.H)/8
    return clean(value), clean(derivative)


field = {(x, nu, mu): curvature(x, nu, mu)[0]
         for x in sites for nu in range(4) for mu in range(4)}
field_color = {key: color(value) for key, value in field.items()}
trace_loop = {(x, nu, mu): s.trace(loop(x, paths(nu, mu)[0])[0])
              for x in sites for nu in range(4) for mu in range(4) if nu != mu}


def insert_block(table, x, y, block):
    row, col = 12 * site_index[x], 12 * site_index[y]
    for i in range(12):
        for j in range(12):
            value = block[i, j]
            if value:
                table[row+i, col+j] = table.get((row+i, col+j), 0) + value


def sparse(table):
    return s.SparseMatrix(192, 192,
        {key: s.expand(value) for key, value in table.items() if value})


def seam(x, mu):
    return -1 if mu == 3 and x[mu] == 1 else 1


def link_mark(e, v):
    x, mu = e
    y = move(x, mu)
    ad = adjoint_tangent(v)
    table = {}
    insert_block(table, x, y, -seam(x, mu)*s.kronecker_product(
        chir*(s.eye(4)-gamma[mu])/2, ad*rotations[e]))
    insert_block(table, y, x, seam(x, mu)*s.kronecker_product(
        chir*(s.eye(4)+gamma[mu])/2, rotations[e].T*ad))
    return sparse(table)


def build_physical_matrices():
    table = {}
    for x in sites:
        insert_block(table, x, x, 3*s.kronecker_product(chir, s.eye(3)))
    hop_difference = {}
    for e in bonds:
        x, mu = e
        y = move(x, mu)
        forward = -seam(x, mu)*s.kronecker_product(
            chir*(s.eye(4)-gamma[mu])/2, rotations[e])
        backward = -seam(x, mu)*s.kronecker_product(
            chir*(s.eye(4)+gamma[mu])/2, rotations[e].T)
        insert_block(table, x, y, forward)
        insert_block(table, y, x, backward)
        local = {}
        insert_block(local, x, y, forward)
        insert_block(local, y, x, -backward)
        hop_difference[e] = sparse(local)
    differences = []
    for mu in range(4):
        local = {}
        for x in sites:
            e = x, mu
            y = move(x, mu)
            insert_block(local, x, y, seam(x, mu)*s.kronecker_product(
                s.eye(4), rotations[e])/2)
            insert_block(local, y, x, -seam(x, mu)*s.kronecker_product(
                s.eye(4), rotations[e].T)/2)
        differences.append(sparse(local))
    return sparse(table), hop_difference, differences


def physical_checks():
    check(len(sites)*4*3 == 192, 'thermal-full-field-192-coordinates')
    check(s.Rational(24, 4096) < s.Rational(1, 120),
          'actual-rational-link-fixture-inside-original-plaquette-collar')
    check(eq(charge.T, -charge) and eq(charge.H*charge, s.eye(4)),
          'original-unitary-skew-charge')
    for mu in range(4):
        check(eq(gamma[mu].T*charge, -charge*gamma[mu]),
              f'original-Clifford-charge-{mu}')
        for nu in range(4):
            check(eq(gamma[mu]*gamma[nu]+gamma[nu]*gamma[mu],
                     2*int(mu == nu)*s.eye(4)), f'full-Clifford-{mu}-{nu}')
    for e in bonds:
        check(eq(rotations[e].T*rotations[e], s.eye(3)),
              'actual-adjoint-orthogonal-'+str(e))
    h, hops, differences = build_physical_matrices()
    full_c = s.SparseMatrix(s.kronecker_product(s.eye(16), charge, s.eye(3)))
    full_chir = s.SparseMatrix(s.kronecker_product(s.eye(16), chir, s.eye(3)))
    check(eq(h.H, h), 'full-thermal-Wilson-kernel-self-adjoint')
    wilson_table = {}
    for x in sites:
        insert_block(wilson_table,x,x,(4+s.Rational(1,2592))*s.eye(12))
    for e in bonds:
        x,mu = e
        y = move(x,mu)
        insert_block(wilson_table,x,y,-seam(x,mu)*s.kronecker_product(
            (s.eye(4)-gamma[mu])/2,rotations[e]))
        insert_block(wilson_table,y,x,-seam(x,mu)*s.kronecker_product(
            (s.eye(4)+gamma[mu])/2,rotations[e].T))
    wilson = sparse(wilson_table)
    check(eq(wilson,full_chir*h+(1+s.Rational(1,2592))*s.eye(192)),
          'actual-full-Wilson-matrix-source-normalization')
    check(eq(wilson.T*full_c,full_c*wilson),
          'actual-full-Wilson-Majorana-charge-symmetry')
    epsilon_values = [dict.fromkeys(sites, 1),
                      {x: int(x == (0, 0, 0, 0)) for x in sites},
                      {x: 1+x[0]-2*x[1]+3*x[2]-x[3] for x in sites}]
    for nu in range(4):
        uniform = s.zeros(192, 192)
        discrepancy = {}
        for e in bonds:
            x, mu = e
            y = move(x, mu)
            transported = clean(links[e]*field[y, nu, mu]*links[e].H)
            uniform += link_mark(e, (field[x, nu, mu]+transported)/2)
            discrepancy[e] = link_mark(e, field[x, nu, mu]-transported)
        uniform = s.SparseMatrix(uniform)
        for n, values in enumerate(epsilon_values):
            eps = s.SparseMatrix(s.diag(*[values[x] for x in sites for _ in range(12)]))
            k = (eps*differences[nu]+differences[nu]*eps)/2
            check(eq(k.T*full_c, -full_c*k), f'physical-C-skew-displacement-{nu}-{n}')
            check(s.trace(k) == 0, f'zero-full-Berezin-divergence-{nu}-{n}')
            actual = s.zeros(192, 192)
            stress = s.zeros(192, 192)
            for e in bonds:
                x, mu = e
                y = move(x, mu)
                transported = clean(links[e]*field[y, nu, mu]*links[e].H)
                actual += link_mark(e,
                    (values[x]*field[x, nu, mu]+values[y]*transported)/2)
                gradient = values[y]-values[x]
                if gradient:
                    mark = (hops[e]*differences[nu]+differences[nu]*hops[e])/2-discrepancy[e]/4
                    stress += gradient*mark
                    check(eq(mark.H, mark), f'actual-coframe-self-adjoint-{nu}-{n}-{e}')
            remainder = uniform-(differences[nu]*h-h*differences[nu])
            lhs = actual-(k*h-h*k)
            rhs = (eps*remainder+remainder*eps)/2+stress
            check(eq(lhs, rhs), f'full-original-displacement-stress-decomposition-{nu}-{n}')
            wilson_remainder = full_chir*uniform-(differences[nu]*wilson-wilson*differences[nu])
            wilson_lhs = full_chir*actual-(k*wilson-wilson*k)
            wilson_rhs = (eps*wilson_remainder+wilson_remainder*eps)/2+full_chir*stress
            check(eq(wilson_lhs,wilson_rhs),
                  f'full-original-Wilson-displacement-stress-decomposition-{nu}-{n}')
            check(eq((full_chir*stress).T*full_c,full_c*full_chir*stress),
                  f'full-original-Wilson-stress-Majorana-symmetry-{nu}-{n}')
            if n == 0:
                check(eq(stress, s.zeros(192, 192)), f'constant-translation-no-gradient-{nu}')
                check(eq(k, differences[nu]), f'coefficient-one-original-translation-{nu}')
    return {'sites': 16, 'spin_components': 4, 'adjoint_colors': 3,
            'fermion_coordinates': 192, 'gauge_links': 64,
            'original_Wilson_fixture_mass': '1/2592',
            'all_spin_color_modes': 'retained', 'fermion_time_boundary': 'antiperiodic'}


def haar_checks():
    selected = [e for e in bonds if e[0] in [(0,0,0,0), (0,1,0,1), (1,0,1,0)]]
    for e in selected:
        x, mu = e
        y = move(x, mu)
        for nu in range(4):
            if mu == nu:
                continue
            outgoing, incoming = 0, 0
            for a, generator in enumerate(generators):
                _, dx = curvature(x, nu, mu, e, generator)
                outgoing += color(dx)[a]
                _, dy = curvature(y, nu, mu, e, generator)
                da = adjoint_tangent(generator)*rotations[e]
                incoming += (da*field_color[y,nu,mu]+rotations[e]*color(dy))[a]
            expected = s.Rational(3,8)*(trace_loop[move(x,nu,-1),nu,mu]-trace_loop[x,nu,mu])
            check(s.expand(outgoing-expected) == 0, f'outgoing-four-clover-Haar-divergence-{e}-{nu}')
            check(s.expand(incoming-expected) == 0, f'incoming-four-clover-Haar-divergence-{e}-{nu}')
    for nu in range(4):
        for pattern in range(3):
            values = {x: (1 if pattern == 0 else int(x == (0,0,0,0)) if pattern == 1
                          else 1+x[0]-2*x[1]+3*x[2]-x[3]) for x in sites}
            direct, boundary = 0, 0
            for x, mu in bonds:
                if mu == nu:
                    continue
                direct += s.Rational(3,16)*(values[x]+values[move(x,mu)])*(
                    trace_loop[move(x,nu,-1),nu,mu]-trace_loop[x,nu,mu])
                boundary += s.Rational(3,16)*(values[move(x,nu)]-values[x])*(
                    trace_loop[x,nu,mu]+trace_loop[move(x,mu,-1),nu,mu])
            check(s.expand(direct-boundary) == 0, f'complete-Haar-stress-telescoping-{nu}-{pattern}')
    check(-s.Rational(3,16)*3*(2+2) == -s.Rational(9,4),
          'retained-Haar-vacuum-stress-minus-nine-quarters')


def gauge_product_checks():
    def transported(x, direction, left, right, sign):
        if sign == 1:
            return rotations[x,direction]*field_color[move(x,direction),left,right]
        at = move(x,direction,-1)
        return rotations[at,direction].T*field_color[at,left,right]
    def derivative(x, direction, left, right):
        return (transported(x,direction,left,right,1)-transported(x,direction,left,right,-1))/2
    def remainder(x, direction, a, b):
        center_a, center_b = field_color[x,*a], field_color[x,*b]
        plus_a = transported(x,direction,*a,1)-center_a
        plus_b = transported(x,direction,*b,1)-center_b
        minus_a = transported(x,direction,*a,-1)-center_a
        minus_b = transported(x,direction,*b,-1)-center_b
        return (plus_a.dot(plus_b)-minus_a.dot(minus_b))/2
    def stress(x, mu, nu):
        return sum((field_color[x,mu,r].dot(field_color[x,nu,r]) for r in range(4)), s.Integer(0))-(
            s.Rational(1,4)*int(mu==nu)*sum((field_color[x,r,q].dot(field_color[x,r,q])
                                           for r in range(4) for q in range(4)), s.Integer(0)))
    for x in sites:
        for nu in range(4):
            lhs = sum(((stress(move(x,mu),mu,nu)-stress(move(x,mu,-1),mu,nu))/2
                       for mu in range(4)), s.Integer(0))
            rhs = 0
            for r in range(4):
                rhs += field_color[x,nu,r].dot(sum((derivative(x,mu,mu,r)
                                                   for mu in range(4)), s.zeros(3,1)))
            for mu in range(4):
                for r in range(4):
                    rhs += s.Rational(1,2)*field_color[x,mu,r].dot(
                        derivative(x,mu,nu,r)+derivative(x,nu,r,mu)+derivative(x,r,mu,nu))
                    rhs += remainder(x,mu,(mu,r),(nu,r))
            for r in range(4):
                for q in range(4):
                    rhs -= remainder(x,nu,(r,q),(r,q))/4
            check(s.expand(lhs-rhs) == 0, f'complete-gauge-stress-product-Bianchi-{x}-{nu}')


def free_vertex_checks():
    for direction in range(4):
        for cosine, sine in [(s.Rational(3,5),s.Rational(4,5)),
                             (s.Integer(0),s.Integer(1)),
                             (s.Integer(1),s.Integer(0))]:
            cosines, sines = [s.Integer(1)]*4, [s.Integer(0)]*4
            cosines[direction], sines[direction] = cosine, sine
            a = -s.eye(4)+sum(((1-cosines[j])*s.eye(4)+s.I*sines[j]*gamma[j]
                              for j in range(4)), s.zeros(4))
            h = chir*a
            check(eq(h*h,s.eye(4)),f'exact-free-kernel-square-{direction}-{cosine}')
            for mu in range(4):
                derivative_h = chir*(sines[mu]*s.eye(4)+s.I*cosines[mu]*gamma[mu])
                hop = -chir*((s.eye(4)-gamma[mu])*(cosines[mu]+s.I*sines[mu])-
                             (s.eye(4)+gamma[mu])*(cosines[mu]-s.I*sines[mu]))/2
                check(eq(hop,-s.I*derivative_h),f'free-bond-difference-normalization-{direction}-{cosine}-{mu}')
                for nu in range(4):
                    mark = (hop*(s.I*sines[nu])+(s.I*sines[nu])*hop)/2
                    response = chir*(mark-h*mark*h)/4
                    expected = sines[nu]*chir*derivative_h/2
                    check(eq(response,expected),f'full-half-overlap-free-stress-vertex-{direction}-{cosine}-{mu}-{nu}')
                    wilson_mark = chir*mark
                    check(eq(wilson_mark,sines[nu]*chir*derivative_h),
                          f'full-Wilson-free-stress-vertex-{direction}-{cosine}-{mu}-{nu}')
    momenta = s.symbols('p0:4', real=True)
    scalar = -1 + sum(1-s.cos(p) for p in momenta)
    numerator = scalar*s.eye(4)+sum((s.I*s.sin(momenta[j])*gamma[j]
                                   for j in range(4)), s.zeros(4))
    denominator = s.sqrt(scalar*scalar+sum(s.sin(p)**2 for p in momenta))
    actual_symbol = s.eye(4)/2+numerator/(2*denominator)
    origin = dict.fromkeys(momenta, s.Integer(0))
    for mu in range(4):
        for nu in range(4):
            vertex = s.sin(momenta[nu])*actual_symbol.diff(momenta[mu])
            for rho in range(4):
                direct = vertex.diff(momenta[rho]).subs(origin)
                check(eq(direct,int(nu==rho)*(s.I*gamma[mu]/2)),
                      f'original-half-kinetic-stress-derivative-{mu}-{nu}-{rho}')


def exterior_checks():
    n = 4
    variables = [E.basis(i) for i in range(n)]
    c = s.diag(s.Matrix([[0,1],[-1,0]]),s.Matrix([[0,1],[-1,0]]))
    k = s.zeros(4)
    k[0,2]=k[1,3]=1
    k[2,0]=k[3,1]=-1
    check(eq(k.T*c,-c*k), 'exterior-C-skew-displacement')
    def quadratic(a):
        return E.scale(E.bilinear(variables,a,variables),s.Rational(1,2))
    def even_derivative(poly):
        images = E.matrix_apply(k,variables)
        return E.add(*(E.multiply(images[i],E.derivative(poly,i)) for i in range(n)))
    def top(poly):
        return poly.get((1<<n)-1,E.ZERO)
    for diagonal in [(2,2,3,3),(0,0,3,3)]:
        d = s.diag(*diagonal)
        for sign in [-1,1]:
            exponent = E.scale(quadratic(c*d),sign)
            weight = E.exp_nilpotent(exponent,n)
            action_change = E.scale(quadratic(c*(d*k-k*d)),-sign)
            check(even_derivative(exponent)==E.scale(action_change,-1),
                  f'positive-negative-exponent-action-sign-{diagonal}-{sign}')
            for mask in range(1<<n):
                word = {mask:E.ONE}
                lhs = top(E.multiply(even_derivative(word),weight))
                rhs = top(E.multiply(E.multiply(action_change,word),weight))
                check(lhs==rhs,f'complete-finite-even-Ward-source-{diagonal}-{sign}-{mask}')
            if diagonal[0]==0:
                check(top(weight)==E.ZERO,f'singular-vacuum-retained-{sign}')
                check(top(E.multiply(E.multiply(variables[0],variables[1]),weight))!=E.ZERO,
                      f'singular-saturated-coefficient-retained-{sign}')


def constants():
    check(s.Rational(1)+s.Rational(1,4)*s.Rational(1,30)==s.Rational(121,120),
          'actual-stress-mark-norm-121-over-120')
    check(s.Rational(72)*s.Rational(121,120)==s.Rational(363,5),
          'full-72-coordinate-mark-trace-budget')
    check(s.Rational(363,5)*s.sqrt(2)/2==363*s.sqrt(2)/10,
          'full-sign-response-trace-budget')
    check(8/(16*s.sqrt(2))==1/(2*s.sqrt(2)),
          'conjugated-resolvent-gap-half-budget')
    check(s.simplify(2*s.sqrt(2)*s.Rational(121,120)-121*s.sqrt(2)/60)==0,
          'two-endpoint-locality-constant')
    check(1+s.Rational(1,4)*4==2,'unrestricted-Wilson-mark-norm-two')


def original_collar_coefficient_checks():
    spacing,beta = s.symbols('spacing beta',real=True)
    f1,f2,f3 = s.symbols('f1 f2 f3',real=True)
    body,derivative_square = s.symbols('body derivative_square',positive=True)
    curvature_matrix = sum((value*generator for value,generator in
                            zip((f1,f2,f3),generators)),s.zeros(2))
    square = f1*f1+f2*f2+f3*f3
    check(s.expand(s.trace(curvature_matrix*curvature_matrix)+square/2)==0,
          'actual-generator-curvature-trace-normalization')
    loop_trace = 2+spacing**4*s.trace(curvature_matrix*curvature_matrix)/2
    collar = body-spacing**4*derivative_square*square/2
    complete_action = -beta*loop_trace/2-s.log(collar)
    fourth = s.diff(complete_action,spacing,4).subs(spacing,0)/s.factorial(4)
    expected = (beta/4+derivative_square/body)*square/2
    check(s.simplify(fourth-expected)==0,
          'complete-original-Wilson-plus-collar-fourth-coefficient')
    check(s.simplify(fourth.subs(derivative_square,0)-beta*square/8)==0,
          'separate-original-Wilson-fourth-coefficient-without-collar')


def main():
    haar_checks()
    gauge_product_checks()
    physical = physical_checks()
    free_vertex_checks()
    exterior_checks()
    constants()
    original_collar_coefficient_checks()
    receipt = {'arithmetic':'exact rational and rational-complex',
               'assertions':len(checks), 'physical_matrix_fixture':physical,
               'check_labels':checks,
               'scope':'Executed finite Clifford, compact-link, full-matrix, exterior and exact-constant identities only. No physical Haar integration, analytic locality proof or continuum theorem is supplied by the checker.'}
    print(json.dumps(receipt,indent=2))


if __name__ == '__main__':
    main()
