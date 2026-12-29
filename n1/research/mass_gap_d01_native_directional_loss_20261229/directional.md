# A bounded directional test with sharp one-axis constant

This is a deterministic comparison on the actual, single
admitted gauge field. There is no curvature expansion or
small-field assumption. Use the smooth column of
[Stationary §1](../overlap_adjoint_20261205/overlap_occupied_stationary_dec24.md)
and [Bands (1)](../overlap_adjoint_20261205/overlap_occupied_bands_dec24.md)
at block width $b=3^j$ with $j\ge1$. Denote the comparison column by $S$ and
$N=\sqrt b\,S$. This calculation applies when its arguments
are the original links. It is not an identification of the
generated gauge history with the microscopic links.

Let the coarse roots be the sublattice of multiples of $b$.
With $p_b$ the 1D probability law of a sum of four independent
uniform integers in $[-(b-1)/2,(b-1)/2]$, the definition is
$$
 N u(R)= b^2\sum_z\prod_i p_b(z_i)\;
    \mathbb E_\pi\,T(P^\pi_R(z))u(R+z) . \tag{1}
$$
Transport follows the ordered coordinate paths on the cover.
The average is over all 24 orders. Their reversals, as a list,
are the same orders. Transitions are the prescribed spin signs
times the actual adjoint parallel transports. We retain the
path order at each step. The comparison in (1) is distinct
from the measured ternary row $Q$.

**Result.** There is a sum $F$ of bounded one-axis tests on the
partially sampled fields and a positive disagreement $V_o$
between path orders such that
$$
 F+V_o\ \le\ 1-N^*N\ \le\ \tfrac43 F+V_o .\tag{2}
$$
The one-axis constant $4/3$ is sharp in the uniform comparison
used below. The upper test in (2) is bounded by $4/3$ even on
a rough field. It does not multiply the microscopic curvature
by $b^2$. [Pressure](pressure.md) explains the importance of
that distinction on the original law. [Spokes](spokes.md)
shows why order and intermediate observations cannot simply
be dropped.

## 1. One axis, with the actual holonomy

On one coordinate circle with a unitary local system let $T$
be the forward parallel shift, $R$ the restriction to roots
and $B=b^{-1}\sum_{j=-(b-1)/2}^{(b-1)/2}T^j$.
Write $D_1=\sqrt b R B$ and $A=\sqrt b R B^4=D_1 B^3$.
Here $D_1$ is the one-axis disjoint centered box coisometry,
unrelated to the fermion matrix. For every circle whose
length is a multiple of $b$,
$$
 1-B^6\ \le\ 1-A^*A\ \le\ \tfrac43(1-B^6).
 \tag{3}
$$
The first inequality follows from $D_1D_1^*=1$.
To see the other, trivialize the line away from the wrap
and diagonalize the unitary holonomy there. The momenta
in a holonomy eigenspace are $(2\pi k+\alpha)/n$ for the
appropriate phase $\alpha$, including the spin transition.
Under restriction, group the $b$ fine frequencies with the
same coarse phase. Each normalized fine exponential restricts
to the same coarse exponential times $b^{-1/2}$, up to
constant phases for translated origins. On this group let
$w_i$ be the real eigenvalues of $B$, put $x_i=w_i^2$ and
let $d$ be the column adjoint of the row of $D_1$. Then
$|d_i|^2=x_i$ and $\sum_i x_i=1$ by coisometry.
On this group the nonnegative extra term in $1-A^*A$ is
$$
 K=B^3(1-dd^*)B^3.
$$
The comparison diagonal is $G=1-B^6$ with entries
$1-x_i^3$. If any $x_i=1$ then all others vanish and
$K=0$. Otherwise
$$
 \|G^{-1/2}KG^{-1/2}\|
 \le\operatorname{tr}(G^{-1/2}KG^{-1/2})
 =\sum_i\frac{x_i^3}{1+x_i+x_i^2}
 \le\frac13\sum_i x_i=\frac13.
$$
The last inequality uses $3x^2\le1+x+x^2$ on $[0,1]$.
This proves (3), including degeneracies and every unitary
holonomy. Testing on a single Fourier vector with $x_i$
tending to one from below gives ratio
$(1-x_i^4)/(1-x_i^3)\to4/3$, so the uniform constant cannot
be reduced. Such a limit is available by varying the line
holonomy. No joint Fourier decomposition of four noncommuting
shifts has been made.

Each term $1-B^6$ can be evaluated without diagonalization.
If $Y$ is a sum of six independent centered uniform digits,
$$
 \langle v,(1-B^6)v\rangle
 =\tfrac12\mathbb E\|(1-T^Y)v\|^2. \tag{4}
$$
In particular these are finite straight Wilson transports
and their adjoints with nonnegative weights. They have a
fixed number of convolutions and lengths of order $b$.
This is not a bounded-length microscopic stencil.

## 2. Keeping the correct intermediate spaces

