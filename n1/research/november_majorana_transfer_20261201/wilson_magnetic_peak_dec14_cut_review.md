# Independent review of issue #270: magnetic peak and balanced-potential deletion

Reviewed commit: b213eca572d15d192c0cafbcbbb2f2853b18e93f
Reviewed tree: 818303054fac3db4ef298dfc5f4a34f7180910fb
Parent: bdf181f15f9c6f5a326abd8ba16c724814306ac1
Parent tree: 4faf3bdf5936f701800858df05136692d4696618
Input main: f073dbaf3f3caefe03f11efa0e5420c6e93fbf92
Input-main tree: 5d066e7dceb3146381c68422f3ec23013ee2b049

## Verdict

Accepted conditionally. The submitted checker passes 22852 exact checks. The independent diagnostic below passes 74248 exact checks for the variance neighborhoods, polynomial walk majorants, differentiated commutator identities, deletion combinatorics, energy splitting, and strict peak curvature.

The new §4 supplies the missing balanced-potential deletion mechanism needed by magnetic-speed §2–§4: the truncated kinetic energy has an exponentially small low-energy sector, while the finite-walk commutator estimates control the retained sector and its output shifts. Thus the previous balanced-potential damping and pseudodifferential-tail requests are resolved conditionally on the charged-slice and fractional-decay suppliers.

The other signed peak review in this workspace supplies both requested repairs. I independently rechecked them. For G1, the two-patch calculation is stated for every allowed varying column, profile, and bounded shift with the same limit; a sequence attaining any persistent supremum would contradict that statement. This sequential-supremum argument discharges the uniform covariance claim, although it supplies no explicit decay rate. For G2, the complementary-energy projection commutes with \(Q_{S^c}\), and the scalar eigenvalue inequality on its low-energy spectral subspace gives the lower bound \(e^{-\alpha V_s}\); this discharges the projection conversion. Thus G1 and G2 are resolved conditionally on the cited charged-slice and balanced-deletion suppliers, not remaining proof gaps.

Prior-role disclosure: I authored this cut report and previously reviewed the Wilson magnetic-speed, full-energy-tail, and growing-time-orders reports in this workspace. The separate signed peak review was authored by /root/overlap_review, who contributed the fixed-link deletion and small-subset argument incorporated into revised peak (5); that contribution is disclosed and is not counted as my independent evidence. The magnetic-generator and fractional-decay suppliers were reviewed by other internal agents. All pinned supplier results remain conditional inputs here.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_magnetic_peak_dec14.md | aeb721117e8dd704987bf5c2b4458615ea0d68af | 48b6f2ec2e4cea871559100bdbe8dd21ad1d748593aef179a949427ee4b7e8a8 |
| check_wilson_magnetic_peak_dec14.py | fec823e3c538d3e52d0f452bbce630e1e207df05 | 19d746d9488a3f47eebe087647126dac5153c8c79cc8d4bf2b16faae6dad732c |

| direct dependency | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_magnetic_speed_dec13.md | 9852fca9c60d62d4f34d0434139a4347bc4702d7 | e8a37d7148382c56a028a3c4351c9e258335c097c6ce2c8b85573e3e12eab5e7 |
| wilson_magnetic_generator_dec13.md | 7f7f715d36921086cab865a35b4e9a3a9ba06564 | 16660338db07d16e9d5ed82c1a7523087a39b03ddaaece5bed7de408faa434a0 |
| wilson_fractional_decay_dec13.md | b12525e151e760ae543009a5db7e5d9aacee4606 | bc15a0b9733102ac7138a0aab5ddada0679e00bca0a041a9236f9cae44b62996 |
| wilson_charged_slice_dec13.md | e65b5da4bf61f47c6f7d603de25c3ee90eea92cd | 4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c |
| wilson_kinetic_cut_dec13.md | 6f98eefc66519ada12048b3d934343d7c0b5b9ad | 8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9 |
| wilson_magnetic_increments_dec13.md | 14c7ed6b8ddf66afadb2d476a6e7b4217265e180 | 883a42c6debde4cc697a197a5a344fb18415540238dcca14b9d46f621921b2c5 |

## Analytic verification

With

$$
\delta_N(L)=\sup_{d(y,z)>L}
\left|\omega_X((D_y-\tau)(D_z-\tau))\right|,
$$

