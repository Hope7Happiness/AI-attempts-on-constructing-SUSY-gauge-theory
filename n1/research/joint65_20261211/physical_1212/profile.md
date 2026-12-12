# Physical quartet weights and removal of weakly projected modes

Li Botao (李博滔), operator. ChatGPT GPT-6 /root/charges, internal AI author.
Issue #305, C14 and C18. Input b269cb361075db617fe1ebf15dbb9d66de2fc45b.
Use [occupation §1](occupation.md) throughout, including its $Y=Q_b\Pi_h$,
$P,J,X,F(t),p'(D),Y_0,z$ and $x_i$. Here $t\in[0,\nu]$, $\nu=(bc)^{-1}$.
All results hold at each original field, before the gauge integration.
They allow the softest nonzero quartets to have arbitrarily little
effect on the estimate if their physical projections are small.

## 1. The two chiral projections

If $Y_0$ annihilates any nonzero kernel vector then $F=0$. Otherwise write $2d_\pm$
for the complex chiral kernel dimensions. The two terminal spaces
left by $P$ contain respectively
\[
 m_\pm=r/4-d_\pm\quad\text{pairs},\qquad d_++d_-=2z.
\]
We use orthonormal pairs $(v,\mathrm{spinJ}\,\bar v)$.
This antiunitary squares to $-1$, preserves chirality and commutes
with $D,J,Y,P$ by [the original reality identities](../../overlap_adjoint_20261205/spectral_mass.md).
It differs by the chirality factor from the antiunitary preserving
individual nonreal eigenspaces. Orthogonality within a pair follows
by applying the antiunitary to both arguments of their inner product.
An invariant subspace splits into such pairs by orthogonal complementation.

List $0<s_i<1$ once per fine singular quartet, so $p'(D)=\prod_i s_i^2$.
Write $j_i=\sqrt{1-s_i^2}/s_i$. Choose paired singular frames for
$J$ from negative to positive chirality, with one isometry $U_i^\pm$
of two complex columns in each chirality per $i$. Indeed
$J^*J=|D|^{-2}-1$ off the kernel, and $J$ is odd and skew-Hermitian.
Take paired eigenvectors of $J^*J$ in negative chirality and use
$U_i^+=J U_i^-/j_i$. Skewness supplies the reverse map with minus
sign. This gives all positive singular slots of $J$ on both sides.
Set
\[
 A_i^\pm=P Y U_i^\pm,\qquad
 K=X_{+-}=\sum_i j_i A_i^+ (A_i^-)^*,\qquad X_{-+}=-K^* .
\]
Use $A_I^\pm$ for the juxtaposed columns indexed by a subset $I$, and
$A^\pm$ for all columns. Define the actual squared projected volumes
in paired coordinates by ordinary complex determinants,
\[
 w_I^\pm=\sqrt{\det[(A_I^\pm)^* A_I^\pm]},\qquad
 w_\varnothing^\pm=1 .
\]
Each is between zero and one since $A^\pm$ is a contraction. A
measurable choice at degeneracies suffices, for instance by projecting
a fixed ordered basis and successively taking the first surviving
orthonormal pair. The bounds hold in every such frame.

Let $e_k(x^2)$ denote the coefficient of $t^{2k}$ in
$\prod_i(1+t^2 x_i^2)$. It vanishes for $k>m=\min(m_+,m_-)$ since
the positive $x_i$ are exactly the singular values of $K$ once per
pair. For $0\le k\le m$ we have
\[
 \begin{split}
 e_k(x^2)&\le
 \left(\sum_{|I|=k}\sqrt{w_I^+w_I^-}\prod_{i\in I} j_i\right)^2,\\
 e_k(x^2)&\le \sum_{|I|=k} a_I\prod_{i\in I}j_i^2,
 \qquad a_I=w_I^+,\quad w_I^-,\quad\text{or}\quad
                \sqrt{w_I^+w_I^-}.
 \end{split}                                                     \tag{1}
\]
Each choice in the second line applies to the whole sum. In
particular a quartet with either partner annihilated has zero
weight in both simultaneous estimates. A charged kernel reduces
the maximum number of remaining quartets to
$r/4-z-|\operatorname{index}(D)|/4$.

## 2. Proof of (1)

