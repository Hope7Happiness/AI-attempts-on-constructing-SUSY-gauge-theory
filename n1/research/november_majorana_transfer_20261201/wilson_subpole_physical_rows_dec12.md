# Complete bounded-row sources on the existing strict subpole interval

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
delegated agent /root/wilson75. Date: 12 December 2026, Asia/Shanghai.
Canonical main: 64c71169bc8e64d511c79e6a0814c296cbf57b78.

This note is an explicit corollary of existing source theorems. It does not
claim a new signed-normalization theorem. The primary signed theorem is
already mirrored on canonical main under
n1/research/team_20261124/c14/canonical_source_metric_20261125/continuation/strict_subpole_mass_derivatives/input/,
with Git blob f2f17d338387bba7ef075c905fcffe116fae9151. Its original source is
[PR53 at 548321c0d44bf166c895ad11d69bf25978425a54](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/548321c0d44bf166c895ad11d69bf25978425a54/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_signed_chessboard.md).

The purpose is to reconcile that stronger supplier with the later
[bounded-row microscopic negative-tube theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/64c71169bc8e64d511c79e6a0814c296cbf57b78/n1/research/joint60_followup_20261209/wilson/physical_sources_negative_tube.md),
whose displayed interval is only \(-1/(12N^4)\le m\le0\).
The original signed denominator, all source degrees, all spinor and color
entries, repeated contacts, and exact kernel-saturated coefficients are
retained.

## 1. Existing domain and normalization

Use the notation of the [signed subpole theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/548321c0d44bf166c895ad11d69bf25978425a54/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_signed_chessboard.md)
and the [complete hierarchical physical-row theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/64c71169bc8e64d511c79e6a0814c296cbf57b78/n1/research/stage35_followup_20261124/sources/conditional_density_and_full_sources.md).
The original fine volume is \(V=N^4\), the coupling is
\(\beta=4\log N/K\) with \(K>0\), and the bare mass satisfies

\[
0<b<b_{\rm pole},\qquad -b/\beta\le m\le0.
\tag{1}
\]

Here \(b_{\rm pole}\) is the coefficient fixed in the original source theorem.
The allowed tori have an exact tiling with
\(\sqrt\beta\le L\le2\sqrt\beta\) and \(N/L\) an even integer.
Constants \(c,C>0\), and the eventual threshold in \(N\), depend on the fixed
strict margin in (1). They are not asserted uniform as \(b\) tends to
\(b_{\rm pole}\).

The undivided degree-\(2k\) complementary comass is \(F_k(m,U)\).
It bounds the coefficient evaluated on any \(2k\) unit source rows; in
particular \(F_0(m,U)=|P_m(U)|\), with \(P_m\) the original oriented vacuum
Pfaffian. The original signed partition is \(Z_m\). The common unitary
charge normalization in the two inputs cancels from every ratio below.
The existing theorem gives

\[
Z_m>0,\qquad
1\le
\frac1{Z_m}\int e^{-\beta E(U)}
 \max_{0\le k\le6V}(c/\beta)^kF_k(m,U)\,dU
\le1+Ce^{-c\beta^2}.
\tag{2}
\]

This holds at all sixteen real spin seams, in particular the physical
periodic-spatial, antiperiodic-temporal seam. The common exceptional gauge
set has the same weighted numerator bounded by \(Ce^{-c\beta^2}Z_m\);
it is integrated in (2). Equation (2) is an input with its separately
attributed [review](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_signed_chessboard_review.md).

At degree zero, it already proves the complete gauge-history norm bound

\[
1\le Z_{\rm abs}(m)/Z_m\le1+Ce^{-c\beta^2}.
\tag{3}
\]

Thus the previous extensive anchored estimate is not the strongest available
normalization result on a fixed strict subpole interval. The actual critical
mass remains a different domain question.

## 2. Complete coefficient bound without an inverse

Let \(F(U)\) be the complete source row matrix of the physical-row theorem,
with \(r\) outputs, and let \(P_{m,I}(U)\) be its coefficient for an ordered
subset \(I\) containing \(2k\) outputs. The inherited deterministic budget is

\[
\|F(U)\|^2\le B_F
\tag{4}
\]

