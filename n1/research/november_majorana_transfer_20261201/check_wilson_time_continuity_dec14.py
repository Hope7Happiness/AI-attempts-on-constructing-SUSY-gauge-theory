"""Exact finite checks for normalized time translations, #270.

OpenAI Codex GPT-6 /root under Li Botao.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def gaps():
    for n in range(34, 131):
        for h in range(1, n // 32 + 1):
            for d in range(16*h + 1, n//2 + 1):
                level = ((d-1)//(16*h)).bit_length()-1
                r = (16*h) << level
                check("layer", r < d <= 2*r and 16*h*2**level == r)
                for g in {d, n-d}:
                    # Units are sixteenths of one transfer step.
                    for sign in (-1, 1):
                        lo = 16*g + sign*16*h-d
                        hi = 16*g + sign*16*h+d
                        check("disk", 12*g < lo <= hi < 20*g)
                        check("half", lo >= 64 and lo-16 >= 32)
    for n in range(3, 16):
        def dist(x):
            return min(x % n, -x % n)
        for t, u, h in product(range(n), range(n), range(-n, n+1)):
            a, b = dist(t-u), dist(t+h-u)
            check("cyclic", abs(a-b) <= abs(h))
            if a <= 16*abs(h):
                check("near", b <= 17*abs(h))


def grids():
    # Diagonally invariant magnitudes with signed seam and two readouts.
    for n in range(2, 8):
        for k in (2, 4):
            arr = {}
            for t in product(range(n), repeat=k):
                d = tuple((v-t[0]) % n for v in t)
                sign = (-1)**sum(v < t[0] for v in t)
                val = sum((i+1)*x**2 for i,x in enumerate(d))
                arr[t] = (sign*(val-5), sign*(9-val//2))

            for j in range(k):
                total = sum(max(a*a,b*b) for a,b in arr.values())
                cols = {}
                for t, val in arr.items():
                    label = t[:j]+t[j+1:]
                    cols.setdefault(label, []).append(val)
                shifts = {}
                for step in range(-n,n+1):
                    inside = edge = 0
                    for row in cols.values():
                        for i in range(min(0,-step), max(n,n-step)):
                            u = row[i] if 0 <= i < n else (0,0)
                            v = row[i+step] if 0 <= i+step < n else (0,0)
                            q = max((u[0]-v[0])**2, (u[1]-v[1])**2)
                            if 0 <= i < n and 0 <= i+step < n:
                                inside += q
                            else:
                                edge += q
                    check("strip", edge*n == 2*abs(step)*total)
                    shifts[step] = inside + edge
                    check("total", shifts[step] <= 4*total)
                for step in range(-n, n):
                    p, q = (1 if step % 2 else 2), 3
                    delta = step*q+p
                    fine = 0
                    for row in cols.values():
                        for i in range(min(0,-delta), max(q*n,q*n-delta)):
                            u = row[i//q] if 0 <= i < q*n else (0,0)
                            v = row[(i+delta)//q] if 0 <= i+delta < q*n else (0,0)
                            fine += max((u[0]-v[0])**2,(u[1]-v[1])**2)
                    check("subcell", fine == (q-p)*shifts[step]+p*shifts[step+1])
                    check("jump", fine*n >= 2*abs(delta)*total)


def layers():
    for m in range(1, 16):
        for q in range(1, 11):
            ratio = F(1, 2)**q
            # A block of q dyadic layers gains an extra half at theta=1/(2q).
            check("blocks", sum((ratio/2)**i for i in range(m)) <= 1/(1-ratio))
    for q in range(2, 18):
        for p in range(1, q):
            for n in range(32):
                # Square the two nonnegative sides twice, theta = 1/4.
                a = q*(q*n+p)-(q-p)**2*n-p*p*(n+1)
                check("concavity", a >= 0 and a*a >= 4*n*(n+1)*p*p*(q-p)**2)


if __name__ == "__main__":
    gaps()
    grids()
    layers()
    print(dict(counts))
    print("total", sum(counts.values()))
