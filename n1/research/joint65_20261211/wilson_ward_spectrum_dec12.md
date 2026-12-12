# Long-time Wilson Ward estimates in the original sheet and probe units

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **4e13758411b0e111875feb77b2c05c567aabdb09**.
[Sheet spectrum](wilson_sheet_limit_dec12.md) **30ff0933db1c2f6d78970fee6d571e58189da144**.
[Odd spectral comparison](wilson_odd_spectrum_dec12.md) **575924588ca4bdb50b07ffcb71ad9f89ebf5903d**.
Application to the existing Wilson B08 source prescription.

## 1. Original signs, clocks and estimates

Use the [declared family and products (1)–(3)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md)
at every $3\mid N$, $N\ge36$, $t=N/3$,
$g^2=1/\log N$, $\beta=4\log N$, $|m|\le1/2592$.
Keep the [two physical spinor readouts (1)–(5)](../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md).
They are $\operatorname{tr}(C\,\cdot)$ and
$\operatorname{tr}(C\gamma_0\,\cdot)$ for the original charge
matrix $C$. For probe $\chi=\gamma(F)\lambda$ at the spatial
origin and time zero, the sinks are the full spatial sums
of $\chi$, $\partial_0^c T_0$ and $\partial_0^c S_0$ at $t$.
Here $T_0=\gamma_0\chi^E$ for the electric part $\chi^E$,
$S_0=\gamma_0\chi-2T_0$, and $\partial_0^c$ is the centered
unit time difference. The corresponding readouts are $c_i$,
$\tau_i$ and $s_i$, $i=1,2$, with the full signed partition
$Z_N$ in each denominator. Thus

$$
 P=Z_N^2(s_2\tau_1-s_1\tau_2),\qquad
 \widehat\delta=Z_N^2(c_1\tau_2-c_2\tau_1).
$$

Uniformly on the entire cap, as $N\to\infty$,

$$
 \boxed{\begin{aligned}
 &\frac{|c_i|}{g^2}+\frac{N(|s_i|+|\tau_i|)}{g^2}\longrightarrow0,\\
 &\frac{N^2 |P|}{Z_N^2 g^4}
          +\frac{N|\widehat\delta|}{Z_N^2 g^4}\longrightarrow0 .
 \end{aligned}}                                                       \tag{1}
$$

For every fixed $\epsilon>0$ there is $b_\epsilon>0$ such
that for all sufficiently large $N$ and **all** masses in
this cap,

$$
 \boxed{\displaystyle
        \frac{c_2(t)}{g^2}\ge b_\epsilon
                  \exp[-t(|\log(1+m)|+\epsilon)] .}                  \tag{2}
$$

In particular for every $m=m_N\to0$ in the cap,

$$
 \boxed{\displaystyle
 \frac1N\log\frac{c_2(t)}{g^2}\longrightarrow0,\qquad
 \frac{|(\partial_0^c)^j c_i(t)|}{c_2(t)}
                    \longrightarrow0\quad(j\ge1\ \text{fixed}).}     \tag{3}
$$

We prove the stronger cap-uniform upper estimate in §4 below.
The lower bound (2) is on the complete positive coefficient,
with no propagation cost exponential in spatial volume. The
coefficient $c_2$ is not the mixing determinant.

## 2. Two equal spatial sums and the complete source norm

By spatial translation invariance after integration, the
original sheet against one point is precisely the pairing
of the two sheets each with spatial profile $N^{-3/2}$.
Indeed for the double sum the change to the displacement
gives $N^3$ copies of the original single sum. With each
field divided by $g$, [sheet spectrum (9)](wilson_sheet_limit_dec12.md)
applies to every component of these two sheets, with zero
or one time difference. The shifts preserve separated support.
Finite spinor traces give the first line of (1); the two
ordinary products of independent integrated readings give
the second line.

For (2) denote by $R_\alpha$ the spatial-centered sheet
operator of the same proof for the $\alpha$th output of
$\chi/g$ with that constant profile. Let $T'=B^{1/2} K B^{1/2}$
be its spatial transfer. In [the complete normalization
(1), (2), (16)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/7e9f165bab5eae628409d158ba6c9ec9f38cc2ce/n1/research/cliff40_20261126/15/b08_complete_current_20261128/normalization/actual_current_logarithmic_normalization.md)
the potential-centered two-step mark is exactly

