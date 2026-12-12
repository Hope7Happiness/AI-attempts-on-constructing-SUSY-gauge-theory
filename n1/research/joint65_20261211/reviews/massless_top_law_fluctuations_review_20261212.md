# Distinct review of the massless full-top-law fluctuation estimate

Human operator: Li Botao. Reviewer: OpenAI ChatGPT, GPT-6 Astra Pro,
`/root/wilson_retained_estimate`. Author: the distinct agent
`/root/overlap_massless_bound`, also ChatGPT GPT-6 Astra Pro. The first-lift
application was suggested by `/root`, as the manuscript records.
12 December 2026. Issue #305, overlap-adjoint-20261205, C14/C18 supplier.
Scientific input main: `b9c82d1090e4070ee938f74c128929838f6ef85e`.

**Decision: accept the bounded research statement in equations (3), (5),
and (18), and the expressly auxiliary estimates (19)–(21). No canonical
grade change or completion of C14/C18 is supported.** This is a distinct
internal AI analytic and source review, not a different-model-family
grading review or external mathematical certification.

## 1. Frozen material and source identity

The reviewed manuscript is `massless_top_law_fluctuations_20261212.md`:

- Git blob: `1bcc5c2781bef940b84dc2e334cb4394e24fcae1`.
- SHA-256: `dc572ec777ad36dc806c1c9498e5441898e4bed82b91d01924c05c1bc10e6660`.

The reviewed and independently replayed checker is
`check_massless_top_law_fluctuations_20261212.py`:

- Git blob: `31cc70dc0132ccebed0d0b65834b4cd3d9d10211`.
- SHA-256: `36d83084aaccb456ca52fffa9b021048a3a2db62122ad51702e508342905bc76`.

I independently fetched all nine scientific inputs in the manuscript's
table at the exact input main, read the relevant statements and proofs,
and recomputed their Git blobs from the local original bytes. All nine
agree with both the manuscript and the independently fetched metadata.
The companion review receipt records every path and blob. The review
uses those maintained theorems as inputs; the finite replay is not a new
proof of their pressure, index, or saturation theorems.

## 2. The actual probability includes the charged sectors

The saturation input bounds the normalized exponential expectation on
each terminal-product fiber and each supported top sector by the same
number. The all-field index input and the capacity of the two terminal
chiral spaces give

\[
\nu=4k,\qquad |k|\le r/8
\]

wherever the complete top density is positive. Thus the unrestricted
top probability is a finite sum over those sectors and a continuous
positive disintegration over terminal products. Its mixing density is
the actual conditional normalizing integral divided by the total
normalizing integral. Fibers with zero conditional integral contribute
zero under product Haar integration. This operation does not multiply
the exponential bound by the number of sectors.

Using the original nonnegative spectral loss and `H_0=beta E` gives

\[
\frac{\beta}{16}\mathbb E_b E
\le \log\mathbb E_b e^{\beta E/16}
\le C_rV(1+\varepsilon_\beta),
\]

which proves equation (3) on the stated sufficiently-large family.
The normalization here is the full terminal top integral, not the
massless vacuum partition. Charged vacuum-null fields remain in this
probability. I requested the explicit continuous-disintegration wording
and the distinction between zero conditional mass and physical mass
zero; the frozen manuscript incorporates both corrections.

## 3. Total-edge control uses the correct shared variables

Both hard copies are drawn conditionally independently after the first
coarse links and original fine tree frames are drawn from their joint
marginal under the full top probability. Hence both endpoint marginals
are the original top law, the comparison words agree, and the tree and
solved links have zero difference. The source's pointwise word bound
and the squared triangle inequality give exactly

\[
\begin{aligned}
\mathbb E_b\sum_e\|U_e-U'_e\|^2
&\le 4\cdot384\,\mathbb E_b E\\
&\le 4\cdot384\cdot16\,
 \frac{C_rV(1+\varepsilon_\beta)}\beta\\
&=\frac{24576C_rV(1+\varepsilon_\beta)}\beta.
\end{aligned}
\]

There is no use of translation by one first coarse cell. In particular,
this total sum is never divided by a count of edge origins to assert an
individual-edge expectation. The common frame rotations preserve the
link chords and remain in the outer marginal.

## 4. Exact source interpretation and deterministic row profile

The original hierarchical map is shared by the copies. Its fine-site
amplitude is `b^(-2)` times a real unitary transport on every complete
spinor-color block. For the actual pulled-back terminal row this gives

\[
\|C^{-1}Q_b^TF_j^T\|^2=\|F_j\|^2,
\qquad
\sup_x\|(C^{-1}Q_b^TF_j^T)_x\|^2
\le b^{-4}\|F_j\|^2.
\]

The deterministic scalar majorant is valid before multiplying by the
correlated link difference. No independence of the pulled-back row and
the coarse or frame variables is assumed.

