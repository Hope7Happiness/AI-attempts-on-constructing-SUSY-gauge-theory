"""Independent rational Fourier tests of the current columns and volume."""
import itertools
import random
import sympy as s
assert __debug__

# All coordinates and coefficients are rational. A nonzero reduction at
# a prime avoiding the denominators certifies a nonzero rational determinant.
P=10009
assert s.isprime(P)
ii=next(k for k in range(P) if (k*k+1)%P==0)
def inv(k):return pow(k,-1,P)
planes=list(itertools.combinations(range(4),2))
def mul(a,b):
    t,x,y,z=a
    u,m,n,p=b
    # basis (1,iX,iY,iZ)
    return [t*u-x*m-y*n-z*p, t*m+x*u-y*p+z*n,
            t*n+y*u-z*m+x*p, t*p+z*u-x*n+y*m]
def determinant(rows):
    a=[[v%P for v in r] for r in rows]
    d=1
    for j in range(len(a)):
        pivot=next((i for i in range(j,len(a)) if a[i][j]),None)
        if pivot is None:return 0
        if pivot!=j:
            a[j],a[pivot]=a[pivot],a[j]
            d=-d
        d=d*a[j][j]%P
        for i in range(j+1,len(a)):
            t=a[i][j]*inv(a[j][j])%P
            a[i]=[(x-t*y)%P for x,y in zip(a[i],a[j])]
    return d

def cosine(point,freq):
    z=1
    for a,k in zip(point,freq):
        # exp(i*theta)=(1+i*a)/(1-i*a) over the rational unit circle
        z=z*pow((1+ii*a)*inv(1-ii*a), k,P)%P
    return (z+inv(z))*inv(2)%P
def tests():
    rng=random.Random(90806)
    # Potentials a_mu(z) = sum v_mu sin(k.z), with the actual color twists.
    modes=[]
    for b in range(3):
        for _ in range(12):
            k=[2*rng.randint(-4,4)+int(b!=2) for _ in range(4)]
            v=[rng.randint(-5,5) for _ in range(4)]
            modes.append((b,k,v))
    pts=[rng.sample(range(1,70),4) for _ in range(48)]
    for chir in (1,-1):
        def q(k):return [k[0],*(chir*x for x in k[1:])]
        def row(pt,omit=False):
            h=[[0]*4 for _ in range(3)]
            f=[[0]*6 for _ in range(3)]
            for b,k,v in modes:
                if omit and b==2:continue
                c=cosine(pt,k)
                curl=[k[i]*v[j]-k[j]*v[i] for i,j in planes]
                f[b]=[(a+c*x)%P for a,x in zip(f[b],curl)]
                u=q(k)
                m=mul([u[0],-u[1],-u[2],-u[3]],q(v))
                t=inv(sum(x*x for x in k))*c
                h[b]=[(a+t*y)%P for a,y in zip(h[b],m)]
            r=[]
            for b in (0,1):
                for j in range(6):
                    r.append(f[b][j])
                    for l in (1,2,3):
                        r.append(h[(b+2)%3][l]*f[(b+1)%3][j]-h[(b+1)%3][l]*f[(b+2)%3][j])
            return r
        d=determinant([row(p) for p in pts])
        assert d!=0 and determinant([row(p,True) for p in pts])==0
        print("Fourier evaluation full 48, chirality",chir,"det mod",P,d,
              "Cartan deletion singular")
def volume():
    a,b=s.symbols("a b",positive=True)
    J=s.diag(1,1,a,a,a,b,b,b,*[s.Matrix([[b,-a],[-a,b]]) for _ in range(4)])
    assert s.expand(J.det()-a**3*b**3*(b**2-a**2)**4)==0
    # Substitution into the two disjoint shells from the signed note.
    u=s.symbols("u",positive=True)
    for x,y,k in ((0,0,16),(1,1,18),(1,2,19),(2,2,20)):
        m=J.det()*a**x*b**y
        assert s.expand(m.subs({a:u*a,b:u*b})*u**2-u**k*m)==0
    assert J.subs(b,a).rank()==12
    print("angular real Jacobian and exact shell powers 16 18 19 20 PASS")
if __name__=="__main__":
    tests()
    volume()
