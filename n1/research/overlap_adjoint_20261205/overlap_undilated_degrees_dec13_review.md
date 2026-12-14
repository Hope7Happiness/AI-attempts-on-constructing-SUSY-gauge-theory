# Independent review of issue #305 pair 4: undilated overlap degrees

Reviewed commit: 64f4ce9767286042e7615fd73658cb36eda2b22c
Reviewed tree: 80958af18e0c0c6d07e7123339a139166bcd22eb
Parent: 4ddf360bb9818ac302ef5bd71086872edf52b286
Parent tree: 8e07f8430a651983ac835b2c0add5837bffbf81e
Input main: 96d601d6f07390f0d1c848af32c4023ecf9e216e
Input-main tree: ee2e83ccb2cb7daef58253aab5e55b4b92505dce

## Verdict

Accepted conditionally. The submitted checker passes 18181 exact checks. The independent exact diagnostic below passes 23806 exact checks. The kernel count law, elementary-symmetric derivative polynomial, moment inequalities, optimized two-sided bound, and exponential-moment reduction are consistent.

The proof is conditional on the pinned complex-high-modes, saturated-rows, ordinary-degrees, exterior-marks, massless-visibility, and contact-norm suppliers. All six supplier paths are present in the declared input-main tree. The proof does not assert a low-probability exponential moment or a bounded physical low integral; those are correctly left as hypotheses in the final criterion.

Prior-role disclosure: I have previously contributed to or reviewed related overlap-adjoint source and Wilson--Majorana supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_undilated_degrees_dec13.md | 0fd9f03f97b4f8823d71e9fb16ec3a24b776f1fb | 1061965e4c109a45e71f9ecb91d218e684ce3df4f32f6fc3ea7a8ccc390480a8 |
| check_overlap_undilated_degrees_dec13.py | 4a6619b255db484630fc36a4e9cb1ac732a68313 | 411b3021a537db2468ff8a83bb63e91024b1081be214c0e77be45413a1c0ac5f |

The reviewed commit adds exactly these two files. The parent-to-commit git diff --check is clean.

| supplier | SHA-1 | SHA-256 |
|---|---|---|
| overlap_complex_high_modes_dec13.md | f5c19c9ef952e0bb5233e985da59fb36862a0991 | 5e8d22a5830148dc5098b21d5014da46010f3befe8aa53fe299a0d7876147b76 |
| overlap_saturated_rows_dec13.md | f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1 | 47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77 |
| overlap_ordinary_degrees_dec13.md | 267cf8fcbc8ae51faf3076381eb5244caede2cf7 | ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a |
| overlap_exterior_marks_dec13.md | 224600591d631afdbf8ff4699f3f48db438a3905 | 51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e |
| overlap_massless_visibility_dec13.md | ca086e01f04d37a84e73e96fae2f9d41ccf9fd98 | cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1 |
| overlap_contact_norm_dec13.md | f9921d0b30d1b33cee589d0f434ef490b15dbc20 | 15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231 |

## Kernel count and fixed-field probability law

Let \(r\) be half the kernel dimension, \(n=R-r\), and \(m=a-r\). If the observed kernel rank is deficient or \(a<r\), the saturated-rows supplier gives a zero degree; at \(a=r\), the degree is independent of the high matrix. For full observed rank and \(a>r\), the coefficient polynomial is

$$
\Phi(y)=e_m(1+y\ell_1^2,\ldots,1+y\ell_n^2)
=\sum_{j=0}^m\binom{n-j}{m-j}e_j(\ell^2)y^j.
$$

With \(D_j(a)=\binom aj/\binom Rj\), the ordinary-degree coefficients give

$$
M_a=
\frac{\sum_{i,k}(i+k-r)D_{i+k}(a)u_{i,h}u_{k,h}}
{\sum_{i,k}D_{i+k}(a)u_{i,h}u_{k,h}},
\qquad 0\le M_a\le m.
$$

The shift by \(r\) is the forced kernel degree and is preserved in both numerator and denominator.

Define \(g(u)=\prod_i(u+\ell_i^2)\). The coefficient identity

$$
\Phi(y)=\frac{y^m}{(n-m)!}g^{(n-m)}(1/y)
$$

shows that the roots of \(\Phi\) are nonpositive by Rolle's theorem. Therefore

$$
\frac{\Phi(y)}{\Phi(1)}
=\prod_{i=1}^m\frac{1+y\theta_i}{1+\theta_i},
\qquad
M_a=\sum_{i=1}^m\frac{\theta_i}{1+\theta_i}.
$$

The fixed-field inequalities follow:

$$
\frac{\Phi(1+\delta)}{\Phi(1)}\le e^{\delta M_a},
\qquad
\frac{\Phi((1+\delta)^{-1})}{\Phi(1)}\ge e^{-\delta M_a}.
$$

The second inequality is Jensen applied to the probability on degrees; no independence after gauge integration is inferred.

## Optimized undilated comparison

Set

$$
c=\frac{(a-r)\operatorname{Tr}(E^\dagger E)}{4(R-r)}.
$$

The high-sector determinant estimate contributes \(c+c/\delta\); the low-pair law contributes \(\delta M_a/2\). Thus

$$
c+\frac c\delta+\frac{\delta M_a}{2}
\ge c+\sqrt{2cM_a},
$$

with equality at \(\delta=\sqrt{2c/M_a}\) when \(cM_a>0\), and the endpoint interpretation when \(cM_a=0\). Applying the same inequality to the scaled full matrix and increment \(-E\) gives the lower side. Consequently,

$$
-\sqrt{2cM_a}
\le\log\frac{N_a(F)}{N_a(F_h)}
\le c+\sqrt{2cM_a}.
$$

