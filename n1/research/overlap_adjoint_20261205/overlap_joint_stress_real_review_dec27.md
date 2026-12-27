# Scientific review of real spacetime smearing of the four translations

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed Space.

**ACCEPT [Real §§1–4, (1)–(6)](overlap_joint_stress_real_dec27.md)**
at **2963efb39779780601048ba6d19fcc145df15187**
for translations, the two indicated improvements and
the mixed bracket with strictly nested supports.
I checked the eight direct inputs and the further
pins below on disk and at the [PR 1006](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1006)
merge **6de947949c5d315ea0881985a37ab59bda31f45f**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955
for the ordered joint insertion and support. Assume the
cited November and adjoint estimates throughout.

## 1. Which operator and which space

Use [Selection §§1–2](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
on the massless adjoint SU(2) Majorana overlap law,
all four spin signs antiperiodic, periodic links,
trivial imposed center, zero angle and the full
saturated integrals with one vacuum denominator.
The coupling choice is almost everywhere on the
specified interval. The cutoff limit at each fixed
period precedes the limit of the selected periods.
The original energy density $e$ vanishes by (3).

[Older fields Corollaries 2–3](overlap_schedule_older_fields_dec26.md)
**9619a59c52f07cfea9d24405b46bfa1a675e0575**
preserves the centered separated fields including
the stress $r\Theta^1$ and currents.
[Generation Corollary 2](overlap_schedule_generation_dec26.md)
**702d2bc52d65bc6a58f90f4540b00a5fa5a1c3b1**
gives an onto isometry from the current multiplet
space intertwining $H,\mathbf P$ and the charges.
[Space (1) and §4](overlap_joint_covariance_space_dec27.md)
**dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**
identifies this completion with the joint space.
Purely coincident measured distributions add no
separate local fields here.

For the single-field identification one also needs
the forms. Use [Operators (2)–(5), §7](overlap_schedule_operators_dec26.md)
**5fdc4007b02847b5bae766d53876d553a19fee4e**.
Between old words on either side of a positive gap,
(2) agrees for each old insertion and its image.
Vary the time test inside the gap. Continuity of
the heat-smeared forms gives agreement at the
central time. These word vectors form a core for
each power of $H$ by density and heat invariance.
Thus (3) extends agreement and (4) transports
each real-time smearing. The same argument used
for $J$ in §7 applies to $\bar J$, $\Theta$ and
the axial field with its spatial derivatives.
This also transports their vacuum spectral bounds.

## 2. Spectral powers

In [Stress Lemma 3, (11)–(14)](overlap_stress_generators_dec26.md)
**fab02bb6850cad013f7e8b148a10a9d72a59de5b**
the boost costs at most $E^4/m^4$ in a squared
tensor component at mass $m>0$. The inverse mass
power is already in (14). For an axial vector the
cost is $E^2/m^2$ and the spatial derivative supplies
at most another $E^2$. Use each corresponding
locally finite measure, including the allowed
massless contribution. The absence of a separate
origin term for the stress is part of the lemma.
The shell denominator leaves $E^3$.

Apply the upper bound to the whole test before
expansion. For $R'\ge R\ge1$ use decay of order
$2k+3+b$ in $R'E$ with $b>q+1$ as in Real (3).
The graph weight, cubic power and mass tail are
then paid. The time integral in $h_R$ contributes
no power of $R$. The two spatial transforms, energy
factor and spatial Jacobian give
$$
 R^3 R'^3 R'^{-3}R'^{-3}=(R/R')^3 .
