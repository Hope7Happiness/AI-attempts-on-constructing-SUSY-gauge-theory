# One surviving hit cluster with physical tests meeting its translation region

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

* [Registry (4)](overlap_collision_registry_dec28.md)
  **83d1e2117f7a077d4a060be1e04f6446dfe6a533**.
* [Numbers §2](overlap_collision_numbers_dec28.md)
  **14a67341612bd4fc85a2af28399f8f97ed5a08b6**.
* [Components §§1–4](overlap_collision_components_dec28.md)
  **c697c894154226ce3ce0fb7cf79ad6b6e4ef0ced**.
* [Parity (1)–(4)](overlap_collision_parity_dec28.md)
  **be7104b94ba2f0e395163d7a4281e9b13b0cdd86**.
* [Terminals §§1–4](overlap_collision_terminals_dec28.md)
  **d68eb15dcf4a7dc647e71e778c2013fb599f8c3e**.
* [Cell (1)–(3)](overlap_collision_orbit_dec28.md)
  **c9c2336e1a2e414f79ea107b0c6085b9b06830f0**.
* [Even §§1,4–5](overlap_hybrid_even_dec28.md)
  **41c05932a0cf7503a6a5499716e6e90a68e082d1**.
* [Projection §§1–6](overlap_cubic_projection_dec28.md)
  **4c37fdd332e5340d13ac04b75fa64ee323406e7e**.
* [Passage (1)–(7)](overlap_cubic_passage_dec28.md)
  **af52ab3b401a56e53af33e5457dde214489bd8ca**.
* [Short (1)–(4)](overlap_cubic_short_dec28.md)
  **e44c2132bbd31df088fb26b9d04b30f0141cb7b9**.
* [Count (2)–(5)](overlap_cubic_count_dec28.md)
  **754ab821fb82ba63845a55dbcbf29566f809fd5d**.
* [Hits §§2–4](overlap_equation_hits_dec27.md)
  **aaa6602a288cf37a07038f4ee8e9718a9e2f71b0**.
* [Local cubic §§3–4](overlap_local_cubic_rows_dec28.md)
  **79cf508da1577186b163aab2caf39d550ecbc2d9**.
