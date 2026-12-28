# The extra numerical contacts have total Taylor orders two, one and zero

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **e7db1f6d2b0de9b82d78787e7297ec7be25505a0**.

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

* [Registry (1)–(5)](overlap_collision_registry_dec28.md)
  **83d1e2117f7a077d4a060be1e04f6446dfe6a533**.
* [Costs (1)–(3)](overlap_collision_costs_dec28.md)
  **67612a1688c5ef9ef4ceeae9ade6bdd9af2f9c33**.
* [Pairs (2) and §§4–5](overlap_local_pairs_dec28.md)
  **5ef2d39173643b9b93c1ed3a5336e2309d5cf2f3**.
* [Equation §§1–3](overlap_local_equation_rows_dec28.md)
  **2ec96b8f9eaacf4e85450352b81b3383e5bb5265**.
* [Insertions §§1–3](overlap_hybrid_insertions_dec28.md)
  **974301ecf432123d82985cc23e99df681997397c**.
* [Products §§3–5](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Mixed §§2–4](overlap_breaking_multiple_products_dec28.md)
  **e601c272cdd860351a63a6103559cb2939bde2b9**.
* [Table §§1 and 4](overlap_joint_schedule_table_dec26.md)
  **e740066ac9bbe1c41b68ec70286c9397fefc5486**.
* [Triples (1)–(2)](overlap_hybrid_triples_dec28.md)
  **3a3c9abc70c7fe396764cedc84e07621e01185c5**.
* [Joint raw §§1–2](../overlap_e10_original_physical_bilinears_source_release_dec29/E10-2-one-nonlocal-equation-all-local-equation-ordinary-and-coincident-six-bilinears-raw-dec28.md)
  **3b05ba402e3bd45b93a64a77e2f83fa064f072ff**.
* [Smooth §3](../overlap_e10_original_physical_bilinears_source_release_dec29/E10-2-colliding-physical-six-bilinears-smooth-component-release-original-Products-source-dec28.md)
  **32e97655c97bc49a0555b92dac3c522842375112**.
* [Audit §§2–3](../overlap_e10_historical_genuine_bilinear_double_contact_dec29/E10-2-local-bilinear-two-equation-contact-old-Products-historical-prescription-compatibility-audit-dec28.md)
  **3894542e8d9af49462639fbfe5d9df9d501465b2**.
