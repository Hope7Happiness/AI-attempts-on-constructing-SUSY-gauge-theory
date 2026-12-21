# Vanishing of the full Wilson breaking on spatial trees at the original joint limit

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana E07, D03,
C14 and E10. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. The two remaining readings

Use [diagonal power §§1–2](wilson_diagonal_power_dec21.md)
at **29b4f587dbe5aa7ec6fb12fdb00820344aadc66b**, including all
the source restrictions in that statement. Use
[the adjacent path §§1–4](wilson_adjacent_path_dec21.md)
as clarified at **f546769d9d5ecb7589122fd53d845cd98e22abf1**.
The mass may move anywhere in $|m|\le1/2592$.
Keep the original signed integral on $N^4$, $Z_1$ with
periodic gauge and spatial spin, antiperiodic time, negative
Majorana exponent, charge divisor, $\beta=4/g^2=4\log N$,
$a=(36\cdot3^j)^{-1}$, $L=3^s$, $N=L/a$, $L\ge4R+4$.
For the translated ternary trees of side $b\le C_0/a$ retain
all deterministic covectors, all coincidences and the joint
equation subtraction. Use the compact smooth tests of
[tree Ward §1](wilson_tree_ward_dec21.md), with its seminorm
$\mathcal T$ on the original variables. There are no further
insertions.

For every fixed $k,l$, on the original simultaneous sequence
$s=j$ the complete one-breaking reading satisfies
$$
            \boxed{|\mathcal B(\Phi)|\le o(1)\mathcal T(\Phi).}       \tag{1}
$$
More precisely take $l=k+1$, $k\ge1$, with $\mathcal B_1$
the original one-partner term and $\mathcal D_a$ its
undifferentiated restriction as in diagonal power (1).
For any sufficiently small fixed $\epsilon>0$ there are
$c>0$ and a fixed $D$ such that for $0\le s\le A j$ at
fixed $A\ge1$,
$$
 \boxed{\begin{aligned}
 |\mathcal B_1(\Phi)|+|\mathcal D_a(\Phi)|
 \le C\beta^D \mathcal T(\Phi)\big[
    &N^\epsilon(a^{1/2}+a^{-1}N^{-7/8})\\
    &+N^{-c}(1+a^{-1}N^{-1/2})\big].
 \end{aligned}}                                                     \tag{2}
$$
Here $c$ can depend on $\epsilon$. At $s=j$, $a^{-1}=6\sqrt N$.
Thus any sufficiently small $\epsilon<1/4$ works. The other
terms of (1) follow from [edge contact (1)](wilson_edge_contact_dec21.md)
at **36242b78c3725d2ec12b3c8c3c99ff5b175afa76**.
The estimate also works for $j\le s\le Aj$ by taking
$\epsilon<1/(2(1+A))$. It does not by itself give (1) at
fixed physical volume.

## 2. One common column and one localized error

Follow diagonal power §2 through the reduction to one central
time $t$ with neighbors on just one side at a time. This includes
the temporal integration by parts for the outer leaf, with its
magnetic and hopping terms. Fix the other mixed partners,
Fourier mode, time and one of the bounded number of local
templates. There is one forced site $y$ on the central slice.
There are two ordinary rows on that slice, with deterministic
coefficients bounded by $C a^{3/2}$ before transport. Both
sites must belong to the same $b$-cube as $y$. The remaining
sum has weight at most $C a^3$ per $y$, with overall $a^{-1}$
after averaging the time, by diagonal power (2).
We suppress fixed powers of $\beta$ in intermediate bounds,
including $1/g$ and counts of sizes, absorbing them in
$\beta^D$ in (2).

In [the one-step identity (2)](wilson_adjacent_polynomial_dec21.md)
at **b8f14dc898c73b9f4e04be77892b9c2a38876fa3** use the
orientation with the neighbor on the right, taking the
adjoint of the whole reading if needed. Use the lifted columns
$\Phi_j=W Y_j/\sqrt{\lambda_j}$ of adjacent path §2, with
their weighted norm $\|\cdot\|_{\rm th}$, denoting the whole
column by $\Phi_*$ to distinguish the test. It has norm one.
For every restriction of the two profiles to deterministic
sets, the matrix element takes the form
$$
      (\Phi_*,\,M_y [\,\mathcal P_y\Phi_*+E_y\,])_{\rm th},
                      \qquad \|E_y\|_{\rm th}\le C N^{-c}.          \tag{3}
