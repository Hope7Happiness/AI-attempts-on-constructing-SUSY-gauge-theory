# Full massless top-law energy and original first-lift source fluctuations

Human operator: Li Botao. Derivation: ChatGPT GPT-6 Astra Pro,
`/root/overlap_massless_bound`. The actual mass-zero first-lift application
was requested by `/root`; its separate analytic and source review is by
`/root/wilson_retained_estimate`. 12 December 2026.
Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14/C18 supplier.
Input main: **b9c82d1090e4070ee938f74c128929838f6ef85e**.
No canonical criterion, grade, action, integration field or source sector changes.

The new probability is the original **complete terminal top probability at
physical mass zero**. Its full mass includes every supported charged
sector. The new estimate controls hard-copy fluctuations of specific
original first-lift source coefficients under this probability, with all
first coarse links and original fine frames still integrated. It does not
identify that coefficient function with a coefficient of the generating
polynomial after inserting the terminal top into the fermion integral.

## 1. Exact inputs and the unrestricted probability

Use the original untwisted center background, fundamental gauge links,
smooth collar, adjoint half overlap, positive Majorana orientation,
periodic gauge and spatial spin variables, and antiperiodic temporal spin.
Keep the original family

\[
N=32b,\qquad b=3^j\ge3,\qquad V=N^4,\qquad r=12\cdot32^4,
\]

with \(\beta/\log N\) in the fixed compact positive interval and the
initial cutoff threshold of the saturation supplier. Its notation is
\(\varepsilon_\beta=(1+\log\beta)^2/\beta\). The constant \(C_r\)
below is the uniform constant of its equation (2), enlarged once if the
supplier requires it; no numerical value for that constant is asserted.

The complete original terminal top density is \(T_b\), and the original
gauge measure is \(d\mu_\beta\). The probability \(\mathbb P_b\) and
expectation \(\mathbb E_b\) mean exactly

\[
d\mathbb P_b(U)=
\frac{T_b(U)\,d\mu_\beta(U)}{\int T_b\,d\mu_\beta}.
\tag{1}
\]

All scientific inputs in the following table were read at the pinned
head. Paths beginning with `joint65/` mean
`n1/research/joint65_20261211/`; those beginning with `overlap/` mean
`n1/research/overlap_adjoint_20261205/`.

| Exact input | Git blob | Use |
| --- | --- | --- |
| joint65/overlap_saturation_dec12.md | 18644d0a58b77a88735fb0717ff143724e6e7bf5 | Its equation (2), uniformly on every supported sector and terminal fiber |
| overlap/nonabelian_center_index.md | 2d17682fdcb527df320e3797973cdd1b4a13802c | Index divisible by four on every admitted field at zero center background |
| overlap/terminal_chiral_strength_and_index.md | fd1a1bf6106bc8a4d4a3db9e99b877132464ee90 | Positive top density implies the terminal chiral capacity bound |
| overlap/terminal_normalization_equivalence.md | ef6705e3d242dbf45e254e813260a56b1f1575b1 | Original complete top density and still-open scalar normalization |
| overlap/terminal_spectral_probability.md | 30c9097aafdba4f849a8025f04bd95fdcdf19177 | Original top probability and terminal good-event criterion |
| joint65/whole_coarse_haar_covariance_20261212.md | 811434d856895a272c14a55992e59a220797a380 | Pointwise word bound, shared fine frames, full weighted first-lift inverse |
| joint65/terminal_covariance_and_mass_removal_20261212.md | 3629bd179ace0a678c883a0c2e643ac445e8e529 | Original shared hierarchical map and its exact site profile |
| joint65/physical_weighted_inverse_20261212.md | 164de15800c31f1c065bb4628f9b44852ac9d063 | Squared full-vector envelope and ordered resolvent comparison |
| overlap/original_collar_one_link_connected.md | 8b2132f418a0b53295e7be366fee384d103eea1a | Complete original first-lift source quadratic and full inverse bound |

At zero center background the all-field index theorem gives
\(\nu\in4\mathbb Z\). If \(T_b(U)>0\), the terminal map detects the
whole fine kernel. Its positive and negative chiral kernel dimensions
are each at most \(r/2\), so

