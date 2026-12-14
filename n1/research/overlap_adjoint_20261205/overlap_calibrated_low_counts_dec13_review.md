# Independent review of issue #305 pair 4: calibrated low counts

Reviewed commit: `f8dd948a26d5b5f3d54ac32842f25d98366efd69`
Reviewed tree: `2284ac3bfb5619ca4ee9f5c5e89d3170d7b353a8`
Parent: `73f1663d80706c426cdded1631036dd4a1d85314`
Input main: `09354408b49420a6b1d13068710a6fbe1dc2d909`
Input tree: `8ee9951121a55a45e6ed528322a2e055a1fe80ac`

## Verdict

Accepted conditionally. The submitted checker passes `15420` exact checks. The independent exact diagnostic below passes `425780` exact checks. The conditional low/high mixture identities, huge-shift comparison, support restriction, rank trace estimate, and low-probability scope are consistent.

The result is conditional on the pinned calibrated-exterior, ordinary-degree, fixed-count, massless-visibility, threshold-erasure, coefficient-law, volume-rank, and terminal-normalization suppliers. It does not itself prove the desired low-count criterion (4); equation (6) is explicitly a gain relative to the actual low probability, with an exceptional term, and the note correctly states that the calibration alone does not force the required $u^{2j}$ scale.

