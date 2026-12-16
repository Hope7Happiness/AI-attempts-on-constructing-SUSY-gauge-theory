# Removing a neighborhood of all diagonals from the physical row estimate

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**8609bef29759ff6a5b72832e53b27aed12bca160**.

## 1. A uniform bound on sparse position sets

Use [the Gram comparison §§1–3](overlap_terminal_distances_dec15.md)
**139cce8ec0e65a66606bf5243763abcfa37a5f0c**
at **fc4338c7aa4071ddbacb08315db08954652b09f3**.
Let $E$ be a paired isometry of quaternionic dimension
$n\ge2$ on $V=N^4$ sites with $N=32\cdot3^j$, $j\ge1$.
Assume $\tau A_x\le1$ for each site compression
$A_x=E^*P_x E$ with $\tau$ half the complex trace.
Use its ordered probability $p_E(X)$ on tuples $X$ of
$n$ physical positions, with expectation $\mathbb E_E$.
For the squared chord $q_{ij}$, shortest squared chord
$\delta$ and distance weight $\Psi_n$ of (2) there,

$$
 q_{ij}=\sum_{\ell\ {\rm axes}}
        (2-2\cos(2\pi(X_i-X_j)_\ell)),\qquad
 \delta=\min_{i<j}q_{ij},\qquad
 \min(1,\delta^{2n})\le\Psi_n\le\min(1,\delta^4) .
$$

The lower bound follows since the sum of all edge
powers is at most $2n$. Let $A$ be any set of grid tuples,
including possible repetitions. We prove for
$0<a,\rho\le1$ and $R\ge1$,

$$
 \boxed{\begin{aligned}
 \left(V^{-n/2}\!\sum_{X\in A\ {\rm tuples}}\sqrt{p_E(X)}\right)^2
 &\le C_n\left(a+R^n\frac{|A|}{V^n}
       +\frac{1}{R a^{n-1}\rho^{4n}}\right)\mathbb E_E\Psi_n\\
 &\quad+C_n a^{-n}
         \mathbb E_E\!\left[\Psi_n\mathbf1_{\{\sqrt\delta\le\rho\}}\right].
 \end{aligned}}                                                      \tag{1}
$$

In particular the left side includes the amplitudes
of exact contacts, even though $\Psi_n$ vanishes at
all such tuples. The constant depends only on $n$.
To use (1) first choose $a$ small, then $\rho$ small
if the indicated weighted tail permits it, then $R$
large and finally $|A|/V^n$ small. The conclusion also
holds with $\delta^4$ on both right-hand terms by
the upper bound.

## 2. A marginal after deleting every repeated site

Use [the stable count argument §§2–3](overlap_distinct_sites_dec15.md)
**b32234ecea10049d93de219db08070f7c940e07b**
at **93da907258df042776b5be09364ccbf1cde8d337**.
For a real stable generating polynomial with nonnegative
coefficients write $s_x$ for the original mean count at
a site $x$, and let $\mathcal D$ be the event that every
count is at most one. Assume $\Pr(\mathcal D)>0$.
We show

$$
             \Pr(n_x=1\mid\mathcal D)\ge\frac{s_x}{1+s_x} ,          \tag{2}
$$

where $n_x$ denotes the count. We need only the finite
polynomial definition of stability, nonvanishing at
arguments with positive imaginary parts.

Delete powers above one in variables other than $x$,
one variable at a time. These operations preserve stability
by the cited logarithmic derivative argument. In detail
the constant term in the variable being truncated either
vanishes identically, in which case divide out that
variable and specialize at zero, or is nonzero at
upper half-plane arguments by boundary specialization.
In the latter case the ratio of the linear to the constant
coefficient has nonpositive imaginary part there by
factoring in that variable. The surviving polynomial
is nonzero since the all-distinct part survives.

The mean count at $x$ **cannot decrease** at any step.
To see this let $P(z,t)$ be the current polynomial in
the variable $z$ at $x$ and the variable $t$ being
truncated, with all other arguments one. Put
$p(t)=P(1,t)$ and $u(t)=\partial_zP(1,t)$. Then
$u(t)/p(t)$ is a bounded-at-infinity real rational
function mapping the upper half-plane into the closed
lower half-plane. The degree bound follows from
nonnegativity. For the sign, factor in $z$ with
$\operatorname{Im}t>0$ and sum the reciprocals of
one minus each root. The denominator is nonzero
there by real specialization. All poles are real and
nonpositive by the real-rootedness of $p$. Each actual
pole is simple with positive residue. Indeed a leading
pole of order two or higher has imaginary parts of
both signs on small upper semicircles, while a simple
pole must have positive leading coefficient. Zero
cannot be an actual pole since every absent coefficient
of $p$ is also absent from $u$.

Thus $u$ is a constant times $p$ plus a nonnegative
combination of polynomials $p(t)/(t+\lambda)$ for
roots $-\lambda<0$. For a polynomial $f$ let $L(f)$
be the sum of its constant and linear coefficients.
Writing $p=(t+\lambda)f$ with $f$ nonnegative in
coefficients gives

$$
 \frac{L(f)}{L(p)}\ge\frac{1}{1+\lambda}
                       =\frac{f(1)}{p(1)}
$$

since $L(p)=\lambda L(f)+f(0)\le(1+\lambda)L(f)$
and $L(p)>0$. Consequently $L(u)/L(p)\ge u(1)/p(1)$.
These are exactly the means after and before this
step. Normalization at one is taken after each
truncation.

