# The double equation contact on arbitrary separated microscopic bilinears

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **89b46fa02ab72db7e5e37073e7f3826b58d9d69f**.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic gauge links, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturations and one original signed vacuum division. Use the
almost-every-coupling and zero-energy selections of the increasing
schedule. Take the cutoff limit at fixed selected period before the
period limit. Assume the hypotheses of the cited adjoint results,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7, pp. 954–955.

* [Insertions (1)–(4)](overlap_hybrid_insertions_dec28.md)
  **974301ecf432123d82985cc23e99df681997397c**.
* [Paths (1)–(4)](overlap_hybrid_paths_dec28.md)
  **f65cf7258c36c1ef206d1dbb78c54af98e179773**.
* [Response (1)–(2)](overlap_hybrid_response_dec28.md)
  **8b57df41d9ed14de031c64e4fe8f7bdcdfc5e62b**.
* [Even §§1–4](overlap_hybrid_even_dec28.md)
  **41c05932a0cf7503a6a5499716e6e90a68e082d1**.
* [Triples §§1–5](overlap_hybrid_triples_dec28.md)
  **3a3c9abc70c7fe396764cedc84e07621e01185c5**.
* [Limit (1)–(3)](overlap_hybrid_limit_dec28.md)
  **a4cebaacb6687b71e8fd285aad995f0b4b28ef44**.
