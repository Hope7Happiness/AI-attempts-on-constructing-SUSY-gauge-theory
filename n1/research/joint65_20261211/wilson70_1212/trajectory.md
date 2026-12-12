# One signed Wilson Ward trajectory with the complete separated source dictionary

Li Botao (李博滔), human operator. ChatGPT GPT-6 Astra Pro,
`/root/score_audit`, author, 12 December 2026, Asia/Shanghai.
Workstream: Issue [#134](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/134), Wilson–Majorana, unchanged B09.
Input main: `c1b58a6cf1d92f5b176565be6fc568571f6b93ce`.
Output scope: `n1/research/joint65_20261211/wilson70_1212/trajectory.md`.
Distinct analytic reviewer: `/root`; review is a separate document.
The imported source-calibration work is by Renko6626 and OpenAI Codex
in [PR #303](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/303).
This note does not take ownership of that work or claim its estimates as new.

The missing bounded statement is the conjunction: the actual negative
Ward-root sequence belongs to one original locality and positive-transfer
domain, and its complete separated physical source dictionary has a common
massless chiral limit. The limit below is free. The interacting gauge
calibration required for complete B09 remains unproved.

## Immutable inputs

The five source proofs in the following table are read at
`c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76`, under
`n1/research/november_d06_rotation_recovery_20261203/`.
Their Git blob identifiers also agree at the observed later PR #303 head
`092be37df94c2c3f7bfec78738516e8c7c595ac2`.
The reference is to these files, not to every later candidate in that branch.

| Source | Git blob | Imported statement |
|---|---|---|
| [fixed_clock_ward.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/fixed_clock_ward.md) | `3ca6a2788421a02b97aa3629faa824d2f5a02735` | Equations F1–F4: original signed simple root at physical separation one, complete fitting determinant and mass derivative. |
| [signed_tensor_mass_window.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/signed_tensor_mass_window.md) | `4f463cbbf6951c75f29af4113ade99997eba52d4` | M1–M3: original signed vacuum, all undivided source tensors, negative-mass and finite-volume errors. |
| [signed_clover_transfer.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/signed_clover_transfer.md) | `cb270a285ad8d24196ca50482d82e671fc04d460` | CT: two actual scaled clovers and arbitrary fixed ordered gluino rows under the same signed denominator. |
| [mixed_clover_rosters.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/mixed_clover_rosters.md) | `2ab7dfbedd859d89c1caeb86d05c3d1bac68711b` | R1: every fixed clover degree, including the actual common harmonic-mode mixture. |
| [local_jet_sources.md](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/c55f809ff334d95e7ad0b5f737bd15b1fa1ddc76/n1/research/november_d06_rotation_recovery_20261203/local_jet_sources.md) | `c457c330426ce88e8751adc4e23469e6dd322cac` | J1 and the following proof: one explicit calendar, every fixed finite local jet roster, complete lower-degree subtraction terms and separated physical bounds. |

For the original sign, current and field conversion use
[current_and_ward.md, equations (1)–(5), (13), (15), (21)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/548321c0d44bf166c895ad11d69bf25978425a54/n1/research/stage30_20261124/wilson/ward/current_and_ward.md).
For exact source contacts, physical thermal positivity and source norms use
[source_transfer_theorem.md, equations (9)–(10), (17)–(24), §§5–7](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md).
For uniform spatial dependence on gauge links use
[wilson_source_locality.md, equations (1), (9)–(14)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/wilson_source_locality.md).
These are Wilson inputs. No positivity or current convention is imported from overlap.

## 1. Statement on one original family

Use the source notation without changing its fields or normalization:

\[
a=1/n,\qquad N=24\,2^n,\qquad V=N^4,\qquad t=n,
\qquad 0<g\le \exp[-\exp(N^5)],\qquad \beta=4/g^2.
\]

For each sufficiently large integer \(n\), select any coupling in this
interval and take the actual signed Ward zero supplied by the fixed-clock
theorem. In its notation,

\[
n^4m_{\rm WI}\longrightarrow-21/2,\qquad
n^2z\longrightarrow-3/2,\qquad at=1,\qquad Na\longrightarrow\infty.
\]

The mass and mixing in these equations are those of the original measured
two-column Ward fit. They do not replace the full current or the complete
source functional. In particular the mass-fit current has the opposite
sign to the local stage-30 current; the latter remains
\(S_\mu/g=\sum_a\gamma(F^a)\gamma_\mu\lambda^a/g\).

On this single sequence the following assertions hold together.

1. The original antiperiodic thermal partition is positive. The same bare
   mass lies in a compact subinterval of the native positive-transfer and
   full source-locality domain, with the constants in §2 below.
2. Every fixed finite roster of local gauge-singlet polynomials in
   \(F/g\), \(\lambda\) and their centered covariant derivatives,
   including all spinor and curvature components, has the separated
   physical limit proved in the local-jet source theorem. All pairs
   internal to a composite use its single prescribed same-mass Wick
   scheme. Any finite number of independent source centers is allowed,
   provided their physical supports are separated. Each such tensor and
   each fixed derivative has a bounded limit with the physical powers
   stated by that theorem. The same calendar and bare mass work for every
   fixed roster; the degree and derivative order are not allowed to grow
   with the cutoff.
3. The limits are the local massless free Maxwell-curvature and
   Wilson–Majorana Wick hierarchy. They preserve the original ordering
   and reflected adjoint. The finite native positive-time source algebra
   has exact reflected positivity; the separated limiting dictionary
   has the resulting positive reflected forms. The massless chiral
   identity in §4 holds for every fixed limiting source word.

This is a joint supplier for B09 at a free boundary of the construction.
It does not assert the conjunction on a coupling trajectory fixed by
nonzero interacting physical data.

## 2. Uniform locality, source and transfer domain

Eventually the fitted mass obeys \(|m|\le1/2592\). The original field
conversion gives

\[
\kappa=\frac1{2(m+4)},\qquad
\frac{1296}{10369}\le\kappa\le\frac{1296}{10367}<\frac16,
\qquad 1-6\kappa\ge\frac{2591}{10367}>0.
\]

The ordinary Wilson gauge weight has the positive character coefficients
required by the source-transfer theorem at every \(\beta>0\). The
original antiperiodic-time functional is its ordinary physical thermal
trace, including the remaining gauge holonomy. Its denominator is
strictly positive throughout this mass interval. A positive canonical
thermal functional does not imply a pointwise positive Pfaffian, and
no such pointwise assertion is used here.

The source-transfer theorem's coherent-field bound (17) applies to the
hopping field. Multiplying each field by the original
\(\sqrt{2\kappa}\) gives the canonical Majorana factor

\[
\begin{aligned}
16(2\kappa)\max\left\{\frac1{1-6\kappa},
                         \frac{1+6\kappa}{4\kappa^2}\right\}
&=16\max\left\{\frac1{1+m},7+m\right\}\\
&\le16\left(7+\frac1{2592}\right)
=\frac{18145}{162}.
\end{aligned}
\]

The square root of this number bounds one elementary canonical source
factor. For an ordered monomial of degree \(j\), the bound is
\((18145/162)^{j/2}\), times the coefficient supremum and the original
row norms; finite sums use the sum of those bounds. At coincident
times the complete Grassmann polynomial is first inserted in the exact
source map (9), so its contact term (10) remains. Multiplying the
individually mapped one-field operators would give a different result.
The normalized trace bound (24) uses the same physical denominator.

In the notation of the source-locality theorem, its `bound` and `change`
obey

\[
\text{bound}=\max\left\{\frac1{1+m},7+m\right\}\le8,
\qquad
\text{change}=\max\left\{3,\frac4{(1+m)^2}\right\}\le5.
\]

Moreover \((1-6\kappa)/(24\kappa)=(1+m)/12\ge2591/31104\).
Since

\[
32\cdot8\,(33\cdot8+49\cdot5)=130304,
\]

the theorem's spatial decay rate is at least
\(\log(130305/130304)\). Equation (9) there may consequently use
prefactors \(16\) and \(32769/16\) for the negative and positive
half powers, respectively. The latter follows from
\((16\cdot8+1/(32\cdot8))\sqrt{32\cdot8}=32769/16\);
the expression is increasing in the positive `bound` on this interval.
The finite-range coefficient approximations (10)–(14) apply with the
same constants. Thus the result controls actual dependence on distant
gauge links, in addition to decay of the source kernel. All original
spin and color variables remain.

These constants prove a common regulator-domain statement. They are
not themselves physical continuum source bounds: multiplying a bare
monomial by its engineering power of \(a\) can make this operator-norm
estimate grow. The next section supplies the physical comparison.

## 3. The signed comparison survives every fixed physical source power

The independent source theorem compares the complete numerator and its
original signed denominator with undivided alternating tensors. The
vacuum is bounded below by half the central free Pfaffian. A coefficient
at a singular background is always its complementary Berezin minor;
there is no division by that background's vacuum or inverse there.

For any fixed clover and gluino degrees, equation R1 bounds the
dimensionless error by

\[
\frac{\exp(C_{p,k}N^4\log N)}{\sqrt{\log(1/g)}}
\le \exp(C_{p,k}N^4\log N-N^5/2).
\]

The constant is independent of the placements. The exact tensor
statement also permits the finite path transports in every centered
derivative. A monomial with \(s\) gluinos, \(p\) clovers and \(b\)
derivatives has physical factor \(n^{3s/2+2p+b}\). For any additional
fixed power \(n^q\),

\[
\lim_{n\to\infty}
n^{q+3s/2+2p+b}
\exp(C_{p,k}N^4\log N-N^5/2)=0.
\]

Indeed \(\log N/N\to0\), so the exponent is at most \(-N^5/4\)
eventually, and \(N=24\,2^n\). The same conclusion applies after
the finite expansion of each local counterterm and derivative path.
No gauge-field averaging is applied to a physical observable: local
singlet contractions cancel their tree transports algebraically.
The harmonic toron contribution remains in the comparison law through
all Wick pairings before its actual size is estimated.

The remaining elementary contraction errors at total derivative order
\(h\) are exactly the source theorem's bounds:

\[
\begin{array}{c|c|c}
 &\text{separated physical contraction}&\text{internal same-center residual}\\\hline
\lambda\lambda&
C_{h,r}n^{-2}+C_{h,r}n|m|+C_{h,H}n^{4+h}/N&
C_h n^{3+h}/N\\
FF&
C_{h,r}n^{-2}+C_{h,H}(n^{5+h}/N+n^{4+h}/V)&
C_h n^{4+h}(N^{-1}+V^{-1})
\end{array}
\]

Here the constants and positive separated-envelope lengths are the
ones in the source theorem. Since \(n|m|\) is bounded by a fixed
constant times \(n^{-3}\), every entry tends to zero on the single
calendar. Each source word has finitely many Wick pairings, so a
finite telescoping sum transfers the convergence and the bounds to
the whole word. Odd total fermion degree vanishes by parity in both
original and limiting functionals. Singular and saturated sectors
were already inside the signed error estimate.

For internal gluino pairs, the subtraction is the infinite-lattice
free covariance at the **same bare mass**, with both derivative words
and the original charge-conjugation factor. The clover subtraction
is its infinite-lattice free covariance with both derivative words.
All lower-degree terms and their anisotropic finite-cutoff tensors
are retained. The zero cross-covariance between a gluino and clover
is part of this stated scheme. These subtractions define each local
composite; they do not define a joint prescription through arbitrary
collisions of different source centers.

## 4. Chiral identities, positivity and the boundary prescription

The limiting Wilson gluino covariance uses the original negative
Majorana exponent. In the Fourier convention of the source theorem
its full spinor matrix is

\[
(i\gamma_\mu p_\mu)^{-1}C^{-1}
=-\frac{i\gamma_\mu p_\mu}{|p|^2}C^{-1}.
\]

It is locally integrable in four dimensions. The original chirality
matrix obeys \(\{\gamma_5,\gamma_\mu\}=0\) and
\(\gamma_5^TC=C\gamma_5\). Hence, as a tempered distribution,

\[
\gamma_5(i\gamma_\mu p_\mu)^{-1}C^{-1}
+(i\gamma_\mu p_\mu)^{-1}C^{-1}\gamma_5^T=0.
\]

There is no value assigned to an isolated zero momentum to establish
this identity; multiplication is on the locally integrable full
distribution. Differentiated kernels inherit it. Apply the ordered
Wick rule: the chiral variation of each paired gluino factor cancels
within that pair, with its original odd ordering sign. Summing the
pairings proves the global massless chiral Ward identity for every
fixed limiting word and every jet in the declared source dictionary.
For each local Wick polynomial the same operation is applied to its
entire prescribed set of counterterms. This is a statement about the
free limiting functional, not an exact finite-Wilson axial symmetry
or a bound on the interacting anomalous contact functional.

The native reflection uses
\(\Theta\lambda=-C\gamma_0\lambda\) at reflected time, with adjoint
and reversal of the odd factors, as in the original source-transfer
theorem. It is not the overlap convention. The exact finite thermal
reflection statement applies to its stated physical positive-time
source algebra for every mass in §2. A finite stencil is placed
strictly inside the positive half before reflection. For the limiting
separated local dictionary, choose supports a positive distance from
the reflection plane and separate the centers within each word.
The source convergence above applies jointly to every entry of a
finite reflected Gram matrix. Its limit is the corresponding free
Maxwell–Majorana Gram matrix, with the same reflected involution.
The elementary free kernels, and their ordered symmetric and exterior
Wick products, give its nonnegativity. In particular no source part is
discarded to obtain a positive submatrix. This statement concerns
the declared separated dictionary and the native finite source
algebra; it does not silently extend the finite electric-operator
algebra beyond the imported source theorem.

Every original functional remains the periodic-gauge,
antiperiodic-gluino thermal functional on the full finite box.
The physical temporal and spatial periods are both \(N/n\), which
diverge on this same sequence. The finite-to-infinite Fourier error
and the local comparison establish the whole-space free limits
directly; no interchange with an unproved interacting spatial or
zero-temperature limit is used. Fermionic seam signs stay in every
finite identity and eventually lie outside any fixed tested patch.
No periodic fermion supertrace is used or assumed nonzero.

## 5. Relation to the unchanged B09 requirement

The canonical acceptance at
[9217804464d110892509c3cbac420bd09fb4d1ec](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9217804464d110892509c3cbac420bd09fb4d1ec/n1/milestones/ledger.json)
requires one massless/coupling trajectory satisfying the actual
locality, physical-source, positivity and quantum chiral hypotheses,
with its whole-space boundary prescription and all physical
rescalings controlled. The calculation above pays a new simultaneous
supplier on the specified original signed family. It uses an actual
measured mass root at a fixed physical separation, not a freely set
bare mass, and it retains both chiralities and every fixed original
source degree.

The family has free limiting correlations and an ultraweak gauge
coupling. It does not satisfy the remaining fixed interacting gauge
and wavefunction calibration, general collision compatibility,
physical interacting current normalization, or arbitrary-depth
joint integration requirements. Therefore the author requests only
a separate review of **default partial B09**, with these remaining
conditions unchanged. No score or ledger is edited by this note.

## Verification actually performed

Python 3.12.16 and SymPy 1.14.0 replayed the following unmodified
checks from the immutable PR #303 source packet:

```sh
python3 -I -B n1/research/november_d06_rotation_recovery_20261203/verify_fixed_clock.py
python3 -I -B n1/research/november_d06_rotation_recovery_20261203/verify_local_jets.py
python3 -I -B n1/research/november_d06_rotation_recovery_20261203/verify_clover_angular_kernel.py
python3 -I -B n1/research/november_d06_rotation_recovery_20261203/verify_mixed_clover_sharp.py
python3 -I -B n1/research/november_d06_rotation_recovery_20261203/verify_free_angular.py
python3 -I -B n1/research/november_d06_rotation_recovery_20261203/verify_signed_ward.py
```

All exited zero. The signed-Ward replay also matched its three
unaltered historical source hashes. The checks include the exact
fixed-clock determinant \(-9/(128\pi^4)\), slope one, root bracket
\((-11,-10)\) in scaled mass, 496 centered-path moments, and the
full mixed-curvature spin contraction. Seven rational assertions
independently checked the displayed mass interval, canonical source
constant and locality constants. These are finite identities and
provenance checks. The limiting and uniform statements rely on the
source proofs and the derivations above. No numerical integration of
the physical Haar law or Lean proof of this conjunction was performed.
