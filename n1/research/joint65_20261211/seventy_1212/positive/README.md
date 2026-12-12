# Reflection estimates for complete interacting overlap words

Li Botao (李博滔), human operator. ChatGPT GPT-6, internal AI author
`/root/positive`, 12 December 2026 UTC.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, B02/B03/B07 and B10 input. Main
`96521ccab2fe4edeb7b144998da93f2a101f5bf7`.

We give a **vanishing reflected defect for a growing class of actual coupled sources**
and a [local obstruction](obstruction.md) to extending it without control of
their gauge coefficients. All estimates use the original one-field thermal
normalization, with no conditioning on a component of gauge space. Neither
estimate identifies the interacting critical trajectory.

* Use the [gauge weight](../../../overlap_adjoint_20261205/gauge_weight.md),
  [Majorana measure](../../../overlap_adjoint_20261205/measure_and_chiral.md)
  and [source, translation and reflection conventions (1)–(18)](../../../overlap_adjoint_20261205/sources20_temporal_forms.md).
  The box has even side $N$, volume $V=N^4$, periodic links, spatially periodic
  and temporally antiperiodic gluino. All twelve coordinates per site remain.
  Write $W=\prod_p W_\beta(U_p)$ and $Z_m=\int W\operatorname{Pf}(CD_m)$
  with normalized link Haar integrations understood.
* The November inputs are
  [WilsonFrame, H0 and H](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51),
  [overlap and gw](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64)
  and the [AllGrades core Schwarz premise](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33).
  We use the first two literally to construct a positive comparison for
  this premise. The last implication requires positivity of the given form.
  A nonnegative background Pfaffian does not give this hypothesis.

## 1. Quantitative result

Take $0<m\le1$, $\beta\ge2$. Let $P$ be a gauge-invariant positive-half word
or finite sum, expanded in increasing coordinate monomials of degree at
most $d$. Use a cube of radius $L$ in lattice units containing $P,\Theta P$,
including endpoints of all coefficient links, centered beside the plane
$t=1/2$. Take $A$ to bound the sum of sup norms of the monomial coefficients.
Let $\omega(h)$ bound the sum of their oscillations from identity when all
links in this cube are at operator distance at most $h$ from identity.
Bounds may depend on the family. Products and contact terms are evaluated
before this expansion. Pure gauge terms and both parities are allowed.
Use any integer $r\ge1$ with $N\ge 8(L+r+2)$ and $0<\epsilon<1$.

In the following inequality the second expectation is at identity links
with the **same** mass, box and seam. There exist absolute $c,C>0$
and $C_d$ depending only on $d$ and the stated regulator such that
$$
\begin{aligned}
 &\left|\langle\Theta P\,P\rangle_m-
 \langle\Theta P(1)\,P(1)\rangle_{m,\mathrm{free}}\right|\\
 &\quad\le C_d\left[
 A m^{-d}\omega\big(C(L+r+1)\epsilon\big)
 +A^2 m^{-d-1}\big((L+r+1)\epsilon+e^{-cmr}\big)
 +A^2 m^{-d}\frac{(L+r+1)^4\log(\beta/m)}{\beta\epsilon^2}
 \right].
 \tag{1}
\end{aligned}
$$
The free expectation is **nonnegative** by §2. The same bound applies
to two different half words with common budgets. Thus every finite Gram
matrix has negative part bounded in operator norm by its size times (1).
This also gives the Schwarz estimate with that multiple of the identity
added to the Gram matrix.

For example, impose $m\ge 1/\log\beta$, take
$r=\lceil(\log\beta)^3\rceil$, $\epsilon=\beta^{-1/4}$, and allow
$L,A$ and the Lipschitz bound for $\omega$ each at most $\beta^{1/32}$.
For every fixed $d$, the second term in (1) is bounded by a constant times
$(\log\beta)^{d+1}\beta^{-5/32}$ since $2/32+1/32-1/4=-5/32$.
The first term satisfies the same bound. The third has exponent
$2/32+4/32-1+1/2=-5/16$. All vanish uniformly. Fixed finite families with
only continuous coefficient functions have a vanishing bound as well
at fixed $m>0$. With $m\downarrow0$ and fixed finite supports one can
remove the $m^{-d}$ on the first term as explained in §4.

