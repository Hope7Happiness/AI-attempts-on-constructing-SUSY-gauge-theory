# Joint Wilson graph densities and local polynomials of unbounded total degree

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18, D01 and D02. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Graph densities (1)–(4)](wilson_graph_density_dec12.md)
**bb9266f8fd9d0840944d2f87ed7c26437f685107**.
[Local scalar reflections (1)–(7)](wilson_random_reflections_dec12.md)
**ce08a3bb55da57838fadb77aa0df11cd6af9d122**.
[Open-color reflections (2)–(6)](wilson_straight_reflections_dec12.md)
**8b404a343d266089f6e4c6ea94e46aa2565d848e**.
[Shifted second moment (2)](wilson_many_line_dec12.md)
**1c3c04887a561cae7a6aac684468a886ec187fbb**.

## 1. Local insertions can touch any of the edges

Take every spin in the original signed law of the graph
proof, $m\in J\Subset(-1,\infty)$, $V=N^4$ for any
integer $N$ large enough, $\beta/\log N$ in a compact
positive interval. Keep its $h$ ordered deterministic
unit or smaller site rows and $a$ straight segments
with no repeated bonds in their union. Multiply
by $k$ local polynomials $P_i$ of norm at most one
as in the scalar reflection proof. Thus the link
cube radius and polynomial degree per factor are
fixed. Of these, $l$ are distinguished, with fixed
bounded multiplicity per center, and satisfy
$|P_i|\le D\sum_{f\ \mathrm{in\ cube}} E_f$ for the
fundamental face deficits $E_f$. The ordinary
factors have no multiplicity bound. The polynomials
may use **any** of the bonds in the segments.

For each fixed $\epsilon>0$, (1) of the graph proof
holds for this new measure $\nu$ in $Z_4$ units, with
the common factor $(C\sqrt\beta)^h$ replaced by

$$
             \boxed{(C\sqrt\beta)^h e^{\epsilon k}\beta^{-l/4}.}     \tag{1}
$$

The constants including the long-edge threshold may
depend on these fixed choices. There is no bound on
$k,h,a$ depending on the constants. In particular the
price allowed per ordinary local factor can be made
arbitrarily close to one, independently of the length
of the graph. This is used for the small remainder
of a polynomial inverse.

## 2. Pure moments local to the distinguished factors

Write $\mathbb E_{\rm g}$ for the pure Wilson probability.
For any fixed $D'>0$ use the nonnegative gauge-invariant
functions on the distinguished cubes

$$
       T_i=\min\left(1,D'\left(\beta^{-1}+
                         \sum_{f\ \mathrm{in\ cube}} E_f\right)\right).
$$

For sufficiently large $N$,

$$
        \left(\mathbb E_{\rm g}
                \prod_{i\ \mathrm{distinguished}} T_i^2
                    \right)^{1/2}\le \beta^{-l/2}.                    \tag{2}
$$

To see this, use the [pure reflection inequality, §3](wilson_disjoint_marks_dec12.md)
on the product, dropping all cubes meeting either cut
plane at each step by $T_i\le1$. The other cubes
are retained twice or discarded, with the fair choice
of side for the log bound. The reflected factors have
the same form and still bounded multiplicity, since
each retained cube misses both planes. Make
$\lceil N/D_0\rceil$ independent cuts on each axis
with $D_0$ a large fixed integer. The survival and
image bounds (5)–(7) of the local scalar proof give

