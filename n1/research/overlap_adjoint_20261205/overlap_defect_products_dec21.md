# Products of the full overlap breaking and the ordered gluino equations

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap E07, C14, C18 and D02.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Input main **dfc756a0486892f97da2446a001cd213e541db0a**.

## 1. Physical products

Use $a=1/N$, $V=N^4$, $N=32\cdot3^j$, $g^2=4/\beta$,
$\beta/\log N$ in a compact positive interval. Keep periodic links
and spatial spin, antiperiodic time, zero external center background,
$D_m=m+(1-m)D$, $0\le m\le1$, and the positive Majorana exponent
$\lambda^T CD_m\lambda/2$. The operator $D$ is the
[November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64).
Use the vacuum $p_m\,d\mu_\beta/Z_m$ with the orientation,
nonnegativity and strict normalization of
[the finite Ward calculation §§1–3](ward20_current_and_defect.md)
at **e15e7ad13ed0742d07ce68b7cd1c07cabbcfda36**.

In order take $r\ge1$ full defects $B$ from (17) there,
$k$ equations $D_m\lambda$, $l$ ordinary fields $\lambda$,
and $h$ gauge multipliers. At their respective sites take
unit-bounded covectors and scalar multipliers. They may depend
jointly and measurably on the links and positions. Use the
original [equation contact (9)–(10)](ordered_physical_edge_equations.md)
at **3eef2de94841ee2513a40289a828e8b3fad4fcef** on all $k$ equations
together. Equivalently for their test matrix $F$ and odd tags $\xi$
multiply by
$$
       \exp\left(-\xi^T F D_m C^{-1}F^T \xi/2\right)
$$
in the source convention with odd tags on the left. No contact
is added to $B$. This is the positive-exponent version of the
test used in [the one-defect Wilson calculation](../joint65_20261209/wilson/equation_surplus_defect_dec09.md)
at **60d01d709541d23bd791f2e1c1f8776b1f5ba5e6**.
Use the ordered **field** coefficient, including its conversion
sign from the tags.

For a joint test $\Phi$ include all site sums with the original
physical factors per insertion, respectively
$$
 \frac{a^{-1/2}}g,\qquad a^{3/2},\qquad a^{5/2},\qquad a^4 .
$$
These are $a^4$ times the field factors of dimensions $9/2$,
$5/2$, $3/2$ and zero with the displayed Ward coupling. At
$k>l+3r$ or odd $r+k+l$ the reading is exactly zero. At
$k=l+3r$ its absolute value is at most
$$
 \boxed{\displaystyle
 k!\left(\frac{C_D(1-m)g}{4}\right)^r\|\Phi\|_\infty .}             \tag{1}
$$
Here $C_D$ is the convergent constant in (4) below. The same bound
holds summing absolute values after the fixed-link Berezin contact
calculation and before the gauge integral. In particular the
unmodified full product vanishes in the physical limit for every
fixed list in this family. The current in place of even one defect
is zero here by the degree bound.

### Repeated collar factors

Even when several defects use the same link, the weighted
integrand has a well-defined zero extension at the collar.
For the [bump and convolution](gauge_weight.md)
at **0211c833324ee597dafa82a6422de23296102397**, every fixed
derivative of the bump is bounded by $C_\delta f^{1-\delta}$,
$0<\delta<1$. Indeed $t^{-j}e^{-\delta/t}$ is bounded for
$t=1-240^2(2-\operatorname{Tr}U)>0$. Differentiating the
convolution and using concavity under normalized Haar gives
$|X^j w|\le C_{j,\delta}w^{1-\delta}$ for every fixed derivative
word, also under the finite plaquette maps. A product of $q$
log derivatives of first order on that face, multiplied by $w$,
is bounded by $C_q w^{1/2}$ on using $\delta=1/(2q)$ for $q>0$.
After any finite number of further derivatives the quotient rule
gives a finite sum with the same bound, taking smaller $\delta$
for the total number of numerator factors. All derivatives thus
extend by zero, as follows also by integrating along coordinate
lines on the intervals in the positive set. The gap bounds the
other coefficients on a neighborhood of this compact support.
This justifies the coincident products before applying degree
selection.

## 2. Undivided elimination

Expand the defects into ordered gluino slots using (17).
Every noncubic term including the collar and the mass has degree
one. In a monomial with $d$ defect slots let $G$ list these rows
first, then the $l$ ordinary rows. With all equation tags first
the mixed source matrix is
$$
                      M=F C^{-1}G^T .                              \tag{2}
$$
The identity follows by replacing $D_m$ simultaneously in
the Gaussian, equations and subtraction by $D_m+\epsilon 1$,
$\epsilon>0$, holding all other rows fixed. This shifted operator
is invertible by accretivity. Square completion gives the
equation quadratic term canceled above and the mixed exponential
of (2). The equality after multiplication by the full ordinary
source polynomial is polynomial in $\epsilon$, hence holds at
zero also on the kernel. Equivalently use (7) of the Ward calculation
successively. Each equation must use a distinct slot of $G$.