$$
Here $M_y$ is the joint relative central multiplication from
[the spatial lift (1)](wilson_thermal_lift_dec20.md)
at **a07b01aab1667d8b1ae3e366500b565050f3fda5**.
It includes the path to $y$ and has norm at most a constant
times the two row norms. Open components in the fixed
static tensor can be treated separately. The lift depends
on the central spatial links only through the explicit
coefficients of the insertions. The auxiliary links are
independent coordinates.

In detail, write the neighboring insertion as $A B$ as
in adjacent path §3. The right column before approximation
has entries $W K A K^{-1}Y_j/\sqrt{\lambda_j}$. Both temporal
Gauss projections are understood in the inherited sectors.
Neumann truncation in that section leaves an error in
$\|B^{-1/2}A B^{1/2}\|$ of at most $C e^{-c_0 s'}$ at
order $s'$. This is also a column error up to a constant.
Indeed use spatial eigenbases for $B^{1/2}K B^{1/2}$ in
the two sectors, with the isometry $W B^{-1/2}$ on the
output. The right column in these bases has entries
$(\lambda_i/\lambda_j)(B^{-1/2} A B^{1/2})_{ij}$ since
$K^{-1}Y_j=B Y_j/\lambda_j$. For a difference $H$ of
the relative matrices, Hölder gives
$$
 \sum_{i,j\ {\rm states}}w_j(\lambda_i/\lambda_j)^2 |H_{ij}|^2
       \le (\tau_R/\tau_1)^2 \|H\|^2 .
$$
Use powers $1-2/N,2/N$ of the input and output thermal
probabilities and the column and row square sums. The
ratio is bounded by [critical products (1)](wilson_critical_products_dec21.md)
at **e1dc7adcd7354f623292858a175ddbafae19699e**.

Use adjacent path §3 with Taylor order $r=\lfloor\theta\beta\rfloor$
and $s'=\lfloor\zeta\beta\rfloor$. Its one-step bound (1)
is already in column norm since $W^\dagger W=B$. Thus (3)
holds with $\mathcal P_y$ the ordered polynomial conjugated
through $W$ and with $\zeta$ small after $\theta$.
For a central insertion alone use identity and zero error.
Crucially, the error depends on the neighboring template
and $y$, **independently of the origin of the tree and of
all ordinary profiles**. Keep the root contraction, all
transport to the central root and all deterministic tests
on the left of the right column. One may take the finitely
many local coordinate components after forming the covariant
map into the full static tensor. Translation of all original
spatial data preserves the reading. Thus the same finite
list of right columns at each translated $y$ suffices.

Fix any collection of disjoint straight blocks of bonds and
use one of the prefix circles of
[spatial path §§2,5](wilson_thermal_path_dec20.md)
at **2bcde819154a86d15390a706eab59620652c1d04** on each.
For any joint frequency projection $P$ using only blocks
disjoint from a ball of radius $2\beta$ about $y$ we have
$$
  \|P\mathcal P_y\Phi_*\|_{\rm th}
                    \le C N^\epsilon \|P\Phi_*\|_{\rm th}^{7/8}.    \tag{4}
$$
Indeed all multipliers and differentiated bonds are local
in the central variables, within that ball by taking
$\zeta$ small. Every local scalar logarithmic derivative
uses only incident faces and the one auxiliary kernel.
The conjugated canonical matrices have bounded norm and
depend only on the auxiliary array by adjacent path §4.
Move all scaled derivatives to the column by the same
product rule. The sum of product bounds has size
$C^{r+s'+1}$. To interpolate a derivative word $D_*$ of length
$p$ (each derivative divided by $\beta$) use three times
Cauchy–Schwarz, successively replacing a word $D_*$ by
$D_*^\dagger D_*$. All commute with $P$. Hence
$$
  \|D_* P\Phi_*\|_{\rm th}
      \le \|P\Phi_*\|_{\rm th}^{7/8}
                    \|(D_*^\dagger D_*)^4\Phi_*\|_{\rm th}^{1/8}
      \le C^{p+1}\|P\Phi_*\|_{\rm th}^{7/8}.
$$
Take $8(C_0'(s'+1)+2r)\le\beta$ for the degree constant
$C_0'$ of adjacent path §3 and use (2) there. Shrinking
$\theta$ and then $\zeta$ absorbs the total exponential
in $C N^\epsilon$. In particular (4) applies to one projection
in an arbitrarily large commuting family.

## 3. Where the two blocks start

In each spatial line along each axis partition its positive
bonds into blocks of the least ternary length $H\ge\beta^3$.
Then $H\mid N$ at sufficiently large $N$. Keep the partition
fixed in space. We average the **entire** marked configuration
over all $N^3$ spatial translations with the test values carried
along. This leaves the original number unchanged at every
time and before taking the modulus. The partition is used
only for estimation. In the following argument a box or a
line on the torus can cross a seam.

If either ordinary site equals $y$, that row costs
$C a^{3/2}$ and the other costs a constant. Sum this case
by the direct bound of diagonal power §2. Otherwise take the
largest ternary side $d$ for which both ordinary sites are
outside the $d$-subcube of $y$ in its $b$-cube. Necessarily
$d<b$. At least one site is in the parent of side $3d$.
Use the two disjoint alternatives according as the first
row is in the parent or only the second is. For fixed $y,d$
these restrictions are products of sets. The two norms in
(3) cost at most
$$
                            C(ad)^{3/2}.                            \tag{5}
$$
For the rest of the proof remove this factor from $M_y$.
In particular all subsequent operator norm bounds are
uniform, including after the projections of color below.

Follow the path suffix inside the $d$-subcube. Read the
ternary moves by descending place and in order of the
three axes. Let $h$ be the place at which a **second
distinct axis** first moves, and let $z$ be the vertex
just before that move. The initial part from the corner
to $z$ is on one axis. Its length is a multiple of $h$.
The other two relative coordinates of $y$ are less than
$3h$. The remaining increment in the first coordinate
is also less than $3h$. Thus $y-z$ belongs to $[0,3h)^3$
in the lifted cube.

Use $h\ge256H$. Choose a full partition block on the
second axis after $8H$ and within $11H$ steps from $z$.
Choose a second full block in the part of the suffix between
$80H$ and $10H$ steps back from $y$. Indeed that part
contains a straight piece of at least $3H$. Otherwise
the two partial moves cost less than $6H$ and the complete
short moves together cost less than
$6\sum_{3^i<3H,\ i\ge0\ {\rm places}}3^i<27H$.
At least two coordinates are positive in the $d$-subcube
on both blocks since the second move has length at least $h$.
No exterior ordinary path meets their bonds by the
prefix geometry of diagonal power §3. They are distinct.
Both miss the $2\beta$-ball at $y$, also in periodic
distance. For the first block the remaining displacement
on its axis lies between $h-11H$ and $3h-8H\le N-8H$.
For the second, the final $80H$ steps have graph distance
equal to length. We use the first available block in each
interval in forward path order. Their beginnings determine
$z$ and $y$, respectively, to within $80H$ steps.

The cases of no second axis or $h<256H$ cost a fraction
at most $C\min(1,H^2/d^2)$ of the sites in the $d$-cube,
by counting the two smaller coordinates. The total number
of such cubes meeting the test support before translation
is at most $C a^{-3}/d^3$, including boundary cubes since
$ad\le C_0$. The total direct cost with (5) and $a^{-1}$
is at most $C\sqrt\beta\,a^{1/2}H^{3/2}$ by the geometric
sum of diagonal power (4).

At each remaining $d,h$ the joint counting measure in
$(z,y)$ after translation, with the $a^3$ weight included,
is bounded pointwise by
$$
       C(h/d)^2\frac{\mathbf1_{\{y-z\in[0,3h)^3\}}}{N^3 h^3}.       \tag{6}
$$
Indeed fix the original $d$-cube. At a given difference
there are at most $3d/h$ choices of the first axis and
the initial length, hence of the original $y$. For
each, one translation takes the original pair to the
prescribed pair. Multiply by $N^{-3}a^3$ and the cube count.
Enlarging a fixed finite list of templates and axis choices
only changes $C$. Even if several choices have different
profile restrictions, the common bounds and column in
(3) apply to all of them.

## 4. A count on a single spatial slice

Partition the translated $y$ positions into cubes of side
$h$ in the fixed lattice. For such a cube take all partition
blocks meeting its enlargement by $5h$ on every side. The
enlargement may cover the torus. There are at most $C h^3$
blocks and both chosen ones belong. After removing
$C(h/d)^2$, (6) is dominated by a uniform cube choice,
then counting both sites in the enlargement at weight
$h^{-6}$. Use $\mathbb E$ for this finite average or
subsum, with a constant bound on its total mass. The
pair need not be realizable when summing nonnegative
upper bounds.

Choose a direction in each block independently from
$X=-{\rm i}\sigma_i$ for the three Pauli matrices, equally
weighted. Keep this choice fixed in the whole cube estimate.
The adjoint projection $P_X$ onto the line of $X$ has
average $1/3$ times identity. On each of the two selected
block products $V$ replace its adjoint matrix by
$$
                    \tfrac32(1-P_X)\operatorname{Ad}(V)
$$
at its output in forward product order, transposing the
whole expression for a reversed transport. Averaging restores
both original factors by independence. For each fixed choice
the prefix circle on a block has period $2\pi$ and changes
that matrix only by frequencies $2H,-2H$. All other
multiplications in $M_y$ are independent of these two
blocks, including the coherent matrix in auxiliary variables.

Write $P_e$ for the frequency projection $|D_X|\ge H/2$
in block $e$ and count the high blocks in this enlargement
by
$$
                Q=\sum_{e\ {\rm blocks}}P_e,\qquad
       \|Q^{1/2}\Phi_*\|_{\rm th}^2\le C f h^3,\qquad
                                  f=\beta/N .                      \tag{7}
$$
All these projections commute as the bonds are disjoint.
The inequality follows from spatial path (6) with length
$H\ge\beta^3$. It is uniform in the directions. We use
only a first moment and no independence of electric events.

For each of the two selected blocks the low to low matrix
of $M_y$ is zero by the shift just computed. Decompose using
$P_e M_y+(1-P_e)M_y P_e$ on each block. Each of the four
terms consequently requires $u$ selected high blocks on
the left and $2-u$ on the right. Any other low projections
in these terms cost at most one.

In the joint resolution of the block indicators the
multiplication $M_y$ can change the count $Q$ by at most
$C_1 h$. Indeed expand the ordinary profiles for this
support argument only. Each of the three paths is monotone
with coordinate spans at most $N$ in the lift. Each meets
at most $C h$ bonds of the enlarged cube, including a
one-block margin. To see this, on each axis the positive
steps have distinct starting coordinates modulo $N$, and
that axis interval has at most $11h+2H+2$ different
coordinates. All local factors add only a bounded number
of bonds. Every other indicator commutes with the corresponding
term. Summing terms preserves the zero blocks in the
resolution of $Q$. For norms use the original summed
multiplication with (5). In particular this count bound
does not charge the total number of paths in a profile.

Divide the spectrum of $Q$ into a first band $[0,q_0)$,
$q_0=C_2 h$ with $C_2>4C_1+4$ a sufficiently large fixed
integer, and the bands $[q,2q)$ with $q=2^i q_0$, $i\ge0$.
Denote the first band's size also by $q_0$. Use separate
terms at the repeated size. At a left band of size $q$
only $Q\le3q$ on the right contributes, and for a nonfirst
band we also have $Q\ge q/2$ there. In using (4) drop
all blocks meeting the $2\beta$-ball at $y$ in the right
band count. This changes it by at most $C\beta^3\le C h$
and changes neither selected projection. One can increase
$C_2$ so that the necessary remote count is at most $3q$
and, on a nonfirst band, at least $q/4$. This projection
can be enlarged back on the original column to $Q\le4q$
and $Q\ge q/4$ in the nonfirst case. With the first case
using just $Q\le4q$, let $p_q$ be the squared norm of that
enlarged projection on $\Phi_*$. Thus
$$
 p_q\le1,\qquad p_q\le C f h^3/q\quad\hbox{on nonfirst bands}.        \tag{8}
$$
All enlargements are used on projected lengths. No
unbounded derivative is commuted through a nearby circle.

## 5. Summing the matrix elements

For either side on the common column impose the enlarged
band and $v=0,1,2$ prescribed high blocks among the two.
Let $P$ denote the resulting projection. At every cube,
$$
       \mathbb E_{\rm pair}\|P\Phi_*\|_{\rm th}^2
             \le C H^6 (q/h^3)^v p_q .                            \tag{9}
$$
In fact fix a joint indicator pattern in the enlarged band.
At most $4q$ choices of block are high. For each prescribed
high block the corresponding site ($z$ for the first and
$y$ for the second) has at most $C H^3$ possibilities by
§3. An unrestricted site has at most $C h^3$. Multiply
the counts and use the two weights $h^{-3}$. Sum the
orthogonal pattern probabilities. The argument tolerates
arbitrary correlations between the high blocks.

For the polynomial part of (3), apply Cauchy–Schwarz in
the sites to the two projected lengths, using (4) and
concavity at exponent $7/8$ on the right squared length.
Before the power, both mean squares for the common column
are bounded by one up to a fixed constant. Thus (9) with
$v=u$ and $v=2-u$ bounds the absolute average in this
band by
$$
         C H^6 N^\epsilon
            \left[(q/h^3)p_q\right]^{7/8}
         \le C' H^6 N^\epsilon (f+h^{-2})^{7/8}.                   \tag{10}
$$
The right estimate uses the enlarged band after (4), so
all probabilities in (9) concern the **same** column.
Averaging in the cube and directions preserves the bound.

For the error $E_y$ retain only the required high projection
of the **first** block. If it is on the left, (9) with
$v=1$ and (3) give a bound $C H^3 N^{-c}\sqrt{f+h^{-2}}$.
If on the right, keep $Q\le3q$ there. At each fixed $y$
the column $E_y$ is independent of $z$. In each indicator
pattern the first block can be high at at most $C H^3 q$
values of $z$. Hence
$$
 \mathbb E_{\rm pair}
      \|P_{\rm first\ block}\,\mathbf1_{\{Q\le3q\}} E_y\|_{\rm th}^2
                      \le C H^3 (q/h^3) N^{-2c}.
$$
Use the left squared norm at most $p_q$ and Cauchy–Schwarz.
Both placements therefore cost at most
$$
                    C H^3 N^{-c}(\sqrt f+h^{-1}).                  \tag{11}
$$
There is no high probability estimate assumed on a column
depending on its own selected block. The first block being
near $z$ and the right column depending only on $y$ are
essential in (11).

Restore (6), (5) and the physical factor $a^{-1}$.
There are $O(1+\log N)$ count bands. For $t=1,7/4$,
$$
 \sum_{\substack{h\le d\\\rm ternary\ places}}
                 (h/d)^2 h^{-t}\le C_t d^{-t},\qquad
 \sum_{\substack{d\le b\\\rm ternary\ sizes}}
            (ad)^{3/2}(1,d^{-1},d^{-7/4})
                         \le C(1,a,a^{3/2})
$$
componentwise by geometric summation. The missing $t=0$
bound in the first sum is the same geometric series.
Equations (10)–(11), the direct cases in §3 and these sums
give (2). The mode expansions, time factors, partner signs
and both orientations are exactly those of diagonal power
§2. Identifying the breaking test argument changes only
a bounded coefficient at $y$. This proves (1) with no
critical root assumed or selected.

[Exact finite checks](check_wilson_diagonal_joint_dec21.py).
The tests do not include extra gauge spectators, other
operator insertions or temporal portions of the averaging
paths. The vanishing alone gives no nonzero continuum
current.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
