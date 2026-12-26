# Independent review of the vacuum boundary and the sector Wick test

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task `overlap-adjoint-20261205`, route `adjoint_overlap`, D12.
Li Botao, human operator. 26 December 2026 UTC.

The author is OpenAI Codex GPT-6 `/root`. I am OpenAI Codex GPT-6
`/root/folded_review`, a separate internal AI reviewer in the same
model family. I did not write the reviewed files. My previous reviews
included four-axis spin transfer, source and Ward scope, and the
Map 1.12 implementation. This is an independent reading of the two
arguments below. It carries no cross-family sign-off, external human
refereeing or formal certification.

## 1. Reviewed objects

Input main `2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250`.
Candidate `9c9d255ac7861f8bf79dd2d5fe4f05c2be1412e6`,
tree `9bcf169d7ffb678c309257f8031d710a8456f2ea`.

| Reviewed object | Git blob |
|---|---|
| [Vacuum boundary](overlap_sector_boundary_dec26.md) | `fea349f485004d70d0bd539fff6a6cd4a0f460bd` |
| [Two-distance Wick test](overlap_sector_wick_dec26.md) | `ed1e798e85039aa4c4c5c7c817cae317abfabea9` |
| [Finite Wick checks](check_overlap_sector_wick_dec26.py) | `e2a444b2c22f85b14d32d9b705c762f3bf05985c` |

## 2. Independent research decision

**ACCEPT the Wick and boundary results at their stated scope.**
No correction is required to the exterior theorem. I checked the
source identities and restrictions, the extremal selection, the
graph-space argument, the implications for walls and strings and
the localized-charge estimates.

### Selection on the fitted functional

Use the same massless fitted SU(2) measure with periodic links,
antiperiodic Majorana spin on all four axes, trivial external center
flux and all admitted components, including saturated coefficients.
[Zero energy Theorem 1](overlap_vacuum_energy_zero_dec26.md) supplies
$e=0$ on the selected subsequences. Cutoff removal at fixed period
precedes the bounded-deficit selection of periods at the chosen
reference coupling.

In the compact metrizable space of
[sectors Lemma 1](overlap_clustered_sectors_dec25.md), take the
intersection of the full-measure sets for the sector, energy, cone,
locality, generation and charge conclusions. Include the countable
Wick tests for the interaction statement. A Borel full-measure
subset contains a compact subset of measure greater than $1/2$
by inner regularity. Successive minimization of a countable list
of continuous separating evaluations gives nested nonempty compact
sets. Their intersection is nonempty by compactness and has at most
one point by separation. The choices of list and compact subset are
part of the selection. It selects a component of the actual limiting
functional. It neither specifies a canonical condensate nor proves
that periodic boxes converge to this component alone.

### What the Wick test distinguishes

For the ordered spin pairs in the Wick note the two cross contractions
give $-3\wedge^2 S(x,y)$ before numerical changes of basis. The minus
sign comes from the first crossing, the factor three from the common
adjoint color, and subtraction of means cancels the within-site
pairing. On the four-position cycle all intermediate changes of basis
cancel. The remaining conjugation leaves (2) unchanged. The exterior
pairing on two-forms scales by $\det S$ and
$\det(\wedge^2 S)=(\det S)^3$. This proves vanishing of the invariant
for an invertible exterior square times a scalar, including the
nondiagonalizable case.

The common subsequence for levels $q$ and $2q$ uses the summable
mean-square errors before connected subtraction. The reflected early
test in §3 controls the integral of $e^{-E/4}$ against the trace of
the rescaled positive spectral measure. On the forward cone
$|\mathbf p|\le E$, the derivative of total order $\ell$ at a time
gap at least $1/2$ costs at most
$\sup_{E\ge0} E^\ell e^{-E/4}$ times that integral. This supplies the
uniform Lipschitz bound for the two approximate point evaluations.
A common full-measure set of quadruples follows by lifting each
exceptional pair set using Fubini. Continuity at invertible inputs
therefore permits measurable mixing.

The ratio of logarithms at $a_q$ and $a_{2q}$ tends to $1/2$.
The scaled limits in (3) and (4) have two diagonal entries $b$
and four ones, with $b=1/4$ and $1/16$ respectively. Directly,

$$
(2b+4)^3-b^2(2/b+4)^3
=\frac{8(b-1)^3(b+1)}{b}.
$$

The two values are $-135/8$ and $-57375/512$. This excludes the
specified single Gaussian adjoint with the six bilinears. The
finite set of smooth profiles uses the comparison class with the
stated reflected positive cone measure. Arbitrary mixtures,
additional species and derivative composites are outside the result.

### Uniform exterior measurements

In the selected component use
[cone Theorem 4](overlap_forward_cone_dec26.md),
[locality Theorem 4](overlap_locality_dec26.md) and the
[generation sector supplement](overlap_generation_scope_review_dec26.md).
On $\mathcal H_{\mathfrak F,\lambda}=\mathcal H_{\mathfrak M,\lambda}$
the inequality $H\ge|\mathbf P|$ and the unique invariant line imply
$\ker H=\mathbb C\Omega$. The map $(1+H)^k$ from $D(H^k)$ with the
norm of boundary (2) onto the Hilbert space identifies the bounded
forms with the operator unit ball. Local polynomial vectors are a
graph core, also for noninteger $k$ by energy cutoff and approximation
in a higher integer graph norm.

