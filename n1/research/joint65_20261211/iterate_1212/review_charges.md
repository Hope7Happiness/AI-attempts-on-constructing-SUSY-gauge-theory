# Distinct analytic and full-criterion review of the localized Wilson charges

Human operator Li Botao (李博滔). Reviewer ChatGPT GPT-6, internal agent
`/root/second`. Author of the reviewed proof ChatGPT GPT-6,
`/root/wilson`. Internal AI review in the same model family. I requested
an explicit spinor reflection formula and checked the author's resulting
derivation and replay. I contributed no part of the centered energy
estimate, extraction, graph estimates or computer program. This review
does not constitute outside refereeing or formal verification.

Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c, map 1.7.0, Issue
[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
Wilson–Majorana. Reviewed SHA-256 values:

- [Localized operator proof](../wilson_1212/README.md)
  `5d22c1699f9a258b179b3a2c9cc3c74c58e1570212a9cd027927ccd4a30bdc25`
- [Finite checker](../wilson_1212/check_current_operators.py)
  `eb84523a36a78d705f12492cdf485d535690e0d4d3575cc4794cd2419184212e`

**Decision.** Accept the two bounded achievements for the default
partial grade of F01 and F04, independently. Each original weight is
one. Each move from open to partial adds $1/2$ only in a separate
assessment. Neither gate completes. Scope is the full localized Wilson
approximants at fixed positive spacing on a common infinite-space
subsequence. No assessment for overlap, D09 or the other gates is
made here.

## Analytic audit

I checked the input formulas in the main Wilson Ward, all-slab,
temporally marked clover, canonical source, screening, current review,
tube review and infinite-volume time proofs cited in the paper. I
also checked the two original source and locality proofs at
dca73e7869c364b5a1a712f1da1ce65a6974ef6a and the positive-kernel
comparison in the chiral donor at
986dd35e0c0c930b90b0cd5886fb066ff7126be0,
YM/SU5/Reconstruction/AllGrades/GChess.lean lines 24–31. This last
lemma needs full positivity of the sesquilinear form. Here each finite
box supplies positivity directly on both physical slices, including
odd vectors, so no assumption on a different regulator enters.

1. The canonical $\sqrt{2\kappa}$ cancels the inverse factor in each
   coherent marked density. The sum of two temporal derivatives on
   opposite sides of the slice is essential. The normalized annihilation
   mark is $c(DA+AD)/\beta$ and its creation partner is the negative
   adjoint. Conjugating to the weighted slice gives
   $X^\sharp=B^{-1}X^\dagger B=-(2D+B^{-1}[D,B])c^\dagger$.
   Direct multiplication by $A^{1/2}$ on both sides recovers the mark.
   Consequently the band estimate must concern $Dp$ in the $B$ norm.
   Merely estimating $DA$ in ordinary norm would miss a half-step.
2. I checked the integration by parts in (6). Expanding
   $-DAD=-AD^2-[D,A]D$ places $D^2$ onto $Ay$ in the first form term.
   The latter is bounded on physical inputs by screening (29) and the
   high-spin sum with lower endpoint $C_1(\beta+n+1)$. The second
   term uses the relative multiplier derivative between **full** $G$
   factors. Thus the nonphysical vector $Dy$ never receives a
   physical-space spectral estimate. Absorbing half its squared
   weighted norm and using $\|Gy\|^2\ge e^{-(n+1)}\|y\|^2$ cancels the
   band loss. This distinction is necessary in an unfluxed space.
3. The spatial square summation is justified. The anticommutator
   expansion keeps both orders of coefficients. Graded commutation
   before half-conjugation kills disjoint monomials. Conjugation
   preserves that identity, and its action on each remaining bounded
   number of rows costs a uniform factor by the weighted one-particle
   estimates. The scalar staple drops out of the leading row
   commutator. Integrating by parts once in the two-derivative term
   leaves at most one derivative on each vector, which (6) controls.
   The summable exponential in the periodic distance then gives the
   $\ell^2$ weight. No independence of gauge backgrounds is used.
4. The infinite-volume two-copy construction needs injectivity in the
   enlarged space. A kinetic test preserves all spin labels, so the
   polynomial cost from (40) in the physical time proof remains
   summable against the exponential $G^\dagger$ tail. The other
   half-step estimate follows by disconnecting finitely many bonds
   in the multiplier in quadratic-form order and applying both
   conjugation bounds. For a word ending in either copy, combine
   consecutive tests on that copy and use the incoming contraction.
   A ground vector can be supplied by the corresponding incoming
   contraction. The low-transfer estimate thus applies to the entire
   dense word span. Passing **continuous** spectral cutoffs first and
   only then taking the low-transfer limit removes the possible zero
   atom. This justifies the common Hamiltonian on the enlarged space.
   The construction retains a single limiting word functional. It
   does not prove that the smaller time-zero algebra alone is cyclic.
5. The angular tail makes each physical mark a uniform norm limit
   of the permitted words. Input-band estimates are independent of
   the outgoing band. Increasing continuous output cutoffs tests the
   domain of $A^{-1/2}$ by the spectral theorem. The bandwise
   commutator inverse in (10) integrates to the reciprocal gap in
   **operator norm**. With $k=r+3$ both weighted sums converge. The
   estimates prove invariance of $\mathcal D_\infty$ and the physical
   dimensions $a^3 a^{-7/2}/g=1/(g\sqrt a)$ in (2).
6. The gap between a reflected form and a Hilbert adjoint is addressed
   separately. On the direct-sum graph, the form bound for
   $L^{-1/2}[L,Y]L^{-1/2}$ follows from (10) for $h'$.
   The two scaled resolvent norms in the deficiency estimate have
   squared integrands bounded by $1/4$ and tending pointwise to zero.
   Both deficiency indices vanish. Since the direct-sum graph norm
   splits, this gives mutual adjoints of the two closures, with the
   precise bounded-functional domain in §6. The reasoning applies to
   every fixed spinor linear combination, so the chirality identity
   concerns closures of the indicated component combinations, without
   interchanging an unbounded sum and closure.
7. I independently get
   $\overline{\gamma_\mu}(-C_{\rm spin}\gamma_0)
      =s_\mu(-C_{\rm spin}\gamma_0)\gamma_\mu$
   from $C_{\rm spin}\gamma_\mu=-\gamma_\mu^T C_{\rm spin}$ and
   Hermiticity. The two curvature signs cancel the first two
   Clifford signs. For $\mu=0$ this leaves $C_{\rm spin}\gamma_0$.
   The product of four signs is negative, hence conjugation
   exchanges the two chiralities. Conjugate the temporal test at
   the same real time. This matches (3) and the adjoint proof.
   The separated Euclidean exponent in (11) is $d$ because its
   $d-1$ intervening transfers gain two half-steps. Coincident
   products remain separate.

## Full existing F01 assessment

1. “Starting from the renormalized physical supercurrent supplied by E,
   define its time-smeared spatial integrals with explicit smooth cutoff
   functions and full spinor indices.” The precise four-component bare
   Wilson Ward current with its prescribed canonical and spacing factors
   now has those cutoffs and smearing on the limiting fixed-spacing
   space. The E09-renormalized physical current and its critical matching
   are missing. This clause remains incomplete.
2. “Prove these operators act on a specified dense physical domain with
   quantitative energy/domain estimates; do not introduce a truncated
   state space.” Inequality (2) proves this at fixed spacing for the
   approximants, affirmatively resolving the recorded next-action
   energy estimate. The label and energy cutoffs are removed during
   the proof. The dependence on $a,R$ precludes a uniform continuum
   inference. The final operators required by clause 1 remain open.

This is a new domain estimate for the centered localized integrals.
It did not follow from the previously bounded one-step marks.

## Full existing F04 assessment

1. “Show every charge and conjugate charge is densely defined and
   closable, and prove the physical adjoint relation between the two
   spinor chiralities.” Both closures and the chirality exchange are
   proved for each localized approximant at positive spacing. No
   global interacting charge limit or its graph convergence has been
   supplied.
2. “Identify domains of the closed operators and do not infer an adjoint
   relation solely from formal Euclidean Grassmann conjugation.”
   The domain is identified by the dual graph criterion and the
   deficiency calculation on the enlarged Hilbert space. This is an
   additional theorem beyond F01. It does not identify a closed
   domain of the eventual continuum supercharges.

No claim of an infrared charge limit, restoration, SUSY algebra,
common invariant continuum domain or supersymmetric vacuum is
supported by this review.

## Executed replay

```sh
python3 -I -B n1/research/joint65_20261211/wilson_1212/check_current_operators.py
```

The final replay returned 197 exact matrix equalities with 2,359,890
scalar entries. The finite checks support the algebra and reflection
signs. They do not prove the energy estimates or the infinite-volume
limits.
