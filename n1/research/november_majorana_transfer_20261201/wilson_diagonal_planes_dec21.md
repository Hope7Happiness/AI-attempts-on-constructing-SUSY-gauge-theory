# The Wilson breaking on spatial trees at fixed physical volume

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana E07,
D03, C14 and E10. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **d3529c68751f59cd7086b320c8e428fb224bf428**.

## 1. Both limit prescriptions

Take [the joint diagonal §§1–4](wilson_diagonal_joint_dec21.md)
at **794dee2156f4a2c220caa983d6afc6982dd79403** with exactly
its test class, signed thermal partition $Z_1$, unrestricted
periodic links, periodic spatial and antiperiodic temporal spin,
negative Majorana exponent, charge divisor and joint equation
subtraction. Keep $|m|\le1/2592$, $a=(36\cdot3^j)^{-1}$,
$L=3^s\ge4R+4$, $N=L/a$, $\beta=4/g^2=4\log N$ and
the spatial trees of side $b\le C_0/a$ in lattice steps.

For the $q=1,p=2$ contact at $l=k+1,\ k\ge1$, for every
sufficiently small fixed $\epsilon>0$ there are $c>0$ and $D$
such that
$$
 \boxed{\displaystyle
 |\mathcal B_1(\Phi)|+|\mathcal D_a(\Phi)|
 \le C\mathcal T(\Phi)\,\beta^D a^{1/2}
               \left[N^{3/16+\epsilon}+N^{1/2-c}\right].}           \tag{1}
$$
Here $\mathcal B_1$ retains the full test and $\mathcal D_a$
identifies its breaking argument with its unique equation
partner. The constants are uniform in the mass. Thus at fixed
$L$ the two powers after the physical rescaling are
$\sqrt L\,N^{-5/16+\epsilon}$ and $\sqrt L\,N^{-c}$.

Together with [edge contact (1)](wilson_edge_contact_dec21.md)
at **36242b78c3725d2ec12b3c8c3c99ff5b175afa76** and joint
diagonal (1) this gives, for every fixed $k,l$,
$$
 \boxed{\displaystyle
   |\mathcal B(\Phi)|\le o(1)\mathcal T(\Phi)
   \quad\text{both at }s=j\quad\text{and for }j\to\infty
                     \text{ at fixed }L,\ \text{then }L\to\infty .} \tag{2}
$$
The inner limit in the latter prescription is zero at each
allowed $L$. No interchange of these limits is used. There is
one full breaking, with arbitrary fixed numbers of ordinary
and equation rows as in [tree Ward §1](wilson_tree_ward_dec21.md)
at **f3dcb1a3fd6c13e8cd2a1cff0c0583275dbb2a17**. There are no
additional observables.

## 2. Large total frequency counts in the thermal column

We use the lifted column $\Phi_*$ of joint diagonal (3),
the least ternary length $H\ge\beta^3$, the three spatial
partitions into $H$-blocks and the indicators $P_e$ of
absolute prefix frequency at least $H/2$. Fix all directions
of these circles. On the entire slice one has
$$
 \left\|\mathbf1_{\{\sum_{e\ {\rm blocks}}P_e>N^2\}}
                                    \Phi_*\right\|_{\rm th}^2
                  \le C\exp(-c_1 N^2\beta^2).                       \tag{3}
