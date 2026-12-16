# Wilson one-loop mass exclusion with a $g^{2+2/21}$ remainder

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
November Majorana source pressure, Wilson–Majorana B08, C14, C18.
Human operator Li Botao. Proof and checks by OpenAI Codex GPT-6
`/root/wilson`. Input main `125b45d224da4b2048b0c9db72365ae645ed1376`.
All relative source links refer to that input.

## 1. Claim

Use the full signed Wilson–Majorana law of
[moving exclusion §§1–5](../../november_majorana_transfer_20261201/wilson_moving_exclusion_dec15.md)
with periodic gauge links, adjoint spin, original charge divisor, negative exponent,
spatial periodicity and thermal time. Let $p_-$ denote thermal odd probability.
For $\beta=4/g^2$ with $\beta/\log N$ in a compact positive interval, set

$$
\begin{aligned}
\hat q_\mu &=2\sin(q_\mu/2), \qquad
F(q)=(\hat q^2/2)^2+\sum_\mu \sin^2 q_\mu,\\
\alpha_* &= \int_{[-\pi,\pi]^4}
      \left(\frac{2}{\hat q^2}+\frac4{F(q)}\right)\frac{d^4q}{(2\pi)^4},
\qquad \epsilon=g^{2/21}.
\end{aligned}
$$

There are fixed $C_0,C_1$ such that for all sufficiently large $N$, if
$m\le0$ and $b=m+(\alpha_*-C_0\epsilon)g^2>0$, then

$$
             p_-\le\min(1,C_1N^3(1+b)^{-N}).                       \tag{1}
$$

This bound requires no assumed Ward signal. For $3\mid N$, $\beta=4\log N$,
$t=N/3$ and $|m|\le1/2592$, with the original determinant and numerator
of [curvature endpoint §4](../../november_majorana_transfer_20261201/wilson_curvature_endpoint_dec16.md)
and thermal partition $Z_N$, it implies, for any fixed $\kappa>0$,

$$
 \max\left(\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
           \frac{N^{10}|P_t|}{Z_N^2g^4}\right)\ge\kappa
 \quad\Longrightarrow\quad
 \boxed{-K\beta^{-5/9}\sqrt{1+\log\beta}<m
      \le-\alpha_*g^2+C_\kappa g^{2+2/21}}.                         \tag{2}
$$

The left endpoint is unchanged. On the right, the previous remainder
was $C_\kappa g^{2+1/100}$. The exponent $2/21$ uses a larger fixed box prefactor suggested by
OpenAI Codex GPT-6 reviewer `/root/review_w`. The improvement uses the one-loop
quadratic minimum in a conditional estimate with growing cell size.
There is no assumption of a convergent mass expansion.

## 2. Boundary losses in frequency shells

Use [residual symbol (1)–(4)](../../november_majorana_transfer_20261201/wilson_residual_symbol_dec13.md)
and [moving cell §§1–2](../../november_majorana_transfer_20261201/wilson_moving_cell_dec15.md).
Set $L=\lceil\epsilon^{-1}\rceil$, $n=L^4$, $\rho=\epsilon^{-2}$.
On an auxiliary periodic $L$-cube the flat output $B$ consists of the
four forward increments divided by $\sqrt 2$ and the massless Wilson
row times $\sqrt\rho$. For an angular array $A$ and constant unit spin-color
vector $w$ denote its link derivative by $\dot B(A)w$.
The source [WilsonFrame, lap_factor and diff_skew, lines 20–78](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L78)
uses unitary translations commuting with Euclidean spin and chirality.
Indeed $(1-T)^*(1-T)=2-T-T^*$ and $T-T^*$ is skew. These give
the same kinetic form for the adjoint shifts including any unitary
scalar seam phases. The massless row is the source's $1+H_0$.

Take real transverse mean-zero links with inner product from
the squared oriented curl $\|\mathrm d A\|_2^2$. In that metric let
$H_w A$ be the minimum-norm output $\dot B(A)w+B\phi$ as $\phi$
varies freely. This is linear by residual symbol (3). For shell index $j=1,2,4,\ldots$ group the centered
integer frequencies with maximum norm in $[j,2j)$. By the mode minimum
and Riemann estimate in the cited proofs,

