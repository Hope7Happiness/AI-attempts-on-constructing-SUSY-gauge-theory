# A zero-mode-safe flat-comparator expansion for the compensated mark

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap unrestricted normalization. OpenAI Codex `/root`, 19 December
2026, continuing merged PRs #658--#660. Input main
`8ee87dd7b868d244ba638e31a1dd2d58d59bf86b`.

**Status.** This note proves an exact deterministic perturbation formula for
the compensated mark around the complete commuting flat `SU(2)` family.  Its
linear term vanishes in every Fourier/color direction normal to that family,
so a perturbative interacting proof can start with a quadratic weighted
budget.  The formula remains finite at exact overlap kernels.  The required
one-power expectation of that budget under the complete physical law is not
proved here, so this is not an interacting normalization theorem or a score
claim.

## 1. The scalar function has no massless inverse

Let `H=D^*D`, so `0<=H<=1`, and put

\[
 s={1\over4N^2},\qquad
 A_s(H)=s+(1-s)H,\qquad B_s(H)=4s+(1-4s)H .              \tag{1}
\]

For one eigenvalue `v` define

\[
 r_s(v)={s(1-v)\over v+s(1-v)},\qquad
 F_s(v)={r_s(v)^2\over1+3r_s(v)}
 ={s^2(1-v)^2\over A_s(v)B_s(v)}.                       \tag{2}
\]

Counting all complex spin/color/site slots, the quartet convention of #658
is exactly

\[
 Q_N(H)={3\over4}\operatorname{Tr}F_s(H).                \tag{3}
\]

The useful partial fraction and derivative identities are

\[
\begin{aligned}
 F_s(v)&={s^2\over(1-s)(1-4s)}
 +{s\over3(1-s)A_s(v)}-{s\over3(1-4s)B_s(v)},\\
 F_s'(v)&={s\over3}\{B_s(v)^{-2}-A_s(v)^{-2}\},\\
 F_s''(v)&={2s\over3}\{(1-s)A_s(v)^{-3}
                         -(1-4s)B_s(v)^{-3}\}\ge0 .      \tag{4}
\end{aligned}
\]

They hold for `0<s<1/4`; the first constant is also
`s^2/(4s^2-5s+1)`.  In particular

\[
 F_s(0)={1\over4},\qquad F_s'(0)=-{5\over16s},\qquad
 F_s''(0)={21-20s\over32s^2}.                            \tag{5}
\]

Thus exact thermal resonance and accidental kernels cause large derivatives
at the auxiliary scale but no undefined inverse.  Each zero quartet still
contributes `3/4`, as in #660.

## 2. Exact global remainder between two contractions

Let `H_0,H_1` be arbitrary positive Hermitian contractions on the same finite
space, set `E=H_1-H_0`, `H_t=H_0+tE`, and evaluate (1) at `H_t`.  Direct
differentiation of the two resolvents in (4) gives

\[
\begin{aligned}
 Q_N(H_1)-Q_N(H_0)-{3\over4}\operatorname{Tr}F_s'(H_0)E
  ={s\over2}\int_0^1(1-t)\big[&(1-s)
 \operatorname{Tr}(A_s(H_t)^{-1}E A_s(H_t)^{-1}E A_s(H_t)^{-1})\\
 &-(1-4s)
 \operatorname{Tr}(B_s(H_t)^{-1}E B_s(H_t)^{-1}E B_s(H_t)^{-1})
 \big]dt .                                                \tag{6}
\end{aligned}
\]

In an eigenbasis of `H_t` the first trace is
`sum_ij |E_ij|^2/(a_i^2 a_j)`, and similarly for the second.  Since
`A_s(H_t)<=B_s(H_t)`, every summand in the bracket is nonnegative.  Hence the
left side of (6) is nonnegative and is at most the same integral with the
second trace deleted.  Equation (6) is global on the convex set of positive
contractions; it assumes neither a gap of `H_0` nor small operator norm of
`E`.

Suppose now that a link-field parametrization gives
`E=K+R`, where `K` is the derivative at a chosen flat comparator and `R` is
the exact nonlinear remainder.  Whenever
`Tr F_s'(H_0)K=0`, (6) yields the sufficient one-power bound

