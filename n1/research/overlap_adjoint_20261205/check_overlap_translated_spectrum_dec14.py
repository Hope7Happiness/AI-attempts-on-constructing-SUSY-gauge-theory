"""Finite identities for translated transported rows and terminal counts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

hits = Counter()


def test(key, predicate):
    if not predicate:
        raise ValueError(key)
    hits[key] += 1


def ternary():
    for depth in range(1, 6):
        a = 3**depth
        for l in range(1, a + 1):
            counts = Counter()
            for k in range(a):
                if k + l >= a:
                    counts[0] += 1
                    continue
                d = 1
                while k // d != (k + l) // d:
                    d *= 3
                test("parent", d <= a and k // (d//3) != (k+l) // (d//3))
                counts[d] += 1
            test("outer", counts[0] == l)
            for h in range(1, depth+1):
                d = 3**h
                crossings = a * (F(min(l, d//3), d//3) - F(min(l, d), d))
                test("fraction", counts[d] == crossings <= F(3*a*l, d))
        for k in range(1, 400):
            u = F(k, 400)
            series = sum(min(F(1, d), d*u*u) for d in (3**h for h in range(1,depth+1)))
            test("geometric", series <= 3*u)


# Two-coordinate restrictions of the actual tree. Use noncommuting
# signed permutations in SO(3) with antiperiodic spin on axis zero.
eye = (1,2,3)


def element(M, i):
    return M[i-1] if i > 0 else -M[-i-1]


def compose(M, B):
    return tuple(element(M, i) for i in B)


def inverse(M):
    return tuple(next((i+1 if z > 0 else -i-1)
                      for i,z in enumerate(M) if abs(z)==k) for k in eye)


def norm2(A, B):
    return sum(0 if i==j else 4 if i==-j else 2 for i,j in zip(A, B))


def seam_and_paths():
    n, a = 18, 9
    mats = [(2,-1,3),(1,3,-2),(3,1,2),eye]
    test("noncommuting",compose(*mats[:2]) != compose(*mats[1::-1]))

    def wrap(y):
        return tuple(t % n for t in y)

    def hop(y, i):
        p, q = wrap(y)
        return mats[(p*p+q+p*q+2*i+p*i) % 4]

    def frame(y):
        p, q = wrap(y)
        return mats[(p+q*q+q*p) % 4]

    def row(root, off):
        # Compare F^T at the endpoint times transport out of root
        # with F^T at root. Use the lifted frame for the color error.
        p = list(root)
        U, cost, steps = eye, 0, 0
        for h in (3, 1):
            for i in range(2):
                for _ in range((off[i]//h % 3)*h):
                    t = hop(p,i)
                    old = frame(p)
                    U = compose(inverse(t),U)
                    p[i] += 1
                    cost += norm2(old,compose(t,frame(p)))
                    steps += 1
        v = compose(inverse(frame(p)),U)
        test("telescope",norm2(v,inverse(frame(root))) <= steps*cost)
        test("endpoint",tuple(p)==tuple(i+j for i,j in zip(root,off)))
        sign = (-1)**(p[0]//n - root[0]//n)
        return tuple(sign*i for i in v), v

    for base in product(range(n),repeat=2):
        for off in [(0,1),(1,2),(2,3),(4,5),(6,7),(7,8)]:
            row0, color0 = row(base,off)
            for l in range(1,a-off[0]):
                row1, color1 = row(base,(off[0]+l,off[1]))
                seam = (-1)**(((base[0]+off[0]) % n + l)//n)
                test("seam",norm2(row0,tuple(seam*i for i in row1))==norm2(color0,color1))
                if off[0]//3 == (off[0]+l)//3:
                    z=tuple(t+3*(r//3) for t,r in zip(base,off))
                    o=tuple(t % 3 for t in off)
                    v=row(z,o)[1]
                    w=row(z,(o[0]+l,o[1]))[1]
                    test("prefix",norm2(color0,color1)==norm2(v,w))


def box_and_tail():
    for n in (6,10,18,32):
        w=[(i*i - 2*i + 5) % 13 - 6 for i in range(n)]
        def step(i):
            return (-1)**(i//n) * w[i % n]
        for L in range(1,n+1):
            def box(i):
                return sum(step(i+k) for k in range(L))
            for i in range(n):
                test("box",box(i+1)-box(i)==step(i+L)-step(i))
                test("Jensen",(box(i)-L*step(i))**2 <=
                     L*sum((step(i+k)-step(i))**2 for k in range(L)))
        for k in range(n):
            spectrum = sorted(((i*i+7*k) % n + 1 for i in range(n)),reverse=True)
            for h in range(1,n+1):
                R=F(h,2)
                test("rank",2*sum(spectrum[:h//2])+(h%2)*spectrum[h//2] >=
                     2*R*sum(spectrum)/n)
    for v in range(7):
        for z in range(1,11):
            points = sorted({0,z,min(v,z)})
            integral = sum((h*h-g*g)*int(g<v) for g,h in zip(points,points[1:]))
            test("tail",F(integral,z*z)==min(1,F(v*v,z*z)))
            # Physical mass z/6 is in (0,1]. The integral above also tests z>6.
            if z <= 6:
                q = F(z*z*(36-v*v),36*v*v+z*z*(36-v*v))
                test("missing",1-q <= min(1,F(v*v,z*z)))
                if 2*v*v <= 36:
                    test("presence",q >= F(z*z, z*z+2*v*v))


def marks():
    for u in combinations(range(10),6):
        for i,v in enumerate(u):
            others = [k for k in range(len(u)) if k!=i]
            for h in (0,1,2):
                high = [k for k in others if u[k]>h]
                odds = sum(F(9-u[k],u[k]) for k in high)
                for j in range(1,len(others)+2):
                    if 2*(len(others)-len(high))>j:
                        continue
                    def weight(J):
                        return prod(9-u[k] if k in J else u[k] for k in others)
                    a=b=lhs=rhs=0
                    for J in combinations(others,j):
                        a += weight(J)
                        lhs += weight(J)*sum(k in high for k in J)
                    for J in combinations(others,j-1):
                        b += weight(J)
                        rhs += weight(J)*sum(F(9-u[k],u[k]) for k in high if k not in J)
                    test("deletion",j*a <= 2*lhs == 2*rhs <= 2*odds*b)
                    total = (9-v)*b+v*a
                    if total:
                        q = F((9-v)*b,total)
                        test("conditional",q*(j*(9-v)+2*odds*v) >= j*(9-v))
                        if v in (0,9):
                            test("forced",q==1-v//9)


if __name__ == "__main__":
    ternary()
    seam_and_paths()
    box_and_tail()
    marks()
    print(dict(hits))
    print(sum(hits.values()),"exact checks passed")