$$
 \|H_w|_j\|\le C L/j,\qquad
 n^{-1}\|H_w\|_{\rm HS}^2\ge \alpha_*-C/L .
$$

Here and below the Hilbert–Schmidt norms use real dimensions for
Gaussian maps. The first inequality follows because the Dirac penalty
after minimizing has multiplier $\rho W/(W+\rho F)\le1/2$ for
$W=\hat q^2/2$. The grid error of the limiting integrand costs
$C/L$ from its integrable gradient bound $C|q|^{-3}$ away from
the $O(1/L)$ neighborhood of zero, which costs $C/L^2$. The finite
penalty error is at most $C/\rho$.

On the open cube use the axial tree from **any** root, taking the
axes in increasing order. The free edges are nontree internal edges
whose incident plaquettes are all internal. Write $J$ for extension
by zero on all other edges, including wraps. With norm
$\|\mathrm d Jx\|_2$, free arrays map isometrically to transverse
mean-zero links by subtracting gradients and constants. Indeed the
curl is unchanged, does not touch a wrap, and the only curl-free
array zero on the tree in the open cube is zero. Let $Q$ denote
this isometric inclusion.

Give the outputs the quotient norm modulo the span of the range
of $B$, all discarded rows (wrap edges and noninterior Dirac rows),
all constant outputs and at most twelve further fixed complex vectors.
Write $[y]$ for a class, with norm the minimum over representatives.
Then, uniformly in those vectors and the root,

$$
              n^{-1}\|[H_w Q]\|_{\rm HS}^2\ge\alpha_*-C/L .            \tag{3}
$$

For the input, any shell field $A$ can be made zero on the tree by
subtracting the periodic vertex gradient of its path sum from the root.
For a single Fourier mode this sum is a sum of products over the
four coordinates. Each factor is constant, a character with frequency
of modulus at most $2j$, or a linear coordinate. Indeed on the one
axis being summed there is a finite geometric sum, linear at zero
frequency. Signed runs give the same formula. At a fixed coordinate
plane each remaining coordinate lies in a span of dimension at
most $4j+4$, allowing also an indicator of its last site. Indeed
a one-step cyclic translate of a linear coordinate adds a jump
there. The three remaining factors thus span at most $Cj^3$
dimensions, including translates by a single edge. Outside the tree the
forbidden edges are wraps or have a fixed transverse coordinate
$0$ or $L-1$. Consequently the rank of the boundary values of
the tree-gauged array on this shell is at most $Cj^3$.
Their kernel lies in the image of $Q$ because the subtracted
gradient disappears on returning to transverse mean-zero links.

For outputs, $H_w$ preserves the shell and its minimizer is orthogonal
to the range of $B$. The same three-variable count without path
sums bounds the rank of the discarded row values there. Impose that
these values vanish and that the inner products with the twelve
fixed vectors vanish. Then $H_w A$ is already a minimum-norm
representative of its class, since it also misses the constant modes.

The simultaneous input and output conditions thus cost at most
$Cj^3$ real dimensions in each shell. Choose an orthonormal basis
of their kernel in each shell. Their union lies in the image of $Q$
and is orthonormal there. The sum of the squared output norms on
these inputs is a lower bound on the restricted squared
Hilbert–Schmidt norm. Completing each shell basis separately in
the unrestricted calculation adds at most
$C\sum_j j^3(L/j)^2\le C L^3$, giving (3).

