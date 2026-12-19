# The overlap energy of a complete spin and color frame

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Li Botao, operator. OpenAI Codex GPT-6 /root, proof and checks.
19 December 2026 UTC. Input main
**bf84abdb04f781929272a6f6b8461dcd51b94dcb**.

## 1. Physical test and bound

Use $N=32\cdot3^j$, $j\ge1$, $V=N^4$, periodic $SU(2)$ gauge
links and spatial spin, antiperiodic time spin. Use every field
in the [closed support](gauge_weight.md). The November
[WilsonFrame, lap_factor, cross_bound and gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L37-L216)
and [Safe.polar_square, polar_star and overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
have blobs **db71bd3e8cf38dc64154e75552717e434acbc64d**
and **87963f7dd352d0ef4ef29b075298251b2d95ad86**.
Write $A$ for the height-one Wilson matrix called $H_0$ in the
[local form bounds (2)–(3)](plaquette_low_mode_count.md),
blob **eabdc56e95619b72c8ac73711bea90fe9a2a365f**. Use
$S=(A^*A)^{1/2}$, $X=(AA^*)^{1/2}$, $A=V_{\rm pol}S$,
$D=(1+V_{\rm pol})/2$. Thus $1/\sqrt2\le S,X\le7$.
No gap is assumed for $D$.

In **any** periodic color frame take the twelve normalized
columns with site matrix $V^{-1/2} e^{\mathrm i\pi x_4/N}1_{12}$.
The phase moves the thermal sign into a uniform factor
$e^{\mathrm i\pi/N}$ on the forward time shifts. Work below
in this representation on periodic arrays. The twelve columns
are then $\psi(x)=V^{-1/2}1_{12}$. Write $T_i$ for the resulting
shifts, with forward multiplier $U_i(x)$ on color, including
that scalar factor. The color part before the factor is the
adjoint transport in the chosen frame. The norms of matrices
of columns are Hilbert–Schmidt norms, written $\|\cdot\|_{\rm HS}$.
For a fundamental path $U(P)$ write $\|1-\operatorname{Ad}U(P)\|$
for the operator chord.

For any directions $i\ne j$ and the positive two-by-two square
$P_{ij}(x)$ based at $x$, we prove
$$
 \boxed{\displaystyle
 \frac1V\sum_{x\ {\rm sites}}\|1-\operatorname{Ad}U(P_{ij}(x))\|
 \le C\left(\|D\psi\|_{\rm HS}
        +\frac1V\sum_{p\ {\rm plaquettes}}\|1-\operatorname{Ad}U_p\|^2
       \right) .}                                                   \tag{1}
$$
Each plaquette occurs once in the last sum. The constant is
absolute and the color frame can depend on all the links.
Constant spin and color unitary changes of column basis do not
alter the energy in (1).

## 2. The full spin trace

Put $L=\sum_{i\ {\rm axes}}\mathrm{lap}_i$,
$\mathrm{lap}_i=1-(T_i+T_i^*)/2$,
$\mathrm{diff}_i=(T_i-T_i^*)/2$.
The November matrix is
$A=-1+L+\sum_{i\ {\rm axes}}\gamma_i\mathrm{diff}_i$.
Write $w^2$ for the last plaquette average in (1) and
$$
 d^2=\operatorname{Tr}\psi^*L\psi
      =\frac12\sum_{i\ {\rm axes}}\|(1-T_i)\psi\|_{\rm HS}^2
      =\frac2V\sum_{x,i\ {\rm bonds}}\|1-U_i(x)\|_{\rm HS}^2.
$$
We first gain a square on the curvature cost in the local form bound:
$$
                  d^2\le C\big(\|D\psi\|_{\rm HS}^2+w^2\big).          \tag{2}
$$

Indeed the exact cross terms give
$$
 S^2=1+B+R,\qquad
 B=\sum_{i<j\ {\rm planes}}(1-T_i)^*\mathrm{lap}_j(1-T_i)\ge0 .
$$
In $R$ the contribution per plane is
$$
 \begin{aligned}
 &\tfrac12(1-T_i)^*[1-T_i,\mathrm{lap}_j]+\text{its adjoint}\\
 &\quad+\gamma_j[\mathrm{lap}_i,\mathrm{diff}_j]
       +\gamma_i[\mathrm{lap}_j,\mathrm{diff}_i]
       -\gamma_i\gamma_j[\mathrm{diff}_i,\mathrm{diff}_j].
 \end{aligned}
$$
Every commutator is a bounded sum of differences of paths
around a plaquette. The six-plane bound gives $\|R\|\le1/2$
since each face chord is at most $1/60$ and the coefficient
cost is at most five per plane. Acting on $\psi$, each path
difference, also with at most one additional shift, has
Hilbert–Schmidt norm at most $\sqrt{12}\,w$. The frame and
thermal phases are unitary and the two orders have identical
scalar phase. The terms with $\gamma_i$ or $\gamma_i\gamma_j$
for $i\ne j$ vanish in the spin trace. In the first line
keep $1-T_i$ on the tested column. Consequently
$$
           \|R\psi\|_{\rm HS}\le C w,\qquad
           |\operatorname{Tr}\psi^*R\psi|\le C d w .                \tag{3}
$$
As $B\le S^2$, the square of the operator norm of
$(S+1)^{-1}B^{1/2}$ is at most $(7/8)^2$ by congruence.
Use $S-1=(S+1)^{-1}(B+R)$ and (3). Then
$$
 \|(S-1)\psi\|_{\rm HS}^2
 \le \tfrac54(7/8)^2\operatorname{Tr}\psi^* B\psi+Cw^2 .
$$
The coefficient is $245/256<1$. Inserting this into
$2(1-S)=(S-1)^2-B-R$ gives
$\operatorname{Tr}\psi^*(1-S)\psi\le C(w^2+dw)$.
The same trace holds for $X=\mathrm{chir}\,S\,\mathrm{chir}$
because $\psi$ includes every spin. Use
$L=2DSD^*+1-(S+X)/2$, $S\le7$ and the normality of $D$.
Absorbing $Cdw\le d^2/2+C'w^2$ proves (2).

## 3. A two-gamma coefficient of the polar equation

Use subscript $\rm f$ for the periodic free stencil with **all**
multipliers equal to one, including in time. It is used inside
an operator identity. The actual thermal sign remains in $U_4$.
For arrays $Y$ of twelve columns write
$\|Y\|_1=\sum_{x\ {\rm sites}}\|Y(x)\|_{\rm HS}$. We need
$$
 \|S_{\rm f}\|_{1\to1}\le C,\qquad
 \|(V_{\rm pol}^*-V_{{\rm pol},{\rm f}}^*)Y\|_1
                       \le C\sqrt V\,d\,\|Y\|_{\rm HS}.             \tag{4}
$$
For the first bound use the square-root series in $1-S_{\rm f}^2/64$.
The term of order $k$ before its coefficient has range $2k$,
operator norm at most $(127/128)^k$ and hence $1\to1$ norm
at most $C(1+k)^2(127/128)^k$ by column Cauchy–Schwarz.
The same estimate holds for the powers with $S$ or $X$.
Indeed on a column supported at one site the number of output
sites is at most $(4k+1)^4$, also when distinct lifts coincide.
Use the Hilbert–Schmidt bound on this column and sum the estimates
for the separate input sites. One may take the coefficient
$(4k+1)^2$ before the geometric factor for each power.

For the second bound write $V_{\rm pol}^*=S^{-1}A^*$.
The stencil differences $A-A_{\rm f},A^*-A_{\rm f}^*$ have
Hilbert–Schmidt to site-sum bound $C\sqrt V\,d$ by the bond
formula for $d$ and Cauchy–Schwarz. Explicitly, at a site $x$ the eight hopping matrices in
$A-A_{\rm f}$ are color differences times spin projections of
norm one. For a positive bond $e$ write $a_e=\|1-U_i(x)\|_{\rm HS}$
and use the same value for the reverse. The sum of site norms is
bounded by
$$
 \sum_{(x,y)\ {\rm directed\ bonds}}a_{(x,y)}\|Y(y)\|_{\rm HS}
 \le \left(2\sum_{e\ {\rm positive\ bonds}} a_e^2\right)^{1/2}
          \sqrt8\,\|Y\|_{\rm HS}
 = \sqrt{8V}\,d\,\|Y\|_{\rm HS} .
$$
This also works for the adjoint. For
$S^2-S_{\rm f}^2=A^*(A-A_{\rm f})+(A^*-A_{\rm f}^*)A_{\rm f}$
the cost is at most $18\sqrt{8V}\,d\,\|Y\|_{\rm HS}$ since
$\|A^*\|_{1\to1}\le3+8$ and $\|A_{\rm f}\|\le7$.
Use the inverse square-root series with coefficients
$\binom{2k}{k}/4^k\le1$, and telescope the two powers.
For a difference in position $l+1$ from the left among $k$
factors, apply the site-sum bound on the left $l$ powers and
the Hilbert–Schmidt bound on the right $k-1-l$ powers.
The factor besides $C\sqrt V\,d$ is at most
$C(1+l)^2(127/128)^{k-1}$. The sum over $k,l$ converges,
proving (4). For example a valid constant in its second bound is
$$
 \frac{\sqrt8}{8}\left(
 \sum_{k\ge0\ {\rm series}}(4k+1)^2(127/128)^k
 +\frac{18\cdot7}{64}
 \sum_{k\ge1\ {\rm series}}k(4k+1)^2(127/128)^{k-1}\right)
$$
by first comparing the rightmost stencils, then the inverse
square roots acting on $A_{\rm f}^*Y$.
All these estimates act on the original periodic
arrays even if the indicated range crosses a seam.

Since $A^* V_{\rm pol}=V_{\rm pol}^* A$, exactly
$$
 V_{\rm pol}^*(A+1)\psi=-(A^*+1)\psi+2A^*D\psi+2D^*\psi .           \tag{5}
$$
Here $\|(A+1)\psi\|_{\rm HS}\le C d$ by the stencil. Replace
the first factor on the left by the free one and multiply
through by $S_{\rm f}$. By (4) and normality,
$$
 \|A_{\rm f}^*(A+1)\psi+S_{\rm f}(A^*+1)\psi\|_1
          \le C\sqrt V\big(d^2+\|D\psi\|_{\rm HS}\big) .            \tag{6}
$$
The free $S_{\rm f}$ is spin scalar by the commuting shifts.
For $i\ne j$, take the coefficient of $\gamma_i\gamma_j$
by multiplying by its adjoint and taking one fourth of the spin
trace at every site. The scalar and single-gamma terms disappear.
The remaining coefficient, up to its overall sign, is precisely
$$
 (\mathrm{diff}_{i,{\rm f}}\mathrm{diff}_j
  -\mathrm{diff}_{j,{\rm f}}\mathrm{diff}_i)\psi .                   \tag{7}
$$
This calculation uses the four spin columns for **each** color.
A projection onto a single spinor would not isolate (7).

## 4. Restoring the whole square

Let $\hat\imath,\hat\jmath$ be the positive unit steps along
the two axes. At center $y=x+\hat\imath+\hat\jmath$, multiply the
color matrix in (7) by $4\sqrt V$. Its first four terms are
$$
 U_j(y+\hat\imath)-U_j(y+\hat\imath-\hat\jmath)^*
        -U_j(y-\hat\imath)+U_j(y-\hat\imath-\hat\jmath)^* ,
$$
and subtract the expression with $i,j$ exchanged.
All entries are matrices in the **same chosen trivialization**
of the site fibers. More explicitly a link to the fiber at $z$
from $z+\hat k$ uses the chosen frame at $z$ on the left and
the inverse chosen frame at $z+\hat k$ on the right, with the
scalar temporal factor. The free difference in (7) identifies
these coordinate spaces by the identity. The individual sums of
matrices need not transform covariantly. In the ordered product,
each intermediate pair of frame changes cancels and only
conjugation at $x$ remains. Write
$B_l$, $1\le l\le8$, for the eight **ordered** oriented factors
along $P_{ij}(x)$, starting along $i$. This expression differs from
$\sum_{l=1,\ldots,8\ {\rm steps}}(B_l-1)$ in norm by at most
$\sum_{l=1,\ldots,8\ {\rm steps}}\|1-B_l\|^2$.
Indeed each minus sign on a reverse orientation uses
$2-U-U^*=(1-U)^*(1-U)$. The product minus identity differs
from the same sum by at most
$\sum_{k<l\ {\rm steps}}\|1-B_k\|\,\|1-B_l\|$, by expanding
the ordered product by its prefixes. The scalar time phase
cancels in the product. Each bond enters only boundedly many
such squares. Thus (6)–(7) bound the left side of (1) by
$C(d^2+\|D\psi\|_{\rm HS})$. Apply (2) and
$\|D\psi\|_{\rm HS}\le\sqrt{12}$ to finish.

The estimate is one-sided. A rare field with a kernel, a trivial
flat field or a commuting thermal resonance need not have any
positive lower bound in (1). The [finite checks](check_overlap_rectangle_dec19.py)
test the algebra and the ordered paths. No link field has been
excluded in deriving the inequality.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