\[
\nu=4k,\qquad k\in\mathbb Z,\qquad |k|\le r/8.
\tag{2}
\]

No additional index-zero restriction is present in (1). Disintegrate the
original gauge integral by its terminal fundamental products. Equation
(2) expresses (1) as a finite positive sum over sectors followed by a
positive disintegration over the terminal products, using the complete-top
sector/fiber probabilities of the saturation supplier. For almost every
terminal product with positive sector conditional normalizing integral,
normalize that conditional density. The mixing density is that integral
divided by the total integral. A zero conditional normalizing integral
contributes a zero term under product Haar integration. In its bound the
spectral mark uses \(l=r/2\) on every top sector. Thus its uniform
upper bound on each normalized exponential expectation is also the upper
bound on their mixture, without a multiplicative sector count.

The supplier defines \(E\) as the sum of all original fine half-trace
deficits. At threshold zero its rough mark is \(H_0=\beta E\), and its
spectral loss \(L_{r/2}\) is nonnegative. Jensen's inequality and the
supplier with \(a=1/16\) therefore give

\[
\frac\beta{16}\mathbb E_b E
\le\log\mathbb E_b e^{\beta E/16}
\le\log\mathbb E_b e^{H_0/16+L_{r/2}}
\le C_rV(1+\varepsilon_\beta).
\]

Consequently

\[
\boxed{\mathbb E_b E
\le\frac{16C_rV(1+\varepsilon_\beta)}\beta.}
\tag{3}
\]

## 2. Complete conditional hard copies without a translation assumption

