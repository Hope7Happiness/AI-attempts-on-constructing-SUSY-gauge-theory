# Scientific review of the one-scale estimate on completed products

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2, E12.2 and E13.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct
same-family internal AI reviewer. I previously reviewed
Strip, Freedom, Measured, Transport and the earlier
diagonal density and joint covariance scope.

**ACCEPT [Surface §§1–4, (1)–(6)](overlap_joint_stress_surface_dec27.md)**
at **017fbb06adc8c1a9036107fe507a005e3f1ee0c5**.
I verified all thirteen inputs on disk and at
**0f8392554a4715a457c59cea7dff9de20cc098cc**.
All except Ends, Strip, Real and Freedom also
match input main **6de947949c5d315ea0881985a37ab59bda31f45f**.

I retain the stated hypotheses of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
§§7–16 and 118–120 including Proposition 118.6
and Lemma 118.7 on pp. 954–955 for ordered groups.
Use the adjoint completed insertions for internal
coincidences. [Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
fixes the almost-everywhere coupling choice with
$e=0$. Keep the massless adjoint Majorana overlap,
periodic fundamental $SU(2)$ links, four antiperiodic
spin axes, zero angle, trivial imposed center, all
saturations and the original vacuum denominator.
The cutoff limit at fixed period precedes the
selected period limit.

## 1. Spectral powers of all components

Use [Space §4](overlap_joint_covariance_space_dec27.md)
**dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**,
[Operators (1)–(5) and §7](overlap_schedule_operators_dec26.md)
**5fdc4007b02847b5bae766d53876d553a19fee4e**
and [Real (1)–(4)](overlap_joint_stress_real_dec27.md)
**2963efb39779780601048ba6d19fcc145df15187**.
The old single-field sharp forms agree in separated
word pairings. Heat invariance and density make
these words a core for each energy power. The
form bound extends the agreement to smooth energy
vectors and time smearing gives the same vacuum
vectors. This step uses only one field on the vacuum.

For the stress, [Stress (2), (11)–(14)](overlap_stress_generators_dec26.md)
**fab02bb6850cad013f7e8b148a10a9d72a59de5b**
and [Rotations Lemma 3](overlap_rotations_dec26.md)
**85f13a2f3805d247d5966581607b14f31523f1a6**
give fourth power of the energy before the shell
factor $1/E_{\mathbf p}$. The tensor is orthogonal
to all invariant vectors by its expression through
the odd charge and derivatives. This excludes an
origin term without vacuum uniqueness.

For the axial vector, denote the scalar and vector
rest weights at positive mass by $u,v$, respectively,
relative to the mass measure $d\sigma(m^2)$ of the
spectral decomposition. The time component has
density after the shell factor
$$
   \frac{u E_{\mathbf p}^2+v|\mathbf p|^2}{m^2 E_{\mathbf p}}
    \ge \frac{(u+v)\epsilon^2}{m^2\sqrt{M^2+1}}
  \quad
  (0<m\le M,\quad 0<\epsilon\le|\mathbf p|\le2\epsilon\le1).
$$
Fix a spatial test with transform bounded away from
zero on this annulus. For $M\ge1$ use a time test
$M\eta_1(Mt)$ with $|\widehat\eta_1|$ bounded below
on $[0,2]$. Operators (5) bounds its squared norm
on the vacuum by a polynomial in $M$. Thus the
integral of $(u+v)m^{-2}$ against $d\sigma(m^2)$
through $M$ is finite and polynomially bounded.
The boost costs at most $E_{\mathbf p}^2/m^2$
in each squared component. Each profile derivative
costs at most $E_{\mathbf p}^2$ in the square,
including the time derivative. On the punctured
null cone the vector is along the null momentum,
and any origin part is killed by differentiation.
This proves the energy cube after the shell factor
for **every** row of both improvements.

For [Charge limits (6)–(7)](overlap_charge_limits_dec26.md)
**1674ccac109997ba31e4f3eac881633488875086**,
the rest spin projectors contracted on a real
boost row give $2/3$ and $1/3$ times its squared
length on the spinor space. Its length squared
is $1+p_i^2/m^2$ for a spatial row $i$ and
$|\mathbf p|^2/m^2$ for the time row. The spin
trace contributes $2E_{\mathbf p}/m$. Positivity
bounds each spin component by the trace. Hence
the density after division by $E_{\mathbf p}$
is bounded by
$$
     E_{\mathbf p}^2\,\frac{4s+2s'}{3m^3}
$$
for the two rest weights $s,s'$.
[Norm charges (4)–(5) and §4](overlap_norm_charges_dec26.md)
**1e98715c10fbfb5ad50f63ccba0405e9e37b9994**
gives polynomial growth for both chiralities.

On the null cone use [Algebra (3), (17)](overlap_supercharge_algebra_dec25.md)
**5d6e73239bb2937d3225e85794f27910c7446791**
and [Forward cone (28)–(30)](overlap_forward_cone_dec26.md)
**d62c681a43badce702f3eccd0bf1cf00f0b3b70a**.
With derivative momentum $k=(-E_{\mathbf p},-\mathrm i\mathbf p)$,
the spinor matrix of $k$ multiplied on the right by
the transpose of the adjoint matrix $\mathsf S$
is $-(E_{\mathbf p}1+\mathbf p\cdot\sigma)$.
On each compact positive-energy annulus it has
rank one. The charge anticommutator has the same
range. A row killing this range gives zero sum
of squared norms of the charge and its adjoint
on that spectral subspace, using the row as a
bounded momentum multiplier there. Thus the
antisymmetrization in Charge limits (7) vanishes.
Its coefficient $-r/3$ is nonzero. The remaining
vector-spinor line has squared weight bounded by
$C E_{\mathbf p}^3$. The mirrored equation uses
the other chirality and $\bar r\ne0$. The origin
is excluded by (17) and the annihilation of
invariant vectors by both adjoint rows. No global
inverse of the energy is used.

## 2. Endpoints and the spatial derivative

For $j$ time derivatives, $l=0$ for the spatial
cutoff and $l=1$ for one spatial derivative, the
squared powers in Surface (4) are
$$
   (6-2l)-2j-3-(3-2\gamma)=2(\gamma-l-j).
$$
Here $\gamma=0$ for the even fields and $1/2$
for the odd ones. Since $R E_{\mathbf p}\ge
E_{\mathbf p}\ge m$, extra rapid decay absorbs
both the fixed graph weight and the polynomial
mass measure, including a possible null shell.

I checked [Ends (1)–(7)](overlap_joint_stress_ends_dec27.md)
**70b2c09524ae103d6f4f09968730a8ff6917d5c0**
with [Slab (2)–(3)](overlap_diagonal_density_slab_dec26.md)
**3baf44b89977cfbce4ebb808ea7e96fdb85e9341**.
At the lower end $[E]=e^{-\delta H}[T_{-\delta e_4}E]$
has heat left after applying $e^{sH}$ for $s<\delta$.
At the upper end the heat length is $s-\tau>0$.
Moving the odd insertion through the product
contributes $(-1)^{|E||Y|}$ there. For
$z=s-\mathrm i t$, $\partial_s=\mathrm i\partial_t$,
so the integrated derivatives use
$(-\mathrm i)^j\eta_R^{(j)}$. After time smearing
Operators (5) gives the endpoint values in every
graph norm. Both moment systems through
degree three use coordinates $s$ and $s-\tau$.
The endpoint remainders are bounded by $C R^{-1}$.

[Ward (1)–(2)](overlap_full_action_ward_dec26.md)
**607f2d52319db1f4cb2e03dc23d88e2f89852852**
and [Positive energy §§1, 3–4](overlap_full_action_cone_dec26.md)
**bcb145815c642316efb7af87b585df84a3adaf51**
give $-H,-\mathrm iP_j$ for the translation fluxes
and the two original charge rows. The derivative
of the enclosing time profile gives lower minus
upper. The spatial derivatives enter with a plus.
[Freedom (1), §3](overlap_joint_stress_freedom_dec27.md)
**556ddf606ea744dcd424d074ad8f2401c87b7893**
cancels the two Hessian terms for the first
improvement and the antisymmetric contraction
for the second, before any contact restriction.

For small real shifts the enclosed vector equality
therefore holds against every reflected class.
[Strip (1)–(5)](overlap_joint_stress_strip_dec27.md)
**40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**
extends the sides through $|\operatorname{Im}w|<R/4$.
The common rectangle suffices for the identity at
$w=-\mathrm i t$ since $\theta<1/4$. For the
separate side estimate the interval of Strip
contains the entire fixed shift to $L_0$ above
the slab. Its fourth derivative after averaging
costs $R^{3-1-4}=R^{-2}$. The first four Taylor
coefficients there cost $R^{\gamma-1-j}$ for
$0\le j<4$. These bounds prove Surface (2).

## 3. Domains and cancellation

The heat on both ends of $A=\mathbf O(E,\tau)$
and $B=\mathbf O(F,\tau')$ puts $B\Omega$ and
$AB\Omega$ in the common smooth energy domain,
preserved by the smeared fields and global rows.
Composition gives the translated product in the
slab of width $\tau+\tau'$. Subtracting the
estimate on $F$ with multiplier $(-1)^{|Y||E|}A$
cancels the vacuum term since
$$
   (-1)^{|Y|(|E|+|F|)}=(-1)^{|Y||E|}(-1)^{|Y||F|}.
$$
The second error needs only its ordinary norm
because $(1+H)^k A$ is bounded. The global
identities of [Charges (2), (4)](overlap_diagonal_density_charges_dec26.md)
**f0725bfdee9839073c1b6a4699f8b62d2b297e58**
give bounded extensions of the limiting
commutators with the prescribed contacts.
The adjoint action uses the reflected combination
on the common domain for real tests.

I checked 2,156 boost rows in rational arithmetic,
160 symmetric Hessian coefficients for each
improvement, 44 Fourier powers and all eight
parity triples. The following finite checks passed.

* [Charge limits, 423 comparisons](check_overlap_charge_limits_dec26.py)
  **9ed5096b6a6d624a6227dbee4fa21b3310f534f1**.
* [Stress, 7,795 comparisons](check_overlap_stress_generators_dec26.py)
  **7811006f3b2efdcb22bdd511f3a368a1fd62783a**.
* [Norm charges, 928 comparisons](check_overlap_norm_charges_dec26.py)
  **1a22e4103af95a8e83bdfac8ef62021fa3849283**.
* [Density, 13 tests](check_overlap_diagonal_density_dec26.py)
  **6bd707868fcaac215ac8fd51e842d97cf4b8a22b**.

The rates $R^{-1}$ and $R^{-1/2}$ apply to
the subtracted vector and to the commutator
on each fixed pair of compact completed products.
An odd vacuum norm may grow as $R^{1/2}$.
No uniform estimate on the Hilbert unit ball,
mass gap, grade or formal verification follows.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