$$
     \mathbb E l'\ge 3l/4,\qquad
          \Pr(l'>0)\le C_{D_0} l/V ,
$$

where $l'$ counts remaining factors with multiplicity.
The second estimate uses only their original centers.
If a face occurs in at most $M$ surviving cubes, use
$M\ge1$ fixed and
$(1+t)^2\le C_M e^{t/(2M)}$ for $t\ge0$ with
$t=\beta\sum_{f\ \mathrm{in\ cube}} E_f$.
Thus on nonempty leaves the product is bounded by

$$
    (C/\beta)^{2l'}\exp\left(\frac{\beta}{2}
                                     \sum_{f\ \mathrm{faces}}E_f\right).
$$

The expectation of the exponential is at most $2^{9V}$
by [the pure comparison used in §2](wilson_random_reflections_dec12.md).
Empty leaves cost one. Averaging the resulting logarithms
and taking the square root gives a log bound
$-(3l/4)\log\beta+C_{D_0}l$, proving (2).
This argument uses just the pure comparison on arbitrary
periods and the pure gauge cuts, with no subpole input.

## 3. A terminal estimate even with imaginary bonds

Apply the [angular substitution (2)](wilson_weighted_lines_dec12.md)
to the designated segments at a terminal integral,
with shift $i\kappa/\beta$, $\kappa>0$ fixed sufficiently
small. Here the designated segments have bonds
used once each among **transports**. Their overlap
with $P_i$ is allowed. The unchanged links and
the old real prefixes enter the substitution.
Each normalized polynomial obeys at the shifted links

$$
       |P_i(U(i\kappa/\beta))|\le
        \begin{cases}
             1+C/\beta,&\text{ordinary},\\
             (1+C/\beta)T_i,&\text{distinguished}.
        \end{cases}
$$

Indeed its difference from the value at the real
links costs at most $C/\beta$, by finite-dimensional
norm equivalence on the fixed restriction space.
Use a finite monomial basis and the polynomial
continuation of the quaternion coordinates on the
complexified group. Its derivatives along all the
selected real generators followed by the short
imaginary segment are bounded on this fixed cube.
Combine the unit bound with the distinguished
bound at the real links and take $D'$ sufficiently
large. This also applies to reflected and conjugated
polynomials by continuing from their real values.

Take out each unselected trace dimension and use
the angular proof for the selected matrix entries.
Use Cauchy–Schwarz with (2) on the remaining scalar
modulus and the shifted second moment on the clipped
fermion product at floor $\beta^{-1}$. For terminal
counts $k',h',l'$ the log bound in $Z_4$ units,
apart from trace dimensions, is

$$
 C_J V s +\tfrac12 h'\log\beta+Ck'/\beta
       -\tfrac12 l'\log\beta+
 \sum_{j\ \mathrm{protected}}\left(
                  \log d_j-c_1 L_j l_j/\beta\right),                 \tag{3}
$$

where $s=\beta^{-221/220}$, $l_j$ is the segment's
spin label, $d_j=l_j+1$ and $L_j$ its length.
Indeed the plaquette cost is quadratic in $\kappa$
and the gain linear, as in the angular proof. The
empty protection case uses the same estimates at
zero shift. A completely empty word at all-antiperiodic
spin needs no $C_J V s$ term.

## 4. The same reflection cuts for scalars and matrices

Here are the changes to the proof of (2)–(4) for
graph densities. Run both the scalar and the
open-color gluing calculations in each cut.
First expand every touched intact scalar polynomial
according to §3 of the local scalar proof. Keep a
sum of products of unit-bounded factors in the two
halves, at fixed coefficient cost per touched cube.
An already elementary quaternion factor on a crossing
link similarly gives one linear factor on each half.
For **each** expansion term the matrix factors still
have their free cut colors. Apply the Hilbert–Schmidt
bound (2) of the open-color proof to the direct sum
over these colors, with the scalar factors in the
slabs. The cut-color contractions rejoin every
transport on a shared midpoint as a function of
the same product $g h^{-1}$ or its inverse, in
the corresponding orientation. Keeping one half,
say $h$, as an auxiliary variable now turns each
linear factor on the other half into a linear
function of the product of norm at most one.
The factors depending on $h$ alone cost at most
one. Take the supremum over this auxiliary Haar
variable **after** rejoining colors. Thus even on
a common bond the scalar calculation adds no
dimension cost. The inequalities for intact factors,
elementary factors, source rows, total lengths,
traces and protected matrix entries all persist.
Only scalar factors are allowed to touch a protected
entry's interior bonds.

Choose a large fixed integer $D_1$.
For a bound with **no** protection make
$\lceil N/D_1\rceil$ cuts in each axis. This still
ends in four-antiperiodic spin. The image bound
of the cited proofs gives nonemptiness probability
at most $C_{D_1}(k+h+\Lambda)/V$, where $\Lambda$
is the total nontrivial transport length. Apply
(3) on nonempty leaves, using terminal dimensions
only for traces. This costs at most
$C_{D_1}s(k+h+\Lambda)$ for the volume term.

For a bound with protection at common length $p$
use the schedule of §4 of the open-color proof with
its fixed integer chosen at least $\max(40,D_1)$.
If protection survives, apply (3) immediately.
As before, the surviving labels have mean at least
one eighth of the initial designated sum $B$ and
the probability of any survival is at most
$C_{D_1} p a_{\rm des}/V$ with $a_{\rm des}$ the
initial designated count. Here one may fix the
schedule integer equal to $\max(40,D_1)$.
Thus the $C_J V s$ term costs at most
$C_{D_1} s\Lambda$. On failure add the preceding
unprotected run, only on that branch. Its volume
cost is averaged with the actual current counts.
The expectations of rows and lengths are unchanged
at each cut, and the expected scalar count is at
most $C k$ by the estimates just below. Nonnegative
counts on the failure branch are bounded in mean
by the unrestricted expectations. This gives again
at most $C_{D_1}s(k+h+\Lambda)$ for the combined
volume cost.

There are at most $8\lceil N/D_1\rceil$ steps along
any branch. Thus for either procedure the expected
number of first scalar expansions is at most
$C k/D_1$, by the conditional $C/N$ probability
of touching a fixed intact cube and the mean count
at most $k$. Each first expansion produces a bounded
number of elementary factors. The subsequent mean
count per existing elementary factor is one or less
and its probability of recutting is at most $2/N$.
Consequently the expected total log expansion cost
is at most $C k/D_1$, the expected terminal scalar
count at most $k+Ck/D_1$, and the expected intact
distinguished count at least $(1-C/D_1)l$. These
bounds also follow by filling stopped branches with
identity steps. The constants in this paragraph
do not grow with $D_1$. The remaining row price
after changing axes at most eight times is
$h\log(C\sqrt\beta)$.

Choose $D_1$ so the first log cost is below
$\epsilon k/3$ for $k>0$ and distinguished retention
at least $3/4$. Then $Ck'/\beta$ in (3) and the
$k$ part of the volume cost in expectation are
together bounded by $2\epsilon k/3$ eventually.
The $h$ part is absorbed in $C^h$ and the $\Lambda$
part has the same order as in the graph proof.
The distinguished log gain is at least
$(3l/8)\log\beta$, of which $(l/4)\log\beta$ suffices.

In the unit-bond run retain $\log d_j$ from (3)
once per surviving protected copy as in the graph
proof. In the long-piece run absorb it in the
length gain by increasing the fixed threshold.
The bound on final trace dimensions is unchanged.
This proves (2) and (3) of the graph proof with
the common change (1), hence also its (4) and
Fourier summation by the same geometric mean.
The zero Fourier coefficient uses the unprotected
calculation with $\Lambda=0$. All constants are
chosen before summing labels.

[Exact checks](check_wilson_graph_insertions_dec12.py)
test joint gluing, shared linear factors, preservation
of center multiplicity and the scalar gain. The
proof gives an integrated source estimate in $Z_4$
units. A transfer to another denominator or an
infinite inverse expansion must verify the corresponding
spin or convergence hypotheses.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
