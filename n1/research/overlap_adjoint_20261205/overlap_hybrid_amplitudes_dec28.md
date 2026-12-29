# Interval bounds for the six single-hit amplitudes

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

* [Paths (1)–(4)](overlap_hybrid_paths_dec28.md)
  **f65cf7258c36c1ef206d1dbb78c54af98e179773**.
* [Six (1)–(4)](overlap_local_equation_six_dec28.md)
  **6935fe8d0bd0b785795ed6de11901e2427cea8b2**.
* [Equation §§2–4](overlap_local_equation_rows_dec28.md)
  **2ec96b8f9eaacf4e85450352b81b3383e5bb5265**.
* [Graph §2](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Amplitudes (1)–(2), (10)](overlap_coincident_marks_amplitudes_dec26.md)
  **b5259b2528e7d2dc58d7c881d8e7f6a835636a36**.
* [Columns (2)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products (1)–(3)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Local §2](overlap_joint_schedule_local_dec26.md)
  **b2fa9955f2a05b98345fa2e6112b989148dfae21**.
* [Startup §§2–4](overlap_breaking_multiple_start_dec28.md)
  **331309faac151c79ba11f209c61ef911813e6c78**.
* [Action (2)–(3)](overlap_reconstruction_release_dec27.md)
  **11b7924b4e19107648f7b350fa9fd15cd46f6103**.
* [Force §2](overlap_equation_probes_dec27.md)
  **2a14b6a39709291d7d5ad7706f4b17b7ab90ba9b**.
* [Triple (2)–(5)](overlap_ward_contact_triple_dec28.md)
  **dda31d028e02d17063eff537620e3fdbbe68ce2a**.
