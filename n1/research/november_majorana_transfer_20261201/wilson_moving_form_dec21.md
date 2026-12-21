# Concentration and the Wilson kinetic inequality for a moving mass tolerance

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14, C18 at
B08.5, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **3f27618e2d8f1de1a9e457dcd4ff264ff351fea7**.

Use [the finite primitive (1)–(8)](wilson_moving_symbol_dec21.md)
at **4eeea8129b64694a9b8a5d0a898217ee08f3fb78**. Use the original
pure Wilson measure, $g^2=4/\beta$, $\ell=1+\log\beta$,
$\beta/\log N$ in a compact positive interval and the cells $B$
of [spatial symbol §1](wilson_spatial_symbol_dec19.md), of side
$L_a$ through $2L_a$ bonds with $L_a$ dyadic between $16\sqrt\beta$
and $32\sqrt\beta$. Keep the real seams and allow flat phases in
the form comparison.

## 1. Joint bound

Take $\epsilon=\beta^{-1/10^9}$ or any fixed positive multiple thereof.
For all sufficiently large $\beta$ and every field,
$$
 \boxed{\displaystyle
 K\le\epsilon^{-2}H_0^2+(\alpha_*+\epsilon)g^2 1+\epsilon^{-8000} Q,
 \qquad \|Q\|\le C .}                                                \tag{1}
$$
As in spatial symbol, $Q$ sums boundedly many range projections per
cell. Each is determined by that cell's closed links, supported
within distance $20\lceil\epsilon^{-65}\rceil$ of it, with identity
on spin and real site-color entries in a local seam frame. Include
the marked sites of [plane phase §3](wilson_plane_phase_dec19.md)
on the regular subdivision and the sites within distance six of
any face with chord exceeding $2\epsilon^{2000}$.

For $2L_a\mid N$ and any list of cells of bounded site multiplicity,
the integer majorants $h_B^+$ of the rank sums, valid at once on
all link perturbations of chord at most $\beta^{-100}$ and including
all reflected tests, satisfy for integers $j_B\ge1$
$$
 \boxed{\displaystyle
 \mathbb P_{\rm g}\{h_B^+\ge j_B\ \text{on the list}\}
 \le\exp\left(-c\beta^{1-1/20000}
                  \sum_{\substack{B\\\mathrm{listed}}}j_B\right).}  \tag{2}
$$
The pure probability estimate is used on auxiliary regular tori.
There is no regular divisibility condition on (1).

## 2. Averaging the linear face term

Use $L=\lceil\epsilon^{-24}\rceil$ in [spatial features §§1–3](wilson_spatial_features_dec19.md).
The norm of the face function $H$ of the finite primitive is at
most $C\epsilon^{-2}$. At level $d=L,2L,\ldots,s$, with
$\beta^{3/8}\le s<2\beta^{3/8}$, apply features (5)–(8) first to
a function of norm at most one. Multiply all costs by
$C\epsilon^{-2}$. Keep $T_0=\ell^4$ and take $\kappa=1$ there.
For $X_I\le T_0$, the anchor densities $a_I$ are at most $C T_0$
at every site, and a bounded number of parents meet it at each
level. The same bound in units of $\beta^{-1}$ holds for $E_f$
when $\beta E_f\le T_0$. Thus the whole regular cost in units
of $K_B+\beta^{-1}1$, including the root, is at most
$$
 C\epsilon^{-2}\big((1+T_0)L^{-1/2}
                   +\sqrt{\beta T_0/s^3}\big)=o(\epsilon^2).
$$
This uses the geometric sum of $d^{-1/2}$, without tile marking
for the regular densities. For the irregular ones use the
right side of features (8) and the conditional tail (2) there.
At each level the targets are disjoint within each cell and
parity, complementary paths stay inside the node, and the
largest node fits the $L_a/8$ support requirement eventually.
Color intersecting cells, then separate parities and reflections
as in that proof. The raw weights have supremum $C\epsilon^{-2}\ell$
since $|S_I|\le n_I$. The square of the sum and Hölder over levels
cost at most $C\ell^2$. The part with $\beta E_f>T_0$ in (6)
there has weight at most $C\epsilon^{-2} E_f$ per incidence.

