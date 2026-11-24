"""Check the mixed determinant response with two actual noncommuting link rotations."""

from sympy import Matrix, diff, eye, resultant, symbols, zeros


def shift(links):
    size = len(links)
    matrix = zeros(3 * size)
    for site, link in enumerate(links):
        neighbor = (site + 1) % size
        matrix[3*site:3*site+3, 3*neighbor:3*neighbor+3] = link
    return matrix


def check():
    size = 6
    rotate_x = Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
    rotate_y = Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    around_x = (rotate_x - rotate_x.T) / 2
    around_y = (rotate_y - rotate_y.T) / 2
    links = [eye(3) for _ in range(size)]
    links[0], links[3] = rotate_x, rotate_y
    first, second = (around_x * rotate_x, around_y * rotate_y)
    assert rotate_x * rotate_y != rotate_y * rotate_x

    transport = shift(links)
    identity = eye(3 * size)
    block = (2 * identity + transport) / 3
    kinetic = (transport - transport.T) / 2 + 2 * block.T * block
    inverse = kinetic.inv()

    def variation(site, link_derivative):
        link_derivatives = [zeros(3) for _ in range(size)]
        link_derivatives[site] = link_derivative
        delta = shift(link_derivatives)
        block_change = delta / 3
        dirac_change = (delta - delta.T) / 2
        return dirac_change + 2 * (block_change.T * block + block.T * block_change), dirac_change

    v_s, dirac_s = variation(0, first)
    v_t, dirac_t = variation(3, second)
    assert v_s * v_t == zeros(3 * size)
    mixed = -(inverse * v_t * inverse * v_s).trace() / 2
    assert mixed != 0 and mixed != -(inverse * dirac_t * inverse * dirac_s).trace() / 2

    # Independent computation from the total holonomy. The N-th powers of
    # eigenvalues of the unitary shift are eigenvalues of the 3x3 loop matrix.
    w, tau = symbols("w tau")
    characteristic = (w**size - 1) * (w**(2*size) + (1-tau)*w**size + 1)
    assert transport.charpoly(w).as_expr() == characteristic.subs(tau, 0).expand()
    # 18 L = 20 I + 17 T - T^(-1); the known determinant of T is removed.
    assert 18 * kinetic == 20 * identity + 17 * transport - transport.T
    determinant = resultant(characteristic, 17*w**2 + 20*w - 1, w) / transport.det()
    assert determinant.subs(tau, 0) == (18 * kinetic).det()
    # tau = tr(R_x R_y); at the two right-angle rotations its derivatives follow
    # directly from the two noncommuting generators in the physical links.
    derivatives = ((first * rotate_y).trace(), (rotate_x * second).trace(), (first * second).trace())
    assert derivatives == (-1, -1, 1)
    log_derivative = diff(determinant, tau) / determinant
    independent = (diff(log_derivative, tau) + log_derivative).subs(tau, 0) / 2
    assert independent == mixed
    return mixed


if __name__ == "__main__":
    print("Two noncommuting gauge link variations, including both covariant averages.")
    print("Mixed half-log determinant from the 18x18 inverse and total holonomy:", check())