the centered variance decomposition has the form

$$
\frac{\|(H_K/V_s-\tau)X\|_2^2}{\|X\|_2^2}
\le \frac C\beta+\frac{C(2L+1)^3}{V_s}+2\delta_N(L).
$$

The local contribution count is \(V_s(2L+1)^3\); the distant contribution is bounded by \(\delta_N(L)\). The replacement of one-link Bessel multipliers by \(l(l+2)/(2\beta)\) is controlled by the eighth local moment supplied by the generator.

For the deletion estimate, a fixed set \(S\) of at most \(V_s/64\) links removes at most \(2|S|\) faces of a fixed orientation. Five-coloring the remaining face graph and applying the one-face exponential cost gives the positive exponent

$$
\frac{1-2/64-4/5}{5}>0.
$$

If \(J=\lceil\sqrt\beta\log\beta\rceil\), each link with \(l_e\ge J\) costs \(u_J\to\infty\). Hence the low truncated-energy sector has at most

$$
d=\left\lfloor\frac{\alpha V_s}{u_J}\right\rfloor=o(V_s)
$$

high-link sets. The set entropy \(\log\binom{3V_s}{\le d}=o(V_s)\) is dominated by the fixed-set exponential decay. On the complement of a specified \(S\), \(Q_{S^c}\) commutes with the complement-energy projection; its eigenvalue there is at least \(e^{-\alpha V_s}\), which is the missing explicit step behind the stated \(e^{\alpha V_s}\) conversion.

The finite-walk bound in §3 has a geometric ratio

$$
\rho=\frac{3}{4-1/2592}<1.
$$

For fixed commutator order, all polynomial length factors are summable against \(\rho^n\). The differentiated identity in §4 then yields uniform bounded-\(u\) convergence to the peak shape \(u e^{-\tau u}\), and the limiting squared shape \(u^2e^{-2\tau u}\) has curvature \(-2e^{-2}\) at \(u=1/\tau\). Together with \(9/32\le S_m(f)\le21\), this establishes the unique global peak once the stated uniform covariance limit is supplied.

## Derivation-gap audit

| gap id | type | location | claim | missing step | severity |
|---|---|---|---|---|---|
| G1[G-RESOLVED] | distant covariance | §2, (2) | \(\delta_N(\lfloor\sqrt N\rfloor)\to0\) uniformly over columns, profiles, and shifts | the sequential-supremum argument in the other signed peak review supplies the missing uniformity; no explicit rate is needed | conditional on cited suppliers |
| G2[G-RESOLVED] | spectral projection | §4, (5) | a low-complement-energy component is bounded by \(e^{\alpha V_s}\|Q_{S^c}X\|_2\) | commuting of the spectral projection and the scalar lower eigenvalue bound supply the missing conversion | conditional on cited suppliers |
| G3[G-SCOPE] | physical scope | §4 final paragraph | the peak controls the physical Ward numerator or interacting continuum transfer | these conclusions remain outside the stated theorem | P2 |

No P0 algebraic inconsistency was found. The new §4 resolves the balanced-potential deletion obstruction behind the earlier magnetic-speed review. After the two repairs above, the remaining conditions are the cited charged-slice/fractional-decay supplier theorems and the physical-scope limitation in G3; G1 and G2 themselves are no longer outstanding.

## Reproduction

    git --git-dir=work/susy.git show --no-patch --format='%H%n%T%n%P' b213eca572d15d192c0cafbcbbb2f2853b18e93f
    git --git-dir=work/susy.git diff --check bdf181f15f9c6f5a326abd8ba16c724814306ac1 b213eca572d15d192c0cafbcbbb2f2853b18e93f
    git --git-dir=work/susy.git show b213eca572d15d192c0cafbcbbb2f2853b18e93f:n1/research/november_majorana_transfer_20261201/check_wilson_magnetic_peak_dec14.py | python3 -I -B -

Submitted checker stdout:

    Wilson magnetic peak: 22852 exact checks passed

Independent diagnostic source:

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
from sympy import symbols, exp, diff, simplify

counts=Counter()
def ck(label,ok):
    if not ok: raise AssertionError((label,counts[label]))
    counts[label]+=1

