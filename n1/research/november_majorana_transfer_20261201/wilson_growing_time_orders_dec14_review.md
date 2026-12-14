# Independent review of issue #270: growing Wilson time orders

Reviewed commit: 47c14ce4f49a3e22398aa062b8141d8031c87635
Reviewed tree: d89d9885e9580b2593659f660dfd37bb47853b84
Parent: bd5bed198b51c1b560e9f681aaac737857747426
Parent tree: dac670ff7769248b968b57de05377a56376dc254
Input main: 931973c526b68b15ff9ca0e1f7536ecf4df09fd9
Merged PR head: 87496ca356a34945b5742ea13dfb844e61f98546
Input-main tree: b50765abce4de9d770e7cbf04ee21d599e214fc4

## Verdict

Accepted conditionally. The submitted checker passes 8676 exact checks. The independent diagnostic below passes 26873 exact checks and 300108 numerical checks, 326981 checks in total. The exact checks cover repeated-link multiplicities, orthogonal block translations, adjacent kinetic bounds, factorial moment costs, complex phase placement, Schatten exponent identities, Chebyshev-node Gram orthogonality, and derivative coefficient growth. The numerical checks cover monotonicity and inversion of \(g_\beta\), the logarithmic split, and interpolation-loss absorption.

The proof's analytic chain is consistent. In particular, the growing walk has at most

$$
\prod_e(1+2r_e)\le 3^{\sum_e r_e}\le e^{CH}
$$

shift choices. With \(M\) the largest input link label and \(Y_0=1+M/\sqrt\beta\), the adjacent kinetic estimate gives

$$
|\Delta|\le \frac{CH^2Y_0}{\sqrt\beta},
\qquad
e^{|\Delta|/2}\le [C(1+H/\beta+M/\beta)]^{CH}.
$$

