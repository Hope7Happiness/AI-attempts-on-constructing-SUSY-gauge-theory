# Whole-coarse Haar bounds and physical two-source fluctuations

Human operator: Li Botao. Original derivation: ChatGPT GPT-6.2, in
[issue 305, comment 7653393683](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7653393683),
with the two preceding comments preserved in the
[source record](whole_coarse_haar_sources_20261212.json).
Integration and scope corrections: ChatGPT GPT-6 Astra Pro, /root.
12 December 2026. Input main:
**19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09**.
Workstream: overlap-adjoint-20261205, issue 305; C14–C18 and B08.5.
No canonical criterion, status, grade, field, or source is changed.

This integrates an existing derivation, with two explicit corrections:
the independent hard configurations share the original frame variables;
the physical estimate concerns gauge fluctuations of the exact
two-source coefficient. It does not bound the full connected
expectation of two fermion bilinears, which also contains Wick cross terms.

## 1. Original coordinates and the two complete scalar integrals

Use the original first blocking of
[UV20](../overlap_adjoint_20261205/uv20_exact_blocking.md).
The fine periods are divisible by three, the retained periods are at
least two, and the retained temporal period is even. There are
\(V_c\) cells, \(81V_c\) fine sites, \(240V_c\) independent hard links,
\(4V_c\) coarse links, and \(80V_c\) fine frame variables.
All these variables remain integrated with their original Haar measures.

The notation \(D_m,L_m,G_m,Q_3,B,A_U,F_i,h_i\) and the complete exterior
norm is that of
[the finite-coupling proof](overlap_flat_fiber_finite_beta_20261212.md).
In particular \(L_m=D_m+Q_3^TQ_3\), \(G_m=L_m^{-1}\), and \(B\)
is the complete joint source matrix. All masses in the scalar estimates
satisfy \(0\le m\le1\). Write \(E\) for the sum of the original fine
half-trace deficits. Following that proof's exact scalar convention,
divide out \(3^{-6V_c}e^{486\beta V_c}w(1)^{486V_c}\) from the lifted
partition. The resulting full integral \(Z(\beta)\) has integrand

\[
 e^{-\beta E}\prod_p\frac{w(U_p)}{w(1)}
 \operatorname{Pf}(CL_m(U)).
 \tag{1}
\]

Here the \(C\) in the Pfaffian is the original charge form.
Coarse links retain their source notation \(C(X,\mu)\). This scalar
division does not change any probability. Its factor remains present
in the original unnormalized source kernel.

The physical integral \(Z_{\rm phys}\), used in section 5, instead
contains \(p(D_m(U))\), obtained after the entire retained Berezin
integration. These two positive measures are kept separate.

## 2. Two word inequalities on every coarse fiber

For prescribed coarse links use the existing comparison field
\(R(3X+r,\mu)=1\) for \(r_\mu<2\) and
\(R(3X+r,\mu)=C(X,\mu)\) for \(r_\mu=2\).
This field is used only to compare group words; it need not lie in
the admitted collar.

The ordered tree-word proof in
[the original geometry certificate](overlap_joint_covariance_20261212.md)
still applies with arbitrary coarse links. For a crossing edge its
second path contains the actual prescribed three-link coarse product
and the internal tree path. Each interchange inserts a conjugate of
the actual fine plaquette or its inverse. The same 240 nonfixed rows
have length at most 18 and length-weighted column maximum 192.
Unitary telescoping and the exact SU(2) chord identity therefore give

\[
 \sum_{\rm hard\ e}\|U_e-R_e(C)\|^2
 \le192\sum_p\|U_p-1\|^2=384E .
 \tag{2}
\]

For each coarse face compare the two ordered boundary paths of length
six. Interchanging their two runs of three steps uses nine distinct
fine faces. Cauchy–Schwarz in these nine swaps gives the coarse
squared chord at most nine times the sum of these fine squared chords.
The nine tiles of distinct coarse faces are disjoint: either their
orientations differ, or their base cells differ, with transverse
coordinates on the coarse grid. Consequently

\[
 \sum_{\rm coarse\ p}\|C_p-1\|^2\le18E.
 \tag{3}
\]