$$
Indeed select $n$ parallel blocks, assign a sign to each,
and on their bonds use the signed parameters
$u_e=\pm\kappa/\beta$ with the same sign throughout each
block. Write $\mathcal C_{\rm i}$ for the continued pullback
of [the adjacent halves (2)](wilson_holonomy_halves_dec20.md)
at **b18c1a0f97fd126e70ccc6004e83fa76f480534e**. It acts on
the central spatial links only. With $G=W K^{1/2}P_{\rm G}$
and $T=G^\dagger G$ in the neutral sector, the column in
Hilbert–Schmidt form is $G T^{(N-1)/2}/\sqrt{Z_1}$.
For the lifted $W$ use [the spatial representation (5)](wilson_thermal_lift_dec20.md)
at **a07b01aab1667d8b1ae3e366500b565050f3fda5**. Pointwise
the ratio of its continued scalar to its real scalar has
modulus at most $\exp(C\kappa^2 nH/\beta)$. The remaining
Fock factor is unchanged. By $W^\dagger W=B$ the singular
values of $W\mathcal C_{\rm i} K^{1/2}P_{\rm G}$ are those
with $B^{1/2}$ instead of $W$. Hence the adjacent halves
bound with empty static list gives
$$
 \begin{aligned}
 \|\mathcal C_{\rm i}\Phi_*\|_{\rm th}^2
 &\le Z_1^{-1}\|\mathcal C_{\rm i}G\|_{2N}^2
                         \|T^{(N-1)/2}\|_{2N/(N-1)}^2\\
 &\le (Z_2/Z_1)^{1/N}\exp(C\kappa^2 nH/\beta).
 \end{aligned}                                                       \tag{4}
$$
Here $Z_2$ changes just one more spin sign. Its logarithmic
ratio to $Z_1$ is at most $CN^3$ by [spin comparison (1)](wilson_twist_pressure_dec20.md)
at **2f626efe95020667e18d03e3536e85b36c67519a**, using also
the single-sign ordering there. The frequency multipliers on
the continued column are the exponentials of the signed
generators by [spatial path §3](wilson_thermal_path_dec20.md)
at **2bcde819154a86d15390a706eab59620652c1d04**. In each
of the $2^n$ possible high-frequency sign sectors choose
the signs of $u_e$ for growth. The squared norm multiplier
is at least $\exp(\kappa nH/\beta)$. Taking $\kappa$ small
fixed gives the probability bound
$$
           2^n\exp(C N^2-c_2 nH/\beta)
$$
for all selected blocks high. Counts greater than $N^2$
give at least $n=\lfloor N^2/3\rfloor$ high blocks of one
orientation. Sum over at most $3(3N^3)^n$ choices and use
$H/\beta\ge\beta^2$. This proves (3). The comparison cost
in (4) was paid once for the selected set. There is no
claim of independence for disjoint blocks.

## 3. A turn and a terminal block

Use the reduction of joint diagonal §§2–3 through its (5)–(6).
After the mixed contacts, time sum and separated tests there
are two ordinary profiles and one forced equation site $y$.
Either ordinary site equal to $y$ costs $C\sqrt\beta\,a^{1/2}$
in physical units. Otherwise $d$ is the largest ternary side
for which both ordinary sites are outside the $d$-subcube
containing $y$. Use the two rectangular restrictions there
and remove $(ad)^{3/2}$ from the central multiplication $M_y$.
The remaining physical factor is $a^{-1}$. For both time
orientations the matrix element is
$$
          (\Phi_*,M_y[\mathcal P_y\Phi_*+E_y])_{\rm th},
          \qquad \|E_y\|_{\rm th}\le C N^{-c} .                    \tag{5}
$$
Here and below fixed powers of $\beta$ are included in the
final $\beta^D$. In (5) the exact neighboring column and its
error depend only on $y$ and one of the fixed local templates.
Neither depends on the translated tree origin or the ordinary
profiles. The common column has norm one. For a joint
projection $P$ involving only blocks outside the $2\beta$-ball
of $y$, joint diagonal (4) gives
$$
           \|P\mathcal P_y\Phi_*\|_{\rm th}
                      \le C N^\epsilon\|P\Phi_*\|_{\rm th}^{7/8}.  \tag{6}
$$
The estimate is for the joint projection itself, using commutation
of every derivative of the local polynomial with $P$. Only the
single-block first moment from spatial path (6) will enter below.

At the second distinct moving axis inside the $d$-subcube
let $h$ be its ternary place and $z$ the start of that move.
Call this axis $i$. Continue along it until the next move in
a different axis $j'$. Write $u\le h$ for the place of that
next move and $\ell$ for the full straight distance from $z$
to this turn. Thus
$$
 \begin{gathered}
       h\le\ell<3h,\qquad \ell\in u\mathbb Z,\qquad
       y-z-\ell e_i\in[0,3u)^3,\qquad y-z\in[0,3h)^3 .             \tag{7}
 \end{gathered}
