# A bounded deformation retract with link antifields

Here $q$ uses any fixed set $S$ of fermionic equations.
Keep **all** link directions in [Master (1)](master.md), and write

$$
 \delta=q+\mathcal B,\qquad
 \mathcal B=\nabla_a\partial^L_{b_a}
      +\tfrac12 f^c_{ab}b_c\partial^L_{b_b}\partial^L_{b_a}.
$$

The equations $\delta^2=0$, $q\mathcal B+\mathcal Bq=0$
still hold by [Marks (2)](marks.md). Use the homotopy $h$ and
projection $\Pi$ of [Centered](centered.md) on each link
coefficient, with graded signs. Order the fermions before the
odd $b$'s. In particular $\partial^L_{b_a} h=-h\partial^L_{b_a}$.
Both $q$ and $h$ vanish for empty $S$.

**Result.** There is a strong deformation retract of the full
density complex onto the projected degree-zero fermion space
with differential $\Pi\mathcal B\Pi$. The homotopy and the
section are order **zero** in gauge derivatives of the input.
Their coefficient bounds through any fixed number of additional
link derivatives, for fixed link-antifield degree, are uniform
in the number of fermion equations, volume, rank and cutoff.
Each removed link antifield has a separate exponential cost in
its distance from $S$.

## 1. Algebraic formulas and the cancellation

Form the even operator
$$
 R=\mathcal B h+h\mathcal B
   =\sum_a [\nabla_a,h]\partial^L_{b_a}.
 \tag{1}
$$
The frame bracket anticommutes with $h$ by parity. In the
remaining terms the derivative on the input cancels because
$X_a$ is even and $h$ is an operator on coefficients.
Explicitly $[\nabla_a,h]=X_a(h)+G_a h-hG_a$ with the
[marked coefficient](marks.md) $G_a$.
Consequently $R$ raises the commuting antifield degree by
one and lowers the link-antifield degree by one. It acts by
matrices and link-antifield deletions alone. Define

$$
 U=(1+R)^{-1}=\sum_{j\ge0}(-R)^j,\qquad
 \mathcal H=U h,\qquad P=U\Pi .
 \tag{2}
$$

On a source with $m$ link antifields the sum stops at $m$.
There is no smallness condition. Then

$$
 \delta\mathcal H+\mathcal H\delta=1-P,\quad
 P^2=P,\quad P\delta=\delta P,\quad
 \mathcal H^2=\mathcal H P=P\mathcal H=0,\quad
 \Pi\delta=\Pi\delta\Pi .
 \tag{3}
$$

Indeed $\delta h+h\delta=1+R-\Pi$, $h^2=h\Pi=\Pi h=0$.
Also $\Pi\delta h=0$: $qh$ has image in the boundaries
and $\mathcal B h$ has positive commuting antifield degree.
These imply $hR=Rh$, $\Pi R=0$, hence $hU=Uh$ and
$\Pi U=\Pi$. As $[\delta,1+R]=[\delta,\Pi]$, multiplying
the first equality of (3) by $1+R$ on the left reduces it
to the identity for $h$, using $\Pi\mathcal H=\Pi\delta\mathcal H=0$.
Commutation with $\delta$ follows by squaring the differential.
The remaining identities follow by multiplication. For the
last one, $\Pi\delta=\Pi\delta P$ by the first equality, and
$P\Pi=P$. [Mixed.lean](Mixed.lean) proves (3) in an associative
ring from precisely these identities, taking the nilpotence
order to be one more than the maximum available link degree.

With target $\operatorname{ran}\Pi$, the projection is $\Pi$
and the section is $U$ on that target. Their product there
is the identity. The other product is $P$. The differential
on the target is $\Pi\delta\Pi=\Pi\mathcal B\Pi$, and (3)
intertwines it in both directions. For all fermion equations
identify $\Pi E$ with $\omega_D(E)$. The section at zero link
degree sends the scalar to its multiple of the unit vector
$v$ of [Measurements §1](measurements.md). At positive link
degree the additional $U$ in the section is essential.
For complete invariant sets of slots all operations are
equivariant, so the retract restricts to the simultaneous
invariants. It also extends to the site CE differential by
the graded tensor rule. No lift of a chosen frame on an orbit
space is required.

## 2. Distance and derivative estimates

Let $l(a,S)$ denote graph distance from the nearer endpoint of
link $a$ to the nearest slot in $S$. Let $J$ be an ordered list
of $b$ unit link derivatives. For some $c>0$,

$$
 \|X_J[\nabla_a,h_r]\|\le
 \frac{C_b}{\sqrt{r+1}}\exp(-c\,l(a,S)). \tag{4}