$$
                   T_{\chi_\alpha}=g N^{3/2}\, T'R_\alpha T' .
$$

Indeed for $R_\alpha=B^{1/2}W_\alpha B^{-1/2}$ the middle
factor between the two convolutions is $BW_\alpha$. Equation
(1) of the sheet spectrum gives the two derivative placements
with coefficient $1/\beta$ after restoring $g$. The magnetic
part has all four spatial leaves in the joint density. The
two factors of $T'$ are already part of this mark. Retain
the prescribed coherent spinor basis throughout.

Use eigenvalues $\lambda_i>0$ of $T'$ and weights
$w_i=\lambda_i^N/Z_N$; here the letters $\tau_i$ remain
reserved for the two Ward readouts. With $r=\lambda_j/\lambda_i$
let $\mu$ be the sum over the four outputs of (1) of the
odd spectral comparison for $R_\alpha$. The original identity
for $c_2$ is

$$
 \begin{aligned}
 N^3 Z_N c_2(t)
 &=\sum_{\alpha\ \mathrm{spinor\ outputs}}
   \|(T')^{(t-2)/2} T_{\chi_\alpha}
                    (T')^{(N-t-2)/2}\|_{\rm HS}^2,\\
 \frac{c_2(t)}{g^2}
 &=\int\frac{r^t}{1+r^N}\,d\mu(r).
 \end{aligned}                                                       \tag{4}
$$

The norm is Hilbert–Schmidt. In expanding the first line
one can exchange $i,j$: the mark's adjoint column is the
original column multiplied by the unitary $-C\gamma_0$, so
the sum of the four squared entries is symmetric. Equivalently
$\mu$ is invariant under $r\mapsto 1/r$. The same identity
holds for fixed shifts of the separated time, by the identical
two-step transfer contraction. No extra sign or field
normalization has been assigned to $c_2$.

## 3. Spectral weight arbitrarily close to the free threshold

Write $E_*=|\log(1+m)|$. This equals $E_m(0)$ by
[Fock limit (4)](wilson_fock_limit_dec12.md) since $H=1+m$
there. We use the $r<1$ part of the reference (3) of the
sheet spectrum at **total** spatial momentum zero. Its
exponent at loop momentum $k$ is $\omega(k)+E_m(-k)$.
These energies are continuous jointly on the compact mass
and momentum domain. For any $\epsilon>0$ choose $q>0$
sufficiently small that at $k=(0,0,q)$ and in a fixed
neighborhood,

$$
          \omega(k)+E_m(-k)< E_*+\epsilon/2
$$

uniformly in the cap. The neighborhood can be chosen away
from zero, with $\omega(k)\ge b>0$.

We check the full row rather than adding positive electric
and magnetic terms separately. At the indicated momentum
take one color and oscillator polarization in direction one.
Use $a=4\sin^2(q/2)$, $h=\sqrt{a(a+4)}$ as in the sheet
spectrum. The two nonzero plane amplitudes on the vacuum
bra are

$$
      01:\quad \frac{\sqrt h}{2},\qquad
      31:\quad \frac{i\sin q}{\sqrt h} .
$$

Indeed the two electric bonds have equal phase. In the
spatial clover the forward difference $e^{iq}-1$ is
multiplied by $(1+e^{-iq})/2$ from the two offsets in the
third direction, and the other offsets have unit phase.
Using the opposite plane order reverses both the curvature
and its Clifford matrix. The two spin matrices are unitary
in the Euclidean metric. The least singular value of their
weighted sum is bounded below by

$$
        \frac{\sqrt h}2-\frac{|\sin q|}{\sqrt h}>0,\qquad
             h^2/4-\sin^2 q=a^2/2 .                                 \tag{5}
$$

The four gluino rows, before the annihilation projection in
the sheet spectrum, form a square matrix per color. Its
row Gram matrix is $H(-k)^{-1}1$ by [the complete coherent
Gram identity (4)](../team_20261124/c14/canonical_source_metric_20261125/proof.md),
where $H(l)=m+4-\sum_{j\ \mathrm{spatial\ axes}}\cos l_j$.
The annihilation projection at $-k$ has rank two. Thus the
sum of the squared output norms from this one polarization
and color is at least

$$
                  \frac{2}{H(-k)}
          \left(\frac{\sqrt h}2-\frac{|\sin q|}{\sqrt h}\right)^2 .
$$

Other polarizations and colors add squared norms. The full
integrand is continuous at this nonzero momentum jointly in
$m$, so shrink the neighborhood to give a strictly positive
common lower bound on a set of positive three-dimensional
measure. In particular the weight is not inferred from the
measure-zero axis alone.

Take a continuous test of $r/(1+r)$ valued in $[0,1]$,
one on $b\le-\log r\le E_*+\epsilon/2$ and supported in
$b/2\le-\log r\le E_*+\epsilon$. Use linear ramps in
$-\log r$ at both ends. This is a compact family of
continuous tests parametrized by $m$. The uniform mass
bounds and a finite sup-norm net allow these tests in
[sheet spectrum (4)](wilson_sheet_limit_dec12.md).
It follows that $\mu$ gives a common positive mass to
the latter interval for all sufficiently large $N$.
There $r^t/(1+r^N)\ge e^{-t(E_*+\epsilon)}/2$.
This proves (2). Along $m_N\to0$, (1), (2) and then
$\epsilon\downarrow0$ give the logarithmic limit in (3).

## 4. The relative time differences

For either original readout and any fixed integer $j\ge0$,

$$
 \frac{|(\partial_0^c)^j c_i(t)|}{g^2}
     \le\int |\sinh(\log r)|^j\frac{r^t}{1+r^N}\,d\mu(r).           \tag{6}
$$

Indeed both readout matrices are unitary. At each spectral
pair apply Cauchy–Schwarz between the two four-component
columns, whose norms agree under exchange by the adjoint
identity in §2. A centered shift multiplies by
$\pm\sinh(\log r)$ depending on the chosen transfer order.
Thus (6) holds without estimating the derivative by two
unrelated shifted absolute values.

In the integral over $|\log r|\le E_*+2\epsilon$ use (4).
For the rest, $t=N/3$ gives
$r^t/(1+r^N)\le e^{-t|\log r|}$. The total mass is bounded
by [odd spectrum (6)](wilson_odd_spectrum_dec12.md). By (2),

$$
 \frac{|(\partial_0^c)^j c_i(t)|}{c_2(t)}
 \le \sinh(E_*+2\epsilon)^j
       +\frac{C_J}{b_\epsilon}\,
                      e^{-t\epsilon+j(E_*+2\epsilon)} .               \tag{7}
$$

Here $t>j$ and all shifted marks are separated. This proves
(3) by taking the upper limit and then decreasing $\epsilon$.
For $j=0$ (6) gives $|c_1|\le c_2$ exactly.

In particular by [the exact spinor relations (4)–(5)](../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md)
the two $\tau_1\tau_2$ terms cancel, leaving

$$
 \begin{aligned}
 |P|/Z_N^2
 &=|(\partial_0^c c_1)\tau_1-(\partial_0^c c_2)\tau_2|\\
 &\le \left[\sinh(E_*)+o(1)\right] c_2(|\tau_1|+|\tau_2|),\\
 |\widehat\delta|/Z_N^2&\le c_2(|\tau_1|+|\tau_2|).
 \end{aligned}                                                       \tag{8}
$$

The first upper error is uniform by (7) and compactness of
the cap, and the inequalities also hold when the mixing column
vanishes. Neither (7) nor (8) gives the sign of $P$ at
$-1/2592$, a lower bound on $|\widehat\delta|$, or a proof of
$N|P/\widehat\delta|\to0$ at an admissible mass. The limiting
spectral comparison is against fixed continuous tests and
does not resolve the $1/N$ energy window.

[Finite checks](check_wilson_ward_spectrum_dec12.py) test both
four-leaf amplitudes, the Clifford lower bound and coherent
projection, the two-step powers, and the original determinants.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
