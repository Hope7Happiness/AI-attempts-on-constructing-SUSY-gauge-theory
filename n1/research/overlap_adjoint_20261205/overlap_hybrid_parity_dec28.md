# Odd microscopic lists beside every local subtraction on the measured graph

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

* [Graph (1)–(5) and §§3–6](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Pairs §§1–4](overlap_local_pairs_dec28.md)
  **5ef2d39173643b9b93c1ed3a5336e2309d5cf2f3**.
* [Parity (1)–(4)](overlap_unmasked_parity_dec28.md)
  **48f4f2d75e485cc761621879b077489eaf8fb23c**.
* [Count §1](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Cuts §§1–3](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Mixed (4)](overlap_reconstruction_windows_dec27.md)
  **fa426851e80e9e05ddf72b0c772392007ab00435**.
* [Flags (2)–(6)](overlap_reconstruction_flags_dec27.md)
  **20425d033cd506c5ce9755a855d68beb6de9c5d3**.
* [Output §5](overlap_local_output_dec28.md)
  **ea9c8694dc398bed5c51e71ee6aa00da617b714b**.
* [Transport §§1–4](overlap_breaking_rays_graph_dec28.md)
  **ff60536f019acea0e09020f47f0f534009ff0869**.
* [Schedule (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.

## 1. Statement

Keep Graph §1, in particular its fixed selected period $d$, fixed
sufficiently large observation level $t$, full output in centered
order, joint history, graph tests, extra permitted intervals,
links and specified entries of monotone transports. Use its
$Y,P,B$ with unrestricted local sites, both kinds of local
label and the full choices at deficient rank. Thus $P,B$ are
numerical, calculated with no new observations. They do not
couple a prescribed coordinate to a local source. Let $j$ count
the ordinary local labels in a coefficient, $J$ the prescribed
output multiplications, $b$ the number of physical supports near
an extra prescribed centered letter, as in Graph. Set
$a=a_N$, $M=a_0/a$, $m_s=a_0/a_s$, $y=x_N$.

From the extra prescribed centered letters select $p$ groups,
each of odd cardinality. Each group is at a fixed positive
physical distance from all other prescribed centered letters
outside it and all the physical supports. Allow arbitrary
distances within a group, from every local label and from all
gauge windows and assigned columns. With total variation on
the observations of Graph and Hilbert norm on the output, each
fixed subset $I$ of the external labels satisfies, for every
$\epsilon>0$,

$$
 \boxed{\displaystyle
 \big\|[e^{-P-B}Y]_I\big\|_{\rm TV}
   \le C_\epsilon M^{b/2-5J/2-\lceil j/2\rceil-3p/2+\epsilon}.}    \tag{1}
$$

Use the prescribed probes on the same complementary coefficient
in every term. All bounds are uniform at fixed list size, profile
bounds and stated margins. A group may consist of one fixed
letter remaining at a cubic after two different hits. A charged
estimate at fixed distance from all local sites would miss this
application.

## 2. A separate stopping level for each group

Apply the position partition, internal and crossing subtractions
and simultaneous signed replacements of Graph §§2–5, without
selecting any groups yet. The prescribed coordinates participate
as windows from the start. The indicators on a tuple still use
the whole descendant sets, even on numerical entries. The
errors in those comparisons allow every fixed power of $M$.
Use $r_0$ as in Graph, with $m_{r_0}$ first reaching
$T=\exp(y^{1/100})$. On each resulting tuple fix the partition
into numerical terms and nonscalar increments, and then the
monomial choices. By a block here we mean **one** such
increment, including the corresponding raw term on a terminal
component. Treat projected actions as in Graph §6. In particular
an exceptional degree-zero entry still charged as an increment
can be retained as a block. Disconnected entries are kept
separate. The bounded number of labels bounds the number of
blocks.

Take a fixed radius $\lambda$ smaller than a twentieth of the
separation margins for physical supports and selected groups
and than a twentieth of the testing distance for $b$. Use
unions of balls about the actual points for a group. Every
block has its contributing assigned sites within $o(1)$
physical distance of one another. Its surviving short slots
lie in the same enlargement. Indeed the assigned component
has boundedly many steps of length at most $D_1$ of Graph §3
in level units, and the support truncations, displacements
and ancestor errors cost fixed polynomials in $y$, whereas
$m_s\ge T$. At $N$ this uses precisely the terminal truncations.
We can use a single assigned site of each block in testing
distance, decreasing a positive margin by a factor two
where necessary.

For a selected group $G$ call a block near if that site lies
within $2\lambda$ of $G$. Every near block consists entirely
of local elementary labels. No block is near two groups.
Set
$$
   l(G)=\max\big(\{r_0\}\cup
                   \{s:\ \text{a near block is inserted at }s\}\big).
$$
Do this before resolving contractions within projected blocks.
No deleted slot can increase the needed gain. A near terminal
block gives $l(G)=N$. No purely numerical coefficient is
tested for nearness. It never supplies a slot in the readings.

We claim the additional gain in the absolute estimate of
Graph §6, before spending powers on the near blocks, is
$$
                   \prod_G (m_{l(G)}/M)^{3/2}                      \tag{2}
$$
up to arbitrary subpower losses. Physical singletons selected
there with the smaller distances keep their own gains. They
are separated from every group.

## 3. Proof at the ordered cuts

For the short displacements use Cuts §3. The separation from
prescribed windows at each successful cut is the polynomial
eligibility margin of Graph. Thus a projected generator moved
to the left has no contraction with a prescribed microscopic
letter. At a terminal component the microscopic adjoints
already occur on the left. Reordering within a success uses
the reductions and separate covers of Graph §6. Released
adjoints and the $J$ assigned columns leave the centered list.
In particular even a local adjoint at the site of a prescribed
letter can be paid by charging its block at $N$. The long
displacement estimate of Cuts pays every missing power in (1).

Use the complementary positive readings of Cuts §2 on these
ordered centered lists. In each reading retain the individual
labels of the prescribed pairs as in Parity §2, with the
ordinary small radii, the separate block radii and the same
inflated inspection radii as in Cuts. A selected group of odd
pair count in this reading is followed from $N$ to its
$l(G)$, stopping on arrival **before** any new blocks at
that level. No gain is requested for a group already stopped
at $N$. Until the stop, delete each connected increment or
new numerical extraction involving a label of this group
and a different group, outside prescribed letter or block.
Neutral inspections can join. Keep the separate prohibitions
for selected physical blocks. Only the groups active on
that step impose these deletions. In particular a meeting
with an already stopped group is forbidden by the still
active one.

Every deleted meeting has the physical separation of Cuts (3).
Indeed any near block would enter no earlier than the stop.
The prescribed labels at either end retain their positions
in the cover up to extraction, including after a previous
joining with a stopped set. The bound with a spare cover is
$C y^C e^{-cT/b_N-2\mathcal S}$ at scaled radii, where
$b_N=\lceil(\log y)^2\rceil$ and $\mathcal S$ is the inspection
sum of Graph §6. One can estimate the errors at the original
small radii with the inspection factors, before introducing
any weights for gains. The total additional powers will be
at most $M^C$ for fixed $C$. This uses the difference bound
of Cuts §2, including at the bounded number of new insertions.
It does not delete a product of disconnected terms.

For each active $G$ of odd pair count, a connected term
carrying an odd subset of its labels has charge two modulo
four. It cannot furnish a number. Even subsets may furnish
numbers. For the odd cost summed over anchors use Parity (3)
with the exact interval calculation of Count §1. In detail
the ordinary step multiplier is at most
$(2C_{J_r}+1)L_r^{-3}$ for $L_r=m_r/m_{r-1}$, with pre-ratio
constants at the scheduled index $J_r$. Root at one odd
input and sum the hit costs of all others. The other
multipliers in Mixed (4) fit the unit in this expression by
Schedule. The product of the pre-ratio constants on any
subinterval is at most $C_\eta M^\eta$ for every $\eta>0$,
by Count. A bounded number of new insertion steps can forgo
the gain with a polynomial loss. Thus on arrival the odd
cost has gained at least the reciprocal of
$C_\eta y^C M^\eta (m_{l(G)}/M)^3$ in the sense that its
upper bound is the original allowance **times** this expression.

More explicitly, at that stop attach to each term of label
set $A$ the extra norm weight
$$
 \begin{split}
 R_G^{\,|A\cap G|\bmod 2},\qquad
 R_G=\max\{1,\ c_\eta y^{-C'} M^{-\eta}
                               (M/m_{l(G)})^3\}.                  \tag{3}
 \end{split}
$$
Use a sufficiently large $C'$ and small $c_\eta$ in the
fixed list. No prior connected increment that uses this
group uses any outside label, apart from neutral inspections.
The just-proved odd bound therefore pays (3) with the small
input allowance, including when several stops coincide.
Earlier numbers have parity zero for this group. Previously
stopped weights are left unchanged. The norm factors for
disjoint label subsets are submultiplicative under union
by the parity triangle inequality, including when newly
allowed meetings produce scalars. Equivalently one keeps
the parity of each stopped group on every coefficient,
including each extracted number, in the weighted absolute
sum norm of Parity (4). The failure variables retain their
own idempotent rule. No further paid radius increase is
needed for the stopped labels. Steps with new blocks use
Cuts (2) with this same weighted incoming cost. All later
labels coming from these blocks have zero parity in the
stopped coordinates. Until its own stop, the odd recurrence
for any remaining group sees none of the stopped labels in
a connected term. These facts give the simultaneous induction,
also with the independent selected block radii of Cuts.
This is the different-stop argument of Output §5 with
separate parity records.

Every full coefficient uses the gain $R_G^{-1}$ in this
reading. Each selected group has odd pair count in exactly
one reading. Applying Cauchy–Schwarz with the identical
failure demands in both and decreasing $\eta$ gives (2).
The monomial and failure prices are unchanged.

## 4. Paying for an early stop

When $l(G)>r_0$, choose one near block at its finest
insertion level $s=l(G)$. With $n\ge1$ local labels,
$j'$ of them ordinary, the first line of Graph (2) costs
$M^{-n-j'}m_s^{-n/2}$ up to subpowers, also for the raw
terminal at $N$. Beyond $M^{-j'}$ it pays for the stop since
$$
           M^{-1}m_s^{-1/2}(m_s/M)^{3/2}
                      =M^{-3/2}(m_s/M)\le M^{-3/2}.               \tag{4}
$$
When $l(G)=r_0$, $m_{r_0}^{3/2}$ is absorbed in the loss.
Blocks used in (4) cannot be called on again for a physical
singleton. Indeed such a singleton is near its own support,
at distance greater than $10\lambda$ from $G$. For the
physical selection take distance at most $\lambda$.
The only remaining unselected singletons beyond those
charged in $b$ thus have another pure local block available,
as in Graph §6. Its $M^{-1}$ pays their $M^{1/2}$, once each.
All other numerical entries, crossing terms and ordinary
pair exceptions use exactly Graph §§2,4,6. In particular
at most $\lfloor j/2\rfloor$ ordinary pairs save one power
each. The factor $e^{-2\mathcal S}$ pays the tuple count
of Graph (4). This proves (1).

No conditional pair number, exclusion of nearby local sites
or change of the source polynomial was made. The estimate
alone gives no limit for a single local equation response.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
