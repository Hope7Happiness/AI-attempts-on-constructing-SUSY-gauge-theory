# Every terminal row meets both Wilson subspaces in each fixed interior overlap band

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **cafb63c257cbaeed40dd4ef8a0c57cba8c44b615**.

## 1. Statement on the original measure

Use the [full gauge support §1](gauge_weight.md) at
**0211c833324ee597dafa82a6422de23296102397**, the
[original Wilson stencil (2)](plaquette_low_mode_count.md)
at **a60b277b5633f3b91a446cb3b95a9957216342c3** and
[the transported cells §§1–3](uv20_exact_blocking.md)
at **61242d2e5dd580fce85cf9ba88379de67981b388**.
Keep periodic gauge and spatial spin, antiperiodic time spin,
the full smooth collar, one positive Majorana power, $N=32b$,
$b=3^i$, $V=N^4$, $\beta/\log N$ in a fixed compact positive
interval and $s=(1+\log\beta)^{33}\beta^{-3/2}$.

For the Hermitian Wilson matrix $H$ and chirality $\Gamma$ use
$$
 \Pi=(1+\operatorname{sign}H)/2,\qquad
 D=(1+\Gamma\operatorname{sign}H)/2,\qquad
 D^\dagger D=(\Pi-(1-\Gamma)/2)^2.
$$
Thus $D^\dagger D$ commutes with $\Pi$ by expanding the square
of the difference of two projections. Fix **any** interval
$I\subset(0,1)$ with nonempty interior. For $B>0$ there is
$c_{I,B}>0$ such that at each ternary width $a$ with
$Vs\le a^4\le b^4$, off a common exception of probability
at most $e^{-B a^4}$ for large $N$, the actual $Q=Q_{a,x}$
satisfies simultaneously for **all** origins $x$ and both
$P=\Pi,1-\Pi$
$$
 \boxed{\displaystyle
       Q P\mathbf1_I(D^\dagger D) Q^T
                         \ \ge\ c_{I,B}\,\beta^{-1}1 .}             \tag{1}
$$
Use the pure probability, every sea probability through mass
one, each homogeneous coefficient probability through the
free mean count $j_{\rm f}(1/2)$ and the actual fixed terminal
top in its own probability as in [translated tails §2](overlap_path_law_dec20.md)
at **fb04ebcbbf71d2727bc9e987a0263b2f9fd2ff46**. At $a=b$
one can prescribe the exceptional exponent times $V$ instead
by changing the constant. The interval is fixed before choosing
the constant. No estimate uniform as $I$ approaches zero is
used. In particular (1) is a lower bound in a fixed interior
band alongside [the upper bound for the high spectrum](overlap_row_spectrum_dec21.md).

## 2. A derivative on an unused link

Choose a real smooth $\psi$ of compact support in the interior
of $I$, $0\le\psi\le1$, equal to one near $\sin^2(p/2)$ for
some fixed $0<p<\pi$. Use
$$
                          M=P\psi(D^\dagger D).
$$
We calculate the derivative of $M$ on an infinite identity-link
lattice acting on a constant spin-color vector $v$ of norm one.
Use direction one, the first in the path order, and the link
from the origin to its positive neighbor in the forward shift.
Let $X_j=\mathrm i\sigma_j$ for the three Pauli matrices in
the fundamental representation and let $J_j$ denote the
infinitesimal adjoint rotation along $X_j$. The derivative
is along $U=\exp(tX_j)$ at zero. The spin identity is implicit
in the color action. With the original adjoint metric,
$$
                 \sum_{j\ {\rm color\ axes}}\|J_j v\|^2=8 .
$$
Indeed on each color component the cross product generators
have factor two by the Pauli commutators and two axes contribute.
This also holds for complex spinors.

For the Fourier transform summing the output against
$e^{-\mathrm i k\cdot y}$, with $k=(p,0,0,0)$ or $(-p,0,0,0)$,
$$
  \widehat{\partial_e M\,v}(k)
                  =\frac{P_{\mathrm f}(k) J_j v}{e^{\mathrm i k_1}-1}.
                                                                    \tag{2}
