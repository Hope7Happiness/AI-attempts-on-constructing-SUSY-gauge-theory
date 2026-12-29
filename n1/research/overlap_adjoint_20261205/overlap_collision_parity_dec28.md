# Keeping the odd gain through successive overlapping insertions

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

* [Components §§1–4](overlap_collision_components_dec28.md)
  **c697c894154226ce3ce0fb7cf79ad6b6e4ef0ced**.
* [Graph §§3–6](overlap_local_pair_graph_dec28.md)
  **d4a822ddc90f02618319e2c82b346e1d887d2099**.
* [Odd (2)–(4) and §3](overlap_hybrid_parity_dec28.md)
  **fb9f36e87050ece33002ee288c0dabad15f5d51a**.
* [Parity (1)–(4)](overlap_unmasked_parity_dec28.md)
  **48f4f2d75e485cc761621879b077489eaf8fb23c**.
* [Count §1](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Cuts (1)–(4)](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Mixed (4)](overlap_reconstruction_windows_dec27.md)
  **fa426851e80e9e05ddf72b0c772392007ab00435**.
* [Flags (2)–(6)](overlap_reconstruction_flags_dec27.md)
  **20425d033cd506c5ce9755a855d68beb6de9c5d3**.
* [Step (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.

## 1. A bound using all pairs already inserted

Use the absolute integral of Cuts §1 at the fixed
selected $d,t$, with its insertion levels $s\ge r_0$,
degree and cover ranges, and failure indicators
$\chi$ of total demand $\mathcal S$. Take every
block **unselected** in that estimate and allow
all the centered coordinates of the different
blocks to overlap. They can include bounded lists
of additional fine coordinates. The number of
levels with a new block and the number of blocks
are bounded.

Use $L_r=m_r/m_{r-1}$ and let $k_s$ count
all centered coordinates entering at $s$.
For $r_0<r\le N$ put
$$
                   e_r=\left(\sum_{s\ge r} k_s\right)\bmod 2 .
$$
Then one may include in the unselected bound
of Cuts (1) the factor
$$
            (1+y)^C\prod_{r_0<r\le N}L_r^{-7e_r/5}.              \tag{1}
$$
One also has the alternative
$$
            C_\epsilon M^\epsilon
                        \prod_{r_0<r\le N}L_r^{-3e_r/2}.            \tag{2}
$$
In (2) if all steps on which a gain is requested
have $r\le l$, use $C_\epsilon (1+y)^C m_l^\epsilon$
for the prefactor. One can ask for gains on just
some of the intervals between insertions.
The bounds retain the individual covers, the
failure price $e^{-2\mathcal S}$ and both
complementary readings. They do not take
a separate gain for every odd block at a
common scale. Two odd blocks there can indeed
supply an even number of pairs in **both** readings.

The same factors work for the projected actions
of Components at their assigned cuts with the
prices of Cuts (4). In this case $k_s$ counts
the projected slots before the reductions, with
parity fixed by the source labels, and includes
the extra prescribed centered letters at $N$.
Do not count assigned external column
multiplications. Use the monomial bound only
after the signed comparisons. The column
price $C_\epsilon M^{-5J/2+\epsilon}$ for $J$
prescribed multiplications remains separate.
The assertion for actions uses the cut margins
of Components, including on the coarse
ancestors of microscopic letters.

## 2. Charging one interval and keeping its gain

In one of the two positive readings in Cuts §2,
a coordinate used there gives one pair of charge
two modulo four. Enlarge colors and use the
block variables of that proof. Give a block
variable parity equal to the number of pairs it
represents modulo two. Inspection labels and
unmarked factors have parity zero. All previous
extractions keep their recorded source labels.
Work through the finitely many intervals in
order of integration, from fine to coarse.

Consider the interval from an insertion level
$b$ down to arrival at the next insertion
level $c<b$, or $r_0$ if no further insertion
is needed. Let $P_b$ be all paired variables
inserted through $b$, including the ones at $b$.
Start with their small radii from Cuts, with
all weights below for earlier intervals already
included. Omit the gain for the first step
with its new insertions. The entire first
push, including contacts with older entries,
has the bound of Cuts (2). The ratio omitted
costs only a polynomial in $y$ by Step.
On the rest of the interval an increment
carrying an odd number of pairs from $P_b$
has charge two. **Every** paired variable
yet present belongs to $P_b$. Therefore
no such increment gives a numerical extraction,
although a pair of odd inputs can do so.

Apply Parity (3) to the single group consisting
of all $P_b$, for this interval only. The proof
of the odd-subset contraction there does not
need odd total count. To specify its use, sum
the total weighted norm $V_r$ over increments
with odd count, including exceptional entries
of degree zero still in the packing. An odd
output needs at least one odd input. Root the
total estimate at one of them, charging the
others by the full small hit norm. The multipliers
for the inspected linear term, extra inputs and
the new inspection are those in Mixed (4),
$$
         2C_{J_r} L_r^{-3},\qquad p_{r-1} x_r^{-1/4},
              \qquad 2\exp(-S_r^{3/2}).
$$
They give $V_{r-1}\le L_r^{-14/5}V_r$ as in
Parity (3). Alternatively their sum is at most
$(2C_{J_r}+1)L_r^{-3}$ with the schedule of
Count §1, as in Odd §3. On any interval through
level $l$ the product of the pre-ratio constants
is bounded by $C_\eta m_l^\eta$ for every
$\eta>0$. No deletion between the different
blocks in this reading is needed. This use of
one odd-subset recurrence on the current union
is important when two different variables
could together give a number.

On arrival at $c$, before any new insertion,
multiply a monomial of variable set $A$ in the
norm by
$$
          R_{bc}^{\pi_b(A)},\qquad
  \pi_b(A)=
    \left(\sum_{\lambda\in A\cap P_b}
                    \text{pair count of }\lambda\right)\bmod 2 .
                                                                    \tag{3}
$$
For (1) take $R_{bc}$ to be the larger of one
and $y^{-C'}(m_b/m_c)^{14/5}$. For (2) use the
larger of one and
$c_\eta y^{-C'}m_l^{-\eta}(m_b/m_c)^3$ on the
intervals in question. A fixed polynomial
allowance and sufficiently small $c_\eta$
suffice by the preceding contraction. The
increment added to the small total budget can
be made less than $y^{-6}$ at this operation.
Indeed the odd cost starts within the
$y^{-4}$ allowance of Cuts, the single
new-block step uses its small input radii,
and an increase above one in (3) recovers at
most a fixed inverse polynomial of that initial
cost after paying the skipped step. The finitely
many choices of radii can be made smaller by
fixed powers of $y$ at the outset. These
increases and the unmarked inspection additions
fit the same inductive bound of Cuts and Flags.

All numbers previously extracted have zero
$\pi_b$: at their extraction they contained
only already introduced paired variables and
were neutral. The same is true of individual
earlier scalar factors in an exponential.
On later steps keep the new factor on *every*
coefficient, including any new numbers. New
variables have $\pi_b=0$. Products on
disjoint paired variables add parities modulo
two, so the weight is submultiplicative.
Inspection variables still obey Flags (3).
The product of (3) over all intervals finished
so far is therefore a valid weight for each
of the recurrences and insertions just used.
This is the weighted absolute sum argument
of Odd §3, here for successive nested sets.
Even a later scalar carrying odd parity in
an earlier interval must retain that earlier
weight. The recursion below the last cut
requires no further increases.

Extracting the full coefficient in the reading
pays one inverse factor for every interval
where the full $P_b$ has odd pair count. This
extraction includes all products of disconnected
terms. If $e_r=1$ on the interval, exactly one
of the two complementary readings has odd pair
count there. It need not be the same reading on
different intervals. Apply the original
Cauchy–Schwarz inequality on $\chi\,d\mu$ and
sum the assignments with the slot allowance
of Cuts. This gives (1) and (2) with the indicated
losses after choosing the intermediate $\eta$
small enough.

## 3. Projected actions

Apply the short displacement reduction of
Graph §6 and Cuts §3. At distinct release
levels a finer position had an active ancestor
outside the coarser released component.
The recorded separation absorbs the bounded
bump offsets, projected displacements and the
interlevel substitution. Therefore no two
levels exchange a contraction on this part.
The prescribed microscopic coordinates have
the same margin to each successful action.
Contractions within one level remove two
slots each and have no effect on $e_r$.
Resolve all such overlaps with the actual
ordering and individual covers as in Graph.
A component can have several disjoint entries
at one level. Their slots can be counted
together for parity without paying the cover
of their union.

An adjoint that leaves the word as a column
can change the parity. At a level $s$ with
an odd number leaving, reserve one of those
column bounds $C_{\eta,t}m_s^{-5/2+\eta}$
of Cuts §3. It pays the whole possible missing
factor down to $r_0$,
$(m_{r_0}/m_s)^{3/2}$, with room for the
slot costs there. Indeed the discrepancy
between the intended and actual $e_r$ is at
most the number of levels $s\ge r$ with
such an exit. Use this once per such level
and the ordinary column estimate for all
other exits. If an exit is at $N$, its
slot costs are polynomial and the same
argument works. No price of a separately
prescribed column has been used. The kernel
majorants, ordering and degree factors of
Cuts §3 thus give the claimed action bound.
On a long displacement the extra exponent
there allows all omitted gains, whose product
costs at most a fixed power of $M$.

## 4. Two applications

On the purely physical list of Components (2)
all numbers are even and contain only bilinears.
The only possible odd action carries $U$ and
is inserted at its assigned $s_U$. When $U$
is absent there is none. With **no** extra
centered letters, (1) permits the bound
$$
 C_\epsilon(1+y)^C e^{-2\mathcal S} m_*^\epsilon
       \left(m_{r_0}^{7/5}m_{s_U}^{-9/10}\right)^u
                     \prod_{i\in B} m_{s_i}^{-1}.                 \tag{4}
$$
Omit the parenthesis at $u=0$. The product
is over all bilinears on this record including
ones in a number. Each gets its own assigned
level. This estimate allows the same external
factors as Components (2), and one can keep the
degree reserve in that formula. It is useful
even when $U$ is alone at its cut and another
action enters on the very next step.

With **no** $U$ and an odd number of additional
prescribed centered letters at the fine level,
again with only physical bilinears, (2) supplies
$C_\epsilon M^{-3/2+\epsilon}$ after allowing
the $m_{r_0}$ power. This applies even if a
bilinear acts right at one of these letters.
The factor is for the whole odd list taken
together.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
