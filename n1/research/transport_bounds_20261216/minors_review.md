# Audit of the weighted minors and low sparse test

Li Botao (李博滔), operator. OpenAI Codex GPT-6 /root. 16 December 2026.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18 at D02. Input
[PR #597](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/8f2aedb329ce6c829ef812f7db3e3de8fb8064ac)
8f2aedb329ce6c829ef812f7db3e3de8fb8064ac on main
26b129885a391399e506eb9781f6badb5f4d6e26. Integration includes [#598](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/598)
on cb7d6c68d83ecc5e92b9ce64de56eda02922084f. Internal AI review.

## Vanishing orders and scale

I checked [the weighted estimate](minors.md) in both conventions,
including its use as a seminorm on separated pairs. Per determinant
there are $2(h+m)$ complex columns. Perturbing $2(m-j)-1$ of them
leaves $2(h+j)+1$ columns in a space of dimension at most $2(h+j)$.
In counting this dimension one must first include the bottom rows
and kernel columns. Their sum of ranks is at most $2h$. The two
extra matrix terms in (1) disappear by block row and column additions
which leave the bottom right zero block unchanged. Thus the missing
constant and linear terms in the Taylor step follow at each stage
even when the near minimizers have different row spaces.

For $r=2(m-j-1)$ the argument of the $r$th derivative is within
$d_{j+1}+\epsilon$ of $G$ after the first step. Its next increment
has seminorm at most $d_j+d_{j+1}+2\epsilon$. Polarization only
uses an upper bound on $P$ on seminorm balls, and the matching proof
uses nonnegativity of the complex representation determinant. This
also deals with null directions. A forest with all selected pairs
plus the tree on the other vertices never needs an edge between
coincident sites in a separated list. Enlarging the independent
pair sums there is valid after retaining separation within each pair.

For a direct check on multiplicities, at $m=2$ the spectral majorant
divided by $x_b^4$ is
$$
 \left(\sum_l s_l\right)\left(\sum_{l>1}s_l\right)
 =\sum_{l<j} s_l s_j + \sum_{l>1}s_l^2+
       \sum_{1<l<j}s_l s_j
 \le 2\sum_{l<j}s_l s_j
$$
since $\sum_{l>1}s_l^2\le s_1\sum_{l>1}s_l$. In higher degrees the
successive unused-index sums give the claimed factorial. This
inequality is essential before cancellation with the reduced Pfaffian.
For instance an estimate by a plain squared trace at $m=2$ would
leave a pole at a single small eigenvalue.

For the cubic chord the combination of powers in (4) is
$2/4+6(3/4)=5$. With $n(4t)\le12N^4$ the squared cost is at most
$C/(Nt^5)$ and the square-root sum has ratio $2^{-5/2}$. On the
small-count event multiply this cost by $C s/\beta$ through
$4t\le N^{-1/6}$. Starting the remaining sum at
$t>N^{-1/6}/4$ gives a squared cost $C N^{-1/6}$.
[Reflected transfer (2)](../overlap_adjoint_20261205/overlap_reflected_transfer_dec16.md)
allows the sharper $s=\beta^{-53/50}$. In particular
$$
 d=L_N N^{-1/5}\beta^{-103/250}
 \quad\Longrightarrow\quad
 \frac{s}{\beta N d^5}=
 \frac{\beta^{-103/50}}{L_N^5\beta^{-103/50}}=L_N^{-5}.
$$
All estimates use the physical $x_b$ on the two lines.

## Sparse law

I checked [the low comparison](low_masks.md) separately. The replacement
of the centered inverse by the smooth low part sends a nonzero
quartet to squared value $v/[v+\phi^2(1-v)]$ and keeps all kernel
vectors, so the prefactor in (2) is exactly the ratio of old to
new reduced Pfaffians. The expression is well defined at $\phi=0$
and never calls for a quotient of zero-mode Pfaffians. For a fixed
occupied subset, taking the difference of square roots before the
mask average leaves a single copy of the sampling multiplier after
squaring. The ordered lower comparison is available in every
remaining even degree, even though this can require a different
tree draw in the lower comparison. At degree zero the integral is
exactly one.

In (3) each nonempty matching pays at least one error factor.
Both expansions are valid because interchanging the inverse blocks
only negates the difference block. The complement uses
$u x_b\le64N^{-1/4}$, including the endpoint. For the logarithmic
quartic cost, using the same sharpened $s$ and
$d=L_N N^{-1/3}\beta^{-1/100}$ gives
$$
 \frac{(1+\log(Nd))^2s}{\beta N^2d^6}
 \le C\frac{\beta^{2-103/50+6/100}}{L_N^6}=C L_N^{-6}.
$$
Finally if the square roots have norms $a,b\ge1$ with distance
at most $\delta\min(a,b)$, the norm ratio in either direction
is at most $1+\delta$. For the normalized vectors the distance
is at most $2\delta$. Their sum has norm at most two and total
variation is half the integral of the absolute difference of the
squares. This gives $2\delta$ for the entire joint law, even when
the sparse pressure diverges. No low-frequency integral has been
bounded by this argument.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