The result covers arbitrarily large $N$ at these scales. For $\beta$
logarithmic in inverse spacing the example gives only a short-distance
window. In particular $m=1/\log\beta$ is a dimensionless test path.
A massless running proof for fixed nonzero physical separations with
the required field-strength factors, mixing and all contacts is still
missing. No B02 closure or downstream status change is claimed.

## 2. Exact comparison positivity with the thermal seam

Reflection is $t\mapsto1-t$ and $\Theta\lambda=(C\gamma_4)^T\lambda\circ\theta$
with conjugation and order reversal. Use representatives with $1\le t\le N/2$
on the positive side and the seam opposite the reflection plane.
The positive quadratic exponent gives covariance $-D_m^{-1}C^{-1}=D_m^{-1}C$.
The cross contraction at spatial momentum $\mathbf p$ and positive times
$t,s$ is the color identity times
$$
 C\left[\frac1N\sum_{p_4} e^{-in p_4}
       (-\gamma_4)D_m(p)^{-1}\right]C^\dagger,\qquad
 n=t+s-1,\quad p_4=\frac{(2j+1)\pi}{N},\quad j=0,\ldots,N-1 .
 \tag{2}
$$
Indeed $(C\gamma_4)^T=C\gamma_4$ and $C^\dagger=-C$.
The spatial transform is unitary. It suffices to prove positivity of the
bracket as a matrix in spin and positive times.

For this calculation put
$$
 B=\sum_{j=1}^3(1-\cos p_j),\quad S^2=\sum_{j=1}^3\sin^2 p_j,\quad
 x=\cos p_4,\quad w=\sqrt{1+B^2+S^2-2Bx},\quad
 X=B-x+i\sum_{\mu=1}^4\gamma_\mu\sin p_\mu .
$$
Thus $X^\dagger X=w^2$ and the donor formula gives
$D_m=\alpha+\rho X/w$ with $\alpha=(1+m)/2$, $\rho=(1-m)/2$.
For $0<m<1$ put
$c_m=\alpha^2+\rho^2$, $d_m=2\alpha\rho/c_m$,
$u_m=(\alpha^2-\rho^2)/c_m$. In particular $d_m^2+u_m^2=1$.
The full inverse is
$$
\begin{aligned}
 D_m^{-1}
 &= \frac{\alpha w+\rho(B-x)-i\rho\sum_\mu\gamma_\mu\sin p_\mu}
          {c_m w+2\alpha\rho(B-x)}\\
 &=\frac{\alpha}{c_m}+
   \frac{\rho}{c_m}\frac{u_m(x-B)-i\sum_\mu\gamma_\mu\sin p_\mu}
                          {w+d_m(B-x)}.
\end{aligned}
$$
Here $\alpha d_m-\rho u_m=\rho$.
The contact $\alpha/c_m$ vanishes in (2) because $1\le n<N$.

The reciprocal of $w+d_m(B-x)$ is a positive integral of $(a-x)^{-1}$.
For $B=0$ the measure is the single atom $1/d_m$ of weight $1/d_m$
since then $S=0$. For $B>0$ put $a_*=(1+B^2+S^2)/(2B)$.
There is a density for $a>a_*$ given by
$$
 \frac{\sqrt{2B(a-a_*)}}
 {\pi\left[d_m^2(a-B)^2+2B(a-a_*)\right]} .
$$
If $B<a_*$, add the unique root in $(B,a_*)$ of
$w(a)=d_m(a-B)$ with weight $(B/w(a)+d_m)^{-1}$.
There are no other atoms. To see this, continue the square root with
positive real part off the cut. For $\operatorname{Im}x>0$ its imaginary
part is negative, as is that of $d_m(B-x)$. The lower half-plane follows
by conjugation. On the real interval left of the cut the denominator is
strictly decreasing. Its value at $x=1$ is strictly positive since
$w(1)\ge |1-B|$, $d_m<1$, and $B=1,S=0$ cannot occur.
The indicated root therefore exceeds one. The endpoint $a_*$ also exceeds
one by $2B(a_*-1)=(B-1)^2+S^2>0$.
On the upper edge the square root is $-i\sqrt{2B(a-a_*)}$, so the jump
divided by $2\pi i$ is the density above. In Cauchy's integral formula
the large circle vanishes by decay as $1/|x|$ and the endpoint circle
vanishes even when $B=a_*$ by the inverse square root bound.
The pole residue of the reciprocal is $-(B/w(a)+d_m)^{-1}$, giving
the stated positive mass in the $(a-x)^{-1}$ convention.

