# Static Wilson sectors at both signs of mass beyond the fixed power bound

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **f05edd12652ce05f09b14cd6e60ed7b399e4714e**.
[Exact kinetic transport](wilson_casimir_interpolation_dec12.md)
**ec93e181de11ab354b4a03ef786b7d8817e5c375**.
[Static frames](wilson_static_frames_dec12.md)
blob `50a8bd4ef4273842443377c63415e876332d9eaf`.

## 1. Statement

Use the complete [canonical Wilson trace](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
on a periodic spatial torus of side $N\ge8$ and integer thermal
period $M\ge3$, with the original antiperiodic gluino time,
negative Majorana exponent and division by $\operatorname{Pf}(C)$.
Take $4\le\beta=4/g^2$ and real mass $m$ in any fixed compact
interval $J\subset(-1,\infty)$. Let $R$ be a finite list of
static representations as in [the static comparison, §1](wilson_static_frames_dec12.md).
The number, spins and spatial cluster diameters are bounded,
each cluster has even sum of doubled spins, and $s$ denotes the
sum of the spins. Clusters may overlap or have arbitrary separation.
An additional such list $S$ can be present unchanged on both
sides, including the empty list $1$.

Write $K$ for the positive kinetic convolution, $B$ for the
full spatial gauge times Fock multiplication and $T=K^{1/2}BK^{1/2}$
with the subscript indicating the static factors in the Gauss
constraint. Use the Schatten $M$-norm, with operator norm at
$M=\infty$. We prove, for every integer $k\ge0$ with $2k+1\le M$,

$$
 \boxed{\displaystyle
 \left|\log\frac{\|T_{S\otimes R}\|_M}{\|T_S\|_M}\right|
       \le \frac{2s\log\beta+C^{k+1}}{2k+1}.}                          \tag{1}
$$

The constant $C>1$ depends only on $J$ and the fixed charge
and diameter bounds. In actual finite-period partition units
$\|T_S\|_M=Z_S^{1/M}$, with the static insertions supplied by
the original temporal Haar projections. No spatial seam change
or averaging over static locations enters (1).

In particular, on the original $M=N$ family with
$4\le\beta\le B_0\log N$, or at $M=\infty$,

$$
 \left|\log\frac{\|T_{S\otimes R}\|_M}{\|T_S\|_M}\right|
             \le C'\frac{\log\beta}{1+\log\log\beta}.                 \tag{2}
$$

Indeed take the integer part of
$\log\log\beta/(2\log C)$ for large $\beta$, so $C^{k+1}$
is bounded by $C\sqrt{\log\beta}$. On the remaining bounded
interval use $k=0$. Consequently, for each $\epsilon>0$ both
ratios are at most $C_\epsilon\beta^\epsilon$ there. The
[Clifford comparison (5)](wilson_clifford_static_dec12.md)
is stronger in the lower direction without spectators on
sufficiently large spatial boxes.

## 2. A local comparison and its uniform tails

The calculation below uses a temporary transfer. Choose a
bond set $I$ and turn off only the spatial **fermion** hopping
on these bonds. Retain every magnetic plaquette and all
electric convolutions. Write $\widetilde B$ for the resulting
multiplication. Both transfers on the right and left of
(1) use the same temporary change. In either space the
[coincident row estimate (7)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
gives

$$
 e^{-C_J |I|} B\le\widetilde B\le e^{C_J |I|}B.                       \tag{3}
$$

Indeed interpolate one bond strength at a time in $[0,1]$.
Every partially reduced spatial shift is a contraction, so
the canonical spatial one-body lower bound $1+m$ holds.
The two hop derivatives are six pairs of unit rows in the
coherent integral and the two-sided relative form derivative
has norm at most $12/(1+\min J)$. Integrate its scalar bound
on each fixed vector. Tensoring with static identities, projecting
and taking congruence with $K^{1/2}$ preserve the inequalities.
Eigenvalue order thus changes either log norm by at most $C_J|I|$.

Through §4 write $G=\widetilde B^{1/2}K^{1/2}$,
$\widetilde T=G^\dagger G$ and $\widetilde T'=GG^\dagger$.
For a label projection $Q_{e,u}$ onto doubled spin $l_e\ge u$
on a spatial link $e$, in either sector we have

$$
 \|G Q_{e,u}\|_{2M}\le C e^{-cu}\|G\|_{2M}
                   \qquad (u\ge A\beta).                             \tag{4}
$$

Here $A,c,C$ are independent even of $I$. To verify this,
use [screening (24)–(26), (29)](../wilson_physical_flux_current/screening.md)
with [the charged singlet calculation](../wilson_physical_flux_current/ward_sectors_review.md)
and [the full mass estimate, §2](wilson_static_frames_dec12.md).
In detaching an internal region, the cost in (25) for
each additional cut bond is at most $8\beta$ in magnetic
log weight plus the constant in (3). Already absent fermion
hops cost zero. The exterior transfer in each fixed exterior
charge block is common to the old and replacement assignments.
The interior spin bound is two plus the fixed total static spin
there. At boundary sites the exterior representation now includes
any static leg there, so the same polygon inequality with the
internal spins holds. Thus the energy thresholds in (26), (29)
are uniform in all pre-existing cuts. The cost
$\log(\lambda_0/\lambda_l)$ is at least $c l\log(1+l/\beta)$
above a large multiple of $\beta$, by the Bessel recurrence.
Equation (29) for the one-bond set gives (4) upon taking the
square root. This is a bound on the repeated projection in
its own sector, stronger than a single thermal probability bound.

The variation estimate [static frames (2)–(5)](wilson_static_frames_dec12.md)
also holds uniformly with $\widetilde B$. In its double commutator
the first term uses the second label moment bounded by $C\beta^2$
from (4) and the one-insertion Hölder inequality. The other
term uses up to two derivatives of the spatial multiplication.
The fermionic derivative is unchanged on present hops with
the same coincident bound, and zero on absent ones. The scalar
part is unchanged throughout. Consequently the spatial density
in $(\widetilde T')^M/\operatorname{Tr}(\widetilde T')^M$
still has each single-link derivative bounded in integral
absolute value by $C\beta$, in each static sector separately.

## 3. Moving a word through arbitrarily many factors

Use subscripts $\mathrm{in},\mathrm{out}$ for the two sectors
in either order. Write $P_{\rm in},P_{\rm out}$ for their physical
projections. A word below means the restriction
$P_{\rm out} X P_{\rm in}$ of a word $X$ from
[exact kinetic transport, §3](wilson_casimir_interpolation_dec12.md),
with matrix coefficients acting on static indices only. We keep
the projections implicit in operator products between the two
spaces. In particular $\widetilde B$ commutes with both projections.
Suppose the length bound is $b\ge1$ and the coefficient norm
is at most one. In bounds for sums multiply by the coefficient
sum. Write $C_b=[C(1+b)]^{C b}$ with $C$ enlarging when needed.

At the last half factor we have

$$
         \|\widetilde B^{1/2} X K_{\rm in}^{1/2}\|_{2M}
                        \le C_b\|G_{\rm out}\|_{2M}.                 \tag{5}
$$

Here and below the multiplication before $X$ acts on the output.
To see (5) factor out $G_{\rm out}$ on the left. The other map
is $K_{\rm out}^{-1/2} X K_{\rm in}^{1/2}$ on finite harmonics.
Use the list of all links in the word, of size at most $b$.
For a fixed output tuple with maximum doubled label $u$, each
derivative divided by $\beta$ costs at most $C(1+(u+b)/\beta)$,
since the label changes by at most one per fundamental entry.
Multiplications by entries are contractions. The square root
of the kinetic ratio across the band costs at most
$[1+2(u+b+2)/\beta]^b$ by the adjacent Bessel ratios. The
numbers of nonzero blocks in each row and column are at most
$3^b$, by counting the entries on each link. On restricting
the output to maximum label at most $u$, the block Schur
bound is therefore at most $C_b(1+u/\beta)^{2b}$. All projections
here commute with tuple labels. Other link multipliers cancel.

Keep the output through $u=\lceil A\beta\rceil$ as a single
block. For higher maxima sum the shells separately, using
(4) on $G_{\rm out}$ and the maximum-label projection.
That projection splits into at most $b$ projections dominated
by individual upper tails. The remaining scalar sum is bounded by

$$
 b\sum_{\substack{u>A\beta\\\mathrm{maximum\ doubled\ labels}}}
       e^{-cu}(1+u/\beta)^{2b}\le [C(1+b)]^{C b}
$$

by maximizing half the exponential against the power.
This proves (5), including convergence of the product with the
formal inverse. An empty list has no tail.

For a full factor use the exact formula (3) of the kinetic proof
and its $H_j,X_j$ for this word. We have

$$
 \begin{aligned}
 \widetilde B^{1/2}X K_{\rm in}\widetilde B
   &=\sum_{j\ \mathrm{power\ tuples}}
      G_{\rm out} H_j G_{\rm out}^\dagger
               \widetilde B^{1/2}
                 (\widetilde B^{-1}X_j\widetilde B),\\
 \|G_{\rm out} H_j G_{\rm out}^\dagger\|_M
   &\le C_b\|G_{\rm out}\|_{2M}^2 .
 \end{aligned}                                                        \tag{6}
$$

For the inequality use the last bound of (4) in the kinetic
proof and the same shell sum as in (5) on $G_{\rm out}H_j$,
then Hölder. The equality follows since
$G_{\rm out}^\dagger\widetilde B^{1/2}
=K_{\rm out}^{1/2}\widetilde B$.
There is no inverse of the full transfer. At fixed volume and
coupling all the equalities hold on smooth functions. In their
use below a rightmost smoothing convolution is present and
(4)–(6) justify the Schatten products.

Write $v$ for the spatial Wilson scalar multiplication. If the
links of $X$ are in $I$, the Fock density is independent of those
links and commutes with the projected gauge and static word
in the sense of the two spaces. Thus

$$
 \widetilde B^{-1} X_j \widetilde B=v^{-1}X_j v,\qquad
 v^{-1}\frac{D_{e,i}}\beta v
   =\frac{D_{e,i}}\beta+
       \sum_{\substack{f\ni e\\\mathrm{spatial\ faces}}}
                 D_{e,i}\!\left(\tfrac12\operatorname{tr}_{\mathbf2}U_f\right).
                                                                         \tag{7}
$$

In the first equality the projection on each end is retained.
The second is an identity before projection. The added
multiplication is a sum of words of length four with total
coefficient bounded by an absolute constant. Conjugate each
factor in order. By (4) of the kinetic proof the total length
per resulting word is at most $12b$, and the sum of coefficient
norms over all tuples and resulting words is at most $C_b$.
The support grows by at most one adjacent plaquette. Individual
words can be projected anew on both ends by linearity.
We never insert projections between derivatives of a word.

## 4. Iteration in Schatten norms

For an initial multiplication $f$ of fixed polynomial length and
coefficient sum acting on the static indices, take $I$ to include
its support and $k$ successive enlargements by adjacent spatial
plaquettes. Then $|I|\le C_0(1+k)^3$ since each enlargement
adds at most two lattice steps in spatial distance and the number
of initial links is bounded. Periodic wrapping can only decrease
the number of distinct bonds. Choose $I$ this way for the union
of all the starting multiplications in §5.

First suppose $f$ intertwines the site actions. It commutes with
$\widetilde B$ across the two sectors. For $2k+1\le M$,

$$
 \boxed{\displaystyle
 \| f(\widetilde T'_{\rm in})^k G_{\rm in}\|_{2M/(2k+1)}
              \le \exp(C^{k+1})\,\|G_{\rm out}\|_{2M}^{2k+1}.}       \tag{8}
$$

Indeed the product on the left is
$\widetilde B^{1/2} f(K_{\rm in}\widetilde B)^k K_{\rm in}^{1/2}$.
Apply (6) and (7) successively to the remaining right-hand word
for $k$ steps, then (5). There are $k$ left factors with
Schatten index $M$ and one terminal factor with index $2M$.
Their reciprocal indices sum to $(2k+1)/(2M)$. At step $r$ the
length is bounded by $b_r=12^r b_0$, with fixed $b_0\ge1$.
The logarithm of the coefficient and operator costs is at most

$$
 C_0+\sum_{\substack{0\le r\le k\\\mathrm{transport\ steps}}}
               C b_r\log(2+b_r)\le C_1^{k+1}.
$$

This proves (8) with a fixed enlarged constant. The maximum
spatial diameter of the **initial** words is fixed. No constant
here counts spatial translates in the whole volume.

## 5. Paying for the frame once

Take the [frame maps (5)–(6)](wilson_static_frames_dec12.md)
using the three based spatial plaquettes at each cluster,
the fixed cluster paths and their original representations.
Tensor every map with identity on $S$. In the direction
$S\otimes R\to S$ they are the rows $f_i$, and in the reverse
direction use their adjoints as $f_i$. The list is finite
with all the bounds required in (8). Choose the common cut
in §4. By §2 the same private-link argument gives

$$
  \sum_{i\ \mathrm{maps}}
    \frac{\operatorname{Tr}
        [f_i^\dagger f_i(\widetilde T'_{\rm in})^M]}
         {\operatorname{Tr}[(\widetilde T'_{\rm in})^M]}
                                  \ge c\,\beta^{-2s}.                \tag{9}
$$

In detail, the three columns of each frame are the imaginary
quaternion vectors of the plaquettes. Conditional on all
other links, a coordinate perpendicular to the other two columns
is a round coordinate in the private link. Integrating the
clipped-coordinate divergence and then over the other links
bounds the probability that a column lies within $h$ of
the span of the other two by $C h(1+\beta)$, by the derivative
bound of §2. Take $h=c_0/\beta$ with $c_0$ sufficiently small.
With probability at least one half all the frames have least
singular value at least $h/\sqrt3$. In the direction removing
$R$ the sum of squares then dominates $(h^2/3)^s$ times identity
by the spin embeddings. In the reverse direction take the trace
over $R$ of this same inequality, leaving $S$ unchanged.
This proves (9), including with common cluster links.

For each map the nonzero eigenvalues of
$(\widetilde T'_{\rm in})^{k+1/2} f_i^\dagger f_i
(\widetilde T'_{\rm in})^{k+1/2}$ are those of
$f_i(\widetilde T'_{\rm in})^{2k+1} f_i^\dagger$.
The latter is the product of the operator in (8) with its
adjoint. By Hölder against the remaining $M-2k-1$ powers
of $\widetilde T'_{\rm in}$, each term on the left of (9)
is at most

$$
 \frac{\| f_i (\widetilde T'_{\rm in})^k G_{\rm in}\|_{2M/(2k+1)}^2}
      {\|\widetilde T_{\rm in}\|_M^{2k+1}}
 \le \exp(2C^{k+1})
       \left(\frac{\|\widetilde T_{\rm out}\|_M}
                  {\|\widetilde T_{\rm in}\|_M}\right)^{2k+1}.       \tag{10}
$$

If no powers remain the trace is just the trace norm of that
positive product. Combining (9)–(10) in both directions and
restoring (3) costs at most another
$2C_J(2k+1)|I|$ in the numerator of (1).
This is bounded by a fixed exponential in $k+1$. Adjusting
$C$ proves (1) at finite $M$. For each fixed $k$ send $M$
to infinity at fixed spatial lattice, mass and coupling,
using compactness and the finite third moment of each transfer.
This proves (1) for operator norms.

The estimate controls the log ratio **per time step**. It does
not bound the full partition ratio by a constant for large
period, prove a uniform upper bound in (2), or resolve the
physical Ward mass. The proof never assumes cancellation in
the spacetime Pfaffian, even for negative mass.

[Finite checks](check_wilson_static_iteration_dec12.py)
test the projection order, exact factorization, repeated
transport, norm exponents and the growth estimates.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