$$
Here $e_i$ is the spatial unit step and positions in (7)
are lifted. Indeed after this turn only digits of places at
most $u$ remain. The next run has length at least $u$.
For a fixed $u$ there are at most $3h/u$ possible $\ell$.

Omit paths missing either move, or having $u<1024H$.
At fixed $d$ the fraction of omitted sites is at most
$C(1+\log N)\min(1,H^2/d^2)$. For no second moving axis
use the count in joint diagonal §3. Otherwise, at fixed $h$,
the two coordinates of $y-z$ off axis $i$ are below $3072H$
and its coordinate on $i$ is below $3h$. There are at most
$3d/h$ possible initial straight prefixes at any difference.
This gives $C dH^2$ sites per $d$-cube per place.
With the original $a^3$ site weights, the cube count of joint
diagonal §3 and the direct norm bound, the omitted terms cost
at most $C\beta^D a^{1/2}$ by summing
$d^{3/2}\min(1,H^2/d^2)$.

On the remaining paths use three distinct complete $H$-blocks.

1. Choose uniformly among all partition blocks contained in
   the interval from $h/8$ to $h/4$ after $z$ on axis $i$.
2. Choose independently on axis $j'$ from $u/8$ to $u/4$
   after the turn at $z+\ell e_i$.
3. Choose the deterministic terminal block from $80H$ to $10H$
   back from $y$ as in joint diagonal §3.

The first two have at least $h/(16H)$ and $u/(16H)$ choices.
All three lie past the first two positive subcube coordinates
and are exclusive to the path to $y$. The two early blocks
have at least $3h/4$ and $3u/4$ remaining displacement on
their respective axes. The upper bounds on those displacements
are $N-h/8$ and $N-u/8$. Thus they miss the $2\beta$-ball,
also across the seam. The last $80H$ steps are separate from
both. The terminal block determines $y$ up to at most $CH^3$
possibilities. Use the independent Pauli directions and
the replacement $\tfrac32(1-P_X)\operatorname{Ad}(V)$ on
all three products as in joint diagonal §4. Averaging
recovers the original reading for each block choice. Every
selected block now has zero low-to-low part. Products of
the three decompositions there require a high indicator
at each block on its assigned left or right side. These
are eight terms with uniformly bounded middle norm.

## 4. Counting perpendicular samples in a plane

Use the same translation average, partition of $y$ into
$h$-cubes and enlargement by $5h$ on all sides as in joint
diagonal §4. After the factor $C(h/d)^2$ the joint weights
in $z,y$ are bounded by $h^{-6}$ in this enlargement,
averaged over the cubes. Keep just the restrictions (7)
in nonnegative upper bounds. For a fixed $\ell$ set
$\rho=u/h$. With $z$ fixed the allowed $y$ have total
weight at most $C\rho^3$ at weight $h^{-3}$ each. The
same holds interchanging $z,y$. There are $O(\rho^{-1})$
values of $\ell$.

Keep the total count $Q$ of high blocks in the enlargement
from joint diagonal (7). In addition count the high blocks
along axes $i,j'$ in each plane perpendicular to the third
axis. Denote these plane counts by $Q_\nu$, indexed by the
third coordinate $\nu$. The first and second samples are
in the same plane, indexed by that coordinate of $z$.
$$
          \sum_{\nu\ {\rm planes}}Q_\nu\le Q .
$$
Use the bands of joint diagonal §4 for $Q$ and, separately,
for this one plane count. Write $q,r$ for the respective
band sizes, retaining the separate first bands with common
size $C_2 h$. Each count changes by at most $C_1 h$ across
$M_y$, since every single summand with fixed ordinary
sites uses at most $C_1h$ bonds in the enlargement including
the one-block margin. This is a statement of zero matrix
entries between indicator patterns. The norms still use both
summed rows. Drop blocks meeting the $2\beta$-ball in the
necessary right bands before (6). On restoring all blocks
for the original column either side has
$$
 Q\le4q,\quad Q_\nu\le4r,\qquad
 Q\ge q/4,\quad Q_\nu\ge r/4
                     \quad\text{for the respective nonfirst bands}. \tag{8}
