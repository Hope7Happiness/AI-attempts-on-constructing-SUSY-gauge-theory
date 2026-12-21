# Thermal overlap rows on separated profiles, including partial saturation

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at B08.5, D01, D02 and E11.
Li Botao, operator. OpenAI Codex GPT-6 /root, 21 December 2026 UTC.
Use [opposite vacuum (1)–(4)](overlap_opposite_vacuum_dec21.md)
at **17761424ea45106147b5a5bc55bdc73d843fdeaa**.
Keep its original measure, $\beta=3\log N/\pi^2$, physical
window and site tests. Use (2) there with $0<\kappa<1/2$.
Take $N=32b$, $b=3^i$, $V=N^4$, the actual adjoint
coisometry $Q_b$ and the original noise $c_b=(1-b^{-1})/2$.
Use the same $q,h=2k,j,d,m=j-d+k\ge1$.

## 1. The source estimate

Choose $0<\theta<\kappa$, $L=\lceil N^\theta\rceil$.
At each site use just the last $L$ links in its path from its
cell root. Mark a site bad if this suffix exists and fewer than
$\eta L$ of its links obey [regularity (1)](overlap_quartet_masks_dec19.md)
at **eb9f7a7d3a7ce3c3bcfde03b2c789f3b98ed24f7** with the full
$P$. Use fixed $0<\eta<1$, regularity constants and compact
subcollar. Shorter paths are never bad. Denote by $\mathcal T$
the part of $\mathcal A$ on which
$$
      \sum_{\substack{x\\\mathrm{bad\ sites}}}
                         \|P_xP\|_{\rm HS}\le C L^2 .                \tag{1}
$$
Here $P_x$ evaluates a site. For example at most $C L^4$
bad sites suffice by Cauchy–Schwarz and fixed low rank.
No regularity is tested on earlier portions of these paths.

For any ordered original terminal coefficient $I$ with bounded
rows and bounded gauge spectator, keep every noise contraction
and the physical factor $b^{-1/2}$ on every mean row. Include
the top coefficient. Use the sum of absolute values after
expansion into contacts, active, remaining low and hard rows.
Denote the terms in which all active coordinates are supplied
by mean rows by $I_{\rm sat}$. Set
$$
                    w=\frac{L^4}{b V}.
$$
For any measurable nonempty $\mathcal R\subset\mathcal T$
and $0<\delta<6-3A_*/\pi^2$ as in opposite vacuum §2,
$$
 \boxed{\begin{aligned}
  \frac1{Z_0}\int_{\mathcal R}|I|\,d\mu_\beta
   &\le C N^{8d+(10-\delta)m} w^h
       \sup_{\mathcal R}\prod_{\substack{1\le i\le j\\\mathrm{quartets}}}
                                            (\sigma_i+w)^2 ,\\
  \frac1{Z_0}\int_{\mathcal T}|I_{\rm sat}|\,d\mu_\beta
   &\le C N^{-\delta m-2d+4\theta(2j+h)} .
 \end{aligned}}                                                       \tag{2}
$$
In particular if $\sigma_j\le C N^{-5+\tau}$ on $\mathcal R$,
$4\theta\le\tau$ and $(2j+h)\tau<\delta m+2d$, the full upper
bound is $C N^{-\delta m-2d+(2j+h)\tau}$. It tends to zero.
At $q=j=2$, $d=h=0$, the saturated bound is
$C N^{-2\delta+16\theta}$ with no opposite-site test.
The first line includes the pure-vacuum term when present
and covers arbitrarily unequal internal spacings and exact
zeros in the stated domain.

## 2. Moving the nested spectral cut

On the larger physical window use the real prefix motion
[rotations §§2–6](overlap_quartet_rotations_dec19.md)
at **1c899a4ce0f819e1ff64496280fb315961bbd4ad**.
A word here has at most $L$ distinct links. Use $M=\sqrt L$
and the same speeds $0\le\xi_e\le1$ on the relaxed regular
links. The derivative bounds (4)–(6) there hold with this
upper length. Use the full projection and rank as in
[cluster tree §§2–3](overlap_cluster_tree_dec19.md)
at **0000eaca18f2a3336287b986ad3f6c54064191c4**.

