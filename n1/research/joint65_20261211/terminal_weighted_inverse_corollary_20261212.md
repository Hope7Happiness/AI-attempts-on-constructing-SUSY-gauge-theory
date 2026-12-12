# Terminal corollary of the improved full weighted inverse

Human operator: Li Botao. Corollary: ChatGPT GPT-6 Astra Pro,
/root/overlap_joint_covariance. This section is separate from the
original GPT-6.2 comment and does not change its attribution.

Use the original full terminal source map and contacts of the
reviewed companion terminal_covariance_and_mass_removal_20261212.md,
frozen proof blob 3629bd179ace0a678c883a0c2e643ac445e8e529,
at research commit 27c360b674ba700bd1e7e0e0ed0a040c973c7e23
on the same open workstream PR 520. Its exact inputs include the original
UV20 hierarchy and the whole-coarse physical probability.
The new weighted estimate is the separately maintained
physical_weighted_inverse_20261212.md.

Keep \(N=32b\), \(b=3^j\), \(V=N^4=81V_c\), the logarithmic
coupling interval, \(\beta\ge960^2\) and the sufficiently-large
cutoff conditions of those sources. Take \(0<m\le1\).
All terminal coordinates, their original contact \(c_b\), and
all original fine integrations remain.

## 1. Exact conditional rows and the improved two estimates

Conditional on the same first coarse links and original fine frames,
the actual hierarchical maps obey \(Q_b(U)=Q_b(U')\).
Every pulled-back terminal row has deterministic fine-site norm
\(b^{-2}\) times its terminal-root norm. Its squared total profile
is the squared terminal-row norm.
Therefore the squared weighted envelope applies directly to
the correlated right row.

For fixed complete terminal rows \(F_i,F_j\), the source coefficient
difference is exactly
\[
b^{-1}F_iQ_b[G_m(U)-G_m(U')]C^{-1}Q_b^TF_j^T.
\]
The common contact cancels only in this difference. It remains
in the complete source functional.
Using the original comment's \(M=M_{\rm phys}\) and
\(S2=(1+128/m)^4\), its squared physical expectation is at most
\[
\boxed{
\frac{2048(1-m)^2S2\,M}{b^2m^4}
\|F_i\|^2\|F_j\|^2.}
\tag{1}
\]
The averaged conditional variance is one-half this bound.

The original gauge map and \(c_b\) do not depend on the bare mass.
Thus the corresponding fieldwise bare-mass derivative difference
has squared expectation at most
\[
\boxed{
\frac{25088\,S2\,M}{b^2m^6}
\|F_i\|^2\|F_j\|^2.}
\tag{2}
\]
This is not the derivative of the physical law or its conditional
source expectation. No derivative of a source row is silently
dropped: the rows are fixed, and only their original mass-independent
hierarchical pullbacks occur here.

For \(V_c\ge\log\beta\), (1) and (2) have respectively the coefficients
\[
\frac{6291456\,129^4(C+11006)(1-m)^2}{b^2\beta m^8},
\qquad
\frac{77070336\,129^4(C+11006)}{b^2\beta m^{10}}.
\tag{3}
\]
Their denominators are at least \(\sqrt\beta\) under, respectively,
\[
m\ge b^{-1/4}\beta^{-1/16},\qquad
m\ge b^{-1/5}\beta^{-1/20}.
\tag{4}
\]
These improve the preceding terminal covariance exponent
\(m^{12}\) to \(m^8\), and supply the stated fieldwise
bare-mass derivative at exponent \(m^{10}\).
They do not reach bounded terminal mass: (4) requires, respectively,
\[
bm\ge b^{3/4}\beta^{-1/16},\qquad
bm\ge b^{4/5}\beta^{-1/20},
\]
which grow along the declared logarithmic family.

## 2. All conditional connected terminal degrees

Retain the full terminal quadratic \(A_U\), including
\(c_bC^{-1}\), and the original weighted exterior norm.
Under
\[
\sqrt{c_b+1/(bm)}\sum_i h_i\|F_i\|\le\frac12,
\]
the already reviewed finite exterior argument has exactly
the same constants. Replacing its squared spatial envelope by
the new one gives
\[
\begin{split}
&\mathbb E_{\rm coarse,frames}
\|\log\mathbb E_{\rm hard}e^{A_U}-\mathbb E_{\rm hard}A_U\|_h\\
&\le
\min\!\left\{
\frac{12288(1-m)^2S2\,M}{85b^2m^4},
\frac{48}{85}\left(c_b+\frac1{bm}\right)^2
\right\}
\left(\sum_i h_i\|F_i\|\right)^4 .
\end{split}
\tag{5}
\]
No degree of the conditional source polynomial is removed.
The later coarse and frame integration still acts on the entire
conditional exponential, so (5) gives no bound for their means.
The full outer-mixture comparison already established in PR 519,
overlap_physical_source_log_dec12_followup.md, Git blob
b2a876ee1a4f408f65fcde842e37c12982c4f080, applies to the same
terminal quadratic because its contact is common to the hard copies.
Its existing multiplier \(8/11\) on the joint centered second
moment gives
\[
\begin{split}
&\left\|\log\mathbb E_{\rm coarse,frames}\mathbb E_{\rm hard}e^{A_U}
 -\log\mathbb E_{\rm coarse,frames}
                    e^{\mathbb E_{\rm hard}A_U}\right\|_h\\
&\le\min\!\left\{
 \frac{2048(1-m)^2S2\,M}{11b^2m^4},
 \frac8{11}\left(c_b+\frac1{bm}\right)^2
 \right\}\left(\sum_i h_i\|F_i\|\right)^4.
\end{split}
\tag{6}
\]
All conditional mean fluctuations remain inside the second logarithm.
The contact remains in both complete exponentials; its cancellation
in the centered difference does not remove it from the source law.
The exact small-mass continuation result in the companion packet
is unchanged; its mass window remains disjoint from the regime
of uniform massive source amplitudes.

Neither this corollary nor the original weighted refinement proves
the missing massless terminal-to-vacuum ratio, the actual next-input
conditions, all physical current response terms or the complete
renormalized hierarchy. The relevant gates remain partial, and
the score increment is zero.
