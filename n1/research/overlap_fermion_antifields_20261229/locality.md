# A local approximate primitive for a growing set of equations

Work pointwise on the supported fields with the norm, slots $S$,
equations $q$, projection $\Pi$ and least-norm homotopy $h$ of
[Centered](centered.md). Let $s=|S|\ge1$ and $\rho=1023/1024$.
A mark $J$ is an ordered list of $b$ invariant link derivatives of
unit norm as in [Marks](marks.md), possibly empty. Constants below
are independent of $s$, the volume, rank, antifield degree $r$ and
cutoff. They can depend on $b$.

**Result.** For $k\ge k_0$ there are operators $h^{[k]},\Pi^{[k]}$
constructed using only links and fermion operators in the union of
the radius $1+2k$ neighborhoods of $S$, including the original
transition signs. With the degree-zero projection extended by zero,

$$
\begin{split}
 \|X_J(h^{[k]}_r-h_r)\|
   &\le C_b\frac{\min(1,\sqrt{s}\rho^k)}{\sqrt{r+1}},\\
 \|X_J(\Pi^{[k]}-\Pi)\|
   &\le C_b\min(1,\sqrt{s}\rho^k),\\
 \left\|X_J\left(
  1-\Pi-q h^{[k]}-h^{[k]} q\right)\big|_r\right\|
   &\le C_b\sqrt{s}\rho^k .
\end{split}\tag{1}
$$

In the last line the differential is the **original** $q$. In
particular, if $q x=0$ and $\Pi x=0$, the local output $h^{[k]}x$
solves the original equation up to $C_0\sqrt s\rho^k\|x\|$,
including degree zero. The region grows logarithmically in $s$
for fixed accuracy. At derivative order $b$ one uses the Leibniz
rule on (1) for a varying cycle. Locality refers to the operator
applied to that input, which retains its own support. A large
disconnected region need not have a small diameter.

The proof corrects the truncated *rows*, keeping the canonical
anticommutation relations (CAR) exact. An uncorrected hopping
polynomial generally loses the integer occupation spectrum.
The corrected rows are an auxiliary approximation in coefficient
norm. We never insert a new action into the gauge law.

## 1. Correcting the finite rows locally

Use the column $f=(e,a)^T$ of creation and deletion operators, with
the two blocks stacked. Write $(L_S,L_S^*)^T=W f$, where $*$ in
the stack takes the adjoint operator component by component. For
example the first $s$ rows are the selected rows of
$[\,D,\ (1-D)C^{-1}\,]$. Then

$$
 WW^*=1_{2s},\qquad W=J_s\overline W J_n
$$

by the CAR, where $J_d$ interchanges the two $d$-blocks.
The second equation enforces adjoint pairing. Conversely these
two equations imply all the CAR of the selected rows since
$\{f_i,f_j^*\}=\delta_{ij}$.

Make $V$ by the identical construction using the hopping polynomial
$D^{[k]}$ of [Marked locality §2](../overlap_adjoint_20261205/marked_locality.md).
On the real support, for every nonempty list $J$,

$$
 \|V-W\|\le C\rho^k,\qquad
 \|X_J(V-W)\|_1\le C_b\rho^k,\qquad \|X_J W\|_1\le C_b .\tag{2}
$$

Here $\|\cdot\|_1$ denotes nuclear norm. To check the middle
inequality, set $A_0=1-H_W^2/256$. In the real series a term of
index $m$ is a bounded multiple of $\Gamma H_W A_0^m$. Use
$\|A_0\|\le511/512=:\sigma<\rho$ on support. Each nonempty
derivative of one factor $H_W$ has bounded nuclear norm. A single
marked hop has fixed spin and color rank as in the cited §3, and
further derivatives either vanish or act on the same hop with
bounded matrices. This also proves the claim for a marked $A_0$
by Leibniz. In a differentiated product at least one such factor
occurs. Bound this one in nuclear norm and the others in operator
norm. At most $b$ copies of $A_0$ are affected, with at most
$(m+1)^b$ assignments to factors, even for repeated noncommuting
marks. The tail is bounded by