For replacement by the actual normalized midpoints the products
have length at most $CL$. When the complementary chords are at
most one, the second derivative in directions of maximum norm
one is bounded by $C L^2$ on a fixed neighborhood of all the means.
Use the centered Gaussian linear term, and bound the expected
squared maximum displacement by $C L/\beta$ by summing the
variances, also for repeated links. The complement costs at most
$C(1+L)^3e^{-c\beta}$ by the normal tail, including the linear
term there. For targets of chord at most $\beta^{-1/4}$ this gives
a site cost $C\epsilon^{-2}L^3\beta^{-5/4}=o(\epsilon^2/\beta)$,
using uniform averaging over the smallest box.

For all remaining target or path failures charge each site of the
smallest box $C\epsilon^{-2} L^3/\beta$ for a large target with
all complementary chords at most one, and $C\epsilon^{-2}$ when
a complementary chord exceeds one. In the first case there is a
witness $\beta E_f>\sqrt\beta/2$, in the second $E_f>1/2$.
Use the maximum charge at a site, since the target weights there
sum to at most a constant before multiplying by $\|H\|$. Each
witness affects at most $C L^3$ sites. The sum of the squared
charges is therefore at most
$$
 C\epsilon^{-300}
     \sum_{\substack{f\subset B\\\mathrm{faces},\ \beta E_f>T_0}}E_f .
$$
All these comparisons retain the second-order midpoint contact.

## 3. Concentration of the local quadratic terms

Use the hypotheses of [spatial contacts §1](wilson_spatial_contacts_dec19.md)
with support radius at most $\epsilon^{-64}$, the estimates (6) of
the finite primitive and zero constant and linear terms. Allow
arbitrary deterministic positions and reflected patterns. Take the
least dyadic $r\ge\epsilon^{-6000}$ and partition each half-open
cell into tiles $R$ of $r$ through $2r$ sites per direction.
For $j$ tiles with bounded multiplicity of the enlargements, on
regular tori we have
$$
 \mathbb P_{\rm g}\!\left\{
  \left\|\sum_{\substack{x\in R\\\mathrm{sites}}}
     (g^{-2}M_x^R-\overline M_x)\right\|>\epsilon^4 |R|
                \ \text{on every listed tile}\right\}
                       \le e^{-c\epsilon^{4010}j r^4}.              \tag{3}
$$
Superscript $R$ denotes the tile tree frame. The mean is scalar
on color by equivariance. Here is the uniformity calculation
for the repetition in contacts (4)–(5).

Use $D=32r$ in that argument and the largest dyadic
$H\le\beta^{1/12}$ for the open chart. Thus $D\mid H\mid L_a$
eventually. After splitting into boundedly many translations and
colors, repeat each tile separately by the four slab inequalities.
Each open cube contains $(H/D)^4$ disjoint repeated marks as in
[curvature moments §§2–3](wilson_curvature_moments_dec16.md).
Use exactly the chart bounds in contacts §1. The logarithmic
normalization cost on an open cube is at most $C H^3\ell$.
The high-energy tail $\beta E_{\rm box}>A H^4$ costs $e^{-c_A H^4}$
in open Gaussian mass units for a large fixed $A$. On its complement
the maximum large-tree log norm is $d=C_A H^{5/2}/\sqrt\beta$.
This is $o(\epsilon^{202})$ even after multiplication by
$\epsilon^{-130}$.

Each local tree log is a product logarithm on paths of length
$C\epsilon^{-64}$, with linearization error
$C\epsilon^{-128}d^2$ and maximum norm $C\epsilon^{-64}d$.
The sum of their squared maximum norms over marked sites is bounded
by $C\epsilon^{-512} E_{\rm box}$, by the area bound
$C\epsilon^{-128}$ before squaring and the $C\epsilon^{-256}$
overlap. Conjugation to the tile root costs $C r d$ in norm.
Thus Taylor in the local tree, with the derivatives (6) of the
finite primitive, gives for the sum of errors in contacts (5)
divided by $H^4$ the bound
$$
 C_A\epsilon^{-2500}\big((1+r)d+\sqrt\beta\,d^2+\beta d^4\big)
                                                    =o(\epsilon^4).
$$
Indeed the cubic term uses the maximum times the squared sum.
For the product of a linear term and the linearization error use
$C\epsilon^{-256}H^2\sqrt{E_{\rm box}}$ for the sum of local
maximum norms. The last term uses only the squared error.