on every original compact gauge history. Every selected row has norm at most
\(B_F^{1/2}\). Multilinearity of the original alternating complementary tensor
therefore gives the fieldwise bound

\[
|P_{m,I}(U)|\le B_F^k F_k(m,U).
\tag{5}
\]

For \(B_F=0\), all positive-degree coefficients are zero and (5) is immediate.
Otherwise divide the selected rows by \(B_F^{1/2}\) in the definition of
comass. This proves (5) directly for the undivided tensor. No inverse or
division by a background Pfaffian is used, including at exact kernels.
Coefficients above the full fine Majorana degree are exactly zero; every odd
coefficient is exactly zero by fermion parity.

For any bounded measurable whole-history gauge spectator \(O\), (2) and (5)
give, for every \(0\le k\le6V\),

\[
\boxed{
\frac1{Z_m}\int e^{-\beta E(U)}
 |O(U)P_{m,I}(U)|\,dU
\le
\|O\|_\infty(1+Ce^{-c\beta^2})
 \left(\frac{\beta B_F}{c}\right)^k .
}
\tag{6}
\]

The empty coefficient in (6) uses \(k=0\). No local inverse-moment or
pointwise negative-mass accretivity assumption is required.

For the existing nonnegative tag weights \(\rho_j\), summing over every even
subset gives the full coefficient norm:

\[
\begin{aligned}
&\frac1{Z_m}\int e^{-\beta E(U)}
 \sum_{\substack{I\subseteq\{1,\ldots,r\}\\|I|\ {\rm even}}}
 \left(\prod_{j\in I}\rho_j\right)|P_{m,I}(U)|\,dU\\
&\qquad\le(1+Ce^{-c\beta^2})
 \sum_{k=0}^{\min(\lfloor r/2\rfloor,\,6V)}
 \left(\frac{\beta B_F}{c}\right)^k
 \sum_{\substack{I\subseteq\{1,\ldots,r\}\\|I|=2k}}
 \prod_{j\in I}\rho_j .
\end{aligned}
\tag{7}
\]

There is no omitted exterior degree. For one complete twelve-output physical
cube and all \(\rho_j=1\), the polynomial on the right is exactly

\[
1+
66\frac{\beta B_F}{c}+
495\left(\frac{\beta B_F}{c}\right)^2+
924\left(\frac{\beta B_F}{c}\right)^3+
495\left(\frac{\beta B_F}{c}\right)^4+
66\left(\frac{\beta B_F}{c}\right)^5+
\left(\frac{\beta B_F}{c}\right)^6.
\tag{8}
\]

Its 2048 even subsets and 2048 zero odd subsets are the complete 4096-subset
source algebra. Equal weights in (8) are an example of (7), not a restriction
on the permitted tag weights.

For the existing exterior Hilbert norm
\(\|P_m(U)\|_t^2=\sum_I t^{|I|}|P_{m,I}(U)|^2\), \(t>0\), the stronger
common fieldwise maximum in (2), before integration, gives

\[
\boxed{
\frac1{Z_m}\int e^{-\beta E(U)}\|P_m(U)\|_t\,dU
\le
(1+Ce^{-c\beta^2})
\left[
\sum_{k=0}^{\min(\lfloor r/2\rfloor,\,6V)}
\binom r{2k}
\left(\frac{t\beta B_F}{c}\right)^{2k}
\right]^{1/2}.
}
\tag{9}
\]

The same formula with the \(k=0\) term omitted bounds the Hilbert norm of the
entire positive-degree polynomial.

## 3. Exact physical row scaling

The [physical-row theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/64c71169bc8e64d511c79e6a0814c296cbf57b78/n1/research/stage35_followup_20261124/sources/conditional_density_and_full_sources.md), equations (25)–(28),
retains the actual iterated hierarchical transport \(Q_b\). For a physical
cube of side \(R\), spacing \(a\), and \(b=R/a=3^j\), its full twelve-output
row has

\[
F_b=R^{-3/2}b^{-1/2}Q_b,\qquad
F_bF_b^\dagger
=a^5R^{-8}b^4 I_{12}
=\frac a{R^4}I_{12}.
\tag{10}
\]

For a fixed finite family of physical cubes, stacking all rows gives

\[
B_F\le a\sum_jR_j^{-4}.
\tag{11}
\]