Only $x$ remains to be truncated. Its current univariate
polynomial $f$ has nonpositive real roots and
$f'(1)/f(1)\ge s_x$. If $f(0)=0$ the final count is
one surely. Otherwise the logarithmic derivative is
nonincreasing for nonnegative arguments by factorization,
so $f'(0)/f(0)\ge s_x$. The final conditional probability
is $f'(0)/(f(0)+f'(0))$. This proves (2).

## 3. Bounding the auxiliary marginal

Use the weights $h_x$ minimizing $\det_{\mathbb H}B$ in
the cited Gram comparison, where $B=\sum_{x\ {\rm sites}}A_x/h_x$
on the nonzero sites, the weights sum to $V$ and
$\det_{\mathbb H}$ is the nonnegative complex determinant
square root. Extend $h_x$ by zero at omitted sites.
Write $p_{\widetilde E}$ for the resulting tilted law
of (4)–(5) there. Its marginal at any label is $h_x/V$,
its mean counts are at most one, and

$$
 p_E(X)=\det_{\mathbb H}B\ p_{\widetilde E}(X)
                      \prod_{i=1}^n h_{x_i},\qquad
 \det_{\mathbb H}B\le C_n\mathbb E_E\Psi_n ,                          \tag{3}
$$

with $x_i$ the site at position $X_i$. The latter
inequality uses the middle term of (6) in that comparison.
Put $H=\{x:h_x>R\}$ and
$p(H)=\sum_{x\in H\ {\rm sites}}h_x/V$.
By (2) and the distinct-cell bound
$\Pr_{\widetilde E}(\mathcal D)\ge e^{-n}$,

$$
 \Pr_{\widetilde E}(\mathcal D,\ x_1\in H)
         \ge\tfrac12 e^{-n}p(H).                                    \tag{4}
$$

Indeed sum (2) over $H$ and divide by $n$ by uniform
ordering. From the event on the left remove tuples
violating one of

$$
       h_{x_i}\ge a,\qquad h_{x_i}h_{x_j}q_{ij}^4\ge a^2\quad(i<j).
$$

The loss of probability is at most $6n^2a$ by the
four-dimensional count in §3 of the Gram comparison.
That count concerns the failure of the pair condition
on **distinct** sites and is linear in any chosen
threshold $a$. On the retained tuples we have
$\Psi_n\prod_i h_{x_i}\ge a^n$ by the edge powers.
If also $\sqrt\delta>\rho$, the stronger bound
$\Psi_n\prod_i h_{x_i}\ge \rho^{4n}R a^{n-1}$ holds
using $x_1\in H$. Split (4) at this radius and apply
(3). It follows that

$$
 \begin{aligned}
 (\det_{\mathbb H}B)\,p(H)
 &\le C_n\left(a+\frac{1}{R a^{n-1}\rho^{4n}}\right)
                                          \mathbb E_E\Psi_n\\
 &\quad+C_n a^{-n}
         \mathbb E_E\!\left[\Psi_n\mathbf1_{\{\sqrt\delta\le\rho\}}\right].
 \end{aligned}                                                       \tag{5}
$$

Finally take the square root of the tuple identity in
(3), sum over $A$ and apply Cauchy–Schwarz to the
tilted probabilities and the product probabilities
$\prod_i(h_{x_i}/V)$. The squared left side in (1)
is at most $\det_{\mathbb H}B$ times the latter
product law's probability of $A$. That probability
is at most $n p(H)+R^n |A|/V^n$. Equations (3) and
(5) prove (1). The final bounds involve no choice of
minimizer and hence can be integrated directly.

## 4. Positive mixtures

The uniformity is useful with an unbounded total mass.
At fixed $n$ let $d\alpha_N(E)$ be any finite positive
mixing measure on the stated frames. Suppose

$$
 \begin{aligned}
 &\sup_N \int\mathbb E_E\Psi_n\,d\alpha_N(E)<\infty,\\
 &\lim_{\rho\downarrow0}\limsup_{N\to\infty}
     \int\mathbb E_E[\Psi_n\mathbf1_{\{\sqrt\delta\le\rho\}}]
                             \,d\alpha_N(E)=0 .
 \end{aligned}                                                       \tag{6}
$$

Then for every sequence $A_N$ of tuples occupying a
vanishing fraction of the grid,

$$
 \int\left(V^{-n/2}\sum_{X\in A_N\ {\rm tuples}}\sqrt{p_E(X)}\right)^2
                                      d\alpha_N(E)\longrightarrow0 .
                                                                         \tag{7}
$$

Apply (1) in the indicated parameter order. For the sets
$\sqrt\delta\le\epsilon$ the left side of (7) tends
to zero under $\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}$.
An ordinary limit at fixed $\epsilon$ is not needed. Their grid fractions are bounded
by $\binom n2 (N^{-1}+\epsilon/2)^4$ by counting
coordinate displacements. One may replace $\Psi_n$
in (6) throughout by the larger $\delta^4$.

The square root in (7) is taken **before** mixing.
The conclusion is not a bound on the probability
of exact contact. It concerns the upper bound on
transported amplitudes. The interacting bounds (6) remain open.

[Exact diagnostics](check_overlap_terminal_spread_dec15.py)
test the successive deletions, marginal bound,
reweighted product estimate and tail split.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
