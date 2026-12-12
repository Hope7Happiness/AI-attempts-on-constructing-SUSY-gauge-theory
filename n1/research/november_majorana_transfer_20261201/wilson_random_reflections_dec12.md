# Local polynomial products in the signed Wilson integral at every integer period

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **8861e770d53d9e487c427b0f4b0f36a67a853e77**.
[Canonical transfer and seams](wilson_signed_pressure_dec12.md).
[Full mass pressure](wilson_compact_pressure_dec12.md)
**d4a73248472b179667b0f9c5f16124b36fd3ec59**.

## 1. A bound with an arbitrarily small price per factor

Take the original compact Wilson gauge weight on the torus
of side $N$, $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$
in a fixed compact positive interval. Take real
$0<b_0\le |m|\le 1/2592$. Write $I^\eta$ for the full
gauge and Majorana integral with spin signs $\eta$ on
the four cycles, exponent $-\lambda^T C D_W(m)\lambda/2$
in the fermionic part and division by $\operatorname{Pf}(C)$.
Use $Z_4$ for the original four-antiperiodic partition.
Gauge links remain periodic. Denote the deficit of a face by
$E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$.

Fix a radius, a polynomial degree and a finite bound on
the number of distinguished factors per site. Let $P_i$
be scalar polynomials in the real quaternion link coordinates
in a cube of that radius at $x_i$, of at most that degree.
Assume $\|P_i\|_\infty\le1$. Of the $k$ factors let $l$
be distinguished, with the bounded multiplicity at each
center, satisfying for a fixed constant $D$

$$
              |P_i|\le D \sum_{f\ \mathrm{in\ its\ cube}} E_f .       \tag{1}
$$

The other factors can have arbitrary multiplicities. Use
$h$ single-site unit Majorana rows $\lambda(r_j)$ with
fixed complex coefficients. They can be on coincident sites.
For every $\epsilon>0$, at all sufficiently large integer
$N$, simultaneously in the signs, the lists and their lengths,

$$
 \boxed{\displaystyle
 \left| I^\eta\left[\prod_{i=1}^k P_i
                 \prod_{j=1}^h\lambda(r_j)\right]\right|
       \le Z_4\,e^{\epsilon k}\,C_{b_0}^{\,h}\,\beta^{-l/4}.}          \tag{2}
$$

The row product is ordered. One can factor out individual
supremum bounds before using the theorem, with (1) imposed
after that scaling. Neither individual factors nor their
product need be gauge invariant. The right side controls
the integral **after** cancellation. The denominator has
four antiperiodic signs even for a periodic input. In
particular the empty list gives $|I^\eta[1]|\le Z_4$.

## 2. A comparison before taking roots

For the four-antiperiodic spin let $C_m(u)$ be the product
of singular values of $CD_W(m)$, once per skew pair, with
a floor $u=b_0/2$. Write $d\mu_\beta$ for the unnormalized
pure gauge measure. We need

$$
 \int C_m(u)\exp\left(\sqrt\beta\sum_{f\ \mathrm{faces}}E_f\right)
                        d\mu_\beta \le Z_4\,e^{o(V)}.                 \tag{3}
$$

All remainders here are uniform in the given mass and
coupling range. For the free matrix at momentum $p$ let
$w_\mu=1-\cos p_\mu$, $w=\sum_{\mu\ \mathrm{axes}}w_\mu$.
The squared singular value is
$m^2+2(1+m)w+2\sum_{\mu<\nu\ \mathrm{axes}}w_\mu w_\nu$,
so the floor has no effect. On $[0,81]$ approximate
$\tfrac14\log\max(x,u^2)$ uniformly within $\delta>0$
by a fixed real polynomial. Its trace at $D_W^*D_W$
approximates $\log C_m(u)$ within $12\delta V$.
Take $N$ larger than twice its degree. Each closed hopping
word has zero winding. The difference from the free word
is bounded by a constant times a sum of $\sqrt{E_f}$
in a fixed cube. Indeed interchange adjacent orthogonal
steps until opposite steps cancel, with each interchange
costing at most $2\sqrt{2E_f}$ by adjoint conjugation.
The same closed free words apply at the thermal seam.
Thus with $p_{m,\rm f}$ the positive thermal free Pfaffian,