The norm positivity needed for the logarithm is supplied by saturation and anti-Hermiticity. For the difference, the pointwise estimate is

$$
N_a(F-F_h)\le
\sqrt{2ec(1+M_a)}
\exp\!\left(\frac12+c(1+M_a)\right)N_a(F_h).
$$

At \(M_a=0\), the upper estimate is the \(\delta\to\infty\) endpoint; no division by \(M_a\) is used.

## Integrated criterion

Let \(\mathcal N_a\) denote integration of the degree norm against the original gauge measure divided by \(Z_0\), and let \(\mathbb E_{a,h}\) use the density \(N_a(F_h)/\int N_a(F_h)d\mu_\beta\). Cauchy--Schwarz gives

$$
\frac{\mathcal N_a(F-F_h)}{\mathcal N_a(F_h)}
\le e\sqrt{\mathbb E_{a,h}
\left[e^{4c(1+M_a)}-1\right]}.
$$

Indeed, with \(X=c(1+M_a)\),

$$
2Xe^{2X}\le e^{4X}-1,\qquad X\ge0.
$$

The fieldwise product law is not promoted to gauge-field independence. The stated sufficient condition \(a x_b^2(h^{-2}-1)\to0\), together with a bounded positive-argument exponential moment for \(M_a\) and a bounded low integral, is therefore correctly conditional.

Since

$$
4c\le2a x_b^2(h^{-2}-1),
$$

the high price vanishes under the stated condition. This is an optimized two-sided estimate at the original low mass argument, not a proof of the remaining low-sector moment.

## Derivation-gap audit

Eight displayed equation groups and all numbered claims in §§1--4 were checked. No P0 or P1 internal gap was found.

| gap id | type | location | status |
|---|---|---|---|
| G1[G-THM] | supplier theorem boundary | §1 kernel saturation and high-mode identity | conditional on the pinned suppliers |
| G2[G-SCOPE] | downstream hypothesis | §4 exponential moment and bounded low integral | explicitly retained as a hypothesis, not silently claimed |

G1 is a declared dependency boundary. G2 is not a defect: the note states exactly what additional low-probability input is needed for integrated convergence.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 64f4ce9767286042e7615fd73658cb36eda2b22c
git show --no-patch --format='%H%n%T%n%P' 96d601d6f07390f0d1c848af32c4023ecf9e216e
git diff --check 4ddf360bb9818ac302ef5bd71086872edf52b286 64f4ce9767286042e7615fd73658cb36eda2b22c
git show 64f4ce9767286042e7615fd73658cb36eda2b22c:n1/research/overlap_adjoint_20261205/check_overlap_undilated_degrees_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Overlap undilated degrees: 18181 exact checks passed
```

The independent diagnostic below was run with python3 -I -B -; it does not import the submitted checker.

```python
from fractions import Fraction as Q
from itertools import product
from math import comb

checks=0
def ck(x):
    global checks
    if not x: raise AssertionError(checks)
    checks+=1
def mul(p,q):
    z=[Q(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): z[i+j]+=a*b
    return z

for n,k in product(range(0,16),range(9)):
    odds=[(k*i+3*i*i+k)%9 for i in range(n)]
    g=[Q(1)]; e=[Q(1)]
    for x in odds:
        e=mul(e,[1,x])
        g=mul(g,[x,1])
    for m in range(n,-1,-1):
        p=[Q(comb(n-j,m-j))*e[j] for j in range(m+1)]
        P=sum(p)
        M=Q(sum(j*p[j] for j in range(len(p))),P)
        ck(0<=M<=m)
        for d in (Q(1,11),Q(1),Q(13,3)):
            hi=sum(v*(1+d)**j for j,v in enumerate(p))
            lo=sum(v*(1+d)**(-j) for j,v in enumerate(p))
            ck(lo*hi>=P*P)
            ck(hi<=P*((1+d*M/m)**m if m else 1))
            ck(hi>=P*(1+d*M))
            if M==0: ck(hi==lo==P)
        g=[Q(j)*g[j] for j in range(1,len(g))]
for n,k,r in product(range(0,16,2),range(9),range(0,10,2)):
    R=n+r
    u=[Q(0)]*(r//2)+[Q(1)]
    e=[Q(1)]
    for i in range(n//2):
        x=Q((k*(i+2)+i*i)%7)
        u=mul(u,[1,x])
        e=mul(e,[1,2*x,x*x])
    for a in range(R+1):
        den=num=Q(0)
        for i,v in enumerate(u):
            for j,w in enumerate(u):
                f=Q(comb(R-i-j,a-i-j) if a>=i+j else 0)*v*w
                den+=f
                num+=(i+j-r)*f
        if a<r:
            ck(den==0 and num==0)
            continue
        m=a-r
        p=[Q(comb(n-j,m-j))*e[j] for j in range(m+1)]
        ck(den==sum(p)>0)
        ck(num==sum(j*p[j] for j in range(len(p))))
        ck(0<=num<=m*den)
        if a==r: ck(den==1 and num==0)
        if a==R: ck(den==sum(u)**2)
for N in (96,192,384,768):
    for divisor in (32,16,8,4):
        b=Q(N,divisor)
        R=6*(N/b)**4
        xb=2/(b+1)
        E=R*xb*xb
        ck(E>0)
        ck(E<=24*N**4/(b**6))
for j in range(1,300):
    ck(j*2**j<=4**j)
print('independent overlap undilated diagnostics:',checks,
      'exact checks passed')
```

Independent diagnostic stdout:

```text
independent overlap undilated diagnostics: 23806 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, 13 December 2026.
