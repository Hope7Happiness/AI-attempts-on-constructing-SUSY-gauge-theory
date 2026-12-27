"""Exact real ranks and explicit exterior expansion, with sign/rank mutations."""
from itertools import product
import sympy as s
assert __debug__
I = s.I
one = s.eye(2)
q = [one, s.Matrix([[0,I],[I,0]]), s.Matrix([[0,1],[-1,0]]), s.diag(I,-I)]
e = s.eye(4).columnspace()
def quat(v):
    return sum((x*g for x,g in zip(v,q)),s.zeros(2))
def vec(m):
    return s.Matrix([(x.H*m).trace()/2 for x in q])
def real_coordinates(m):
    return s.Matrix.vstack(*(vec(m[2*i:2*i+2,2*j:2*j+2]) for i,j in product(range(2),repeat=2)))
def rank_opening():
    columns=[s.kronecker_product(q[2],g) for g in q]
    weak=columns.copy()
    for a,w in enumerate([[1,0],[0,1],[1,1]]):
        for i,freq in enumerate([[1+2*a,1,1,1],[1+2*a,1,1,-1]]):
            p=s.Matrix(freq)
            for j in (2,3):
                g=q[i]*quat(p).H*q[j]-q[j]*quat(p).H*q[i]
                u=1+2*a
                target=[[0,-1,0,1],[0,1,-1,0],[-1,0,0,-u],[-1,0,u,0]]
                assert vec(g).applyfunc(s.expand)==2*s.Matrix(target[2*i+j-2])
                m=s.kronecker_product(s.Matrix(w)*s.Matrix(w).T,g)
                columns.append(m)
                if a<2: weak.append(m)
    J=s.kronecker_product(one,q[2])
    assert all((J*g.conjugate()-g*J).applyfunc(s.expand)==s.zeros(4) for g in columns)
    C=s.Matrix.hstack(*(real_coordinates(g) for g in columns))
    assert C.det()==-7864320
    # A Euclidean wedge test independent of Pauli multiplication.
    assert all(s.Matrix.hstack(e[i],s.Matrix([1+2*a,1,1,(-1)**i]),e[2],e[3]).rank()==4
               for a,i in product(range(3),range(2)))
    mutant=s.Matrix.hstack(*(real_coordinates(g) for g in weak))
    assert C.rank()==16 and mutant.rank()==12
    print("opening rank",C.rank(),"det",C.det(),"deleted mixed color rank",mutant.rank())

def rank_jets():
    # The potential is the real quaternion expansion of -gamma.grad h.
    # Arbitrary symmetric second derivatives, one jet at a time.
    for spin in [q,[v.H for v in q]]:
        rows=[]
        for p,i,j in product(range(4),repeat=3):
            if j<i: continue
            grad=s.zeros(4)
            for k,l in {(i,j),(j,i)}:
                grad[k,:]=-s.Matrix([(g.H*spin[l]*q[p]).trace()/2 for g in spin]).T
            rows.append([(grad-grad.T)[u,v] for u in range(4) for v in range(u+1,4)])
        assert s.Matrix(rows).rank()==6
        assert s.Matrix(rows[:10])==s.zeros(10,6)
        # Six clovers and two colors, with each of four quaternion components.
        a=s.zeros(48)
        for j,(p,b,c) in enumerate(product(range(6),range(2),range(4))):
            block=[s.zeros(2) for _ in range(12)]
            if c==0: block[2*p+b]=one
            else:
                # e3 paired with (e_{1-b} cross e_b) in the kernel derivative
                block[2*p+b]=(-1)**(1-b)*q[c]
            a[:,j]=s.Matrix.vstack(*[vec(g) for g in block])
        assert a.rank()==48 and a[:,::4].rank()==12
    print("both chiral curl ranks 6, ordered clover jet ranks 48, real-only mutation 12")

def wedge(a,b):
    out={}
    for x,f in a.items():
        for y,g in b.items():
            if x&y: continue
            inv=sum((x>>i&1)*(y&((1<<i)-1)).bit_count() for i in range(8))
            out[x|y]=out.get(x|y,0)+(-1)**inv*f*g
    return out

def exponential(m):
    pairs={1<<i|1<<j:m[i,j] for i in range(8) for j in range(i+1,8) if m[i,j]!=0}
    ans=term={0:s.Integer(1)}
    for i in range(1,5):
        term={k:v/i for k,v in wedge(term,pairs).items()}
        ans.update(term)
    return {k:s.expand(v) for k,v in ans.items()}

def exterior():
    # On each quartet D=[[c^2,-cs],[cs,c^2]], C=diag(-j,j).
    j=q[2]
    C=s.diag(-j,j,-j,j)
    x,y=s.symbols("x y",real=True)
    def rot(t):
        return s.kronecker_product(s.Matrix([[t*t,-t],[t,t*t]])/(1+t*t),one)
    for X,Y in [(s.Rational(1,3),s.Rational(2,5)),(0,s.Rational(2,5)),(0,0)]:
        D=s.diag(rot(X),rot(Y))
        assert D+D.H==2*D.H*D and C*D==-(C*D).T
        poly=exponential(C*D)
        def top(*letters):
            acc={0:s.Integer(1)}
            for i in letters: acc=wedge(acc,{1<<i:s.Integer(1)})
            return wedge(acc,poly).get(255,0)
        assert top()==D[0,0]*D[4,4]
        # Left source first, two incident pairs contribute a minus each.
        assert -top(0,3)==-D[2,0]*D[4,4]
        assert top(0,5,3,6)==D[2,0]*D[6,4]
        assert top(0,3,5,6)==-D[2,0]*D[6,4]
        if X:
            assert top(0,5,3,6)!=top(0,3,5,6)
            assert -top(0,3)==top()*((D.inv()-s.eye(8))*C.inv())[0,3]
        else:
            assert top()==0 and all(top(i,k)==0 for i in (0,1,4,5) for k in (2,3,6,7))
            # The unique remaining kernel top is negative for (2,2).
            assert top(0,1,2,3)==-D[4,4] and top(*range(8))==1
    f=sum((i+2*j+3)*x**i*y**j for i in range(6) for j in range(5))
    signed=sum((a*b*f.subs({x:a*x,y:b*y}) for a,b in product([-1,1],repeat=2)),s.Integer(0))/4
    both=s.Poly(s.expand(signed),x,y)
    assert all(i%2==j%2==1 for (i,j) in both.monoms())
    bad=s.expand(signed-f/2)
    assert bad.subs({x:0,y:0})!=0
    # Exact cancellation and transverse 2-real scalar derivative.
    z,r=s.symbols("z r",positive=True)
    B=s.diag(z,z,r*z,r*z)
    left=s.Matrix.hstack(one,one)
    right=s.Matrix.vstack(one,-r*one)
    low=left*B.inv()*s.diag(1,1,0,0)*right
    high=left*B.inv()*s.diag(0,0,1,1)*right
    assert low==one/z and high==-low and low-high!=s.zeros(2)
    assert s.Matrix([[s.re((g)[0,0]),s.im((g)[0,0])] for g in q]).rank()==2
    print("PASS exterior vacuum, slots, saturated 4/8, permutation mutant, two flips, split cancellation")
if __name__=="__main__":
    rank_opening()
    rank_jets()
    exterior()
