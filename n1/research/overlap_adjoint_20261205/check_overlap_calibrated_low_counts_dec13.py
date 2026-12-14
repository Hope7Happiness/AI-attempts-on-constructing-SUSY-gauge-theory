"""Exact conditional count arrays, calibrated mixtures and trace budgets."""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import prod, comb

counts = Counter()


def ck(key, ok):
    if not ok:
        raise ArithmeticError(key)
    counts[key] += 1


def conv(p, q):
    v = [F(0)]*(len(p)+len(q)-1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            v[i+j] += x*y
    return v


def array(values):
    out = [F(1)]
    for v in values:
        out = conv(out, [v, 1-v])
    return out


def read(p, x):
    return sum(t*x**(2*i) for i, t in enumerate(p))


def form(v, a, R):
    return sum(F(comb(a, j+k), comb(R, j+k))*x*y
               for j, x in enumerate(v) for k, y in enumerate(v))


def sample(values, m, x, keep):
    R = 2*len(keep)
    indices = range(len(values))
    low = [i for i in indices if values[i] <= F(1, 4)]
    high = [i for i in indices if i not in low]
    ci = array(values)
    p = read(ci, m)
    marks = [m*m*(1-v)/(v+m*m*(1-v)) for v in values]
    d = array([1-marks[i] for i in low])
    d += [F(0)]*(len(values)+1-len(d))
    f = prod((1-marks[i] for i in high), start=F(1))
    ck('odds', all(marks[i] == 1 for i in low if values[i] == 0))
    ck('product', f*prod(1+m*m*(1-values[i])/values[i] for i in high) == 1)
    ck('high bound', 1-f <= sum(marks[i] for i in high) <= 4*m*m*len(high))
    joint = Counter()
    for j in range(len(values)+1):
        for T in combinations(indices, j):
            z = prod(y if i in T else 1-y for i, y in enumerate(marks))
            joint[len(set(T).intersection(low)), j] += z
    for j in indices:
        ck('low', d[j] == sum(joint[j, k] for k in range(len(values)+1)))
        ck('zero high', joint[j, j] == d[j]*f)
    full = array([values[i] for i in low])
    full = [z*prod(values[i] for i in high) for z in full]
    select = [i for i in low if i in keep]
    rem = prod(values[i] for i in indices if i not in select)
    terminal = [rem*z for z in array([values[i] for i in select])]
    terminal.extend([F(0)]*(R//2+1-len(terminal)))
    full.extend([F(0)]*(len(values)+1-len(full)))
    z = []
    u = []
    for j, t in enumerate(terminal):
        ck('ordered', 0 <= t <= full[j] <= ci[j])
        ck('field', m**(2*j)*full[j] == p*f*d[j])
        y = 1 if j == 0 else (t/full[j] if full[j] else 0)
        z.append(y*d[j]*(x/m)**(2*j))
        u.append(x**(2*j)*t)
        ck('accepted', u[-1] == p*f*z[-1])
    prev = 0
    for a in range(R+1):
        val = form(z, a, R)
        ck('triangular', val*p*p*f*f == form(u, a, R))
        ck('monotone', prev <= val <= sum(z[:a+1])**2)
        ck('rare', val*(p*f)**2 <= 5**(4*a)*read(ci, F(1, 5))**2)
        prev = val
    ck('top', prev == sum(z)**2)
    return sum(marks), p, d[0], f, sum(z), sum(u)


for m, n, seed in product((F(1, 128), F(1, 4096)), range(3, 8), range(5)):
    values = [F(1+(seed*3+j*7) % 17, 17) for j in range(n)]
    forced = [F(0)]+values[1:]
    if seed == 1 and n > 4:
        forced[2] = F(0)
    for k in (1, n//2+1, n):
        keep = list(range(k))
        if seed == 2:
            keep = list(range(n-k, n))
        x = F(1, 8)
        mu = [sample(v, m, x, keep) for v in (values, forced)]
        (A, B) = [s[0] for s in mu]
        weights = [(B-F(1, 2))/(B-A), (F(1, 2)-A)/(B-A)]
        ck('calibration', 0 < min(weights) and sum(weights) == 1)
        ck('mean', sum(t*w[0] for t, w in zip(weights, mu, strict=True)) == F(1, 2))
        base = top = den = num = 0
        for w, (_, p, d0, f, z, obs) in zip(weights, mu, strict=True):
            base += w*f*d0
            top += w*obs/p
            den += w*d0
            num += w*z
        ck('vacuum', F(1, 2) <= base <= den <= 1)
        lower = 1-4*m*m*n
        ck('relative', lower*num/den <= top/base <= num/(den*lower))

# Positive contractions diagonal in a prescribed frame. Use a single maximum
# traced rank when summing multiple conditional low outcomes.
for n, k, seed in product((12, 24, 48), range(1, 4), range(20)):
    vals = [F((seed*i+i*i+17) % 31, 31) for i in range(n)]
    top = sorted(vals, reverse=True)
    d = [F((seed+j*5) % 9+1, 9*k) for j in range(k)]
    total = 0
    for j in range(1, k+1):
        value = sum(vals[(i+seed) % n] for i in range(4*j))/F(4*j)
        total += j*value*d[j-1]
        ck('trace', j*value <= sum(top[:4*j])/4)
    ck('common', total <= sum(d)*sum(top[:4*k])/4)

print('Overlap calibrated low counts:', sum(counts.values()), 'exact checks passed')
