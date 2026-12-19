# A separated zero-momentum test for the vacuum action of the supercharges

Li Botao, operator. OpenAI Codex GPT-6, derivation and exact checks,
19 December 2026. Input `cc7b3e03fc40ee28ed852a0b6107dc36de185dd6`.
[Wilson #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
and [#16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/16),
[adjoint overlap #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
E13 and F01–F10, separately on each route.

Use [the local current assumptions and the flux in (2)](README.md)
at blob `8b980845bf1378be4503bea0c4970991795dd360`.
We derive a necessary and sufficient test for **vacuum-preserving implementation
of the local current action**. When the test vanishes the spatial integrals converge
in matrix elements on local words with error bounded by $C/b$.
The proof also controls their boundary flux in norm.
Strong convergence of the individual integrals is a distinct question, as
the last example shows.

## 1. The local positive form

Assume the positive graded vacuum reconstruction, common smooth-energy
domain, local energy bounds and conserved covariant current of
[§1](README.md#1-inputs-and-localized-operators). Use the same $\Omega$,
$H$, translations, local word domain $\mathcal D$ and current $J^\mu_\xi$.
The reflected partner of a polarization $\xi$ is $R\bar\xi$, with
$R=-C\gamma_0$ on Wilson and $R=C\gamma_4$ on overlap. All smeared fields,
their adjoints and their finite products act on the common domain.
No charge operator or vacuum supersymmetry is assumed.

For odd compactly smeared words $A,B$, write $A(\mathbf x)$ for a
spatial translate, $\omega$ for the vacuum expectation, and set
$$
 K(A,B)=\int d^3x\,\omega\big(\{A(\mathbf x)^\dagger,B\}\big).
 \tag{1}
$$
The integrand is smooth and compactly supported by graded locality.
If $f$ is a real nonzero smooth compact spatial profile, write
$A(f)=\int d^3x\, f(\mathbf x)A(\mathbf x)$. Both squares in
$$
 \omega(\{A(f)^\dagger,A(f)\})
 =\|A(f)\Omega\|^2+\|A(f)^\dagger\Omega\|^2
$$
are needed. Use $f(\mathbf x)=\chi(\mathbf x/b)$ from the flux.
Divide by $\int f^2$ and let $b\to\infty$. The normalized autocorrelation
of $f$ is bounded by one and tends to one at fixed displacement.
Thus $K(A,A)\ge0$, also for every finite linear combination of odd words.
In particular
$$
 |K(A,B)|^2\le K(A,A)K(B,B).                                        \tag{2}
$$
This verifies the full nonnegative-form hypothesis of the November
[coreSchwarz, lines 24–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33),
blob `69d8e6889e919100388ba39dbf2999be4b83be92`,
directly on the reconstructed words. No positivity of an individual
Grassmann coefficient is used.

For a real smooth compact spacetime test $g$ of integral one let
$A=J^0_\xi(g)$. Conservation and locality give
$$
 K(J^0_\xi(g),B)=\omega(\delta_{R\bar\xi} B).                         \tag{3}
$$
Indeed at fixed current time the spatial integral of the
anticommutator is constant in time as a distribution. Its derivative
integrates the spatial divergence over a ball containing the whole
commutator support on each compact time interval. The boundary term
is zero. Smearing the current first in space and time then gives
the stabilized local action [in (7)](README.md#3-locality-turns-this-into-convergence-on-every-word).
Translation invariance, applied also to the second current, makes
$K(J^0_\xi(g),J^0_\xi(g))$ independent of $g$. Denote this scalar by
$K_\xi$. The same scalar occurs for the reflected partner by (1).

It follows that the following statements are equivalent.

1. $K_\xi=0$ on a basis of polarizations.
2. $\omega(\delta_\xi B)=0$ for every local word and every polarization.
3. The local derivations have implementations on $\mathcal D$ with
   their physical adjoint partners, all annihilating $\Omega$.

For 1 to 2 use (2)–(3) and parity on even words. For 2 to 3 put
$Q_\xi A\Omega=(\delta_\xi A)\Omega$ on homogeneous words. In fact
$$
 (\delta_{R\bar\xi}B)^\dagger=-(-1)^{|B|}\delta_\xi(B^\dagger),
 \qquad
 \langle B\Omega,(\delta_\xi A)\Omega\rangle
 =\langle(\delta_{R\bar\xi}B)\Omega,A\Omega\rangle .
 \tag{4}
$$
The second identity follows by expanding $\omega(\delta_\xi(B^\dagger A))$.
Any zero linear combination of vectors on the right of the inner product
therefore maps to zero by density. This constructs the operators, proves
closability, and gives the graded action by the product rule.
The stabilized action on a word is a finite sum of compactly smeared
words, so the domain is invariant. Conversely in 3 move either
implementation onto the corresponding vacuum in the expectation of
its graded commutator. This gives 2 and hence 1 by (3). The operators
are unique on $\mathcal D$ under these requirements.

## 2. Measurement at a single positive Euclidean separation

For $t>0$ and the same spatial cutoff $f(\mathbf x)=\chi(\mathbf x/b)$
take the sum of the two **separated** reflected time-component readings
for $\zeta=\xi,R\bar\xi$. Use the spatial spectral measure $d\mu_\zeta(E,p)$
of [the charge theorem (4)](README.md#2-exact-infrared-threshold).
With its transform convention, the assertion is
$$
 \left|
 \frac{\displaystyle\sum_{\substack{\zeta=\xi,R\bar\xi\\
                  \text{two ordered slots}}}
       \int e^{-tE}|\widehat f(p)|^2\,d\mu_\zeta(E,p)}
      {\int d^3x\, f(\mathbf x)^2}
 -K_\xi\right|
 \le
 \begin{cases}
 C_{t,\chi,\xi}/b & \text{in general},\\
 C_{t,\chi,\xi}/b^2 & K_\xi=0.
 \end{cases}                                                        \tag{5}
$$
Count both slots even if the polarizations agree. The two-time
separation avoids any assumption about extending a coincident product.
The denominator is the spatial volume of the squared test. Neither
the normalization of the current nor that of a field is changed.

To prove (5), use spatial Fourier measure $d^3p/(2\pi)^3$ so
Parseval has no prefactor on the position integral. In the following
bounds on measures, inequalities for densities hold almost everywhere.
For every odd local $A$, the two vacuum vector measures in (1),
the second with spatial momentum reversed, sum to a measure with
smooth bounded density
$$
 k_A(p)=\int d^3x\, e^{-ip\cdot\mathbf x}
                 \omega(\{A(\mathbf x)^\dagger,A\}).
$$
Here the spatial translation sign is chosen to match the first
spectral measure. Reversing both signs has no effect on any estimate.
This follows by spatial translation invariance and Fourier inversion.
Each separate measure is dominated by their sum. In particular
$k_A(0)=K(A,A)$, and if this is zero, positivity and the bounded
Hessian imply $0\le k_A(p)\le C_A|p|^2$. Positivity of every
linear combination is essential at this step.

Take $g$ a product of real time and space mollifiers of integral one.
Its squared Fourier modulus is even separately in $E,p$, bounded below
on a neighborhood of $(0,0)$, and differs from one there by at most
$C(E^2+|p|^2)$. Let $d\nu$ denote the sum of the two measures in (5)
with the second spatial momentum reversed. Thus
$\int |\widehat g(E,p)|^2\,d\nu$ projected to momentum has density
$k_A(p)$ for $A=J^0_\xi(g)$. For each spatial component the analogous
density is bounded. In the joint spectral representation conservation
gives, as an inequality of positive measures,
$$
 E^2\,d\nu\le |p|^2
 \sum_{\substack{j=1,2,3\\\text{spatial components}}}d\nu_j ,
 \tag{6}
$$
where $d\nu_j$ uses $J^j$ in both slots. This is Cauchy–Schwarz on
the vector-valued Fourier identity for the divergence. Equivalently
multiply by the square of any compact momentum test and use the
spectral theorem. Smearing first is permitted in this identity.

Fix small $\epsilon>0$ and $|p|<\epsilon$. On $0\le E<\epsilon$,
the projected mass of $d\nu$ is bounded by $C k_A(p)$ and its
second energy moment by $C |p|^2$, by the lower bound on
$|\widehat g|^2$ and (6). For $E\ge\epsilon$ the projection of
$|\widehat g|^2 d\nu$ is bounded by $C_\epsilon |p|^2$. The same holds
for $e^{-tE}d\nu$ on this high part. Indeed translate the time
Fourier test by integers times $\epsilon$ so a fixed smaller
neighborhood of each center is covered, decreasing the step if
necessary. Both signs of the modulation are used for the two adjoint
slots. The spatial densities of the smeared spatial components on
the successive bins are bounded by $C(1+j)^m$ on bin $j$ for some
finite $m$. Their anticommutators have fixed spatial support and the
patch bounds charge only finitely many derivatives of the modulated
test. Apply (6) and sum with $e^{-tE}/E^2$ on these bins. This
argument controls the high tail uniformly near $p=0$.

On the low part use $|1-e^{-tE}|\le tE$ and the second moment.
Consequently the density of the projected $e^{-tE}d\nu$ differs from
$k_A(p)$ by at most
$$
 C_{t,\epsilon}\big(|p|^2+|p|\sqrt{k_A(p)}\big).
 \tag{7}
$$
At $K_\xi=0$ this is bounded by $C|p|^2$. Otherwise use
$|k_A(p)-K_\xi|\le C|p|$. Integrate against $|\widehat f|^2$,
unchanged by momentum reversal. The normalized first and second
absolute moments of this test are a constant times $b^{-1}$ and
$b^{-2}$ respectively. Outside $|p|<\epsilon$ the normalized
contribution decays faster than any inverse power of $b$ by the
Schwartz tail and temperedness. This proves (5).

## 3. Quantitative limits on all local words

Use the real profiles and $Q_{\xi,b}$ of [the original (2)](README.md#1-inputs-and-localized-operators).
Let $K_\xi=0$ on the polarization basis. On $E\le r$ the cone implies
$|p|\le r$. The low-energy density estimate in §2 gives
$$
 \nu(E\le r)\le C r^5,\qquad
 \|{\bf1}_{H\le r} A\Omega\|^2\le C_A r^3\quad (0<r\le1)              \tag{8}
$$
for each odd compact word $A$. The second bound just integrates the
bounded density $k_A$. These powers include spatial volume. In
particular no vacuum atom is removed. With
$\|\psi\|_s=\|(1+H)^s\psi\|$ for any fixed nonnegative integer $s$,
$$
 \|Q_{\xi,b}\Omega\|_s\le C_s b^{1/2},\qquad
 |\langle A\Omega,Q_{\xi,b}\Omega\rangle|\le C_A/b .                   \tag{9}
$$
For the first bound the squared Fourier multiplier is bounded by
$C_n b^6(1+bE)^{-2n}$ for each $n$. Below $1/b$ this gives $C b$
in the squared norm. On $2^{j-1}/b<E\le2^j/b\le1$ the bound is
$C_s b\,2^{(5-2n)j}$. For the second bound take the square root
and multiply on that shell by $C_A(2^j/b)^{3/2}$, giving
$C_A b^{-1}2^{(4-n)j}$. Use $n>4$. The region $E>1/2$ costs
any inverse power by increasing $n$ and using temperedness.
Even $A$ pairs to zero by parity.

For homogeneous words $A,B$, stabilization of the commutator gives
$$
 \langle B\Omega,(Q_{\xi,b}-Q_\xi) A\Omega\rangle
 =(-1)^{|A|}\langle A^\dagger B\Omega,Q_{\xi,b}\Omega\rangle .
 \tag{10}
$$
Thus (9) applies to every matrix element in (10), also with any
fixed energy graph powers on either test vector. This is convergence
as forms on $\mathcal D$. It does not assert weak Hilbert-space
convergence against every vector.

The time derivative of the profile or a spatial derivative contributes
one further $b^{-1}$ to the first estimate of (9), with a new smooth
profile. The commutator of the corresponding integral with a fixed
word vanishes for large $b$, since the derivative has zero temporal
integral or vanishes on the causal plateau. The boundary flux, equal
by conservation to minus the integral against the time derivative
of the test, and every translation commutator therefore tend to zero
in each graph norm on $\mathcal D$ with bound $C_{s,A} b^{-1/2}$.
Here continuity of $A$ on the intersection of the graph domains
pays a fixed finite increase of $s$. In particular this statement about
charge leakage does not need strong convergence of $Q_{\xi,b}$.

There is also a converse with an explicit lower rate. If $K_\xi>0$,
the low part $E<\epsilon$ of $\nu$ has projected density bounded below
by a positive constant on a neighborhood of zero, by §2 and the bounded
Fourier multiplier there. For $E\ge d/b$ within this low part the
projected density is bounded by $C b^2|p|^2/d^2$. Take $d>0$ small
enough that $|\widehat h|$ is bounded below on $[-d,d]$, and $d'>0$
sufficiently small that on $|p|\le d'/b$ the latter upper bound
uses at most half the lower bound. For $\int\chi\ne0$ decrease
$d'$ once more so $|\widehat\chi(bp)|$ is bounded below there.
Then
$$
 \|Q_{\xi,b}\Omega\|^2+\|Q_{R\bar\xi,b}\Omega\|^2\ge c b^3
 \tag{11}
$$
for all sufficiently large $b$, from $b^6$ times the volume of
that ball. This conclusion uses both reflected slots.

## 4. The algebra and simultaneous products

Translations intertwine the implementations by (4) and invariance
of the vacuum. The same holds for the Weyl spin law by the
[tilted flux proof](README.md#3-locality-turns-this-into-convergence-on-every-word),
which uses only the stabilized commutator, conservation and graded
locality. Differentiating translated tests keeps $\mathcal D$
invariant. The product rule and (4) give the local action on all
finite products including coincident terms already present in the
assumed operator identities. They do not identify any unproved
equation-of-motion replacement.

Now assume the **additional** symmetric current contact and local
translation identity of [§4 of the charge theorem](README.md#4-from-one-local-symmetric-contact-to-the-full-algebra-and-adjoints).
In (3) the vacuum reading of that contact retains any scalar term.
In particular no arbitrary shift of the stress tensor proves
$K_\xi=0$. Once the zero test holds, the anticommutator proof of
[its (9)–(12)](README.md#4-from-one-local-symmetric-contact-to-the-full-algebra-and-adjoints)
applies. To check the input, compute the commutator with a word
of the symmetrized local variation of a sufficiently large
$Q_{\eta,b}$. Stabilization on this word and its first variations
gives precisely the commutator of $\{Q_\xi,Q_\eta\}$ with it.
The contact gives the same commutator with the stated momentum
contraction. Spatial divergences yield zero in the commutator by
causal support. Both operators annihilate $\Omega$ by (4) and
translation invariance. Their difference vanishes on $\mathcal D$.
Thus for $v_\nu=\xi^TC\gamma_\nu\eta$ the two results in the
original Euclidean conventions are
$$
 \begin{aligned}
 \{Q_\xi,Q_\eta\}_{\rm W}
     &=-2\left(v_0H+i\sum_{\substack{j=1,2,3\\\rm space}}v_jP_j\right),\\
 \{Q_\xi,Q_\eta\}_{\rm O}
     &= 4\left(v_4H+i\sum_{\substack{j=1,2,3\\\rm space}}v_jP_j\right).
 \end{aligned}                                                       \tag{12}
$$
Here the subscripts distinguish the Wilson and literal overlap
calculations. Same chirality gives zero on the local vacuum sector.
Only the previously [matched physical probe (15)](README.md)
converts the literal overlap coefficient to two in the verified free
comparison. We do not assume that matching on a running history.

For chiral $\xi$ the sum of the two squared norms in the adjoint
pair on a core vector $\psi$ is bounded by $4\|\xi\|^2\|H^{1/2}\psi\|^2$
for Wilson and $8\|\xi\|^2\|H^{1/2}\psi\|^2$ for overlap, by the
forward cone. Consequently the graph-core argument of the cited (12)
gives mutually adjoint closures, with domain for each component
$\{\psi:\sup_n\|Q_\xi {\bf1}_{H\le n}\psi\|<\infty\}$.
In fact the bounded map $Q_\xi(1+H)^{-1/2}$ commutes with the time
group and hence its projections. The cut components therefore agree
on nested spectral ranges and have orthogonal image increments.
Testing the adjoint on each range gives this maximal domain for
the partner. Time convolution of the invariant dense word space,
approximated by finite translation sums and then by an approximate
identity, makes it a core for the half-energy norm and hence for
each cut approximation. No energy truncation is retained.

The form limit extends to products at explicit simultaneous radii.
For fixed word length $d$ assign the radii $b_j=b_1^{8^{j-1}}$,
$1\le j\le d$, to its localized charges in any order, with any fixed
local factors between them. As $b_1\to\infty$ the matrix elements
between two fixed local words tend to those of the product of the
implementations, with error at most $C_d/b_1$ (constants also depend
on the fixed vectors, factors and profiles).

To verify this, replace slots in decreasing order of radius. Move
previously inserted implementations through smaller local factors
using the graded product rule until they act on fixed words.
A fixed finite number of variations of a localized factor has
spacetime support in a ball of radius $C_d b_i$ in a local
representation, by taking a large enough compact current for
each commutator in turn. For graph bounds expand those same
commutators with the implementations, using the half-energy
estimate and [the patch bound (3)](README.md#1-inputs-and-localized-operators).
Thus the cost of each varied factor remains $C b_i^3$, with
a fixed increase of the required input graph index. Move implementations left of the difference toward the bra, using
their adjoints, and those to its right toward the ket. None crosses
the difference. In slot $j$, (10) holds against the smaller factors by their support. The test
word on its right has support radius $L\le C_d\max(1,b_{j-1})$
(use $1$ for the first slot), and both its and its adjoint's vacuum
norms are at most $C_d\prod_{i<j} b_i^3$. Its anticommutator vanishes
beyond $C L$ and is bounded by the sum of those two squared norms.
Hence the constant in the second bound of (8) is at most
$C_d L^3\prod_{i<j} b_i^6$ for the squared norm.
The total form error is bounded by
$$
 C_d\sum_{\substack{1\le j\le d\\\text{radius slots}}}
 b_j^{-1}\max(1,b_{j-1})^{3/2}\prod_{i<j} b_i^3 ,
 \qquad b_0=1 .
$$
For $j\ge2$ the exponent of $b_1$ equals
$-8^{j-1}+\tfrac32 8^{j-2}+3(8^{j-1}-1)/7<-1$.
The first slot costs $b_1^{-1}$. This proves the claim for
both orders and arbitrary fixed finite products in matrix elements.

## 5. Sharp boundary of the test

Use the [conserved spinor curl](../../../transport_bounds_20261216/gate.md#5-a-strict-threshold-and-its-scope)
with mass measure $(\log(1/M))^\alpha dM$ on $0<M<e^{-1}$,
$\alpha>1$. The temporal component is a spatial divergence, so
(1) vanishes after integration, for each odd compact word, by
locality. Nevertheless, in the sum of squared vacuum norms for a spin basis,
the exact spatial spin trace in that example is $2|p|^2$. With
$\int\chi\ne0$, restrict to
$d/(2b)\le |p|\le d/b$, $d/(2b)\le M\le d/b$ for sufficiently
small fixed $d>0$. Both Fourier tests are bounded below there.
The measure contributes $b^{-3}$ from momentum and at least
$c b^{-1}(\log b)^\alpha$ from mass. Thus the sum is at least
$c' b^6 b^{-2} b^{-3} b^{-1}(\log b)^\alpha=c'(\log b)^\alpha$.
Even the positive averages specified in the cited theorem fail.
This example tests the implication from the vacuum criterion to
strong convergence, without the stress contact of §4.

For the two actual [fast weak thermal windows](README.md#6-evaluation-on-both-original-thermal-sequences)
the prior vacuum measures on $E\le r$ are
$\|\xi\|^2r^7/(560\pi^4)$ and twice this value. They give zero
in (5) by (11) and the prior strong bound. These are free limits.
For the interacting targets the separate graded reconstruction,
local current and contact assumptions, evaluation of (5), physical
normalization and strong convergence of the raw charge integrals
remain to be established.
