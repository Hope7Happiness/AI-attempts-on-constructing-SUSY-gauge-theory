# A polynomial comparison for static sectors in the thermal Wilson trace

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **596e349550ee9921d83db491597bdb181b0ce8cb**.
[Physical tail input](wilson_thermal_tails_dec12.md)
**d59f7ea738c37cbe26752c930706c735d6f50430**.

## 1. Claim

Use the original periodic $N^3$ spatial gauge and Fock variables,
$N\ge8$, with integer thermal time $M\ge3$, $\beta=4/g^2\ge4$ and real
$m$ in a fixed compact interval $J\subset(-1,\infty)$. Keep the
canonical Majorana trace in [the pressure proof, §2](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md).
Use the [static spaces of the Ward insertion](../wilson_physical_flux_current/ward_sectors_review.md).
Each cluster of static factors has bounded spatial diameter and
even sum of doubled spins. The total number and spins of the
factors are bounded. Clusters can meet or be arbitrarily far apart.
Write $R$ for their tensor product and $s$ for the sum of their
spins, an integer. At each time slice tensor all original factors
with the static identity and restrict to invariants for the diagonal
site gauge actions. This gives the physical space with charges $R$.
The sector without charges has label $1$.

As in [the tail proof](wilson_thermal_tails_dec12.md), write $B$
for the spatial Wilson times Fock multiplication, $K$ for the
positive kinetic convolution. Put $G=B^{1/2}K^{1/2}$,
$T_R=G^\dagger G$ and $T'_R=GG^\dagger$ in the indicated sector.
The uncharged transfer is $T=T_1$. For the Schatten $M$-norm,
including $M=\infty$ for operator norm, we prove

$$
 \boxed{\displaystyle
 C^{-1}\beta^{-2s}\le
 \frac{\|T_R\|_M}{\|T\|_M}\le C\beta^{2s}.}                            \tag{1}
$$

Here $C$ depends only on $J$ and the fixed charge and diameter
bounds. For finite integer $M$ the ratio is exactly the $M$th root
of the partition ratio. The proof improves the two exponential
bounds in the [charged-sector comparison](../wilson_physical_flux_current/ward_sectors_review.md).
It uses no positivity of the spacetime Pfaffian. The gain applies
in particular to any bounded number of steps with static legs.

## 2. Variation of the spatial density in one link