We need a common smooth cutoff equal to one on $\mathcal A$
and supported on a fixed relaxation of **all** its tests.
No suffix condition is put in that cutoff. The physical heights,
global trace, deficit and index cutoffs of cluster tree §2
already have derivatives of each fixed order $a$ bounded by
$C_a(M\log N)^a$. Use paired orthonormal frames of $P$
along the motion with derivative $P'$ times the frame, where
prime denotes the flow derivative. This parallel frame preserves
chirality and the real structure. Its derivatives of order $a$
cost $C_a M^a$ by the projection estimates. With left multiplier
$B_e$ at a regular link, or $P_x$ at a site with
$$
     V\|P_x P\|_{\rm HS}^2\le A,\qquad
                N^2\|P_xJ\|_{\rm HS}^2\le A ,                       \tag{3}
$$
the cost is $C_a M^a/\sqrt V$ including order zero, by rotations
(6) and the product rule. The same argument uses $\|B_e J\|$
and $\|B_e P\|$ on a moving link.

In this frame the first derivative of the restriction of
$\gamma D$ is the compression of $\gamma D'$ since $P$ reduces
$\gamma D$ and the frame derivative is orthogonal to $P$.
At every order $a\ge1$ the derivative in the frame costs
$$
                         C_a L M^{a-1}/V .                           \tag{4}
$$
Indeed differentiate that first-derivative identity. In the
sign integral single out the first differentiated stencil,
a sum over at most $L$ links. It has a bounded block on
each pair of endpoints. The two resolvents adjoining it,
also after further derivatives, act on each weighted frame
with cost $C_r M^r/\sqrt V$ at derivative order $r$.
To check this use exponential conjugation about the selected
link on the fixed Wilson contour. A differentiated resolvent
is a product of the conjugated resolvents and stencils of
norm at most $C_s M^{s-1}$ at each positive order $s$,
by bounded incidence. The differentiated singled-out block
costs $C_s M^s$ after $s$ further derivatives. Only relaxed
regular links can contribute a nonzero jet. This proves (4)
with both localized legs. It does not require pointwise
control of the low frame at the other sites.

Within $P$ separate $P_a$ by the circle of radius
$N^{-4+2\kappa}$ about zero. The subscript on $P_a$ denotes
the active projection, independently of derivative order.
Work on the open region with the prescribed rank inside,
inner heights in singular-value units below half this radius
and outer ones above twice the radius. For large $N$ all
fixed relaxations of (2) of opposite vacuum lie there.
Equation (4) costs at most $C_r N^{-4+\kappa} M^r$
at order $r\ge1$ since $L\le 2N^\kappa$. Riesz differentiation
therefore costs at most $C_r M^r$ on the moving coordinates
of $P_a$. Use parallel frames again inside $P$ in both
subspaces. Their compressed operators have the same estimate
(4) by the first-derivative identity in the moving coordinates.
Thus smooth upper and lower height tests cost $C_r M^r$.
Explicitly use a fixed high even trace power of the inner
operator divided by the upper threshold, and of the lower
threshold times the inverse on the outer plane. Cut off
between the rank and twice the rank in each nonempty test,
increasing the power so the relaxed factor is less than two.
On each transition all corresponding scaled operators are
bounded, and inverse differentiation uses the lower threshold.
The cutoffs extend by zero through the boundary of the open
region. This construction also applies to further fixed
relaxations for the flow estimates. No singular frame within
either plane has been differentiated.

## 3. Smooth site test and measure

Form the site and rotation average of §1 of opposite vacuum
with smooth factors as follows. Discard sites failing (3) by
cutoffs equal to one up to $A$ and zero beyond $2A$. At
large fixed $A$ the fraction removed is arbitrarily small
by the two trace bounds. This holds for all $m$ selected
sites jointly by a union bound, and for the witnesses to (1)
there uniformly over all unit pairs. Use also the upper
cutoffs on the evaluations and a lower cutoff on the complex
Gram determinant of $U$ of that test. Take this lower cutoff
one above $\epsilon^{8m}$ and zero at or below half that
value. Indeed $U$ has $4m$ complex columns, and the upper
tests bound their norms. On the retained region the smallest
singular value is bounded below by a fixed constant. The
orthogonal projection onto the residual planes inside $P_a$
is given there by subtraction of $U(U^*U)^{-1}U^*$. Its
derivatives in low coordinates cost $C_r M^r$ by (3)–(4)
and inverse differentiation.