$$

Here $C_b$ is uniform in the sense stated above. For empty
$S$ the left side vanishes. We give the argument because (4)
controls marks arbitrarily far from the selected equations
even when the selected set grows.

Write $Y_a T=X_a T+[G_a,T]$ for the induced derivation on
operator coefficients. By [Marks (2)](marks.md), $Y_a L_i=0$.
For the adjoints $Y_a L_i^*$ is a *linear* combination of
the creation and deletion letters. In its derivative term
$X_a L_i^*$ take the adjoint of the row $(X_a D)\ell$.
For the commutator with $G_a$ use
$[u v,w]=u\{v,w\}-\{u,w\}v$ for three odd letters.
The coefficient entries in the latter expression are sums
over an intermediate slot $j$, containing one entry of
$C(X_aD)$ and one coefficient of $L_i^*$ at $j$, with only
on-site matrices on the remaining indices.

In more detail, by the hopping estimate used in
[Marks §2](marks.md), every derivative of a coefficient of
$L_i^*$ at $j$ is bounded by $C_b e^{-c_0 d(i,j)}$.
For $(X_aD)_{jt}$, including further derivatives, the
analogous bound is $C_b e^{-c_0(d(a,j)+d(a,t))}$ after
reducing $c_0$. Indeed the path must reach the specified
link from both endpoints. The graph distance to a link
takes the nearer endpoint. In the commutator sum absorb
an exponential in $d(a,i)$ by $d(a,i)\le d(i,j)+d(a,j)$.
The sum over $j$ costs a uniform constant after reducing
the exponent. Thus the coefficient matrix of
$(Y_a L_i^*)_{i\in S}$ has entrywise absolute sum at most
$C_b e^{-c\,l(a,S)}$, including every fixed ordered
derivative. To see uniformity, sum the two remaining
exponentials over **all** slots $i,t$ with $i$ constrained
by $d(a,i)\ge l(a,S)$. The torus ball count is bounded by
$C(1+R)^4$, independent of volume. The entry sum also bounds
the nuclear norm.

It follows as in [Marks (4)](marks.md) that
$Y_a q^*|_r$ costs at most
$C_b\sqrt{r+1}\,e^{-c\,l(a,S)}$ and $Y_a M$ costs at most
$C_b e^{-c\,l(a,S)}$, with the same assertion after $X_J$.
For the latter use $\sum_i L_i(Y_a L_i^*)$ and the bounds
on the individual rows, including their derivatives. Apply
$Y_a$ to $(M+r+1)h_r=q^*|_r$,

$$
 (M+r+1)Y_a h_r=Y_a q^*|_r-(Y_a M) h_r .
$$

The inverse costs $1/(r+1)$. Further differentiation by $X_J$
uses the identical recurrence for lower derivatives and the
uniform derivatives of $M,h_r$ in [Marks §3](marks.md).
This proves (4) without differentiating a cutoff, a mode basis
or an input gauge coefficient.

## 3. Every fixed link degree

Take the sum norm over exterior $b$-monomials and the original
Hilbert norm in each coefficient. Starting at degree $(r,m)$,
a specified sequence $a_1,\ldots,a_j$ of distinct deletions
in $R^j$ costs at most

$$
 C_0^j\sqrt{\frac{r!}{(r+j)!}}\,
    \exp\left(-c\sum_{i=1}^j l(a_i,S)\right).
$$

There are at most $m!/(m-j)!$ such sequences per input
monomial. A list $J$ adds at most $j^{|J|}$ choices of factors
and replaces $C_0$ by the maximum constant through order $|J|$
for a term of positive length. The identity term has zero
nontrivial derivatives. Applying this to (2) with the individual
marked estimates for $h,\Pi$ gives

$$
 \|X_J\mathcal H|_{r,m}\|\le C_{b,m}/\sqrt{r+1},\qquad
 \|X_J P|_{r,m}\|\le C_{b,m}.\tag{5}
$$

For $P$ the positive-$r$ terms vanish. These are derivatives
of operators. Marks on the full output also act on the input
by the usual product rule. The formulas leave the support
of any scalar coefficient inside its original gauge support.
In particular they can be applied to $wE$ through a zero of
$w$, without replacing that weight by its logarithm.

The retract keeps the link differential on the projected
densities. It does not solve that residual differential or
show that a supervariation descends to its scalar quotient.
[Master §4](master.md) gives the latter obstruction. The
constant $C_{b,m}$ is allowed to grow with $m$, and (5)
does not estimate a physically normalized sum over unbounded
source histories.