Use the exact first-block Haar coordinates of the whole-coarse supplier.
Draw the first coarse links and the original fine tree frames from their
joint marginal under (1). Given both, draw two complete independent hard
configurations \(U,U'\) from the conditional law of (1). Their marginals
are both (1). The original tree and solved links coincide. Every later
coarse link is an ordered product of the common first coarse links.

In these shared coordinates the supplier's comparison words give the
pointwise inequality

\[
\sum_{\mathrm{hard}\ e}\|U_e-R_e(C)\|^2\le384E(U).
\tag{4}
\]

Here \(R_e(C)\) is its original comparison word at the prescribed
coarse field. It is used only in this group-word inequality. The two
endpoints have the same word. Common frame rotations preserve every
link chord, and all other positive links have zero difference. The
squared triangle inequality and both marginals give

\[
\begin{aligned}
\mathbb E_b\sum_{e\ \mathrm{positive}}\|U_e-U'_e\|^2
&\le 2\mathbb E_b\sum_{\mathrm{hard}\ e}
  \big(\|U_e-R_e(C)\|^2+\|U'_e-R_e(C)\|^2\big)\\
&\le1536\mathbb E_b E\\
&\le\frac{24576C_rV(1+\varepsilon_\beta)}\beta.
\end{aligned}
\tag{5}
\]

This is a total-edge expectation after the actual coarse and frame
marginal. Neither (3) nor (5) asserts a bound at each fixed first coarse
field. The terminal top density is not assumed invariant under
translations by one first coarse cell. In particular the right side of
(5) is not divided by the number of first coarse cells to assert an
individual-edge estimate.

## 3. The original terminal mean rows and the full first lift

The actual hierarchical terminal map satisfies

\[
Q_b(U)=Q_b(U'),\qquad Q_bQ_b^T=1.
\tag{6}
\]

Indeed the first map depends on the common fine tree frames, and every
later map depends on the common coarse products. Each full spinor-color
entry from a fine site to its terminal root is \(b^{-2}\) times the
original real unitary transport and the spin identity. For the fixed
complete terminal row \(F_j\), put the same pulled-back vector from the
terminal supplier into the calculation,
\(v=C^{-1}Q_b^TF_j^T\). At each fine site its norm is \(b^{-2}\) times
the norm of \(F_j\) at that site's terminal root. Thus

\[
\|v\|^2=\|F_j\|^2,\qquad
\sup_x\|v_x\|^2\le b^{-4}\|F_j\|^2.
\tag{7}
\]

The transports in \(v\) can depend on the shared coarse links and
frames. The scalar majorant in (7) is deterministic before averaging.
No independence of a row and a hard endpoint is used.

Retain the original full first-lift inverse at physical mass zero,

\[
G_0(U)=(D(U)+Q_3^TQ_3)^{-1},\qquad \|G_0\|\le156.
\tag{8}
\]

Its full normalized quadratic, with the original retained spinor \(\chi\)
and complete fine source \(\eta\), is exactly

\[
A_U=\frac32\chi^TC'D'_0\chi
  +\sqrt3\eta^TG_0Q_3^T\chi
  +\frac12\eta^TG_0C^{-1}\eta,
\qquad D'_0=1-Q_3G_0Q_3^T.
\tag{9}
\]

The complete joint source matrix, its original scalar
\(3^{-6V_c}\operatorname{Pf}(C[D+Q_3^TQ_3])\), the retained integration,
mixed terms and contact terms remain as in that source. To read a
two-row coefficient of its fine-source sector use the original terminal
mean source row \(b^{-1/2}F_iQ_b\) for each insertion. The corresponding
contracted skew coefficient is

\[
b^{-1}F_iQ_bG_0(U)C^{-1}Q_b^TF_j^T.
\tag{10}
\]

The two factors \(b^{-1/2}\) here are the original terminal mean dilation.
Equation (10) reads a coefficient of (9); it does not remove the other
blocks of (9). A common field-independent terminal noise contact, when
the corresponding mean source is accompanied by that original contact,
cancels in the copy difference. Equation (10) is not the physical
terminal covariance after all retained Berezin variables are integrated.
Its average in this note is the observable (10) under (1). Multiplying a
fermion integral by the terminal top insertion changes its source
contractions, so such an inserted generating polynomial is not inferred
from this observable average.

## 4. A squared spatial envelope on the entire fine space

Keep the inherited shortest periodic fine distance \(d(x,y)\) and
\(\alpha=2^{-20}\). The distance weights multiply every spinor-color
coordinate by the positive number \(e^{-\alpha d(x,y)}\); at finite
volume they are invertible. The full weighted bounds from the
whole-coarse supplier are

\[
\|G_{0,\mathrm{conjugated}}\|\le312,\qquad
\|(H\pm it)^{-1}_{\mathrm{conjugated}}\|
\le\frac2{\sqrt{1/2+t^2}}.
\tag{11}
\]

They use the complete original Wilson kernel with \(H^2\ge1/2\).
The squared-vector argument of the weighted-inverse supplier now gives,
at every site and every pair of endpoints,

\[
\begin{aligned}
\|[(H(U')\pm it)^{-1}G_0(U')v]_x\|^2
&\le\frac{16\cdot156^2}{1/2+t^2}
  \sum_y e^{-2\alpha d(x,y)}\|v_y\|^2\\
&\le\frac{16\cdot156^2 b^{-4}(1+2^{20})^4}{1/2+t^2}
  \|F_j\|^2.
\end{aligned}
\tag{12}
\]

For clarity, the lattice sum in this step is bounded directly by

\[
\sum_y e^{-2\alpha d(x,y)}
\le\left(1+\frac2{e^{2\alpha}-1}\right)^4
\le(1+1/\alpha)^4=(1+2^{20})^4.
\tag{13}
\]

It is one sum of squared weights. Taking the square of the sum of
absolute weights would give a weaker different constant.

The full Wilson difference has eight incoming hopping terms at each
site. The hopping spin factors have norm one and the adjoint chord is
at most twice the fundamental chord. For every full vector \(w\),

\[
\|[H(U)-H(U')]w\|^2
\le32\sum_{e\ \mathrm{positive}}\|U_e-U'_e\|^2
       (\|w_{\mathrm{initial}(e)}\|^2+
        \|w_{\mathrm{final}(e)}\|^2).
\tag{14}
\]

Both oriented appearances of every positive edge are retained, including
the temporal seam. Combining (12) and (14) before averaging gives

\[
\begin{aligned}
&\mathbb E_b\|[H(U)-H(U')](H(U')\pm it)^{-1}G_0(U')v\|^2\\
&\quad\le
\frac{1024\cdot156^2 b^{-4}(1+2^{20})^4}{1/2+t^2}
\|F_j\|^2
\mathbb E_b\sum_{e\ \mathrm{positive}}\|U_e-U'_e\|^2.
\end{aligned}
\tag{15}
\]

This step uses (5) only as a total-edge bound. The factor \(1024\)
is \(32\cdot2\cdot16\).

The common \(Q_3\) gives the full endpoint identity

\[
G_0(U)-G_0(U')=-G_0(U)[D(U)-D(U')]G_0(U').
\tag{16}
\]

Apply the ordered sign-resolvent difference for
\(D=(1+\mathrm{chir}\operatorname{sign}H)/2\).
Its factor \(1/(2\pi)\) has two sign terms. The left inverse has
norm at most \(156\), each left sign resolvent has norm at most
\((1/2+t^2)^{-1/2}\), and

\[
\int_0^\infty\frac{dt}{1/2+t^2}=\frac\pi{\sqrt2}.
\]

Minkowski's inequality in the joint probability and full vector norm,
with (15), therefore yields

\[
\begin{aligned}
\mathbb E_b\|[G_0(U)-G_0(U')]v\|^2
\le{}&512\cdot156^4 b^{-4}(1+2^{20})^4\|F_j\|^2\\
&\times\mathbb E_b\sum_{e\ \mathrm{positive}}\|U_e-U'_e\|^2.
\end{aligned}
\tag{17}
\]

The factor \(512\) is \(1024/2\). The left terminal row has
norm \(\|F_i\|\). The two source dilations in (10) contribute
\(b^{-2}\) after squaring. Finally

\[
512\cdot24576\cdot\frac{V}{b^4}
=512\cdot24576\cdot32^4=2^{20}r.
\]

Consequently the new actual mass-zero estimate is

\[
\boxed{\begin{aligned}
&\mathbb E_b\left|
b^{-1}F_iQ_b[G_0(U)-G_0(U')]C^{-1}Q_b^TF_j^T
\right|^2\\
&\qquad\le
\frac{2^{20}rC_r(1+\varepsilon_\beta)\,156^4(1+2^{20})^4}
     {\beta b^2}\|F_i\|^2\|F_j\|^2.
\end{aligned}}
\tag{18}
\]

The conditional variance of (10), averaged over the actual shared
coarse and frame marginal, is one-half of the left side of (18).
This follows by expanding the square for two conditionally independent
copies. It holds for complex coefficients as well, with squared modulus.

## 5. Positive auxiliary inverse under the same fixed mass-zero law

For comparison only, use the inherited \(D_m=m+(1-m)D\),
\(0<m\le1\), as an auxiliary probe while keeping the law (1) fixed.
This is not a change of the physical mass in the gauge probability.
The same proof uses \(\alpha=m/128\),
\(S2=(1+128/m)^4\), the full bounds
\(\|D_m^{-1}\|\le1/m\),
\(\|D_{m,\mathrm{conjugated}}^{-1}\|\le2/m\), and the actual terminal
row profile (7). It gives

\[
\boxed{\begin{aligned}
&\mathbb E_b\left|b^{-1}F_iQ_b
[D_m(U)^{-1}-D_m(U')^{-1}]C^{-1}Q_b^TF_j^T\right|^2\\
&\qquad\le
\frac{2^{20}rC_r(1+\varepsilon_\beta)(1-m)^2(1+128/m)^4}
     {\beta b^2m^4}\|F_i\|^2\|F_j\|^2.
\end{aligned}}
\tag{19}
\]

The weight is chosen after the fieldwise endpoint identity. If the
fieldwise derivative \(\partial_mD_m^{-1}\) is used at both endpoints,
the weighted-inverse supplier bounds the prefactor and two endpoint
derivatives by \(7/(2m)\) times its undifferentiated estimate without
\(1-m\). Thus

\[
\boxed{\begin{aligned}
&\mathbb E_b\left|b^{-1}F_iQ_b
[(\partial_mD_m^{-1})(U)-(\partial_mD_m^{-1})(U')]
C^{-1}Q_b^TF_j^T\right|^2\\
&\qquad\le
\frac{49\cdot2^{18}rC_r(1+\varepsilon_\beta)(1+128/m)^4}
     {\beta b^2m^6}\|F_i\|^2\|F_j\|^2.
\end{aligned}}
\tag{20}
\]

At each fixed finite cutoff and on every closed positive probe-mass
interval, the full inverse and its derivatives are bounded. Dominated
differentiation therefore applies to the probe expectation under (1).
It does not calculate a physical mass derivative of the original law.
Using \((1+128/m)^4\le129^4m^{-4}\), sufficient vanishing windows
for (19) and (20) are respectively

\[
m\ge b^{-1/4}\beta^{-1/16},\qquad
m\ge b^{-1/5}\beta^{-1/20}.
\tag{21}
\]

In each window its denominator after this substitution is at least
\(\sqrt\beta\). Neither includes fixed bounded terminal mass \(bm\)
as \(b\) grows. Equation (18), unlike these probes, already has physical
mass exactly zero because it uses the original uniformly invertible
first lift.

## 6. Paid input, remaining obstruction and finite verification

The new supplier is (3), (5), and (18) under the full top law (1).
In particular the extensive energy factor cancels against the exact
terminal row profile before the two physical mean dilations are
squared. This retains charged kernels without a vacuum-law comparison
or an assumed first-cell translation symmetry.

The deterministic bound already gives

\[
\left|b^{-1}F_iQ_bG_0(U)C^{-1}Q_b^TF_j^T\right|
\le\frac{156}{b}\|F_i\|\|F_j\|.
\]

Thus a squared copy bound \(4\cdot156^2b^{-2}\|F_i\|^2\|F_j\|^2\)
was already available without concentration. The added content of (18)
is the factor \((1+\varepsilon_\beta)/\beta\) with the displayed
cutoff-independent constant under the full original top probability.
It is a statement about the first-lift reader (10), not a new bound for
the complete massless terminal source map.

There are admitted open charged sectors of positive top density and
zero vacuum density in the pinned saturation construction. Hence the
full top law is not absolutely continuous with respect to the
massless vacuum law. A vacuum-law local inverse-moment bound cannot be
inserted into (1) through a density ratio on those sectors.

Equations (18)–(20) do not bound the mean of the original terminal
top/vacuum ratio. They also do not give a cutoff-uniform positive
probability that the actual massless terminal \(D_b\) has its least
singular value bounded below. The complete scalar criterion

\[
\sup_b\frac{\int T_b\,d\mu_\beta}{Z_0}<\infty
\tag{22}
\]

therefore remains open. No transfer from the first-lift observable (10)
to a top-inserted generating polynomial or to the fully integrated
terminal covariance is asserted, and no grade is requested.

The companion checker uses exact integer and rational arithmetic on
the complete four-spin, three-color periodic lattice with its temporal
seam, checks the two oriented Wilson incidences, checks the actual
constant block-row dilation and unitary frame profile, and checks the
conditional-copy identity with nonuniform marginals. It also verifies
the new constants and optional byte-exact source pins. These finite
checks do not integrate Haar measure, prove the input pressure theorem,
or close (22). The analytic proof above supplies the estimates on the
original increasing-cutoff family.

The finite diagnostic has \(6^4=1296\) fine sites and all \(15552\)
spinor-color coordinates, \(5184\) positive links, block width three,
and all \(192\) coordinates on its \(2^4\) terminal fixture. This small
fixture is an exact algebra check, not a replacement for the original
\(32^4\) terminal lattice in (1)–(22). The command

```text
python check_massless_top_law_fluctuations_20261212.py --source-root inputs --output massless_top_law_fluctuations_20261212_receipt.json
```

passes 1505 exact assertions, including all nine source-blob bindings.
The checker has no floating-point arithmetic.