* [Breaking (1), Lemma 1](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Step (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Bilinear (1)](overlap_bilinear_measured_contact_dec27.md)
  **de558f8f22bb2a9fc66af3b17f275a7d124ea5a7**.
* [Matching (1)–(2)](overlap_current_comparison_matching_dec26.md)
  **9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**.
* [Mass §§1–2](overlap_ward_mass_retained_dec28.md)
  **0f259f23f73aeeabee22681076625f26198c4c84**.

## 1. Prices that preserve the stretched exponential errors

Use Paths §1 with smooth local equation profiles and with
the actual normalizations of its physical list. At a single
hit let $\mathcal R,\mathsf w,\mathcal D_s,\mathcal L_{s,i}$
be exactly those of Six. The outside spacing $a=a_N$ has
already been removed in $\mathcal R$. Write $M=a_0/a$,
$m_s=a_0/a_s$, $H_s=M/m_s$, $L_s=m_s/m_{s-1}$ and $y=x_N$.
Use the original $N$ start. For each $\delta>0$ put
$$
                        D_\delta=C_\delta e^{C_\delta y^\delta}.
$$
Constants can increase in each bound at fixed list, period,
observation level, profile norms and margins. Finite products
of these costs are allowed, at smaller input exponents when
needed. In particular $D_\delta$ below for **every** $\delta$
is a stronger allowance than $C_\epsilon M^\epsilon$ for
every $\epsilon$.

For the single response in (1) of Six we prove
$$
                     \boxed{|\mathsf w|\le D_\delta.}             \tag{1}
$$
Moreover this on-site insertion has an exact reference vector
$v_{d,N}$ in the six-dimensional physical bilinear family at
the same microscopic start, including the prescribed order
conversion. Then
$$
    |v_{d,N}|\le D_\delta,\qquad
    \|\text{pure on-site increment at level }s\|
                       \le D_\delta m_s^{-1}.                     \tag{2}
$$
The second bound includes one full set of descendants of a
prescribed level-$s$ site, in the total over output anchors
with the requested cover reserve. The same bound holds for
the numerical term at this cut. At $N$ it is a value and
slot bound. These last assertions also hold for arbitrary
six-vectors of either kind, raw reading or reference, satisfying
the first bound in their respective units. Only the on-site
insertion, not the full error array in Six (4), is asserted
to have this price.

## 2. Isolating the first step

Use the two-position estimate of Six §2 in its stated
restricted orders. At level $N-1$ the entire marked output
of $\mathcal R$ after the first push costs at most $D_\delta$
per assigned parent. Here and below remove the numerical
exponent when forming a reading. We detail the sharper size
because an unspecified subpower in that first push would not
suffice.

* The original physical slot costs at most $M^{1/2}D_\delta$.
  For the one-letter rows this is Force §2 with the untruncated
  startup estimates of Action §2. The magnitude of the
  common multiplier there applies also to the cubic, with
  its explicit factors $g,h_N,t_N$ of Triple (2). Their
  powers and inverses cost fixed powers of $1+y$. A local
  equation shift contributes $a^{3/2}$ times a fixed
  polynomial envelope in $1+y$. Dividing by $a$ therefore
  leaves only the indicated $D_\delta$ allowance.
* For the remaining two ends or for a linear force use the
  held-set argument of Six and the actual first-step bounds
  of Local §2. The differentiated density on the held links
  costs moments through degree twelve. Those bounds are
  fixed-ratio factors times powers of $1+b_N+S_N$ and
  joined cover size, with $b_N=\lceil(\log y)^2\rceil$,
  $S_N=\exp((\log\log y)^2)$. A fixed Borel stencil costs
  its value on those arguments. No growing number of
  such stencils or derivatives is invoked. The two profile
  arguments are retained on the support. On the grouped
  differentiated chain use Startup §3 with one fixed
  link position and the two fixed-end sums, absorbing
  the powers of the length and the enlargement of the
  support into the spare exponential. The resulting
  fixed-index sums are the ones of Breaking, Lemma 1 and
  Startup (4), with the finite changes of cover reserve.
  A failed face is estimated with its own weight by
  Startup (2)–(4), before any absolute estimate on the
  logarithmic derivative.
* The first child count $L_N^4$, endpoint slot weights,
  powers of the connection units and fixed powers of
  $1+y$ all fit $D_\delta$. For the remaining scale
  polynomials one has $\log p_{N-1}\le
  (1+\log\log y)^3$ by Step (3)–(4). This is the use
  of the **one-step** estimates behind Local (5), not
  an inference from $\log Q=o(\log M)$. Fixed-order
  chain sums with an extra polynomial of fixed degree
  also fit these bounds: reserve another fixed fraction
  of the exponential, and use its finite moment.
  These comparisons use the same startup constants
  and delays for the identified finite stencils.

The first projection and subtraction use the bounded
endpoint constants of Columns (4)–(6). We obtain the
claimed price on $Q_{N-1},z_{N-1}$ of Six (3).
There is no assumption that the raw insertion has a
differentiable choice of frame.

## 3. A summable series for the reading

At $s<N-1$ the zero-reading estimate in Six §3 gives
$C_{J_{s+1}}$ after the child sum, including the output
projection and subtraction. The $L_{s+1}^{-4}$ per
child is essential. The pre-ratio argument of Breaking
(1) on the **actual intervening interval** now gives,
for instance,
$$
                 |z_i|+\|Q_i\|
                   \le D_\delta H_i^{1/4},\qquad 0\le i<N.         \tag{3}
$$
In fact the pre-ratio multipliers on the ordinary
steps are at most $L_{s+1}^{1/4}$ from a fixed index
on. This is the interval product in Mass §2 and Six
§3, allowing a fixed product on the finitely many
earlier levels. A single stronger reserve at the output
end may instead be charged as a scale polynomial.
There is no product of these latter polynomials.

At this weight the only retained reading order is
$(3,0)$. Thus the diagonal lift on the two positions
uses precisely the six-dimensional matrix of Amplitudes
(2). To check this identification, at $N$ the two
constant tests give the same raw diagonal as a single
test of their product. Propagation of this diagonal
uses the same child placements, fields and products
of the lifted signs. Evaluating both tests as constants
in the reading commutes with this propagation. There
is no lower or derivative coefficient to subtract in
Columns (4). By induction the constant reading matrix
at each step agrees. The smaller derivative orders
in Six for the residual change none of these matrices.
In particular
$$
  \|\mathcal L_{N,i}\|\le D_\delta H_i^{-1},
         \qquad\|\mathcal L_{N,i}^{-1}\|\le D_\delta H_i.          \tag{4}
$$
Use the **ordered** series $\mathsf w=\sum_{i<N}
\mathcal L_{N,i}z_i$ of Six (3). By (3)–(4) the sum
of the estimates is at most $D_\delta\sum_{i<N}H_i^{-3/4}$.
Since $H_i\ge3^{N-i}$ this proves (1). In particular
the tail with $H_i\ge R\ge1$ costs at most
$D_\delta R^{-3/4}$, by measuring backward from the
first term meeting the bound. A global replacement
$H_i^{1/4}\mapsto M^{1/4}$ would have lost this result.

## 4. Products, units and scalar extraction

Use the physical volume reading coordinates at the
reference $r$ of Products (3), here level zero in
Matching. In the same stencil orientation, if $w$ is
the raw vector in $a\mathcal D_N[w]$ in **field**
order, its reference vector is
$$
      v_{d,N}= a\,a_r^{-4}\mathcal L_{N,r}^{-1}w,
      \qquad a\,w=a_r^4\mathcal L_{N,r} v_{d,N}.                  \tag{5}
$$
If starting with operator words, include the fixed
basis change and the two-letter minus of Bilinear
before using (5), leaving the occurrence's original
shuffle in the coefficient. Both raw expressions use
the same factor $h_N^{-2}$ when evaluated on unweighted
stencils. Thus (5) is an equality at $N$, not a
limiting calibration. It follows also from Matching
(1) with $n=0,k=2$ and the child factors in Columns (7).
At fixed reference level, (4) bounds this conversion and
its inverse by $D_\delta$ because $a H_r=a_r$.

At a cut $s$ a full descendant set of the raw on-site
term gives the increment
$a\mathcal D_s[\mathcal L_{N,s}^{-1} w]$
on that site by Six §3. Its norm is bounded by
$D_\delta a H_s\le D_\delta m_s^{-1}$ using (4) and
the endpoint cost of Columns. The prescribed site stays
on the support, so the sum over other possible output
anchors is paid by the spare cover exactly as in Graph
§2, with the polynomial in $b_s$ absorbed in $D_\delta$.
This also follows directly from Amplitudes (10)
in reference units.

The unmarked mean of the on-site bilinear is zero
at each site by Bilinear §1. An accumulated numerical
coefficient is therefore minus the continuation of
the remaining pure increment to the integrated vacuum.
For a single input the latter continuation costs
at most $D_\delta$ times its total anchor norm:
use Local (4) without child count, thus at most $1/4$
on the continued nonscalar norm per late step. At
a scalar extraction the one-step scale polynomial
costs at most $D_\delta$, and one sums the resulting
geometric series. At the fixed bottom use Graph §2
with its finite output bound. This proves the numerical
assertion in (2) also for a proper restriction to a
whole descendant set. There is no requirement of
pointwise vanishing at an intermediate cut.

The argument bounds the physical coefficients in (5).
It does not assert boundedness independent of $N$ or
a limiting direction. It will permit these amplitudes
to multiply a fixed stretched exponential error.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