$$
 \log[C_m(u)/p_{m,\rm f}]
     \le 24\delta V+C_\delta\sum_{f\ \mathrm{faces}}\sqrt{E_f}
     \le 24\delta V+C'_\delta V/\sqrt\beta+
                            \sqrt\beta\sum_{f\ \mathrm{faces}}E_f .
$$

The [pure comparison following (4)](../wilson_signed_electric_flux/README.md)
gives $Z_{\rm g}(\beta/2)/Z_{\rm g}(\beta)\le 2^{9V}$.
By Hölder the cost at $\beta-2\sqrt\beta$ is at most
$2^{36V/\sqrt\beta}$ for $\beta\ge16$.
The [pressure estimate (1)](wilson_compact_pressure_dec12.md)
and [seam estimate (1)](wilson_signed_pressure_dec12.md)
give $\log[Z_4/(p_{m,\rm f} Z_{\rm g})]=o(V)$. First let
$N$ increase, then decrease $\delta$ to zero. This proves (3).

At any links the oriented coefficient of $h$ unit rows
has modulus at most $C_m(u) u^{-h/2}$. For even $h$ take
the complementary Pfaffian after unitary row reduction,
bounding the row volume by one and the determinant of
the compression by the product of the largest $12V-h$
singular values. Odd or excessive degree gives zero.
This is also the [skew clipping estimate](../joint65_20261211/wilson_clipped_rows_dec12.md)
without the spatial weights. It includes singular matrices.

Suppose a list with four antiperiodic signs has $l'$ intact
distinguished factors, still with the original multiplicity
bound per center. Each face occurs at most a fixed number
of times in (1). From $t e^{-a t}\le 1/(e a)$ for $t\ge0$
we get for their product in modulus

$$
          (C/\sqrt\beta)^{l'}\exp\left(\sqrt\beta
                                       \sum_{f\ \mathrm{faces}}E_f\right).
$$