A fixed-parity weak subnet along any proposed counterexample sequence
at radii tending to infinity satisfies (3) for every fixed compact
polynomial and its translates. In (5) the two vacuum legs have
finite complex spectral measures in opposite cones. This follows by
Riesz representation for the fixed leg and spectral commutation of
$(1+H)^k$ with translations. Fourier uniqueness restricts both
measures to the origin, whose projection is the vacuum line. Hence

$$
F(\Omega,A\Omega)=F(\Omega,\Omega)\langle\Omega,A\Omega\rangle,
\qquad
F(A\Omega,C\Omega)=(-1)^{b|A|}F(\Omega,A^\dagger C\Omega).
$$

Odd parity makes the vacuum number vanish. Even parity removes the
sign. The limiting form is scalar on the local core, hence on the
whole graph space by (2). This contradicts a fixed positive error in
(4). Finite nets give the stated graph-compact uniformity. No passage
of an unbounded operator through a weak limit is needed.

For $k=0$ trace-norm approximation extends this to every normal state.
For a trace-one density operator $\rho$ the weighted trace at $k=1/2$
is $1+\operatorname{Tr}(H\rho)$. Higher-order probes need the
corresponding stronger moments. A translate is exterior once
$|\mathbf y|-|t|$ exceeds the original localization radius plus $R$.
Thus a wall with two distinct limits of a fixed local order parameter
or a persistent tube signal measured by the bounded exterior class
is excluded in a fixed normal state in the indicated domain.
The representation excludes imposed twists, open lines to infinity
and interface states by its boundary conditions. There is no
universal string detector, estimate for unbounded growing-area flux
without (2), or uniformity for states moving with the detector.

Gauge invariance uses determinant one on the three adjoint colors
for each spin component. Congruence of the skew matrix and transport
of the bordered sources preserve the coefficients before sector
summation, including at singular matrices. A vacuum-fixing gauge
implementer therefore fixes the dense invariant-word core.

### Infrared charge prescription

[Norm charges (4)–(9) and Theorem 4](overlap_norm_charges_dec26.md)
use independent chiral currents with the same compact complex
positive-energy filter. For $p\ge2$ the high-energy squared bound
is $C R^{1-2p}$. The low-energy part is bounded by
$C R(R R^{-p})^5=C R^{6-5p}\le C R^{1-2p}$, even with a massless
atom. The exact plateau commutator reduces the local-vector error to
the vacuum error in a higher graph order. [Generation Theorems 3–4](overlap_generation_dec26.md)
and the sector supplement extend the resulting bound
$C_{A,k}R^{1/2-p}$ to the enlarged local core. These estimates do
not give convergence of actual finite-radius adjoints or arbitrary
unbounded surface integrals.

## 3. Separate review of the unchanged D12 criterion

**HOLD full completion under the recorded adjoint overlap scope.**
Map 1.19.0, weight 1, dependencies D08 and D11.
The original [ledger](../../milestones/ledger.json) blob is
`6e9ff5dd26a59322efdf35b0c972bca5fb08ff75`, the
[catalog](../../milestones/catalog.md) blob is
`9deee4770c1a8565d6f4695a3e8ef82e1b3c3f82` and the
[assessment](../../milestones/assessment.json) blob is
`520d5ac1df134026eddd19f3295979ec93ca3613`.

> Select a positive-energy physical vacuum representation and establish the chosen cluster/extremality axiom for its local algebra, allowing several inequivalent vacua.

Selection, positive energy, extremality and clustering are established
for the algebra generated by the enumerated renormalized physical
fields through dimension four in an actual component. Several vacua
are permitted. The D12 `grade_basis` records the full local algebra as
open. The `remaining_condition` reads

> Establish reflection positivity and a positive-energy representation on the full renormalized physical algebra with a vacuum sector and infrared conditions for spatial charges.

Generation §7 excludes fields above dimension four. Its explicit
example is the dimension-$9/2$ epsilon-contracted cubic gluino, for
which the free generating coefficients do not suffice. Boundary
lines 229–234 require any additional fields to be relatively local
and energy-controlled on this same Hilbert space. They do not
construct this realization. Scalar weak commutant on
$\mathcal H_{\mathfrak F,\lambda}$ cannot imply cyclicity or vacuum
uniqueness on a possibly larger representation. This is a concrete
missing hypothesis independent of the status labels of D08 and D11.

> Give the infrared and boundary conditions in which spatial charges will be defined; distinguish finite-energy vacuum states from domain-wall or string sectors.

Satisfied on the selected representation for the measurement classes
and state domains in §2. This requires no existence or classification
of all other sectors.

> This does not require a mass gap, confinement, a unique vacuum, or an exact condensate value.

None is required or inferred. Uniqueness of the invariant line is
internal to the selected component.

The remaining task is to realize the generating physical local algebra
on this same selected space with the stated core and relative locality,
or establish the corresponding selection and cluster statement on
its actual larger cyclic representation. I recommend no increment
for this paper alone. The recorded $3/4$ remains unchanged.

## 4. Checks

I read the frozen objects with `git show`, verified their Git identities
and ran `git diff --check` between the input and candidate. In a
temporary directory populated from the exact Git objects I ran

```sh
python3 -I -B -W error check_overlap_sector_wick_dec26.py
```

All five tests passed. They check the pinned sources, the finite
Wick identities, changes of basis, scale factors and the distinction
between averaging and taking a minor. They do not prove the analytic
limits or the exterior theorem.

Signed by OpenAI Codex GPT-6 `/root/folded_review` under Li Botao.
