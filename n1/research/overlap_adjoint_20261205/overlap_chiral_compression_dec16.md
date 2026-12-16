# A fourth-root bound for chiral compression

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Adjoint overlap, overlap-adjoint-20261205, B08.5 and C14–C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root/chiral.
16 December 2026. Input `ca71f3f1d8a4b23e5a449a39193fc5a2a963ba57`
on #595 and the [two-history depth calculation](overlap_chiral_depth_dec16.md).

Keep precisely the thermal measure, widths, matched intermediate
gauge links, density bodies, and all symbols of that calculation.
In its §3, for the operator and Hilbert–Schmidt norms we improve the
two-history estimate to
$$
 (\rho_1\rho'_1)^{1/4}\|S-S'\|\le\|A-A'\|.                        \tag{1}
$$
The gain applies even with different indices. The scalar step §4
then gives
$$
 \sqrt{p_cp'_c}\,\|A_c-A'_c\|
 \le t\sqrt{p_bp'_b}\,(\rho_1\rho'_1)^{1/4}\|A_b-A'_b\|.           \tag{2}
$$
This retains a determinant gain on the right without sacrificing
the dilation $t=(b+1)/(c+1)$. The original noise contacts, kernel
saturation, gauge law and seam are unchanged.

## 1. Eliminate one chiral pair

It suffices to consider positive final bodies. Otherwise the left
side of (2) vanishes and the history with a zero input body can
be assigned zero weight throughout. Complete the interscale rows
as in the depth calculation. Eliminate the complementary coordinates
one quaternionic line at a time, in a common order. Each line $W$
consists of a pair of spin coordinates of chirality $\epsilon=\pm1$
in one completed site-color direction. These are intermediate matrix
operations on the original Schur complement.

At such a step let $A$ denote the incoming circle matrix, $S$ its
Schur complement, and $i$ the isometric inclusion of $W$.
The block $i^*Ai=d1_2$ is scalar since its product on the left
by the two-dimensional charge matrix is skew. It is Hermitian by
$A^*=\gamma A\gamma$. The circle identity gives $0\le d\le1$, and
if $d=0$ it kills the entire input line since $A^*A=\operatorname{Re} A$.
That would make the remaining complementary block singular. Positive
bodies guarantee that block is invertible at every step by the
determinant product for elimination. Thus $d>0$. Each Schur step
preserves the circle, adjoint and charge identities by §3, and the
product of these pivots $d$ is $\rho_1=|\det H|^{1/2}$. If the
initial complementary block is singular, (1) holds in the zero-weight
sense of the depth calculation.

Consider the Hermitian involution $R=\epsilon\gamma(2A-1)$ and its
positive eigenspace $E$. Embed the positive eigenspace $E_s$ of
$R_s=\epsilon\gamma_{W^\perp}(2S-1)$ in the retained coordinates.
Then $E_s=E\cap W^\perp$, with dimension $\dim E-2$.
Indeed $i^*Ri=(2d-1)1_2$, so the two columns of $(1+R)i$ belong
to $E$ and have Gram matrix $4d1_2$. They span the orthogonal
complement of $E\cap W^\perp$ within $E$ since for $y\in E$ the
inner products with these columns give $2i^*y$. For $x\in W^\perp$,
block multiplication using the Schur formula gives
$$
 \frac{x+R_sx}{2}
 =\frac{x+Rx}{2}-(1+R)i\,\frac{i^*Rx}{4d}.                      \tag{3}
$$
The right side belongs to $E$ and has zero $W$ coordinates. For
$x\in E\cap W^\perp$ it equals $x$. This proves the assertion.

By the orthogonal eigenspace decomposition and (3), for $x\in W^\perp$
$$
 \begin{split}
 \operatorname{dist}(x,E_s)^2
 &=\operatorname{dist}(x,E)^2+\frac{\|i^*Rx\|^2}{4d}
 \le d^{-1}\operatorname{dist}(x,E)^2.                             \tag{4}
 \end{split}
$$
Indeed for $y=(x-Rx)/2$ in the negative eigenspace one has
$i^*Rx=-2i^*y$ and $i^*y=((1-R)i)^*y/2$. Those two columns of
$(1-R)i$ have Gram matrix $4(1-d)1_2$.

## 2. Different ranks and both norms

For two subspaces $E,E'$ write $g(E',E)$ for the largest distance
to $E$ of a unit vector in $E'$, with value zero on a zero-dimensional
domain. Write $h(E',E)$ for the sum of squared distances to $E$ of
an orthonormal basis of $E'$. Set $u=h(E',E)$, $v=h(E,E')$,
and attach subscript $s$ to the corresponding quantities after
elimination. From (4) and $E'_s\subset E'$ we have
$$
 g(E'_s,E_s)\le d^{-1/2}g(E',E),\qquad d u_s\le u,\qquad d' v_s\le v.
$$
For the sum inequality extend the smaller orthonormal basis inside
the larger space. These identities use the same $\epsilon$ on
both sides of the comparison.

For clarity, the operator norm of $(R-R')/2$ is the larger of the
two directed $g$ values. In fact on $E'$ its image lies in the negative
space of $R$ and the norm on each vector equals its distance to $E$.
On the negative space of $R'$ the image lies in $E$ and this
restriction is adjoint to the reverse comparison restricted to $E$,
up to sign. The images are orthogonal. The Hilbert–Schmidt norm
squared is therefore $u+v$. Multiplication by $\epsilon\gamma$
gives exactly the same two norms for $A-A'$. These facts also
hold after elimination.

If the ranks agree, the two directed $g$ values coincide. Indeed the
matrix of inner products of orthonormal bases is square, and its
smallest singular value squared subtracted from one gives either
squared distance maximum. If both spaces are zero the claim holds
directly. Thus the operator norm gains the smaller of $d^{-1/2}$
and $(d')^{-1/2}$, at most $(dd')^{-1/4}$. For unequal ranks the
input operator norm is one and the output is at most one.

For the Hilbert–Schmidt norm $u-v=\dim E'-\dim E=u_s-v_s$,
since each sum subtracts the same sum of squared basis inner products
from the respective domain dimension. Multiplying the two directed
bounds now gives
$$
 dd'(u_s+v_s)^2
 =4dd'u_s v_s+dd'(u_s-v_s)^2
 \le4uv+(u-v)^2=(u+v)^2.
$$
This gives the fourth-root bound also for different indices. Repeating
the single-pair inequality proves (1).

## 3. The weighted trace and sharpness

At the fixed conditioning of §5 of the depth calculation let $w=p_b
\sqrt{\rho_1}$, set to zero on a zero input body and on singular
complements. Write $Z_w=\int w$ and let $V_w$ be the variance of
$A_b$ in this law normalized when positive. Squaring (2) and integrating
the two independent histories gives
$$
 (Z_c^{\rm fib})^2\operatorname{Tr}V_c
 \le t^2 Z_w^2\operatorname{Tr}V_w
 \le t^2 Z_b^{\rm fib} Z_c^{\rm fib}\,
       \frac{\operatorname{Tr}V_w}{\inf \rho_2}
$$
when $Z_c^{\rm fib}>0$, by Cauchy–Schwarz and $p_c=p_b\rho_1\rho_2$.
Here the infimum is over positive $w$ support and $\rho_2\ge
t^{n_c/2}>0$. The first inequality holds with the same null-fiber
convention as the depth calculation and is at least as strong as the
earlier two-copy bound because $w\le p_b$ pointwise in that integral.
The second inequality exhibits the remaining scalar cost, which can
depend strongly on rank. Uniform physical normalization remains open.

The exponent in (1) is sharp for the algebraic matrix hypotheses.
Use four quaternionic coordinates with signs $(+,+,-,-)$, all real
entries repeated on both spin partners. For $0<d<1$ let
$u=(\sqrt{1-d},\sqrt d\cos\theta,\sqrt d\sin\theta)$ and
$R=\operatorname{diag}(1_3-2uu^*,-1)$. Take $A=(1+\gamma R)/2$
and eliminate the first and last coordinates. Both pivots are $d,1$
in that order. Against $\theta=0$, the original operator distance
is $\sqrt{1-(1-d+d\cos\theta)^2}$ by the two-dimensional restriction
to the span of the two unit vectors. The remaining reflection on
two coordinates is $1_2-2zz^*$ for $z=(\cos\theta,\sin\theta)$,
so the output distance is $|\sin\theta|$. The quotient tends to
$d^{-1/2}$ as $\theta$ tends to zero, and the Hilbert–Schmidt ratio
is identical since both nonzero singular values coincide before spin
doubling. This example tests the matrix estimate only.

Run `python3 -I -B check_overlap_chiral_compression_dec16.py` in
this directory for independent exact matrix checks.
