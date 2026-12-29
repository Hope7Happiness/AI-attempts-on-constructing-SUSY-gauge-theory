# All local equation and ordinary directions at intersecting physical supports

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
* [Numbers (1)–(7)](overlap_collision_numbers_dec28.md)
  **14a67341612bd4fc85a2af28399f8f97ed5a08b6**.
* [Components (1)–(3)](overlap_collision_components_dec28.md)
  **c697c894154226ce3ce0fb7cf79ad6b6e4ef0ced**.
* [Parity (1)–(4)](overlap_collision_parity_dec28.md)
  **be7104b94ba2f0e395163d7a4281e9b13b0cdd86**.
* [Column (1)](overlap_collision_column_dec28.md)
  **8b53a6305e4ed052d2781c6b56e5a587eae67f4f**.
* [Graph §§1 and 6](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Insertions §§2–3](overlap_hybrid_insertions_dec28.md)
  **974301ecf432123d82985cc23e99df681997397c**.

## 1. The comparison before path assignments

Take the full local source of Registry and the
observations, including possible prescribed extra
coordinates and columns, of Components §1.
Use the fixed list and the original signs. Write
$p$ for the number of additional prescribed centered
letters, $J$ for the number of prescribed output
multiplications. They are fixed entries, with no
further elementary incidence on them. The coefficient
measure $V$ denotes the same experiment with its
**original physical product** and these extra entries,
at zero elementary source. Thus the $L_i$ in Registry
are included, and the numerical factor is $e^{-d_B}$.
All assertions are coefficientwise on every sublist.
Write $\|\cdot\|$ for the total variation with
the original output norm and observation class.
For $u=0,1$ indicating absence or presence of $U$,
put
$$
   \sigma(u,p)=
    \begin{cases}
      -3/2 &u=0,\ p\text{ odd},\\
       1/2 &u=1,\ p>0,\\
       0   &\text{otherwise}.
    \end{cases}
$$
Then for each $\epsilon>0$,
$$
 \boxed{\begin{aligned}
   \|[V]_I\| &\le C_\epsilon
                           M^{-5J/2+\sigma(u,p)+\epsilon},\\
   \|[e^{-d_B-K}X-e^{B_{\rm loc}+Q_{\rm loc}+T}V]_I\|
       &\le C_\epsilon
                        M^{-5J/2+\sigma(u,p)-1/10+\epsilon}.
 \end{aligned}}                                                   \tag{1}
$$
Use $B_{\rm loc}, Q_{\rm loc}, T$ of Numbers §1.
Take $K=P+K_{\rm mix}$ of that note or its local
Taylor version with the same $t$ throughout.
The latter is supported on the indicated diagonals.
The second line is particularly useful at $u=0$
and $p$ odd: the error has a gain **beyond**
the full price of one prescribed odd group.
We make no claim of $p$ separate gains.

## 2. Estimates on $X^\circ$

First suppress the numerical factor $e^{C_B-d_B}$.
Use Components and Parity on the centered expression
$X^\circ=e^{-C}X$. Every estimate below includes
$C_\epsilon M^{-5J/2+\epsilon}$, with smaller
initial losses as needed. At the end of an estimate
sum over the possible records by Components (3),
using $e^{-2\mathcal S}$ as in Graph §6, and use
the fixed number of partitions of the list.
The costs are uniform on the bounded sets of tests
in Registry. We show
$$
 \|[X^\circ]_I\|\ \le\
 C_\epsilon M^{-5J/2+\epsilon+\sigma(u,p)}
       \begin{cases}
               1,&n=0,\\
               M^{-1/10},&n>0 .
       \end{cases}                                                  \tag{2}
$$
Here $n=h+j$ counts the local equations and
ordinary labels as in Costs.

For $n=0$ use Components (2) and Parity (4) when
$p=0$. For $u=1$ and $p>0$ use unselected actions
and $m_{s_U}^{1/2}\le M^{1/2}$. The $B$ factors
cost at most one. For $u=0$ and $p$ odd use the
last conclusion of Parity §4. For $u=0$ and
$p$ even the unselected estimate again suffices.
This proves the first case.