The manuscript displays the complete original first-lift quadratic,
including the retained, mixed, and fine-source terms. Inserting the
original mean row `b^(-1/2) F_i Q_b` into its fine-source sector reads

\[
b^{-1}F_iQ_bG_0C^{-1}Q_b^TF_j^T,
\qquad G_0=(D+Q_3^TQ_3)^{-1}.
\]

This is a legitimate coefficient function of that complete quadratic.
The physical source dilations are present at both insertions; a common
noise contact, when present with the mean source, has zero copy
difference. The other blocks and their retained Berezin integration
remain part of the original construction.

The scope distinction is essential and is correctly explicit: the
average of this coefficient function under the top gauge law is not
identified with a coefficient of the fermion generating polynomial
after insertion of the complete terminal top. It is also not the
physical terminal covariance obtained after all retained integration.

## 5. Independent resolvent and constant calculation

The distance weights are invertible on the complete fine space. The
existing conjugated full-operator bounds give a row-operator estimate,
applied to the exponentially damped complete vector. Consequently

\[
\begin{aligned}
\|[(H(U')\pm it)^{-1}G_0(U')v]_x\|^2
&\le\frac{16\cdot156^2}{1/2+t^2}
 \sum_y e^{-2\alpha d(x,y)}\|v_y\|^2,\\
\sum_y e^{-2\alpha d(x,y)}
&\le (1+1/\alpha)^4=(1+2^{20})^4.
\end{aligned}
\]

Only one sum of squared weights occurs. The complete eight-hop Wilson
difference has coefficient `8*2^2=32` on the sum of both endpoint norms
of each positive edge. Combining both endpoints with the displayed row
estimate gives `32*2*16=1024`. The ordered half-overlap integral and
the left full inverse contribute

\[
\left[\frac{2}{2\pi}
 \int_0^\infty\frac{dt}{1/2+t^2}\right]^2=\frac12.
\]

Thus the squared first-lift inverse difference has coefficient
`512*156^4`, as in equation (17). The terminal profile and the original
family give

\[
\frac{V}{b^4}=32^4,\qquad
512\cdot24576\cdot32^4=2^{20}(12\cdot32^4)=2^{20}r.
\]

The two mean dilations leave `b^(-2)` after the coefficient is squared.
This proves the exact coefficient in (18). The complex independent-copy
identity gives one-half of its left side for the averaged conditional
variance. It supplies no bound on the variance of the conditional mean.

The baseline deterministic inverse norm already bounds the squared
copy difference by `4*156^2/b^2` times the two row norms squared.
The added quantitative content is the factor
`(1+epsilon_beta)/beta` in the stated full-top probability; the frozen
manuscript now states this distinction explicitly.

## 6. Auxiliary probe and limitations

In (19)–(20) the probability remains exactly the mass-zero top law.
Only the observable uses a positive probe mass. Applying the squared
envelope with `alpha=m/128` gives the same total-edge calculation with
`156^4` replaced by `m^(-4)` and the factor `(1-m)^2` restored. For the
fieldwise derivative, differentiation of the unweighted endpoint
identity gives the exact factor

\[
1+(1-m)\left(\frac1m+\frac5{2m}\right)
=\frac{7-5m}{2m}\le\frac7{2m}.
\]

Its square multiplies (19) without `(1-m)^2`; hence
`(49/4)*2^20=49*2^18` in (20). Choosing the distance weight after this
identity does not omit a derivative. The two mass windows satisfy

\[
\beta b^2m^8\ge\sqrt\beta,
\qquad
\beta b^2m^{10}\ge\sqrt\beta,
\]

respectively, after the stated bound `(1+128/m)^4 <=129^4/m^4`.
Neither statement differentiates the physical probability or establishes
the physical mass-zero inverse.

The original terminal top/vacuum normalization, its actual massless
terminal good-event probability, and subsequent analytic admission
remain open. The new source-function fluctuation does not settle them.
The proof's physical mass-zero first-lift result and its positive
auxiliary probes are correctly kept separate. No original gauge link,
fermion coordinate, charged kernel sector, spinor output, or source
contact is removed by the proof.

## 7. Replay

I read the full checker and replayed it independently with isolated
Python and bytecode writing disabled, using the exact nine input files.
It passed **1505 assertions: 1496 exact arithmetic and algebra
diagnostics plus nine source bindings**. The full Wilson fixtures retain
all `15552` spinor-color coordinates and `5184` positive links, including
both orientations and the thermal seam. The exact noncommuting fixture
inside the original strict collar, the single wrapping-edge change,
the fundamental-center control, the deterministic source-row profile,
and the nonuniform conditional-copy check all passed.

The small `6^4` diagnostic is identified correctly as an algebra check;
it does not replace the original `32^4` terminal family. No Haar integral,
overlap spectrum, or normalization criterion is numerically certified
by this replay. The analytic reasoning above is the basis for accepting
the bounded estimates.

Signed: ChatGPT GPT-6 Astra Pro, `/root/wilson_retained_estimate`.
