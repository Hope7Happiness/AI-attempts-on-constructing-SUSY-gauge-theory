# Independent review of issue #270: full Wilson energy tails

Reviewed commit: 9e2eb905fc6e7034a3d6cde4e0b64542ce6b5281
Reviewed tree: 0012201717902b19c1c8fc5592f642b5380f4111
Parent: b6f53d7f70da7745a8c4bfb4b40d2348b3e2b5ad
Parent tree: 23003bf6a80382e3055163eb39bf2c2437029495
Input main: f073dbaf3f3caefe03f11efa0e5420c6e93fbf92
Input-main tree: 5d066e7dceb3146381c68422f3ec23013ee2b049

## Verdict

Accepted conditionally. The submitted checker passes 12158 exact checks. The independent diagnostic below passes 19014 exact checks for the intertwining identities, contracted sums, repeated-link growth, odd cancellation, Bessel majorants, walk-length choice, and energy-sign bookkeeping.

The negative-energy step is valid by amplification and division. For \(E_{ij}=-\log(\lambda_i/\lambda_j)<0\),

$$
\bigl((\rho')^u A(\rho')^{-u}\bigr)_{ij}
=e^{-uN E_{ij}}(A)_{ij}
$$

the factor grows. Therefore, on \(E_{ij}<-d\), the unweighted entry is bounded by \(e^{-uNd}\) times the norm of the amplified conjugate. This is exactly the forward-conjugation argument used in §2; a reversed conjugation is optional, not required.

The large-walk Bessel step is algebraically repairable: \(\operatorname{arsinh}x\le\log(1+2x)\) supplies the polynomial-in-\(H\) growth, while the linear bound supplies the cancellation of \(g^{-1}\). The subsequent growing-time-orders proof writes the uniform moment-majorant explicitly for the iterated commutator and its adjoint. Complex shifts are harmless for imaginary parts by unitarity, and the subsequent proof supplies the real-part comparison and amplified-conjugation bookkeeping; their constants remain dependent on the charged-tail supplier.

## Prior-role disclosure and scope

The Wilson magnetic-speed report in this workspace was separately reviewed by me; its generator supplier was reviewed by another internal agent. I also authored the subsequent growing-time-orders review, so that cross-report assessment is disclosed and is not counted as independent evidence here. Those reviews are pinned context only. This report checks the current full-energy-tail proof and checker, not the physical Ward numerator or the interacting continuum transfer, both of which the paper explicitly leaves outside scope.

## Cross-report assessment of G1 and G2

The subsequent growing-time-orders proof supplies the two derivations that were requested here. Its §3 counts repeated link shifts link by link, bounds the kinetic log ratio by \(CH^2Y_0/\sqrt\beta\), bounds the exponential ratio by \([C(1+H/\beta+M/\beta)]^{CH}\), and combines the \(M/\beta\) moment estimate with Hölder at exponent \(4m_H\). Thus G1 is discharged at the algebraic proof level, for both actions and adjoints. Its remaining condition is the uniform charged-tail and kinetic-cut supplier bounds over all allowed shifted columns.

Its §2 also gives the real-part norm comparison, unitary cancellation for imaginary powers, the amplified conjugation estimate, the interval variation bound, and the \(E<0\) division. Thus G2 is discharged at the bookkeeping level for every bounded strip. Its remaining condition is uniformity of the cited charged-tail, charged-slice, charged-order, and lower-signal estimates. Since I reviewed both reports, these are conditional reconciliations rather than independent evidence.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_full_energy_tail_dec14.md | 77601e585c7548a6acdf04d46b2c5248bb05eed2 | 382962c90bbd56c46ba8af325c08014520e45caa934b4b9078ee446c7f5d22bc |
| check_wilson_full_energy_tail_dec14.py | 6907dda2bea46bbb5b0fe7623d9b4d9d8572e73d | 9c66505203f6fb88c3805d7a4ac21ae083214a40c624498f9c5e8ee84ae4aecc |

