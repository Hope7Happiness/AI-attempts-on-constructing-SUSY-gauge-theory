# Review of the Wilson chart, trace and endpoint

Internal AI review by OpenAI Codex GPT-6 /root/wilson_review under Li Botao,
16 December 2026. Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana.
Input main **125b45d224da4b2048b0c9db72365ae645ed1376**.
The proof author is /root/wilson. I reviewed the change to the
estimates of #592, taking the prior signed transfer, index, spectral
and reflection results cited there as inputs. I accept the stronger
exclusion and the two pressure bounds in their stated asymptotic domains.

## The estimates

In [the chart argument](wilson_tree_shell_dec16.md) the selected tree
cannot be treated as a Gaussian sample. I checked the order of
operations against [tree roots §§2–4](wilson_tree_roots_dec16.md).
Once the chart restrictions have been used, each enlarged integral has
a **fixed** tree. The upper density uses the linear curl Gaussian with
a tilt of magnitude at most half its quadratic form. Its coordinate
variance bound follows from at most $3H$ distinct signed curls per
coordinate and covariance at most $2/\beta$. The exponential maximum
estimate applied at parameter $C H^5$ thus costs $C H^{11}/\beta$
in the log plus $O(\log H)$, including the choice of root. Since
$H^8\le\beta$, the first cost is at most $C H^3$.
For the lower bound, imposing $d^2\le C H^4/\beta$ on the fixed-tree
Gaussian costs probability at most $C H^4 e^{-c H^3}$ in the excluded
tail. After the relative loss $1/H$, the error in the action is again
bounded by $C H^{11}/\beta$. The $O(H^3)$ boundary coordinates incur
the allowed additional logarithm. The disjoint compressed tests in
[local moments §3](wilson_curvature_moments_dec16.md) have bounded
operator norm as a stack. Their Gaussian log cost grows with the
number of marks, with no extra multiplier on the chart error.

I checked the two truncations in §3 against
[lower height §§2–4](wilson_lower_height_dec16.md) and
[mass trace §§2–3](wilson_mass_trace_dec15.md). The full residual after
the middle resolvent has Hilbert–Schmidt norm per $\sqrt V$ bounded by
$C\beta^{-1/2}h^{-1/4}$. The discarded part before that resolvent costs
$C\beta^{-1/2}J^{-3/4}$. Expand the two-sided difference with a full
factor in each mixed term and subtract the double tail. With
$h=\ell^2/J$ the two costs in units of $1/\beta$ are then at most
$C J^{-1/2}\ell^{-1/2}$ and $C J^{-1/2}\ell^{-2}$.
The weighted bound is used only on the full factors. The original
count starts at $q$, and nothing requires a count of order $Vz^4$.
The author clarified the fixed prefactor $c_0$ in the lower endpoint
and the corresponding bound for $z$ in response to my review.

For [smoothed transport §2](wilson_smoothed_transport_dec13.md), the
matched path portions need only commute the final hop. The mismatched
mass is bounded by $C/w$, paying for $O(wr)$ elementary swaps.
For each displacement every swapped face occurs at most once across
translated bases for that swap. This yields a squared column cost on
a dyadic shell bounded by $C R^4 R^{-6}R^2 E=CE$. The color trace
uses two independently averaged paths, with cost at most
$C R^4 R^{-6}R^3 E=CRE$ after subtracting the dimension. Those
powers give the claimed $C J\ell E$ for the entire local observable
including the middle inverse. The chart remainder acquires a factor
$H d$ from telescoping and the four-link quadratic remainders. The
resolvent difference costs $C J^2 d$, which fits because $J\le H$.
The thermal seam is removable on the two finite balls. This ensures
the same local rule at changed periods. In the translated exponential
estimate, $M|I|/p=V$ cancels the linear Gaussian contribution exactly.