In the quadratic form on the curl coordinates, the local linear
tree angles cost $C\epsilon^{-128}$ times the local curl norm.
Hence the operator norm after choosing one real norming test
per tile is at most $C\epsilon^{-1300-256-256}\le\epsilon^{-2000}$
for small $\epsilon$. The last factor counts site overlap.
The open to periodic curl projection change and the covariance
rescaling cost $C\epsilon^{-2000}H^3$ in trace by contacts §1.
For the periodic Riemann error, each entry of the curl projection
has bounded norm and derivative at most $C/|\hat q|$ off zero
by the Fourier curl and transverse projection. Multiplying by
the displacement phase adds at most $C\epsilon^{-64}$ to this
derivative. Separate $|\hat q|\le H^{-1/4}$ with its neighboring
mesh boxes. Its volume and mesh fraction are at most $C/H$.
Outside, the mesh error is at most $C(H^{1/4}+\epsilon^{-64})/H$
per entry. A local quadratic form has at most $C\epsilon^{-512}$
entries each bounded by $C\epsilon^{-1556}$. The mean error per
site is thus $o(\epsilon^4)$ uniformly.

For standard Gaussian coordinates the eigenvalues of the tested
form are bounded by $C\epsilon^{-2000}$ with at most $C H^4$
entries. In the exponential Markov bound of contacts §1 take
the parameter $c\epsilon^{4004}$ with small fixed $c>0$.
The linear gain on the event is at least $c'c\epsilon^{4008}H^4$,
and the log of the centered moment is at most
$C c^2\epsilon^{4008}H^4$. The finite norming choice costs
$C(H/D)^4$ in log. Both this and $C H^3\ell$ are
$o(\epsilon^{4008}H^4)$. Multiply the open-cube bounds, take
the slab roots and retain the largest of the boundedly many
sublists. This proves (3).

### From tiles to the original form

Use the mean hypothesis (2) of contacts with $|a|\le C\epsilon^{-2000}$.
If a tile passes (3) and all its local faces have $\beta E_f\le T_0$,
then $\|M_x^R\|\le C\epsilon^{-2060}T_0/\beta$. In the column
replacement of contacts §1 use tolerance $\epsilon^4$. Its remaining
cost after the mean comparison is bounded by
$$
 C\epsilon^{-4200}T_0^2\beta^{-1}
 \left(r^2\langle v,K_Rv\rangle+
                  r^6 T_0\beta^{-1}\|v\|_R^2\right)
         =o(\epsilon^4)\langle v,(K_R+\beta^{-1}1)v\rangle .
$$
On a failed tile charge $C\epsilon^{-2100}T_0/\beta$ at each
site and $C\epsilon^{-1800}E_f$ for each nearby high face in
its supports. The probability of $j$ specified failures is
$\le e^{-c j T_0}$ by (3) and [energy boxes (6)](wilson_energy_boxes_dec15.md).
In fact $\epsilon^{4010}r^4/T_0\to\infty$, each face witnesses boundedly
many tiles, and the $C r^4$ choices per tile cost $O(\ell)$ in log.
The squared sum of the first charge times $\beta$ per tile is at
most $C\epsilon^{-4200}r^4 T_0^2/\beta=o(1)$. Thus contacts (3)
holds with error $C\epsilon^4$ in both places and the indicated
nonnegative exceptional weights. The argument applies also to
terms omitted deterministically by setting their $M_x$ to zero.

## 4. The positive reference and cell walls

For the positive form $A$ in contacts (6) use its local
minimization (8) with $h=\lceil\epsilon^{-32}\rceil$ sites
per side. The pinned free inverse has norm at most $C h^5/\rho$
by telescoping a path of length $4h$ from the pinned vertex to
each of the $h^4$ sites. The matrix and derivatives through
order three have norm $C\rho$ by bounded incidence. On the
$\epsilon^{202}$ link ball the inverse norm thus remains at
most $2C h^5/\rho$. Differentiating the Schur complement through
order three costs at most $C\rho(1+h^5)^4$ by the inverse
derivative formula, before volume division. The zero trial away
from the pinned site bounds the matrix on every field by $C\rho$.
The local tree argument in the finite primitive therefore gives
(6) there also for this matrix.

