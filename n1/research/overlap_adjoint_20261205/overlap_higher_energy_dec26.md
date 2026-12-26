# A common energy domain for the invariant fields through dimension five

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2,
D08, D09, D10.2, D12 and F01. Li Botao, operator. OpenAI Codex GPT-6
/root, 26 December 2026 UTC. Input main
**262baa0898d80e85ebe41daffcd4daa0c3c03bd5**.

Use [the common trajectory (1)](overlap_antiperiodic_common_dec25.md)
**7b906167516995dad0b39bbe0d74309ae5ea4eb4** and the following inputs.

* [Stencils §1](overlap_composite_five_dec25.md)
  **887396f0de5db114c2be7fd4cd506b53b65eb821**,
  [profile derivatives (3)–(10)](overlap_composite_jets_dec25.md)
  **d95219f72baf171408e50853456ffde982106621** and
  [collisions (1)–(16)](overlap_composite_collisions_dec25.md)
  **6beabf2969ffbce3f02c11ff3830ccfe1aa00783**.
* [Connected (1)–(3)](overlap_division_connected_dec24.md)
  **410a60374454c009fc491f795d845805283f7f17**,
  [density §1](overlap_mixed_density_dec25.md)
  **d9614d156fe8705e2ec60d5159c7d216ebeb1789**,
  [volume (1)–(7)](overlap_antiperiodic_volume_dec25.md)
  **d0b834d5678f515f8feec873a7cf4d8c76e14f85** and
  [translations §§1–4](overlap_antiperiodic_states_dec25.md)
  **29703740ecaae04097e2ee4d223ae7b8436f0ae7**.
* [Energy §§1–4, 6–7](overlap_energy_bounds_dec25.md)
  **e5ce1550d18b6510a95680b5c2920a2690c8e831**,
  [sectors §§1–3](overlap_clustered_sectors_dec25.md)
  **ae5e9fe1fcda522f1bd1a6995dfafc151b35fb0b** and
  [generation §§1, 6–7](overlap_generation_dec26.md)
  **665ec8161370442f24ec4a74efc49f2925192fb7**.

