"""Exact checks for local charge, chiral-projector interpolation and box dimensions."""

from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path

from sympy import Matrix, Rational, Symbol, cos, diag, eye, integrate, kronecker_product, pi, simplify, zeros


def check_fundamental_charge():
    # A = T_3(sin(2 pi x1) dx2 + sin(2 pi x3) dx4) on the unit torus.
    x = Symbol('x', real=True)
    component = 2*pi*cos(2*pi*x)
    side = Rational(1, 4)
    flux = integrate(component, (x, 0, side))
    plane_norm = side**3*integrate(component**2, (x, 0, side))
    cross = side**2*flux**2
    hodge_norms = (plane_norm + cross, plane_norm - cross)
    assert hodge_norms == (pi**2/128 + Rational(1, 16), pi**2/128 - Rational(1, 16))
    # tr(T_3^2) = -1/2 and the two two-forms commute in the wedge product.
    charge = cross/(8*pi**2)
    assert charge == 1/(128*pi**2)
    assert simplify((hodge_norms[0] - hodge_norms[1])/(16*pi**2) - charge) == 0
    assert integrate(component, (x, 0, 1)) == 0


def check_sampler_interpolation():
    # An exact kernel in each chirality, with distinct left and right vectors.
    block = Matrix([[2, 1, 0], [0, 0, 0], [1, 3, 0]])
    fine = zeros(3).row_join(block).col_join((-block.T).row_join(zeros(3)))
    original = Matrix([[1, 0, 0], [0, Rational(3, 5), Rational(4, 5)]])
    assert fine.nullspace() and block.nullspace() != block.T.nullspace()
    gamma5 = diag(eye(5), -eye(5))
    positive = (eye(10) + gamma5)/2
    # The second original site and the second comparison site are inside the box.
    inside_one = diag(0, 1, 0, 1, 0)
    inside = diag(inside_one, inside_one)
    local_traces = []
    derivatives = []
    for cosine, sine in ((1, 0), (Rational(3, 5), Rational(4, 5)), (0, 1)):
        row = (cosine*original).col_join(sine*eye(3))
        derivative_row = (-sine*original).col_join(cosine*eye(3))
        sample = diag(row, row)
        tangent = diag(derivative_row, derivative_row)
        lifted = fine + 2*sample.T*sample
        inverse = lifted.inv()
        site = 2*eye(10) - 4*sample*inverse*sample.T
        projector = (eye(10) - gamma5*(eye(10) - site))/2
        assert projector.T == projector**2 == projector
        assert site*projector == positive*site and site.rank() == 8
        assert projector.trace() == positive.trace()

        derivative_inverse = -inverse*2*(tangent.T*sample + sample.T*tangent)*inverse
        derivative_site = -4*(tangent*inverse*sample.T + sample*derivative_inverse*sample.T
                              + sample*inverse*tangent.T)
        derivative = gamma5*derivative_site/2
        generator = derivative*projector - projector*derivative
        assert derivative == generator*projector - projector*generator
        boundary = projector*inside - inside*projector
        assert (inside*derivative).trace() == (boundary*generator).trace()
        local_traces.append((inside*(projector-positive)).trace())
        derivatives.append((inside*derivative).trace())

        unused_one = [i for i in range(5) if row[i, :] == zeros(1, 3)]
        for i in unused_one + [i+5 for i in unused_one]:
            assert site[:, i] == 2*eye(10)[:, i]
            assert projector[:, i] == positive[:, i]

    assert local_traces[0] != local_traces[-1] and derivatives[1] != 0
    return local_traces, derivatives[1]