For an order $\pi$ use the axes in the order of application
to $u$ (the reverse of the path from the root).
Set $W_{\pi,0}=1$,
$W_{\pi,k}=A_{\pi(k)}W_{\pi,k-1}$ for $1\le k\le4$,
and $N_\pi=W_{\pi,4}$. Previously sampled coordinates
are **already at multiples of $b$**. Each new $A_i$ acts
on the actual fine lines in that slice. Its $B_i$ acts
before the new restriction. In particular, by multiplying
out the four sums we get exactly (1) as
$N=\mathbb E_\pi N_\pi$. Each $W_{\pi,k}$ is a contraction.
Define the positive operators
$$
\begin{split}
 F&=\mathbb E_\pi\sum_{k=1}^4
      W_{\pi,k-1}^*(1-B_{\pi(k)}^6)W_{\pi,k-1},\\
 V_o&=\mathbb E_\pi (N_\pi-N)^*(N_\pi-N)
       =\tfrac12\mathbb E_{\pi,\sigma}
          (N_\pi-N_\sigma)^*(N_\pi-N_\sigma).
\end{split}
$$
There are no independently drawn gauge arguments in this
variance. The exact identity
$$
 1-N^*N=V_o+\mathbb E_\pi\sum_{k=1}^4
         W_{\pi,k-1}^*(1-A_{\pi(k)}^*A_{\pi(k)})W_{\pi,k-1}
$$
follows by adding and subtracting the order average of
$N_\pi^*N_\pi$ and telescoping. Apply (3) in the indicated
slices. This proves (2) as an operator inequality. It also
gives $F+V_o\le1$ and hence the stated upper bound.
With a fixed distribution on orders the same proof uses
its actual weights. The next use of $1/4$ takes the uniform
24-order average.

## 3. Compression, high gap and rank costs

Let $E_t=\mathbf1_{[0,t^2]}(D^*D)$ on the same field and set
$Z_t=E_t(\tfrac43 F+V_o)E_t$. If $Z_t\le\eta E_t$ for
$\eta<1$, then $\|Nu\|^2\ge(1-\eta)\|u\|^2$ on that
spectral space. For $Nv=0$ this implies the sharp bound
$$
 \langle v,D^*D v\rangle
   \ \ge\ t^2(1-\eta)\|v\|^2 .
$$
Indeed for $u=E_t v$ and $v\ne0$, apply contractivity to
$u-v\|u\|^2/\|v\|^2$. Its image is $Nu$ and its squared norm
is $\|u\|^2-\|u\|^4/\|v\|^2$. Thus
$\|u\|^2\le\eta\|v\|^2$ including $u=0$.
[Penalty](penalty.md) gives the sharp quadratic penalty,
the counting functions, and a source-weighted inverse bound.
The number of eigenvalues of
$E_t N^*N E_t$ **on its range space $\operatorname{ran} E_t$**
at most $\delta<1$ is bounded by
$$
 \operatorname{tr}_{E_t}\mathbf1_{[1-\delta,\infty)}(Z_t)
 \ \le\ \frac{\operatorname{tr}_{E_t} Z_t^p}{(1-\delta)^p}
 \qquad(p>0).
$$
Use eigenvalue monotonicity before taking the positive powers.
In particular no operator monotonicity of large powers is
required. For arbitrary columns $A$ with range in $E_t$,
(2) after congruence by $A$ bounds the full source Gram
loss between the same two tests with $W_{\pi,k-1}A$
and $(N_\pi-N)A$. This applies also when $A$ depends on
the gauge history and on which low states were selected.
Averaging this inequality requires its own estimates in
that law.

A consequence in the other direction is the lower bound
$$
 1-N^*N\ge \tfrac14\sum_i(1-B_i^6)
          \ge \tfrac{1}{12} L_{\rm cov}. \tag{5}
$$
Here $L_{\rm cov}=\sum_i(1-(T_i+T_i^*)/2)$.
Keep the first axis alone in the sum for $F$. On one line
with $w=b^{-1}\sum_j e^{ij\theta}$, put $x=|w|^2$.
For the uniform sequence of these phases its variance about
the mean is $1-x$. The $b-1$ successive differences have
squared modulus $2(1-\cos\theta)$ each. Summing the bound
$|z_{j+1}-z_j|^2\le2|z_{j+1}-w|^2+2|z_j-w|^2$
gives $1-x^3\ge1-x\ge(b-1)(1-\cos\theta)/(2b)$.
This proves (5) for all $b\ge3$.

## 4. Why the intermediate and order terms matter

In family A of [Spokes](spokes.md), for a unit constant
charged spinor $u$ the total loss is one and
$\|D u\|=O_B(b^{-5/2})$. In contrast each full-space
first-axis test on $u$ is $O_B(b^{-3})$. To verify this,
the sparse nonuniform angles of axis $i$ lie on at most
$B^3$ full lines, a fraction $b^{-3}$ of sites. Off these
lines the uniform angle times a displacement of at most
$3b$ is $O_B(b^{-3})$, and on the lines use the norm bound
two in (4). This proves the estimate. Projection onto
$\operatorname{ran} E_{\kappa/b}$ changes $u$ by
$O_B(b^{-5/2})$ by [Spectrum](spectrum.md), so the first-axis
energies still tend to zero while the full loss tends to one
on the true low space. This tests the failure of a first-stage
truncation on the actual low band.
The full expression in (2) retains both later planes and order
disagreement.
