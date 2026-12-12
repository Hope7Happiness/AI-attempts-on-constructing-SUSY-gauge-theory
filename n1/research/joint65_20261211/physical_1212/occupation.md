# A bounded two-row test for the complete overlap terminal source

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
Issue #305, C14 and C18. Main input b269cb361075db617fe1ebf15dbb9d66de2fc45b,
continued from [the physical spectral comparison](terminal.md).
We give two equivalent tests for the remaining integral at fixed
resolution. One uses a single averaged trace with threshold one.
The other uses only bounded two-row readings **at the actual strength**,
one for each successive terminal pair. Both work with the original
positive gauge weight and include charged sectors missed by the vacuum.

Use $b,c,c_b,r,\Pi_h,Q_b,D$ and $p$ as in the comparison.
Write $Y=Q_b\Pi_h$, $\nu=(bc)^{-1}$, $d\mu$ for the original bosonic
weight, and $Z_0=\int p(D)d\mu>0$. Use either $h=1$ or $h=\Lambda/b$
with fixed $\Lambda>0$ once this is at most one. Set
\[
 F(t)=p(D_{tY^*Y}),\qquad Z(t)=\int F(t)\,d\mu,\qquad 0\le t\le\nu .
\]
The mass acts only in the comparison integral. At $h=1$ the original
top word is **exactly** $c^{r/2}F(\nu)$. To verify both contact
factors directly, let $P_b=Q_b^*Q_b$. At this width $Y^*Y=P_b$
and $P_b^2=P_b$. Then
\[
 \begin{split}
 D+(1-D)\nu P_b
 &=\left(D+\frac{\nu}{1-\nu}P_b\right)(1-\nu P_b),\\
 \nu/(1-\nu)&=(bc_b)^{-1},\qquad 1-\nu=c_b/c,\\
 c^r F(\nu)^2
 &=c_b^r\det(D+(bc_b)^{-1}P_b)=T_b^2 .
 \end{split}
\]
Use the determinant identity in §1 and the nonnegative signs of
both sides, including when they vanish. Equivalently the exponent
in [terminal (1)](terminal.md) vanishes at $h=1$. At the other width
[terminal (1)](terminal.md) bounds it on both sides with the same
cutoff-independent factors for fixed $r$. The terminal criterion thus
asks whether $Z(\nu)/Z_0$ stays bounded.

## 1. A fieldwise factorization on every kernel stratum

Let $4z$ be the dimension of $\ker D$ and let $Y_0$ be the restriction
of $Y$ to that kernel. If this map is not injective, $F$ vanishes
identically. Indeed any missed zero vector stays in the kernel of
the deformed operator. Otherwise let $P$ project off the range of
$Y_0$ in the terminal space. Take $J=D^{-1}-1$ on the orthogonal
complement of $\ker D$ and zero on its kernel. On the range of $P$ put
$X=P Y J Y^* P$. It is skew-Hermitian and odd under chirality.
The terminal charge transpose fixes the compression on this range.
In detail the kernel and its image are chirality stable, and stable
under the antiunitary of [the multiplicity proof](../../overlap_adjoint_20261205/spectral_mass.md)
since $Q_b$ is real and spin independent and the band is invariant.
Their orthogonal projectors therefore have the same symmetries.
The antiunitary sends $X$ to $X^*$ and squares to minus one, so
each eigenvalue has even multiplicity. Chirality pairs the opposite
imaginary eigenvalues. The remaining zero subspace also has dimension
divisible by four since $r-4z$ does. List the singular values $x_i$
of $X$ once per quartet. With $p'(D)$ the square root of the modulus
of the determinant on the orthogonal complement of $\ker D$,
\[
 F(t)=p'(D)\sqrt{\det(Y_0^*Y_0)}\,
            t^{2z}\prod_{i=1}^{r/4-z}(1+t^2x_i^2).                   \tag{1}
\]
An empty determinant equals one.