$$
 C_b\sum_{m\ge k}(m+1)^b\sigma^{m-b}\le C'_b\rho^k.
$$

This proves (2) including conjugate and compressed blocks. The same
argument with $\sigma=1-1/640$ works on the smaller real neighborhood
with $H_W^2>2/5$ and the same upper bound. No derivative of an
eigenvector is taken.

Choose $k_0$ so $\|VV^*-1\|\le1/2$ for $k\ge k_0$, independently
of $S$. Put

$$
 W'=(VV^*)^{-1/2}V .
$$

This is a row isometry and still has the $J$ symmetry, by the real
power series at the identity. Therefore it gives exact CAR rows
$L'_S$. It requires only the prescribed union of neighborhoods.
The inverse square root acts on $2s$ rows. For the unmarked
operator norm and all nonempty nuclear-norm derivatives, $W'$ in
place of $V$ satisfies (2). Indeed $E=VV^*-WW^*$ is $O(\rho^k)$
in precisely those norms by the product rule. The series for
$(1+E)^{-1/2}-1$ has coefficients of modulus at most one and
starts with $E$. At order $b$ its differentiated $m$th term
has at most $m^b$ assignments, at least $m-b$ undifferentiated
factors of norm at most $1/2$ when $m\ge b$, and at least one marked
factor in nuclear norm for $b>0$. This gives the claim by summation.
Gauge covariance is preserved under simultaneous transformation
of the selected row space and the original endpoints. For a fixed
set of complete color multiplets it holds in the literal coordinates.

## 2. Why the cost is a square root

Use primes for all the operators formed with $L'_S$, so $h'=h^{[k]}$
and $\Pi'=\Pi^{[k]}$. Write $\epsilon=\sqrt{s}\rho^k$.
Let $A x=(L_i^* x)_{i\in S}$ be the column operator to the orthogonal
sum of $s$ copies of the space. Then $M=A^*A$, $M'=A'^*A'$ and