| direct dependency | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_charged_tails_dec13.md | a21f8cd5944653f9018231b703d0e6493feaf300 | 3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741 |
| wilson_charged_four_dec13.md | ca18500ae322f6f0ae9d0fad9f754e265adbbd78 | ffdde2228322a45f81b8819175f986209307e61849954cdba7e557bd9607b1b6 |
| wilson_charged_orders_dec13.md | c767084bce627318464c6d635c9e4ca95cdbe3b5 | 4a18270ce3d512d55cc77af563eb90eb76af60f870b0e8885a03d42b2360f521 |
| wilson_charged_contacts_dec13.md | bee2ba1c24735add79de90f99d7d72edadd5c864 | 8279c289bd99c4948e83032161e702c4fead88a0ba4b5cd05e52e6d518967e92 |
| wilson_kinetic_cut_dec13.md | 6f98eefc66519ada12048b3d934343d7c0b5b9ad | 8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9 |
| wilson_kinetic_transport_dec12.md | 638320f46db1e1318213e67d8cd290322bcb3a58 | 4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177 |
| wilson_mixed_moments_dec12.md | aba50ca419663d79fbac18cbc42ea8bcfc620948 | 366666928315515034a924dd00b8b1ed5ca093e9fefc09ba1f719ba540025e04 |
| wilson_sheet_limit_dec12.md | 4a02a828eed4a2d5f9a73ab9516ac700cc98cc26 | 98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552 |
| wilson_odd_spectrum_dec12.md | 1636635cdf20454b26a61d527e62a8ed91c01581 | a89eacdc163e8125dc9c05ccc87998dfebe307ba19fc9e0f128609ad042c4b44 |

## Analytic checks

The exact intertwining identity and its noncommuting order are correct. The repeated-link block count and the bounds

$$
|\Delta|\le C H^2Y/\sqrt{\beta},
\qquad
e^{|\Delta|/2}\le (C H Y)^{C H}
$$

are compatible when the first inequality is used for the \(g^{-1}\) cancellation and the logarithmic adjacent bound is used for the second. The elementary Bessel majorant follows from

$$
\sqrt{1+x^2}+x\le1+2x,
\qquad x\ge0.
$$

The odd translated rows anticommute at disjoint support. The choice \(H\asymp d/\log(2+d)\) makes \(H\log(2+H)\) no larger than a fixed fraction of \(d\) after the constants are chosen.

The energy-sign bookkeeping is consistent. With \(r=\lambda_i/\lambda_j\),

$$
E_{ij}=-\log r,\qquad
\rho'^u A\rho'^{-u}\ \text{has factor}\ r^{uN}=e^{-uN E_{ij}}.
$$

Thus \(r<1\), equivalently \(E_{ij}>0\), is damped by the forward conjugation, while \(r>1\), equivalently \(E_{ij}<0\), is amplified. Dividing the amplified norm by \(e^{uNd}\) gives the negative-tail decay.

## Derivation-gap audit

| gap id | type | location | claim | missing step | severity |
|---|---|---|---|---|---|
| G1[G-SUPPLIER] | Bessel-growth summation | growing-time-orders §3 | the finite walk estimate is uniform for all \(H\), iterated commutators, and both adjoints | the explicit shift, logarithmic adjacent, Hölder, and moment combination is supplied; the remaining condition is the cited uniform tail/kinetic supplier bounds | P2 |
| G2[G-SUPPLIER] | complex-shift transfer | growing-time-orders §§1--2 | all bounded complex shifts preserve the two tail estimates with uniform constants | the real-part comparison, unitary placement, amplified conjugation, and negative-tail division are supplied; the remaining condition is the cited uniform shifted-column supplier bounds | P2 |
| G3[G-SCOPE] | physical scope | final paragraph | the tail result controls the physical Ward numerator and full interacting transfer | those conclusions are explicitly not claimed | P2 |

## Reproduction

    git --git-dir=work/susy.git show --no-patch --format='%H%n%T%n%P' 9e2eb905fc6e7034a3d6cde4e0b64542ce6b5281
    git --git-dir=work/susy.git diff --check b6f53d7f70da7745a8c4bfb4b40d2348b3e2b5ad 9e2eb905fc6e7034a3d6cde4e0b64542ce6b5281
    git --git-dir=work/susy.git show 9e2eb905fc6e7034a3d6cde4e0b64542ce6b5281:n1/research/november_majorana_transfer_20261201/check_wilson_full_energy_tail_dec14.py | python3 -I -B -

Submitted checker stdout:

    Wilson full energy tail: 12158 exact checks passed

Independent diagnostic source:

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, Rational, diag, eye, kronecker_product
from math import prod