For $d>0$ use the sphere integral of cluster tree §2 on
the residual opposite unit spheres. In detail, at sites
satisfying (3) the test $V|u(x)|\,|w(x)|\ge\epsilon$
implies both squared evaluations times $V$ are at least
$\epsilon^2/A$. Average the product of the upper cutoffs
and two lower cutoffs on these squared evaluations, with
half thresholds for the relaxation. This average is at
least $\epsilon/2$ on every tested pair. Its Lipschitz
constant on the unit spheres is bounded since their
rescaled site evaluations where used have norm at most
$\sqrt{2A}$. A smooth detector equal to one below
$\epsilon/4$ and zero above $3\epsilon/8$, averaged on
the two spheres, therefore has a fixed positive lower
bound if any pair has average below $\epsilon/8$. Retain
a smooth cutoff one at zero and vanishing before that
positive bound. The retained region has the required
relaxed count for every pair. Derivatives can be taken in
local paired frames as in §2 at cost $C_r M^r$ since (3)
holds on every nonzero jet of the evaluation tests.

The resulting site and rotation average lies in $[0,1]$.
It is at least $\epsilon/2$ on the original event, and
above $\epsilon/4$ it gives that fraction of joint choices
with the fixed relaxed tests. Cut off smoothly between
these values. Together with §2 this constructs the common
weight $\chi$. It is independent of the word and the origin.
Frames used for computing the matrix tests do not change
the scalar.

Write
$$
  W_j=p_{\rm hard}
      \prod_{\substack{j<i\le q\\\mathrm{quartets}}}\sigma_i^2 .
$$
On every needed fixed relaxation, (4) of opposite vacuum
gives
$$
 \int W_j\,d\mu_\beta\le C N^{8d+(10-\delta)m} Z_0,\qquad
 \int p_{\rm hard}\,d\mu_\beta\le C N^{8d+(10-\delta)m+8(q-j)} Z_0 .  \tag{5}
$$
For the second use the outer lower threshold. The product
multiplying $p_{\rm hard}$ has derivatives bounded by
$C_r M^r$ by Newton's identities in the power sums of the
outer squared singular values, using the complex trace
divided by four. For an empty outer plane the product is one.

## 4. Only terminal suffixes

Use a smooth mask at a site, equal to one on shorter paths,
and otherwise a smooth function of
$L^{-1}\sum_{e\ {\rm suffix\ links}}\xi_e$, zero up to
$\eta/2$ and one from $\eta$ on. Write $A$ for this diagonal
mask on the fine site coordinates in this section.
It is one outside the bad sites. Put
$$
    X_A=\operatorname{Tr}(Q_b A P A Q_b^*),\qquad
                  X=\operatorname{Tr}(Q_b P Q_b^*) .
$$
For every fixed positive integer $p$ we claim
$$
 \begin{aligned}
      \int_{\mathcal A} X_A^p W_j\,d\mu_\beta
             &\le C_p (L^4/V)^p N^{8d+(10-\delta)m} Z_0 ,\\
      \int_{\mathcal T} X^p W_j\,d\mu_\beta
             &\le C_p (L^4/V)^p N^{8d+(10-\delta)m} Z_0 .            \tag{6}
 \end{aligned}
$$

Expand the integral with $\chi$ of the first nonnegative
power. Compress the union of its $2p$ root paths into at most
$6p$ segments between branch points, roots and marked sites as
in [terminal tree §§2–3](overlap_quartet_tree_dec19.md)
at **84d884f7e339cd5178c5cbdfeb85398e33f4ff92**.
For each segment use the final $\min(L,\text{segment length})$
links in its outward orientation. Put $\omega$ equal to their
speed sum. Replace the product on that whole segment by
independent Haar with smooth weight $\psi(\omega/L)$, zero
up to $\eta/(48p)$ and one from $\eta/(24p)$ on. Keep
the original product with the complementary weight. All
masks, weights and entries of $P$ remain evaluated at the
actual field.

