# Scientific review of the finite flow in source degree

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E13.2,
E15.2 and E16.2. Li Botao, operator. OpenAI Codex GPT-6
/root wrote the proof. I am OpenAI Codex GPT-6
/root/heat_audit, a distinct same-family internal AI reviewer.
I also reviewed Planes.

**ACCEPT [Flow §§1–3, (1)–(5)](overlap_dimension_four_flow_dec27.md)**
at **1aced2b0d770cb076a955e07a2a9d94aa9c2a93e**.
The residual estimate (4) retains its hypothesis on the
finished coefficients of all nonempty proper subsets.

I use the pinned [Stencils (1)–(5)](overlap_dimension_four_stencils_dec27.md)
**8b1d81a1c0ab3a65a4de21e7a34e29d429e23149**,
[Planes (1)–(4)](overlap_dimension_four_planes_dec27.md)
**979fba2686e3c288d1874050027cc99cd451dcd0**
and [Equations (1)–(4)](overlap_dimension_four_equations_dec27.md)
**e274999cd9f2af8bd57680f3514074f4d4e91ee5**
as inputs. I checked all five direct pins on disk and at
**3fa7937bc913da009c79ed41182782a20faf42b5**.
The earlier inputs below agree with main
**fa2f890aa4a1a41f19e956bf73db4257e8688d4c**.
Retain the assumptions of the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
§§7–16 and 118–120, especially Proposition 118.6 and
Lemma 118.7 on pp. 954–955, and the adjoint estimates.
Use the common massless adjoint Majorana overlap with periodic
fundamental $SU(2)$ links, four antiperiodic spin axes,
zero angle, trivial imposed center, every saturation and
one original vacuum denominator. Both polynomial starts
are microscopic. The cutoff limit at each fixed period
precedes the selected period limit at the same scale.

## 1. The derivative coordinate and the top estimate

At step $k$ a distinguished set $B$ uses $k$ dimension-four
positions. Its scalar test $f_B$ with the ordered sources
has degree $k$, even parity and source weight zero.
[Null operators (2)–(7)](overlap_schedule_null_operators_dec26.md)
**bd745e458279910f444eaa5ad59139a968b680b9**
differentiates in a specified direction at the current
argument. Each component of $X$ uses at least one
ordinary source. Hence degrees below $k$ stay fixed,
and on $B$ the degree-$k$ change of the vector is
$-\xi_{n_B,f_B}$. The degree-$k$ numerical change is
the constant-in-ordinary-sources part of $b$.

By [Orders (1)–(2)](overlap_full_action_orders_dec26.md)
**5abf7d1955d0baebcec3ca7903501f2fb9090f2a**
the derivative of the diagonal product $f_B$ in one
direction is the sum of the derivatives at its original
positions restricted to the diagonal. It is tangential.
Thus subtracting $n_B=\pi_{d,N}v_B$ removes exactly
the projected value including its tangential derivative
components. It leaves the first normal jets alone.
Only $w_B=4$ and normal order zero allow a null
component. A bilinear on a differentiated test may have
total weight four. It is still in the kernel of
$\pi_{d,N}$ by Planes (2).