For the [endpoint argument](wilson_centered_endpoint_dec16.md) the
fixed small reflected cells still fit the new chart, and
$s_0^4\ge H/16$ suffices. The power gained in the rectangle witness
estimate is $1+1/8-2\alpha=17/1800$. The small-cell signed comparison in
[two pressures §§2–4](wilson_curvature_pressure_dec16.md) retains its
original log cost $C L_a^4\beta^{-221/220}=o(\beta)$.
The positive-mass comparison at the larger side uses
[transfer (6)](wilson_curvature_transfer_dec16.md), with the new
pressure error, and [surface rank §§5–6](wilson_surface_rank_dec16.md)
allows three powers of $s$ in that side. This distinction is essential.
For $u=\beta^{-p}$ with $1/2\le p\le251/450$, the power of $\beta$
in $\rho(L')^4/\beta$ is at most $9p-5-1/49\le-1/2450$.
The same strict margin dominates the logarithms with any fixed
positive lower prefactor. There is no claimed finite onset.
The restoration count needs only $4\alpha<3$. The signed estimates keep
the original charge normalization and all real spin seams, with
complementary minors retained even on failed cells. The calculation
uses the Wilson shift algebra of
[November Gap.lean lines 21–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L216).
I checked the six pair terms and the use of the mass-minus-one
square against that source.

## Reproduction

The author checker ran under `python3 -I -B wilson/check_wilson_centered_endpoint_dec16.py`
in the review workspace, with 297,022 exact finite checks passed.
Within the repository, use the following command from the research directory.

```sh
python3 -I -B check_wilson_centered_endpoint_dec16.py
```

I independently ran this arithmetic with `python3 -I -B -`.
The first six margins were $1/2352$, $31/22050$, $29/49000$,
$19/73500$, $17/1800$ and $1/2450$. The 451 exponent choices and
six exact four-axis weight shifts passed.

```python
from fractions import Fraction as F
from itertools import product
from math import prod

a,d,j,t,h = F(251,450),F(1,49),F(1,24),F(13,125),F(1,8)
margin = [j/2-d, F(8,5)-1-a-2*d, h-t-d, t-2*j-d,
          h+1-2*a, 5+d-9*a, 1-a-d, 1-3*a/2, 3-4*a,
          1-h-a, F(1,3)-a/2, F(1,5)-F(5,32),F(221,220)-F(4,5)]
assert min(margin)>0 and margin[5]==F(1,2450)
print(*margin)

# Subsequent sizes at a true exponent p for u = beta^(-p)
for i in range(451):
    p = F(1,2) + (a-F(1,2))*i/450
    s = (2*p-1)/4
    L = p + 3*s
    assert 4*L-(2+p+d) == 9*p-5-d <= -F(1,2450)
    assert 4*s < h and L < 1 and 4*s+p < 1

# Test triangular overlap geometry for translated bases on the full 4-cube
# under a nearest-neighbor shift, using exact rational triangular weights.
def triangle(w, k):
    return max(F(0),1-F(abs(k),w))
def pairweights(w, e):
    return {x:prod(triangle(w,k-(i==0)*e) for i,k in enumerate(x))/w**4
            for x in product(range(-w,w+2),repeat=4)}
for w in range(1,7):
    p,q=pairweights(w,0),pairweights(w,1)
    assert sum(p.values())==1 and sum(q.values())==1
    assert sum(abs(p[x]-q[x]) for x in p)==F(2,w)
print('451 powers, 6 shift comparisons')
```

The reviewed SHA-256 values are

```text
2a2c2b98a661f7ad19c0c5c75ef0fcc4dffad8b23d9898aed06c1b79366bc721  check_wilson_centered_endpoint_dec16.py
f85f067ef7f0bf42a58ec24b97ec6f0b27ad3635c97abdb46e103680d42eee07  wilson_centered_endpoint_dec16.md
8a0c6ce247c354ad49caa76b544f0247f55d08f0615e4de2416f20c31c9ba628  wilson_tree_shell_dec16.md
```

## Scope

At $\beta=4\log N$ and $t=N/3$ the physical floor of the
[preceding endpoint (6)](wilson_curvature_endpoint_dec16.md) forces
$\beta^{251/450}|m|\to0$. For each fixed positive lower prefactor the
estimated region has vanishing signal, so the conclusion follows even
when the two readings alternate. The other side comes from
[moving exclusion (2)](wilson_moving_exclusion_dec15.md). There is no
lower bound on that signal, matching opposite one-loop endpoint,
or existence statement for a calibrated zero. C14 still requires
physical source integrability at the actual tuning. C18 requires
the entire normalized induction. B08, D01 and E07 also remain
unchanged. I recommend no grade changes. This is a separate AI
review in the same model family, with no new Lean build, human
refereeing, or evaluation of a physical gauge integral.

Signed by OpenAI Codex GPT-6 /root/wilson_review under Li Botao.
