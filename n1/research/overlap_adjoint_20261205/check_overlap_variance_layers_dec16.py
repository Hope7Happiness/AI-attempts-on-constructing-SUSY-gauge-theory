"""Rational pivot, threshold and conditional variance calculations."""
from itertools import combinations_with_replacement, product
from pathlib import Path
import runpy
import sympy as sp

fixtures = runpy.run_path(str(Path(__file__).with_name("check_overlap_chiral_depth_dec16.py")))
hs2, step, cases = (fixtures[k] for k in ("hs2", "step", "histories"))
I, J, gamma = (fixtures[k] for k in ("I", "J", "gamma"))
R = sp.Rational


def drop(A, i):
    d = A[i,i]
    rows = [j for j in range(A.rows) if j != i]
    S = A.extract(rows,rows)-A[rows,[i]]*A[[i],rows]/d
    assert 0 < d <= 1 and S+S.T == 2*S.T*S
    return d, S


def history(A, t):
    check = step(A,t)
    if check is None:
        return A,0,None,0,0,0
    _, out, rho, _ = check
    a, first = drop(A,1)
    b, S = drop(first,2)
    F = t*J+(1-t)*S
    assert F.T*F == F.det()*J and t*t <= F.det() <= 1
    assert S*F.inv() == out and a*b*F.det() == rho
    # This output has exactly one quartet, so q=1.
    return A,a,first,b,rho,out


def centered(points):
    mass = sum(w for w,_ in points)
    assert mass
    mean = sum((w*A for w,A in points),sp.zeros(points[0][1].rows))/mass
    return mass, mean, sum(w*hs2(A-mean) for w,A in points)


def verify(t):
    dataset = [history(A,t) for A in list(cases())+[I,sp.zeros(4)]]
    live = [v for v in dataset if v[4]]
    weights = list(range(1,len(dataset)+1))
    pairs = strict = 0
    rhs = 0
    for (i,x),(j,y) in combinations_with_replacement(enumerate(dataset),2):
        A,a,T,b,rho,out = x
        B,c,Q,d,sig,other = y
        if not rho*sig:
            continue
        assert max(a,c)*hs2(T-Q) <= hs2(A-B)
        S = drop(T,2)[1]
        H = drop(Q,2)[1]
        assert max(b,d)*hs2(S-H) <= hs2(T-Q)
        gain = min(a,c)*min(b,d)
        value = t*t*gain*hs2(A-B)
        assert rho*sig*hs2(out-other) <= value
        rhs += weights[i]*weights[j]*value
        strict += int(bool(gain*gain < a*b*c*d))
        pairs += 1
    zb,mb,vb = centered([(w,x[0]) for w,x in zip(weights,dataset)])
    zc,_,vc = centered([(w*x[4],x[5]) for w,x in zip(weights,dataset) if x[4]])
    first, second = [sorted({0,1}|{x[i] for x in live}) for i in [1,3]]
    exact = upper = gap = total = 0
    for (l,a),(r,b) in product(zip(first,first[1:]),zip(second,second[1:])):
        region = [(w,x[0]) for w,x in zip(weights,dataset) if x[1]>=a and x[3]>=b]
        if not region:
            continue
        area = t*t*(a-l)*(b-r)
        m_z,mean,var = centered(region)
        exact += area*m_z*var
        upper += area*m_z*sum(w*hs2(A-mb) for w,A in region)
        gap += area*m_z**2*hs2(mean-mb)
        total += area*m_z
    assert zc*vc <= exact == rhs
    assert upper == exact+gap <= total*vb
    assert total <= min(t*t*zb,zc)
    assert strict and len(live)<len(dataset)
    # Append a surviving quaternionic block with two positive lines
    # zero and both negative lines equal to one. Compare to identity.
    # The doubled complex chirality traces now differ by four.
    unequal = 0
    extra = sp.diag(0,0,1,1)
    for A,a,T,b,rho,out in live:
        assert 2*abs(sp.trace(gamma*A)+sp.trace(gamma*extra)) == 4
        S = drop(T,2)[1]
        assert hs2(sp.diag(T,extra)-sp.eye(7)) <= hs2(sp.diag(A,extra)-sp.eye(8))
        assert hs2(sp.diag(S,extra)-sp.eye(6)) <= hs2(sp.diag(T,extra)-sp.eye(7))
        # rho_2 gains t^2 and the smallest singular value of F_0 is t.
        q = rho/(a*b)
        assert rho*t*t*hs2(sp.diag(out,extra)-sp.eye(6)) <= t*t*q*a*b*hs2(sp.diag(A,extra)-sp.eye(8))
        unequal += 1
    return pairs, unequal, strict, len(first)*len(second)


def coefficient():
    count = 0
    for t, l in product([R(1,7),R(2,5)], [1,2,5,8]):
        data = []
        for j in range(11):
            vals = [R((i*i+j)%13,12) for i in range(l)]
            f2 = [t*t+(1-t*t)*v for v in vals]
            out = [v/h for v,h in zip(vals,f2)]
            assert t*t/min(f2) == 1-(1-t*t)*min(out)
            data.append(((j+1)*sp.prod(f2),t*t/min(f2),sp.prod(out)))
        total = sum(w for w,_,_ in data)
        k = sum(w*m for w,m,_ in data)/total
        prob = sum(w*z for w,_,z in data)/total
        c = (1-k)/(1-t*t)
        assert c**l <= prob <= c
        count += 1
    return count


def extra_quartets():
    count = 0
    for t,k,z,w in product([R(2,5),R(1,7)],range(1,5),[R(0),R(1,12),R(7,5)],
                            [R(-1,7),R(1),R(1,5)]):
        def block(x):
            S = sp.Matrix([[x*x,x],[-x,x*x]])/(1+x*x)
            F = t*J+(1-t)*S
            rho = t**(2*k)*F.det()
            q = rho/(t*t)  # k extra zero quartets give f=t
            assert 0 < q <= 1
            return S,S*F.inv(),rho,q
        S,B,rho,q = block(z)
        T,C,sig,p = block(w)
        assert rho*sig*hs2(B-C) <= t*t*q*p*hs2(S-T)
        if z:
            price = t*t*(1+z*z)/(t*t+z*z)
            assert price <= 1 and 1-price == z*z*(1-t*t)/(t*t+z*z)
        count += 1
    return count


if __name__ == "__main__":
    stats = [verify(t) for t in (R(2,5),R(1,7),R(1))]
    pairs,unequal,strict,vertices = map(sum,zip(*stats))
    print(f"PASS {pairs} pairs, {unequal} further unequal-index pairs, {strict} strict gains, "
          f"{vertices} grid vertices, {len(stats)} layer identities, "
          f"{extra_quartets()} extra-kernel tests, {coefficient()} margin checks")
