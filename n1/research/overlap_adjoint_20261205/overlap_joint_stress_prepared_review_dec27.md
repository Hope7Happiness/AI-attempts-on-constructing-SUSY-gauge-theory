# Scientific review of translations on prepared joint vectors

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed Space,
Real and Ends.

**ACCEPT [Prepared §§1–4, (1)–(6)](overlap_joint_stress_prepared_dec27.md)**
at **9968e811981bda7224672023d0c50c130cc34489**
on the specified preparation domain, with uniform
strong convergence for bounded total length.
All twelve direct inputs match disk and
**3425e1c9bb01cb4807f097c9d5815e58fadad0ac**.
The six preceding this branch match main
**6de947949c5d315ea0881985a37ab59bda31f45f**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955,
for the joint ordered insertion and support. Assume
the cited November and adjoint estimates.

## 1. Space, graded action and rate

Keep [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
on the massless adjoint SU(2) Majorana overlap,
four antiperiodic spin axes, periodic links,
trivial center, zero angle, all saturated terms
and one vacuum denominator. Use the same
almost-everywhere coupling choice with $e=0$,
cutoff limit and subsequent selected period
limit. [Measured §§1–4](overlap_joint_stress_measured_dec27.md)
**4ce4f2a83f8b636b03723e37bc880a1b0f563936**
requires the one common start of the polynomial
marks, with the stated further simultaneous
choice. It supplies the compact polynomial test
after joint evaluation. Each surviving measured
part has even parity. By [Space (1), (6)–(7)](overlap_joint_covariance_space_dec27.md)
**dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**
the class is $A\Omega$ with a heat factor on
each side of $A$. A scalar output multiplies
$e^{-\tau H}$. An additional slab is separated
by a positive margin, so composition uses the
original ordered joint law.

For even rows the error of [Surface (1)–(2)](overlap_joint_stress_surface_dec27.md)
**017fbb06adc8c1a9036107fe507a005e3f1ee0c5**
after averaging costs
$$
 \frac1N\sum_{\substack{N<l\le2N\\\mathrm{dyadic\ scales}}}2^{-l}
 =\frac{2^{-N}(1-2^{-N})}{N}.
$$
The remaining vacuum vector costs $C/\sqrt N$
by [Real (1)–(6)](overlap_joint_stress_real_dec27.md)
**2963efb39779780601048ba6d19fcc145df15187**,
multiplied by $\|(1+H)^k A\|$. The signs follow
from $-\Theta_{44}$ and $\mathrm i\Theta_{4j}$.
The indicated derivatives of [Freedom (1)](overlap_joint_stress_freedom_dec27.md)
**556ddf606ea744dcd424d074ad8f2401c87b7893**
have zero enclosing flux. The compact real-time
factors commute with the differences at each
sufficiently large radius. [Operators (5)–(9)](overlap_schedule_operators_dec26.md)
**5fdc4007b02847b5bae766d53876d553a19fee4e**
then costs only a fixed increase of energy power.

For two homogeneous slabs the two vacuum terms
in the graded difference have the same sign
$(-1)^{|Y|(|E|+|F|)}$. The commutator errors are
therefore $C R^{-1}$ for even rows and $C R^{-1/2}$
for odd rows. [Charges (2)–(4)](overlap_diagonal_density_charges_dec26.md)
**f0725bfdee9839073c1b6a4699f8b62d2b297e58**
identifies the bounded limit operators. In
particular $\mathrm i[P_j,A]=\mathbf O(D_j\mathcal M E,\tau)$
so the flux has the negative sign. For (4)
the entire inner support lies strictly within
the outer charge margin. Real (6) removes the
outer scale exactly. This proves the nested
mixed bound on the smooth preparations. It
supplies no individual odd-charge convergence
or equal-radius product limit.

## 2. Uniform shift margin

At radius $(1-\epsilon)R$ the profiles in the
rescaled time and spatial arguments are
$$
 (1-\epsilon)\eta((1-\epsilon)t+s/R),
 \qquad
 \chi((1-\epsilon)\mathbf x+\mathbf y/R).
$$
The first has integral one, with support radius
at most $(\theta+\epsilon)/(1-\epsilon)<1/4$.
The second is one on the unit ball and vanishes
beyond $(c_\chi+\epsilon)/(1-\epsilon)$. Its
derivative is supported in this fixed annulus.
The shifts range over a compact parameter set.
Hence all fixed seminorms, Fourier decay bounds
and time derivative integrals used in Surface
are uniform. [Strip (1)–(5)](overlap_joint_stress_strip_dec27.md)
**40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**
and [Ends (4)–(7)](overlap_joint_stress_ends_dec27.md)
**70b2c09524ae103d6f4f09968730a8ff6917d5c0**
use the original preparation and fixed Euclidean
time gaps. With the uniform profile constants
the even error at one scale costs at most
$C/((1-\epsilon)R)$. All scales have the same
physical translation, so the full vacuum average
is unitarily translated with its energy norm
unchanged. The additional compact factors have
a uniform locality margin growing at least as
$(1-\theta-2\epsilon)R$ before subtracting their
fixed support costs.

## 3. Antiunitary symmetry and extensions

By [Density §4](overlap_diagonal_density_local_dec26.md)
**35515869cc1bde938293cc00fcd9a11ad9090df2**
and Space (1), the old current completion is the
whole space. [Stress Lemma 2 and Theorem 2(c)](overlap_stress_generators_dec26.md)
**fab02bb6850cad013f7e8b148a10a9d72a59de5b**
supplies the CPT operator $\mathsf J$ and its
action on the rank-two real-time tensor. Time
reversal and antilinearity give
$\mathsf J H\mathsf J^{-1}=H$.

For graph orthogonality in $D((1+H)^k)$ to
all time translates of an old local vector,
the corresponding scalar spectral pairing
weighted by $(1+\lambda)^{2k}$ is a finite
complex measure by Cauchy–Schwarz. Its Fourier
transform vanishes. Remove the weight on bounded
intervals and exhaust the energy spectrum.
Ordinary density now proves graph density.
This justifies extending the tensor reflection
identity by Operators (5) from the old core to
$\mathcal D_\infty$. Only the original unshifted
test has to be real and even. Thus $\mathsf J$
interchanges the two deficiency spaces of the
symmetric $L_N$, even when $\mathsf J^2$ is
negative on odd vectors. No uniqueness of the
self-adjoint extension is needed.

Spectral truncation in $H$ commutes with $L$.
On a truncation, graph approximation by positive
classes for $H$ suffices for $L$ since
$|L|\le(|s|+|\mathbf y|)H$. The range of this
core under $L-z$ is dense for nonreal $z$.
The resolvent bound $1/|\operatorname{Im}z|$
and (1) there give the asserted strong limit
for any choice of extensions.

## 4. Product estimate

For an exact preceding translate $\Phi$,
$e^{\mathrm i uL}\Phi$ is smooth in every
energy graph norm by the cone bound. At fixed
$N$ Operators (5) gives graph smoothness for
each extension on this orbit. Differentiation
therefore gives
$$
 \mathrm i e^{\mathrm i(1-u)\widehat L_N}
           (L-L_N)e^{\mathrm i uL}\Phi .
$$
The partial displacement, including the fraction
$u$ of this step, has length at most $d$.
Prepared (5) applies throughout. The spatial
component sum costs at most $\sqrt3|\mathbf y|$
times the largest component bound. Thus
integration costs $C_\Psi(|s|+|\mathbf y|)/\sqrt N$.
In the telescoping sum the approximate factors
act on the left by unitaries only. The estimate
is independent of step count and extension
choice. On an arbitrary Hilbert vector the
additional approximation error is at most twice
the distance to the chosen prepared vector.
This gives uniform strong convergence for
bounded $d$. The rate on the dense domain does
not assert operator-norm convergence or convergence
for every length allowed by (5).

I reran [Stress checks](check_overlap_stress_generators_dec26.py)
**7811006f3b2efdcb22bdd511f3a368a1fd62783a**,
[Operators checks](check_overlap_schedule_operators_dec26.py)
**563fae4be01888b2a5a51127b91016e2680bbc0e**
and [Density checks](check_overlap_diagonal_density_dec26.py)
**6bd707868fcaac215ac8fd51e842d97cf4b8a22b**.
All 7,795 and 34,029 comparisons and 13 tests
passed, including numerical controls. Independent
exact checks covered 64 dyadic sums, 1,360 shift
margins, all eight parity triples, 36 coefficients
of the differentiated matrix product through order
nine and 254 ordered matrix telescoping identities.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