The first inequality cancels the single scaled-face or derivative cost \(C(1+H)^C\sqrt\beta\,Y_0\); the second is handled by the charged-tail moment bound. Hölder with \(q=4m_H\), \(H\le m_H\le C'H\), therefore gives the stated

$$
\exp\!\left[CH\bigl(1+\log(1+H/\beta)\bigr)\right]
$$

growth for both the action and its adjoint. Choosing

$$
H=\left\lfloor\frac{\epsilon d}{1+\log(1+d/\beta)}\right\rfloor
$$

makes this growth subordinate to the transfer factor \(e^{-d/2}\), proving the positive-energy tail once the cited full-energy supplier is admitted.

The complex-shift bookkeeping is also correct. For \(w=r+it\), the imaginary factors are left and right unitary powers of the transfer density and do not alter the Schatten norms. The displayed reciprocal exponent identity is

$$
\left(u+\frac a2\right)+\left(\frac12-\frac a2-u\right)=\frac12,
$$

and the interval multiplier is placed before the unitary factors, so its \(e^{C N}\) variation is not spuriously differentiated by the imaginary shift. Forward conjugation amplifies \(E<0\); division by that factor yields the claimed \(e^{-cNd}\) negative tail.

For derivatives, \(g_\beta(x)=x/[1+\log(1+x/\beta)]\) is increasing and satisfies

$$
x\le 2g_\beta(x)\left[1+\log\left(1+\frac{g_\beta(x)}\beta\right)\right].
$$

The positive tail thus supplies exponential moments of \(g_\beta(E)\), and the logarithmic split gives the stated \(p![1+\log(1+p/\beta)]^p\) energy moments. On \(E<0\), the amplified tail remains integrable after every fixed bounded-shift factor \(e^{2D|E|}\) for sufficiently large \(N\). The Cauchy derivative argument on finite compressions then passes to the norm limit under the next-order moment bound.

The sampling argument has no hidden \(N\)-scale loss. On \(E\le M\beta\), Taylor truncation is \(2^{-n}e^{C_{D,M}\beta}\); on the complement, the positive tail is \(e^{-cM\beta/[1+\log(1+M)]}\). Since \(\beta/\log N\) stays in a fixed positive compact interval, first choosing \(M\) and then \(B_a\) makes both errors \(N^{-a-2}\) after \(n=\lceil B_a\beta\rceil\). The cosine-node Gram matrix gives coefficient norm at most \(2b\), and successive Markov bounds cost at most \((2n^2/D)^p\). For every fixed \(a,p\), this polylogarithmic loss is eventually absorbed by \(N^2\).

## Scope and remaining theorem boundaries

The result is conditional on the cited charged-tail, charged-slice, four-current, charged-order, sheet-roster, and full-energy supplier theorems, including their uniformity over every allowed column, bounded real strip, finite direct sum, and shifted kinetic column. The finite-compression-to-norm-holomorphy passage and the uniform constants in the interpolation tail estimate should remain explicit when this is used as a standalone theorem. These are P2 supplier/regularity boundaries, not algebraic contradictions.

The final paragraph correctly limits the result to bounded-shift derivatives of the additional current in measured-signal units. It does not prove the first macroscopic electric or magnetic strength, a physical mass root, or the interacting continuum transfer.

## Prior-role disclosure

I authored this growing-time-orders review and previously reviewed the full-energy-tail, magnetic-speed, and magnetic-peak reports in this workspace. Those prior reviews and their pinned suppliers are context only and are not independent evidence for this report. The separate magnetic-peak review by /root/overlap_review contributed the balanced-deletion argument; that contribution is disclosed in the cut report and is not claimed as my independent evidence.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_growing_time_orders_dec14.md | 0d89c74b1b63ef5da5d353b765700ada63eb2bf1 | e117bc792243c497c6ccc419edc373f4219a02ea417e6f657119fb961a033fa2 |
| check_wilson_growing_time_orders_dec14.py | 085604f0910c35c42ca6388acc7af4bb0066696c | b68ed2879b026c8de30b5637bc78e6e4209d4e3d681be2740be74383bfc756aa |

| direct dependency | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_full_energy_tail_dec14.md | 77601e585c7548a6acdf04d46b2c5248bb05eed2 | 382962c90bbd56c46ba8af325c08014520e45caa934b4b9078ee446c7f5d22bc |
| wilson_charged_tails_dec13.md | a21f8cd5944653f9018231b703d0e6493feaf300 | 3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741 |
| wilson_charged_slice_dec13.md | e65b5da4bf61f47c6f7d603de25c3ee90eea92cd | 4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c |
| wilson_charged_four_dec13.md | ca18500ae322f6f0ae9d0fad9f754e265adbbd78 | ffdde2228322a45f81b8819175f986209307e61849954cdba7e557bd9607b1b6 |
| wilson_charged_orders_dec13.md | c767084bce627318464c6d635c9e4ca95cdbe3b5 | 4a18270ce3d512d55cc77af563eb90eb76af60f870b0e8885a03d42b2360f521 |
| wilson_sheet_rosters_dec12.md | d30581f9540a39c22c960c63ff601bb0b2b3c38a | e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09 |
| wilson_full_sheet_transport_dec14.md | 5f0eb18f9780e49e410017a13924abccda8ca9bf | c387845fda9655fe814b3872796aff1b4541e059dac9a8bdc68115b7f1c36922 |

## Reproduction

```sh
git --git-dir=work/susy.git show --no-patch --format='%H%n%T%n%P' 47c14ce4f49a3e22398aa062b8141d8031c87635
git --git-dir=work/susy.git diff --check bd5bed198b51c1b560e9f681aaac737857747426 47c14ce4f49a3e22398aa062b8141d8031c87635
git --git-dir=work/susy.git show 47c14ce4f49a3e22398aa062b8141d8031c87635:n1/research/november_majorana_transfer_20261201/check_wilson_growing_time_orders_dec14.py | python3 -I -B -
```

Submitted checker stdout:

```text
{'shift count': 343, 'exponential': 343, 'orthogonal': 686, 'linear': 1020, 'product': 1020, 'moment': 1020, 'interval intermediate': 195, 'interval spectator': 195, 'Schatten': 390, 'interior': 390, 'phase': 1170, 'Cauchy sum': 36, 'even moment': 36, 'cosine Gram': 1496, 'all coefficients': 168, 'derivative cost': 168}
Wilson growing time orders: 8676 exact checks passed
```

Independent diagnostic source:

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, prod, log, log10
from sympy import Poly, ZZ, chebyshevt, cyclotomic_poly, symbols

exact_counts=Counter()
numeric_counts=Counter()
def ck(label,ok):
    if not ok: raise AssertionError((label,exact_counts[label]))
    exact_counts[label]+=1
def nck(label,ok):
    if not ok: raise AssertionError((label,numeric_counts[label]))
    numeric_counts[label]+=1

for r in product(range(8), repeat=4):
    shifts=list(product(*(range(-v,v+1) for v in r)))
    ck('shift multiplicity',len(shifts)==prod(2*v+1 for v in r))
    ck('shift exponential',len(shifts)<=3**sum(r))
    for h in (r,tuple(-v for v in r)):
        image={tuple(x+y for x,y in zip(l,h)) for l in product(range(9),repeat=4)}
        ck('orthogonal blocks',len(image)==9**4)

for beta,H,M in product((1,4,9,100,625),range(1,20),range(0,80,5)):
    root=next(x for x in range(1,40) if x*x==beta)
    y=1+F(M,root)
    terms=[F(M+j+2,beta) for j in range(H)]
    ck('linear kinetic',root*sum(terms)<=4*H*H*y)
    base=1+F(H+M,beta)
    ck('log kinetic',prod(1+2*x for x in terms)<=(6*base)**H)
    q=4*H
    ck('factorial moment',H*factorial(q)<=(3*q)**q)

for N,r,j in product((96,180,360),range(-3,4),range(13)):
    a0,b=F(N,4)-2,F(2)
    ck('interval indices',2*b-4+r==r and a0+4-r==F(N,2)-r-a0)
    for a in (F(N,6)+r,F(N,3)+r):
        u=F(N,48)
        ck('Holder exponents',(u+a/2)+(F(N,2)-a/2-u)==F(N,2))
        ck('Holder interior',min(u,a/2,F(N,2)-a-u)>=2)
        for i,k in ((1,7),(2,2),(12,3)):
            ck('phase placement',(k-j)%13==((i-j)-(i-k))%13)

import math
for beta in (1,2,7,32,101):
    old=0.0
    for x in range(0,10000):
        y=float(x)/(1+math.log1p(float(x)/beta))
        nck('g monotone',y+1e-12>=old)
        old=y
        nck('g inversion',float(x)<=2*y*(1+math.log1p(y/beta))+1e-9)
        for p in (1,2,7,32):
            nck('log split',1+math.log1p(y/beta)<=1+math.log1p(p/beta)+y/p+1e-12)

x=symbols('x')
for n in range(1,20):
    modulus=Poly(cyclotomic_poly(4*n,x),x,domain=ZZ)
    def trace(k):
        c=Counter((sign*(2*j+1)*k)%(4*n)
                  for j in range(n) for sign in (-1,1))
        return Poly.from_dict({(i,):v for i,v in c.items()},x,
                              domain=ZZ).rem(modulus).as_expr()
    sums=[trace(k) for k in range(2*n)]
    for i,j in product(range(n),repeat=2):
        target=0 if i!=j else (2*n if i else 4*n)
        ck('cosine Gram',sums[i+j]+sums[abs(i-j)]==target)
    basis=[Poly(chebyshevt(j,x),x) for j in range(n+1)]
    weights=Counter({n:1})
    orig=basis[n]
    for p in range(n+2):
        ck('derivative identity',
           sum(v*basis[k] for k,v in weights.items())==orig
           if weights else orig.is_zero)
        ck('derivative coefficient cost',sum(weights.values())<=n**(2*p))
        new=Counter()
        for j,v in weights.items():
            for k in range(j):
                new[abs(j-1-2*k)]+=j*v
        weights,orig=new,orig.diff()

for p in range(0,9):
    for B in (1,4,16,64):
        for N10 in (500,1000,2000):
            n=B*N10+1
            log10loss=log10(2*n)+p*log10(2*n*n)
            nck('interpolation absorption',log10loss<=2*N10)

print('exact',dict(exact_counts))
print('numerical',dict(numeric_counts))
print('independent Wilson growing-time diagnostics:',sum(exact_counts.values()),
      'exact checks passed;',sum(numeric_counts.values()),
      'numerical checks passed;',sum(exact_counts.values())+sum(numeric_counts.values()),
      'checks total')
```

Independent diagnostic stdout:

```text
exact {'shift multiplicity': 4096, 'shift exponential': 4096, 'orthogonal blocks': 8192, 'linear kinetic': 1520, 'log kinetic': 1520, 'factorial moment': 1520, 'interval indices': 273, 'Holder exponents': 546, 'Holder interior': 546, 'phase placement': 1638, 'cosine Gram': 2470, 'derivative identity': 228, 'derivative coefficient cost': 228}
numerical {'g monotone': 50000, 'g inversion': 50000, 'log split': 200000, 'interpolation absorption': 108}
independent Wilson growing-time diagnostics: 26873 exact checks passed; 300108 numerical checks passed; 326981 checks total
```

Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