$$
Here the free Wilson matrix is
$H_{\mathrm f}(k)=\Gamma(-\cos p+\mathrm i\gamma_1\sin k_1)$,
with $\gamma_1$ the first Euclidean Clifford matrix, so
$H_{\mathrm f}(k)^2=1$ and $D_{\mathrm f}^\dagger D_{\mathrm f}(k)
=\sin^2(p/2)1$. In particular $M_{\mathrm f}(k)=P_{\mathrm f}(k)$
and $M_{\mathrm f}(0)=0$.

To see (2) without differentiating any eigenbasis, perturb by
a site rotation with linearized generator $e^{\mathrm i k\cdot y}J_j$
on colors. Take real and imaginary parts separately.
Gauge conjugation changes the forward links only in direction
one, there by the factor $1-e^{\mathrm i k_1}$ times that wave
in the fundamental generator. By translation invariance, the
derivative on $v$ is the sum of translates of the single-link
derivative, hence the wave times the left side of (2) times
$1-e^{\mathrm i k_1}$. On the other hand the operator changes by
the commutator of the site rotation with $M_{\mathrm f}$.
This gives the same wave times $-P_{\mathrm f}(k)J_j v$.
The convention tracking a link in reverse changes the sign of
its coordinate derivative, with no effect on norms.

For either $P$, the sum of its two free projections at the
opposite frequencies is $1\mp\Gamma\cos p$. Its least eigenvalue
is $1-|\cos p|>0$. Summing the squared norms of (2) over both
momenta and all three axes thus gives at least
$$
                 8\,\frac{1-|\cos p|}{4\sin^2(p/2)}>0 .           \tag{3}
$$
The use of both momenta and all axes is important for a lower
bound on **every** vector.

## 3. Uniform locality and a fixed finite test

Here are the locality details for (2) and its use away from
identity. Distances are graph distances, to a link meaning
the smaller endpoint distance. For each integer $l>0$ one has
on the closed support, with constants independent of volume,
$$
 \begin{aligned}
 \|M(x,y)\|&\le C_l(1+\operatorname{dist}(x,y))^{-l},\\
 \|(\partial_e M)(x,y)\|
      &\le C_l(1+\operatorname{dist}(x,e)+\operatorname{dist}(y,e))^{-l}.
 \end{aligned}                                                       \tag{4}
$$
These are operator norms of site blocks. The second bound holds
also for smooth coordinates in a fixed small link chart with
bounded first derivatives.

For $\Pi$ use two fixed contours around the positive and negative
Wilson spectral intervals, separated from them by a positive
distance, since $1/2\le H^2\le169$. Conjugation by an exponential
of a small constant times a distance changes $H$ in operator norm
by at most $C(e^u-1)$ with $u$ the exponent. The resolvent identity
gives exponential decay of the contour kernels by choosing $u$
small. The differentiated contour has two such resolvents and
one derivative of the two hops of $e$. The same exponential bounds
hold for $D^\dagger D=(D+D^\dagger)/2$ and its derivative.
These bounds apply on the infinite lattice as well, using truncated
distance functions and then increasing the truncation.

For $L=D^\dagger D$ the same conjugation changes $L$ by at most
$C u$ by the exponential kernel and both row and column sums.
Consequently $e^{\mathrm i t L}$ has kernel bounded by
$\min(1,\exp(Cu|t|-u\operatorname{dist}(x,y)))$ using unitarity
and Duhamel iteration after conjugation. For its derivative use
the time integral of two evolutions with $\partial_e L$ between.
Weight both legs by distance to $e$ using opposite conjugations
for the evolutions. The weighted middle factor is bounded by
the two-leg exponential estimate, giving the bound
$C |t|\min(1,\exp(Cu|t|-u[\operatorname{dist}(x,e)+
\operatorname{dist}(y,e)]))$. Fourier inversion of $\psi$ now
gives every power in (4), by splitting at a fixed small multiple
of the distance and integrating by parts in $\psi$.
Multiplying by $P$ and differentiating the product preserves the
bounds by summation. This also justifies the infinite derivative
sum in (2), by absolute convergence, or first by finite-support
site rotations and then by truncating the wave.

On any fixed region of input and output sites about $e$, the
derivative blocks are uniformly close to the infinite free ones
if the links are sufficiently close to identity in a sufficiently
large **fixed** box in lifted coordinates, with no local spin
seam. Indeed truncate the Fourier integrals at a fixed time,
then approximate the evolutions there by finite Taylor sums,
including their first derivatives by absolute convergence.
For the Wilson contour resolvents approximate $1/(z-H)$
uniformly by polynomials in $H$ on the two spectral intervals.
This follows by polynomial approximation of the continuous
scalar function after extending over the gap, uniformly in
$z$ by a finite contour net. In the differentiated contour
approximate the two resolvents separately. The remaining
expressions have finite propagation and continuous dependence
on the finitely many links in use. The norm errors in these
steps can be arbitrarily small, uniformly at both volumes.

