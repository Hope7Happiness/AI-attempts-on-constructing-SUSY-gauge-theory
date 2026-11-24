# First-moment-preserving truncation of the three-link Ward kernel

**Input and scope.** Use the three-link part $K_N$ of the cubic gluino
variation in [Section 11 of the pinned construction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/31d8da93fc60404b9d335795097b7e55df925c7a/n1/quartic_compatibility.md#11-norms-of-the-cubic-supersymmetry-variation-on-the-compact-lattice).
Factor out the constant supersymmetry parameter. The input is the
period-uniform bound $\|K_N(n)\|\le C(1+|n|)^{-13}$ in the twelve relative
coordinates, and zero total kernel sum. These statements concern this
homogeneous coefficient, not the complete variation or the Ward identity.
Take odd $N$, shortest signed coordinate representatives, $|n|=|n|_\infty$,
and $1\le R<N/4$. The input bound still holds after changing its constant.

## Finite construction

Define $M_0=\sum_{|n|>R}K_N(n)$ and $M_j=\sum_{|n|>R}n_jK_N(n)$ for
$1\le j\le12$. The replacement kernel is

$$
 K_{N,R}=\mathbf 1_{|n|\le R}K_N
   +M_0\delta_0+\sum_{j=1}^{12}\frac{M_j}{2R}
           (\delta_{R e_j}-\delta_{-R e_j}).
$$

The anchor contributes only to the total mass. Each pair has mass zero
and contributes exactly $M_j$ to its own first moment and zero to all
others. Thus the difference annihilates every affine input in the chosen
relative coordinates. The formulas hold for coefficient tensors componentwise.
The coordinates, not just the residues, enter the moments.

[WardFirstMoments.lean](WardFirstMoments.lean) proves the denominator-free
finite mass, coordinate moments, stencil support, and corrected affine
output identities after multiplying by $2R$. Its scalar integer statement
allows arbitrary dimension and a list of distinct active coordinates;
using each coordinate once tests all first moments. The example checks
two nonzero moments with opposite signs. The four audited theorems
report only propext and Quot.sound in Lean 4.19.0.
The analytic estimates below are separate proofs, not Lean theorems.

## Analytic bounds

In twelve dimensions the number of offsets at radius $r\ge1$ is
$(2r+1)^{12}-(2r-1)^{12}\le24(2r+1)^{11}$: cover the shell by its
twenty-four faces. Summing the assumed decay over the omitted shells gives
absolute moments of orders zero, one, and two bounded respectively by
$C/R$, $C[1+\log(N/R)]$, and $CN$. Consequently

$$
 \|K_N-K_{N,R}\|_{\ell^1}\le C\frac{1+\log(N/R)}{R}.
$$

The same estimate bounds the trilinear operator norm from
$\ell^6\times\ell^6\times\ell^6$ to $\ell^2$: translations preserve site
norms and Hölder applies to each product separately. This bound does not
require smooth inputs. If the first tail moments vanish, the constant-only
correction already suffices and has the sharper $C/R$ rate.

**The logarithm cannot in general be dropped using only the source's
absolute decay and zero total mass.** For example, take the scalar odd
kernel $\operatorname{sgn}(n_1)(1+|n|)^{-13}$ on the shortest
representatives. At each omitted radius $r$, the two faces $n_1=\pm r$
alone give a positive first moment of at least $c/r$. For any correction
$A$ supported in $|n|\le R$ with the same first moment,
$R\|A\|_1\ge |\sum_n n_1A(n)|=|M_1|$.
Thus the worst-case absolute correction cost is at least
$c\log(N/R)/R$ for sufficiently large $N/R$. This example has zero
total mass. It is not a lower bound for the actual Ward kernel or
its trilinear operator norm.

**Prescribed smooth inputs.** Write $a=\ell/N$ with fixed physical
period $\ell$. Suppose the three inputs are sampled from periodic fields
with uniformly bounded physical $C^2$ norms in a common frame.
Their tensor product as a function of the twelve translations has an
affine Taylor polynomial in $a n$ and remainder bounded by $C a^2|n|^2$.
Apply the difference kernel to the remainder. The original tail contributes
at most $C a^2N$; the correction contributes at most
$C a^2R[1+\log(N/R)]$. This is $O_\ell(a)$ pointwise, in particular
at $R=\lceil\sqrt N\rceil$, where the physical support shrinks as
$O(\ell/\sqrt N)$. For comparison, bounding the constant-only tail
with only the first absolute moment and a Lipschitz test gives
$O(a[1+\log(N/R)])$ by the same shell count.
Common-frame smoothness is not assumed for generic fluctuating compact
links. No estimate on the full quantum Ward identity, the physical
running-coupling limit, or reflection positivity follows.
