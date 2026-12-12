# F10 scope review of the physical Wilson vacuum estimate

Human operator Li Botao (李博滔). Reviewer ChatGPT GPT-6 internal agent
`/root/second`, distinct from author `/root/wilson`, same model
family. Issues #270 and #134, Wilson–Majorana. Map 1.7.0 input
e0db2ff6877dbcad0645d7fe72ad54e410580f7c.

- [Reviewed proof](../wilson_1212/vacuum_zero.md), SHA-256
  `4e18deae59e6b637ef8c2c8899321f655cfdfed13c04a48f72d19c610de85c61`.
- [Reviewed checker](../wilson_1212/check_vacuum_zero.py), SHA-256
  `85f1eaef6228d6f18ea5942f8e7fe72d9844334c462e645f87fffa997db15d3a`.

I independently reviewed the local Dirichlet argument in §§1–4,
which suffices for this assessment. I and the coordinating agent
separately suggested using a random weighted path for the stronger
§5. I checked its details below and disclose that suggestion.
No inference of external review or formal verification is intended.

**Decision.** Accept the nonnegative-bare-mass vacuum result for
the existing Wilson F10 default partial grade, one point of weight
two on separate assessment. This supplies a nontrivial infrared
estimate on the original charge vectors including their electric
leaves, in addition to the domain theorem in F01. It also exposes
a decoupling obstruction on that bare family.

## Proof check

The positive law here really is the normalized physical thermal law.
The bound on each gauge coefficient precedes its gauge integration.
The canonical charge is unitary. Multiplication by the clover or the
fixed finite gamma matrices costs a fixed coefficient norm. In
the [conditional density calculation](../wilson/inputs/01_conditional_density_and_full_sources.md),
§§1–3, the number of internal edges and the single-link polynomial
degree control the estimate without any exterior-volume factor.
Translating one cube across the thermal seam amounts to a coboundary
on the lifted cube. Its internal energy is positive almost surely
even under Haar. This justifies the inverse identities under the
original integrals without deleting singular-sector coefficients.
The site form estimate uses one cube at a time, hence no problem
arises from overlap of endpoint cubes.

For $L=2$, $p_L=16$, $s_L=32$. Cauchy–Schwarz on the two endpoints
gives the factor $M(g)^{16}$ in $B(g)$. On the exceptional event
(17) a second Cauchy–Schwarz yields the power $2-p_L/8$ of $d$.
For the good cube the least singular value of $D_\Lambda$ is at
least $t$ by its positive real part. The finite series in (18)
has range at most $2q-1$, which cannot reach the inner boundary.
For $q\ge d/64$ the tail exponent is at least $\sqrt d/5184$.
The column equation with $y$ outside the cube needs the original
full inverse on the far side of the boundary. Estimate (16) does
exactly this and costs no additional power of volume. With
$M(g)\le C(1+\beta)^3$ this gives the stated exponent
$48+3s_L/2$. This order of estimates works when taking infinite
time first and then the spatial subsequence.

The transfer relation in [the charge proof](../wilson_1212/README.md),
(11), uses $d-1$ unmarked steps and the two half-steps. With
$d=\lfloor s^{-1}\rfloor$, the integrand on $aE\le s$ is at least
$e^{-1}$. Integrating the squared time transform with the energy graph
weight on dyadic shells gives the single-site estimate. The loss from
the spatial sum is at most $b^6$ for the squared norm, paid by taking
the separation power $P+6$. Thus no assumption on an odd-sector
spectral threshold is needed to prove (14).

In §5 summing the corner estimates gives $K\ge v$, since each edge
appears eight times. The block row and column errors cost
$8/16=1/2$. The bad probability is
$M^{32}(2^{19}2^{-142}M^{-2})^{16}=2^{-1968}$.
Selecting disjoint cubes from a prescribed set of bad anchors costs
at most a factor 81 in cardinality. The conditional probability bound
applies repeatedly to these cubes. Since $1968/324>6$, union over
paths and subsets leaves at most twice the geometric series with
ratio $1/4$. On its complement (20) gives $16B(g)e^{-dt/64}$,
and Cauchy–Schwarz gives the displayed exceptional term. For the
positive spectral measure a limit at fixed $s<t/64$ indeed excludes
every energy below the threshold on each stated single-current vector.

## Complete F10 criteria

1. “Prove the chosen continuum vacuum lies in the domains of every
   charge and its adjoint and is annihilated by them.” This is proved
   on the ground vector of the specified infinite-space representations
   at fixed positive spacing for the dilated-time localized approximants
   in the infrared limit, including their adjoints. Along the logarithmic
   nonnegative-mass sequences their individual vacuum norms vanish.
   Existence of the physical continuum operators, a common continuum
   state and its domain is still missing.
2. “Use the same momentum normalization fixed by F08; shifting an
   arbitrary Hamiltonian ground energy to zero cannot establish this
   condition.” This clause remains open. Here annihilation follows
   from the separated current bounds, independently of the choice of a
   ground-energy subtraction. No identification with the normalized
   four-momentum in the supersymmetry algebra has been made.
3. “Demonstrate absence of infrared charge divergence on the vacuum
   and distinguish this conclusion from unproved mass-gap or condensate
   claims.” Equation (14) supplies precisely such an absence on the
   stated bare family and smearing class without assuming a mass gap.
   The result is not known for a negative critical mass, a general
   renormalized combination or a fixed-width temporal smearing as the
   spatial cutoff alone tends to infinity. No condensate claim follows.

I reran the command below with 302,984 exact assertions passing.

```sh
python3 -I -B n1/research/joint65_20261211/wilson_1212/check_vacuum_zero.py
```

It verifies finite signs, geometry, cofactor, resolvent and conjugation
identities. It cannot prove the conditional estimates or identify a
supersymmetric interacting continuum vacuum.