* [Cuts (1)–(4)](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.

## 1. The one translated group

Use Terminals §1 **after** the geometric
projection of Projection §§1–6, including
the single exterior Haar reading. Here
we prove the required estimate on its
remaining local factors. There is exactly
one hit cubic at $U$. It has two or three
transported hits, with or without the extra
local hit of Even §1. Denote the count of
remaining centered slots there by $p=0,1$.
No further terminal is present. Hold the
positions of all scalar pairs and gauge
windows fixed with their original budgets,
including the stated exclusions of Projection
from the smaller windows. The other physical
positions are **only** unshifted bilinears
with the original product, allowed to overlap
each other and the translated hit. Keep the
actual numerical factors on the complement.

Integrate with the actual observation $A$,
including the full exterior output there.
Define $H=\lceil\sqrt y\rceil$,
$h_c=\lceil y^{4/3}\rceil$ and use the
chain and terminal tail lengths of Passage
§1. Use the longer truncations of Terminals
before making the following replacements.

* Discard the part with a chain above $H$,
  or a surviving tree tail at least $h_c$
  at the shorter chains.
* On the rest discard the one-slot singlet.
  Replace a fully shifted singlet by its
  **actual unmarked mean** in the original
  vacuum, before integrating the other
  insertions, including the smaller windows.

Write $\nu$ and $\nu'$ for the sums on these
good placements before and after the replacements.
Then after the original root and kernel sums,
$$
               \boxed{\|\nu-\nu'\|_{\rm TV}
                             \le C e^{-c y^{1/20}} .}             \tag{1}
$$
This also holds after the scalar and gauge
site sums with the absolute budgets of
Terminals and fixed polynomial costs in $y$.
It concerns solely the local replacements.
There is no assertion about the size of an
unprojected integral at a discarded geometry.

As in Even §§4–5 and Local cubic §§3–4
the third local shift, if used, has its
own polynomially bounded Borel stencil
on this same group, carries the power of
the third hit and leaves no centered slot.
Keep its actual columns and spin tensor.
The site normalization after the root sum
with divisor $V_N=(d/a)^4$ costs at most
$C (1+y)^C M^{3p/2}$ times the summable
grouped chain bounds of Count and Hits.
All estimates below allow that polynomial
factor. The phases are kept before taking
norms.

## 2. Long chains and late records

First work on the physical sublist with
$e^{-C_B}$ of Registry. Use Components
with the whole translated cluster among
the fixed windows, the ancestor of its
center as in Cell §1 and the remaining
letter counted separately if $p=1$.
The other windows retain their specified
positions. For the fully shifted case we
can use exactly the same numerical search
on a term in which its unmarked mean
has already been inserted. This keeps the
same indices, including the discarded
window, for eligibility. No eligibility
condition is imposed on the raw positions
of the bilinears after integration.

Use $s$ for the largest level, $r_0$ on
the empty list, and $k$ for total regular
degree. Include every numerical term and
every terminal when determining $s$.
For a pattern of levels, after enumerating
the records and the terms of the actions,
the averaged bound before the root price is
$$
   C M^{-3p/2} \exp(C y^{1/100})
       m_s^{1/10}\prod_{i\in B}m_{s_i}^{-1},                       \tag{2}
$$
with the option to keep $2^{-k}$ inside
the sum and with separate arbitrary-power
errors. This is Cell (1) at $p=1$. At $p=0$
use Parity (4) and Components (2)–(3)
at fixed translations and sum. The current
estimate uses no selected physical block
in Cuts (4). In particular there is no
need to keep the bilinears out of the
translation region.

The tail above $H$ has the summable
factor $C e^{-cH}$ by Hits §2, at fixed
offsets with the same uniform majorants
as in Passage §2. These estimates need
no sum over individual choices of the
tree paths at a translation. Their entries
have bounded norm. For $m_s>\exp(y^{1/20})$
at least one factor in (2) pays
$m_s^{-1}$. This includes any record
reaching $N$. The empty list has
$m_{r_0}^{1/10}\le\exp(C y^{1/100})$.
For $k>y^{1/20}$ use the spare degree
factor. The power of $M$ in (2) pays
for the whole root sum. These three costs
therefore fit (1), also on the part with
the short singlet replaced by its mean.
For that replacement the mean of the
normalized multiplier is at most its
initial polynomial bound. In the
remaining estimates we may thus restrict
to records with
$$
          m_s\le\exp(y^{1/20}),\qquad k\le y^{1/20}.                \tag{3}
$$
In the short argument we will only need
the level restriction, so there we drop
the high degrees on neither side.

## 3. A tail used only once

Suppose all chains are through $H$ and a
tree tail survives with length at least $h_c$.
Use the once traversed branch and the
segment choices of Passage §4. All kernels
and the possible local stencil fit the
excluded balls there and all smaller
gauge sites are at least $M^{2/3}$ away
in fine units, by the stated exclusions.
The exterior reading is on separate
Haar variables. Fix the relative offsets,
the polynomially many pattern and residue
data of Passage, **one cell at $s$**, and
a numerical record there as in Cell §2.
Thus the pure actions from the bilinears,
the grouped localized test arguments and
all inspections are fixed throughout this
cell. A further deterministic geometry
test just restricts the subset of translations.

At a numerical choice of the regular
monomials use the reordering and substitution
of Passage §5 to the common level $s$.
Eligibility at the release of every component
excluded the cluster with the margin of
Components §2. This is just the margin
required for no contraction with the fine
slot at the retained short displacements in
Parity §3. Internal contractions among
coarse actions use only the actual columns
between their levels. All such action
coefficients, numerical terms, inspections,
coarse columns and later choices are held
fixed under the fine variations of Passage.
In particular one never differentiates a
localized bump condition, a coefficient
at a clean level, or the singular local
stencil at the root. Large displacements
have the separate negligible error of
Parity. The expansion to a coarse list
$J$ uses at most $k$ coordinates and
costs $\exp(C y^{1/10})$ by (3) and
Passage §5. If there is no surviving
coordinate, use the empty list in that
argument.

Apply Passage (7) with $r=1$, $l=s$ there.
Its estimates (4)–(6) on the state and
its actual columns allow arbitrary positions
of $J$. They need separation between different
**fine** groups, vacuous here. In particular
a derivative on the column of a $J$ row
is included, even if the row lies over a
selected segment. Its column price (5)
there pays for a possible missing odd gain.
The test on the other fields can depend
on the translation. Thus before the root
price and the bounds on the coefficients
the sum of moduli of integrals on this
cell with divisor $V_N$ is bounded by
$$
       C M^{-3p/2}\exp(-c y^{1/5}\log y).                           \tag{4}
$$
This is a bound **per cell**, with no
cell-volume gain needed.

Take the geometric mean with the first
monomial estimate, before the coefficient
sums, on precisely this set of translations.
For $p=1$ use Cell §§2–4 through the end
of a single cell, for $p=0$ the unselected
estimate of Cuts (4). They bound the same
sum also when (4) has deterministic tests,
by allowing tests of norm one and using
the absolute bound. Both have the power
$M^{-3p/2}$ and carry $e^{-2\mathcal S}$.
One can drop the cell volume in them.

After interpolation the cover and slot
weights required for the sum of the
coefficients fit those of Components (2),
up to fixed polynomial losses per slot
as in Passage §5. We still have
$e^{-\mathcal S}$ to pay (3) of Components.
The cost from (3) above, including the
number $C_d m_s^4$ of cells and all slow
losses, is at most $\exp(C y^{1/10})$
in addition to the power of $M$ and the
square root of the decay in (4).
The grouped kernel sums and the restored
root prices therefore give (1) on this
part. In particular a record ending at
a level with $m_s$ of order $M$ was
never charged one copy of (4) per cell.

## 4. The short part

Use the early records of §2 with no
degree restriction and work at a fixed
translation. The singlet must be compared
**before** taking the absolute estimate
on the resulting actions. For such a
record each physical argument is assigned
to a bump of radius $C a_{s_i}$ with
distance at least $(D-C)a_{s_i}$ from
the singlet center. Here $D$ is the
exclusion parameter of Components.
Indeed all the components have been
released, and the search retained the
singlet window. This statement applies
to the argument of every physical term
in the localized test, including on
a restricted complement of a numerical
term. It does not require any bound on
the physical distance in the original
profiles.

At any of the extra inspection levels $j$
of Short (2),
$$
 M^{1/2}\le H_j\le M^{3/5},
 \qquad
       m_j/m_{s_i}\ge M^{2/5}\exp(-y^{1/20}).
$$
Hence the preceding margin in $j$ units
beats every polynomial in $y$, including
the fixed ancestor errors and support
thickenings. The smaller gauge windows
have at least the margin of Short §3.
All the original inspections on this
record are strictly coarser than these
new levels. Perform the split of Short
§3 at the singlet, one prescribed window
per tested level. Its terminal failure
error permits the full polynomial count
in $M$ of physical placements, histories
of site choices and numerical terms as
in Components §2. The same split is used
on both sides when subtracting a mean.

Use the signed comparisons in decreasing
order of level, first at the new success.
The isolated linear coefficient is exactly
the singlet of Short §§2–3 with the first
push of Local cubic §4 for a local cohit.
Its number, if present, and the projected
regular action at the cut retain the
prescribed position. At the subsequent
bilinear comparisons use Components §§3–4.
For precision, the new inspection sites
project inside the retained window, up
to its polynomial thickening. The action
has polynomial radius in units $a_j$
and its origin projects there too.
At the coarser comparisons all these
terms obey the recorded exclusion as in
the simultaneous comparisons of Short
§3. The spare exponent estimates for
joining two groups at a release use only
the respective margins at the cut and
finer levels. At the fine comparison the
gap just proved supplies them, and at a
bilinear cut the original $D,D_1$ supply
them. Exceptional and long actions have
the same negligible errors. The extra
fine inspections are outside the vacuum
logarithms and none has been added to
their definitions.

Use the unselected block estimate of Cuts
on the resulting actions including the
new one. With the site factors removed,
Short (3) costs at most
$C_\epsilon M^{-7/4+\epsilon}$ for the
one-slot singlet. For a fully shifted
singlet subtract its unmarked mean on
the same record. A remaining term has
either a regular action or the numerical
difference of Short (4), with cost
$C_\epsilon M^{-3/2+\epsilon}$. These
are total costs over anchors with the
required cover reserve. All other
indicators can be bounded by one apart
from the original failure demands.
The count in Components (3) is thus
paid as before, and the possible new
success levels have polynomial count.
Components (2) on the other coefficients
costs $C_\eta M^\eta$ for every $\eta>0$.
The root price now leaves
$C_\epsilon M^{-1/4+\epsilon}$ at $p=1$
and $C_\epsilon M^{-3/2+\epsilon}$ at
$p=0$ on these records.

Combine with the omitted records in §2,
keeping the mean on the same partition
at $p=0$. The result there is the mean
times the original unrestricted remaining
physical sum at the fixed translation
and smaller positions. Sum all allowed
translations and restore $e^{C_B-d_B}$
on the original smooth profiles, using
Numbers §2 on every sublist. This proves
(1). Restoring the auxiliary geometric
exclusions and integrating the smaller
gauge averages remain separate operations.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