* [Bilinear (1)–(12)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.
* [Raw §§1–2](overlap_breaking_multiple_contacts_dec28.md)
  **0fc03bbe0142dbaa54a6c0993bfe3b3cc686099c**.
* [Count §§2–4](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Projection §§1–6](overlap_cubic_projection_dec28.md)
  **4c37fdd332e5340d13ac04b75fa64ee323406e7e**.
* [Rays §§1–3](overlap_breaking_rays_contacts_dec28.md)
  **f49dbe7b9e69e638c3c9f44890d7ba02c853df76**.
* [Table §§1–4](overlap_joint_schedule_table_dec26.md)
  **e740066ac9bbe1c41b68ec70286c9397fefc5486**.
* [Schedule §§1–5](overlap_joint_schedule_limits_dec26.md)
  **61cffc261002b5877ff8a6035100c614e8fbff8b**.
* [Volume §§1–4](overlap_joint_schedule_volume_dec26.md)
  **48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2**.
* [Products (1) and §5](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.
* [Cycles (1)](overlap_unmasked_cycles_dec28.md)
  **edf73b27a42be4fba8eabeb44ab9922c2c657a81**.

## 1. The extra scalar polynomial

Use the full separated experiment of Limit §1
and include any fixed additional list of the
microscopic bilinears in Insertions §1 with
the stated margins to **physical** positions.
Keep their bounded physical reference vectors,
calling their commuting square-zero labels $u_i$,
their profiles $f_i$, and their choices active
or passive. The direct shifts now include
**all** the elementary labels in Raw (2) in
an active bilinear. A passive one still has
only the two centered letters in that formula.
The additional rows are born at $N$. The
fine shifts of every original physical row
are unchanged.

Use the comparison of Table in the following
form. Write $v_{\alpha,x}$ for an elementary
column evaluated at the site $x$, in its
original units **before** the half power.
For a transported column split into its
deterministic coefficients and actual transports,
using each path and its endpoint. For a local
one keep its local color column. Given a spin
matrix $K$, write
$$
        [v_{\alpha,x}^T K v_{\beta,x}]_{\rm tab}(H)
$$
for the scalar after the Table §1 color
contraction on the common Haar configuration
$H$. It includes the spin transitions, and for
a pair of local columns uses $G_{\alpha\beta}$
on their color choices. It is zero for a mixed
local and transported pair. Use the two
equation coefficients in these units on both
sides, without an ordinary birth. Set
$$
 \begin{split}
   \Gamma_i&=(C^{-1})^T B_N(v_i) C^{-1},\\
   U_N(H)&=\tfrac12
       \sum_{\substack{i\ \mathrm{active}\\\alpha,\beta\ \mathrm{equations}}}
       u_i\,\xi_\alpha\xi_\beta
       \sum_x f_i(ax)
         [v_{\alpha,x}^T\Gamma_i v_{\beta,x}]_{\rm tab}(H).
 \end{split}                                                       \tag{1}
$$
Here $v_i$ is the physical reference vector of
the bilinear, distinct from the elementary
columns. The ordered sum and factor $1/2$
give one full skew coefficient. There is
**no** extra factor $a$ since the factor $a$
of the bilinear cancels the two $a^{-1/2}$.
For example on a pair of fixed nested trees
in the coordinates of Bilinear this is exactly
Bilinear (2) including its sign, with $a^4$
coming from the two site entries. Formula (1)
is a contact at a physical position. It adds
no pure equation square to the elementary law.

Let $\mathcal L_N'$ be $\mathcal L_N$ of Limit
with any of these extra rows, active or passive,
inserted **unshifted** at their own labels.
An additional label used outside $\mathcal L_N'$
does not occur inside it. Use $\bar E_<,E_\ge,H$
and $S(H)$ from Triples with $B_{\rm tab}$ the
discrete local mixed form of Limit §1. If $Y'$
is the enlarged experiment, then for each fixed
coefficient $I$,
$$
 \boxed{\displaystyle
  \left\|\left[e^{-P}Y'-
    \bar E_< W_*\left(E_\ge e^{B_{\rm tab}+S(H)+U_N(H)}\,dH\right)
             \otimes\mathcal L_N'\right]_I\right\|_{\rm TV}
                       \le C_{I,t,d}y^{-1/60}.}                    \tag{2}
$$
Use one common external label algebra as in
Limit, with its disjoint-label product and
signed order. The actual $P$ or its local
Taylor choice there applies without modification.
In particular **all** active mass bilinears may
instead be taken passive in (2), with an additional
error at most $C_{I,t,d} y^{-1}$ on the comparison
side. At a fixed selected period the extra vector
in (1) can be any bounded vector, independently
at every occurrence.

## 2. Counting the further terminals

Use Paths §2 with Insertions §2 on the
complement. This expansion includes a category
in which both slots of an additional active
position are taken by paths. Keep these two
paths as one scalar pair, with their common
summation site. The site coefficient for two
equations costs $C a^4$ by the prescribed
envelopes and Bilinear (10). Each ordinary
direct hit supplies one further power of $a$.
The two transports carry precisely the spin
matrix of (1) and the actual two-path color
contraction before projection. Any site
restriction of fraction $z$ in these sums
costs $Cz$ with the other positions fixed.
These estimates apply also to the comparison
connectors, since their norms and lengths
in the run count are bounded as for a scalar
in Projection §3. In particular the paired
occurrences can be fixed before estimating
any unpaired directions.

If just one path hits this physical occurrence,
charge $M^{-1}$ at its fixed terminal instead
of the $M^{1/2}$ physical cost in Paths §4,
where $M=a_0/a$. The other letter is prescribed
or directly shifted by a local label. The
latter costs at least $M^{-3/2}$ and stays
on the site, with the same local window as
in Paths §3. In either case the endpoint
test of Paths applies: there is an exposed
adjoint at that site on this path, irrespective
of the presence of a local singlet contraction.
The windows at this terminal are of bounded
radius, and the rotations at interior points
do not touch the local stencil except at
that terminal neighborhood. No free endpoint
from the bilinear has been introduced.

For precision, in a distance component with
such a single path hit, there is no other
physical occurrence by the support margins.
One direct equation is the worst possible
terminal among the further paths. All others
have price at least $5/2$ in powers of $a$
by Paths (2). For a leaf or a macroscopic cycle
vertex, Cycles (1) costs $1/4$. A smaller
cycle of size $k\ge2$ containing the direct
equation thus leaves at least
$$
        3/2+5(k-1)/2-4-(k-1)/4
                              =(9k-19)/4\ge -1/4 .
$$
The smaller cycles containing no direct
equation each leave at least $3/4$. Adding
the bilinear price one therefore leaves
at least $3/4$ in this component even
without any gain on the remaining letter.
For a nearby **unhit** bilinear the parity
estimate of Insertions requires no $b/2$
cost. Using the old upper bound of one half
in the nondistinguished case of Paths §4
is harmless there. The only use of the odd
length of a path-hit physical group in that
case was on a possible deficit involving a
direct equation. Such a deficit has just
been excluded on the added rows.

All other components now have the identical
estimates of Paths §§3–4. Selected odd groups
there remain separated from every unconsumed
physical occurrence. In applying the terminal
tests include the new scalar pairs among the
prescribed products, whose finitely many turns
and exposed ends meet exactly the original
budgets of Paths. Summing first over the
further terminals with the scalar positions
fixed, then over the latter, gives (3) of
Paths. This discards every extra occurrence
with just one path hit, including a mixed
two-equation hit with one local direction.

## 3. Projection and the measured limit

In the remaining assignments invoke Response
with Insertions. Every new position is now an
untouched physical row, a scalar two-path pair,
or the actual vacuum coefficient of Insertions
(1). Any term involving an ordinary direction
inside a two-path hit can be discarded with
a full extra power of $a$ before small losses.
These conclusions hold with the entire probe
factor for the letters left on cubics, as in
Paths §5. The restricted root estimate there
continues to hold with the additional scalar
restrictions of §2. The local numbers are
bounded uniformly. By Table §4 they can be
replaced by their local part of (1) at a cost
$C y^{-1/60}$ **after** gaining bounded
marginals below. Indeed their only local
mean is of the same color product on one site,
tested on the prescribed spin weights with
one additional bounded factor $f_i B_N(v_i)$.

For the path projection all added untouched
rows satisfy Even §2. The only extra input
to the scalar calculation of Projection §3
is the pair from §2. For it use that proof
with the first path regarded as the equation
side and the second as the ordinary side
of a scalar pair, **only for the two color
maps**. The spin contraction is fixed before
doing so. The product of the site powers is
unchanged, and there is neither an ordinary
fine half form nor a birth on this pair.
Thus every geometric exclusion in Triples
§§3–4 has its same conditional fraction
bound. This includes a neighborhood in
the scalar site of a prescribed path or
an exposed end, by the $Cz$ estimate in §2.
At zero path length the same site rotation
test applies. At an allowed stretch, the
ordered common Haar substitution or the
single adjoint integral gives the Table
entry with precisely its original connector.
At equal ray anchors the two identical
paths cancel exactly, as in Rays §3. The
restoration of smaller nested connectors
in Triples §4 uses only the exposed ends,
their counts and the scalar site bound,
and hence applies to this pair too. This
verifies the entire change of scalar factor,
including products in which some of the
other pairs were already changed, without
splitting the common Haar integral.

We have obtained Triples (1) with all
additional unshifted physical rows, and
the new scalar choices just proved.
The prescribed site envelopes give
uniform bounds on the new paired entries.
By Products §5 the ordinary physical
marginals remain bounded on each fixed
basis, since all surviving positions are
separated. Now make the simplifications
of Limit §1, including the indicated
local replacements above. All new scalar
monomials are even and use distinct labels
at any nonzero product. Their exponential
therefore supplies the unordered assignments
once, with the full source permutation as
in Triples §5. This proves (2). For the mass
assertion, (1) itself has the extra $y^{-1}$
on a mass entry by Bilinear (10), uniformly
on $H$, so telescope the finite exponential.

Under the convergence hypotheses of Limit §2
and with converging reference vectors, (2)
has the corresponding variation limit.
Use Limit (3) and the **same** rule (1) in
the limiting measured experiment, with the
spin matrix evaluated by Bilinear (10).
Only axial coefficients can contribute to
that rule. Indeed the site sums are those
of Schedule §3, with two spin indices fixed
before taking sums and one additional smooth
factor at the summation site. On fixed
intersections use the same Riemann integrals.
For shrinking widths the same finer averages
and boundary estimates apply, since the
multiplier is bounded Lipschitz and does
not change the comparison paths. The fixed
graph argument works on all these factors
at once. Use Volume §§1–4 for the subsequent
period limit on its prescribed local reads
with limiting reference vectors. For two
fixed tree equations and one axial position
this specializes to Bilinear (11)–(12).
A smooth joint profile can be treated by the
last tensor expansion of Limit §2, taking
diagonal restrictions for both hits at
their true common site.

In particular the added contact is tied to
the choice of active microscopic insertion.
A physical bilinear implemented by a delayed
unshifted action does not thereby acquire (1).
No general coincidence prescription or change
of score is claimed by this estimate.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