$$
Indeed the two changes, by the multiplication and by the
dropped blocks, are bounded by $C h$ each, so the same
sufficiently large $C_2$ works. For $E_y$ the full necessary
right bands already obey (8). Write $p_q$ for the probability
of just the enlarged total band on $\Phi_*$. Thus
$$
        p_q\le1,\qquad
        (q/h^3)p_q\le C(\beta/N+h^{-2}).                            \tag{9}
$$
This uses the first moment of joint diagonal (7) on nonfirst
bands and $q=C_2h$ on the first. We can omit all left
total bands with $q>N^2$ at a cost smaller than any power
of $N^{-1}$ by (3) on the left and (5)–(6) with $P=1$ on
the right. There are only logarithmically many bands for
either count. Here $h\le N$ and $C_2h<N^2$ eventually.

Fix a simultaneous indicator pattern in (8) and count $z$
at weight $h^{-3}$ with the two independent choices of blocks.
For each side use the following upper bounds according to the
subset of the two samples required high on that side. They
apply to the unrestricted $z$ count in the enlargement before
using the other position. Fixed powers of $H$ are suppressed.
$$
\begin{array}{c|c}
 \text{required samples}&\text{fraction bound}\\ \hline
 \varnothing & C\min(1,q/(hr))\ \text{if the plane band is nonfirst},
                      \quad C\ \text{otherwise}\\
 1 & C q/h^3\\
 2 & C(q/h^3)\rho^{-1}\\
 1,\ 2 & C q r/(h^4 u)
\end{array}                                                         \tag{10}
$$
For the empty case there are at most $16q/r$ admissible
planes in a nonfirst band. Each plane contains at most
$C h^2$ positions. For sample 1, each high block fixes
the other two coordinates of $z$ and allows at most $Ch$
choices on axis $i$, with probability at most $16H/h$
of selection. For sample 2 each block fixes the coordinate
of $z$ on axis $i$ by subtracting $\ell$ and fixes its
plane. There are at most $Ch$ positions on $j'$ and the
probability is at most $16H/u$. For both samples, a pair
in one plane determines $z$ completely. The first block
fixes its coordinate on $j'$ and the second its coordinate
on $i$. At most
$\sum_{\nu\ {\rm eligible\ planes}}Q_\nu^2\le16qr$
pairs occur. Multiply by $h^{-3}(16H/h)(16H/u)$.
These counts also apply with $y$ held fixed to a column
depending on $y$. Only actual sample choices have been
counted, so enlarging position sets never requires defining
a path between incompatible positions.

Let $A_-,A_+$ be the bounds in (10) for complementary
assignments, with the minus for the left and plus for
the right. Put $\gamma=q/h^3$ in the calculation. Then
$$
                 A_- A_+\le C\beta^D\rho^{-1}
                                    \gamma(\gamma+h^{-1}).         \tag{11}
$$
To make the selection probabilities explicit, only the side
assigned sample 2 pays its inverse interval length. On that
side for a split the normalized bound, retaining $H$, is
$$
       h^{-3}(4q)(C h)(16H/u)
                \le C' H(q/h^3)\rho^{-1}.
$$
On the opposite side replace $16H/u$ by $16H/h$, giving
$C'H(q/h^3)$. The product costs $C''H^2\gamma^2/\rho$ for
either split. The single factor $\rho^{-1}$ on line 2 of
(10) is present already at **3fe259d0c4f9acf3950139fe6b8241724065842d**,
line 261, despite the [first reading](wilson_diagonal_planes_first_review_dec21.md).
With both
on one side in a nonfirst plane band multiply the last
line by $Cq/(hr)$. In a first plane band use $r=C_2 h$
instead. Counting the planes on the side with neither
sample removes the possible concentration in a single plane.