\[
\begin{aligned}
 |Q_N(H_1)-Q_N(H_0)|\le
 {s\over4}\big(&\|A_s(H_0)^{-1}R A_s(H_0)^{-1}\|_1
              +\|B_s(H_0)^{-1}R B_s(H_0)^{-1}\|_1\big)\\
 &+{s(1-s)\over2}\int_0^1(1-t)
 \operatorname{Tr}(A_s(H_t)^{-1}E A_s(H_t)^{-1}E A_s(H_t)^{-1})dt . \tag{7}
\end{aligned}
\]

The norm in (7) is the trace norm.  The first line pays the nonlinear mean;
the second is a weighted quadratic fluctuation.  No massless resolvent occurs.

## 3. Why the normal first variation vanishes

Take a commuting constant background from #660 and Fourier transform the
periodic gauge perturbation.  The flat Wilson kernel, its sign and `H_0` are
diagonal in lattice momentum and in the neutral/charged adjoint weights.  A
link perturbation with nonzero gauge momentum `k` changes fermion momentum
from `p` to `p+k`.  The first derivative of the sign has the same transfer:
in either its contour or real-resolvent formula the two unperturbed
resolvents are diagonal and the differentiated Wilson kernel is the only
momentum-changing factor.  Therefore

\[
 \langle p,c|K|p,c\rangle=0\quad(k\ne0),qquad
 \operatorname{Tr}F_s'(H_0)K=0.                           \tag{8}
\]

For `k=0`, an off-Cartan adjoint perturbation changes the root weight and has
zero diagonal in the neutral/charged basis, so (8) again holds.  A constant
Cartan perturbation is tangent to the exact flat-holonomy family and is
absorbed by moving the comparator angles.  Consequently every direction
normal to the full flat family is stationary.  This is an exact selection
rule before blocking, not a claim that the physical measure is concentrated
near that family.

The Wilson sign entering this differentiation is safe on the full flat
family: at a putative zero of its symbol all sine components vanish, while
its scalar Wilson component is an odd nonzero integer.  Compactness then
gives a positive flat-family Wilson-kernel gap.  This statement concerns the
kernel used to define the overlap, not a gap of the massless overlap itself.

## 4. The remaining interacting budget

Combining (7) with #660 proves the following precise sufficient condition.
Choose a measurable flat comparator, absorb its constant Cartan mode, and
decompose the exact `H-H_0` into its normal linear part and nonlinear
remainder.  If the physical massless one-power expectation of the right side
of (7) is `O(1+log N)`, uniformly including resonant comparator angles, then

\[
                 \mathbb E_0 Q_N=O(1+\log N).             \tag{9}
\]

This is the scale needed by the fourth-trace route of #658.  The hypothesis
preceding (9)--including a gauge-compatible measurable
comparator/decomposition and the physical expectation bound--is not proved.
It requires a weighted second-order estimate, not a classical dimension
bound; one- or two-loop running with a uniform remainder could supply it
because the normal linear term has been removed exactly.

The clipped pressure allowance `C V beta^(-53/50)` does not imply (7), even
after its translated `beta^(-3/50)` trace gain: it is extensive whereas a
single low quartet has order-one weight.  The earlier cyclic alternative
still needs at least `beta^(3/50)` growth at fixed relative strength for a
persistent noncontact term.  Likewise, conditioning (7) and then discarding
the conditioning must retain the variance of the discarded conditional
means from the one-power prediction inequalities; (8) does not cancel that
variance.

Thermal resonance and accidental kernels are included algebraically by
(5)--(7).  Charged-sector saturation is not: a kernel-saturating physical
source can remain nonzero where the vacuum Pfaffian vanishes.  The auxiliary
two-mass statistic is only evaluated under the original physical law and is
not a soft replacement source.  Image multiplicities, saturated source
coefficients, the complement of any flat collar, and the actual bound in
(9) remain open.  No C14--C18 gate, trajectory matching, ledger edit or score
change is requested.  PRs #600 and #603 remain untouched.
Unlike merged #662, this note integrates no fluctuating layer and proves no
site-transfer or terminal-top comparison.

## 5. Reproduction

Run

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_compensated_hessian_dec19.py
```

The checker verifies the rational identities, zero-mode values, positivity
of every scalar divided-difference kernel on a large rational grid, the
matrix resolvent identity with exact zero eigenvalues and the global integral
remainder.  It tests finite matrix representatives of the Fourier/color
cancellations; the exact overlap selection rule is proved analytically in
section 3, and the checker neither differentiates the full link-dependent
overlap operator nor integrates the gauge law.

