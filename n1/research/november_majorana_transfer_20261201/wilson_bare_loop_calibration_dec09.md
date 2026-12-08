# Original Wilson bare-loop calibration and its renormalization gap

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro, /root.
Date: 9 December 2026, Asia/Shanghai. Task
november-majorana-source-pressure-20261201; Issue #270; coordination #134.
Input main: 2dfa7aa14f60c34d65ca5c51d4eab31b473c1919.
Investigated gate: C16. This finite bare-loop result is unscored; it does not supply a renormalized physical coupling condition.

The new result calibrates a **bare loop of fixed physical geometry** at every cutoff in the original interacting finite measure, with explicit lower and upper bounds on a selected bare-coupling root. The lower bound forces the Wilson parameter to infinity. The loop's perimeter and corner renormalizations remain uncontrolled, so this condition does not identify a renormalized interaction scale. It supplies no C16 credit, complete renormalization recursion, or critical mass.

The independent-center-edge strengthening in Section 3 was suggested by
ChatGPT GPT-6 Astra Pro /root/scope_audit_dec09. A different agent reviews
the complete analytic proof and checker.

## 1. Original measure and fixed physical geometry

Use the original Wilson action, full adjoint Majorana Pfaffian, original
orientation, zero topological angle, periodic space and antiperiodic
thermal time. The exact input equations are in

- [Original source/current definition](../stage30_20261124/wilson/ward/current_and_ward.md),
  blob 05529a8a27a14f7d99d927dc5f1daac5a51e85f5.
- [Actual equation-distribution law](wilson_equation_distributions_dec07.md),
  blob 3e30c28545f76b2563ca8681e35fe39fafca7275: the nonnegative
  oriented full vacuum Pfaffian and the physical grid used below.
- [Original inverse theorem](wilson_quadratic_amputation_dec07.md),
  blob 0fa2e28964fa6c31669f3cb57891e88e66e4af18: full
  nonnormal accretive Wilson matrix, not a Dirac determinant replacement.
- [Exact original blocking](../stage30_20261124/wilson/exact_blocking.md),
  blob e002bf79664cbee709479407f7ae9a9728935fc1: every retained
  coordinate and the original normalized Haar/Berezin source pushforward.

Keep the existing physical grid and bare mass

\[
a_n=\frac1{36\,3^n},\qquad N_n=36\,3^{2n},\qquad
a_nN_n=3^n,\qquad m_n=0,\qquad\kappa_n=\frac18 .
\tag{1}
\]

All four lattice extents are \(N_n\). Replace only the previously arbitrary
choice \(\beta_n=4\log N_n\) by the actual calibrated root defined below.
The original parameter relation is \(\beta_n=4/g_n^2\).
Results previously proved only on the logarithmic path are not
automatically transferred to this new coupling sequence.

Use the same fundamental Wilson-loop source convention
\(W=\tfrac12\operatorname{tr}_{\mathbf2}U_{\rm loop}\).
Fix a spatial rectangular loop at one fixed physical base point with
side lengths \(1/3\) and \(1/4\). At cutoff \(n\) its side lengths in
links are \(12\,3^n\) and \(9\,3^n\); it bounds exactly
\(108\,3^{2n}\) elementary plaquettes. It is contractible and has no
repeated link. Write \(W_n\) for this **one fixed physical observable**
sampled at that cutoff. Its position is immaterial by finite translation
invariance. The bare-loop calibration condition is exactly

\[
\boxed{\langle W_n\rangle_{\beta_n,m=0}=\frac34 .}
\tag{2}
\]

This is a finite-cutoff condition defined by a bounded fundamental Wilson-loop cylinder.
It is not a plaquette condition whose physical support shrinks to a
point, nor a perturbative definition. No previously assumed physical
mass condition is replaced by (2).

For every finite \(n\), the denominator is strictly positive at every
real \(\beta\ge0\). This follows from the full oriented nonnegative
Pfaffian and a positive neighborhood of the identity links, made
quantitative in Section 4. The finite numerator and denominator are
entire in \(\beta\); their ratio is real analytic on this real domain.

## 2. An exact endpoint at zero gauge coupling parameter

At \(\beta=0\), multiply one selected loop link by the central element
\(-1\). Its Haar measure is invariant, its adjoint transport is unchanged,
and therefore the entire original adjoint Majorana polynomial and
vacuum Pfaffian are unchanged. The fundamental loop changes sign
because that link occurs once. The original normalized integral gives

\[
\langle W_n\rangle_{\beta=0,m=0}=0 .
\tag{3}
\]

The transformation changes no spinor, topological weighting, or source
sector. It is a change of integration variables in the unchanged compact
Wilson domain. It is not an available argument for the overlap route's
fundamental admissibility collar.

## 3. A cutoff-dependent lower bound forcing the ultraviolet endpoint