At $k=l+3r$ only $d=3r$ is possible. For these monomials, omitting
their scalar/spin factors, the exact ordered field integral is
$$
             (-1)^{3rk+k(k+1)/2} p_m\det M .                        \tag{3}
$$
Indeed the source coefficient with equations first has sign
$(-1)^{k(k-1)/2}$ by (10) there. Restoring the $2k$ field slots
costs $(-1)^{k(2k-1)}$ and moving the defect slots to the front
costs $(-1)^{3rk}$. A two-equation subtraction deletes two
slots, preserving this last permutation sign. For instance with
one defect and three equations the sign in (3) is negative.
Every cubic still carries its original $-g^2/4$.
The identities retain all singular fields and all collisions.
They imply zero on $p_m=0$ at this degree.

## 3. Two ends of a marked kernel

Write $d(x,y)$ for graph distance and $X_e$ for a unit left
link direction in the adjoint generator norm. In
[marked locality §§1–2](marked_locality.md) at
**0211c833324ee597dafa82a6422de23296102397** take the individual
term with binomial index $n\ge0$ of $D$, excluding the identity.
On the stated complex polydisc its norm is at most
$(1023/1024)^n/2$. Its derivative in a generator direction
has norm at most $3072(1023/1024)^n$ by Cauchy's inequality.
For a transported unit generator use a frame with that generator
as a coordinate, or the same one-direction disc. Every nonzero
differentiated path of length at most $2n+1$ contains $e$,
including on wrapping paths. If $x$ is an endpoint and $y,z$
are the two kernel sites, then $d(x,y)+d(x,z)\le2n+1$.

Hence a valid constant for the absolute sum of coefficients
of an entire tested cubic at $x$, excluding $-g^2(1-m)/4$, is
$$
 C_D=4\cdot3\cdot2\cdot4\cdot12^2\cdot3072
       \sum_{\substack{n\ge0\\{\rm binomial\ series}}}
          (4n+3)^8(1023/1024)^n .                                  \tag{4}
$$
The factors count axes, colors, endpoints, first spin slots and
two spin-color slots at the kernel ends. Each axis and generator
is as in (15)–(17). The charge form and each gamma have norm one.
The same series with $e^{c(2n+1)}$ inserted converges for
$0<2c<\log(1024/1023)$ and controls the sum with weight
$e^{c(d(x,y)+d(x,z))}$. No finite-range approximation of $D$
enters (3).

For each permutation in (3), the on-site $C^{-1}$ identifies
the $k$ equation positions with the slots assigned to them.
These are exact constraints even for coincident sites. There
remain $r+l+h$ unrestricted site sums and the kernel sums in
(4). The total physical factor including the powers of $g$ is
$$
 g^{-r}a^{-r/2+3k/2+5l/2+4h}g^{2r}
                   =g^r a^{4(r+l+h)} .
$$
Exactly $V^{r+l+h}$ cancels the spacing power. Integrating $p_m$
in (3) cancels $Z_m$. This proves (1). If every allowed matching
has total graph length from defects to their assigned equation
sites at least $R$, the weighted series gives a further $e^{-cR}$
with the corresponding constant in (4). No separation is needed
for (1).

## 4. Mixed physical resolutions

At $m=0$ replace any subset of the equation or ordinary insertions
by the actual physical rows on fixed grids with sides $N_i=N/b_i$
as in [the contact identity (1)](physical_gluino_equation_contacts.md)
at **e970cb86a9faf2725905b2fe47d636b41c677827**.
Use $\sqrt{b_i}Q_{b_i}D$ and $Q_{b_i}/\sqrt{b_i}$ with the
original joint noises. Keep the equation contacts also across
grids. Take the tested terminal rows bounded by one in norm,
including their grid test coefficients. No additional fine
factor is applied to these rows. After expanding the block
rows into the fine frame, each site belongs to one cell.
The entry norm at a given site is at most
$$
     b_i^{-3/2}=a^{3/2}N_i^{3/2}\quad\text{or}\quad
     b_i^{-5/2}=a^{5/2}N_i^{5/2}
$$
respectively, because the tree transport has norm one and
coefficient $b_i^{-2}$. The equation entry here is before
multiplication by $D$. Any contraction using ordinary noise
leaves too few partners. Equations (2)–(3) therefore give (1)
with the additional product of $N_i^{3/2}$ and $N_i^{5/2}$
over the respective replaced rows. Fixed finite linear combinations
are bounded by addition. This calculation does not control a
general residual ordinary minor when $k<l+3r$.

[Exact calculation](check_overlap_defect_products_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