* [Translations §§2–3](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.

## 1. The numerical logarithm

Use Registry (4) on the local list. Take **one**
common sufficiently large $t$ in the following extractions,
even on restrictions. On each nonempty subset let
$u,k,h,j,n$ be the counts in Costs. Suppress the
profile arguments and include all sources in the
numbers. Write

* $P$ for the two kinds of original pairs $(U,\xi)$
  and $(U,\eta)$ in Pairs §1,
* $B_{\rm loc}$ for the local equation-to-ordinary
  pair of Pairs §1,
* $Q_{\rm loc}$ for the sum over active $B_i$ and
  two local equations of the vacuum number of the
  direct double at this position, as in Insertions (1),
* $T$ for the triple number with $U$ and three
  distinct local equations in Equation §1.

These four polynomials use original positions and
spin lifts, with all slot choices and permutations.
In particular there is no numerical entry for a pair
of elementary equations alone. Keep the active
bilinear contact even on the pure equation list.
It can be nonzero as shown in Audit §2.

Let $K_{\rm mix}$ coincide with $C$ on the following
sets and be zero elsewhere.
$$
\begin{array}{c|c|c|c}
 u & \text{one elementary label} & k & w \\ \hline
 1 & \xi &1,2,3&3-k\\
 1 & \eta &1,2&2-k .
\end{array}                                                        \tag{1}
$$
Here $w$ is the order needed below. Then
$$
 \boxed{\displaystyle
 C=C_B+P+K_{\rm mix}+B_{\rm loc}+Q_{\rm loc}+T+E,\qquad
       |[E]_I|\le C_{\epsilon,I}M^{-1+\epsilon}.}                  \tag{2}
$$
The constants use the fixed tests and period of Registry,
or bounded sets of the smooth norms there. The last
three displayed main terms before $E$ cost at most
$C_\epsilon M^\epsilon$, and $C_B-d_B$ is bounded.
One can use a local $K_{\rm mix}^{\rm loc}$ of the
orders $w$ in (1), at the same error. Its part of
order $l$ costs at most
$$
                      C_\epsilon M^{w-l+\epsilon},
                       \qquad 0\le l\le w.                         \tag{3}
$$
All estimates allow any $\epsilon>0$. They concern
the numerical polynomial with the **passive negative
field already used**. The polynomial for keeping
the response also uses $d_\alpha$ of Registry (3).

## 2. Proof by subsets

Factor out all the extracted numbers through arrival
at $t$, writing $X=e^{S_t}X_t$ for this proof.
Include the raw numerical terms in $S_t$ just once.
Because all the scalar exponents are even and
$\langle X_t\rangle$ has constant coefficient one,
$$
                 C=S_t+\log\langle X_t\rangle .                    \tag{4}
$$
There is no further use of a previously extracted
scalar in a connected increment. For the logarithm
on the right bound each coefficient by the fixed
finite sum of products of the nonscalar input
prices at $t$. Indeed the complete coefficient
reader of Products on the finitely many roots at
$t$ has the bounds used in Pairs (4). A term is
a partition of the subset into such inputs, with
the original packing restrictions. Each logarithm
term uses disjoint parts, so one uses a product of
the same prices. No separate use of an extracted
scalar occurs in this argument.

For the sets in (1) the second term of (4) costs
$C_\epsilon M^{-1+\epsilon}$. For an ordinary label
this follows directly from Costs (1). For an equation
suppress the output multiplication for the whole
vacuum calculation. Each sublist without that label
is unchanged. Thus the logarithm is unchanged as
well. Use Costs (2) on the part containing both
distinguished labels, or Costs (1) on the part
with the equation alone if separated from $U$.
The first case uses the six-component residual and
the second has the independent elementary gain.
For (4) on these sets use the extracted numbers
of this calculation throughout. In particular
one must not drop a left action in the middle of
an already evaluated signed coefficient.

For any other $n>0$ the nonscalar partition at $t$
costs, apart from the loss,
$$
                 M^{u-n-j} .                                      \tag{5}
$$
Use (1) of Costs on each part. At most one part
has $u=1$, and a pure physical part has no positive
power of $M$ at fixed $t$. To bound $S_t$, count
at most $C_d m_s^4$ roots at level $s$. From
Costs (1) for the *whole* set one gets, up to
$C_\epsilon M^\epsilon$,
$$
           M^{u-n-j}\max(1,M^{4-k-(n+u)/2}).                      \tag{6}
$$
The level count fits this allowance. For the single
equation with $U$ use the stronger (2) of Costs,
giving instead $M^{-1}\max(1,M^{4-k})$.

Here is the full case check. Vacuum parity requires
$u+n$ even, also in the logarithm.

* For $u=0$ and $n\ge4$, (5) and (6) are at most
  $M^{-2}$. At $n=2$ the fine endpoint in (6)
  has exponent $1-j-k$. If $j+k\ge2$ both
  estimates are at most $M^{-1}$. For $(j,k)=(1,0)$
  the number is $B_{\rm loc}$ exactly. For
  $(j,k)=(0,0)$ the pure corrected coefficient is
  zero by Raw (1)–(2) of Registry. For $(0,1)$
  the only nonzero vacuum term is a double direct
  shift on an active bilinear. It has price
  $M^{-1-3}$ per site up to losses. Its value is
  the stated $Q_{\rm loc}$. The logarithm changes
  none of these three readings, by odd parity,
  zero single-bilinear vacuum and the pure
  equation identity.
* For $u=1$ and $n\ge5$ the bounds are at most
  $M^{-1}$. At $n=3$ the fine exponent is
  $-j-k$. The only exceptional case $j=k=0$
  gives $T$ exactly. All three equations must
  hit the original row for a nonzero raw
  vacuum. A negative passive field consumes
  only one equation and cannot receive the
  other two. Every nontrivial logarithm
  partition would have a pure equation
  vacuum part, hence vanishes.
* At $u=1,n=1$ use $P$ for $k=0$ as in Registry.
  The ordinary exponent in (6) is $2-k$ at
  the fine endpoint, with $-1$ at the other.
  The stronger equation version has $3-k$
  and $-1$. These are precisely the cases (1)
  and a remainder of order at most $M^{-1}$
  before the loss, by the same continuation
  argument as for (1).

At $n=0$ a part with $U$ is odd and all others
belong to $C_B$. The logarithm of the physical
vacuum after its exact scalar operation is
$C_B-d_B$. Its coefficients on the original smooth
profiles are bounded by the fixed-list physical
product bounds, as in Smooth §3. This final estimate
would be unjustified on arbitrary localized tests
inserted during a component search. The three
elementary numbers used above have the stated
bounds by their per-site prices and Table or by
(6) on the two borderline nonzero cases and the
direct Table reading. This proves (2).

## 3. Localizing the numbers

On each set (1) use the implementation of (4) from
§2 for that kind of elementary label. In $S_t$ take
the actual lifted arguments on each scalar support
at scale $s$, including a possible bare extraction.
Replace the **whole** joint test by the Taylor
polynomial of total order $w$ on its full diagonal
at the central root of Products (8). On a failed
short lift use zero. This defines
$K_{\rm mix}^{\rm loc}$ by a fixed operation on
each set alone. Count the elementary position as
its own argument, including on a shifted $L_i$
or a shifted original $U$. On the negative term
evaluate the resulting test with the indicated two
arguments identified. Use all derivatives in any
profile operation. A common change of sheet
preserves the sign of this even set.

For a scalar support of cover size $p$ write
$\rho_s=b_s^2 a_s$ as in Costs. On a short lift
the order $l$ part costs at most
$C(1+p)^l\rho_s^l$ in the scaled position test norm.
The remainder costs $C(1+p)^{w+1}\rho_s^{w+1}$.
Indeed each derivative of a Taylor remainder up
to order $w$ loses one power per derivative,
restored by its weight. At larger total orders
use the derivative weights themselves. The same
bound applies to the direct test on a failed
lift since $(1+p)\rho_s$ is bounded below there.
These are estimates on the **external** test,
without differentiating any held column. The
lifted support reserve absorbs the cover powers.
For the single equation the per-root price before
the test gain is $M^{-1}m_s^{-k}$ and for the
ordinary $M^{-1}m_s^{-k-1}$. Thus for either
one the cost at order $l$ is bounded by
$$
          C_\epsilon M^{-1+\epsilon}
                      \sum_{s=t}^N m_s^{w+1-l},                    \tag{7}
$$
absorbing the block parameters. For $l=w+1$
the level count fits an arbitrarily small
additional loss. The second term of (4) is
already of this size. For $l\le w$ use the
geometric bound in (7). Decreasing all initial
losses gives (3) and the asserted error.

Use Pairs §5 for the corresponding local pair
$P^{\rm loc}$, through order three for an
equation and two for an ordinary. In these
coordinates the total local numerical removal
on $X$ is $K=P^{\rm loc}+K_{\rm mix}^{\rm loc}$.
It has the same coefficient estimates in (2)
as the full choice $P+K_{\rm mix}$. On $Y$
the additional $d_\alpha$ in Registry (5)
likewise has the bound (3): apply Products
(6)–(8) to the $k+1$ bilinears with weight
$3-k$ and the subpower bound on the coordinates of
Amplitudes and Triples, absorbing this factor in
the final loss. The normalized placement average
of Translations (5) preserves both the order of
the derivatives and this estimate. Its order $l$ sum is
bounded by $C_\epsilon M^\epsilon\sum_s m_s^{3-k-l+\epsilon}$
with the same treatment of a level count.
All mixed corrections with $k\ge1$ in this
local version are supported at a physical
collision. This statement is about the new
subtractions, and gives no pointwise bound
on the bare source at such a collision.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
