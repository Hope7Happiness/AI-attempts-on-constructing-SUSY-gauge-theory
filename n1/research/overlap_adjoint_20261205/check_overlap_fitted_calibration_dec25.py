"""Finite checks of fitted calibration (1) and (3)-(7), issue 305.

OpenAI Codex GPT-6 /root under Li Botao, 25 December 2026 UTC.
The exact model functions exercise the certificate logic, not a gauge integral.
"""
from fractions import Fraction as Q
from itertools import product


def require(condition):
    if not condition:
        raise AssertionError("failed calibration inequality")


def mark(components, error, derivative, width):
    threshold = 2 * error + derivative * width / 2
    return any(max(abs(x), abs(y)) <= threshold for x, y in components)


def exact_floor(a, b, z):
    return max(a-z, z-b, 0)


def cells(k, shift, multiple):
    """On [0,2] use 1, x, i(x-1), and (x-3/2) or its square.

    Every midpoint component has a known perturbation <= 2^(-k).
    The fourth function has derivative at most 3. Check the floor
    separately by minimizing each true modulus on the *closed* cell.
    """
    count = 2**k
    error = Q(1, count)
    width = 2 * error
    bad = []
    for i in range(count):
        a, b = width*i, width*(i+1)
        x = (a+b)/2
        real, imag = shift * error, (-1)**i * error
        values = ((1+real, imag), (x-real, -imag), (real, x-1+imag),
                  ((x-Q(3, 2))**multiple+real, -imag))
        if mark(values, error, 3, width):
            bad.append((a, b))
        else:
            require(min(1, a, exact_floor(a,b,1),
                        exact_floor(a,b,Q(3,2))**multiple) > error)
    return bad


def exclusion():
    # Pull back by both extreme slopes in (1), with overlapping
    # preimages between different entries allowed.
    total = Q(0)
    sizes = []
    for r, case in enumerate(((1,2), (-1,1), (0,1), (1,1)), 1):
        j = 1
        budget = Q(1, 2**(r+j))
        for k in range(2, 17):
            bad = cells(k, *case)
            volume = Q(2*len(bad), 2**k)
            if volume <= Q(398,399)*budget:
                break
        else:
            raise AssertionError("mesh budget exhausted in finite example")
        pre = []
        for slope in (Q(398,399), Q(400,399)):
            offset = Q(1,2)
            length = Q(0)
            for a,b in bad:
                l = max(0, (a-offset)/slope)
                u = min(1, (b-offset)/slope)
                length += max(0, u-l)
            require(length <= Q(399,398)*volume <= budget)
            pre.append(length)
        total += max(pre)
        sizes.append((r,k,len(bad)))
    require(total <= sum(Q(1, 2**(r+1)) for r in range(1,5)) < Q(1,2))
    # Equality at the threshold must be marked.
    for a in range(1, 17):
        err = Q(1, 2**a)
        require(mark([(5*err, -5*err)], err, 3, 2*err))
        require(not mark([(5*err, -6*err)], err, 3, 2*err))
    print("PASS closed cells and pullback (entry, depth, marked)", sizes)


def radii():
    count = 0
    for N, eta, M, R, n0, L in product(
            (1,2,3,7,64), (Q(1,4), Q(1,32), Q(1,2**93)),
            (1,3,2**96,2**4096), (Q(1,7),1), (96,288), (3, 3**11)):
        pspace = Q(1, n0 * L**N)
        floor = Q(1,2**N) * eta / M
        require((L**(3*N) * Q(1, 2*L**3)**N) == Q(1,2**N))
        rm = min(Q(1,4), eta**2/(8*M))
        require(4*M*rm <= eta**2/2 <= eta/2)
        # The beta loss is imposed on top of the mass loss.
        for E in (Q(0), Q(16,4800), Q((n0*L**N)**4,4800)):
            db = eta**2/(8*(1+E)*M)
            require(4*M*rm+2*E*M*db <= 3*eta**2/4)
        r1 = min(R*Q(1,2), R*eta**2/(4*M))
        r2 = min(r1/2, Q(1,2**N)*pspace*eta**3*r1**2/(8*M**2))
        require(0 < 2*r2 <= r1 and 2*r1 <= R)
        # Exact geometric sums of the Cauchy majorants.
        loss = M*r1/(R-r1)
        require(loss <= eta**2/2)
        hmax = 2*M/(pspace*eta**2)
        tail_over_u = hmax*r2/(r1*(r1-r2))
        require(tail_over_u <= floor/2)
        require((floor-tail_over_u)/3 >= floor/6)
        require(floor+tail_over_u <= 3*floor/2)
        count += 1
    print("PASS mass and refit radius tests", count)


if __name__ == "__main__":
    exclusion()
    radii()