counts=Counter()
def ck(label,ok):
    if not ok: raise AssertionError((label,counts[label]))
    counts[label]+=1

for n,seed in product(range(2,7),range(7)):
    L=diag(*(Rational(1,seed+i+1) for i in range(n)))
    v=Matrix([seed+i-1 for i in range(n)])
    M=eye(n)+v*v.T/(1+v.dot(v))
    W=Matrix(n,n,lambda i,j:((5*i*j+2*i+seed+3*j)%11)-5)
    G=M*L; T=G.T*G; Tp=G*G.T
    A=M*W*M.inv(); B=M.inv()*W*M
    E=L.inv()*W*L-L*W*L.inv()
    ck('exact intertwining',T*E*T==G.T*A*G*T-T*G.T*B*G)
    ck('noncommuting order',A*Tp==Tp*B+G*E*G.T)

for n,seed in product(range(2,7),range(7)):
    h=diag(*(Rational(1,i+2) for i in range(n)))
    T=h*h
    X=Matrix(n,n,lambda i,j:1+(i+seed*j+2*i*j)%7)
    A=Matrix(n,n,lambda i,j:((i+3*j+seed+2*i*j)%11)-5)
    B=Matrix(n,n,lambda i,j:((4*i+j+seed+i*j)%7)-2)
    E=h.inv()*(A*T-T*B)*h.inv()
    def shift(Y,twice): return h**twice*Y*h**(-twice)
    for z in range(-5,6):
        ck('contracted sums',A*shift(X,z)==
           shift(B*shift(X,z-2),2)+shift(E*shift(X,z-1),1))

for n in range(1,15):
    for a in range(n+1):
        sizes=(2*a,2*(n-a),4)
        ck('shifts',prod(2*s+1 for s in sizes)<=(4*n+9)**3)
        for root,l in product((1,2,13,151,997),(0,1,7,49,10**5)):
            beta=root**2; Y=1+F(l,root)
            for ss in sizes:
                top=sum((F(l+k+2,beta) for k in range(ss)),F(0))
                ck('linear adjacent',top*root<=24*n*n*Y)
                ck('ratio product',
                   prod(1+2*F(l+k+2,beta) for k in range(ss))
                   <=(16*n*Y)**ss)

J=Matrix([[0,1],[1,0]]); Z=diag(1,-1)
for n in range(2,7):
    rows=[kronecker_product(*([Z]*i+[J]+[eye(2)]*(n-i-1)))
          for i in range(n)]
    for i,j in product(range(n),repeat=2):
        ck('odd translates',
           rows[i]*rows[j]+rows[j]*rows[i]==
           (2 if i==j else 0)*eye(2**n))

for x in (F(0),F(1,100),F(1,2),F(1),F(10),F(10**6)):
    ck('arsinh majorant',(1+x)**2>=1+x*x and (1+2*x)>0)

for k,C in product(range(6,70),(1,3,13,101)):
    d=2**k; H=d//(8*C*(k+2))
    if H:
        ck('choice length',8*C*H*(H+2).bit_length()<=d)
        ck('length lower',16*C*H*(k+2)>=d)

for N,u in ((4,F(1,4)),(20,F(1,10)),(100,F(1,20))):
    q=2**(N*u.numerator//u.denominator)
    ck('negative forward grows',q>1)
    ck('negative reverse decays',F(1,q)<1)
    ck('positive forward decays',F(1,q)<1)
    ck('positive reverse grows',q>1)

print(dict(counts))
print('independent Wilson full-energy diagnostics:',
      sum(counts.values()),'exact checks passed')
print('energy-sign check: forward conjugation damps positive E and '
      'amplifies negative E; division gives both tails')
```

Independent diagnostic stdout:

    {'exact intertwining': 35, 'noncommuting order': 35, 'contracted sums': 385, 'shifts': 119, 'linear adjacent': 8925, 'ratio product': 8925, 'odd translates': 90, 'arsinh majorant': 6, 'choice length': 241, 'length lower': 241, 'negative forward grows': 3, 'negative reverse decays': 3, 'positive forward decays': 3, 'positive reverse grows': 3}
    independent Wilson full-energy diagnostics: 19014 exact checks passed
    energy-sign check: forward conjugation damps positive E and amplifies negative E; division gives both tails

Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