## 5. The error and the polynomial

Use Cauchy–Schwarz on the two projected lengths in (5)
over both positions and both sample choices. For $E_y$
ignore the terminal high requirement. On the left the
integrated squared norm is at most
$C\rho^3 A_- p_q$ by summing $y$ at fixed $z$ for each
pattern. On the right hold $y$ fixed first. The pattern
probabilities can be arbitrary for this $y$ and independent
of $z$, because $E_y$ is the same vector throughout the
$z$ sum. This gives $C A_+ N^{-2c}$. After summing the
$C/\rho$ possible $\ell$, the cost is at most
$$
  C\beta^D N^{-c}
   \sqrt{(\beta/N+h^{-2})(N^2/h^3+h^{-1})}.                         \tag{12}
$$
Indeed $\rho^{-1}\sqrt{\rho^3\rho^{-1}}=1$ and (9),(11)
apply with $\gamma\le N^2/h^3$. We have used no comparison
of the pattern probabilities on the two columns.

For the polynomial both projected lengths before (6)
are on $\Phi_*$. Each integrated squared norm is at most
$C\rho^3 A_\pm p_q$. On the side carrying the terminal high
condition replace $\rho^3$ by
$C\min(\rho^3,H^3\gamma)$. At fixed pattern and $z$ there
are at most $4q$ high blocks, each with at most $CH^3$
possible $y$. Both early sample sets are determined by
$z,h,u,\ell$ and the axes, independently of this $y$.
This explains the use of complete intervals in §3.

For the right side use (6) and concavity at exponent $7/8$
with total mass at most $C\rho^3$. The left squared norm
before integration is bounded by one and can likewise be
replaced by its $7/8$ power. The cost after summing $\ell$
is therefore bounded by
$$
 \begin{aligned}
 C\beta^D N^\epsilon \rho^{-1}(\rho^3)^{1/8}
      \left[\rho^3\gamma A_- A_+ p_q^2\right]^{7/16}
 &\le C'\beta^D N^\epsilon \rho^{1/4}
          \left[\gamma p_q\sqrt{\gamma+h^{-1}}\right]^{7/8}\\
 &\le C''\beta^D N^\epsilon
       \left[(\beta/N+h^{-2})\sqrt{N^2/h^3+h^{-1}}\right]^{7/8}.
 \end{aligned}                                                       \tag{13}
$$
The last line dropped the remaining positive power of $\rho$.

Finally the spatial and physical factors give
$$
       a^{-1}(ad)^{3/2}(h/d)^2
          =a^{1/2}h^{3/2}(h/d)^{1/2}.
$$
Use $h\le N$ in (12). Its product with $h^{3/2}$ is
bounded by $C\beta^D N^{-c}(N^{1/2}+N/h)$.
For $h<\sqrt N$ instead use $\gamma\le C$ in (11),
since the total number of blocks in the enlargement
is at most $C h^3$ and the first size is $C_2 h$.
This part costs at most
$C\beta^D N^{-c}(h^{3/2}N^{-1/2}+h^{1/2})$.
Together these bounds give $C\beta^D N^{1/2-c}$.

For (13) at $h\ge\sqrt N$ we have
$$
       h^{3/2}\left[(\beta/N+h^{-2})N h^{-3/2}\right]^{7/8}
                      \le C\beta^{7/8} h^{3/16}
                      \le C\beta^{7/8} N^{3/16}.
$$
At smaller $h$ use $\gamma\le C$ again, giving at most
$C\beta^{7/8}h^{-1/4}$ before $N^\epsilon$. The remaining
counts of ternary sizes, bands and places cost fixed powers
of $\beta$. Restore the omitted paths, original signs and
the same mode sum as in joint diagonal §1. This proves (1).
The calculation supplies no temporal averaging paths, current
normalization, critical mass selection or further composite
insertions.

[Exact finite checks](check_wilson_diagonal_planes_dec21.py).
Signed by OpenAI Codex GPT-6 /root under Li Botao.