For $n>0$, first take $n+j\ge2$. The product
in Components (1) costs at most
$M^{u-n-j}$ before losses. In fact if there is
a piece with both $U$ and elementary labels, it
uses the $M^1$ once, with all scale powers of
$m_s$ nonpositive. If the piece with $U$ has
no elementary label its worst factor is
$M^{1/2}$. Every local label pays $M^{-1}$
with an extra $M^{-1}$ on an ordinary one.
This applies also to pieces used in estimates
of internal or crossing numbers. Other
monomials use unselected actions with no
charge gain. For $u=0$ the result is at most
$M^{-2}$, covering also the odd case of (2).
For $u=1$ it is at most $M^{-1}$.

There remains $n=h=1$, a single equation.
When $u=1,p>0$ the unselected bound on the full
coefficient is already at most one: use
$M^{1-n}=1$ when the two labels meet, or
$M^{1/2}M^{-1}$ when on different pieces.
When $u=0$ and $p$ is even, the full bound
is at most $M^{-1}$. These suffice in (2).

In the two remaining cases separate the
output multiplication **before the search**.
This is possible on the whole centered expression
by Costs §1. For a term using the output factor
all other labels are physical, the scalar
subtraction is just $e^{-C_B}$ and there is no
further shift. Use Column (1) with exactly its
indicated cases. This gives the required gain.

For a direct hit with $u=1,p=0$, a piece using
both labels costs at most $M^{-1}$ by Costs (2).
If they are on different pieces use at most
$M^{1/2}$ for the physical one and $M^{-1}$
for the piece with the equation. When $u=0$
and the multiplication is suppressed, the
only possible use of the equation is a
single direct hit on an active $B_i$.
For every connected input carrying this
label and $k'\ge1$ physical positions one can
replace the price in Costs (1) by
$$
                M^{-2}m_s^{1/2-k'} .                               \tag{3}
$$
Indeed the raw price is $M^{-5/2}$ for
the hit and $M^{-1}$ per further position.
After the first step the block is odd and
a linear interval from $r$ down to $s$
costs $(m_r/m_s)^{1/2}$ up to pre-ratio
constants. A joining with further unshifted
$B$ blocks adds their exponents. Thus for
the last joining, with $k'$ total positions,
the extra ratio power is $1-k'\le0$.
This is exactly the induction of Costs §2
starting with the tied one-hit group.
An input carrying the equation alone is
zero here. Numbers carrying that equation
are zero by parity. All estimates in
Components therefore apply with (3).
The $M^{-2}$ gain suffices also at odd $p$.
If there is no active position the direct
term simply vanishes. This proves (2).

## 3. Restoring the numbers

Multiplying the first case of (2) by
$e^{C_B-d_B}$ on the original tests proves
the bound on $V$. For the other assertion use
the exact identity
$$
 e^{-d_B-K}X
      =e^{B_{\rm loc}+Q_{\rm loc}+T}
            e^{C_B-d_B} e^{E'} X^\circ ,                           \tag{4}
$$
where $E'$ is the error in Numbers (2),
including any chosen Taylor remainders.
All products are disjoint-label products
with the original permutation signs.
The numerical terms before $e^{E'}$ have
at most the arbitrary losses by Numbers.
In any coefficient the remaining $u$ can
only decrease, and $\sigma$ is nondecreasing
in $u$ at fixed $p$. Thus any positive
degree from $E'$ pays at least $M^{-1}$
before losses, even with $U$ removed.
For the constant term of $e^{E'}$, the
positive elementary degrees left in $X^\circ$
are estimated by the second case of (2).
The rest give precisely the comparison in (1).
Use smaller losses in the finitely many
factors. This proof preserves the original
measurement and output on every remaining
coefficient. No growing number in $K$ is
applied to an asymptotic error.

At $p=J=0$ the cost of the second line of
(1) is $C_\epsilon M^{-1/10+\epsilon}$ on
the measured graph with any of the allowed
extra gauge windows. At this stage $V$ still
carries those observations. With only local
elementary entries, subtracting the active
double number removes its extra contact.
The passive response of Registry (1) has
already been removed in $X$. The result
does not identify the bare shifted product
without these operations.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