Select all \(12\,3^n\) links on one straight side of the rectangle.
No two of these collinear links lie in a common elementary plaquette.
The side is shorter than the spatial period, so no wrapping
identification changes this fact.

Disintegrate each selected SU(2) Haar variable over its adjoint image
and its two central lifts. A measurable choice of one lift suffices;
both signs are retained. Condition on all those adjoint images and
all other links. The original full Pfaffian does not depend on any of
the selected signs. Since no plaquette contains two selected links,
the Wilson gauge weight separates in these signs. Each sign has
conditional weight

\[
\frac{\exp(\beta s h)}{2\cosh(\beta h)},\qquad
s\in\{-1,1\},\qquad |h|\le6,
\tag{4}
\]

where \(h\) is the sum of the six affected normalized plaquette traces
with that sign removed. Each normalized trace is in \([-1,1]\).
Thus its conditional mean is \(\tanh(\beta h)\).
The selected signs are conditionally independent. The loop contains
their product times a remaining trace of absolute value at most one.
Integrating every conditional variable proves the exact bound

\[
|\langle W_n\rangle_{\beta,m=0}|
\le \bigl(\tanh(6\beta)\bigr)^{12\,3^n}.
\tag{5}
\]

This also follows as an undivided inequality after summing the signs
and multiplying by the nonnegative Pfaffian. Hence no division by a
zero vacuum density is used on a singular stratum.

Any solution of (2) consequently obeys

\[
\boxed{\displaystyle
\beta_n\ge
\frac1{12}\log
\frac{1+(3/4)^{1/(12\,3^n)}}{1-(3/4)^{1/(12\,3^n)}} .}
\tag{6}
\]

In particular \(\beta_n\to\infty\) and \(g_n^2=4/\beta_n\to0\).
Indeed for any finite \(B\), the number \(\tanh(6B)\) is strictly
below one, so its powers \(12\,3^n\) tend to zero and eventually
contradict (2) if \(\beta_n\le B\). No logarithmic expansion,
monotonicity of the loop expectation, or universal beta function is
assumed.

## 4. A complete finite-cutoff upper bound

In this section \(V=N_n^4\) is the number of four-dimensional sites;
\(N_t=N_n\) is the antiperiodic time extent. Write

\[
A=108\,3^{2n},\qquad
\delta=\frac1{8A},\qquad
r=\min\left\{\frac1{16N_t},
              \sqrt{\frac{\delta}{96V}}\right\}.
\tag{7}
\]

These are explicit constants for the following finite-volume bound,
not new physical parameters.

Let every fundamental link satisfy \(\|1-U_e\|\le r\).
For the actual free massless Wilson matrix with antiperiodic time,

\[
\sigma_{\min}(D_W(1))
\ge2\sin\frac{\pi}{2N_t}\ge\frac2{N_t}.
\tag{8}
\]

To verify the first inequality, at any allowed momentum the squared
singular value is
\((\sum_\mu(1-\cos p_\mu))^2+\sum_\mu\sin^2p_\mu\).
All \(1-\cos p_\mu\) are nonnegative; retaining the temporal terms
gives \(2(1-\cos p_0)\), whose minimum uses
\(|p_0|=\pi/N_t\) modulo \(2\pi\). The second inequality follows from
\(\sin x\ge2x/\pi\) on \(0\le x\le\pi/2\).

The adjoint difference is at most twice the fundamental difference.
The complete eight-hop Wilson expression therefore gives the valid
bound

\[
\|D_W(U)-D_W(1)\|\le16r\le N_t^{-1}.
\tag{9}
\]

It follows that every singular value is at least \(N_t^{-1}\).
The charge-normalized oriented vacuum Pfaffian, whose square is
\(\det D_W\), is nonnegative by the original Wilson input, and hence

\[
\frac{\operatorname{Pf}(CD_W(U))}{\operatorname{Pf}(C)}
\ge N_t^{-6V}
\tag{10}
\]

in this neighborhood, with the source's negative-exponent orientation.
The possible sign from replacing \(CD_W\) by \(-CD_W\) is
\((-1)^{6V}=1\); it changes none of (10).

For all gauge fields, the original \(\|D_W\|\le8\) gives the upper
Pfaffian bound \(8^{6V}\). One direct proof of this norm estimate
uses the complete directional hopping expression \(((1-\gamma_\mu)T_\mu+(1+\gamma_\mu)T_\mu^\dagger)/2\). Multiplying its adjoint by itself gives the identity, using \(T_\mu^\dagger T_\mu=1\), \(\gamma_\mu^2=1\) and their commutation. Each corresponding identity-minus-hopping term has norm at most two. This calculation retains the full spinor space.

Let \(S_g=\sum_p(1-W_p)\), so the gauge factor is \(e^{-\beta S_g}\).
There are \(6V\) elementary plaquettes. The link neighborhood gives

