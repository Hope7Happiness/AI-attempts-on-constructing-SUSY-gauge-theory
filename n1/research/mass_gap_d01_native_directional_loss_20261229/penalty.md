# Sharp high estimates and source inverses from a single observed band

Take the actual massless $H=D^*D$, $a=t^2>0$,
$E=\mathbf1_{[0,a]}(H)$ and a contraction $N$, for example
the [direct smooth column](directional.md) on the same
microscopic links. Work in a finite spin-color space with
its ordinary Hilbert norm. Set
$$
 U=\operatorname{ran} E,\quad W=U^\perp,\quad
 A=N|_U,\quad B=N|_W,\quad G=A^*A,\quad H_U=H|_U.
$$
The hard high operator is $H_\infty$, the restriction of the
**form** of $H$ to $\ker N$. For $c>0$ the soft one is
$H_c=H+cN^*N$ on the full fine space. The following estimates
do not require a stable right inverse, coisometry, locality of
the high projection or invertibility of $D$. They use a
projection on the **input** of $N$. A spectral projection of a
generated operator is a different problem.

## 1. Counts, including hard and soft endpoints

For a Hermitian matrix $T$ write $n_{<s}(T)$ for the count with
multiplicity strictly below $s$. For $0<s<a$,
$$
 n_{<s}(H_\infty)\le n_{<s/a}(G).
 \tag{1}
$$
For $0<s<\min(a,c)$,
$$
 n_{<s}(H_c)\le n_{<s(a+c-s)/(ac)}(G).                     \tag{2}
$$
Both bounds can use the number of eigenvalues of the bounded
$Z_t$ from [Directional §3](directional.md) **strictly above**
one minus the indicated threshold, by eigenvalue monotonicity.
In particular if $G\ge(1-\eta) I$, $0\le\eta\le1$, then
$$
 H_\infty\ge a(1-\eta) I,\qquad
 H_c\ge
 \frac{a+c-\sqrt{(a-c)^2+4ac\eta}}{2}\, I.                  \tag{3}
$$
The constant is optimal using just this contraction, low
observation and cutoff information. For example take
$H=\operatorname{diag}(0,a+\varepsilon)$ and the row
$(\sqrt{1-\eta},\sqrt\eta)$, then let $\varepsilon\downarrow0$.
The hard Rayleigh quotient is $(a+\varepsilon)(1-\eta)$
and the smaller eigenvalue of $H_c$ has trace parameter
$a+\varepsilon+c$ and determinant $(a+\varepsilon)c(1-\eta)$.
This example tests the abstract comparison constants.

For (1) exclude the bad eigenspace in $U$ by requiring
$u=Ev$ to be orthogonal to it, at cost at most its dimension.
Then $G$ has Rayleigh quotient at least $s/a$ on the
remaining low parts. Use the projection argument in
Directional §3 on $v\in\ker N$. For (2) apply the following
bound to $v=u+w$, $w\in W$, on the remaining subspace.
If $\|Au\|^2\ge(1-\eta)\|u\|^2$, $q>0$, then
$$
 (q+c\eta)(q\|w\|^2+c\|Nv\|^2)\ge cq(1-\eta)\|u\|^2 .
 \tag{4}
$$
In fact put $r=c(1-\eta)$, $d=q+c\eta$. Contractivity gives
$\|rAu-dBw\|^2\le r^2\|u\|^2+d^2\|w\|^2$ and
$$
 c d^2\|Nv\|^2+q\|rAu-dBw\|^2
 =cq(q+c)\|Au\|^2+(q+c)\|c\eta Au+dBw\|^2.
$$
Discard the last nonnegative term and cancel $d>0$.
Now $q=a-s$ and $\eta=(a-s)(c-s)/(ac)$ make
$cq(1-\eta)=s(q+c\eta)$. This proves the form bound
$s\|v\|^2$ on the constrained space, giving (2) by the
min-max principle. Letting $s$ increase to the two
thresholds yields (3) with equality allowed.

## 2. Keeping the operator on the observed space

A stronger matrix version retains $H_U$ and arbitrary source
weights on the low band. For $q>0$ set
$$
 f_{q,c}(G)=qc\,G\,\big((q+c)I-cG\big)^{-1}.
