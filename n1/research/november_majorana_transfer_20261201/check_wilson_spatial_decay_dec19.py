"""Exact tests for wilson_spatial_decay_dec19.md on short lifted paths."""
from fractions import Fraction as Q
from itertools import product

checks = 0


def check(truth):
    global checks
    if not truth:
        raise AssertionError(checks)
    checks += 1


def records():
    extent = 3
    for period in (7, 8, 11):
        for word in product((-extent, -1, 0, 1, extent), repeat=6):
            endpoint = sum(word)
            if endpoint < 0:
                continue
            distance = (period if endpoint >= period
                        else min(endpoint, period-endpoint))
            value = highest = 0
            charged = [set() for _ in range(period)]
            for hop in word:
                old = value
                value += hop
                new = min(distance, max(highest, value))
                check(0 <= new-highest <= abs(hop))
                if new > highest:
                    check(old <= highest < new <= value)
                    charged[old % period].update(range(highest, new))
                highest = new
            check(highest == distance)
            check(len(set.union(*charged)) == distance)
            check(sum(map(len, charged)) == distance)
            for first in range(period):
                size = 2
                start_charges = set.union(*(
                    charged[x % period] for x in range(first, first+size)))
                lifted_region = {(first+x) % period for x in range(size+extent)}
                check(start_charges <= lifted_region)
                check(len(start_charges) <= size+extent)


def tilt():
    # Rational exp(omega) with cosh and sinh evaluated by reciprocals.
    for den in (21, 37, 500):
        sigma = Q(1, den)
        for i in range(1, 150):
            s = sigma*Q(i, 300)
            x = (1-2*sigma)*s
            # 1/(1-x) is an upper bound on exp(x) for this x.
            upper = 1/(1-x)
            cosh = (upper+1/upper)/2
            sinh = (upper-1/upper)/2
            check((1-sigma)*s > cosh-1)
            check(((1-sigma)*s-cosh+1)**2-sinh**2 >= sigma*s*s)
        check(sigma*(300/sigma) == 300)


def scales():
    check(1+Q(1, 2)-Q(8, 5) == -Q(1, 10))
    # beta=2^(10*k) tests a common loose radius for both kinds of row.
    for k in range(72, 128):
        beta = 2**(10*k)
        ell_upper = 1+10*k
        side = 32*2**(5*k)
        index = 10**6*beta*ell_upper+1
        required = 20*(2*index+1)*side+20*(index+side)
        check(required < 2**(16*k) < beta**2)
    check(Q(8, 5)-Q(9, 10) == Q(7, 10) < Q(3, 4) < 1)
    check(4*Q(8, 5) < 8)
    check(8-100 < -90)
    check(8+2 < 11)
    check(8-20 < 0)
    check(5*2 < 20)


if __name__ == "__main__":
    records()
    tilt()
    scales()
    print(f"Wilson spatial decay: {checks} exact checks passed.")