$$
Replacing the cubic by a square leaves an extra
$R'$. With $l,l'$ the two dyadic labels, the exact
ordered sum is
$$
 \sum_{\substack{N<l,l'\le2N\\\mathrm{dyadic\ scales}}}
       8^{-|l-l'|}
 =\frac{9N}{7}-\frac{16}{49}(1-8^{-N}).
$$
Division by $N^2$ gives the squared rate in (2).
The growing time width distinguishes this test
from the fixed-profile obstruction of Stress (23).

## 3. Domain, signs and improvements

[Flux §§1–2 and (6)](overlap_full_action_flux_dec26.md)
**9316e4b64ba9e0dbcae94c8efed73b8657c4bad3**
uses the original common charge normalization.
[Algebra (3), (5), (17), (23)](overlap_supercharge_algebra_dec25.md)
**5d6e73239bb2937d3225e85794f27910c7446791**
gives the plus sign on $\mathcal C^1/2$ for
$\bar Q$ acting on $J$ and the stated
$\varsigma\mathcal C^3/4$. The reverse chirality
would switch the first sign. The potential scalar
$m=-ae$ of Stress §6 vanishes on Selection.
An added $c\,\delta_{\mu\nu}1$ would contribute
$-c\,8^{N+1}(8^N-1)\int\chi/(7N)$ on the vacuum
in the energy component, unbounded for $c\ne0$.

[Forward cone Theorem 3, (28)–(30)](overlap_forward_cone_dec26.md)
**d62c681a43badce702f3eccd0bf1cf00f0b3b70a**
gives the charge products on $D(H)$ and energy
bounds for the charges and their adjoints. Thus
Stress (28) holds on $\mathcal D_\infty$.
Operators Theorems 2–4 preserve this domain and
the charge variation preserves the supports of
compact words of any fixed weights. In the graded
Jacobi expansion the terms with the two odd
derivations in opposite orders add, for either
parity of $A$. Operators (9) replaces the local
charge on both $A$ and its variation when
$(1-\theta)R>2\varrho$.

In row four the improvements have
$$
 \mathcal C^1_{44}=
 -\sum_{\substack{j=1,2,3\\\mathrm{spatial\ frame}}}\partial_jR_j,
$$
$\mathcal C^1_{4j}=\partial_jR_4$ and
$\mathcal C^3_{44}=0$. Antisymmetry excludes a
time derivative also in $\mathcal C^3_{4j}$.
The differentiated cutoff is spacelike to every
support of $A$. Hence both commutators vanish.
With the spin matrix $\mathsf S$ of Forward cone,
$t^4\mathsf S^T=1$ and $\mathrm i t^j\mathsf S^T$
are the Pauli matrices. Coefficient comparison
therefore gives $-[H,A]$ and $-\mathrm i[P_j,A]$
in Real (5). Multiplying by $-1$ and $\mathrm i$
respectively gives the stated real densities.

The error on $A\Omega$ is now $A$ times the
vacuum error. Iterating Operators (5) raises the
energy power by a fixed integer independent of
$N$. Operators Theorem 3(c) supplies the $H$
core. Spectral truncation in $H$ converges in
the $P_j$ graph norm by strong commutation.
On each truncation $|P_j|\le H$ transfers the
core approximation. This identifies the closed
generators without requiring essential
self-adjointness of a localized density.

## 4. Nested real tests

Choose $\varrho$ strictly between
$(c_\chi+\theta)4^N$ and $(1-\theta)R'/2$.
Then the reflected Operators (9) applies to
the whole inner odd smearing. This proves (6)
at finite radii. The outer scale drops out of
the estimate by this exact equality. By
[Norm charges §4, Proposition 2](overlap_norm_charges_dec26.md)
**1e98715c10fbfb5ad50f63ccba0405e9e37b9994**
and the adjoint relation of Operators Theorem 2,
the Hilbert adjoint of the real smeared $J_4$
restricted to $\mathcal D_\infty$ is the combination
$-\mathsf S\bar J_4$ with that same test.
The outer and inner tests in (6) are different.
Neither convergence of individual real charges
nor convergence of the two separate ordered
products or of equal-radius brackets follows.

I checked [Stress scope §§1–2](overlap_stress_generators_scope_review_dec26.md)
**ec675ee975e7221d1513b95c6ff25a8594794b41**
and [E14.2](../../milestones/catalog.md)
**80917b3cf336426a9000cf9d14b92ea22f28a6e6**.
This establishes the stated integrated action.
Full coincident translation Ward identities,
identification with a microscopic displacement
tensor and a mass gap lie outside it.

I reran [Stress checks](check_overlap_stress_generators_dec26.py)
**7811006f3b2efdcb22bdd511f3a368a1fd62783a**,
[Operators checks](check_overlap_schedule_operators_dec26.py)
**563fae4be01888b2a5a51127b91016e2680bbc0e**
and [Charge checks](check_overlap_norm_charges_dec26.py)
**1a22e4103af95a8e83bdfac8ef62021fa3849283**.
All 42,752 comparisons passed, including numerical
controls. Independent exact checks covered 32
dyadic sums and shifts, 288 support margins,
840 spectral power comparisons and 128 graded
Jacobi tests including a reversed-sign control.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