For any matrix $B$ intertwining the paired antiunitaries and any
nonnegative scalar weights $u_i$ repeated on pairs,
\[
 \sqrt{\det(1+B\,\operatorname{diag}(u_i1_2) B^*)}
   =\sum_I \sqrt{\det(B_I^*B_I)}\prod_{i\in I}u_i.                \tag{2}
\]
Indeed, holding the other weights fixed gives a positive definite
matrix $H$ plus $u_i B_iB_i^*$. The determinant update is
$\det(1_2+u_i B_i^*H^{-1}B_i)$. A two by two intertwiner is of
the form $\left(\begin{smallmatrix}a&b\\-\bar b&\bar a\end{smallmatrix}\right)$
in pair bases, hence Hermitian ones are real scalars. The square
root is therefore affine in each weight. To extract the coefficient
for $I$, set all its entries to $u$ and the others to zero, divide
by $u^{|I|}$ and send $u$ to infinity. Swapping the rectangular
factors gives $\sqrt{\det(u^{-1}1+B_I^*B_I)}$ in this limit.
This proves (2) including linearly dependent columns. Setting all
weights equal and comparing with the paired eigenvalues of $BB^*$
shows
\[
  \sum_{|I|=k}w_I^\pm\le {m_\pm\choose k}.
\]
Also when $B$ has $k$ output pairs the coefficient of $u^k$ is
$\sqrt{\det(BB^*)}=\sum_{|I|=k}|\det B_I|$. Applying this last
identity to the adjoint of $A_I^\pm$ expresses $w_I^\pm$ as the
sum of absolute square-submatrix determinants over output pair
subsets of size $k$.

We need one triangle inequality for $k$ output pairs and $k$ input
pairs. For paired column matrices $B_i,C_i$ of two columns and
nonnegative $u_i$,
\[
 \sqrt{\left|\det\sum_i u_i B_i C_i^*\right|}
 \le \sum_{|I|=k}\sqrt{|\det B_I|\,|\det C_I|}\prod_{i\in I}u_i.
                                                                    \tag{3}
\]
For one variable write $f(u)=\sqrt{|\det(H+u B_i C_i^*)|}$.
If $H$ is invertible, the two by two update gives
$f(u)=f(0)\sqrt{|1+ua|^2+u^2|b|^2}$ with $a,b$ from the pair
matrix $C_i^*H^{-1} B_i$. The triangle inequality bounds this by
$f(0)+u\lim_{v\to\infty} f(v)/v$. The limit is the square root of
the modulus of the quadratic coefficient of the determinant,
continuous in $H$ since this update has rank at most two. Invertible
paired matrices are dense by real scalar shifts, so the bound holds
also at singular $H$. Apply the bound successively in every
variable. The two operations at each step take a value at zero or
extract the leading quadratic coefficient under the square root.
Both preserve the remaining one-variable bounds by limits. The
determinant is homogeneous of degree $2k$ and has degree at most two
in each weight. Only $k$ selected variables survive. On those
variables alone the matrix is
$B_I\operatorname{diag}(u_i1_2) C_I^*$, giving (3).

Choose terminal pair bases that give a rectangular singular-value
diagonal for $K$, by the same construction as for $J$. Use the
first $m$ paired axes on both sides for matching, padding the
diagonal by zeros. For $L$ a $k$-subset of these axes let
$w_{L,I}^\pm=|\det (A_I^\pm)_L|$, restricting to the indicated
output pairs. By (2),
\[
 \sum_I w_{L,I}^\pm\le1,\qquad \sum_L w_{L,I}^\pm\le w_I^\pm ,
\]
where the first sum runs over $k$-subsets and uses the row
contraction. The diagonal gives
$e_k(x^2)=\sum_L|\det K_{L,L}|$. Apply (3) to each of these blocks,
with $u_i=j_i$. The Euclidean triangle inequality in $L$ and
$\sum_L w_{L,I}^+ w_{L,I}^-\le w_I^+ w_I^-$ give the first line of
(1). For the second line, Cauchy–Schwarz inside each block gives
\[
 |\det K_{L,L}|\le
 \left(\sum_I\sqrt{w_{L,I}^+w_{L,I}^-}\right)
 \left(\sum_I\sqrt{w_{L,I}^+w_{L,I}^-}\prod_{i\in I}j_i^2\right).
\]
The first parenthesis is at most one. Sum in $L$ and apply
Cauchy–Schwarz to the remaining weights. Using instead
$(\sum_I w_{L,I}^\mp)(\sum_I w_{L,I}^\pm\prod_{i\in I} j_i^2)$
as the bound for the block proves both one-sided statements.

## 3. A sufficient original integral with physical weights

Multiplying (1) by the exact kernel factor of [occupation (1)](occupation.md)
and by $p'(D)$ cancels every apparent inverse. In particular
\[
 F(t)\le \sqrt{\det(Y_0^*Y_0)}\, t^{2z}
 \sum_{k=0}^m t^{2k}\!\!\sum_{|I|=k}
 \sqrt{w_I^+w_I^-}
 \prod_{i\in I}(1-s_i^2)\prod_{i\notin I}s_i^2.                     \tag{4}
\]
The products use only nonzero nonreal quartets. In the first line
of (1) each of the two sums can instead be multiplied by
$\prod_i s_i$, replacing $\prod_{i\in I}j_i$ there by
$\prod_{i\in I}\sqrt{1-s_i^2}\prod_{i\notin I}s_i$.
These are finite, measurable bounds even at crossings.

