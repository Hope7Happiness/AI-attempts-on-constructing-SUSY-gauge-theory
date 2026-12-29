# The axial part of a single local equation response vanishes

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

* [Paths §1](overlap_hybrid_paths_dec28.md)
  **f65cf7258c36c1ef206d1dbb78c54af98e179773**.
* [Amplitudes §§1–4](overlap_hybrid_amplitudes_dec28.md)
  **78e74ec49f99385db825301a6f38ec4541dc3b61**.
* [Triples (1)–(2)](overlap_hybrid_triples_dec28.md)
  **3a3c9abc70c7fe396764cedc84e07621e01185c5**.
* [Six (1)–(4)](overlap_local_equation_six_dec28.md)
  **6935fe8d0bd0b785795ed6de11901e2427cea8b2**.
* [Bilinear (1), (9)–(12)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.
* [Matching §§1–3](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Modulus (1)–(3)](overlap_absolute_modulus_dec27.md)
  **64b90e0074fa9b9a9a95203aedb9696c237441f2**.
* [Columns §§2–3, (8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Parity (1)–(2) and §4](overlap_coincident_marks_parity_dec26.md)
  **031cd21201bac627da50c66b3fc2b1c3a1cf8966**.
* [Marks §§2–3](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Local §2](overlap_joint_schedule_local_dec26.md)
  **b2fa9955f2a05b98345fa2e6112b989148dfae21**.
* [Borel §1](overlap_spectrum_local_dec25.md)
  **af006d4f00404d74786b2e850dc0c08e95e4c1a1**.
* [Startup §§1–4](overlap_breaking_multiple_start_dec28.md)
  **331309faac151c79ba11f209c61ef911813e6c78**.
* [Step §§1–2](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Breaking (1), Lemma 1](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Super (9)–(9a)](overlap_supercurrent_separated_dec25.md)
  **c7243f773b7215c5e43a3654569860108ad099b8**.
* [Rows §§1–2](overlap_complete_breaking_dec26.md)
  **5a929d45142dc5b2042a37236fb186f63c0bc7cb**.
* [Products (1) and §5](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.

## 1. What the neutral part costs

Use the unmasked physical rows in Paths §1, with the original
$Z_N$ and no new growing row multipliers. Use all sixteen local
equation choices with smooth profiles, and all charges allowed
there. Work on the common selection in Bilinear (10), at
sufficiently large fixed selected period $d$. At a single local
equation hit on a physical row let $\mathsf w$ be the six
raw readings of Six (3), with the zero choice for an individual
clover current. Keep its actual vacuum subtraction. Write $v$
for the vector in physical bilinear coordinates given by
Amplitudes (5), with the change to field order. Denote its
two mass entries by $v^{\rm m}$ and its four axial entries
by $v^{\rm a}$. Use $a=a_N$, $y=x_N$, $M=m_N=a_0/a$,
$m_s=a_0/a_s$, $H_s=M/m_s$ and $L_s=m_s/m_{s-1}$.

For every $\epsilon>0$,
$$
 \boxed{\displaystyle
       |\mathsf w|\le C_\epsilon y^{-1/2+\epsilon},\qquad
       |v^{\rm a}|\le C_{\epsilon,d}y^{-1/2+\epsilon},\qquad
       |v^{\rm m}|\le C_{\epsilon,d}y^{1/2+\epsilon}.}             \tag{1}
$$
Thus even with a chosen spatial frame there is **no limiting
single axial response** in these units. In particular all
the terms carrying only neutral single responses in
Triples (1) and at least one such response tend to zero
on the stated measured space. We make no such inference
for a product of the decaying factor and unbounded mass
vectors. We will need a separate calculation for them.
The claim concerns the localized two-letter response,
after the scalar subtraction. It does not discard a scalar
equation contact.

We give the argument since charge alone does not exclude
an axial reading from a neutral gauge mark.

## 2. Separation of a purely gauge input

Use the array norms and constant-test projection
$\mathcal P$ of Six §§2–3 at weight three. Write $G^0$
for the **regular** part of an increment having no exterior
slots, $G^*$ for everything else. Count the entire forced
part in $G^*$, even entries of degree zero. These are
component projections after separating the numerical
exponent, with their actual supports and indicators.
A regular entry with no slots has $\mathcal P G^0=0$.
Indeed the only constant reading at this weight has two
spinors. No gauge jet of that weight occurs. Both
components preserve equivariance and respect the signed
positions. If $G$ has zero reading, so does each part.
In particular one may use the zero-reading estimate of
Six on $G^*$ without subtracting a large gauge contribution.

Let $\mathcal T_s$ include the sum over all children.
For a regular input with no slots the estimate needed
at a sufficiently late step is
$$
    \big\|(\mathcal T_s G^0)^*\big\|
                        \le p_s x_{s+1}^{-1/2}\,\|G^0\|,            \tag{2}
$$
where $p_s$ is a scale polynomial of Step (4), including
fixed endpoint factors. This is a one-step estimate.
Here is its extraction from the one-occurrence expansion.

1. In both connected sums root at the marked entry as
   in Marks §3. With no additional interaction, no
   supplying flag or correction, the principal term
   integrates the marked function in the gauge arguments.
   On the ordered raw and projected lists it has no sender,
   receiver or open end. The principal linear substitution
   acts on the empty word as the identity. Thus the regular
   output of this term has zero slots, also for a long
   input. Scalar extraction in Marks (2) leaves its
   regular difference with zero slots. The ordered
   expansion is relative to the actual unmarked ket.
   A product with a separate unmarked exterior term
   does not occur in this connected increment. In
   particular the common unmarked graph is not multiplied
   back into $G^0$ before taking $\mathcal P$.
2. Any term with an additional activity uses the
   distinguished estimate of Marks (1), in the form
   of Step §2 and Columns §2. The ordinary unmarked
   hit is bounded by $p_s x_{s+1}^{-1/2}$. Enlarge its
   radius to leave both geometric ratios at most $1/2$
   and pay the inverse enlargement on one such hit.
   This includes an occupied graph in the same local
   moment: its flat part has zero graph on completing the
   displacement sums, its positive weak part costs at
   most $p_s x_{s+1}^{-1/2}$ by Parity §4, and the
   clipped residue of the flat sums is a tail. The
   wave disk and the actual inherited $E,K$ of Step (5)
   obey the same or stronger bound. Pure unmarked
   subtractions cancel in the marked increment. This
   estimate does not require a Taylor expansion of the
   marked gauge function into weak polynomials.
3. A seed, a change of a protector or a tail uses its
   assigned set with the reserved gain, including the
   negative term of Marks (2) on a failed flag. Here
   it is important that the incoming $G^0$ is regular.
   There is no old unpriced forced input in (2).
   The actual exceptional estimates of Step §2 and
   the signed restoration in Marks §3 make this cost
   at most the same right side. Moving the anchor,
   the fixed derivative and moment losses of Local
   §2, a final read reserve and the $L_{s+1}^4$
   children cost scale polynomials. No full interval
   of such constants is multiplied.

These are estimates in the original marked norm before
evaluation, allowing the two arguments of Six on their
assigned support. The derivation only uses the principal
empty-slot property and the nonprincipal part of the
linear bound, prior to any improvement in $L_{s+1}$.
In particular a restriction to short gauge polynomials
in Parity (2) would not by itself give (2) here.

## 3. The held first step

Write $g_0^2=4/\beta_{\rm bare}$. Below, a cost
$y^{o(1)}$ means for each $\eta>0$ at most $C_\eta y^\eta$.
All first-step endpoint weights, ratios and fixed products
of scale polynomials have this cost by Step (1), (3)–(4).
For the actual shifts the two estimates in Modulus (3)
give
$$
 \frac{\sqrt a Z_N}{h_N t_N}\le C\sqrt y,\qquad
 \frac{\sqrt a Z_N g_0^2}{h_N t_N}\le C y^{-1/2}.                 \tag{3}
$$
These are the factors **after** dividing the insertion
by $a$, since the local equation shift supplies $a^{3/2}$
before its stencil. The bounded index conversion and
spin matrices are harmless.

Use the splitting by all the good stencils of Marks §2,
including at the displaced slot. On each such stencil
the curvature and a fixed based face difference have
size $C_{J_N} t_N$, $t_N=S_N/\sqrt y$,
including the needed normalized derivatives on the
smooth factors. Thus each $h_{i,v}$ as a **value**
costs at most $y^{o(1)}$. The six $F/g_0$ and scaled
spatial face use this small face bound, and the polar
and orthonormal frame choices are bounded even at rank
loss. On the latter choices use the full stencil for
the good test regardless of the branch. Use the
first-step held density of Borel §1 as in Local §2.
In particular hold the actual non-tree links, use the
hard protectors also in the disconnected subtractions,
and return with the Jacobian before bounding the
density score. Its moments through order twelve
and all additional support movements have only
scale-polynomial costs with the spare covers.
There is no derivative of $h_{i,v}$.

Examine the complete raw list of Rows §1, Super (9)–(9a)
and Breaking, Lemma 1.

* A direct shift on a linear term leaves only gauge
  variables. In the kinetic term there is $F$ times
  the bounded grouped $D$ or $K$ kernel. The central
  product, Bianchi, current divergence and force terms
  likewise have a face difference or a derivative of
  the action with its indicated $g_0^2$. For the
  Wilson force that factor cancels the inverse
  bare coupling and the remaining projected plaquette
  is $O(t_N)$ on the good set. For the collar use
  the smooth expansion of Rows (4) there. These
  bounds with normalized link derivatives are the
  regular estimates of Breaking, Lemma 1. The two
  one-letter terms from varying $D$ carry $g_0^2$
  already. Thus (3) gives $y^{o(1)}$ for the entire
  regular gauge input. In a retained chain, a derivative
  position is fixed before summing its two ends, as
  in Startup §3. This also covers the trace.
* A shift on the cubic retains two slots and already
  has the second price of (3), independently of which
  slot is filled. Its regular first-push cost is
  $y^{-1/2+o(1)}$, including the two slot weights.
  All support, derivative and displacement sums here
  are the fixed-order ones of Amplitudes §2. Their
  factors before the physical powers cost $y^{o(1)}$
  by the same Step bounds. In particular use the
  summable grouped chains, without expanding each
  block into ungrouped paths.
* Off these good tests it suffices to use fixed powers
  of $1+y$, times the chain majorants and the original
  seed gain. Take the logarithmic force with its collar
  as in Startup (2)–(4). Assign a flag to any failed
  read by the fixed ordering there. The loss per
  distinct failed site is absorbed by a fixed fraction
  of the first gain. One occurrence imposes only
  bounded multiplicity on the actual failed reads.
  The resulting bad cost is smaller than any fixed
  inverse power of $y$ by Step. This is an estimate
  on the integrated mark, without changing the
  physical coefficient on any rank set.

The regular no-slot term on the first push also has
the improvement (2) for its $*$ component with the
indicated held costs. In fact the principal integral
on the held links still has no slots. When a further
unmarked interaction is used, include the marked
links in the joint moment **before** differentiating,
as in Borel §1, items 2–5. The one additional density
score polynomial is absorbed in the distinguished
bound of Marks (1). It leaves the same first extra
hit factor $p_{N-1} y^{-1/2}$. For a failed read use
the preceding third item. These estimates cost only
one step of fixed powers, including $L_N^4$. Thus
for the first projection and subtraction of Six (3),
$$
     \|Q_{N-1}\|\le y^{o(1)},\qquad
     \|Q_{N-1}^*\|+|z_{N-1}|\le y^{-1/2+o(1)}.                    \tag{4}
$$
Indeed $\mathcal P$ ignores the regular slotless part,
and the reading and column norms at the endpoint have
cost $y^{o(1)}$. The numerical value extracted on
the first step is not given the second bound.

## 4. The recent interval and the rest

Use the unscaled recursion $Q_s,z_s$ of Six (3).
On the whole interval its zero-reading bound gives
$\|Q_i\|+|z_i|\le C_\eta y^{o(1)}H_i^\eta$ for each
$\eta>0$ by (4) and Breaking (1), as in Amplitudes
(3). Take first the levels $H_i\le y^2$. Each has
$x_i=y-O(\log y)$. There are $O(1+\log y)$ such
levels. By §2, on a subsequent step in this interval,
$$
 \|Q_s^*\|+|z_s|
       \le C_{J_{s+1}}\|Q_{s+1}^*\|
          +p_s x_{s+1}^{-1/2}\|Q_{s+1}\|.                        \tag{5}
$$
For the first term use zero reading on $Q_{s+1}^*$
**before** projection after the transfer. The full child
sum cancels the $L^{-4}$ of Six §3. The reading and
column subtraction cost the same pre-ratio constants
as for the full zero-reading estimate. For the other
term include those constants in $p_s$.
Uniformly over the interval $\|Q_i\|\le y^{o(1)}$,
and the product of the ordinary pre-ratio constants
on any subinterval is also $y^{o(1)}$, since
$H_i^\eta\le y^{2\eta}$ and $\eta$ is arbitrary.
Iterating (5) with a single distinguished second
term, or the initial cost (4), gives
$$
                      |z_i|\le y^{-1/2+o(1)}
                         \quad(H_i\le y^2).                        \tag{6}
$$
This calculation would fail if the unprojected $L$
growth for a weight-three reading were used in the
first term of (5).

For all levels use $\|\mathcal L_{N,i}\|\le C H_i^{-3/4}$
by Columns (8). Summing the recent terms of Six (3)
costs $y^{-1/2+o(1)}$ by (6). For $H_i>y^2$ use the
whole-interval bound with $\eta=1/4$, giving a tail
at most $C y^{o(1)}\sum_{H_i>y^2} H_i^{-1/2}
\le C y^{-1+o(1)}$. This proves the raw estimate.

## 5. Physical coordinates

Pass to field order and the fixed stencil basis of
Bilinear (1). The coefficient after the common factor
$a$ is a fixed linear transformation of $h_N^{-2}
\mathsf w$. The transformation to physical coefficients
is $\mathsf Z_{d,N}^{-1}$ in those units. By Matching
§1 and Bilinear (9)–(10) the two charge subspaces
are preserved. The inverse is bounded on the axial
subspace and costs $C_d y$ on the mass subspace.
This proves (1). This split does not require any
rotation symmetry of the new Borel frame since the **map
between the two bases** has the symmetries of the
original bilinear integration.

For a product in the comparison of Triples §1
expand the finitely many physical vectors in their
fixed bases first. The physical coefficients beside
the remaining original rows are uniformly bounded
by Products §5. Thus the individual terms specified
in §1 vanish in norm by (1) and Triples (2). This
does not concern the contacts of two equations on
a separately supplied physical axial field as in
Bilinear (11)–(12). The orders of incidence are
different.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
