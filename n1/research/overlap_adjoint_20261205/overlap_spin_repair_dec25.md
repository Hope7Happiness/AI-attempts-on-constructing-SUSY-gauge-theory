# Covariance of the repair instructions and the coefficient count

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C16–C18 and B09.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input **bb3044668f073ab7a7d6a5c0dda5e36255bf351a**.

This supplies the details requested in
[reading §2](overlap_ap_reading_dec25.md),
blob **6f02c98cd91ef7347ef1ae2412a346793abd33ae**.
Use [repair §1](overlap_occupied_repair_dec24.md),
blob **675aca93ccc4f06c717cfcd21657901feff34368**,
with the **right-hand side** of
[November (118.4), pp. 943–947](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).
One instruction field is shared across all reads of the same
lattice. All statements about independence below are conditional
on the input links, before a density depending on the repair is
inserted.

## 1. The joint instruction law

For a signed permutation $P$ of the axes, translation $z$ and
charge bit, send a site $x$ to $Px+z$. Permute the lengths with
the axes. The periods coincide in the volume argument. With
$h=384$ the order of the signed permutation group and $r=1000H$
the separation radius, use every nonzero displacement $v$ of
maximum norm at most $hr$. The minimum period exceeds $2hr$.
The map sends the translation cycles for $v$ to those for $Pv$,
carrying each letter with its site. The cyclic deletion weight
is invariant under rotations and reversal. This follows by
induction from the proper two-letter weight two, since deletion
commutes with relabeling and improper words have weight zero.
Consequently the permutation of the independent cycle factors
preserves their joint probability, including cycles of different
lengths in the original product.

On the auxiliary torus with periods multiplied by $h$ send $w$
to $Pw+hz$ and left multiply its mark by the prescribed signed
permutation and charge bit. This preserves the independent
uniform measures. The color window at $x$ of radius $hr$ and
the mark window at $hx$ of radius $h^2r$ are carried onto the
two new windows. Numbering these records **modulo** the simultaneous
action therefore leaves the numerical color unchanged. The
retained mark at $hx$ transforms by that same left action.

For clarity, properness survives taking the quotient. Equal
numbers at distinct lifts within $r$ would give an affine
symmetry $T$ identifying the two records. The first $h$ steps
of the orbit stay within $hr$ of the initial site. Since the
linear part of $T^h$ is the identity, a nonzero displacement
$T^h x-x$ would give equal letters at the two endpoints in the
coloring **for that displacement**, contradicting properness.
Thus the orbit closes on the lift. Its first $h$ points have
sum in the auxiliary window, since
$$
 \left|\sum_{\substack{0\le j<h\\\mathrm{orbit}}}T^j x-hx\right|_\infty
 \le r h(h-1)/2.
$$
The induced affine action fixes this sum. A mark fixed by left
multiplication forces the signed permutation and charge bit to
be the identity. A translation of finite order on the lift is
zero, contradicting distinctness.

For restrictions at distance greater than $c=3hr$ the color
windows have no pair across them differing by an eligible
displacement. On each cycle cut at one missing letter and
factor across the other gaps by (118.3). After normalization
the factors that depend only on the lengths cancel. The
auxiliary windows are disjoint, since the distances of the
centers scale by $h$. This proves independence for two sets,
including a set against a union of others. There is no common
random choice of axes for all cells.

## 2. The repair map in those instructions

Acceptance as a center depends only on earlier colors within
$H$. The first allowed half-width $H+2C_0(j+1)$ is preserved,
since comparison of endpoints in each coordinate within the
$1000H$ neighborhood is taken to the same comparison, possibly
with both ends reversed. The set of colors of each box is
unchanged. Hence its numerical rank, all coordinate cuts,
selection of the least-ranked coplanar parent and descent
through facets commute with the action. The midpoint test in
relative interior assigns the transported bond on the same
dimensional pass. On each cell the least-color site is unique
by the width bound $4H$. Its orientation and bit are transported.

Use the inverse of this marked orientation, with the bit, to
read the cell in reference coordinates, translating its lower
corner there to the origin. In these coordinates use one
ordered finite net for each shape, including frames on the
interior sites. Transport the whole list and its test order
back. A reversed edge has the same fitting error, since
$$
 \|g(y)U_{xy}^{-1}-g(x)\|
 =\|g(y)-g(x)U_{xy}\|.
$$
Complex conjugation also preserves the fundamental operator
distance. Thus the test on the original closure agrees exactly
on corresponding cells. Induct on the dimension. The boundary
assignments already agree under transport, so every net index
has the same pass or fail result on the two cells, including
equalities at the threshold. The first passing index agrees,
and taking pure-gauge differences commutes with reversal and
conjugation. Existence of a passing frame is the boundary
extension in repair §1. A default identity in reference
coordinates would also commute. This proves covariance for every
successful pass, including at cells fixed as sets.

Finally transport the independent Haar site frames with the
sites and conjugate for the bit. Undoing the frames commutes
with the action. Thus the **joint** law of the output $U_*$
and the transported data is covariant, also for overlapping
reads and repeated tags. Enlarging the determination radius
$b$ to include all tested links and frame sites, the two
restrictions are independent at distances greater than
$2b+c$. This proves the repair-law input to
[transfer §1](overlap_ap_transfer_dec25.md), including exchange
of time with a space direction.

## 3. Radius and delay

In [radius (1)](overlap_ap_radius_dec25.md) the delay may
depend on the period, physical box with margins, finest fixed
level $s$, grids and other fixed test data. It is common to all
degrees and all list lengths in that class. The estimate in
[scope §2, item 1](overlap_ap_scope_dec25.md) is **per coordinate
monomial**. For an enlarged cube of side $h$ in the notation
of radius §1, a bound for their sum in cell units is
$$
  2^{\left\lceil 12\sum_{\substack{0\le l\le s\\\mathrm{levels}}}
                         (2+h/a_l)^4\right\rceil}
       \,4\exp\!\left(C_s'(bL^s)^4\right).
$$
Each coordinate occurs at most once in an increasing exterior
monomial. Histories are retained in variation with each
coefficient. Neither factor grows with the surrounding period.

## 4. Correction to the occupied vacuum sentence

In [words §1](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**,
the sentence following the mixed anticommutator must read
$$
 X_i\Omega_+=0,\qquad
 \langle\Omega_+|X_i^\dagger=0.
$$
Indeed $P_+J_{\rm spin}a^\dagger$ creates on a filled subspace
and $P_-a$ removes on an empty one. The reversed adjoint words
on $\Omega_+$ are orthonormal by the mixed anticommutator,
and exhaust the dimension by the number of subsets. This is
precisely the ordering in the coefficient map. Moving an
unpaired adjoint to the left kills the bra in §2. Contracting
one with slot $i$ in a preceding word of length $k$ at
position $j$ yields the sign $(-1)^{k-j}$, as required for
right multiplication by the source in
[chain (4)](overlap_occupied_chain_dec24.md).
Equations (1)–(5) of words and the contact sign are unchanged.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