\[
\|1-U_p\|\le4r,\qquad
1-W_p=\tfrac12\|1-U_p\|^2\le8r^2,\qquad
S_g\le48Vr^2\le\delta/2 .
\tag{11}
\]

The normalized SU(2) Haar probability of a link ball is at least
\(8r^3/(3\pi^3)\). In the exact angular density
\((2/\pi)\sin^2\theta\,d\theta\), the interval \(0\le\theta\le r\)
lies in the operator-norm ball because \(2\sin(\theta/2)\le\theta\);
integrating \(\sin\theta\ge2\theta/\pi\) proves the lower bound.
Here \(r\le1/(16N_t)<\pi/2\).

There are \(4V\) independently integrated links. Equations (10)–(11)
therefore give a complete denominator lower bound, while the global
Pfaffian bound gives the corresponding tail upper bound:

\[
\begin{aligned}
Z_\beta&\ge
N_t^{-6V}\left(\frac{8r^3}{3\pi^3}\right)^{4V}
e^{-\beta\delta/2},\\
\mathbb P_\beta(S_g>\delta)
&\le
(8N_t)^{6V}
\left(\frac{3\pi^3}{8r^3}\right)^{4V}
e^{-\beta\delta/2}.
\end{aligned}
\tag{12}
\]

For the rectangle, the exact lattice surface identity expresses its
holonomy as an ordered product of the \(A\) face holonomies conjugated
to the loop base point. Telescoping the product of unitaries and
Cauchy–Schwarz give

\[
1-W_n
=\tfrac12\|1-U_{\rm loop}\|^2
\le A\sum_{p\text{ in rectangle}}(1-W_p)
\le A S_g .
\tag{13}
\]

Thus \(1-W_n\le1/8\) on \(S_g\le\delta\), and always
\(0\le1-W_n\le2\). At the explicit finite parameter

\[
\boxed{\displaystyle
\overline\beta_n=
\frac2\delta\left[
\log32+6V\log(8N_t)
+4V\log\frac{3\pi^3}{8r^3}\right]}
\tag{14}
\]

equation (12) is at most \(1/32\). Therefore

\[
\langle1-W_n\rangle_{\overline\beta_n,0}
\le\frac18+\frac2{32}=\frac3{16}<\frac14 .
\tag{15}
\]

Every factor in this bound is stated; no unspecified finite-volume
prefactor or sign-quenched comparison is hidden. It is deliberately
only a finite-cutoff upper bound, not a summable renormalization
remainder.

## 5. A selected actual trajectory and its precise limitations

Equations (3), (15) and continuity show that the set

\[
\left\{\beta\in[0,\overline\beta_n]:
\langle W_n\rangle_{\beta,0}=\frac34\right\}
\tag{16}
\]

is nonempty and compact. Define \(\beta_n\) as its least member.
This completely specifies one bare coupling at each cutoff, without
a uniqueness or monotonicity assertion. Equations (6) and (14) bound
it explicitly, and (6) forces the ultraviolet limit. The original
full source functional with this parameter has exactly the fixed
physical loop reading (2).

The original normalized blocking kernels preserve that reading at
every finite admitted depth when the same marked loop is transported
by the exact source pushforward. The November normalized-reading
mechanism in
yang-mills-group/OpenAI-QCD-20261104,
commit 53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7,
proof/YM/Massive/Reservoir/Pixels.lean,
blob a936323955675217d8411c3479c583acbffd609d,
declarations visible_ratio and active_step, was inspected with its
actual-run and normalization hypotheses. Here this finite identity
comes directly from the original Wilson Haar/Berezin blocks; no
donor quantitative running trajectory or massive estimate is imported.

This supplies an exact relation between a bare coupling and a raw loop at fixed physical geometry, and proves that its selected sequence has \(\beta_n\to\infty\). It does **not** prove that its stepwise
relevant/marginal recursion closes, that it has the perturbative
universal running coefficient, or that its nonperturbative remainder
is controlled in the full induction domain. The bare mass remains
zero and is not certified as the interacting critical mass.

The fixed loop condition is not a non-Gaussian interaction witness:
a Gaussian theory with suitably defined composite observables can
also have a nontrivial Wilson-loop reading. The physical loop itself
has not been proved to converge as an operator-valued distribution
on this new sequence. Previous continuum conclusions tied to
\(\beta_n=4\log N_n\) are not reasserted here. Only the exact loop
expectation and finite identities explicitly proved above transfer.

The key failed inference is identifying (2) with a renormalized interaction condition. The proof has not controlled or subtracted the loop's local perimeter and corner renormalizations. Fixing the raw reading may therefore constrain cutoff-dependent loop normalization or select a faster weak-coupling family; a finite nonzero bare loop is not an interaction witness. A suitable force or Creutz-ratio condition would require its own complete cancellation, endpoint and existence proof.

The finite theorem is preserved as an **unscored** result. C16 remains open, and no B08 mass credit, D05 interaction credit, general continuum credit, or overlap-route credit is requested.

