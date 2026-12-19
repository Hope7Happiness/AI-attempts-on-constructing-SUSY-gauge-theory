# The smooth relative phase controls the complete physical low-quartet count

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap unrestricted normalization. OpenAI Codex `/root`, 19 December
2026, continuing merged PRs #637 and #646.

**Status.** This note converts the complete physical tail count of #646 into
the smooth same-strength relative-phase moments of #637.  It makes the
quartic phase moment, and hence a possible one- or two-loop estimate with a
bounded complete-law remainder, a direct supplier for the collision gate.
The required uniform interacting moment bound is not proved here.  No
C14--C18 gate, continuum limit, ledger edit or score is claimed.

## 1. Same-strength complete matrices

Fix one reduced physical strength `0<u<=1`.  Let `A=A_u` be the actual
complete terminal quadratic and let `B=B_u` be the physical safe-flat
predictor in the same translated frame, at the same strength and with the
same physical source.  Its fixed safe-chart extension is predictor-only: it
does not replace or modify the actual endpoint density, terminal source or
physical law.  The estimate of #613 and #637 gives

\[
 \sigma_{\min}(B)\ge
 b:=\left(1+{1\over16l}\right)^{-1/2},
 \qquad l=3\,32^4.                                      \tag{1}
\]

Set

\[
 D=(A-B)^*(A-B),\qquad Q_r=E_u\operatorname {Tr}D^r
 \quad(r=1,2,\ldots).                                   \tag{2}
\]

The trace is over the full terminal space.  No terminal sector is removed.
For the outgoing squared singular values once per exact physical adjoint
quartet, write `1-x_i`.  Thus the complete physical count of #646 is

\[
 N_\tau=\#\{i:x_i>\tau\}
 ={1\over4}\operatorname {rank}
 1_{\{A^*A<1-\tau\}}.                                  \tag{3}
\]

Charged copies, image multiplicities, thermal modes and exact or accidental
kernels are all retained in (2) and (3).

## 2. Complete tail--moment theorem

Choose a fixed threshold

\[
 1-b^2<\tau<1,
 \qquad g_\tau=b-\sqrt{1-\tau}>0.                       \tag{4}
\]

Let `E_tau` be the full right singular subspace of `A` with singular value
strictly below `sqrt(1-tau)`.  Exact adjoint quartet multiplicity gives

\[
 \dim_{\mathbb C}E_\tau=4N_\tau.                       \tag{5}
\]

For every unit vector `e` in this subspace,

\[
 \|(A-B)e\|
 \ge\|Be\|-\|Ae\|
 >b-\sqrt{1-\tau}=g_\tau.                              \tag{6}
\]

The min--max principle applied to `D` therefore puts at least `4N_tau`
eigenvalues of `D` at or above `g_tau^2`.  For every integer `r>=1`,

\[
 \boxed{\quad
 N_\tau\le {\operatorname {Tr}D^r\over4g_\tau^{2r}},
 \qquad
 E_uN_\tau\le {Q_r\over4g_\tau^{2r}}.
 \quad}                                                  \tag{7}
\]

No degeneracy of `D` is assumed.  The factor four comes only from the exact
quartet multiplicity of the actual terminal quadratic.  The constant in
(7) is limiting-sharp under only the singular-value floor (1): on an
algebraic quartet take `B=bI` and let `A` increase to
`sqrt(1-tau)I` from below.  This sharpness fixture is not asserted to obey
the terminal-circle relation or to occur under the physical gauge law.

In particular, the requested fixed-threshold strict mean-count estimate is
reduced to the smooth moment inequality

\[
 \boxed{\qquad Q_r<4g_\tau^{2r}\quad\Longrightarrow\quad
 E_uN_\tau<1.\qquad}                                    \tag{8}
\]

At the concrete fixed threshold `tau=3/4`,

\[
 g_{3/4}=b-{1\over2},\qquad
 Q_1<4\left(b-{1\over2}\right)^2
 \quad\hbox{or}\quad
 Q_2<4\left(b-{1\over2}\right)^4                     \tag{9}
\]

is sufficient.  These are unrestricted-law statements in the original
massless-vacuum units, not soft-probe estimates.

## 3. Direct collision and variance suppliers

Let

\[
 d(u)=E_u\sum_i x_i,qquad q(u)=E_u\sum_i x_i^2.         \tag{10}
\]

Substitution of (7) into the sharp one-threshold inequality of #646 gives