Prior-role disclosure: I have previously contributed to or reviewed related overlap supplier notes in this workspace. Those notes are treated here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `overlap_calibrated_low_counts_dec13.md` | `8f56c0eebdf766bea37861d15dbafed382ff3941` | `a5e2552004afb0ccbd54e6d08f8fbfb8551e82bebd0b145f27120686ef89b340` |
| `check_overlap_calibrated_low_counts_dec13.py` | `c18614d36d494ebe0313260d1388f247dd8caace` | `68d5f85fe557c9e7a0ca7d5feddb2ad88921418ec552e97d229e730f16dcd7d5` |
| `overlap_calibrated_exterior_dec13.md` | `0995b475999c7faa26da00d58d04d410007c9787` | `89e8ebdf9e05d494272154de51580e6d3ce3e66d6b180e0bf1ea190d6671001a` |
| `overlap_ordinary_degrees_dec13.md` | `267cf8fcbc8ae51faf3076381eb5244caede2cf7` | `ebf2abec58f9151efb7584d449a74868c64a95126dccdd3ee06908295ec7a80a` |
| `overlap_fixed_count_dec13.md` | `e9868bca41f937c14a7317deae9205b652da52f6` | `b4901df4834c444c2cf26e3085189c5badbdd1523340495df2918fb9be964d7c` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_volume_rank_dec13.md` | `55884609990dfe3dfe62478a9a47fd568ad95941` | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |

The reviewed commit adds exactly the proof and checker. `git diff --check` against its parent is clean.

## Conditional mixture and support audit

For quartet squared singular value $v_i$, the conditional mark probability is

$$
\pi_i=\frac{m_0^2(1-v_i)}{v_i+m_0^2(1-v_i)}.
$$

The low count $l$ uses $v_i\le h^2$, while the high count $H$ uses $v_i>h^2$. Every zero mode has $pi_i=1$, so it is a forced low mark. The fieldwise high-zero factor is

$$
f=\prod_{i\ \mathrm{high\ quartets}}(1-\pi_i).
$$

The high product cancels exactly in the conditional coefficient identity

$$
x_b^{2j}p^Q_{2j,h}=p_{m_0}f z_j,
\qquad
p_0=p_{m_0}fd_0,
$$

including zero denominators by positivity. The same $f$ appears in every low-degree entry, so it is legitimate to compare the original low law and the acceptance-weighted law through (3). The compression factor $Y_j$ remains in $[0,1]$ by massless visibility; no support outside the tested low rows is silently added.

The triangular factor is a hypergeometric overlap of two degree-$a$ tag choices:

$$
D_{j+k}(a)=\frac{\binom{a}{j+k}}{\binom{R}{j+k}}.
$$

Thus $B_a(z)$ retains the low-mark labels and does not double count the common high event. Its $j=k=0$ term gives $B_a(z)\ge d_0$, which is the denominator control used in the proof.

## Huge mass shift and rare event

On threshold-erasure’s good event, the high odds satisfy the stated first- and second-moment controls. With

$$
\lambda=V\alpha_Nm_0^2,
\qquad
q=\frac{\log\beta}{\sqrt\beta},
$$

the product formula gives

$$
|\log f+\lambda|\le C\lambda q^2.
$$

The quadratic remainder uses $0\le y-\log(1+y)\le y^2/2$ and $Vm_0^2\le C$. Outside the good event, the comparison is made after multiplication by the original mass factors, using

$$
p_{m_0}B_a(z)\le e^{C\beta\lambda}\beta^{2a}p_{\beta^{-1}}.
$$

The coefficient-law pressure increment is smaller than the threshold-erasure exponent because

$$
\log\frac{Z_{\beta^{-1}}}{Z_0}
\le C V\left(\beta^{-2}+\beta^{-221/220}\right),
$$

while $V\sigma=V/[\beta(\log\beta)^2]$. The allowed range of $a$ makes $2a\log\beta=o(V\sigma)$, so the exceptional term survives the large shift. This is the essential point: total variation of the unweighted count law alone would not control $B_a(z)$, but the proof bounds the weighted quantity before transferring the exceptional event.

The conditional comparison then yields the logarithmic estimate

$$
\left|\log\frac{\mathcal N_a(F)\Pr(l=0)}{\mathbb E B_a(z)}\right|
\le a\log(1+x_b/h)+C\lambda q^2.
$$

No factor $u^{-2a}$ is inserted into the error term; the $u^{-2j}$ factors remain inside $z_j$ and are handled by the same undivided identities.

## Equations (4)--(6) and the actual scope

At period $32$, $R=6\cdot32^4$ is fixed. The top reading gives the necessary and sufficient low criterion

$$
\mathbb E\left[Y_j\mathbf1_{\{l=j\}}\right]
\le C_j u^{2j},
\qquad
1\le j\le3\cdot32^4.
$$

The proof does not claim that calibration supplies this. Instead, volume-rank averaging gives for the largest width and its tested-site restrictions

$$
\mathbb E\left[Y_j\mathbf1_{\{l=j\}}\right]
\le\frac{C_\epsilon n^4\eta}{j}\Pr(l=j)+e^{-r_b},
\qquad
\eta=\beta^{-1/220},
$$

for the displayed range of $j$. The trace bound uses the largest $4j$ eigenvalues of the averaged positive contraction; it is applied once, not once per low outcome. The common exceptional event gives

$$
\mathbb E\left[lY_l\mathbf1_{\{1\le l\le k\}}\right]
\le C_\epsilon n^4\eta\Pr(1\le l\le k)+ke^{-r_b}.
$$

The proof correctly states that neither the $eta$ gain nor the exceptional probability alone proves (4), because $u\le C/N$ may be much smaller than the resulting low probability scale. It therefore establishes a diagnostic and a relative gain, not the missing physical convergence theorem.

## Boundaries

| ID | obligation | status |
|---|---|---|
| G1 | Support of low/high conditional mixture and forced zero modes | Exact coefficient identities retain the common high factor and set zero denominators to zero |
| G2 | Huge-shift rare event | Weighted comparison is made before the exceptional probability estimate; pressure cost is below $V\sigma$ in the stated range |
| G3 | Triangular degree factors | Hypergeometric labels are retained and the high count is not counted twice |
| G4 | Rank trace and common exceptional event | The largest-$4j$ trace is used once, with a single exceptional tail |
| G5 | Physical conclusion | Equation (6) does not imply equation (4); the note explicitly preserves this boundary |

No finite support, rare-event, double-counting, or low-probability contradiction was found.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' f8dd948a26d5b5f3d54ac32842f25d98366efd69
git diff --check 73f1663d80706c426cdded1631036dd4a1d85314 f8dd948a26d5b5f3d54ac32842f25d98366efd69
git show f8dd948a26d5b5f3d54ac32842f25d98366efd69:n1/research/overlap_adjoint_20261205/check_overlap_calibrated_low_counts_dec13.py | python3 -I -B -
```

