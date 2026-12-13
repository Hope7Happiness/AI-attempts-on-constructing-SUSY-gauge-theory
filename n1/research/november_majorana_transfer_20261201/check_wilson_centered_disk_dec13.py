"""Rational bounds for centered Wilson disks and all ordered mass derivatives."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def parameters():
    for i in range(129):
        e = F(i, 1024)
        check(0 <= e <= F(1, 8))
        check(1/((1-e)*(1-2*e)) <= 2)
        check(16/((1-e)*(1-2*e)*13) < 4)
        check(F(60, 2048)/(1-e) < F(1, 8))
        check(F(8, 7)/(1-e)*(1/(1-2*e)+F(1, 8)) < 4)
        check(1+e/(1-e) <= 1/(1-e))
    for n, den in product(range(6, 605, 6), (3, 8, 29, 101)):
        d = F(den, 5)
        step = 1/(32*n*d)
        check(2*n*d*step == F(1, 16))
        check(2*d*step <= 1)
        check(F(1, 16)/(1-F(1, 16)) == F(1, 15))
        for j in range(1, 10):
            r = F(1, j*n*d)
            check(2*d*r <= 1)
            check(2*n*d*d*r*r <= 1)
            check(F(1, 2048)**2 <= F(1, 2048))
    for u in range(2, 20):
        beta, V = u**3, 2**(u**3)
        kappa, gap = F(1, 5000), F(1, 640)
        D = beta/(4*gap)
        d = kappa*u**2/V
        check(32*(6*V)*D*d == 48*kappa*u**5/gap)
        r = 2048*d
        check(2*6*V*D**2*r**2 == F(3*2048**2, 4)*kappa**2*u**10/(V*gap**2))


def recurrence():
    # Signed scalar denominator. Check exact mass derivatives against both
    # the convolution rule and formal cancellation of a common exponential.
    def series(coeff, length):
        return [sum(c*comb(j, k)*F(2, 7)**(j-k)
                    for j, c in enumerate(coeff) if j >= k)
                for k in range(length)]

    def convolve(x, y):
        return [sum(x[j]*y[k-j] for j in range(k+1)) for k in range(len(x))]

    def divide(x, y):
        out = []
        for k, v in enumerate(x):
            out.append((v-sum(y[j]*out[k-j] for j in range(1, k+1)))/y[0])
        return out

    for n, h in product(range(1, 13), range(6)):
        x = series([(-1)**i*(h+i+1) for i in range(max(0, n-h)+1)], 15)
        y = series([3]+[(-1)**i for i in range(1, n+1)], 15)
        check(y[0] > 0)
        f = divide(x, y)
        for k in range(15):
            check(factorial(k)*x[k] == sum(comb(k,j)*factorial(j)*y[j]*
                                           factorial(k-j)*f[k-j] for j in range(k+1)))
        for gamma in (F(1, 2), F(-7, 13), F(901)):
            e = [(-gamma)**j/factorial(j) for j in range(15)]
            check(divide(convolve(x, e), convolve(y, e)) == f)
    for j, p in product(range(11), range(-20, 21)):
        # Purely scalar triangle majorant at Taylor degree j.
        if j:
            check(F(abs(p), 2048)**j <= F(abs(p)**j, 2048))
        else:
            check(F(abs(p), 2048)**j == 1)


if __name__ == "__main__":
    parameters()
    recurrence()
    print("Wilson centered disk:", count, "exact assertions")