For $a=\cosh E>1$ the periodic Fourier coefficients of
$(a-\cos p_4)^{-1}$ are $e^{-|n|E}/\sinh E$, by summing the two
geometric series. Sampling the thermal frequencies weights image $kN$
by $(-1)^k$. Thus for $0\le n\le N$ the average with $e^{-inp_4}$ is
$$
 I_n=\frac{e^{-nE}-e^{-(N-n)E}}{\sinh E(1+e^{-NE})}.
$$
With $1\le n<N$, the average after multiplication by $x$ is
$a I_n$ and after multiplication by $i\sin p_4$ it is
$(I_{n-1}-I_{n+1})/2=(e^{-nE}+e^{-(N-n)E})/(1+e^{-NE})$.
Consequently the bracket in (2) integrates, with factor $\rho/c_m$,
$$
\frac{e^{-nE}(1+J/\sinh E)+e^{-(N-n)E}(1-J/\sinh E)}
     {1+e^{-NE}},\qquad
 J=-u_m\gamma_4(a-B)+i\gamma_4\sum_{j=1}^3\gamma_j\sin p_j .
$$
The Clifford relations give $J=J^\dagger$ and
$$
 \sinh^2 E-J^2
 =a^2-1-S^2-u_m^2(a-B)^2
 =d_m^2(a-B)^2-(1+B^2+S^2-2Ba)\ \ge 0.
$$
This is equality on an atom and nonnegative on the cut. Both spin
matrices are positive semidefinite. The time factors split into squares
of vectors with entries $e^{-(t-1/2)E}$ and $e^{-(N/2+1/2-t)E}$
respectively. The second positive term is essential for the thermal seam.

Wick-order the positive monomials by subtracting **all internal**
free pair contractions with their exterior signs, recursively.
This is a triangular change with unit diagonal, and reflection
takes it to the reflected Wick ordering by (17) of the source input.
In a pairing of two such words the internal contractions cancel by
inclusion-exclusion. Unequal degrees give zero. For equal degree $k$
the ordered cross Pfaffian of the block matrix with zero diagonal
blocks is $(-1)^{k(k-1)/2}$ times its upper-right determinant.
Reversing the $k$ reflected rows supplies the same sign, leaving the
determinant of the cross contraction in the original order. These are
exterior powers of the positive matrix (2), including odd $k$.
This proves the comparison for every polynomial. At $m=1$ only the
contact remains. At $m=0$ take the continuous limit at fixed box,
since the thermal grid omits the only possible zero $p=0$.


## 3. Locality of the massive covariance

For the two genuine operators at any admitted field and at identity,
$D=(1+Q)/2$ with $Q$ unitary by the gap. Consequently
$$
 \operatorname{Re}D=D^\dagger D,\qquad
 D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D,\qquad
 \operatorname{Re}D_m-D_m^\dagger D_m=m(1-m)(1-D^\dagger D).
 \tag{3}
$$
In particular $\|D_m^{-1}\|\le1/m$.
By [marked locality §§1–2](../../../overlap_adjoint_20261205/marked_locality.md),
truncation before order $k$ in the binomial series has range at most $2k$
and error at most $512(1023/1024)^k$. Hence every site block is bounded
by $C e^{-c\,\mathrm{dist}(x,y)}$, with shortest lattice graph distance.