For the calculation put $M=tY^*Y$. Conjugating the mass deformation by
$(1-M)^{-1/2}$ and restoring the determinant of $1-M$ gives
\[
 F(t)^2=\det[D+(1-D)M].
\]
This determinant is nonnegative by the original oriented Majorana
identity. In this determinant replace $D$ by the matrix that is
$\epsilon$ on its kernel and equals $D$ elsewhere, with $0<\epsilon<1$.
Factoring on the fine space and swapping the rectangular factors gives
\[
 \epsilon^{4z}p'(D)^2
 \det[1+tYJY^*+t(\epsilon^{-1}-1)Y_0Y_0^*] .
\]
Use the orthogonal sum of the image of $Y_0$ and its complement.
Multiply the first $4z$ rows by $\epsilon$ and take the limit.
The upper right block tends to zero, the upper left determinant
to $t^{4z}\det(Y_0^*Y_0)$, and the lower right determinant is
$\det(1+tX)$. Each quartet contributes $(1+t^2x_i^2)^2$.
Taking the nonnegative square root proves (1) including the endpoints.
The kernel factor here records both the number of saturated pairs
and their exact projected volume.

## 2. One trace at a single fixed fraction of the strength

At $t>0$ use the probability $F(t)d\mu/Z(t)$, with expectation
$\mathbb E_t$. On its support put
\[
 A(t)= z+\tfrac14\operatorname{Tr}_{P}
           \frac{t^2 X^*X}{1+t^2 X^*X}, \qquad
                  0\le A(t)\le r/4 .
\]
Assign zero on the remaining null set for this probability.
For fixed $r$ one has the equivalence
\[
 \sup_b Z(\nu)/Z_0<\infty
 \quad\Longleftrightarrow\quad
 \exists\,0<s\le1,\ \delta>0:\quad
 \sup_b\mathbb E_{s\nu} A(s\nu)\le1-\delta .                         \tag{2}
\]
The same $s,\delta$ are required at all cutoffs. No fine inverse
moment under the massless law occurs. The zero-mode term $z$ in this
test is essential.

