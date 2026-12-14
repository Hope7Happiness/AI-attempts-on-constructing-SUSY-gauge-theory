"""Exact Fock calculations for #270, OpenAI Codex GPT-6 /root under Li Botao."""
from itertools import product, combinations
from sympy import Matrix, SparseMatrix, I, eye, zeros, diag, conjugate


def check(ok):
    if not ok:
        raise AssertionError
    global count
    count += 1


def car(n):
    ans = []
    for j in range(n):
        bit = 1 << j
        entries = {(s-bit,s): (-1)**((s % bit).bit_count())
                   for s in range(1 << n) if s & bit}
        ans.append(SparseMatrix(1 << n, 1 << n, entries))
    return ans


def linear(a, row):
    return sum((x*y for x,y in zip(a,row)),zeros(*a[0].shape))


def apply(mat, v):
    out = {}
    for (i,j),x in mat.items():
        if j in v:
            out[i] = out.get(i,0) + x*v[j]
    return {i:x for i,x in out.items() if x}


def action(seq, ls, state):
    v = {state:1}
    for j in reversed(seq):
        v = apply(ls[j], v)
    return v


def compression():
    # Two physical modes, two auxiliary modes, non-diagonal real frame.
    b = Matrix([[3,1],[1,2]])
    c = car(2)
    a = [linear(c,row) for row in b.tolist()]
    coeffs = car(4)
    e = [linear(coeffs[:2],row) for row in b.tolist()]
    d = [linear(coeffs[2:],row) for row in b.tolist()]
    lift = [x+y.H for x,y in zip(e,d)] + [x.H-y for x,y in zip(e,d)]
    for x,y in product(lift, repeat=2):
        check(x*y+y*x == zeros(16))
    plain = [m.todok() for m in a+[x.H for x in a]]
    bigger = [m.todok() for m in lift]
    for size in range(7):
        for seq in product(range(4), repeat=size):
            inv = sum(x>=2 and y<2 for x,y in combinations(seq,2))
            ordered = sorted(seq,key=lambda t:t>=2)
            for s in range(4):
                v = action(seq,bigger,s)
                p = {i:x for i,x in v.items() if i<4}
                expected = action(ordered,plain,s)
                check(p == {i:(-1)**inv*x for i,x in expected.items()})
    # Physical pair exponential and exterior power. The scalar det factor
    # cancels in the displayed relative matrices.
    pair = eye(4) + (2+I)*c[0]*c[1]
    frame = pair*diag(1,b,b.det())
    density = frame*frame.H
    for i in range(2):
        check((frame.inv()*c[i]*frame).expand()==a[i])
        check((frame.inv()*density*c[i].H*frame.H.inv()).expand()==a[i].H)
        for j in range(2):
            word = frame.inv()*c[i]*density*c[j].H*frame.H.inv()
            check(word.expand()==a[i]*a[j].H)


def magnetic():
    eps = Matrix([[0,1],[-1,0]])
    pauli = (Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),diag(1,-1))
    planes = [x*y for x,y in combinations(pauli,2)]
    for i,x in enumerate(planes):
        check(x*eps == eps*conjugate(x))
        for j,y in enumerate(planes):
            check((x.H*y).trace() == 2*int(i==j))
    c = car(4)
    for q in range(1,5):
        b = Matrix([[q+2,-1],[-1,q]])
        a = [[linear(c[s::2],row) for s in range(2)] for row in b.tolist()]
        for r in range(-2,3):
            h = [Matrix([r+i,2*r-i*q]) for i in range(3)]
            expected = 2*sum((v.T*b*b.T*v)[0] for v in h)*eye(16)
            def row(s,upper):
                value = zeros(16)
                for plane,v in zip(planes,h):
                    mat = plane*eps if upper else plane
                    for pos,spin in product(range(2),repeat=2):
                        field = a[pos][spin]
                        value += v[pos]*mat[s,spin]*(field.H if upper else field)
                return value
            full = [row(s,u) for u,s in product((True,False),range(2))]
            for side in (0,1):
                test = sum((z.H*z if side==0 else z*z.H for z in full),zeros(16))
                check(test.expand()==expected)


if __name__=="__main__":
    count = 0
    compression()
    magnetic()
    print(f"Wilson joint odd blocks: {count:,} exact checks passed")