Both inequalities hold on the complete original support. They use
actual ordered noncommuting link products.

## 3. Exact Haar integration and the nonextensive logarithm

Choose the recursive coarse spanning tree used in
[the signed-surface proof, section 2](signed_surface_dec12.md).
The change to its \(V_c-1\) frame coordinates has Haar Jacobian one.
Its block-constant adjoint rotations act on all hard links and all
fermion coordinates, have Berezin determinant one, and intertwine
\(Q_3\) with the original thermal seam. Thus its source-free scalar
frame integrals are normalized Haar integrals. Frame-dependent source
rows remain inside the full source integrals.

After this change, \(3V_c+1\) coarse links are independent of the tree.
For a lower bound on (1), put these links and all \(240V_c\) hard links
in chord balls of radius \(1/(4\sqrt\beta)\). Integrate every tree frame.
Each fine plaquette has chord at most \(1/\sqrt\beta\).
For \(\beta\ge960^2\), the literal lower bounds from the finite-coupling
proof give

\[
 Z(\beta)\ge
 156^{-486V_c}e^{-243V_c}
 \left(\frac{e^{-2/5}}{128}\right)^{486V_c}
 (768\beta^{3/2})^{-(243V_c+1)}.
 \tag{4}
\]

The balls are used only to lower-bound the denominator. The measure
whose moments are bounded is still (1) on its full support.

For the upper bound at \(\beta/2\), split its Wilson exponential into
two factors \(e^{-\beta E/4}\). Apply (2) to the first and (3) to the
second. Their respective chord coefficients are \(\beta/1536\) and
\(\beta/72\). Hard Haar integration can be translated to the centers
\(R_e(C)\) at every coarse field, without evaluating an overlap operator
at those centers.

The coarse independent-face integration has this order. In dimension
\(d\), with first extent \(n\) and transverse volume \(A\), integrate
the wrapping links along the transverse tree from leaves to root,
using one mixed wrapping face per child. Next integrate transverse
links in slices in descending order, using their preceding mixed
nonwrapping face. Recurse in the root slice. Each selected face
contains its integration variable once, and that variable occurs in
no later selected face. Haar translation and inversion therefore
remove one class integral at each step. The number of steps is

\[
 (A-1)+(d-1)A(n-1)+(d-2)(A-1)=(d-1)(nA-1).
 \tag{5}
\]

This is the existing signed-surface argument, now applied to the coarse
torus. In four dimensions it uses \(3(V_c-1)\) faces and leaves four
coarse holonomies. Those holonomies remain integrated with normalized
Haar measure in the upper envelope.

For the SU(2) chord \(r\), the exact radial Haar density is
\((2/\pi)r^2\sqrt{1-r^2/4}\,dr\), \(0\le r\le2\).
Thus

\[
 \int e^{-\beta r^2/b}\,dU
 \le\frac2\pi\int_0^\infty r^2e^{-\beta r^2/b}\,dr
 =\frac{b^{3/2}}{2\sqrt\pi\,\beta^{3/2}}.
 \tag{6}
\]

Use the original Pfaffian upper bound \(2^{486V_c}\) and
\(w(U_p)/w(1)\le1\). Equations (2), (3), (5), and (6) yield

\[
 Z(\beta/2)\le2^{486V_c}
 \left(\frac{1536^{3/2}}{2\sqrt\pi\,\beta^{3/2}}\right)^{240V_c}
 \left(\frac{72^{3/2}}{2\sqrt\pi\,\beta^{3/2}}\right)^{3V_c-3}.
 \tag{7}
\]

The exact residual exponent of \(\beta\) in (7)/(4) is

\[
 \frac32\big[(243V_c+1)-240V_c-(3V_c-3)\big]=6.
 \tag{8}
\]

Use the strict bounds \(\log312<6\), \(\log128<5\),
\(\log768<7\), \(1536^{3/2}/(2\sqrt\pi)<20000<e^{11}\),
and \(72^{3/2}/(2\sqrt\pi)<200<e^6\). They give

