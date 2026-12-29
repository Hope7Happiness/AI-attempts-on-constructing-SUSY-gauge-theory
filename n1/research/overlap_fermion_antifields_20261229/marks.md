# Link derivatives, the connection and the uniform inverse

Use the notation of [the centered contraction](centered.md). Before
integration over gauge fields all operators act on the original fixed
exterior coefficient space. The set $S$ below is any *fixed* collection
of slots. If a moving orthonormal row frame is used one must also pay
for its derivatives.

## 1. The insertion for a link derivative

For an original invariant link derivative $X$, define

$$
 G_X=\tfrac12\ell^T C(XD)\ell,\qquad
 \nabla_X=X+G_X .
$$

The $\ell$ in this expression are operators and their displayed order
matters. Let $\mathcal T_D=e^A T$ as in the centered proof. At fixed
$\lambda$,

$$
 \mathcal T_D\nabla_X E=X(\mathcal T_D E),\qquad
 \mathcal T_D(C L)_i E=\partial^L_{\lambda_i}(\mathcal T_D E). \tag{1}
$$

These identities follow by differentiating the positive exponent. This
change of basis involves only a finite exponential in the Grassmann
algebra and the triangular auxiliary substitution. It follows immediately
that

$$
 [\nabla_X,\nabla_Y]=\nabla_{[X,Y]},\qquad
 [\nabla_X,L_i]=[\nabla_X,\ell_i]=0,\qquad
 X\omega_D(E)=\omega_D(\nabla_X E). \tag{2}
$$

The bracket uses the **actual** invariant vector fields. For
$X_a U=T_a U$ their bracket is $-[T_a,T_b]U$. If $w$ is the full
scalar gauge weight, then

$$
 X(w\omega_D(E))=\omega_D(\nabla_X(wE))
 =\omega_D((Xw)E+wG_X E+wXE).
$$

All three terms survive with the physical signs. One can insert
additional gauge marks by repeating the identity in order. It also
applies with untouched independent source noise. The uncorrected
bracket is $[X,L_i]=((XD)\ell)_i$. Omitting $G_X$ therefore changes
an individual mixed contact, even if a separately integrated
combination happens to vanish.

## 2. Trace costs for marked coefficients

The inputs here are the original
[marked locality §§1–3](../overlap_adjoint_20261205/marked_locality.md)
on the supported gauge neighborhood. Let $J=(X_1,\ldots,X_b)$ be any
nonempty fixed ordered list of unit invariant link derivatives, possibly
repeated. Write $D_J=X_1\cdots X_bD$ and use the nuclear norm $\|\cdot\|_1$.
Then

$$
 \|D_J\|_1\le C_b,\qquad
 \|G_X\|\le\|XD\|_1. \tag{3}
$$

For the first inequality, the approximating hopping polynomial through
order $k$ has path length at most $1+2k$. A differentiated entry is zero
unless some path from the row to the column touches every marked link.
Thus, by the ordered-derivative error bound with ratio $1023/1024$,
the absolute value of an entry is at most $C'_b e^{-c R}$, for $R$ the
maximum torus graph distance from the first marked endpoint to the two
fermion endpoints and the remaining marked endpoints. Allow two extra
edges in this comparison and use the uniform derivative bound for small
$R$. Summing the entries costs at most a constant times
$\sum_{d\ge0}(1+d)^8 e^{-cd}$, including all spin and color indices.
Indeed two sites in radius $d$ have at most that polynomial count even
on a periodic box. Decomposing into matrix units bounds the nuclear norm.
For one derivative the sharper bound in the cited §3 applies directly.

For every row $u$ the operator norms satisfy
$\|uL\|\le\|u\|_2$ and $\|u\ell\|\le\sqrt2\|u\|_2$
by the CAR. Apply the latter to both factors of each rank-one term
of a singular value decomposition of $C(XD)$ to prove the second
inequality in (3). Ordered coefficient derivatives of $G_X$ use the
same estimate on the longer list. This argument sums singular values of
a *differentiated* kernel, without a trace-norm claim for $D$.

## 3. Derivatives independent of the number of equation slots

For nonempty $J$, in the norms of [the centered proof](centered.md),

$$
 \|X_J q^*|_r\|\le\sqrt{2(r+1)}\|D_J\|_1,\qquad
 \|X_J M\|\le F_b. \tag{4}
$$