In the mean comparison of contacts (8) take momentum cutoff
$d=\epsilon^4$. Each input or output rank removal costs at most
$C\rho(d^2+1/(h d^2))=O(\epsilon^6)$ per site. The constant
is linear in $\rho$ because the output derivative has norm
$C\sqrt\rho$ on angles and the representative costs at most
$1/|\hat q|$. For the Riemann sum of $a_A$, the omitted ball
costs $C\rho d^2$ including neighboring mesh boxes. Outside,
the derivative of the integrand costs $C\rho/d^3$ since
the projection off the free output column is obtained by
normalizing that column of norm $\sqrt l\ge c\sqrt\rho|\hat q|$.
This gives an additional $C\rho/(hd^3)$. A constant trial variation
in contacts (8) bounds its mean by $C\rho$ from above by the
finite one-link variance. Losing a fraction
$C h/r$ of starts at walls costs $C\rho h/r=o(\epsilon^4)$.
Consequently contacts (7) holds with error $C\epsilon^4$.
Pass to $f(A)$ as in contacts §3. Here
$p(A)Kp(A)\le C K$ by $c\rho K\le A\le C\rho K$, and the
kinetic cost of the mean loss from $1-p(A)^2$ is at most
$C\rho n/\beta=o(\epsilon^4)$. For a scalar exceptional weight
at $y$ the row of $p(A)$ has norm at most one, so charge that
weight at all sites within $2n$, by Cauchy–Schwarz.

For the matrices of the finite primitive apply §3 with its
mean (8). Omit supports crossing a wall. Their original
absolute values cost the face sums of (6) there. The regular
part, divided by $g^2$, has supremum $C\epsilon^{-2060}T_0$
and tile average at most $C\epsilon^{-2125} T_0/r$ on the
adjacent tiles. Use [features (9)](wilson_spatial_features_dec19.md)
to pay $o(\epsilon^2)(K_B+\beta^{-1}1)$. The fourth powers
in (7) of the finite primitive with only regular faces cost
$C\epsilon^{-1900}T_0^2/\beta^2=o(\epsilon^2/\beta)$ per site.
For the remaining high faces use $E_f^2\le2E_f$.

### Keeping the weights inside their cells

Account first for the exceptional weights of the positive
reference and all other quadratic terms. Each original scalar
charge is based inside its cell. For a wall face use the cell
containing the face and its lower corner as base. The contributions
from a high face in (6) or (7) of the finite primitive can be
taken as $C\epsilon^{-1900} E_f$ at each affected site,
using the sharper $\epsilon^{-1800}$ when needed in §3.
There are at most $C\epsilon^{-260}$ such incidences per face,
and also per site. The same counts dominate the copies from
$p(A)$ since $n^4\le C\epsilon^{-44}$. For the positive reference
combine the weights at each base **before** copying. Thus at each
base $y$ there is a nonnegative total weight $W_B(y)$ to be used
at each of at most $C\epsilon^{-260}$ sites within $C\epsilon^{-64}$
steps. It is bounded by $C\epsilon^{-2300}$ using $T_0/\beta\le1$.
Its squared sum is at most the sum of the failed-tile squared costs
times a fixed constant plus
$$
 C\epsilon^{-4500}
       \sum_{\substack{f\subset B\\\mathrm{faces},\ \beta E_f>T_0}} E_f ,
$$
by the two incidence counts and Cauchy–Schwarz. This bound allows
the use of the simple overestimate charging **every** nearby site
for a wall face, independently of tiles on the other side.

Below $W_B(y)=\epsilon^{1000}$ use the path inequality of contacts
§3 to return these copies to $y$ at cost $C\epsilon^{-260} W_B(y)$
there. In the kinetic term at most $C\epsilon^{-520}$ ordered
pairs use an edge, by counting both endpoints within the given
radius, and the path length is at most $C\epsilon^{-64}$.
Thus the kinetic loss is $o(\epsilon^2)K$ after all cells.
Above the threshold charge the indicated coordinates, with
rank sum bounded by $C\epsilon^{-2260}\sum_{y\in B\ \mathrm{sites}} W_B(y)^2$
and coefficient at most $C\epsilon^{-2560}$ after all incidences.
These coordinate sets use only the base cell. The raw weights
of §2 already act on the closed cell and need no return.

## 5. Completing the rank comparison

Combining (1) of the finite primitive with (7)–(8) there and §§2–4,
use $\epsilon^2$ in its one-gradient Young bound, so the square
subtracted in (6) there is precisely the required one. For the
restricted column of §4 there, the total kinetic loss is
$O(\epsilon^2)K$ and the mass loss besides
$-(\lambda\alpha_*+O(\epsilon^2))g^2$ is $O(\epsilon^2)g^2$.
Indeed $\mathcal L\ge f(\mathcal L)=f(A)+B$ and the mean
contribution is $(a_A+b_B)g^2$. After restoring general columns,
the coordinate cost of the restriction is $C\rho$ by range two.
All scalar weights are still nonnegative and onsite.