$$
 \|A-A'\|\le C\epsilon,\qquad
 \|(q^*-q'^*)|_r\|\le C\sqrt{r+1}\,\epsilon .\tag{3}
$$

For the first estimate apply the CAR norm bound on each coefficient
row of $W-W'$ and sum squares. For the second use the column
followed by $\sum_i p_i y_i$. This last operator into degree $r+1$
has norm $\sqrt{r+1}$, since its product with its adjoint is the
number operator there. Taking adjoints gives
$\|(q-q')|_r\|\le C\sqrt{r}\,\epsilon$. Each assertion holds
after any fixed number of ordered derivatives by (2). Moreover
for **nonempty** $J$ the argument of [Marks §3](marks.md) gives

$$
 \|X_J(M-M')\|\le C_b\rho^k,\qquad
 \|X_J M'\|\le C_b,\qquad
 \|X_J q'^*|_r\|\le C_b\sqrt{r+1} .\tag{4}
$$

For clarity, for two row matrices $U,V_1$ the contraction
$\sum_i (U f)_i (V_1 f)_i^*$ has norm at most
$\|U\|_1\|V_1\|$, by singular-value expansion in the first
factor and the CAR bound on an arbitrary row combination of
the second. The roles can be exchanged by adjoint. In each
differentiated difference at least one factor is marked and one
is a difference, possibly the same factor. This proves (4).
Using the crude undifferentiated $\|M-M'\|$ would lose a power of
$\sqrt s$.

Set $t=r+1$, $K=(M+t)^{-1}$ and $K'=(M'+t)^{-1}$ on the output
degree. By the positive spectrum,
$\|K\|\le t^{-1}$, $\|A K\|\le (2\sqrt t)^{-1}$, and likewise
with primes. For any $y,z$,

$$
 |\langle y,(M-M')z\rangle|
 \le C\epsilon\big(\|Ay\|\|z\|+\|y\|\|A'z\|\big).\tag{5}
$$

Indeed insert $\langle Ay,A'z\rangle$ between the two pairings.
Thus $\|K-K'\|\le C\epsilon t^{-3/2}$ by the resolvent identity.
In (5) one may also use $z=h'_r x$: by (3),(7) of
[Centered](centered.md),
$\|h'_r\|\le\sqrt{2/t}$ and $\|A'h'_r\|\le1$. For the latter,
on degree $r+1$, $M'\le\Delta'$, and
$\Delta'h'_r=q'^*|_r$ while $q' q'^*\le\Delta'$ on the input
degree. Equivalently use the spectral splitting of
$q'^*(\Delta')^{-1}$ off the kernel, which gives
$\|(\Delta')^{1/2}h'_r\|\le1$. Taking $y=K u$ gives
$\|K(M-M')h'_r\|\le C\epsilon/t$. Hence

$$
 h_r-h'_r=K(q^*-q'^*)|_r+K(M'-M)h'_r
$$

has norm at most $C\epsilon/\sqrt t$. For the projection use
the circle $|z|=1/2$. Both resolvents have norm at most two
and $\|A(z-M)^{-1}\|\le2$ by integer spectrum, also with $A'$ and
$M'$. Apply (5) to the adjoint resolvent on the left and the
primed resolvent on the right. The difference costs $C\epsilon$,
and integration yields the same bound for the projections.

## 3. Marks and the original equation error

The individual estimates of [Marks (5)](marks.md) hold also for
the primed operators by (4) and the exact CAR. For any nonempty
ordered list differentiate
$(M+t)h_r=q^*|_r$ and its primed version. After applying $K$ or
$K'$, the right sides consist of a marked $q^*$ term and the
ordered Leibniz splits into a nontrivially marked $M$ and a lower
derivative of $h_r$. Their individual norms before the inverse
cost at most $C_b\sqrt t$. Their differences cost
$C_b\epsilon\sqrt t$ by (3),(4) and induction. The inverse
difference costs $C\epsilon t^{-3/2}$. This proves the first
estimate in (1), taking also the separate bounds. The same
induction on the circle, differentiating the resolvent identity
$(z-M)(z-M)^{-1}=1$, proves the second. Finally the last
operator in (1) equals

$$
 (\Pi'-\Pi)+(q'-q)h'+h'(q'-q).
$$

Use (3) and the individual marked estimates. The adjacent degree
factors cancel, and the degree-lowering term on degree zero
vanishes identically. This proves (1).

For example choose $k$ such that $C_0\sqrt s\rho^k<1/2$.
On the exact cycles the residual $R=1-qh'$ takes values in
the exact cycles and has norm below $1/2$. Thus
$\sum_{j\ge0} h' R^j x$ is also a primitive. Only the first term
is guaranteed to use the stated neighborhood, since the residual
uses the full $q$. A direct quasi-local expansion of the least-norm
answer is $h^{[k]}+\sum_{j\ge k}(h^{[j+1]}-h^{[j]})$ with the
geometric marked bounds above. All these estimates are at the
level of the source coefficients. The original signed denominator,
physical scaling and sums of many source histories still need
their own bounds.

## 4. Sharpness for the CAR perturbation argument

Use $m$ independent pairs of slots, all selected. At angle zero
let $L_i=e_i$. In one pair replace these operators by
$c e_1+d a_2,c e_2-d a_1$ with $c=\cos\theta,d=\sin\theta$.
The perturbed CAR are exact and the row operator error is
$O(|\theta|)$ uniformly in $m$. The normalized empty state
for this pair becomes $c-d\psi_1\psi_2$. Hence the two rank-one
vacuum projections differ by $\sqrt{1-c^{2m}}$. On the old
vacuum the squared norm of the new homotopy is at least
$md^2 c^{2(m-1)}/2$: keep just the states with one pair
doubly occupied in the new basis and use the degree-zero
energy equality from [Centered §3](centered.md). The old answer
was zero. For $\sqrt m|\theta|$ small these give lower bounds
of order $\sqrt m|\theta|$ for both changes. This is sharpness
under the abstract row error alone. It does not exhibit a
specific supported gauge field attaining the hopping estimate.