def check_box_geometry():
    for side in (5, 6, 9):
        vertices = set(product(range(side), repeat=4))
        edges = set()
        tree = set()
        for v in vertices:
            for axis in range(4):
                if v[axis]:
                    previous = list(v)
                    previous[axis] -= 1
                    edges.add((tuple(previous), v))
            nonzero = [axis for axis in range(4) if v[axis]]
            if nonzero:
                previous = list(v)
                previous[nonzero[-1]] -= 1
                tree.add((tuple(previous), v))
        assert tree <= edges and len(tree) == side**4 - 1
        assert len(edges - tree) == 3*side**4 - 4*side**3 + 1
        for belt in range(1, side//2 + 1):
            tiles = [v for v in vertices if min(min(i, side-1-i) for i in v) < belt]
            assert len(tiles) == side**4 - (side-2*belt)**4 <= 8*side**3*belt
    side = Symbol('m')
    real_coordinates = 3*(4*(side-1)*side**3 - side**4 + 1)
    assert real_coordinates.expand().coeff(side, 4) == 9


def check_chiral_cone():
    # A rectangular Weyl matrix has index one and kernels of dimensions two and one.
    weyl = Matrix([[1, 2, 0, 1], [0, 1, -1, 2], [1, 3, -1, 3]])
    assert weyl.rank() == 2
    fine = zeros(4).row_join(-weyl.T).col_join(weyl.row_join(zeros(3)))
    sampler = diag(eye(4).extract((0, 1, 3), range(4)), eye(3))
    inverse = (fine + 2*sampler.T*sampler).inv()
    site = 2*eye(6) - 4*sampler*inverse*sampler.T
    gamma5 = diag(-eye(3), eye(3))
    projector = (eye(6) - gamma5*(eye(6) - site))/2
    assert projector.rank() - 3 == 1 and site.rank() == 3
    source_map = projector*sampler[:, :4]
    target_map = (2*sampler*inverse)[3:, 4:]
    restricted_adjoint = site.T[:, 3:]
    assert restricted_adjoint.T*source_map == target_map*weyl

    cone = weyl.row_join(target_map.T).col_join(source_map.row_join(-restricted_adjoint))
    square = cone.T*cone
    assert square == diag(weyl.T*weyl + source_map.T*source_map,
                          target_map*target_map.T + restricted_adjoint.T*restricted_adjoint)
    assert square.det() > 0 and cone*square.inv()*cone.T == diag(eye(3), projector)
    doubled = zeros(7).row_join(cone.T).col_join(cone.row_join(zeros(9)))
    active = diag(eye(7), eye(3), projector)
    green = (doubled + eye(16) - active).inv() - (eye(16) - active)
    assert doubled*green == green*doubled == active

    # Replace the unit-time continuum heat multiplier by the rational resolvent:
    # both obey S0 P = I_cont - H, which is all the trace algebra requires.
    baseline = zeros(16)
    baseline[7:10, 0:4] = weyl
    baseline[0:4, 7:10] = weyl.T
    continuum = diag(eye(4), zeros(3), eye(3), zeros(6))
    heat = continuum*(eye(16) + baseline**2).inv()
    short_inverse = baseline*heat
    error = active - doubled*short_inverse
    smooth = green - short_inverse
    assert smooth == error.T*green*error + short_inverse*error
    test = diag(1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0)
    grading = diag(eye(7), -eye(9))
    local = (grading*test*(active-continuum+heat)).trace()
    boundary = (grading*(test*doubled-doubled*test)*smooth).trace()/2
    assert local == boundary and local != 0
    return square.det(), local


def check_axial_ward():
    majorana = run_path(str(Path(__file__).with_name('supercurrent_link_variation.py')))
    pfaffian, variation = majorana['pfaffian'], majorana['pfaffian_variation']
    chirality = diag(-1, -1, 1, 1)
    charge = kronecker_product(chirality, Matrix([[0, 1], [-1, 0]]))
    gamma5 = kronecker_product(chirality, eye(2))
    profile = kronecker_product(diag(1, 0, 1, 0), eye(2))
    sources = eye(8)[:, [0, 1, 6, 7]]
    for parameter, expected in ((0, -Rational(16, 9)), (3, -Rational(100, 81))):
        weyl = Matrix([[1, 2], [0, parameter]])
        fine = kronecker_product(zeros(2).row_join(-weyl.T).col_join(weyl.row_join(zeros(2))), eye(2))
        site = 2*eye(8) - 4*(fine + 2*eye(8)).inv()
        generator = -gamma5*(eye(8) - site/2)
        row_generator = charge.inv()*generator.T*charge
        assert row_generator*site + site*generator == zeros(8)
        tangent = profile*generator
        commutators = row_generator*(profile*site-site*profile) + site*(profile*generator-generator*profile)
        # The exponential contains minus the Majorana action.
        kinetic = -charge*site
        change = tangent.T*kinetic + kinetic*tangent
        assert change == -charge*commutators and change != zeros(8)
        augmented = kinetic.row_join(sources).col_join((-sources.T).row_join(zeros(4)))
        varied_sources = tangent.T*sources
        insertion = zeros(8).row_join(varied_sources).col_join((-varied_sources.T).row_join(zeros(4)))
        assert (pfaffian(kinetic) == 0) == (parameter == 0)
        assert pfaffian(augmented) == expected and tangent.trace() != 0
        assert variation(augmented, insertion) + variation(augmented, diag(change, zeros(4))) == tangent.trace()*expected


def check_open_rectangle():
    group = run_path(str(Path(__file__).with_name('sector_normalization.py')))
    multiply, inverse, identity = group['multiply'], group['inverse'], group['IDENTITY']
    rng = Random(819)
    elements = group['check_group']()
    shape = (3, 2, 4, 2)
    vertices = list(product(*(range(length) for length in shape)))
    free_links, plaquettes = {}, {}
    for site in vertices:
        for axis, length in enumerate(shape):
            if site[axis] + 1 == length:
                continue
            # Positive edge in the open axial tree when all higher coordinates vanish.
            if not any(site[axis+1:]):
                continue
            free_links[site, axis] = rng.choice(elements)
    for (site, axis), value in free_links.items():
        vertical = max(j for j in range(axis+1, len(shape)) if site[j])
        below = list(site)
        below[vertical] -= 1
        lower = free_links.get((tuple(below), axis), identity)
        plaquettes[site, axis] = multiply(lower, inverse(value))
    restored = {}
    for site, axis in sorted(free_links, key=lambda edge: sum(edge[0])):
        vertical = max(j for j in range(axis+1, len(shape)) if site[j])
        below = list(site)
        below[vertical] -= 1
        lower = restored.get((tuple(below), axis), identity)
        restored[site, axis] = multiply(inverse(plaquettes[site, axis]), lower)
    assert restored == free_links
    edges = sum(1 for site in vertices for axis, length in enumerate(shape) if site[axis]+1 < length)
    assert len(plaquettes) == edges - len(vertices) + 1


def check_cut_identity():
    # Real demands and capacities on the two positively oriented axis bonds of a torus.
    shape = (3, 3)
    sites = list(product(range(shape[0]), range(shape[1])))
    edges, supply = [], dict.fromkeys(sites, 0)
    for index, site in enumerate(sites):
        for axis in range(2):
            target = list(site)
            target[axis] = (target[axis]+1) % shape[axis]
            target = tuple(target)
            current = (2*index + axis) % 5 - 2
            edges.append((site, target, current))
            supply[site] += current
            supply[target] -= current
    assert sum(supply.values()) == 0 and any(supply.values())
    for mask in range(1 << len(sites)):
        chosen = {site for i, site in enumerate(sites) if mask & (1 << i)}
        crossing = [(start, end, j) for start, end, j in edges if (start in chosen) != (end in chosen)]
        flux = sum(j if start in chosen else -j for start, end, j in crossing)
        assert flux == sum(supply[site] for site in chosen)
        assert abs(flux) <= 2*len(crossing)


if __name__ == '__main__':
    check_fundamental_charge()
    local_traces, derivative = check_sampler_interpolation()
    check_box_geometry()
    cone_determinant, current = check_chiral_cone()
    check_axial_ward()
    check_open_rectangle()
    check_cut_identity()
    print('Fundamental charge 1/(128*pi^2) on a quarter cube, zero on the full torus.')
    print('Local stabilized projector traces:', local_traces, 'with angular derivative', derivative)
    print('Belt counts, internal tree cycles and the nine real coordinates per bulk site checked.')
    print('Index-one cone squared determinant', cone_determinant, 'and exact graded current', current)
    print('Local Majorana Ward identity with four-source Pfaffians -16/9 at the kernel and -100/81 off it.')
    print('Open noncommuting plaquette coordinates inverted; all 512 cuts have the signed boundary flux.')