For clarity let $W_B$ now denote the final combined onsite errors,
including the returned weights and §2. Their supremum is at most
$C\epsilon^{-3000}$. Use spatial symbol §6 with
$D=K_B+\beta^{-1}1$ and threshold $\tau=\epsilon^2$.
It gives
$$
 W_B\le\epsilon^2 D+C\epsilon^{-3000}P_B,\qquad
 \operatorname{rank}P_B\le C\epsilon^{-4}\ell
                \sum_{\substack{x\in B\\\mathrm{sites}}} W_B(x)^2 .
$$
The kinetic margin $\lambda-1=\epsilon/(16(1+\alpha_*))$
and $\lambda\alpha_*\le\alpha_*+\epsilon/16$ pay these additional
losses for all large $\beta$, including the sixteenfold overlap.
Combine coordinate projections by taking the union in each cell,
retaining $P_B$ separately. Their enlargements are $o(L_a)$.
The number meeting a site is bounded, and all are real with spin
identity after local seam removal. This proves (1).

Here are details of the joint rank budget to include the discontinuities.
Sum over the sixteen reflected versions of every cell. A majorant
before rounding down can be taken to be $C\epsilon^{-12000}$
times the sum of the following nonnegative terms per cell and
per reflection:
* $\sum_{f\subset B,\ \beta E_f>T_0/4\ \mathrm{faces}} E_f$,
* the number of failed tiles in §3 with both thresholds halved,
  divided by $\beta$,
* $\beta^{-1}\sum_{I\ \mathrm{nodes}}\mathbb E_0[(X_I-T_0/2)_+]$
  of features §3 over the levels, parities and axis pairs,
* $\beta^{-50}$.

For the second item one must include the tile volume in the
squared cost. In the stated units its required multiplier,
before rank and return factors, is at most
$C\epsilon^{-4200}r^4 T_0^2/\beta=o(1)$.
For high faces the exponents before rounding are bounded by
$4500+2260$ for the extra coordinate ranks, $4500+520+4$
for the returned squared weights apart from $C\ell$, and
$4260$ for the initial restriction. The last also covers the
fixed marks of plane phase by taking the coefficient large.
The feature weights use (8) there, with at most an extra
$C\epsilon^{-4}\ell$ before the spectral rank factor.
All fit inside the indicated multiplier.

Under perturbations a face change is at most $4\beta^{-100}$
in chord. On absence of the halved high-face mark the local
tree angles are $O(\epsilon^{-128}\ell^2/\sqrt\beta)$.
By (6) of the finite primitive and tree telescoping the change
of a tile average in units $g^2$ is bounded by
$C\beta\epsilon^{-1300}(r+\epsilon^{-128})\beta^{-100}
=o(\epsilon^4)$. Thus a perturbed failure requires the
relaxed test. For the conditional feature terms use the
$C\beta^6\beta^{-100}$ variation bound per expectation and
fewer than $\beta^4$ terms in features §3. The last budget
term covers the sum. Take the floor after summing, which
still dominates the integer ranks.

For $j$ listed cells the logarithmic moment of the sum of
these floors at parameter $\beta\epsilon^{40000}$ is at most
$C j\beta^{-48}$. In fact the first item follows by the subset
expansion in features (2) using energy boxes (6), with bounded
multiplicity and $O(\beta^2)$ faces per cell. The second uses
the same expansion with the joint failure bound in §3 and
its relaxed version. The third uses features (2) on one
level at a time with the color split of §2, then Hölder over
$O(\ell)$ levels. In each case the parameter after the multiplier
and these Hölder powers is smaller than the allowed one for
large $\beta$. The log cost per cell of the events is bounded
by a fixed power of $\beta$ times $e^{-c\ell^4}$. The additive
term costs at most $C\beta^{-49}$. Markov's inequality and
$\beta\epsilon^{40000}\ge c\beta^{1-1/20000}$ give (2).

[Exact tests](check_wilson_moving_form_dec21.py) cover the scale
inequalities, moving tile and rank budgets, and the local
positive reference calculation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