Here $X_J$ acts on coefficients. For the first bound, $X_J L=D_J\ell$.
Restrict the rows to $S$ and take a singular value decomposition.
The creation operator of a bosonic unit vector has norm $\sqrt{r+1}$
on degree $r$ by a unitary rotation of the factorial basis. The
fermionic factor costs at most $\sqrt2$. For the second bound a single
differentiated factor in $\sum_{i\in S}L_i L_i^*$ costs
$\sqrt2\|D_J\|_1$ by the same decomposition, contracting the other
index with an undifferentiated unit combination of $L_i$ or $L_i^*$.
For a split into two nonempty sublists $I,K$, apply the decomposition
to both. Each pairing of their row singular vectors has modulus at
most one, so the contribution costs at most
$2\|D_I\|_1\|D_K\|_1$. Summing over the ordered Leibniz splits proves
(4), with for example
$F_b=2\sqrt2 C_b+2\sum_{j=1}^{b-1}\binom bj C_j C_{b-j}$.
All derivatives are real link directions and commute with adjoint.

For each $b\ge0$ there are finite constants $H_b,P_b$ independent of
the volume, rank, slot count and cutoff such that

$$
 \boxed{\ \|X_J h_r\|\le H_b/\sqrt{r+1},\qquad
         \|X_J\Pi_S\|\le P_b.\ } \tag{5}
$$

For $b=0$ take $H_0=\sqrt2$ and $P_0=1$ by (3) of the centered proof.
Differentiate $(M+r+1)h_r=q^*|_r$ in the specified order.
The inverse on the left costs at most $1/(r+1)$, so the recursion

$$
 H_b=\sqrt2 C_b+\sum_{j=1}^b\binom bj F_j H_{b-j}
$$

suffices, including $r=0$. For the projection on degree zero take
the contour integral of $(z-M)^{-1}$ on $|z|=1/2$, divided by
$2\pi\mathrm i$. The resolvent norm there is at most two by the
integer spectrum. Differentiating the inverse equation gives the bound
$R_0=2$, $R_b=2\sum_{j=1}^b\binom bj F_j R_{b-j}$ on the
resolvent derivatives. Use $P_b=R_b/2$. There is no need to choose
a smooth frame of zero modes. In positive degrees the projection is zero.

### Locality at fixed retained support

For fixed $s=|S|$, formula (7) of the centered proof uses at most
$2s+1$ linear creation or deletion rows in each summand after
expansion. Each selected row is either on-site or exponentially
summable around its slot by the same hopping estimate, this time
rooted at that slot. Each ordered derivative of that row has the
same bound and needs a path through its prescribed marks. For
the row outside radius $R$ the row $\ell^1$ sum is bounded by
$C_b\sum_{l\ge R}(1+l)^4 e^{-cl}$. Taking adjoints preserves the
same support of the coefficient vector. Replacing every row by its
restriction to the radius-$R$ neighborhood of $S$ thus makes an error
bounded by $C_{s,b,r} e^{-c'R}$ for fixed degree $r$, by telescoping
the finite products. This controls the coefficients in fermion
variables. The link dependence can simultaneously be truncated by
the hopping polynomials, using their operator error on the retained
ball, with a polynomial volume cost absorbed by a smaller exponent.
The estimates for fixed support and for arbitrary slot count in (5)
are different. The former can grow with $s$.

## 4. What becomes of the remaining gauge equation?

By (2), $\nabla$ preserves $q$-boundaries. Hence in degree zero the
rule $\Pi_S\nabla_X$ on projected sections has curvature zero.
Indeed $\nabla_Y F-\Pi_S\nabla_Y F$ is a boundary by (3) of the
centered proof, so applying $\Pi_S\nabla_X$ kills the difference.
Interchange $X,Y$ and use (2). This argument does not require
$\nabla_X$ to commute with the orthogonal projection on all sources.

For the full slot set, (1) of [Measurements](measurements.md)
identifies the quotient with scalars by $\omega_D$. Under this
identification the remaining equation is exactly $X$ on the
*undivided density*. For any fixed list of link marks the induced
scalar and all its derivatives are bounded by the exterior norms
of the corresponding marked inputs with volume-independent constants.
Indeed iterate (2), use (3) and $\|\omega_D\|=1$. A weighted source
carries all derivatives of its scalar weight with it. No bound on a
normalized infinite-volume response follows from a bound on one
individual undivided coefficient.