for N in range(3,31):
    for L in range(1,N//2+1):
        ck('neighborhood',
           sum(min(i,N-i)<=L for i in range(N))**3==min(N,2*L+1)**3)
for j in range(1,13):
    b=4*j+2
    for n in range(81):
        ck('power',(n+1)**b<=factorial(b)*comb(n+b,b))
        ck('walk factors',(1+n)**(4*j)*(n+16)**(2*j)*
           (4*n+9)**(2*j)*(4*n+17)**3 <=
           (16*9)**(2*j)*17**3*(n+1)**(2*b))
        ck('Bessel error',(1+n)**8*(n+16)**2*(4*n+9)**2*
           (4*n+17)**3 <= (16*9)**2*17**3*(n+1)**16)
    for t in (F(1,3),F(3,4),F(7,8),F(19,20)):
        for start in (1,2,8,18):
            tail=sum((n+1)**b*t**(2*n) for n in range(start,start+10))
            ck('geometric tail',tail<=t**start*factorial(b)/(1-t)**(b+1))

x,y,V=symbols('x y V')
for xx,yy,vol,p in product(range(6),range(6),(1,3,11),range(11)):
    qx,qy=F(1,2**xx),F(1,2**yy)
    direct=vol*(F(xx,vol)**p*qx-F(yy,vol)**p*qy)
    rhs=vol*(qx-qy)*F(yy,vol)**p
    rhs+=sum(comb(p,k)*F(1,vol**(k-1))*qx*(xx-yy)**k*
             F(yy,vol)**(p-k) for k in range(1,p+1))
    ck('commutators',direct==rhs)

u,tau=symbols('u tau',positive=True)
for p in range(14):
    ck('derivative',simplify((-1)**p*diff(-u*exp(-tau*u),u,p)
       -exp(-tau*u)*(p*tau**(p-1)-u*tau**p))==0)
sq=u**2*exp(-2*tau*u)
ck('stationary',diff(sq,u).subs(u,1/tau)==0)
ck('curvature',simplify(diff(sq,u,2).subs(u,1/tau)+2*exp(-2))==0)
for v in (F(3,4),F(5,4),F(7,8),F(9,8)):
    ck('strict concavity',2-8*v+4*v*v<0)

for N in range(4,16):
    sites=list(product(range(N),repeat=3))
    links=[(p,i) for p in sites for i in range(3)]
    chosen={links[(seed+37*i)%len(links)]
            for i in range(min(N**3//64,len(links)))
            for seed in (0,3,11)}
    for a,b in ((0,1),(0,2),(1,2)):
        excluded=set()
        for yy,i in chosen:
            if i in (a,b):
                excluded.add(yy); zz=list(yy)
                zz[b if i==a else a]-=1
                excluded.add(tuple(q%N for q in zz))
        ck('fixed orientation',len(excluded)<=2*len(chosen))
        ck('five colors',5*(N**3-len(excluded))>4*N**3)
ck('deletion exponent',F(1)-F(2,64)-F(4,5)>0)
for V in (10**3,10**4,10**5):
    d=V//10
    ck('set entropy',d*(1+(3*V//max(1,d))).bit_length()<V)
for k in range(1,18):
    for spins in product(range(8),repeat=4):
        removed={i for i,t in enumerate(spins) if t>=k}
        total=sum(min(t,k) for t in spins)
        ck('energy split',total==k*len(removed)+sum(
           t for i,t in enumerate(spins) if i not in removed))

print(dict(counts))
print('independent Wilson magnetic peak diagnostics:',
      sum(counts.values()),'exact checks passed')
print('deletion and peak checks: fixed-set exponent positive and '
      'limiting curvature strictly negative')
```

Independent diagnostic stdout:

    {'neighborhood': 224, 'power': 972, 'walk factors': 972, 'Bessel error': 972, 'geometric tail': 192, 'commutators': 1188, 'derivative': 14, 'stationary': 1, 'curvature': 1, 'strict concavity': 4, 'fixed orientation': 36, 'five colors': 36, 'deletion exponent': 1, 'set entropy': 3, 'energy split': 69632}
    independent Wilson magnetic peak diagnostics: 74248 exact checks passed
    deletion and peak checks: fixed-set exponent positive and limiting curvature strictly negative

Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
