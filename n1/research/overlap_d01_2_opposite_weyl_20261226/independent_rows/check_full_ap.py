"""Floating cross-check on a complete 2^4 lattice, outside the fitted sizes."""
from itertools import product
import numpy as np

J2 = np.array([[0,1],[-1,0]])
J = np.kron(np.eye(2),J2)
G = np.diag([1,1,-1,-1])
C = -J@G
GAMMA = [
    np.array([[0,0,0,-1j],[0,0,-1j,0],[0,1j,0,0],[1j,0,0,0]]),
    np.array([[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]]),
    np.array([[0,0,-1j,0],[0,0,0,1j],[1j,0,0,0],[0,-1j,0,0]]),
    np.array([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
]
n = 2
V = n**4
size = 12*V
sites = list(product(range(n),repeat=4))
one = np.eye(size)


def spin(m):
    return np.kron(np.eye(V),np.kron(m,np.eye(3)))


def rot(angle):
    c,s = np.cos(angle),np.sin(angle)
    return np.array([[c,s,0],[-s,c,0],[0,0,1]])


def overlap(axis, t, curved=False):
    H0 = -one.astype(complex)
    links = {}
    for mu in range(4):
        T = np.zeros((size,size))
        for j, x in enumerate(sites):
            y = list(x)
            y[mu] = (y[mu]+1)%n
            k = sites.index(tuple(y))
            O = rot(np.pi/n+(t if mu==axis else 0.))
            if curved and j==0 and mu==1:
                # Additional SU(2) angle 10^-4 around another axis.
                O = np.roll(rot(2.e-4), (1,1), axis=(0,1)) @ O
            links[x,mu] = O
            T[12*j:12*j+12,12*k:12*k+12] = (-1 if y[mu]==0 else 1)*np.kron(np.eye(4),O)
        H0 += one-(T+T.T)/2+spin(GAMMA[mu]) @ ((T-T.T)/2)
    def move(x,mu):
        return tuple((a+int(mu==j))%n for j,a in enumerate(x))
    chord = max(np.linalg.norm(links[x,i]@links[move(x,i),j]
                          - links[x,j]@links[move(x,j),i],2)
                for x in sites for i in range(4) for j in range(i))
    if curved:
        assert 1.e-5 < chord < 1.e-3
        print("curved max adjoint plaquette deviation", f"{chord:.9g}")
    else:
        assert chord<1.e-12
    H = spin(G)@H0
    b,U = np.linalg.eigh(H)
    assert np.min(abs(b)) >= .707
    D = (one + spin(G) @ ((U*np.sign(b))@U.conj().T))/2
    err = max(np.linalg.norm(H-H.conj().T),np.linalg.norm(D.T@spin(C)-spin(C)@D),
              np.linalg.norm(D@spin(G)+spin(G)@D-2*D@spin(G)@D))
    assert err < 1.e-10
    return D


def evaluate(axis, t, curved=False):
    D = overlap(axis,t,curved)
    b,U = np.linalg.eigh(D.conj().T@D)
    if t==0:
        assert np.count_nonzero(abs(b)<1.e-11)==8 and np.min(b[8:])>.01
        assert np.linalg.norm(U[:,:8].conj().T@spin(G)@U[:,:8]) > 2
        assert abs(np.trace(U[:,:8].conj().T@spin(G)@U[:,:8]))<1.e-10
        print("AP resonant flat connection: 8 kernel slots (4,4)")
        return None
    cut = b<.05
    E = U[:,cut]@U[:,cut].conj().T
    assert np.count_nonzero(cut)==8
    K = np.linalg.inv(D)-one
    assert np.linalg.norm(K@K.conj().T - ((U*(1/b-1))@U.conj().T)) < 1.e-8
    block = E@K@(-spin(C))
    j = 12 * sites.index((0,0,1,0))
    # X=0, Y=e_2. Contract the two colors with a transported generator.
    gen = np.zeros((3,3))
    gen[:2,:2] = J2
    L = gen@rot(np.pi/n)
    val = np.sum(L*block[:3,j+9:j+12])
    if not curved:
        assert abs(val - (2/V/np.tan(t/2) if axis==3 else 0))<1.e-10
    # Compare row derivative and the positive two-line minor.
    f = np.zeros(size,complex)
    f[:3] = (1,1j,2)
    p = f.conj()@spin(J)
    w = np.sum(abs(f@K)**2)
    diff = f@(-np.linalg.inv(D)@(one-D)@np.linalg.inv(D))@(-spin(C))@p.T
    assert abs(diff-w)<1.e-9
    full = K@(-spin(C))
    four = np.linalg.norm(full[:3,j+6:j+12])**2
    print("axis",axis,"curved",curved,"low cross (no row factor)",f"{val.real:.13f}",
          "paired full",f"{four:.13f}")
    return b,four


if __name__=="__main__":
    evaluate(3,0.)
    t = 2*np.arctan(.1)
    b,x = evaluate(3,t)
    c,y = evaluate(0,t)
    assert np.max(abs(b-c))<1.e-10 and abs(x-y)<1.e-10
    evaluate(3,t,True)
    print("complete 192-slot floating check passed")