By (4), truncate the output Fourier tests of (2) to a fixed
ball, at cost smaller than a fixed small fraction of the lower
norm implied by (3) after selecting a momentum and axis. Take
the real inner product with the unit vector along the resulting
derivative, so that the test is real and the derivative positive.
The norm of this functional on the ball is bounded by a fixed
constant. The input can be truncated to a larger fixed ball
with the same accuracy even for any continuation of site norm
at most one, by (4). The preceding local comparison then gives
a common $c_0>0$ so that the chosen scalar derivative is at
least $2c_0$ whenever the input is $v$ on that larger ball and
the required links are sufficiently close to identity. The
choice can use $v$ and $P$. All sizes and closeness constants
are uniform in the unit vector.

## 4. Real coordinates independent of the rows

In a cell of side $a$ measure the output only on its central
half in all four coordinates, using integer rounding. In its
interior place a disjoint array of ternary subcells of one fixed
large side $d$ from the original hierarchy. In each choose one
first-direction bond near the center with fourth coordinate
equal to one modulo three relative to the cell. This bond is
unused in **every** path of $Q$. Indeed at the finest ternary
move all later axes still have index zero modulo three during
the first-direction run. At coarser moves all transverse
indices are multiples of three. Changing any of the chosen
links therefore preserves the entire tree of transports.

Rotate by the actual lifted paths to the cell root and remove
the spin seam by site signs inside the cell. Both operations
are independent of the chosen links. The input $a^2 Q^T v$
for a unit vector on this one cell is constant there and
zero outside. For two adjacent sites well inside one subcell
the initial paths to its root agree. Their difference after
the hop is a loop inside the subcell of length at most $8d+1$.
Sorting runs into coordinate order and cancelling reversals
uses at most $C d^2$ unit faces inside the subcell. The
resulting link is arbitrarily close to identity if all those
faces are sufficiently close, since chords are subadditive
under unitary multiplication. The upper shared transport
only conjugates this loop. These statements use the
fundamental paths before taking the adjoint.