The upstream comparison is [November, §126, (126.22)–(126.25),
pp. 1038–1040](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**. In the extraction
from p. 1038 “The estimate for several insertions” through p. 1040
“copies of that product” the site sum uses distinct roots farther
than $2(b^3+b)$ at both ends. We have no such separation on the
last steps. Use the unrestricted absolute multilinear bound of
connected (3), retaining the compensation on prescribed flag sets
and summing the full packing on its assigned flags. We use its
extension to six profile derivatives and three-slot stencils in
collisions §2. All conclusions depend on the cited analytic
estimates and their November inputs.

## 1. Separated products

Use the massless fit with antiperiodic spin on all four axes,
periods $d=3^i$, spacing $a_s=a_0L^{-s}$ and cutoff $a_N$.
Take first the cutoff limit at each selected period and then the
four-space limit of collisions Theorem 3, refining the same
subsequences as necessary. Keep the undivided coefficients at
every rank and the original vacuum division. There is one field
$O(v;f)$ for each level-zero vector of the stencil spaces of
dimensions $3,7/2,4,9/2,5$ (respectively $6,24,85,196,460$
coordinates), with the lower lifts of profile derivatives (7)–(10).
This is a count before field equations. In this note use the
centered fields
$$
       \overline O(v;f)=O(v;f)-\omega(O(v;f))\,1                       \tag{1}
$$
with the expectation of the corresponding cutoff, period or
four-space functional. The centering stays fixed upon decomposition
into sectors. An invariant constant times $\int f$ may be restored
for the older fields as in translations (1). We include $1$.
A word is a finite sum of ordered products of these marks with
smooth compactly supported, pairwise disjoint profiles in each
product. A derivative means differentiation as a distribution.
There are no auxiliary variables in these words.

**Lemma 1.** The separated words have continuous translations and
positivity in each oriented coordinate half-space. In each such
direction they give a nonnegative self-adjoint $H$, the three
commuting momenta $\mathbf P$ strongly commuting with $H$ and
an invariant unit vector $\Omega$.

**Proof.** At the bare level the nonscalar part of a single field is
a sum of fixed stencils at $y$ with coefficients multiplying
$\partial^\gamma f(a_Ny)$, $|\gamma|\le2$. The coefficients are
independent of $y$ by profile derivatives (4), (7)–(8), including
the lower columns. Equation (1) removes the scalar and replaces
each stencil by its difference from its mean. On disjoint supports
all many-label counterterms vanish. So simultaneous shifts in
$a_N\mathbb Z^4$ are exact, with the spin transport on a seam.
Approximate any shift by these shifts. The fixed-period bounds of
collisions Theorem 2 and Proposition 3 apply with one strictly
positive lower bound on the distances, in $C^6$, also to the terms
from (1). This proves invariance at the cutoff limit and then at
the volume limit by collisions (13).

The reflection at a grid plane acts on (1) by reflection and
conjugation of the profile and the same index matrix as on $O$,
by pairing with the empty word in the reflected form. For
$S=C\gamma_4$ in the charge-matrix notation of collisions §6,
the cubic transforms by $-S^{\otimes3}$, a two-gluino stencil by
$-S^{\otimes2}$ times the geometric signs, and a one-gluino
stencil by $S$ times those signs. The order of marks is reversed.
Use the reflected half with the extra minus on odd words for the
opposite orientation. Translation of the plane now gives positivity
on all coordinate planes, also at fixed period on the two halves
bounded by opposite planes. Signed permutations and the associated
spin matrices act about any origin. Choose invariant norms on the
finite component spaces by averaging over this finite lifted group
and the reflections.

Here is a useful form of the large-cell bound. For a fixed large
side $\ell=3^k/2$ with margin one from the faces, the cost of a
cell containing $p$ marks, $|v_i|\le1$, can be taken to be
$$
       \kappa_\ell(p)\prod_{\substack{i\\\mathrm{marks}}}
                   \|f_i\|_{C^{16p+7}},\qquad \kappa_\ell(0)=1 .       \tag{2}
$$
The absolute value for different cells is bounded by the product
of the costs. To see this first retain the factor $r^{-16p}$ and
$C^6$ profiles of collisions (13). The filled estimate **before**
taking its root in that proof has precisely this cost per copy,
including the fixed margin. For a centered word expand (1) in
each copy. For a subword use the corresponding filled bound and
volume (6) with empty cells as needed. Single means have uniform
$C^6$ bounds by (13). Start at an allowed offset, then translate.
Equivalently the filled proof uses only the size of the margin.
All constants are independent of sufficiently large selected $d$.

For the passage to (2), in the open interior of each support use
a smooth dyadic partition at distance of order $2^{-j}$ from its
complement, $j\ge0$, grouping distances above a fixed constant in
the first band. Such a partition follows by summing a smooth
Whitney partition over cubes of comparable side. The derivatives
of order $l$ of a band cost $C_l2^{jl}$ and its distance from the
complement is at least $c2^{-j}$. All derivatives of a smooth
profile vanish on the boundary of its support. Taylor expansion
at the nearest boundary gives for the band of $f$
$$
       \|f_j\|_{C^6}\le C_p2^{-(16p+1)j}\|f\|_{C^{16p+7}} .
$$
For a tuple of bands in the cell take $r=c2^{-\max_i j_i}$,
reducing $c$ for the intercell margin. The factor
$2^{16p\max_i j_i}$ is paid by the largest index and the product
of $2^{-j_i}$ is summable. For the original disjoint compact
supports convergence in $C^6$ already suffices to identify the
answer. This argument removes the distance dependence for these
products. It specifies no value on a diagonal.

Use the form $\omega((\Theta F)G)$ with $F,G$ above the plane,
where $\Theta$ denotes its reflection. Complete modulo its null
space. For each $F$ the pairing with the normal translate $T_tF$
is bounded for $t\ge0$ by (2), placing the two translated words
in cells of a sufficiently large common grid after a choice of
offset. The semigroup is symmetric. Iterating
$\|[T_t F]\|^2\le\|[F]\|\,\|[T_{2t}F]\|$ gives a contraction.
Continuity follows from the product bounds on compact sets. The
tangential shifts are commuting strongly continuous unitaries.
Translations (4) gives the assertion. $\square$

## 2. One mark in each small cell

Take a side $\ell=3^k/2$, $k\le0$, with margin $\ell/8$ and write
$\|f\|_{(\ell)}=\max_{j\le6}\ell^j\|\partial^j f\|_\infty$,
taking the maximum over the derivatives of order $j$. Use the
level $q=0$ if $\ell\ge a_0$, otherwise $a_q\le\ell<La_q$.

**Proposition 2.** There are fixed $C_0,N_0$ such that for one
mark in each of any finite number of distinct cells, $|v_c|\le1$,
$$
 \left|\omega\left(\prod_{\substack{c\\\mathrm{occupied\ cells}}}
                         \overline O(v_c;f_c)\right)\right|
       \le\prod_{\substack{c\\\mathrm{occupied\ cells}}}
                       C_0\ell^{-N_0}\|f_c\|_{(\ell)} .                 \tag{3}
$$
This holds on every sufficiently large selected torus after the
cutoff limit, including the completely filled torus, and in four-space.

**Proof.** First use $C^6$ norms at most one. In a filled torus set
$M=d/\ell$ and $V_j=(d/a_j)^4$. Thus
$V_q/M^4=(\ell/a_q)^4\le C$ with a fixed constant. We estimate
the density **at $q$**. For the induction only put
$$
 s_0=2q+K,\qquad u=L^{-A s_0},\qquad
 r_j=u L^{-2\max(j,s_0)},\qquad r=uL^{-2s_0}.                          \tag{4}
$$
Here $K,A$ are fixed below. For the cutoff limit at fixed $d,\ell$
it suffices to take $N>s_0$. These radii are used in bounds only.

At $j\ge q$ let $g_j,h_j$ be the evaluated per-root sums of
connected (1) with these radii for one label and at least two
labels, respectively. A singleton reads only descendants of one
root by the single-column recursion, hence at most a fixed number
of cell labels at this root since $a_j\le\ell$. By collisions
(7) and the one-mark bounds there, with the singleton exponent
bounded by $109/100$,
$$
     g_j\le C u L^{-91\max(j,s_0)/100},\qquad p_j\le P L^{j/10},        \tag{5}
$$
where $p_j$ is the nonlinear coefficient of connected (2).
These estimates use the full single-field lifts. At a raw flag
only a bounded number of stencil centers can meet it, as in
collisions §2. The number of cells has not entered either constant.

Each set with $m\ge2$ labels meets $m$ different supports, so
there is no additional bare term or local subtraction on this
set. At $j\ge s_0$ the spare cover exponent gives at least
$4(m-1)D_j$, with
$$
             D_j=c L^{19j/20-q} .
$$
Indeed a tree of the cover visits all the supports up to distance
$C b_j a_j$ from its vertices. The disjoint initial lengths from
their $\ell/4$ separation give the factor $m-1$ of collisions
(15), and $b_ja_j\le C L^{-19j/20}$. Increase $K$ to absorb the
end balls. In particular
$19j/20-q\ge9j/20+K/2$ for $j\ge s_0$. Fix $K$ sufficiently large
so that $D_j\ge 4(j-s_0+1)\log L$ there and so the estimates below
hold at all $q\ge0$.

Let $w_j$ bound the per-root sum of the **intercell scalars**
produced in step $j+1\to j$, already at the constant radius $r$.
The radius change for an output of $m$ labels, from $r_{j+1}$
to $r$, costs $L^{2m(j+1-s_0)}$ above $s_0$, including the step
at $s_0$. Since $m\le2(m-1)$,
$$
  L^{2m(j+1-s_0)}e^{-4(m-1)D_j}
       \le e^{-3(m-1)D_j}\le e^{-3D_j}.                               \tag{6}
$$
This payment is made at each $m$ before the label sum. It also
pays the smaller change to $r_j$ for $h_j$. As long as
$p_j(g_{j+1}+h_{j+1})\le1/2$, connected (2) and its scalar
version give, with a fixed $C$ and $B_0=CL$,
$$
 h_j+w_j\le
 \begin{cases}
    e^{-3D_j}\big(B_0h_{j+1}+p_j(g_{j+1}+h_{j+1})^2\big),& j\ge s_0,\\
    B_0h_{j+1}+p_j(g_{j+1}+h_{j+1})^2,& q\le j<s_0 .
 \end{cases}                                                         \tag{7}
$$
The initial $h_N$ is zero. For $j\ge s_0$, induction gives
$h_j+w_j\le u^2 e^{-D_j}$. Indeed $e^{-D_{j+1}}\le L^{-j}$
after increasing $K$, the square costs at most
$C u^2 L^{-172j/100}$ after multiplication by $p_j$, and
$e^{-2D_j}(B_0+C)\le1$. The smallness condition follows from
(5) and this same induction.

For $q\le j<s_0$ choose $B\ge2+B_0+C$ with $C$ large enough
for the square estimate when $h_{j+1}\le uL^{-s_0}$.
Choose $L^A\ge B L^5$. Increase $K$ once if needed. Then
$$
     h_j+w_j\le u^2 B^{s_0-j}\le uL^{-5s_0}.                          \tag{8}
$$
In fact the induction at $j+1$ gives the required bound on
$h_{j+1}$ and the square in (7), including $p_j$, is at most
$Cu^2L^{-172s_0/100}$. This also checks smallness on the entire
interval. With $V_j=L^{4(j-q)}V_q$,
$$
 \begin{aligned}
   \sum_{\substack{q\le j<s_0\\\mathrm{steps}}}V_j w_j
         &\le C V_q L^{4(s_0-q)}u L^{-5s_0},\\
   \sum_{\substack{j\ge s_0\\\mathrm{steps}}}V_j w_j
         &\le V_q u^2\sum_{\substack{j\ge s_0\\\mathrm{steps}}}
                                     L^{4(j-q)} e^{-D_j}\le C V_q .
 \end{aligned}                                                        \tag{9}
$$
Only steps below the cutoff occur in the left sides.

The one-label scalars above the stop cancel by subtraction. For
each label the pending one-label subtractions at $j<q$ cost
at most $C L^{2q}$ in total. In fact the roots of an entry
meeting its cell at cover $n$ number at most
$C(1+\ell/a_j+(1+n)b_j)^4$, also across a seam. Use a spare
cover exponent and $b_j\le C L^{j/20}$ with the singleton
scalar bound $C L^{109j/100}$. The sum of
$C L^{129j/100}$ suffices. There is no pending intercell
subtraction. The change (1) after the cutoff limit costs a
bounded number per label by (13) of collisions for a singleton
in a fixed large box. At finite cutoff use convergence for the
finitely many marks of this particular torus, increasing the
onset as necessary.

The proof of density (1) at $q$ now bounds the regular and
packing increments by $\exp(C V_q)$ and the intercell scalar
factor by the same bound by (9). Each pending number multiplies
a subproduct with its label omitted. The estimate also applies
with any labels omitted, either by setting the omitted sources
to zero or using their original radii. Restoring each label
once and integrating the unmarked normalized density gives for
the filled value
$$
 \left(C r^{-1}+C L^{2q}+C\right)^{M^4}
 \exp\left\{\big[C(1+x_q)+w_0 L^{-4q}\big]V_q\right\}.                 \tag{10}
$$
Here $x_q=x+q\ell_\beta$ as in energy §1, with the fixed running
step $\ell_\beta$ and common $w_0$ of the selected periods.
Taking the $M^4$-th root costs at most $C\exp(C'q)$, since
$r^{-1}=L^{(A+2)(2q+K)}$. Moreover $L^q\le C/\ell$.
From unit scaled profiles we lose at most $C\ell^{-6}$ per mark.
Volume (6) applies on this grid by Lemma 1 with $M$ even and no
auxiliary buffers. Empty cells have filled value one. This proves
(3) and its volume limit. $\square$

Only the radius is charged for the extra $s_0-q$ steps in (8).
Observing at $s_0$ instead would put $L^{4(s_0-q)}$ in the
exponent per cell of (10).

## 3. The operators

Use $x_4$ for time. For functions on space write $|g|_*$ as in
energy (9), increasing the maximum order to six. Thus it is the
sum over integer unit cubes of the largest supremum of derivatives
through order six on the cube. For a spacetime test $h$ put
$$
  |h|_{1,j}=\sum_{\substack{0\le i\le j\\\mathrm{derivative\ orders}}}
                  \int_{\mathbb R}|\partial_t^i h_t|_*\,dt,
           \qquad h_t(\mathbf x)=h(t,\mathbf x).
$$
Let $\mathcal H$ be the completed space of Lemma 1,
$\mathcal D=\bigcap_{k\ge0}D(H^k)$. Use $\varphi$ for the form
corresponding to one of (1).

**Theorem 3.** For every integer $m>N_0+4$, every $k\ge0$ integral,
$0<\varepsilon\le1$ and $h$ Schwartz, there are bounds
$$
 \begin{aligned}
  \|e^{-\varepsilon H}\varphi(g)e^{-\varepsilon H}\|
     &\le C\varepsilon^{-N_0-4}|g|_*,\\
  |\varphi(g)(\psi',\psi)|&\le C_m |g|_*
                 \|(1+H)^m\psi'\|\,\|(1+H)^m\psi\|,\\
  \|(1+H)^k\varphi(h)\psi\|&\le C_k|h|_{1,k+m}
                                          \|(1+H)^{k+2m}\psi\|.
 \end{aligned}                                                       \tag{11}
$$
Here $\varphi(g)$ is at time zero, and
$\varphi(h)=\int e^{\mathrm iHt}\varphi(h_t)e^{-\mathrm iHt}dt$
uses real time. These spacetime-smeared fields are closable,
translation covariant and preserve $\mathcal D$, with adjoints
there given by the time reflection on components and conjugation
on tests. The same assertions hold on the cyclic space of these
fields with its own smooth domain.

**Proof.** For $a$ one mark in a cell as in (3) in the first
time slab, put $\hat a[G]=[a\,T_{\ell e_4}G]$. The reflection
$a'$ at its middle gives $\langle G',\hat aG\rangle
=\langle\hat a'G',G\rangle$. Thus null vectors are respected.
For $\psi=[G]$ the numbers
$c_n=\langle\psi,(\hat a'\hat a)^n\psi\rangle$ are nonnegative
and $c_n^2\le c_{n-1}c_{n+1}$ by Cauchy–Schwarz, alternating
the forms $\langle\,\cdot\,,\,\cdot\,\rangle$ and
$\langle\hat a\,\cdot\,,\hat a\,\cdot\,\rangle$.

Take $j=3^i$ so large that each term of $G$ fits in a cube
of side $j\ell$ above zero, at positive distance from its faces.
For $n$ divisible by $j$ use volume (6) on time slabs of width
$j\ell$ at arbitrarily large fixed periods first. The $2n/j$
interior slab factors each contribute at most
$(C_0\ell^{-N_0}\|f\|_{(\ell)})^j$ by (3) on the normal stack
of cells of side $\ell$. For each exterior slab use the filled
bound of collisions §6 on cubes of side $j\ell$, with its fixed
positive margin and minimum internal distance. The constant
depends on $G,j,\ell$, independently of $n,d$. To apply this
bound the cube can be translated as a whole, and (1) expanded
as in (2). The spatial grid for this second estimate can be
chosen separately for each exterior term. Taking the period
limit, then $n\to\infty$ in $c_1\le c_0^{1-1/n}c_n^{1/n}$,
gives $\|\hat a\|\le C_0\ell^{-N_0}\|f\|_{(\ell)}$.

For $f=\chi\otimes g$ with $\chi$ supported inside the time
margin, a spatial partition at scale $\ell$ costs
$C\ell^{-3}|g|_*$ by the scaled norm. Denote the resulting
operator by $u_\ell(\chi)$ and put
$v(\chi)=e^{-\ell H}u_\ell(\chi)e^{-\ell H}$. As in energy (12),
shifts imply
$$
     v(\chi^{(i)})=(\operatorname{ad}H)^i v(\chi),
     \qquad \|v(\chi^{(i)})\|\le C_i\ell^{-i}\|u_\ell(\chi)\|,
$$
where $\operatorname{ad}H$ is commutation by $H$ on the left.
For the new profile order put $t_0=\ell/2$,
$P(t)=(t-t_0)_+^7/7!$, and take a smooth scaled cutoff $\eta$
equal to one near $t_0$ inside the margin. Then
$$
 \delta_{t_0}=(\eta P)^{(8)}
   -\sum_{\substack{1\le i\le8\\\mathrm{Leibniz\ terms}}}
                  \binom8i\eta^{(i)}P^{(8-i)} .                      \tag{12}
$$
The first primitive is $C^6$ with scaled norm at most $C\ell^7$,
the remaining sum smooth with scaled norm at most $C\ell^{-1}$.
One can first mollify (12) within the margin. The primitives
and smooth remainders converge in $C^6$, so the operator limits
are in norm, with cost $C\ell^{-N_0-4}|g|_*$. Translation of
the center inside a smaller slab gives a continuous density
for $v$ by the same formula. Integrating the mollified evaluation
against a smooth test gives back $v$.

Evaluating between shifted words now identifies this operator
with the field between two heat factors of length $3\ell/2$
as in energy (11). For two choices of $\ell$ the operator at
the longer time is the shorter one with the difference on both
sides, by this equality on dense words. Consecutive lengths
have ratio three. This proves the first estimate of (11).
Integrate the two independent heat times against
$t^{m-1}e^{-t}/\Gamma(m)$, using the shorter time capped at one
for the norm. This proves the second. For the third, integration
by parts gives $[H,\varphi(h)]=\mathrm i\varphi(\partial_t h)$
as forms. Move $k+m$ factors of $1+H$ from one side to the other,
using this commutator, and put $(1+H)^{-m}$ on the test vector.
The second bound gives the third by duality. Adjointness follows
from the slab reflection on the word core, then the second and
third bounds. Covariance follows from translation of the slab
and the real-time definition.

Let $\mathcal P$ be the polynomial algebra on $\mathcal D$ in
these fields and $1$. As in [physical charges, Lemma 2](overlap_physical_charges_dec25.md)
**3748d6370edb846beba2f360eb611057151418b2**, its cyclic space
$\mathcal H^0=\overline{\mathcal P\Omega}$ is the closed span of
positive-time words whose factors lie in disjoint time slabs.
Indeed matrix elements of the products with intermediate
$e^{\mathrm iz_jH}$ are holomorphic for $\operatorname{Im}z_j>0$.
The first line of (11) bounds them by powers of the inverse
imaginary gaps, and the last gives the real distributional
boundary after smearing. Vanishing against all such ordered
Euclidean products gives zero by the identity theorem, and
vanishing of the real boundary gives zero by boundary uniqueness
with polynomial growth. The two spans are cores for all powers
of $H$ on this space by invariance under the heat semigroup and
the real-time group respectively. The third estimate gives
invariance of $\mathcal D\cap\mathcal H^0$ under the fields.
No identification of all equal-time Euclidean configurations
with these ordered products is needed. $\square$

## 4. Compatibility of the sectors

**Proposition 4.** The four-space functional admits a decomposition
on the enlarged separated words into functionals clustering in
the mean. Almost every component has (11) with the same constants,
and a unique invariant vacuum line on $\mathcal H$ and $\mathcal H^0$.
Its restriction to the older fields has the law of the former
clustered components. In particular on the selected $e=0$ trajectory
the previous interacting vacuum results hold on the old subspace
inside almost every enlarged component.

**Proof.** Use sectors (a)–(e) on the present words, with the cost
(2) in condition (d). In (e) test the zero identities of the full
functional on these words. Use the smooth test topology on compact
subsets. Lemma 1 gives membership and (2) gives the common
continuity for compactness and metrizability. In particular the
uniform estimate sectors (2) for any fixed number of translates
and reflections holds even if their distances shrink, since the
higher seminorms of the fixed profiles are bounded. In choosing
the offset use the sum of the lengths excluded by all the words
and their images, taking the side larger than this sum.

The arguments of sectors Lemmas 2–5 apply verbatim to this
cost. Specifically the large-box mean in Lemma 2 uses only
the positive semigroup and the commuting shifts. The signs in
Lemma 3 use the opposite orientation for odd words and commuting
reflections on even words. For the doubling argument of Lemma 4,
the $2^{n+1}$ separated reflected cell copies are in different
cells, each with the **same** cost (2) for its own number of
factors. This is also the property used to remove the extra
constant by the slab iteration of Lemma 5. Thus the perturbation
by an even word at infinity preserves (a)–(e) as in sectors
Theorem 1. The extreme points are precisely the clustering
functionals and the invariant line in their Hilbert space is
$\mathbb C\Omega$. Apply sectors Theorem 2 (Choquet decomposition).
The same line is present in $\mathcal H^0$.

For the short-slab bound in a component use energy Theorem 5.
Here are the details relevant to the changed words. For an even
word $A$ let $D_A$ be given by inserting its distant box average
in the pairing, taking the limit of sectors (3). It is bounded
by sectors (6) and polarization. Moving a slab factor to the
other side before taking the limit proves
$D_A\hat a=\hat aD_A$ by translation invariance of the distant
average. The matrix elements of a product of the $D_A$ are
the integrals of the component matrix elements times the
corresponding product of component expectations. For induction
insert the last box above all the fixed supports, use weak
convergence from sectors (2)–(4) and dominated convergence
from (2) here. Conjugates are included by reflection. With $P$
a polynomial in these expectations and $D_P$ the corresponding
operator, it follows that
$$
 \int |P(\lambda)|^2
  \left(C_0^2\ell^{-2N_0}\|f\|_{(\ell)}^2\|[G]_\lambda\|^2
              -\|[a\,T_{\ell e_4}G]_\lambda\|^2\right)d\mu(\lambda)
  =C_0^2\ell^{-2N_0}\|f\|_{(\ell)}^2\|D_P[G]\|^2
              -\|\hat a D_P[G]\|^2\ge0 .                              \tag{13}
$$
The polynomials separate the points of the compact set. Density,
then a countable set of words and profiles and (2), give the
slab bound almost everywhere. For the countable set use
rational spatial centers and strict margins, then translation
and approximation from within the cell. The remainder of
Theorem 3 applies component by component.

To check the old law, take any fixed list of old separated
words. In either decomposition integrate the product of their
component expectations. This is the same iterated limit of the
original functional with each successive word averaged over
a distant box, by clustering with all earlier words fixed.
The exchange with the measure uses (2) here and sectors (1)
for the old decomposition. Adjoin the reflected words for
complex conjugation. Hence all mixed moments agree, and the
coordinates are bounded for each word. Polynomial approximation
on the common compact coordinate boxes gives equality of the
finite-dimensional laws. A countable dense family determines
the law. This argument first applies to the original bilinears
and currents, restoring the same constants in (1).

For dimension four use generation (19) with the original smaller
spectators, then successively more dimension-four spectators.
In the enlarged decomposition the integrated squared errors are
the same four-space norms, since the older fields have identical
correlations. Their square roots are summable over the
approximation levels for each fixed word. Therefore the same
norm limits hold almost everywhere on a countable family, along
with their limits paired against the empty word. Equivalently,
for the replicated expectation of a separated word one can
shift all its factors above zero and approximate one factor at a
time in the integrated norm. Choose the finite separated sums
for each approximation with an extra summable error. This
determines the expectations as measurable limits of those of
the old bilinears and currents. Continuity gives the remaining
profiles. This identifies the old dimension-four restriction
with generation §6, using [the sector supplement](overlap_generation_scope_review_dec26.md)
**fc16802b039143ee60cfefa24e07deb481851e4a**. The old closed
span reduces the shifts and the old bounded slab operators,
since their adjoints also preserve this span. The heat forms
and the real-time fields there thus agree with the previous
ones. $\square$

In particular one may choose the compact set and separating list
of [boundary §1](overlap_sector_boundary_dec26.md)
**fea349f485004d70d0bd539fff6a6cd4a0f460bd** in the enlarged
space, intersecting the pullback of the old full-measure set with
that of Proposition 4. No assertion is made that an arbitrary
previously fixed individual component outside this set lifts.
The only energy inequality here on the larger space is $H\ge0$.
There is no assertion of $\ker H=\mathbb C\Omega$ without the
spatial momenta in the kernel condition, or of a forward cone,
graded spacelike locality or an equality of the two field
spaces. No mass gap or gate completion is inferred.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