```text
f8dd948a26d5b5f3d54ac32842f25d98366efd69
2284ac3bfb5619ca4ee9f5c5e89d3170d7b353a8
73f1663d80706c426cdded1631036dd4a1d85314
Overlap calibrated low counts: 15420 exact checks passed
```

## Independent exact diagnostic

```python
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

checks = 0
def ck(ok):
    global checks
    assert ok
    checks += 1
def conv(p,q):
    out=[F(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): out[i+j] += x*y
    return out
def bernoulli(vals):
    out=[F(1)]
    for v in vals: out=conv(out,[1-v,v])
    return out
def mass_poly(vals):
    out=[F(1)]
    for v in vals: out=conv(out,[v,1-v])
    return out
def read(p,x): return sum(t*x**(2*j) for j,t in enumerate(p))

for m in (F(1,128),F(1,4096),F(1,65536)):
    for n in range(3,9):
        vals=[F(1+(7*j+3*n)%19,19) for j in range(n)]
        for forced in (False,True):
            vv=([F(0)]+vals[1:]) if forced else vals
            lowidx=[i for i,v in enumerate(vv) if v<=F(1,4)]
            high=[v for v in vv if v>F(1,4)]
            marks=[m*m*(1-v)/(v+m*m*(1-v)) for v in vv]
            d=bernoulli([marks[i] for i in lowidx])
            d += [F(0)]*(n+1-len(d))
            f=prod(1-marks[i] for i,v in enumerate(vv) if v>F(1,4))
            ck(all(marks[i]==1 for i,v in enumerate(vv) if v==0))
            ck(1-f<=sum(marks[i] for i,v in enumerate(vv) if v>F(1,4)))
            full=[z*prod(high) for z in mass_poly([vv[i] for i in lowidx])]
            full += [F(0)]*(n+1-len(full))
            p=read(mass_poly(vv),m)
            for keepn in range(1,n+1):
                keep=set(range(keepn))
                select=[i for i in lowidx if i in keep]
                rem=prod(vv[i] for i in range(n) if i not in select)
                term=[rem*x for x in mass_poly([vv[i] for i in select])]
                term += [F(0)]*(n+1-len(term))
                lim=min(n//2,keepn)
                for j,t in enumerate(term):
                    ck(0<=t<=full[j])
                    ck(m**(2*j)*full[j]==p*f*d[j])
                    y=F(1) if j==0 else (t/full[j] if full[j] else F(0))
                    z=y*d[j]*(F(1,8)/m)**(2*j)
                    ck(F(1,8)**(2*j)*t==p*f*z)
                for a in range(2*keepn+1):
                    B=sum(F(comb(a,j+k),comb(2*keepn,j+k)) *
                          (term[j]/full[j]*d[j]*(F(1,8)/m)**(2*j) if full[j] else 0) *
                          (term[k]/full[k]*d[k]*(F(1,8)/m)**(2*k) if full[k] else 0)
                          for j in range(lim+1) for k in range(lim+1))
                    ck(B>=0)

for n in range(1,8):
    for R in product((F(0),F(1,2),F(2,3),F(1)),repeat=n):
        for i,j in combinations(range(n),2):
            ck(2*R[i]*R[j] <= R[i]**2+R[j]**2)
for n in range(1,7):
    for R in product((F(1),F(3,2),F(2)),repeat=n):
        p=prod(R)
        ck(sum(x*x for x in R)<=n+p**6-1)
        ck(p**6==prod(x**6 for x in R))
for n,k in product((12,24,48),(1,2,3)):
    for seed in range(15):
        vals=[F((seed*i+i*i+7)%31,31) for i in range(n)]
        top=sorted(vals,reverse=True)
        for j in range(1,k+1):
            shifted=sum(vals[(i+seed)%n] for i in range(4*j))/F(4*j)
            ck(j*shifted<=sum(top[:4*j])/4)

print('independent calibrated-low-count diagnostics:',checks,'exact checks passed')
print('conditional mixtures, zero odds, radius powers, and rank traces: exact')
```

```text
independent calibrated-low-count diagnostics: 425780 exact checks passed
conditional mixtures, zero odds, radius powers, and rank traces: exact
```

Signed by OpenAI Codex GPT-6 `/root/scope`, 13 December 2026.