Choose $d$ large enough to contain the comparison boxes of
§3, with disjoint test balls. Increase $d$ further so the sum
of the absolute derivatives of each scalar test in coordinates
of the other selected links is at most $c_0$ by (4).
This uses a bound $C_l(1+\operatorname{dist}(e,e'))^{-l}$
and separation at least $d/2$, so holds for every subset.
There are between $c_d a^4$ and $C_d a^4$ subcells eventually.
Call a subcell good when all its internal fundamental face
chords are less than a fixed $\delta>0$. We choose $\delta$
small after $d$.

Except with pure probability at most $e^{-c\beta a^4}$, at
least half these subcells are good. Indeed a bad subcell
contains one face with squared chord at least $\delta^2$.
Partition subcells by grid residues modulo 27 and by the
selected bad face offset and orientation. For some such
choice at least $c_{d,\delta}a^4$ roots have that same bad
offset. Apply [perimeter (1)](overlap_path_perimeter_dec20.md)
at **7141e276b4565e432fc255eb049d30129dcb6c3f** on the grid
of pitch $27d$, shifted to contain those unit squares with
clearance. The divisibility $54d\mid N$ holds eventually.
For each possible subset Markov costs $\exp(C a^4-c\beta a^4)$.
There are at most $\exp(C_d a^4)$ choices, giving the
claim after increasing $N$.

## 5. Joint small values and the operator bound

Fix a specified subset of $M_0\ge c'_d a^4$ good subcells.
In the **pure** law freeze all links except the corresponding
selected bonds. There is no common plaquette between them.
Use the rotated coordinates on each remaining link
$$
                U=\sqrt{1-|q|^2}\,1+\sum_{j\ {\rm color\ axes}}q_j X_j .
$$
This is a left and right Haar rotation of the original variable
followed by the indicated chart. The rotations are fixed on
the fiber. If no simultaneous good completion exists the
event is empty. Otherwise each selected link and each of
its six staples in that completion are close to identity
in this frame. Indeed its neighboring links obey the loop
estimate of §4. The staples are the group elements whose
inverse multiplies the variable in the six fundamental traces,
using cyclicity and reversal. They do not depend on it.

Take a small fixed coordinate cube around zero containing
all good choices, shrinking $\delta$ if needed. Throughout
the product of these cubes the incident plaquettes are in a
fixed neighborhood of identity where $w$ of gauge weight §1
is bounded below by a positive constant. All other plaquettes
are unchanged. The comparison of §3 holds throughout this
convex coordinate product. At zero each chart derivative
is precisely its indicated generator and the changes are
continuous with uniformly bounded derivatives.

The conditional densities factor. In four real quaternion
components the Wilson exponent for each link is $\beta$
times the dot product with the sum of its six unit staples.
That sum has length between three and six and direction
near identity. Its value drops from the maximum by $\beta$
times half this length times the squared chord to that
direction. A ball of radius $\beta^{-1/2}$ about the maximum
therefore gives a lower normalization by $c\beta^{-3/2}$
times the peak exponential, using all six positive collar
factors. Haar has bounded chart density on the cube. Thus
there each real three-variable density is bounded above by
$$
                 C\beta^{3/2} e^{-c\beta|q-q_*|^2},                \tag{5}
$$
where $q_*$ is the coordinate of the maximizing direction.
The fiber is never restricted or renormalized to good choices.

Use in each subcell the coordinate axis and real test of §3,
applied to $M a^2 Q^T v$. Freeze the other two coordinates per
link. If all tests have absolute value at most $h>0$, the set
of remaining coordinates in the cube has diameter at most
$2h/c_0$ in maximum norm. For two points choose the link of
largest displacement. Integrate its test derivative along the
joining segment. Its own term has constant sign and magnitude
at least $2c_0$ times that displacement. All other terms together
cost at most $c_0$ times the displacement by §4.
This proves the diameter bound. Multiply interval lengths,
use (5) and integrate each transverse Gaussian pair at cost
$C/\beta$. The probability of simultaneous small tests and
the specified goodness is at most
$$
                              (C h\sqrt\beta)^{M_0}.                \tag{6}
$$

Take $h=\eta/\sqrt\beta$ with a small fixed $\eta>0$.
If the norm squared on the central half of $M Q^T v$ is
less than $c'_d h^2/C$ with $C$ sufficiently large, at most
one quarter of the subcells can have tests exceeding $h$.
Indeed the test balls are disjoint, with uniformly bounded
functional norms, and the input was multiplied by $a^2$.
Thus on the preceding good-count event a fixed positive
fraction must be good with small tests. Choose $c'_d$ for
that fraction. Sum (6) over at most $2^{C_d a^4}$ subsets.
Choosing $\eta$ small enough makes the pure failure
probability at most $e^{-D_0 a^4}$ for any prescribed fixed
$D_0>0$. Take a net of radius a sufficiently small constant
times $h$ in the complex unit sphere of the twelve cell
coordinates. A Euclidean grid costs at most $(C/h)^{24}$.
By $\|M Q^T\|\le1$, this proves the central lower norm bound
$c/\sqrt\beta$ for all unit vectors on this cell, decreasing
the constant.

Sum the squares on all disjoint central halves for the
block-diagonal part taking each input cell only to its
own central half. In the omitted part of $M$ all distances
are at least $a/5$. Its operator norm is at most $C_l a^{4-l}$
by both row and column sums of (4), also after $Q^T$.
This is $o(\beta^{-1/2})$ since $a^4\ge Vs$. The reverse
triangle inequality gives the full lower norm bound,
and $M^\dagger M\le P\mathbf1_I(D^\dagger D)$ gives (1).

Finally the union over origins, cells, both signs and nets
has log size $O(\log N+\log\beta)=o(a^4)$. The pure estimate
transfers by Cauchy–Schwarz as in translated tails §2, with
log loss $C V s$ including the fixed-rank top comparison.
Choose $D_0$ after $B$ since $Vs\le a^4$. This use of the
pure conditional law does not assert independence in a
fermion-weighted law.

[Finite checks](check_overlap_row_band_dec21.py) test both
Wilson signs, the longitudinal derivative, the unused links,
the common frame, the Haar exponent and the diameter argument.
The interval bound controls no inverse at zero.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
