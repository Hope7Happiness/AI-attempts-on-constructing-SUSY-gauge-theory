# Cancellation of a centered letter against its constant spin reading

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **e235faa079d4ea36cfccf03d59fa24ba11c922bd**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7, pp. 954–955, for the
shared substitutions. Assume the estimates of §§7–16 and
118–120 used in the cited adjoint inputs. Use the selected
massless four-axis antiperiodic SU(2) adjoint Majorana
half-overlap, periodic fundamental links, angle zero,
trivial imposed center, original vacuum and all saturations.
Take the cutoff limit at fixed selected period first.

* [Earlier equations (1)–(5)](overlap_field_equations_dec26.md)
  **03137729b0077af437f84542206828fbeeda1e5b**.
* [Words (1)–(3)](overlap_occupied_words_dec24.md)
  **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**.
* [Chain (2)–(4)](overlap_occupied_chain_dec24.md)
  **c9c0d637e7553f0a75746d932f12cff6a0d4211e**.
* [Spin history §§1–3](overlap_schedule_bands_dec26.md)
  **74bd292239c35addb62e0774ca61a0914f78a452**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Fixed marks §§2–4](overlap_order_marks_dec26.md)
  **8f15ec7cbb92f9f578b34d0b69d17cec24aed34b**.
* [Hybrid (2) and §2](overlap_original_current_hybrid_dec27.md)
  **447ccfffabbbf4103f96167ce1f398de064e2c30**.
* [Transport (1)–(5)](overlap_microscopic_marks_transport_dec26.md)
  **286cb32a18c186b232083936c10b49cb99eee797**.
* [Breaking (1) and Lemma 1](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Linear §§2–3](overlap_division_linear_dec24.md)
  **46cb5a1bb46922831f48fca12c52cc5c390f9c41**.
* [Fields (3)–(5)](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Columns §§1–2](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Spin (1)–(5)](overlap_variation_spin_dec27.md)
  **be65098bb0d708f185babdffaf05aed11c0ffb77**.

## 1. The two input lists

Consider the step $r+1\to r$ on the graph-free marginal of
Spin. Set $j=J_{r+1}$, $L=L_{r+1}$. Keep exactly one slot in
the second source of Transport, denoted there by $\zeta'$.
This slot has an odd ordinary coefficient. It carries one
covector on the spin and adjoint color space. The two spin
transitions on a joint circuit are both antiperiodic.

Use a single distinguished occurrence, at a prescribed child.
Keep the following contributions as separate signed lists.

1. An incoming connected coefficient with this extra slot,
   with the regular and packed entries of the marked recursion.
2. A raw centered letter with the extra slot on the left
   of the incoming ket, as in Spin (5). At an intermediate
   site the local example, in the order of the linear source,
   is $\zeta'{}^T m X$ with a spin matrix $m$ times the color
   identity. Here and below this expression denotes the
   coefficient of that substitution, with the source
   permutation of Spin §2. At the physical start we also
   admit the chain of §4 below.

Thus the second list has the raw ends of Hybrid §2. Between
the two lists take a **sum**, with no matching between the
summands. The step linear in these entries uses the same
ordinary background and the same active projections at output.
A term with an additional physical label coming from another
marked occurrence is estimated separately by Hybrid (2)
and Transport (3). It is excluded from this linear step.

In the Transport norm, with the two moments and six normalized
derivatives there, add the incoming costs of the two lists,
including signs in the tensors but absolute values between
the two costs. Divide this number by $h_{r+1}$ and denote it
by $\|G\|_*$. Divide the output norm by $h_r$. Thus an ordinary
degree $k$ still pays $h_{r+1}^{k-1}$ on input. In particular
no inverse power of the slot weight has been gained for a
single open letter. The comparison of this convention across a
step costs at most two by Step (1).

On the regular short entries at identity take the constant
test of Fields (3) in the one ordinary slot and a constant
covector in the passive slot. Use the ordinary band projection
and the raw chiral restriction at each raw end. Omit the single
factor $h_{r+1}$ in the reading, consistently with the division
above. Transport both colors to the root, and use the same
lift for both spin slots. Sum before taking an absolute value.
The invariant bilinear form of two adjoints is a multiple of
the given color pairing. In coordinates its coefficient on
the spin slots is the matrix $\eta(G)$ determined by the test
$$
                     \zeta'{}^T\eta(G) X .                         \tag{1}