In either sector $R$ or $1$ write $P$ for the Gauss projector,
$\mathcal T=K^{1/2}BK^{1/2}$ on the unprojected space including
the given static identity, and $Z=\operatorname{Tr}P\mathcal T^M$.
The physical space is nonempty by the parity-path and singlet
construction in the charged-sector proof. Write $w$ for the scalar
spatial density relative to product Haar in $(T'_R)^M/Z$, or its
uncharged counterpart. It is nonnegative and integrates to one.
We show for any given spatial link $e$ and each of its three
left derivatives $D$ with generators $-i\sigma_j/2$,

$$
                         \int |Dw|\le C\beta .                       \tag{2}
$$

Here $\sigma_j$ are the Pauli matrices. The screening bounds
[(24), (29)](../wilson_physical_flux_current/screening.md) apply
in the chosen sector in **its own partition units**. In detail,
the only change in the singlet replacement is that at an interior
vertex the exterior spin is at most two plus the total static spin
there, as proved in [the charged calculation](../wilson_physical_flux_current/ward_sectors_review.md).
The mass extension in [the tail proof, §4](wilson_thermal_tails_dec12.md)
also applies after tensoring with the static identity. For
$l$ the doubled electric spin on $e$, (24) thus gives
$\mathbb E_R[l(l+2)]\le C\beta^2$, using the trivial bound up to
$A\beta$ and the exponential tail above. For the kinetic projection
$Q_e$ onto $l>A\beta$, (29) gives for any fixed $b>0$ on choosing
$A$ large enough

$$
                 \|G Q_e\|_{2M}^2\le C e^{-b\beta}\|T_R\|_M .           \tag{3}
$$

Indeed the nonzero eigenvalues in the squared norm are those of
$T_R^{1/2}Q_e T_R^{1/2}$, and the one-link kinetic cost
$\log(\lambda_0/\lambda_l)$ is bounded below by
$c l\log(1+l/\beta)$ there. A union on a bounded list of bonds
satisfies the same bound with the sum of the constants, using order
on the event projections before congruence and the triangle
inequality. The analogous formulas hold in sector $1$.

The [canonical coincident bounds (7)–(8)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
give in the full Fock space

$$
        \|B^{-1/2}(D^jB)B^{-1/2}\|\le C_J\beta^j,\qquad j=1,2 .
$$

One or two derivatives of the spatial fermion action give bounded
combinations of unit row pairs or four rows, all on one bond,
since adjoint link derivatives have bounded norm. Take the joint
coherent map at the common time. The logarithmic derivatives of
the scalar weight cost at most $C\beta$ each from its four faces.
For one colored generator use the double commutator from
[the unprojected calculation](../wilson_physical_flux_current/tube_review.md),

$$
\begin{aligned}
 \operatorname{Tr}P\mathcal T^{M-1}D^\dagger\mathcal T D
 &=\operatorname{Tr}P\mathcal T^M D^\dagger D
  +\tfrac12\operatorname{Tr}P\mathcal T^{M-1}
                   K^{1/2}(D^2 B)K^{1/2}\\
 &\le C\beta^2 Z .                                                    \tag{4}
\end{aligned}
$$

Indeed $D$ commutes with $K$. In expanding
$[D,[D,\mathcal T]]$ cycle only $\mathcal T$ through $P$.
The first term is at most $Z\mathbb E_R[l(l+2)]/4$ by the
Casimir. The second uses the two-sided relative form bound just
proved. Even if $D$ takes an invariant state out of the physical
space, the middle $\mathcal T$ in (4) acts on that full space.
At fixed finite volume the Bessel decay makes all displayed
derivatives against $K^{1/2}$ trace class, justifying cyclicity.

Choose orthonormal physical eigenvectors $v_j$ of $\mathcal T$
with eigenvalues $\tau_j>0$. For $Y_j=K^{1/2}v_j$ one has

$$
 Z w(U)=\sum_{j\ \mathrm{states}}\tau_j^{M-1}
                   \langle Y_j(U),B(U)Y_j(U)\rangle .
$$

Differentiate the terms. The ones differentiating $B$ cost
$C\beta Z$ in integrated absolute value. The other two cost
together at most

$$
 2\sqrt Z
 \left(\sum_{j\ \mathrm{states}}\tau_j^{M-1}
         \|B^{1/2}K^{1/2}D v_j\|^2\right)^{1/2}
 =2\sqrt Z\,(\operatorname{Tr}P\mathcal T^{M-1}
                   D^\dagger\mathcal T D)^{1/2}.
$$

The finite sums converge with their first derivatives in $L^1$
by the same estimate on the tails. This gives (2).

## 3. An equivariant frame with finite representation degree

At a cluster base vertex take the three positive spatial
plaquettes in planes $12,23,31$. Use the three vectors
$\boldsymbol q_i$ from their based fundamental holonomies
$U_i=q_{0,i}1-i\boldsymbol q_i\cdot\boldsymbol\sigma$.
Each plaquette has a link absent from the other two. The
$3$ by $3$ matrix $F$ with these columns transforms by the
adjoint action on the left.

Fix the other links, including the other two plaquettes. Let $u$
be any measurable unit three-vector perpendicular to their two
vectors. As a function of the private link,
$f=u\cdot\boldsymbol q_i$ is a unit coordinate on the round
unit three-sphere after an isometry, since left multiplication,
right multiplication and inversion of unit quaternions are
isometries. Thus $|\nabla f|^2=1-f^2$ and $\Delta f=-3f$ in
that variable. Put $H_h(f)=\max(-h,\min(h,f))$ for $0<h<1/2$.
Integration by parts in this one variable and then integration
over all remaining variables gives

$$
\begin{aligned}
 (1-h^2)\Pr_w\{|f|<h\}
 &\le \int w\,H_h'(f)|\nabla f|^2\\
 &=-\int H_h(f)\big(w\Delta f+\nabla w\cdot\nabla f\big)
 \le C h(1+\beta).
\end{aligned}                                                        \tag{5}
$$

The orthonormal derivatives of the round sphere are twice the
three derivatives in (2). One may smooth the scalar clip and pass
to the limit. No derivative acts on $u$. If a column is at
distance less than $h$ from the span of the other two, then
$|f|<h$. The possible choices of $u$ need
no equivariance for this probability estimate.

Take $h=c/\beta$ with $c>0$ sufficiently small. By (5) and the
union bound, with probability at least $1/2$ all three distances
at every cluster base are at least $h$. On this event $F$ has
least singular value at least $h/\sqrt3$. Indeed the row of
$F^{-1}$ dual to a given column has Euclidean norm equal to the
reciprocal of its distance from the other span. Clusters can use
the very same links. No joint independence is invoked.

Transport each cluster's legs to its base by fixed paths of
bounded length using their actual representation matrices. The
transport is unitary and intertwines the gauge actions with the
tensor action at the base. Decompose the resulting tensor
representation into irreducibles including every multiplicity
by unitary Clebsch–Gordan maps. Each resulting spin $j$ is an
integer by cluster parity and is at most the sum of spins in
that cluster. Embed its space isometrically into $j$ tensor
copies of the complex adjoint representation using the highest
spin summand, using the scalar for zero.

On the embedded spaces apply $(F^\dagger)^{\otimes j}$, keeping
all output coordinates and the orthogonal direct-sum labels.
Tensor the resulting arrays over clusters. This gives finitely
many rows $f_i(U)$ mapping charged fibers to scalars, with

$$
 \sum_{i\ \mathrm{rows}} f_i^\dagger f_i\ge(h^2/3)^s 1
   \quad\text{on the event above},\qquad
 \sup_U\sum_{i\ \mathrm{rows}}\|f_i\|^2\le C .                           \tag{6}
$$

In fact $f_i(U^\gamma)R(\gamma)=f_i(U)$ for site rotations
$\gamma$ in the link convention taking the far endpoint into
the near one. Hence multiplication by $f_i$ maps the physical
charged space into the neutral one. Multiplication by the adjoint
row maps back. For the reverse comparison the sum
$\sum_{i\ \mathrm{rows}} f_i f_i^\dagger$ is the fiber trace of
the left side of (6). Both directions commute with $B$ including
its square root, since these matrices act on the static indices
only. The rows are polynomials of uniformly bounded degree on a
bounded list of links. This follows from realizing each spin
as a symmetric power of the fundamental and using
$U^{-1}=U^\dagger$ on the group.

## 4. Moving the frame through half a kinetic factor

Take either sector as input, the other as output. Write $G_{\rm in}$
and $G_{\rm out}$ for their respective maps. Let $f$ be one of
the rows in the chosen direction. In the input take $P_L$ to
project the bounded list of frame links to doubled spins
$l\le L=\lceil A\beta\rceil$, leaving all others unchanged. All
these projections commute with gauge transformations. Then

$$
              \|K_{\rm out}^{-1/2} f K_{\rm in}^{1/2}P_L\|
                   \le C_A .                                        \tag{7}
$$

For this formula use the full kinetic convolution on the two
spaces. Group by the tuple of affected link labels. Other link
convolutions cancel, and the gauge restriction commutes with
each tuple projection. If the degree on a link is at most $d$,
the output label $l'$ satisfies $|l-l'|\le d$ by the tensor
product rule. The ratio on this block is the square root of
$\lambda_l/\lambda_{l'}$. By the [Bessel comparison](../wilson_physical_flux_current/screening.md),

$$
 1\le\lambda_l/\lambda_{l+1}=I_{l+1}/I_{l+2}
       \le 1+2(l+2)/\beta .
$$

On the indicated range the ratio across at most $d$ steps is
bounded uniformly. Each row and column has at most
$(2d+1)^k$ blocks for $k$ affected links. Each block norm
before the ratio is at most $\sup\|f\|$. The row and column
bound proves (7) first on finite harmonic sums, then by density.
There is no inverse on the neglected high labels in the estimate.

Let $T'_{\rm in},T'_{\rm out}$ be the spatial-centered transfers.
By (7), commuting $f$ with $B^{1/2}$,

$$
 \| f G_{\rm in}P_L\|_{2M}
   \le C_A\|G_{\rm out}\|_{2M}.
$$

On the complement apply (3) in the input sector. Splitting
$f T'_{\rm in}f^\dagger$ into the two positive parts according
to $P_L+(1-P_L)$ now gives

$$
 \| f T'_{\rm in}f^\dagger\|_M
 \le C_A^2\|T'_{\rm out}\|_M+C e^{-b\beta}\|T'_{\rm in}\|_M .          \tag{8}
$$

For the lower comparison use the input spatial density. Cyclicity
and Schatten Hölder give

$$
\begin{aligned}
 \frac{\operatorname{Tr}(T'_{\rm in})^M f^\dagger f}
      {\operatorname{Tr}(T'_{\rm in})^M}
 &\le
 \frac{\|(T'_{\rm in})^{1/2}f^\dagger f(T'_{\rm in})^{1/2}\|_M}
      {\|T'_{\rm in}\|_M}
 =\frac{\|f T'_{\rm in} f^\dagger\|_M}{\|T'_{\rm in}\|_M}.
\end{aligned}
$$

All products following the trace sign in this formula are inside
the trace. Sum over the rows. Equations (5)–(6) give a lower
bound $\tfrac12(h^2/3)^s$ on the sum at left. Choose $b$ and
$A$ so that the total high-label error in (8) is less than half
that bound for all $\beta\ge4$. This is possible since (29) of
the screening proof has a fixed prefactor above its threshold,
and increasing $A$ raises the exponent without changing that
prefactor. This proves (1) for the finite periods in both
directions. Sending $M$ to infinity at each fixed spatial
lattice proves the operator-norm version.

## 5. Physical words at overlapping times

Let $O$ be any product of a fixed number of gauge-invariant
polynomials of bounded lattice diameter and degree in the
fundamental link entries, their conjugates and ordered canonical
gluino rows of bounded coefficients. Keep temporal extent less
than half the period for each local word. Allow arbitrary
positions, coincidences and ordering. If the sum of absolute
scalar coefficients and extra factors is at most $C\beta^d$,
with a bounded number of monomials, the physical coefficient
satisfies

$$
              |\langle O\rangle_m|\le C'\beta^{d+2
                   \sum_{t\ \mathrm{transitions}}s_t}.              \tag{9}
$$

Use the worst sum among the contracted terms, where $s_t$ is
the total spin of static legs across the given cut. To see
the source assignment, use [the temporal-link identity and
joint row of (35)–(38)](../wilson_physical_flux_current/ward_compression.md).
An invariant word can first be expressed with invariant tensors
at the sites by gauge averaging. A temporal matrix contributes
its actual representation to the site Haar projector at its cut.
In a local word the number of half-integer legs through a cut
is even by applying the central sign at all sites on one side
of that cut with a second cut outside the word. The clusters
of legs of each word thus obey the hypothesis separately.

At a slice the row between adjacent static spaces is
$G_{\rm left}^\dagger H G_{\rm right}$ with the entire ordered
Berezin polynomial at that slice. Its relative matrix $H$ has
bounded norm after extraction of the scalar coefficients, by
the complete coincident estimate in §2 and unitarity of the
spatial factors. Schatten Hölder with exponent $2M$ on each
of the $2M$ half steps supplies one $\|T_{R_t}\|_M$ per
transition. Divide by $Z_1=\|T\|_M^M$ and apply (1).
No sector is inserted across an unmarked long gap. This proves
(9) in the original orientation with the actual seam sign.

In particular any fixed product of the original currents
$S_\mu/g$ from [the Wilson Ward identity (4)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md)
has only polynomial growth in $\beta$ even at collisions.
Along $\beta$ of order $\log N$ this is enough to discard sets
of relative counting size $O(N^{-\epsilon})$, $\epsilon>0$,
in normalized lattice averages with bounded weights. Physical
engineering powers, renormalization, growing strings of charges
and Ward cancellations require separate estimates.

[Finite checks](check_wilson_static_frames_dec12.py) test the
angular, frame, relative operator and projection identities.