$$
It is increasing in $G\le I$ in the operator order, by rewriting
it as $q(q+c)((q+c)I-cG)^{-1}-qI$. It is increasing in $q$
for $0\le G\le I$ by scalar calculus on this one matrix. For
any $u\in U$,
$$
 \inf_{w\in W}\big(q\|w\|^2+c\|Au+Bw\|^2\big)
 = qc\,\langle Au,(q I+c BB^*)^{-1}Au\rangle
 \ge \langle u,f_{q,c}(G)u\rangle.                         \tag{5}
$$
Indeed the minimizer is $-c(q I+c B^*B)^{-1}B^*Au$.
In the remaining form use $BB^*\le I-AA^*$ from
$NN^*\le I$, inverse order, and the intertwining of
$A$ with $G$ and $AA^*$. The lower bound is exact in
(5) when $NN^*=I$. Equation (5) also gives
$$
 n_{<s}(H_c)\le n_{<s}\big(H_U+f_{a-s,c}(G)\big)
 \quad (s<a)
$$
by restricting the negative form to its negative subspace and
projecting injectively to $U$. The injectivity follows from
the positive shifted high block. No simultaneous diagonalization
of $H_U$ and $G$ is needed.

For $\mu>0$ and $L_c=H_U+f_{a,c}(G)$ we have as forms on $U$
$$
 E(H_c+\mu)^{-p}E\big|_U \ \le\ (L_c+\mu I)^{-p}
       \quad(0<p\le1).                                      \tag{6}
$$
For $p=1$ the inverse of the compression of the inverse is
the Schur complement. Its form at $u$ is the infimum over
$w$ with that low part. Bound $H|_W+\mu$ below by
$(a+\mu)I$ and use (5) and monotonicity in $q$.
For $0<p<1$ use this $p=1$ inequality at every $\mu+y$,
$y>0$, and integrate against
$(\sin\pi p/\pi)y^{-p}dy$. In particular for **any** matrix of
test columns $T$ taking values in $U$, congruence by $T$
bounds the full source Gram matrix, including its cross
terms. At $\mu\downarrow0$ this passes to quadratic forms
with possible infinite values, by monotone convergence.
No inverse on a zero direction is silently set to zero.

On a field where $Z_t\le I$ one may replace $G$ on the right
in (6) by $I-Z_t$ using (2) of Directional, order of $f$,
and inverse-power antitonicity in this range of $p$.
Without that hypothesis one cannot in general replace $G$
by $(I-Z_t)_+$ from two separate lower bounds. The count
bounds (1)–(2) still apply. They treat bad directions
explicitly.

## 3. Hard limit and the other source slots

Let $P_0$ be the orthogonal projection onto $\ker N$ and let
$U_0=\ker(I-G)^\perp$ in $U$, with projection $P$ in $U$.
As $c\to\infty$ the left side of (6) converges to
$$
 E P_0(H_\infty+\mu I)^{-p}P_0 E\big|_U .
$$
Here and below the projections include the natural embeddings.
The right side converges to
$$
 P \big(P H_U P|_{U_0} + a\,G(I-G)^{-1}|_{U_0}+\mu I_{U_0}\big)^{-p} P.
 \tag{7}
$$
For the left inverse split at $\ker N$. The diagonal block
on its complement tends to infinity uniformly in that fixed
finite space while all off-diagonal blocks stay bounded.
For the right inverse split at the eigenvalue one of $G$,
where $f_{a,c}(1)=c$. The same block argument applies. Take
the continuous $p$-power of the resulting positive inverses,
including the zero blocks. This proves (7) without commuting
$H_U$ past $P$. Empty subspaces are allowed. The limit here
is at a fixed regulator.

For a full source vector $x+y$ with $x\in U$, $y\in W$, the
squared norm defined by $(H_c+\mu I)^{-p}$ is at most
$$
 \left(\sqrt{\langle x,(L_c+\mu I)^{-p}x\rangle}
          +(a+\mu)^{-p/2}\|y\|\right)^2 .
$$
Use the triangle inequality after applying the inverse
half-power of the indicated form. The high-only estimate
follows from $H_c\ge H$ and the spectral theorem on $W$.
The same formula with (7) controls the hard limit. This
allows selected sources to avoid poor directions even when
the worst singular value is small.

These comparisons apply to the stated positive forms at the
original links. They do not identify a penalized inverse
with the original opposite-Weyl covariance. That covariance
also carries the phase, Pfaffian and specific source rows.
The smooth column has genuine low blind spots as shown in
[Spokes](spokes.md). Averaging the bad-direction count or
the right side of (6) with the required original weights
remains an additional input.