Let $h$ be distance from the support cube. Conjugate $D_m$ by multiplication
by $e^{\tau h}$. The difference of each block from the original is bounded
by $C\tau\,\mathrm{dist}(x,y)e^{-(c-\tau)\mathrm{dist}(x,y)}$.
At each endpoint there are at most $C(j+1)^3$ sites at distance $j$
by choosing shortest signed coordinate displacements. The two absolute
row and column sums give operator norm at most $C'\tau$ for $\tau<c/2$.
For $\tau=c' m$ with $c'$ small enough the difference is at most $m/2$.
The inverse of the conjugated operator therefore has norm at most $2/m$
by the geometric series. The same holds with $-\tau$. Either off-diagonal
block of $D_m^{-1}$ from the cube to distance $\ge r/2$ or back has norm
at most $2 e^{-c'mr/2}/m$.

Suppose now that in a common frame every link up to distance $r$ from
the cube differs from identity by at most $h_0$. Compress $D_m(U)-D_m(1)$
on both sides to distance less than $r/2$. Its norm is at most
$C(h_0+e^{-cr})$. Here are details avoiding any gap assumption on a
spliced field. The series uses $H$ and $1-H^2/256$ of norms at most
$13$ and $511/512$. For $2j+1<r/2$ the compressed products
$H(1-H^2/256)^j$ use only the indicated links. Telescope at each
factor. A local difference of $H$ has norm at most $16h_0$ by the
eight projector hops and the adjoint chord bound. For the squared
term the two summands in $H^2-H'^2=H(H-H')+(H-H')H'$ give
$26\cdot16h_0/256$ for the factor difference.
The bounds add to at most
$C h_0\sum_{j\ge0}(j+1)(511/512)^{j-1}$.
The two tails are exponentially small, enlarging $C$ for $r\le 4$.

Write the inverse difference as
$-D_m(U)^{-1}(D_m(U)-D_m(1))D_m(1)^{-1}$. Insert in the middle
the compression just estimated and its complement terms.
On both outer endpoints in the cube, the norm is bounded by
$$
 C m^{-2}\big(h_0+e^{-cmr}\big).
 \tag{4}
$$
For the complement terms use the preceding off-diagonal bounds
and $\|D_m(U)-D_m(1)\|\le2$. Multiplication by the unitary $C$
does not change this estimate for the actual Majorana covariance.

## 4. Original interacting gauge law and word estimate

Let $S=\sum_p(1-\operatorname{Tr}U_p/2)$ and use the normalized law
$W\operatorname{Pf}(CD_m)/Z_m$. By (3) and the global orientation,
$m^{6V}\le\operatorname{Pf}(CD_m)\le1$. Remove the scalar peak
$e^{6\beta V}w(1)^{6V}$ from the integral for this estimate only.
Cauchy–Schwarz for the collar convolution gives $0\le w(U)\le w(1)$.
The resulting integral at $\beta/2$ is at most one. At $\beta$ it is
at least $m^{6V}e^{-C V}\beta^{-6V}$. Indeed each of $4V$ links in
a ball of radius $c/\sqrt\beta$ has Haar volume at least
$c'\beta^{-3/2}$ by the smooth exponential chart. Each plaquette then
has chord at most $4c/\sqrt\beta$, Wilson loss at most $8c^2$ in the
exponent, and $w/w(1)\ge1/2$ for small fixed $c$.
Thus Jensen applied to $e^{\beta S/2}$ gives
$$
 (\beta/2)\mathbb E S\le C V+6V\log(\beta/m).
$$
Translations of the gauge law preserve even the temporal seam, since
the compensating signed fermion permutation has determinant one.
Every plaquette therefore has expected squared chord at most
$C\log(\beta/m)/\beta$ by nonnegativity and translation within its
orientation. This proof also works with Pfaffian replaced by one and
$\log(\beta/m)$ replaced by $\log\beta$.

Except on an event of probability at most
$C(L+r+1)^4\log(\beta/m)/(\beta\epsilon^2)$, all plaquettes in
the enlarged cube have chord at most $\epsilon$. Fix a tree gauge by
paths from one corner in increasing coordinate order and extend the
site transformation arbitrarily outside. To insert one extra edge
into this order, commute it past each subsequent step once. Each
interchange multiplies the transport by a conjugate of one plaquette
or its inverse. There are at most $C(L+r+1)$ interchanges. Hence in
this frame (4) holds with $h_0=C(L+r+1)\epsilon$. The transformation
changes neither the full gauge-invariant polynomial nor its Wick value.
The reflected links use the same frame, with inverse orientations where
needed, and obey the same chord bound.

For a concatenated word of even degree $2j\le2d$, every Wick pairing
uses $j$ contractions of absolute value at most $1/m$. Replacing one
factor at a time by its free counterpart costs at most
$j\,C m^{-j-1}(h_0+e^{-cmr})$ per pairing by (4).
The number of pairings is $(2j-1)!!$ for $j>0$, and one for the empty
word. Odd total degree vanishes. The reflection spin matrix is a
signed permutation, so does not enlarge the coefficient budget.
The difference of the two products of coefficients costs at most
$2A\omega(h_0)$. On the bad set bound both words absolutely.
These are exactly the three terms of (1).
In fact the coefficient replacement can be done after the contraction
replacement, so for it alone one can use the uniform free bound below.

At identity every row or column of $D_m^{-1}$ has Euclidean norm bounded
by an absolute constant, even at $m=0$, independently of $N$. Indeed
by (3) the squared norm is bounded by the normalized momentum sum
of the inverse squared least singular value of $D(p)$. The latter
singular value squared is $(w+B-\cos p_4)/(2w)$, bounded below near
zero by $c|p|^2$ since
$$
 (w+B-\cos p_4)(w-B+\cos p_4)=\sum_{\mu=1}^4\sin^2 p_\mu .
$$
It is positive off zero by the corner values. In shells
$j/N\le |p|<(j+1)/N$ there are at most $C(j+1)^3$ thermal grid points
by the disjoint cells around them. The minimum radius is $\pi/N$.
The singular part contributes at most
$C N^{-4}\sum_{j=1}^{\lceil C N\rceil}(j+1)^3 N^2/j^2\le C'$.
This justifies dropping $m^{-d}$ on the first term of (1).
It also gives a fixed-entry bound $C m$ on the free inverse difference
from $m=0$ by the resolvent identity, using two such rows and
$\|1-D\|\le1$.

For applications with finitely many marked link derivatives, (4)
has the following extension. A fixed marked derivative of $D_m$ through
order four is exponentially localized at the marked links, uniformly on
the collar, by the Cauchy tail in [marked locality](../../../overlap_adjoint_20261205/marked_locality.md).
The derivative of a truncated product is zero if any marked link is
farther than its range from either endpoint. Thus the entrywise absolute
sum outside distance $s$ of a fixed finite mark set is at most $Ce^{-cs}$
by the same polynomial shell count at both endpoints. On the enlarged
cube the compressed difference estimate above for a marked derivative
holds with a changed constant. Apply the same telescoping argument on the
common complex circles of the marked variables and Cauchy's formula.
On those circles use $16,1023/1024$ in place of $13,511/512$ and the
local difference of the two perturbed hops is at most $C h_0$ since
the same exponential multiplies both in the chosen frame.
These derivative statements concern the kinetic operator, without
differentiating a gauge choice.

[The obstruction proof](obstruction.md) uses this extension to explain
why a local estimate with no gauge regularity or size budget would need
a different conclusion. The [exact finite check](check_reflection.py)
tests the sign and normalization identities. It supplies no limiting
estimate.


## 5. Rectangular use and finite check

The comparison sign in §2 holds verbatim on any rectangular torus
with even thermal period. In (2) and the image sums replace $N$ by
that period, and in the spatial transform use the three actual
periods. The proof at a given spatial momentum is independent of the
spatial periods and their ratios. This is the free input used in
[the spatial limit](../spatial.md). The quantitative estimates in
§§1,3,4 were stated on the equal-side lattice and are not needed for
that application.

From this directory I ran `python3 -I -B check_reflection.py`
with SymPy 1.14.0. It printed

```text
PASS exact inverse, thermal images, Wick reversal, skew minors and pulse Hessian
```

The checks cover the scalar identities, rational momenta through their
cosines, signed shift resolvents at three periods, exact exterior signs
and skew minors in small dimensions, and the directional Hessian
cancellation on a finite signed time circle. The continuum of spectral
parameters, all degrees and uniform estimates are proved analytically.

