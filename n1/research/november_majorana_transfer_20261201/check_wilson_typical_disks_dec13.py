"""Exact checks of Wilson heat comparison, real displacements and mass disks."""
from fractions import Fraction as F
from itertools import product
from math import comb

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def returning_walks():
    # Traces for one periodic direction with a signed seam, including long wraps.
    for n, seam in product(range(3, 18), (1, -1)):
        current = [1]+[0]*(n-1)
        for size in range(36):
            free = sum(comb(size, j) for j in range(size+1) if (2*j-size) % n == 0)
            signed = sum(comb(size, j)*seam**abs((2*j-size)//n)
                         for j in range(size+1) if (2*j-size) % n == 0)
            check(free >= abs(current[0]))
            check(signed == current[0])
            current = [(current[(i-1) % n]*(seam if i == 0 else 1)
                        + current[(i+1) % n]*(seam if i == n-1 else 1))
                       for i in range(n)]
        for a in range(1, 37):
            x = F(n, a)
            check((1+x)**4 <= 8*(1+x**4))


def mass_comparison():
    for g2, t, i, j in product((F(1, 200), F(1, 2000)), range(1, 16),
                                range(11), range(13)):
        c = F(t, 6400)
        cp = F(6, 1921)
        check(c < cp < F(1, 320))
        kinetic = g2*cp*(1+i)
        mass = g2*F(j-4,4)*c
        lower = kinetic+mass-(cp-c)*g2/2
        factor = (cp-c)/(2*cp)
        check(lower >= factor*kinetic+max(0, mass))
        check(lower >= factor*cp/2*(kinetic+g2+max(0, mass)))


def pressure():
    # A discrete positive curvature measure, with centers and endpoints included.
    for n, k in product(range(1, 36), range(1, 7)):
        x = list(range(-2*k, n+2*k))
        weight = {i: ((13*i+7*k)**2 % 17)+int(i == n//2)*19 for i in x}
        windows = [sum(weight[i] for i in range(j-2*k, j+2*k+1)) for j in range(n)]
        check(sum(windows) <= (4*k+1)*sum(weight.values()))
        level = F(4*(4*k+1)*sum(weight.values()),n)
        check(sum(v > level for v in windows)*4 <= n)
        # Test two-sided convex remainders against the same moving window.
        def p(y):
            return sum(max(0, y-i)*weight[i] for i in x)
        for j in {0, n//2, n-1}:
            slope = sum(weight[i] for i in x if i < j)
            for shift in (-2*k, -k, k, 2*k):
                r = p(j+shift)-p(j)-slope*shift
                check(0 <= r <= 2*k*windows[j])


def budgets():
    for t, a, L in product(range(2, 42), range(1, 8), (1, 2, 4, 10)):
        beta, V, scale = t**3, (t+5)**4, F(1, 4096)
        w, alpha = F(1, beta), F(1, 2**a)
        d2 = scale**2/V*min(F(1, L), alpha*w/(w+F(1, t**2)))
        check(V*d2*L <= scale**2)
        check(V*d2*(w+F(1, t**2)) <= scale**2*alpha*w)
        check(alpha*w/(w+F(1, t**2)) == alpha/(1+t))
    for price in (2, 4):
        for u, y, separation in product(range(7), range(5), (F(1, 4), F(1, 3))):
            burden = (price+1)*F(u, 10**4)+F(y, 10**4)
            if burden < separation/320:
                c = (burden/separation+F(1, 320))/2
                check(0 < c < F(1, 320))
                check(burden-separation*c < 0)


if __name__ == "__main__":
    returning_walks()
    mass_comparison()
    pressure()
    budgets()
    print("Wilson typical disks:", count, "exact assertions")