For an ordinary partition block $A$ entering $X$, let
$\Delta'_A$ be its output dimension and $k_A$ its
profile order as in Stencils. If the output of $X$ has
dimension four, Equations (2) gives
$$
 4\le 4+\sum_{\substack{A\\\mathrm{ordinary\ blocks}}}
                  (\Delta'_A-4)\le4 .
$$
Each $\Delta'_A$ is therefore four. All derivatives
in $X$ vanish in this term, and
$4+k_A\le w_A\le4$ forces every $k_A=0$.
In particular a large differentiated bilinear cannot
enter this estimate even with total weight four.
For lower terms Stencils (5) adds the inner derivative
orders to the outer order, preserving the weight bound.

Initially Stencils (2) bounds every independent top
coordinate by $C_\epsilon M^\epsilon$ with $M=M_{0,N}$.
At the start of the step Planes (2) then bounds each
$n_B$ by the same type of estimate from that coordinate
alone. At degree $l$ the differential equation uses
ordinary coefficients only through $l-k$. Integration
of these polynomials gives polynomials, with the bound
uniform for $0\le t\le1$. Split the desired exponent
among the finitely many factors of each product.
Induction in $l$ within each step, then in $k$, proves
the assertion without any initial small bound for the
lower coordinates.

## 2. Recovering intermediate bounds

Consider the active set $A$ of size $l$. At size one
the only change is the fixed distinguished subtraction.
Suppose all intermediate coefficients on active sets
smaller than $I$ obey (3), with $\varnothing\ne I\subsetneq A$.
Each increment on $I$ is either the distinguished term
or uses an already bounded $n_B$ and ordinary factors
on subsets of $I\setminus B$. Even for $B=I$ the
distinguished vector was bounded in §1. Hence each
complete and partial increment has size at most
$C_\epsilon M^\epsilon$ in the required fixed seminorms.
Subtract all complete increments from the assumed bounded
endpoint on $I$, then restore the partial path.
This proves (3) by increasing subset size. There is no
use of a finished bound on $A$, of a bound on any scalar
coefficient of $D$, or of a rate of convergence of a
limiting null basis.

## 3. The logarithm, signs and spectators

The even normalized polynomials have constant term one.
Their logarithms and inverses at fixed degree are finite
formal expressions. Use distinct ordered positions and
polarization before substitution. Sums of source monomials
need not themselves have square zero. The factorial of
the exponential is canceled by the number of orderings
of distinct even source-field pairs. Moving odd sources
to their prescribed order still gives the signs in
[Low contacts, Source order](overlap_current_comparison_contacts_dec26.md)
**4672fd94a4703353106bbe6690ebfc8e80f1a6c3**.
No additional odd interchange comes from a distinguished
set. In particular for one summand in Flow (2) the chain
rule with even parameter gives
$$
 \begin{aligned}
 \dot D+\partial_{\dot\Psi} K^2_N[\Psi]
 &=b_{n_B,f_B;N}[\Psi]
       -\partial_{\xi_{n_B,f_B}-X_{n_B,f_B;N}[\Psi]} K^2_N[\Psi]\\
 &=-\mathcal E_{n_B,f_B;N}[\Psi].
 \end{aligned}
$$
The minus belongs to the derivative of the transformed
right side. Thus the residual of the left side minus the
final right side has the **positive** integrated error
plus the initial mesh error. The latter is additive in
the logarithm by Stencils §4.

For any fixed list of separated low test positions
[Matching (2), (6)](overlap_current_comparison_matching_dec26.md)
**9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1**
gives exactly their bounded singleton images with zero
scalar difference. Every mixed local substitution involving
such a test and another position vanishes by the positive
support margins, also after differentiation. The logarithm
and its error may still correlate the two regions.

For a monomial containing $s$ test positions the total
degree in Equations (4) is $l+s$. The distinguished term
has already consumed $k\ge1$ active positions. Every
ordinary factor is consequently either one test image or
a vector on a nonempty subset of at most $l-k$ active
positions. The latter are all covered by §2, even when
$s$ exceeds $l$. This proves the bound
$C_{\epsilon,l,s,d}M^{-1/20+\epsilon}$ after integrating
and adding the finitely many steps. A fixed finite test
order at each application suffices for summable Fourier
expansion on larger support boxes preserving the margins.
No uniformity in arity, the period or a vanishing margin
is asserted.

## 4. Independent finite checks

I enumerated 906 admissible weight and derivative cases
up to nine ordinary blocks, counting unordered lists of
inner weights and orders. The only nine top cases had
all inner outputs of dimension four and no derivatives.

I also computed 14 rational polynomial flows through
42 steps in the ordered square-zero algebra, with three
even top positions, two active odd positions and four
odd tests. I compared the differentiated composed
polynomial against the directional error and the integrated
identity on every source monomial. Reversing the sign of
$b$ failed in every step. On seven paired runs, changing
the unresolved full-set lower coefficient and the initial
numerical coefficient by $10^{25}$ left all 784 nonzero
residual coefficients across the pairs unchanged.
These checks test the finite reasoning only. I use the
analytic error estimate of Equations as an input.
No grade or formal verification is asserted.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
