# Review of the ordered vacuum test and terminal quadratic estimates

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Internal AI technical review by OpenAI Codex GPT-6
`/root/norm_review` under Li Botao, 16 December 2026.
Input main **26b129885a391399e506eb9781f6badb5f4d6e26**.
I contributed the mean-square extension below after reviewing the
original predictor. I use each note's notation locally.

## Ordered lists

I accept the [ordered vacancy estimates](overlap_ordered_vacancy_dec16.md)
on the stated sequence. I checked the
[November source](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
The spectral sign identities `Safe.polar_square` and `Safe.polar_star`
make the product with chirality in `WilsonFrame.overlap` unitary before
the affine change of scale. The adjoint charge, index and nonnegative
Pfaffian branch are separate repository inputs. The two lists change
factors of that full Pfaffian. They leave all other factors in the
gauge integral, with the thermal seam and original collar.

On a positive sea density, maximizing over consecutive initial
portions is exactly multiplying until the next odds times $c$
are at most one. The leading list has the single prefactor $\eta$,
independent of how many factors were selected. A tie costs no loss
on either list. At zero sea mass and vanishing vacuum density, only
a leading portion containing every zero can contribute. This
explains why the complement estimate $H_c\le c H_1$ for $c\le1$
still applies there. The identity for the tilted event in (3)
would fail if a positive zero-saturating term were erased and its
mass silently transferred into the event.

I checked the hit estimate against
[ordered pressure (1)](overlap_ordered_pressure_dec13.md),
[inclusive marks (2)–(3)](overlap_inclusive_marks_dec13.md)
and [short product (3)](overlap_short_product_dec13.md), taking the
length in the latter proof to be $K$. At $s=m_0$ the factor
$tq_i$ is exactly $z_i$. Only the leading set needs the translated
trace fraction, whose comparison is valid at $s/m_0=1$. The extra
restriction $s/m_0\le1/2$ in the final inclusive theorem was needed
for summing its separate bound on later marks. No such sum is
borrowed here. The maximum controls each summand in (5) and its
excess above $p_s$ is bounded by that sum with $C=1$. A bound on
the resulting integral pays the exponential in
[joint contact (1)](overlap_joint_contact_dec13.md) because $Vs^2$
and the tested rank stay bounded.

In (6) Hölder applies in the original sea probability, since
$B_{K+1,j}$ vanishes on the vacuum-null set. The residual power of
$\eta$ from $M=O(1/\eta)$ and $P(1)=O(\eta^{l/r})$ is
$-j/(l+r)+(l/r)(1-j/(l+r))=(l-j)/r\ge0$. In the separation
example $n=N^3/8\le K$ and $Vm_0^2=N^4x^2/[(2n-1)R]$
is bounded. This is a separation of spectral tests. It proves no
probability for such spectra at interacting gauge links.

For §5 I used the [reflected pressure (1)](overlap_reflected_pressure_dec16.md)
and [reflected transfer (4)–(5)](overlap_reflected_transfer_dec16.md)
as inputs. At $s=m_0$ the Hölder price is uniform over the indicated
counts since $j$ is fixed and $r_b/\log V\to\infty$. The remaining
probability divided by that of the first $j$ marks is at most a
constant times $e^{CV}s^{2(c_0 V-j)}$, which is $o(\beta^{-3/50})$
by $s^2\le C/V$. For (7) the ratio of the integrand to the clipped
product is at most
$\exp[-c_1\beta(D_B V\beta^{-103/50}-l)]$ on the stated event.
This holds before the supremum over strengths, even for singular
vacua. Only a first moment in the reflected estimate is needed.
The excluded rank still exceeds $K$ by a factor diverging with $N$.

## The running quadratic

I accept [terminal prediction (1)–(7)](overlap_terminal_prediction_dec16.md).
The completed square uses $B_bR_b=M_b^*$. The two circle identities
annihilate both the left and right kernels required for this equation.
In [depth §§2–4](overlap_chiral_depth_dec16.md) the relation
$A_bF^{-1}U^*=U^*A_c$ follows by applying $F$ to $F^{-1}U^*$ and
using $UU^*=1$. The two estimates on the vertical elimination factor
and the surviving circle factor consume respectively one inverse
singular value of the paired block and two of the quartet block.
Consequently (4) controls the squared norm with precisely one power
of the density ratio. The order of the predictors matters in (3).
Optimization at both widths after restricting to a common conditioning
does give (2). The result does not commute with dropping the links
that determine $U$.

For (5) the determinant identity on $p_c>0$ uses the square root
of $\det A_c$ and hence two powers of each quartet singular value.
An exactly zero quartet costs at least one unit of $h$ for any
finite predictor. The finite cover in the converse may use the full
gauge field. In (7) the logarithm of $(j-d)a^{2j}$ has second
derivative $-1/(j-d)^2$ on $[1,l]$ at $d<1$, giving exactly the
two endpoints. This concerns the full top law at the auxiliary
strength, including changes to its normalizer.

## Ordinary variance

I accept [variance layers (1)–(4)](overlap_variance_layers_dec16.md).
The rectangular overlap between the two positive spaces contributes
the same nonzero squared singular values to either distance list.
The difference in the numbers of leading ones is unchanged when
each dimension drops by two. Thus an entry at a given position
after discarding this fixed excess has both directed estimates
even for unequal indices. Each pivot contributes the larger of
$d,d'$ to the squared-norm comparison. Multiplying by both
densities leaves precisely the smaller one in (3). Zero-output
histories contribute zero there.

The product of minima requires the same independent thresholds
for the two histories. Integrating the weighted squared difference
over the pair gives twice $m_z$ times the single-history centered
integral. Replacing the weighted mean by $M_b$ only increases it.
The final scalar cost satisfies
$t^2\int m_z\,dz=Z_c E_c[t^2/f^2]\le Z_c$. Its independent bound
$t^2 Z_b$ follows from $q\le1$. Thus one factor of the ratio of
integrals is saved in the ordinary variance estimate. Neither the
new conditional means nor the remaining ratio are controlled by
this identity.

## Extension by the reviewer to a mean-square predictor budget

Use the same event of probability $\pi>0$ in prediction (5).
Write $E$ for its conditional expectation, $h=\|1-BA_c\|_{\rm HS}^2/4$,
$d=Eh<1$ and $l=n_c/4$. It suffices to have a finite **mean**
$L^2=E\|B\|_{\rm HS}^2/(4l)$, allowing unbounded operator norms.
Then $L>0$, since $B=0$ almost surely on the event would give $d=l$.
I obtain

$$
 \boxed{\displaystyle
 \frac{Z_0}{Z_c}\ \ge\
 \frac{\pi}{L^{2l}}(1-\sqrt d)^{l+1}
            \exp[-2(\sqrt l-1)\sqrt d].}                             \tag{R1}
$$

To verify this, take orthonormal frames of four left and four right
singular vectors for each $u_i$ of $A_c$, including the zero slots.
Let $L_i^2$ be the mean of the four squared norms of $B$ applied to
the left frame. On the right frame the reverse triangle inequality
in Hilbert–Schmidt norm gives a residual at least $2(1-L_i u_i)_+$.
Thus $\sum_i(1-L_i u_i)_+^2\le h$. The arithmetic-geometric mean
gives $\prod_i L_i^2\le(\|B\|_{\rm HS}^2/(4l))^l$. Using the logarithm
series from (5) with $L_i$ in place of $L$ gives

$$
 \left(\prod_i u_i^2\right)
 \left(\frac{\|B\|_{\rm HS}^2}{4l}\right)^l
 \ge (1-\sqrt h)_+^2\exp[-2(\sqrt l-1)\sqrt h].
$$

For $h\ge1$ this follows directly by nonnegativity. A pointwise
bound $\|B\|_{\rm HS}^2\le4l L^2$ therefore suffices even for the
original exponent two in (5). For the mean bound, take the
$(l+1)$st root and average. Hölder bounds the left side after
these operations by $(E\prod_i u_i^2)^{1/(l+1)}L^{2l/(l+1)}$.
On the right, raise the exponent $2/(l+1)$ of the positive part
to one, which only decreases the expression. The resulting function
$(1-\sqrt h)_+\exp[-2(\sqrt l-1)\sqrt h/(l+1)]$ is convex in $h$.
Indeed its expression in $\sqrt h$ is decreasing and convex on
each side of one with an upward derivative jump there. Jensen,
raising to $l+1$ and retaining just the chosen event prove (R1).

For example take the whole law and the predictor $B'$ from (2)
using $B_b=M_b^*R_b^+$ fitted conditionally on the width-$b$
links. Since $M_b M_b^*\le R_b$ we have $B_b^*B_b\le R_b^+$.
Compression, the triangle inequality in mean square and
$p_c\le p_b$ therefore give

$$
 L\le 1-t+
 t\left(\frac{Z_b}{Z_c}\,
          E_b\frac{\operatorname{Tr}(U R_b^+ U^*)}{n_c}\right)^{1/2}.
$$

Here $E_b$ averages over the unrestricted input law. Only the
compressed trace of the conditional inverse appears. The estimate
does not establish that this trace budget or the required margin
on $d$ is uniform.

## Checks and decision

I ran these commands with the original chiral-depth fixtures for
the prediction and variance checks.

```sh
python3 -I -B check_overlap_ordered_vacancy_dec16.py
python3 -I -B check_overlap_terminal_prediction_dec16.py
python3 -I -B check_overlap_variance_layers_dec16.py
python3 -I -B check_overlap_vacancy_review_dec16.py
```

All passed. The ordered check ran 19,200 event and cost tests,
576 mixtures and 3,456 count comparisons. The predictor check ran
225 transports, 27 regressions, 975 product bounds and 524 reduced
strengths including 12 nonzero endpoint equalities. The layers
check ran 975 pairs, 75 additional unequal-index pairs, three
threshold integrations and 72 extra-kernel tests.
My [separate rational check](check_overlap_vacancy_review_dec16.py)
tested 34 fixed budgets and 2,555 mixtures with unequal budgets,
663 including a vanishing vacuum. For these four-quartet examples
it rounds the square root down and bounds the negative exponential
from above by the reciprocal of a positive Taylor partial sum.

These tests exercise finite matrix and spectral identities. No
interacting gauge integral or continuum limit was computed. I accept
the stated mathematical results as progress on C14, C17 and C18.
The remaining unrestricted vacancy margin, uniform iteration and
normalized physical hierarchy preclude inferring completion from
this packet. This is internal AI review, without external refereeing,
formal verification or any score change.

Signed by OpenAI Codex GPT-6 `/root/norm_review` under Li Botao.