Let $\xi$ be a unit Gaussian in the free curl norm.
Denote its transverse representative by $A=Q\xi$. For fixed $w$ let
$\lambda_i$ be the squared singular values of $[H_w Q]$.
Their sum of squares is bounded by $C L^4\log(2L)$ since compression
does not increase any singular value and $H_w$ has $O(j^4)$
dimensions per shell. For independent standard normals $z_i$,
the log moment of $\sum_i\lambda_i(1-z_i^2)$ at $s\ge0$ is at most
$s^2\sum_i\lambda_i^2$ by $\log(1+x)\ge x-x^2/2$.
Thus a downward fluctuation $L^3$ costs
$\exp(-cL^2/\log(2L))$. On $\|\mathrm d J\xi\|\le C' L^2$
the maximum output norm over $w$ is at most $C''L^3$.
Use a Euclidean $L^{-4}$ net of size at most $(1+2 L^4)^{24}$
on the unit sphere. Its squared-norm interpolation error is at
most $C L^2$. For a fixed sufficiently large $C_2$ this gives

$$
 \Pr\left\{\inf_{\|w\|=1}\|[H_w A]\|^2\le n(\alpha_*-C_2/L),
                \ \|\mathrm d J\xi\|\le C'L^2\right\}
                 \le e^{-c L^2/\log(2L)}.                           \tag{4}
$$

## 3. Compact conditional law in the curl metric

Keep the conditional Haar construction and generators $-\mathrm i\sigma_a/2$
of [conditional cell §§1–3](../../november_majorana_transfer_20261201/wilson_conditional_cell_dec13.md).
Allow any positive auxiliary weight with log variation bounded by
$\epsilon^{-4}$ times the sum of fundamental link chords changed.
Call a cube smooth when the Euclidean norm of its list of internal
plaquette chords is at most $\delta=a L^{-5/2}$, where $a>0$
will be a small fixed number.

By [tree roots §2](../../november_majorana_transfer_20261201/wilson_tree_roots_dec16.md),
on each smooth cube some axial root gives, in its tree frame and
for the array $X$ of internal exponential coordinates,

$$
              \|X\|_\infty\le C L^{1/2}\delta,\qquad
              \|X\|_2\le C L\delta .                                \tag{5}
$$

The maximum bound holds for every root. We take a union over roots,
conditioning separately for each root on all links except its free
ones. Thus each rotation is fixed in the conditional integral.

Here are the estimates controlling Gaussian comparison at fixed root.
For a variation $Y=Jy$ use $\|y\|_c=\|\mathrm d Jy\|_2$.
The same linear path interchange counts give

$$
         \|Y\|_\infty\le C L^{1/2}\|y\|_c,\qquad
         \|Y\|_2\le C L^2\|y\|_c .                                  \tag{6}
$$

Each step crosses at most $3L$ distinct faces. At a fixed root a face
in axes $i<j$ occurs for at most $L^{5-j}\le L^3$ edges, since
the starting coordinates below $j$ are fixed. This proves (6)
by summing Cauchy–Schwarz. Each scalar coordinate evaluation on the
free curl space therefore has norm at most $C L^{1/2}$.

If the numerator admits a smooth completion satisfying (5), choose
one as a reference $X_0$. Use the curl ball of radius $M\delta$
about it, for a large fixed $M$. Every other such completion
belongs to this ball. In detail write the internal action as
$S=\frac12\|\mathcal F(X)\|^2$, with $\mathcal F$ twice the list
of oriented plaquette quaternions minus twice the identity list.
Its linear derivative at zero is the oriented curl up to a fixed
isometry. The difference from linearization in norm is at most
$C\|X\|_\infty\|X\|_2$ by bounded stencil size and bounded second
derivatives. Thus (5) and smoothness imply
$\|\mathrm d X\|_2\le2\delta+C L^{3/2}\delta^2\le3\delta$.
The difference of two such coordinates vanishes on the fixed links.

Throughout the ball, (5)–(6) give $\|X\|_2\le C_M L^2\delta$,
$\|X\|_\infty\le C_M L^{1/2}\delta$ and
$\|\mathcal F(X)\|_2\le C_M\delta$ if $a$ is small.
In orthonormal curl coordinates write $T$ for inclusion into the
ordinary link array. Then $\|T\|\le C L^2$ and each row has norm
at most $C L^{1/2}$. The Hessian satisfies

$$
 \|\nabla_c^2 S-1\|_{\rm HS}\le C_M L^{5/2}\delta,
 \qquad
 \|\nabla_c^2 S(X)-\nabla_c^2 S(X')\|_{\rm HS}
                   \le C_M L^{5/2}\|X-X'\|_c .                     \tag{7}
$$

In the second bound the norm denotes curl of the free difference.
Indeed $D\mathcal F(0)T$ is an isometry. The change in $D\mathcal F(X)T$
has Hilbert–Schmidt norm at most $C L^{1/2}\|X\|_2$ by the row
bound, since each output uses a bounded number of inputs and vice
versa. Its Gram matrix changes by at most a constant times this
quantity. The other Hessian term is $T^* A T$ where
$A=\sum_f\mathcal F_f D^2\mathcal F_f$ with real quaternion
coordinates included in $f$. By locality,
$\|AT\|_{\rm HS}\le C L^{1/2}\|\mathcal F(X)\|_2$.
For differences the same estimates apply with $\|X-X'\|_2$
in the first bound and
$\|\mathcal F(X)-\mathcal F(X')\|_2+
\|\mathcal F(X')\|_2\|X-X'\|_\infty$ in the second.
Use the bounded norm of $D\mathcal F(X)T$ along the segment
and (6) to get (7).

At $X_0$ the curl gradient has norm at most $4\delta$ for small
$a$, by $\|\mathcal F(X_0)\|\le2\delta$ and the first derivative
bound. Choose $M=64$, then fix $a$ small enough that the first
bound of (7) is at most $1/4$. The minimum is interior by strong
convexity and within $6\delta$ of $X_0$. Call it $X_*$. On
$X=X_*+gJ\xi$, $\|\xi\|_c\le C'L^2$, a region contained in the
ball, Taylor expansion gives

$$
 \left|\frac{S(X)-S(X_*)}{g^2}
       -\frac12\langle \xi,\nabla_c^2S(X_*)\xi\rangle_c\right|
              \le C g L^{17/2}=o(1).
$$

The log variation of the Haar Jacobian times auxiliary weight is at
most $C g\epsilon^{-4}L^4\|\xi\|_c$ by (6), at most $C g L^{10}=o(1)$
there. The constant Jacobian changing to curl coordinates cancels.
Outside this smaller region the numerator inside the original
ball has integrand bounded relative to the center by
$\exp(-\|\xi\|_c^2/4)$ by convexity and the same log bound.
In dimension at most $12L^4$, taking $C'$ sufficiently large
gives a relative tail $\le e^{-cL^4}$ by removing half this
exponent and integrating the rest. The denominator may be
restricted to the smaller region, which contains at least half
the centered Gaussian integral with precision $\nabla_c^2S(X_*)$
by the second moment.

The density of that Gaussian relative to the unit curl Gaussian
has squared integral $\prod_i(1+h_i)/\sqrt{1+2h_i}$ where
$h_i$ are the eigenvalues of $\nabla_c^2S(X_*)-1$.
Its log is bounded by $C\sum_i h_i^2\le C$ by (7).
Cauchy–Schwarz therefore bounds the conditional probability of
any smooth numerator satisfying (5) by
$C\sqrt p+e^{-cL^4}$ if within the smaller region it implies
a unit Gaussian event of probability $p$. This comparison retains
the Hessian at the conditional stationary point.

## 4. Keeping the Dirac penalty out of the error

Write $\mathcal E$ for the square of the actual paired output on
internal edges and interior Dirac rows. Suppose
$\|v\|^2=n$ and $\mathcal E(v)\le\alpha_*g^2 n$. On tree paths,
Cauchy–Schwarz and normalization give $v=w+g\phi$ with $w$ constant
unit and $\|\phi\|_\infty\le C L^{5/2}$.
Let $R_0$ retain only those internal and interior rows, padding
with zeros. Write $B_*$ for the exact retained operator at $X_*$.
The actual retained output divided by $g$ equals

$$
          B_*w/g+R_0 B\phi+R_0\dot B(J\xi)w+(u,\sqrt\rho\,v_1).
$$

On the smaller region **and** (5), the unweighted errors satisfy

$$
 \|u\|+\|v_1\|
 \le C\big[\|X\|_2(\|\phi\|_\infty+\|J\xi\|_\infty)
              +g\|J\xi\|_2\|J\xi\|_\infty\big]
 \le C (L^{7/2}\delta+gL^{13/2})\le C L .
$$

For the $\phi$ term subtract the operator at zero. For the $w$ term
integrate the link derivative on the segment from $X_*$ to $X$,
using the distance of each stencil from zero. This uses (5) at
the actual field only. All row derivatives before weighting are
bounded and have bounded overlap.

Choose the twelve extra vectors in the quotient as images of constant
inputs under $B_*$. They are fixed by the conditioning.
The error in the quotient has norm at most
$\|u\|+\|v_1\|$, uniformly in $\rho$. Indeed discard the constant
modes, then at each nonzero momentum subtract the flat output on
$D_0(q)^{-1}v_1(q)$ to cancel the second component. The added
edge square is $W(q)\|v_1(q)\|^2/F(q)\le\|v_1(q)\|^2/2$.
The first two principal terms vanish in the quotient, and the linear
response reduces to $[H_w A]$ since gradient derivatives belong
to the range of $B$ and constant-link derivatives are constant.

The norm error divided by $\sqrt n$ is at most $C/L$. Thus if
$\mathcal E(v)\le(\alpha_*-C_3/L)g^2 n$ for a sufficiently large
fixed $C_3$, the event in (4) holds. Section 3 and the union over
$L^4$ roots bound the conditional probability of a smooth failure
by $e^{-cL^2/\log(2L)}$. For each root one first conditions also on
its tree and other fixed edges, then integrates those edges. The
bound is uniform in the exterior.

## 5. Returning to the signed thermal measure

Use the boxes of [moving cell §5](../../november_majorana_transfer_20261201/wilson_moving_cell_dec15.md)
with a sufficiently large fixed $K_0$ and $R=\lfloor K_0\sqrt\epsilon/g\rfloor$, side lengths between $R$ and $2R$,
and $n_B$ sites per box. Tile by $L$-cubes, leaving a fraction
$\le4L/R=o(\epsilon)$. Set $k=\lceil\epsilon n_B/(3L^4)\rceil$.
For the same positive weight as in §3, conditional on all links
except the box's internal links, the probability of $k$ or more
smooth failures is bounded by

$$
 \left(\frac{e n_B}{k L^4}
                  e^{-cL^2/\log(2L)}\right)^k\le e^{-c'\epsilon^5 n_B}.
$$

Use successive conditioning since the other cube events involve
only their own internal edges. At least $k$ nonsmooth cubes cost
at least $2k\delta^2$ in the Wilson action on distinct faces.
Restricting the denominator's internal box links to chord $\le g$
from identity costs $C(1+|\log g|)$ per site in log Haar volume
and rescaled internal action, plus at most $C/(Rg^2)$ per site
in touching boundary action. The weight costs at most
$8\epsilon^{-4}$ per site. Hence the log probability per site is
at most

$$
 -c\epsilon^{10}/g^2+
 C\left(1+|\log g|+\epsilon^{-4}+1/(Rg^2)\right)
 \le-c'\epsilon^{-11}.
$$

Here $g=\epsilon^{21/2}$ and $1/(Rg^2)\le2\epsilon^{-11}/K_0$.
The coefficient $c$ includes the fixed factor $a^2$. The positive
coefficient $C$ is independent of $K_0$ since a rectangular box has
at most $C n_B/R$ boundary faces. After fixing $a$ take
$K_0\ge\max(1,8C/c)$ so this boundary term costs at most
$c\epsilon^{-11}/4$.
Off these events the uncovered and failing sites have fraction
at most $\epsilon$ for large $N$. For a normalized trial field
of box energy at most $\alpha_*g^2 n_B$, the variance estimate of
[residual boxes §2](../../november_majorana_transfer_20261201/wilson_residual_boxes_dec13.md)
bounds the norm of the difference of its length from its mean
by $4\sqrt{\alpha_*}Rg\sqrt{n_B}$. Thus the omitted squared norm
is at most $(1+4K_0\sqrt{\alpha_*})^2\epsilon n_B$.
Summing the disjoint good outputs proves the moving cell (1), (5)
with $c'=\alpha_*-C_*\epsilon$ and probability bound
$e^{-c\epsilon^5 n_B}$ for sufficiently large fixed $C_*$.
As there, (5) holds for every scalar unit seam since the
phases can be removed on a contractible box.

For clarity the scale-dependent steps of
[moving exclusion §§2–5](../../november_majorana_transfer_20261201/wilson_moving_exclusion_dec15.md)
are as follows. Take $C_0=C_*+1$, $h_0=c'g^2$, $d=\epsilon g^2$.
Shift $D_0$ on the union of any boxes covering the failures by
$h_0$ and call the result $D_S$. The form inequality gives
$\operatorname{Re}D_S+2\rho D_S^*D_S\ge h_0-2\rho h_0^2$.
For $b>0$, $m\le0$ and perturbations of norm at most $b+d/4$,
the coercivity loss relative to $d$ from the quadratic terms is
$O(\rho g^4/d)=O(\epsilon^{18})$. Thus the cited inverse estimates
give norm at most $4/d$ and trace norm on any $n'$ sites at most
$C\epsilon^{-2}n'$. The return bound uses $N^4g^4\to\infty$.
The shifted real-sign Pfaffian is positive by continuation to
positive mass. Its link log variation on covered boxes, with all
other boxes passing, is bounded by $C\epsilon^{-2}\le\epsilon^{-4}$
per chord, as required.

Condition on the complement of the covered boxes' internal links
using this shifted weight. The cost for exactly the indicated
failures is at most $e^{-c\epsilon^5 n_S}$ for $n_S$ covered sites,
whereas passage of all has conditional probability at least
$1-N^4 e^{-c\epsilon^5 R^4}\ge1/2$. Indeed
$\epsilon^5 R^4\ge\epsilon^7/(16g^4)$ dominates $\log N=O(g^{-2})$.
Both determinant comparisons and every fixed multiple of their
log cost $C g^2\epsilon^{-2}n_S=C\epsilon^{19} n_S$ are absorbed.
Summing over nonempty covering sets therefore gives the cited (4)
with $\epsilon^7/g^4$ in place of $\epsilon^{13}/g^4$ in the
exponential.

Finally the same trace and norm bounds hold upon distributing a
seam modulus in $[(1+b)^{-N},(1+b)^N]$, a perturbation of norm
at most $b$. The reciprocal determinant and polynomial division
argument of that §4 uses only these bounds, positivity at the
two shifted real signs and the rank $6N^3$ per oriented seam.
Its restoration cost $5M_*/2$ is one of the absorbed fixed multiples.
For $N^3(1+b)^{-N}\le1/1000$ this gives the vacuum difference bound
$C N^3(1+b)^{-N}Z_N$ including unshifted zeros, and hence (1).
For $N^3(1+b)^{-N}>1/1000$ take $C_1\ge1000$ and use $p_-\le1$.
For either floor in (2), the cited §5 forces $m<0$ and, if
$b>0$, $N\log(1+b)\le C_\kappa\log N$. Consequently
$b\le C'_\kappa\log(N)/N=o(g^{2+2/21})$.
When $b\le0$ the conclusion is immediate.

This supplies a necessary mass bound on the original interacting
measure. A nonzero lower bound for the physical signal, control of
the opposite side at order $g^2$, the Ward sign and a massless
trajectory with all normalized sources remain open.
[Finite checks](check.py) test the boundary mechanism, norm and
exponent arithmetic. They do not evaluate the physical integral. Run from this directory
with `python3 -I -B check.py`. The replay passed 374,122 finite checks.
The first boundary test omitted the cyclic jump of a translated linear
coordinate. Restoring the single endpoint indicator resolves that
failure and is included in the rank count in §2.