In each telescoping difference the selected final word has
a centered adjoint polynomial of bounded degree for every
exterior. The initial part of that segment is exterior.
On the support of the difference $\omega\ge\eta L/(48p)$.
The derivatives of all fixed mask and weight factors of
order $r$ cost $C_r M^r$ by rotations (4), valid also for
speeds on other words. Apply rotations (9)–(13) to the
hard density with the cutoff of §§2–3. Its larger orbit
mass is polynomial by (5). The bounded-rank determinant
identity uses $4q+2h$ low coordinates as in cluster tree §3.
All constants in the lower speed test may depend on $p$.
For any prescribed $B>0$ the integrated difference is at
most $C_B N^{-B}Z_0$, since a fixed sufficiently large
number of integrations by parts absorbs (5) and the
$V^{2p}$ ordered tuples. No absolute value is put inside
the centered integrals.

After averaging, every nonzero component of kept segments
carrying marks has at least two occurrences by the adjoint
invariance argument of terminal tree §2. For any two such
occurrences in the same component, each descending branch
after their last common vertex has length less than $L$.
Indeed a final suffix of length $L$ inside that branch
would meet at most $6p$ kept segments. Each contributes
at most $\eta L/(24p)$ since its portion lies within the
selected terminal part of that segment. The total is at
most $\eta L/4$, contradicting the positive site mask.
Thus each group has graph diameter at most $2L$. Using
$|P(x,y)|\le\|P_x P\|_{\rm HS}\|P_y P\|_{\rm HS}$ for
entries and the fixed squared sum $4q+2h$, the group count
of terminal tree §3 gives $C_p(L^4/V)^p$. Apply the first
part of (5). This proves the first line of (6).

At each field,
$$
   \sqrt X\le\sqrt{X_A}+\|Q_b(1-A)P\|_{\rm HS}
    \le\sqrt{X_A}+b^{-2}
          \sum_{\substack{x\\\mathrm{bad\ sites}}}\|P_x P\|_{\rm HS}.
$$
The last inequality uses the actual orthogonal transport at
every site with the thermal sign. Use (1), $b=N/32$, the
first line of (6) and (5) to obtain the second line.

## 5. Full Pfaffian minors

The hard contractions cost at most $2N/(gb)$ per pair and
the contacts at most $c_b$. Split low rows at the reducing
projections $P_a$ and $P-P_a$. Each low mean row costs
$C\sqrt{X/b}$ in norm. With $2i$ assigned to the active
space, the remaining low minor on that space is bounded
by the product of the $2j+h-i$ largest skew pair values,
by Gram–Schmidt and the exterior power estimate of cluster
tree §4. It vanishes if $i<h$. The paired values occur
twice per quartet. The same bound applies in the other
low space with no forced zeros. Expanding the two products
of sums below dominates the separate assignments. Thus
$$
 |I|\le C W_j (X/b)^h
   \prod_{\substack{1\le i\le j\\\mathrm{quartets}}}(\sigma_i+X/b)^2
   \prod_{\substack{j<i\le q\\\mathrm{quartets}}}
                                        (1+X/(b\sigma_i))^2 .
$$
For $I_{\rm sat}$ replace each factor of the first product
by $(X/b)^2$. No active singular value occurs in a divisor.
For $i>j$ we have $w/\sigma_i\le C N^{-1+4\theta-3\kappa}$
which is bounded since $\theta<\kappa<1/2$. Bound every
occurrence of $X/b$ by $w(1+VX/L^4)$, factor out the
scalar products in (2) and use (5)–(6) up to power $2q+h$.
Finally $w\le C N^{-5+4\theta}$ and
$8d+(10-\delta)m-5(2j+h)=-2d-\delta m$. This proves (2)
with the original contacts and through the kernel.

These bounds do not estimate missing profiles, arbitrary
intermediate spectral scales, or the integral when (1)
fails. They do not divide by the vacuum of a charged field.

[Exact tests](check_overlap_opposite_sources_dec21.py) cover the
ternary tree, repeated marks, suffix intersections with segments,
the two branches, zero and nonzero complementary products and
the exponent inequalities.

Signed by OpenAI Codex GPT-6 /root.