\[
 \boxed{\quad
 q(u)\le \tau d(u)+
 {1-\tau\over4g_\tau^{2r}}Q_r.
 \quad}                                                  \tag{11}
\]

Hence the single explicit smooth-moment condition

\[
 \boxed{\qquad
 \tau d(u)+{1-\tau\over4g_\tau^{2r}}Q_r<1
 \qquad}                                                 \tag{12}
\]

closes the #641 collision gate and yields its fixed positive
least-singular-value event after the already-proved strength transfer.

For `r=1`, put

\[
 L_G=Q_1=E_u\|A-B\|_{\rm HS}^2                         \tag{13}
\]

for any physical conditioning sigma-algebra `G` with `B` measurable.  If
`M_G=E_u[A\mid G]` and `V_G` is the conditional Hilbert--Schmidt covariance,
then the prediction identity of #634 is exactly

\[
 L_G=E_u\operatorname {Tr}V_G
       +E_u\|M_G-B\|_{\rm HS}^2.                        \tag{14}
\]

Thus conditioning cannot discard the mean-square prediction term.  Combining
(7) with the one-power variance inequality of #646 gives

\[
 \operatorname {Var}_u\!\left(\sum_i x_i\right)
 \le u d'(u)-(1-\tau)
 \left(d(u)-{L_G\over4g_\tau^2}\right).                \tag{15}
\]

For the same `G`, its left side remains the complete total variance

\[
 E_u\operatorname {Var}_u\!\left(\sum_i x_i\mid G\right)
 +\operatorname {Var}_u\!\left(E_u[\sum_i x_i\mid G]\right). \tag{16}
\]

Equations (14) and (16) retain both discarded conditional means explicitly.

## 4. Quartic phase target for perturbation theory and chirality

For the measurable Hermitian relative phase `K=Arg((2B-1)^*(2A-1))` of
#637, functional calculus gives

\[
 D=\sin^2(K/2),\qquad D^2\le {K^4\over16}.              \tag{17}
\]

Consequently

\[
 \boxed{\quad
 E_uN_\tau\le
 {E_u\operatorname {Tr}K^4\over64g_\tau^4},
 \qquad
 q(u)\le\tau d(u)+
 {1-\tau\over64g_\tau^4}E_u\operatorname {Tr}K^4.
 \quad}                                                  \tag{18}
\]

At `tau=3/4`, the fixed-threshold target is the literal inequality

\[
 E_u\operatorname {Tr}K^4
 <64\left(b-{1\over2}\right)^4.                        \tag{19}
\]

This is the precise place where one- or two-loop anomalous running and
chiral first-variation identities can enter before blocking.  They must
control the complete phase and a bounded remainder under the physical gauge
law.  A formal cancellation of the scalar character, or a calculation on a
soft probe, does not prove (19).  Chart exits occur at `K` eigenvalue `pi`
and are charged maximally by `Tr K^4`; they are not removed by the expansion.

## 5. Obstruction tests and remaining estimate

If a terminal quartet is an exact or accidental kernel, then it belongs to
`N_tau` for every `tau<1`; (6) forces the corresponding relative-phase
moment cost.  At thermal relative resonance `(2B-1)^*(2A-1)=-1`, `D=1`, so
every resonant terminal direction contributes one to every `Tr D^r`.
Charged-sector saturation and coincident image copies contribute with their
literal multiplicities.

The extensive clipped pressure error does not imply (8), (12), or (19).
The translated `beta^(-3/50)` gain is preserved only if the right side of
(11) reaches the matching scale.  A persistent fixed-relative-strength
noncontact term still requires at least `beta^(3/50)` cyclic growth to defeat
that gain.

The remaining physical task is therefore a cutoff-uniform strict estimate
for one of `Q_1`, `Q_2`, or `E_u Tr K^4` at a fixed positive strength and
threshold, with the complete source and bounded perturbative remainder.
Nothing in this note supplies that interacting estimate or a full limit.
No topology component, charge sector, source, terminal image or research
route is pooled.  Open research PR #600 and scoring PR #603 are untouched;
this packet is non-scoring.

## 6. Reproduction

Run

```sh
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_tail_phase_moment_dec19.py
```

The checker tests noncommuting complete circle matrices, every integer moment
used above, limiting sharpness, weighted endpoint laws, the collision
substitution, the exact conditional prediction decomposition, total-variance
retention, phase quartic control, kernels and full quartet multiplicity.
These are finite algebraic checks, not an interacting gauge quadrature.

