# A Wilson sign and gap test from the total energy in small boxes

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**e44ad93339fb660ee185daee73dc0e9892415fd5**.

## 1. The boxes and the two conclusions

Use the [canonical signed Wilson regulator §§1–3](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**.
Keep all twelve spin and adjoint color coordinates at
each site, periodic fundamental links, real spin seams
$\eta$ in all four directions, negative exponent and
division by the Pfaffian of the original charge $C$.
With mass $m$, write $D_W^\eta(m)$ for the Wilson
matrix and $H_m=\mathrm{chir}\,D_W^\eta(m)$ for its
Hermitian form with the original spin chirality.
For a fundamental plaquette $f$ put

$$
 E_f=1-\operatorname{tr}_{\mathbf 2} U_f/2
        =|1-U_f|^2/2,\qquad
 d\mu_{\rm g}=\exp\left(-\beta
               \sum_{f\ {\rm faces}} E_f\right)dU,\qquad
 \beta=4/g^2 .
$$

The norm here is the unit quaternion chord and $dU$
product probability Haar. The pure gauge partition
is $Z_{\rm g}$, its probability $\mathbb P_{\rm g}$.
Write $N$ for the side and $V=N^4$.

Take $0<u\le1/2592$ and set $r=\lceil u^{-1/2}\rceil$.
Tile a torus of side $N=nL$ by closed cubical cells
of **$L$ bonds** per axis, using a common translated
grid, $n\ge2$, $L\ge 4r$. Neighboring cells share
their boundary sites and tangential links. A cell
fails if some closed axis cube of $3r$ bonds per
axis contained in it has

$$
           \sum_{f\ {\rm faces\ contained\ in\ the\ cube}} E_f
                                                       \ge\delta .
$$

All translates within a cell are tested. The fixed
positive constant $\delta$ below is independent of
all scales. When no cell fails, for **every** real
spin seam and every $u\le b\le1$,

$$
 \boxed{\displaystyle
       \sigma_{\min}(D_W^\eta(-b))\ge b/2,\qquad
       \operatorname{Pf}(-CD_W^\eta(-b))/\operatorname{Pf}(C)>0 .}   \tag{1}
$$

For the sign statement take $N$ even. At positive
mass $b$ the bound with gap $b$ and positive sign
holds everywhere by the real part.

For the second conclusion take $8\mid N$, $L\le\beta$,
$u\ge A/\sqrt\beta$ for a sufficiently large **fixed**
$A$ and $\beta$ sufficiently large. Then any $j$
distinct specified cells satisfy

$$
 \boxed{\displaystyle
       \mathbb P_{\rm g}(\text{all }j\text{ cells fail})
                             \le \exp(-c\beta j) .}                  \tag{2}
$$

Individual face cutoffs of chord $O(u)$ would give
an exponent of order $\beta u^2$ per face in this
argument. The larger exponent in (2) will be used
only for cells whose failure is certified by a sum.
We do not assert that all cells pass with large
probability on the entire torus.

## 2. The local form at Wilson mass minus one

Write $T_i$ for the forward unitary shift including
transport and the seam, and $K=\operatorname{Re}D_W^\eta(0)$
for the sum over axes of $1-(T_i+T_i^*)/2$.
Let $W(x)$ be thirty times the maximum represented
chord $\|1-\operatorname{Ad}U_f\|$ over faces with a
vertex within graph distance four of $x$. No smallness
is assumed in defining this function. The Wilson
calculation in [site gap §2](wilson_onsite_gap_dec13.md)
**89c53902ee31f6907ab494645780a8e091989663**
from [November Gap, lines 37–48 and 128–216](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L37-L216)
**db71bd3e8cf38dc64154e75552717e434acbc64d**
gives, for site multiplication by $W$,

$$
       H_{-1}^2\ge 1-W,\qquad
       W(x)^2\le 7200
          \max_{f\ {\rm in\ that\ neighborhood}} E_f .              \tag{3}
$$

Indeed each of the six unordered axis pairs gives
a positive square and shifted commutators of total
absolute coefficient at most five. Each commutator
is a difference of unitary transports with a common
input. Its norm is at most the represented face chord.
Use $2|z(x)||z(y)|\le |z(x)|^2+|z(y)|^2$ on the
two ends of the form for a spin-color field $z$.
Both ends lie within the stated neighborhood, and
for each path the endpoint maps are translations.
The seam is flat. The represented chord is at most
twice the fundamental one. This verifies (3) with
the same constants also for scalar unitary seam
phases in the Hermitian comparison.

We need a small **quadratic form** for $W$. On any
rectangle $B$ with $r$ through $2r$ sites along
each axis the following scalar inequality holds
with an absolute constant,

$$
 \left(\sum_{x\in B\ {\rm sites}} |h(x)|^4\right)^{1/2}
 \le C_0\left(
   \sum_{\substack{xy\ {\rm nearest\ neighbors}\\
                   {\rm unordered\ in}\ B}} |h(x)-h(y)|^2
   +r^{-2}\sum_{x\in B\ {\rm sites}} |h(x)|^2\right).                \tag{4}
$$

For completeness on the full integer grid and
finitely supported $h$, telescope $|h|^3$ along
each axis $i$. At each site it is bounded by the
sum $a_i$ of the absolute successive differences
of $|h|^3$ on that line, a function of the other
three coordinates. Thus

$$
 \sum_{x\ {\rm sites}} |h(x)|^4
 \le\sum_{x\ {\rm sites}}\prod_{i\ {\rm axes}}a_i^{1/3}
 \le\prod_{i\ {\rm axes}}
           \left(\sum_{\text{lines parallel to }i}a_i\right)^{1/3}.
$$

For the second inequality sum one coordinate at a
time. Only the three factors depending on that
coordinate need to be summed. Use Hölder with
three equal exponents, replacing each of their
underlying arrays by its sum in that coordinate.
For each axis the line sum is at most
$C(\sum_{x\ {\rm sites}} |h(x)|^4)^{1/2}
(\sum_{x\ {\rm sites}} |\nabla_i h(x)|^2)^{1/2}$
by the cubic difference and Cauchy–Schwarz, with
site counting and $\nabla_i$ a unit forward difference.
Rearrange the powers and use the arithmetic mean
bound on the geometric mean of the four directional
energies. To obtain (4), extend evenly across the
endpoints of each interval out to distance $r-1$
and multiply by a cutoff equal to one on $B$ and
decreasing linearly to zero at distance $r-1$ in
maximum norm. Reflected site and internal edge
multiplicities are bounded by an absolute constant.
The product difference costs the internal energy
plus the last term of (4).

Partition each entire periodic axis into intervals
of $r$ through $2r$ sites by including any leftover
sites in the last interval. For each product box
$B$, the sites within maximum distance six of $B$
meet at most two large cells per axis in the lift
since $r\ge51$. Their intersection with each such
cell is covered there by a closed cube of $3r$
bonds per axis. Every face used by $W$ on $B$
is wholly inside such a cube in at least one of
these cells. Indeed a unit face cannot straddle a
grid plane strictly, and tangential faces on a
plane are included. A face enters the maximum at
at most $4\cdot9^4$ sites. On the all-pass event,

$$
        \sum_{x\in B\ {\rm sites}} W(x)^2
                \le 7200\cdot4\cdot9^4\cdot16\,\delta .
$$

Apply Cauchy–Schwarz on each $B$ and use (4) for
$h(x)=|z(x)|$. Its squared difference across any
edge is at most the squared covariant difference
of $z$, since transport is unitary. The sum over
all unordered edges of the latter equals
$2\langle z,Kz\rangle$. Since $r^{-2}\le u$,

$$
   \langle z,W z\rangle
       \le C_1\sqrt\delta\,\langle z,(K+u)z\rangle.                  \tag{5}
$$

Choose $\delta$ so $C_1\sqrt\delta\le1/10$ and
$\sqrt{2\delta}<1/960$. If $\|z\|=1$ and
$\|H_{-b}z\|\le b/2$, the real part gives
$\langle z,Kz\rangle\le3b/2$, so (3) and (5) give

$$
     1-b/4\le\|H_{-1}z\|^2
         \le(1-b+b/2)^2\le1-3b/4 .
$$

The middle inequality uses the change of mass by
$1-b$. This contradiction proves the gap also for
unitary seam interpolation. Each face is inside
the strict fundamental collar. At the thermal seam
use the [untwisted index result](../overlap_adjoint_20261205/nonabelian_center_index.md)
**2d17682fdcb527df320e3797973cdd1b4a13802c**
at mass minus one. The number of negative complex
eigenvalues is $6V+\nu$ with $\nu\in4\mathbb Z$.
It persists on the whole mass and seam path.
At each real seam the [charge congruence §§2–3](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**
assigns the Pfaffian sign by half this multiplicity
relative to the reference $6V$. Thus the sign is
$(-1)^{\nu/2}=1$. Only the endpoint uses the skew
pairing. This completes (1).

## 3. A simultaneous exponential moment for the faces

For $8\mid N$, let $\mathcal F$ be any list of
distinct faces. There are absolute constants $c_2,C_2>0$
such that

$$
 \log\mathbb E_{\rm g}\exp\left(
        c_2\beta\sum_{f\in\mathcal F\ {\rm faces}} E_f\right)
                                      \le C_2|\mathcal F| .           \tag{6}
$$

Here are details to keep the entropy cost linear
with no factor $\log\beta$. The pure log moment
of $\beta\sum_{f\ {\rm faces}} E_f/2$ over all faces is at most
$9V\log 2$, by the [six transfer comparisons after (4)](../wilson_signed_electric_flux/README.md)
**a05dd65782d515e86dafe15a0d18e70575f8b251**
with factor two in place of eleven. Equivalently
one can use the stated factor eleven and $9V\log 11$
throughout by monotonicity of the integral. Split
$\mathcal F$ into $D=6\cdot4^4$ classes by orientation
and base coordinates modulo four. For a single
class translate a grid of four-bond cells so each
such face is strictly inside its own cell, based
at offsets one. The pure form of
[Gaussian restriction §3](wilson_gaussian_restriction_dec12.md)
**81db7883b8dac9461a4493044bf8440fa6d6ae2f**
uses [the four-axis slab inequality (5)](../joint65_20261211/wilson_thermal_tails_dec12.md)
**bdd92061d8a44a6f38bc55222cb440319b45cd2e**.

Specifically mark each present cell by
$\exp(\beta E_f/2)$ and leave other cells empty.
In each axis apply trace Hölder to $N/4$ slabs
with equal exponent $N/4$, an even integer.
The resulting powers of each slab and its adjoint
alternate the slab with its reflection around
the periodic direction. Repeating on all axes
bounds the expectation by the product of one
factor per initial cell, each to the power $4^4/V$.
An empty cell yields one. A present cell gives
the pure expectation with one face marked per
cell throughout, at most the all-face exponential
moment since $E_f\ge0$. Thus the class log cost
is at most $9\cdot4^4\log 11$ per present face.
Hölder over the $D$ classes proves (6) at
$c_2=1/(2D)$.

For each of $j$ failed cells choose one witnessing
cube, at most $(L+1)^{4j}$ choices in all. Their
union has at most $C_3jr^4$ distinct faces. Any
face is shared by at most four cells since only
the two transverse coordinates can lie on cell
boundaries. The sum over distinct faces is at
least $j\delta/4$. By (6) the probability in (2)
is bounded by

$$
     \exp\{j[4\log(L+1)+C_2 C_3 r^4-c_2\beta\delta/4]\}.
$$

Since $r^4\le16/u^2\le16\beta/A^2$, first take $A$
large depending only on the displayed constants,
then $\beta$ large. This proves (2) for arbitrary
lists including all cells. It is a pure probability
statement. A signed integral with an arbitrary
remaining word requires a separate argument.

[Exact diagnostics](check_wilson_energy_boxes_dec15.py)
check the chart coverage, the four-direction
inequality, the mass comparison and the face costs.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