$$
Equivalently take one third of the color trace of each entry.
Every matrix unit occurs. Indeed the raw site letter with
matrix $m$ reads $m$, since the two chiral restrictions at
zero are the identity on the respective components by
Fields §1, also at an intermediate birth. The passive end
has no band projection. The reading and the raw map from
$m$ have bounded norms in these divided units, independent
of $h_{r+1}$. The reading uses no estimate of a sum of
$L^4$ children.

## 2. A step with zero reading

Let $T_r G$ include the substitution of the passive column
with its actual gauge draws. For the output reserves of
Transport §2, before summing the children,
$$
 \begin{split}
       \|T_rG\|_*&\le C_j L^{-4}\|G\|_*,\\
       \eta(G)=0\quad&\Longrightarrow\quad
       \|T_rG\|_*\le C_j L^{-5}\|G\|_* .                            \tag{2}
 \end{split}
$$
Use the same statement at the physical start with the raw
stencil cost. The constants are before the ratio choice,
as in Breaking (1).

The first line is Transport (2). For the second, apply
Transport §3 up to its (5). To see what remains, every
term with another unmarked occurrence, a wave change,
a differentiated path error, an assigned failure or an
omitted length tail has the corresponding gain there.
A nonempty ordinary matching takes out the two end factors
$\sqrt{b_L}/h_{r+1}$ as in Fixed marks §4. Here $b_L$ is
the bound on the matching, with $b_L/h_{r+1}^2\le L^{-j-3}$.
No matching can remove the passive end. For a cover of
size $n$ with $n^3\ge L$ use the spare exponential with
$L^5\le n^{15}$. These bounds pay $L^{-5}$ including the
two possible input lists. In particular a raw letter on a
site with no mask may use the regular ball and the complementary
failed test. On the latter the letter has its value cost,
and the test supplies the flag. A replacement of the
indicator of a smaller support by that of the common ball
keeps its correction on the old support with that test.
This is the common lift of Linear §2 and Columns §2.

The principal term with at least three ordinary open ends
already costs $C_j L^{-7}$ by Transport (5). The term with
one open end has a deterministic fine logarithm of size
$C_j/L$ in the input direction norm of Columns §2. Replacing
the undifferentiated array by its value at identity therefore
costs $C_j/L$ by one derivative along the inner segment
there. If an outer derivative already reaches the input
array use the same $C_j/L$ on one of its directions, bounding
the array at the actual argument when all six orders have
been used. Changes of the axial transports and deviations
from this deterministic row have the weak factors in
Transport §3 and Columns §2, with Gaussian moments and tails
as there. Thus after paying the two open factors
$C_jL^{-3/2}$ and $C_jL^{-5/2}$ all these errors have the
required bound. Only the constant gauge value with two
flat ends remains.

## 3. Differences in the two positions

In the lifted position kernel of the ordinary open end,
Spin history (7) gives the two absolute sums, with a second
moment at the parent of the fine slot,
$$
          C_j L^{-3/2},\qquad C_j L^{-5/2}
             \quad\text{for a first fine difference}.              \tag{3}
$$
Use the full flat sum, including the fine band projection
on a projected input. At a raw end take the indicated
chiral components. In particular at the root the projected
flat column has its value in the fine band as a **function
of fine position**, not necessarily in the constant band
at each position. We account for this distinction below.

For the passive column use the convolution of $m=J_{r+1}-1$
centered probability boxes on the fine lift, multiplied by
$L^{3/2}$ at zero wave. One box has first-difference
absolute sum $2/L$ along each axis, by its two exposed
faces. A different box gives mass $L^{-4}$ on each residue
class modulo $L$. Sum over all coarse output sites by
residue, taking absolute values after differentiating the
first box. The remaining boxes have mass one. The value
and first difference thus have absolute sums at most
$$
          C_j L^{-5/2},\qquad C_j L^{-7/2} .                        \tag{4}