\[
\begin{split}
 \log\frac{Z(\beta/2)}{Z(\beta)}
 &<
 \left[243+486(6+5+2/5)+243\cdot7+240\cdot11+3\cdot6\right]V_c
 +7-18+6\log\beta\\
 &=\frac{50712}{5}V_c-11+6\log\beta\\
 &<11000V_c+6\log\beta.
\end{split}
 \tag{9}
\]

All original positive scalar factors other than \(e^{-\beta E}\)
are independent of \(\beta\). Differentiation under the compact
integral gives \(-\partial_\beta\log Z=\mathbb E_{\rm lift}E\) and
\(\partial_\beta\mathbb E_{\rm lift}E=-\operatorname{Var}_{\rm lift}E\).
Integrating over \([\beta/2,\beta]\) proves

\[
 \mathbb E_{\rm lift}E
 \le\frac{22000V_c+12\log\beta}{\beta}.
 \tag{10}
\]

## 4. Averaged hard fluctuations with the original frames shared

Draw the coarse links and the original fine frames from their
actual joint marginal in (1). Conditional on these values, draw the
two hard configurations independently. Write \(U,U'\) for the
resulting complete fine configurations. They have identical tree and
solved links in the shared coordinates.

Apply the squared triangle inequality through the same \(R(C)\) and
then (2). Both endpoint marginals are the original law, so

\[
 \mathbb E_{\rm lift}\sum_{\rm hard\ e}\|U_e-U'_e\|^2
 \le4\cdot384\,\mathbb E_{\rm lift}E.
 \tag{11}
\]

Coarse-cell translation preserves this full joint law. The original
thermal seam is restored by the full site-sign conjugation, whose
spinor-color determinant is one. Each edge type has \(V_c\) translates.
Every summand is nonnegative. Thus each fine link satisfies

\[
 \mathbb E_{\rm lift}\|U_e-U'_e\|^2
 \le M,\qquad
 M=\frac{3072}{\beta}
       \left(11000+\frac{6\log\beta}{V_c}\right).
 \tag{12}
\]

Here \(M\) is the bound already denoted by that letter in the source
comments. The shared frame rotations preserve each link difference
norm. Independent frames are not allowed in (12).

For the lifted source coefficients the correlated right inverse is
handled by the deterministic locality envelope of the preceding
same-coarse comment. Use shortest periodic fine distance \(d(x,y)\),
put \(\alpha=2^{-20}\), and retain its notation \(S=(1+2/\alpha)^4\).
Conjugating by \(e^{\alpha d(x,y)}\) changes the complete \(H\),
\(D_m\), and \(Q_3^TQ_3\) in norm by at most \(16\alpha\),
\(32\alpha\), and \(16\alpha\), respectively.
Since \(156\cdot48\alpha<1/2\), the conjugated full \(G_m\) has norm
at most 312. The conjugated sign resolvents have norm at most
\(2/\sqrt{1/2+t^2}\). Their full site-block product therefore obeys

\[
 \|[(H(U')\pm it)^{-1}G_m(U')]_{x,y}\|
 \le\frac{624}{\sqrt{1/2+t^2}}e^{-\alpha d(x,y)}.
 \tag{13}
\]

The periodic exponential row sum is at most
\((1+2/(e^\alpha-1))^4\le S\).
Apply this deterministic convolution envelope to the original
correlated vector before taking expectation. The eight incoming
hops and adjoint chord factor two yield constant \(16\sqrt M\).
The ordered sign-resolvent and inverse identities then give

\[
 \mathbb E_{\rm lift}\|[G_m(U)-G_m(U')]v\|^2
 \le2048\,156^4(1-m)^2 S^2M\|v\|^2.
 \tag{14}
\]

For the complete source congruence, its right row can depend on the
common frames. The use of (14) therefore needs a deterministic
sitewise majorant, not just a uniform total row norm. At each fine
site bound the pulled-back joint row by the sum of the retained-row
contribution through \(\sqrt3\,CQ_3^T\) and the original fine-row
site norm. Original frame rotations are unitary at each site, and
the retained contribution has its fixed block profile. This scalar
majorant is independent of the common frames. Its squared total norm
is at most \(4\|F_j\|^2\), by Cauchy–Schwarz between the two row
sectors and \(\|Q_3\|=1\). Use that majorant in (13) before the
joint expectation. The left pulled-back row has norm at most
\(2\|F_i\|\) pointwise. Thus the full source congruence contributes
exactly the stated further factor sixteen after squaring, without
assuming a conditional link bound at every fixed frame.
The independent-copy variance identity has a factor one-half.
Consequently, for fixed full source rows, including their unitary
rotations by the common frames,

\[
 \mathbb E_{\rm coarse,frames}
 \operatorname{Var}_{\rm hard}(F_iBF_j^T\mid{\rm coarse,frames})
 \le16384\,156^4(1-m)^2S^2M\,\|F_i\|^2\|F_j\|^2.
 \tag{15}
\]

Under the original complete source budget
\(\sqrt{159}\sum_i h_i\|F_i\|\le1/2\), the finite exterior exponential
and logarithm proof in the finite-coupling note applies in each
fiber. Minkowski in the full joint probability and its unordered
pair sum give

\[
\begin{split}
 \mathbb E_{\rm coarse,frames}
 \|\log\mathbb E_{\rm hard}e^{A_U}-\mathbb E_{\rm hard}A_U\|_h
 \le
 \min\left\{\frac{196608}{85}\,156^4(1-m)^2S^2M,
             \frac{48}{85}\,159^2\right\}
 \left(\sum_i h_i\|F_i\|\right)^4 .
\end{split}
 \tag{16}
\]

This retains all exterior degrees. The later frame integral still
acts on the complete exponential. In particular the exact
mass-one intermediate contact \(-1/78732\) and its complete retained
Berezin cancellation remain as proved in the original geometry note.
Equations (15)–(16) do not control variance of coarse or frame means.

## 5. Actual physical normalizer and the positive-mass coefficient

Now use the original physical probability, after complete retained
integration. Its gauge density is proportional to
\(p(D_m(U))e^{-\beta E}\prod_p w(U_p)/w(1)\). The exact UV20
identity supplies this equality, including its full vacuum factor.

Use \(N=32\cdot3^j\), \(j\ge1\), and \(\beta/\log N\) in a fixed
positive compact interval. Then \(V=N^4=81V_c\).
The [same-mass pressure theorem and thermal grid, sections 1–4](thermal_mass_response_dec12.md)
give a volume-uniform lower bound on
\(V^{-1}\log p(D_m(1))\), uniformly for \(0\le m\le1\), and a
bounded error between physical and free-times-pure-gauge log density.
Hence a pressure constant \(C\), independent of \(m\) and of the
refining volume, satisfies

\[
 Z_{\rm phys}(\beta)\ge e^{-CV_c}Z_{\rm g}(\beta),\qquad
 Z_{\rm phys}(\beta/2)\le Z_{\rm g}(\beta/2).
 \tag{17}
\]

The second inequality is the pointwise bound \(p(D_m)\le1\);
it does not require the pressure theorem at \(\beta/2\).
Increase \(C\) if necessary over the finite initial range on which
the stated pressure comparison holds. Its dependence is only on
the fixed coupling interval and original collar.

For the pure gauge integral, (4) and (7) omit the Pfaffian
factors, so (9) still holds with \(Z_{\rm g}\). Applying the action
derivative to the actual positive physical integral yields

\[
 \mathbb E_{\rm phys}E
 \le\frac2\beta\big[(C+11000)V_c+6\log\beta\big].
 \tag{18}
\]

Draw the coarse links and original frames from their physical
joint marginal, and the hard copies independently conditional on
these common values. The proof of (11)–(12) gives

\[
 \mathbb E_{\rm phys}\|U_e-U'_e\|^2\le M_{\rm phys},\qquad
 M_{\rm phys}=\frac{3072}{\beta}
       \left(C+11000+\frac{6\log\beta}{V_c}\right).
 \tag{19}
\]

Equation (19) includes \(m=0\) as a statement about the positive
physical gauge probability. It does not identify that probability
with the lifted scalar probability.

For inverse and source estimates require \(0<m\le1\).
The original half-overlap circle gives \(\|D_m^{-1}\|\le1/m\).
Set \(\alpha=m/128\) and again \(S=(1+2/\alpha)^4\), now with this
physical mass-dependent value. The complete exponential conjugation
changes \(H\) by at most \(16\alpha\) and \(D_m\) by at most
\(32\alpha\). Neumann's identity therefore bounds the conjugated
\(D_m^{-1}\) by \(2/m\) and the conjugated sign resolvents by
\(2/\sqrt{1/2+t^2}\). The correlated full right vector has the
deterministic site envelope

\[
 \frac4{m\sqrt{1/2+t^2}}
 \sum_y e^{-\alpha d(x,y)}\|v_y\|.
 \tag{20}
\]

Eight incoming hops with adjoint chord factor two give
\(16\sqrt{M_{\rm phys}}\) times this envelope. Use the ordered
endpoint identities, the left inverse bound \(1/m\), and
\(\int_0^\infty(1/2+t^2)^{-1}dt=\pi/\sqrt2\).
Their exact squared coefficient is
\(16^2\cdot4^2/2=2048\). Thus

\[
 \boxed{\mathbb E_{\rm phys}
 \|[D_m(U)^{-1}-D_m(U')^{-1}]v\|^2
 \le\frac{2048}{m^4}(1-m)^2S^2M_{\rm phys}\|v\|^2.}
 \tag{21}
\]

For complete fixed rows \(F_i,F_j\), multiplication by the original
unitary charge form gives the same bound times
\(\|F_i\|^2\|F_j\|^2\) for the difference of
\(F_iD_m^{-1}C^{-1}F_j^T\). Its averaged conditional variance is
one-half of this copy difference. These are fluctuations of the
exact two-source coefficient after full physical normalization.
For physical fine rows rotated by the shared original frames,
each site norm is unchanged, so (20) remains a deterministic
envelope with no additional joint-row factor.
The connected Grassmann expectation of two bilinears includes
additional contractions and is not identified with this variance.

If \(V_c\ge\log\beta\), \(0<m\le1\), and \(m\ge\beta^{-1/24}\), then

\[
 S=(1+256/m)^4\le(257/m)^4,\qquad
 m^{-4}S^2\le257^8m^{-12}\le257^8\sqrt\beta.
 \tag{22}
\]

Substitution into (21) gives

\[
 \boxed{\mathbb E_{\rm phys}
 \|[D_m(U)^{-1}-D_m(U')^{-1}]v\|^2
 \le
 \frac{6291456\cdot257^8(C+11006)}{\sqrt\beta}
 (1-m)^2\|v\|^2.}
 \tag{23}
\]

The condition \(V_c\ge\log\beta\) holds eventually on the declared
refining family. The mass-zero physical inverse, current rows with
gauge dependence, mass derivatives, all higher physical source
degrees, physical rescaling, and arbitrary-depth admission require
separate bounds. A slowly vanishing positive mass is not substituted
for the prescribed massless hierarchy.

## 6. Reproduction, attribution, and unchanged acceptance

Run the new independent exact checker from the repository root:

    python -I -B n1/research/joint65_20261211/check_whole_coarse_haar_covariance_20261212.py

The checker verifies noncommuting selected-face pivot incidences,
the recursive tree and residual holonomies, disjoint fine tiles,
and exact rational constants. Its measured assertion count and
source hashes are recorded in the integration receipt. The source
comment's 18,281 JavaScript assertions were author-reported; no
original executable was attached, so they are not represented as
replayed here. Existing hard-word and full-source checks have their
own pinned receipts.

The [separate analytic review](reviews/whole_coarse_haar_covariance_review_20261212.md)
checks the physical denominator, conditional frames, source scope,
and the positive-mass rate. Its role is internal AI review.
The recursive independent-face argument is credited to the prior
signed-surface proof. This packet adds a maintained proof and exact
verification of the existing issue-comment derivation, with its
scope corrections, rather than attributing it to a new research author.

The canonical score at the input remains Wilson–Majorana
\(1752/25\) and adjoint overlap \(352/5\).
No score increase is requested for this packet. The physical massless
source requirement, coarse/frame-mean covariance, interacting
next-step admission, and continuum supersymmetry remain open.