A separate one-sided version is a **probability mixture**.
Use the side with $m$ output pairs, write $A$ for its matrix, and
complete it to $B=[A,\,(1-AA^*)^{1/2}]$. Give the added paired
columns $j_i=0$. The corresponding one-sided polynomial bound in
(1) equals
\[
 \sqrt{\det(1+t^2 A\,\operatorname{diag}(j_i^2 1_2) A^*)}
   =\sum_{|I|=m} |\det B_I|\prod_{i\in I}(1+t^2 j_i^2).           \tag{5}
\]
The left equality with the one-sided sum is (2). For the displayed
equality take the top coefficient of (2) for $B$ with its columns
multiplied by $\sqrt{1+t^2j_i^2}$. The weights sum to one by $BB^*=1$.
Thus after restoring the prefactor each summand replaces only its
selected fine factors $s_i^2$ by $s_i^2+t^2(1-s_i^2)$. Taking the
largest possible one and bounding the projected kernel volume by
one recovers at most [terminal (2)](terminal.md) at $t=\nu$ after
the factor $c^{r/2}$ for $h=1$, since $m\le r/4-z$.

The pointwise minimum of these upper bounds at $\nu$, integrated
against $d\mu$ and divided by $Z_0$, is a sufficient test at either
width of [occupation §1](occupation.md), by [terminal (1)](terminal.md).
On missed kernels set all bounds to zero. Uniform boundedness of this
integral on the running family remains open. Cancellations within
$K$ need not be small, so we do not claim necessity for (4) or (5).

## 4. Removing any collection of weakly projected quartets

Write $\rho_i=\|A_i^+\|\|A_i^-\|$. Both singular values of each
$A_i^\pm$ coincide by the pair symmetry. Consequently
\[
 \sum_i\rho_i\le
 \sqrt{\tfrac12\operatorname{Tr}(A^+(A^+)^*)\,
       \tfrac12\operatorname{Tr}(A^-(A^-)^*)}\le\sqrt{m_+m_-}.
\]
For any set $R$ of nonzero nonreal quartets omit precisely its
summands in $K$ and their negative adjoints in $X$. Let $F_R(t)$
use this compression in occupation (1), keeping the entire original
$p'(D)$ and kernel factor. Then
\[
 e^{-t\sum_{i\in R}j_i\rho_i}\,F_R(t)
 \le F(t)\le e^{t\sum_{i\in R}j_i\rho_i}\,F_R(t).                    \tag{6}
\]
To prove this interpolate the omitted terms linearly in $X$ with
parameter $u$ from zero to one. Put $E(u)=iX(u)$, Hermitian.
The logarithm of the varying factor is
$\tfrac14\operatorname{Tr}\log(1+t^2 E^2)$.
Differentiating the determinant, its derivative is
\[
 \tfrac t2\operatorname{Tr}
 [tE(1+t^2 E^2)^{-1} E'(u)].
\]
The first matrix inside the trace has norm at most $1/2$ by
$2|v|\le1+v^2$. Each omitted term in $E'$ has rank at most four
and norm at most $j_i\rho_i$. Expanding it in singular vectors
bounds its absolute trace pairing by $2j_i\rho_i$.
Integrate and restore the possibly zero common factor. This proves
(6) with no additional factor of terminal rank.

In particular, for the first normalized column $v$ of $U_i^\pm$
with $s_i\le h$, the [actual blocking paths](../../overlap_adjoint_20261205/uv20_exact_blocking.md)
give
\[
 \|A_i^\pm\|^2=\|P Q_b v\|^2
 \le b^{-4}\sum_{\text{cells }B}\left(\sum_{x\in B}\|v(x)\|\right)^2
 \le b^{-4}\left(\sum_x\|v(x)\|\right)^2 .
\]
Each site has one isometric transport with coefficient $b^{-2}$.
Above the band the columns vanish. If the two normalized columns
are supported on $S_i^\pm$ sites respectively, Cauchy–Schwarz gives
$\rho_i\le b^{-4}\sqrt{S_i^+S_i^-}$. The displayed norm bound works
also with tails. Thus (6) can discard below-bandwidth contributions
at a bounded multiplicative cost whenever their cumulative projected
size $t\sum_{i\in R}j_i\rho_i$ is bounded. No such localization
assumption is made on the actual ensemble. True zero modes always
retain their original volume factor.