$$
The same bounds with the second moment hold since the
coarse displacement is bounded by $C_j$. The lifts can be
summed with their original signs. A step across a seam
is one fine difference in the lifted frame.

For a slot at fine distance $d\le L$ from the prescribed
child root, replace the corresponding kernel by its value
at that root. Telescope along at most $4d$ fine links,
charging the output moment at the parent of the root.
Its change from the moment in (3) or (4) is bounded by
an absolute factor. For $d>L$ use the value bounds on
both ends of the difference, with
$$
                  (1+d/L)^2\le 4 L^{-1}(1+d)^2.
$$
Use the farthest of the two distances. Equivalently if
that distance exceeds $L$, bound both products by their
value estimates, putting the moment on only one end at
a time. All changes therefore cost $C_jL^{-5}$ times
the input moment.

For clarity about the projection, use the analytic frame
on each fine open band as in Columns §2. On the full flat
sum project the constant column in the fine coordinate
by the **zero-frequency** projection. The difference
from the ordinary projected column at the root is bounded
by the first moment of the fine projection times the
first-difference estimate (3). In fact for the projected
function $e$ and convolution kernel $\Pi$ of that band,
$$
  e(o)-\widehat\Pi(0)e(o)
        =\sum_{\substack{v\\\mathrm{fine\ lift}}}
                      \Pi(o-v)\big(e(v)-e(o)\big).                 \tag{5}
$$
The second moment at the coarse parent is handled by the
same two distance ranges, using the bounded projection
moments of Spin history. For a raw restriction apply the
restriction to (5) for its parent open column, prior to
the restriction. This is the degree-zero instance of the
joint raw and projected test of Columns §2. In particular
the resulting constant spinor tests are the **same**
ones for the old list and the new raw one, with the
chiral restrictions at the latter. The source orders
agree by Linear §2. Restoring the far entries in these
constant tests at the cost just proved, the remaining
term factors through (1). It vanishes when $\eta(G)=0$.
Both lists were kept signed until this cancellation.
This proves (2).

## 4. The microscopic column

In the linear change of the measurement from Spin §1
consider the row of $B_s Dg_N$ at the microscopic start,
where $D$ is the overlap operator there. Anchor it at the
site $o$ of the ordinary $X$, with $g_N$ evaluated at $o$.
The passive end lies at the other end of the column of $D$.
First fix a spin matrix at this root. At flat links on
the infinite lift
$$
       \sum_{\substack{v\\\mathrm{fine\ lift}}} D(v,o)
                                  =\widehat D(0)=0 .               \tag{6}
$$
Indeed the free massless Wilson kernel in the sign at
zero is the negative mass times the chirality matrix.
The two terms of the half-overlap cancel. The sum in (6)
is over the lift, without introducing a zero Fourier
mode on an antiperiodic torus.

Use the blocks of Breaking Lemma 1 for $D$. In the divided
norm the one ordinary slot costs one. The farthest-slot
moment and the passive support add only fixed powers of
one plus the number of blocks to the bound there. The
summed cost is bounded uniformly for the six fixed
derivatives by the exponential in that number, including
the chain cover $e^{C n/b_N}$. To use (6) with the
**short** reading, take all chains through
$\lfloor c b_N\rfloor$ blocks for a sufficiently small
fixed $c>0$. They lift inside one short ball. Longer
chains cost $C e^{-c' b_N}$ in the divided norm. Thus
the actual short reading is bounded by that number.
This argument applies also when the support of a long
chain happens to be short. Equivalently subtract its
actual reading as one raw site letter and keep the
same letter as a separate term. The zero-reading
part has bounded divided size and uses (2) from the
first step. The separate term costs $C e^{-c' b_N}$
in divided size. All indicator corrections keep the
failure estimates of the original step.

The estimates are for one linear occurrence. The mixed
occurrences still have their prescribed hits with the
physical variables, and no assertion of a continuum
limit for growing row coefficients follows from (2).

Signed by OpenAI Codex GPT-6 /root under Li Botao.