Indeed (1) gives $Z(t)=\sum_{j=0}^{r/4} a_j t^{2j}$ with
$a_j\ge0$ and $a_0=Z_0$. Integration of the finite coefficients is
legitimate since each is bounded after multiplication by $\nu^{2j}$
by $F(\nu)$, a bounded density at that cutoff. Logarithmic
differentiation of (1) and then the integrated polynomial give
\[
 \mathbb E_t A(t)=\frac{t Z'(t)}{2Z(t)}
       =\sum_{j=1}^{r/4} j\,a_j t^{2j}/Z(t)
       \ \ge\ 1-Z_0/Z(t).
\]
Hence the right side of (2) gives
$Z(\nu)/Z_0\le1+s^{-r/2}(\delta^{-1}-1)$.
Conversely if the left side is at most $B$, take $s\le1/2$.
Since $j s^{2j}\le s^2$ for $j\ge1$,
$\mathbb E_{s\nu} A(s\nu)\le s^2(B-1)$.
A fixed sufficiently small $s$ works. For a polynomial containing
only the first two powers the inequality with $1-Z_0/Z(t)$ is an
equality. Thus a bound by one without a strict margin would lose
the desired implication even for nonnegative polynomials of degree
one in $t^2$.

## 3. Two terminal rows at a time with no adjustable strength

Split the terminal identity into $r/2$ orthogonal projections $P_i$
of complex rank two, each a chiral pair invariant under quaternionic
reality, as in [the first variation](../../overlap_adjoint_20261205/terminal_normalization_equivalence.md).
For example take a fixed Weyl sign and one real color coordinate at
one site at a time, in any predetermined order. A fixed color choice
need not be gauge invariant. If a covariant flag is desired,
independently rotate the color frame at each terminal site by Haar
measure and transform these frames together with the gauge links.
The following identities hold before that additional averaging and
also for the resulting joint integrals, with the same two endpoints.
Write $Y_i$ for the two rows in $P_i Y$ in an orthonormal basis of
the pair. Put
\[
 M_j=\nu\sum_{i\le j}Y_i^*Y_i,\quad
 H_j=D+(1-D)M_j,\quad
 F_j=p(D_{M_j}),\quad Z_j=\int F_j\,d\mu .
\]
Here $Z_{r/2}=Z(\nu)$ and $Z_0$ retains its original meaning.
On $F_j>0$ the two-row quantity
\[
 B_j=\tfrac{\nu}{2}\operatorname{Re}\operatorname{tr}_2
               [Y_j H_j^{-1}(1-D)Y_j^*]                             \tag{3}
\]
satisfies the exact bounds and identity
\[
 0\le B_j\le1,\qquad (1-B_j)F_j=F_{j-1}.                            \tag{4}
\]
On $F_j=0$ set $B_j=0$ and both densities vanish. Thus (3) samples a
bounded real scalar even when $H_j$ has arbitrarily small singular
values on the support. The factor $1-D$ subtracts the centered
contact. In particular the first pair gives $B_1=0$.

Here is a proof including the sign of every increment. Replace
$\nu$ in just the last summand by $v$ and allow all preceding
strengths to vary independently in $[0,\nu]$. For nonnegative
strengths the determinant $\det[D+(1-D)M]$ is the square of a
polynomial that is affine in each strength and nonnegative on the
positive orthant. To see this first replace $D$ by $D_\epsilon$
as in §1. Then $J_\epsilon=D_\epsilon^{-1}-1$ has nonnegative real
part and the same charge transpose and reality. Factoring gives
$\det D_\epsilon\det(1+J_\epsilon M)$. The latter determinant
equals $\det(1+M^{1/2}J_\epsilon M^{1/2})$, is real by reality,
and is strictly positive by accretivity and continuity from zero.

For the polynomial square root, stack the chosen $Y_i$ into a
matrix $W$ and denote the diagonal matrix of their strengths,
each repeated twice, by $V$. The determinant after factoring is
$\det(1+V W J_\epsilon W^*)$. In the pair basis the charge form
is block diagonal with skew unitary two by two blocks. The
compression $W J_\epsilon W^*$ is fixed by its charge transpose
because $W$ intertwines the charge real structures. Equivalently,
in inherited real frames this follows by moving the charge form
through the real spin-independent $Q_b$ and using
$\Pi_h^T C=C\Pi_h$ at both ends. The Pfaffian of the terminal
charge form times
$1+V^{1/2}W J_\epsilon W^*V^{1/2}$, divided by the Pfaffian of
that charge form, is therefore a square root equal to one at zero.
It is positive by the previous determinant argument. Expand with
the constant blocks of the charge form. Each block either occurs
as the constant pair or leaves both of its coordinates for the
compressed term. The latter choice contributes exactly one
strength. This proves separate affinity. Holding other strengths
fixed, a real affine function nonnegative for every $v\ge0$ has
nonnegative slope. Multiply by $|\det D_\epsilon|^{1/2}$ and
take the pointwise limit. On the required cube all masses have
norm below one. The limit there is the physical nonnegative
square root, still affine and nondecreasing in every strength.
In particular $F_j\ge F_{j-1}$ also at singular fields. With
just one pair the skew part of the chiral compression of $J$
vanishes, and no kernel of dimension at least four can be detected
injectively. This proves the first-pair statement.

Finally at $F_j>0$, logarithmic differentiation of the fine
determinant in the last strength gives
\[
 \frac{F_j-F_{j-1}}{F_j}
  =\nu\,\left.\partial_v\log p(D_M)\right|_{v=\nu}
  =\tfrac{\nu}{2}\operatorname{Re}\operatorname{tr}_2
          [Y_j H_j^{-1}(1-D)Y_j^*] .
\]
The first equality uses affinity, the last the trace of the
rank-two update. This proves (4) without dividing by $p(D)$.

Write $q_j$ for the expectation of $B_j$ under $F_j d\mu/Z_j$.
Then
\[
 q_j=1-\frac{Z_{j-1}}{Z_j},\qquad
 \frac{Z(\nu)}{Z_0}=\prod_{j=1}^{r/2}(1-q_j)^{-1}.                    \tag{5}
\]
Every factor is finite at each finite regulator. At fixed $r$ a
uniform bound by $B$ on the ratio forces every $q_j\le1-1/B$.
Conversely $q_j\le1-\delta$ uniformly gives the bound
$\delta^{-(r/2-1)}$. No small probe strength needs to be selected.
If rank varies, the exact total price is $\sum_j-\log(1-q_j)$.
For a bounded price it is necessary and sufficient that
$\sup_j q_j\le1-\delta$ and $\sum_j q_j$ be uniformly bounded,
by $q\le-\log(1-q)\le q/\delta$ in this range. The additional
$c^{r/2}$ must still be restored for the physical top coefficient
at $h=1$. At $h<1$ keep the rank dependence of terminal (1) as well.

These tests change the form of the unresolved gauge estimate.
One may work with a trace at a single strength in (2) or a succession
of bounded two-row observables in (5). A proof of strict uniform
slack in either test on the actual family is still required.
The measures in (5) differ. Replacing them all by the original
massless vacuum drops exactly the saturated contributions that
must be estimated.