All other scalar factors need only have norm at most one.
By (3) the integrated modulus estimate **in units of**
$Z_4$ is $e^{\rho_N V} u^{-h/2}(C/\sqrt\beta)^{l'}$
for some $\rho_N\downarrow0$ (a decreasing majorant
suffices). For an empty list use exactly one.

## 3. A reflection that can cut the insertions

In one transfer coordinate choose a uniform translate
of a pair of opposite cuts at distance $N/2$.
One cut crosses temporal links at their midpoints.
The other does the same for even $N$, and goes through
a time slice for odd $N$. Thus even and odd periods
use their own length throughout. After the cuts choose
one of the two halves with equal probabilities.
We give the integral inequality underlying this use
of probabilities.

Use the full spatial-link Hilbert space tensored with
the complete Fock space. Do not project a colored mark
onto invariant states. In the [coherent source map (4),
(8), (20)–(21)](signed_pressure_dec12_inputs/source_transfer_theorem.md)
let $B$ denote the spatial gauge multiplication times
the canonical Fock density. In canonical units an ordered
slice monomial in the coherent variables, with annihilation
labels $I$ followed by creation labels $J$, replaces $B$ by

$$
                              c_I B c_J^\dagger .                    \tag{4}
$$

Both products are in the indicated list orders. The
canonical scaling of each row cancels the inverse square
root of $2\kappa$ in that source map. These coordinates
are a unitary spin change of the original site generators.
A permutation to the indicated order contributes its
Grassmann sign. A rotation of transfer axis is the
[proper spin rotation of §3](wilson_signed_pressure_dec12.md).
Expand into these coordinate monomials **once per axis**,
at cost at most $\sqrt{12}$ per unit row by Cauchy–Schwarz.

For clarity retain the temporal links $g$ on every
transition. Its operator at these links is $K\,G(g)$
where $K$ is the Wilson spatial-link convolution and
$G$ the unitary site gauge representation on both
spatial and Fock variables. One may choose the oriented
links or their inverses so $G$ is a representation.
Indeed in the integral kernel this transforms the
spatial links on one end by the site rotations, giving
exactly the temporal plaquettes. On the Fock side
the exterior action transforms the coherent ket by
the same adjoint transport, yielding the two projected
temporal hops in its overlap with the bra. This is
the holonomy formula on each transition before Haar
integration. $K$ commutes with $G$ by bi-invariance
of the central convolution. Each unmarked Haar integral
is therefore the group projection. A scalar depending
on many links can be retained under the integrations.
For a periodic spin put parity at the crossing cut,
moving the seam there by site signs, including the signs
of any rows moved. These signs have unit modulus.

At a crossing cut replace each temporal link by the
product $g_-g_+$ of two independently Haar-integrated
half links and split

$$
                     K G(g_-g_+)= G(g_-) K^{1/2} K^{1/2} G(g_+).
$$

Each factor goes into its own half. At a slice cut
split (4) as $c_I B^{1/2}$ and $B^{1/2}c_J^\dagger$.
Scalar functions of links on that slice commute with
these factors and may be assigned to either side.
A slab includes the integrals over its internal gauge
variables. At fixed cutoff the slabs are Hilbert–Schmidt
since $K$ is positive trace class and the other factors
are bounded. The two factors in a trace can therefore
be bounded by their Hilbert–Schmidt norms, dropping
the unitary parity. The square of each norm is the
integral of the chosen half and its reflected adjoint.
In particular:

* On interior slices adjunction reverses order and
  exchanges annihilation with creation. At a cut
  slice the new coherent word has either the list
  $I$ and its reversed adjoint or the reversed adjoint
  of $J$ and $J$, with the full $B$ between them.
  This follows by cyclicity at the gluing slice.
  In both cases it has form (4). No reordering through
  $B$ or through another Fock generator is needed.
  The number of rows averaged over the two choices
  is unchanged. The same holds at interior sites,
  where a row occurs twice or zero times.
* Each reflected crossing rejoins $K^{1/2}$ to itself.
  The two half links compose with one inverted, giving
  the ordinary Haar link with a possible scalar mark.
  The trace is now ordinary in this direction.
  All other directions retain their previous spin
  signs. Reflection on time labels is geometric for
  the links, with complex conjugation of coefficients.
  The reflected trace gives the modulus of the stated
  Berezin integral even if the reordering of odd words
  contributed an overall sign.

Here is precise accounting for the scalar marks.
An intact polynomial whose cube avoids both planes is
duplicated by reflection or discarded. Its supremum
bound and (1), when applicable, persist. When its cube
meets either plane, remove its distinction, if any,
and expand it as a sum of products of single-link
polynomials. Substitute the two half links on crossing
bonds before this expansion. For the fixed cube and
degree the sum of absolute coefficients costs at most
a fixed $A\ge1$, taking factors of supremum at most one.
This follows by taking a monomial basis of the restriction
space on the compact product of groups, with bounded
coefficient functionals in supremum norm, then using
quaternion multiplication. There are only finitely many
cut positions in a cube. The number of single-link
factors on each side is bounded by a fixed $D_1$.

Take individual quaternion coordinates as the elementary
factors. Allow also real linear functionals on a quaternion
of norm at most one. For a crossing bond bearing such
a factor, expansion at the next cut of that bond costs
at most another fixed $A$, by expanding one of the two
quaternions in its four coordinates. There is **one**
linear factor per half in each term. On rejoining, for
the entire list on that bond, change the two independent
variables to their product with one inverted and one
auxiliary Haar variable. At fixed auxiliary variable
one half contributes scalars of modulus at most one
and the other gives linear functionals of the rejoined
link of norm at most one, since the change uses unit
quaternion multiplication and inversion. Integrate
the auxiliary variable by the triangle inequality.
Thus one linear factor per original occurrence suffices
on that crossing at the next step. An elementary factor
off a crossing is assigned whole to one side, including
on a shared slice. It occurs twice or zero times.
No norm of a projection onto a nontrivial charge sector
is required.

These rules give an upper bound on the log modulus
by the log of the expansion cost plus the average
of the two new log moduli, using a supremum over
normalized terms and auxiliary variables where needed.
More precisely sum the absolute coefficients **before**
taking logarithms and take the largest resulting product
of two norms. After gluing one can maximize separately
over the auxiliary variables. Empty or zero monomials
can be kept with dummy supports or discarded when zero.
One can also use a supremum by approximation. At a zero
left side the inequality is automatic. The bounds on
sizes, locations and retentions below hold for any
such choices made before subsequent independent cuts.
All integral moduli here can be divided by the same
$Z_4$, because the two exponents add to one.

## 4. Repeated random reflections

Let $L\ge2$ be a large **fixed** integer. In each of
the four axes make $s=\lceil N/L\rceil$ independent
steps of §3, including the independent fair choice
of half. Use the same spin coordinates within an axis.
After the four axes every terminal word has four
antiperiodic signs. Expectations in the rest of the
proof refer only to this finite tree of bounds.

At any step an intact cube is touched with conditional
probability at most $C/N$. Its number of descendants
has conditional mean one when untouched, counting
both copies on the chosen side and zero on the other.
The expected number of intact cubes never increases.
For the final distinguished count $l'$ this proves

$$
                         (1-C/L)l\le\mathbb E l'\le l                 \tag{5}
$$

for $N\ge L$. The bound on multiplicity per center is
preserved because no surviving cube touches a mirror.
The expected number of first expansions of cubes is
at most $Ck/L$. An existing elementary link factor
is cut with conditional probability at most $2/N$.
Its mean number of descendants is one, also at a
crossing, by the single-factor rule. New elementary
factors contribute at most $2D_1$ per expanded cube
in either child. Thus the expected number at every
step is bounded by $Ck/L$, and the total expected
logarithmic expansion cost of all scalar factors is
at most $Ck/L$. The expected number of rows remains
$h$. Including the four axis basis changes and the
terminal row cost therefore costs at most
$h\log(12^2 u^{-1/2})$ in the logarithm.

We next need the probability of a **nonempty** terminal
word. On the continuous circle of circumference $N$
fold the discarded half onto the retained one by
reflection, fixing the retained half. Each new marked
site or link midpoint projects under this map to an
old one, using the entire original cube for an intact
polynomial or its first expansion. More explicitly,
record a footprint of all sites and link midpoints
in each initial cube, and each initial row site.
The new footprint is contained in the inverse image
of the old one. A split link is recorded by its
midpoint on the mirror. A row on a cut slice stays
on that slice. For links in the other coordinates
the fold acts on their common coordinate. Thus
nonemptiness implies that the image of the entire
torus under the composed folds meets some initial
footprint point. The choices of polynomial terms
cannot enlarge this image.

In a given axis the composition mapping back to the
initial circle has the same law as the forward
composition by independence and identical distributions.
After one fold the image is an arc of length $N/2$.
Thereafter it is an arc of length $d\le N/2$.
Every fold is nonexpanding. For $d\ge8$, a mirror
falls in the middle half of the arc with probability
at least $d/(4N)$ by the unit grid of the first cut.
The next length is then at most $3d/4$, since the
fold overlaps the two parts starting at the mirror.
For $z_j$ the mean length after step $j$ this gives

$$
 z_{j+1}\le z_j-\frac{(z_j-8)_+^2}{16N},\qquad
                              z_s\le 8+32 N/s .                     \tag{6}
$$

Use convexity and, while $z_j>8$, the reciprocal
of the positive excess, which increases by at least
$1/(16N)$ as long as the next excess is positive.
The distribution is invariant under integer translations,
so any fixed site or half-integer has probability at
most $(z_s+1)/N$ of lying in the image. The four axes
are independent. A union bound over the initial points
gives

$$
          \Pr(\text{nonempty terminal word})
                      \le C (k+h)L^4/V .                            \tag{7}
$$

The factor $\rho_N V$ from §2 now costs only
$C\rho_N L^4(k+h)$ after taking roots. This is why
a fixed positive clipping floor and a comparison
with vanishing log loss **per site** suffice.

Apply the terminal estimate of §2, (5) and (7) to
the iterated log inequality. The log of the left side
of (2) divided by $Z_4$ is at most

$$
  C k/L+C\rho_N L^4(k+h)+h\log(12^2 u^{-1/2})
                  -(1-C/L)l\log(\sqrt\beta/C).
$$

Take $L$ sufficiently large for the first coefficient
to be below $\epsilon/2$ and the retention at least
$3/4$. Then take $N$ sufficiently large for the
second coefficient to be below $\min(1,\epsilon/2)$
and the last term to be at most $-(l/4)\log\beta$.
This proves (2) on both parities. In particular,
no factor growing exponentially in a spatial surface
was introduced at an odd period.

[Finite checks](check_wilson_random_reflections_dec12.py)
test folds on both grids, loss and replication counts,
the sliced source identities, link convolution and
the fixed-floor comparison.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