The optional source-compatible completion from that theorem retains the
requested rows and multiplies the stated budget by at most four.
A bounded matrix on the source output multiplies it by the square of its
norm; this cost must be included in (11).

At fixed physical period \(\ell\), put \(a=\ell/N\) and retain the existing
quantity \(A_F=\ell\sum_jR_j^{-4}\). Then

\[
\frac{\beta B_F}{c}
\le\frac{4A_F}{cK}\frac{\log N}{N}.
\tag{12}
\]

For \(k\ge1\), the function \(x^k e^{-kx/2}\) on \(x\ge0\) has maximum
\((2/e)^k\), attained at \(x=2\). Consequently

\[
N^{-k}(\log N)^k\le(2/e)^k N^{-k/2}.
\tag{13}
\]

Combining (6), (12), and (13) proves

\[
\boxed{
\frac1{Z_m}\int e^{-\beta E(U)}|O(U)P_{m,I}(U)|\,dU
\le
\|O\|_\infty(1+Ce^{-c\beta^2})
\left(\frac{8A_F}{ecK}\right)^k N^{-k/2}.
}
\tag{14}
\]

Every positive-degree coefficient of every fixed finite physical bounded-row
family therefore vanishes uniformly over the entire interval (1), over
bounded gauge spectators, and over eligible refinements.
Equations (7) and (9) control the full finite polynomial at every fixed
source-tag radius. This is a genuine extension of the microscopic tube
displayed in the later note, but its mechanism is the already proved
strict subpole theorem.

## 4. Compatibility with the actual side-three hierarchy

The mesobox divisibility in the imported theorem cannot be dropped.
The existing
[prescribed-terminal hierarchy theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_prescribed_hierarchy.md)
provides a compatible cofinal sequence for any fixed even terminal side
\(n_0\):

\[
L=3^h,\qquad
j=\left\lfloor\frac{K9^h}{8\log3}\right\rfloor,\qquad
N=n_0\,3^j.
\tag{15}
\]

For this exact sequence,

\[
\frac{9^h}{2}+\frac4K(\log n_0-\log3)
<
\beta
\le
\frac{9^h}{2}+\frac4K\log n_0.
\tag{16}
\]

For all sufficiently large \(h\), (16) implies
\(9^h/4\le\beta\le9^h\), hence
\(\sqrt\beta\le L\le2\sqrt\beta\). Also \(j\ge h\) eventually and
\(N/L=n_0\,3^{j-h}\) is even.
Every fixed source cube compatible with these physical refinements retains
its actual hierarchical row. Tori ending at a fixed odd terminal side are
not covered by this input.

## 5. Conditional scope and the critical endpoint

A normalized positive gauge transition contracts the integral of every
absolute undivided coefficient. Indeed the triangle inequality bounds its
pushed coefficient by the push of its absolute value, and integration of
the transition gives one. Thus (6)–(9) survive gauge disintegration and
iteration in the gauge \(L^1\) sense, with the exact original-source contact
dictionary. This does not give a supremum of conditional ratios at every
retained gauge field.

A stronger, separately existing conditional result is
[e190e5aa9469c6f8b6812fc9546a21f0509b169e](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_prescribed_hierarchy.md):
it controls every prescribed terminal gauge field after enough actual
side-three steps that \(V_j\le c_*\beta\), with integrated or exactly pinned
terminal fermions. That late-terminal restriction and the strict mass
margin remain part of its theorem. It is not a uniform conditional theorem
at all intermediate volumes.

Finally, these estimates do not supply the physical critical trajectory.
The existing [physical endpoint theorem](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_subpole_physical_endpoint.md)
shows, under its stated original physical-word and supersymmetry-domain
hypotheses, that nonzero supersymmetric translations require

\[
\liminf_N(-\beta m_N)\ge b_{\rm pole}.
\tag{17}
\]

The proof uses separated odd physical words; it is stronger than the
bounded-row vanishing corollary alone. In particular, no fixed strict margin
in (1) can certify a nontrivial massless supersymmetric limit.

The full critical source/current estimates, arbitrary intermediate
conditional bounds, and the interacting Ward trajectory remain open.
No C14/C18 completion or numerical grade change is claimed.

