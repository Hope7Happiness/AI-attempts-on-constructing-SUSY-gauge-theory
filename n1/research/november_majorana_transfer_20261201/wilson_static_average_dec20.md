# Electric energy per marked Wilson site in a growing parity pattern

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08.5 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main
**06b428d2c213a334d72547509bcbdfd63708e6f3**.

Use [local changes (1)–(4)](wilson_static_patches_dec20.md)
at **7b92b5e449f4305d92017c6936772791e341a4de** with the same
original Wilson transfer, $N,h=1/\beta$, mass and coupling
ranges and either weight. Keep all thermal multiplicities.

## 1. The correlations about a uniformly chosen odd site

Take odd sites $A=Y\cup B$ with $Y$ nonempty and
$\operatorname{dist}(Y,B)\to\infty$, allowing $B$ empty.
Use the single chosen list of local changes §1 for each $N$.
Write $m_Y=|Y|$. In the finite kinetic trace let $a_{xy}^{(N)}$
be the real spin product in local changes §3 using a fixed
coordinate path between $x,y\in Y$. For a displacement $u$ put
$$
 a_N(u)=\frac1{m_Y}\sum_{\substack{x\in Y,\ x+u\in Y\\{\rm sites}}}
                                 a^{(N)}_{x,x+u} .
$$
This includes the zero displacement. At any fixed distance
the choice of paths of bounded length affects the result by
$o(1)$ uniformly over positions. Otherwise one can center at
violating sites and use [flatness (4)](wilson_cube_flatness_dec20.md)
on their common finite box. The same holds for local spin
products transported to one common root. Extract a subsequence
on which $a_N(u)\to a(u)$ at all fixed displacements.

The function $a$ is positive definite on $\mathbb Z^3$ with
$a(0)=3/4$. Indeed take the squared norm of any fixed finite
linear combination of the spins on a translate of its support
after transporting to one root, using zero for sites outside
$Y$. Take the kinetic expectation and sum over translations.
Dividing by $m_Y$ gives the claimed quadratic form up to $o(1)$.
Only $C m_Y$ translates are nonzero for each fixed test.
The real spin products here are symmetric in the common
frame. One can use real and imaginary parts separately.

There is a positive measure $\nu$ on the momentum torus with
$$
   a(u)=\int \cos(q\cdot u)\,d\nu(q),\qquad \int d\nu=3/4.
$$
For instance use as densities in probability Haar the
nonnegative trigonometric polynomials
$$
  L^{-3}\sum_{\substack{x,y\in\{0,\ldots,L-1\}^3\\{\rm sites}}}
                            a(y-x)e^{\mathrm i q\cdot(y-x)} .
$$
Their masses are $3/4$ and their Fourier coefficients tend to
$a(u)$ by the overlap of the two cubes. Take a weak limit
on the compact torus.

Let $\lambda(q)=\sum_{i\ {\rm axes}}|e^{\mathrm i q_i}-1|^2$,
the symbol of the positive counting Laplacian. We prove
$$
 \boxed{\displaystyle
       \frac9{104}\le \int\frac{d\nu(q)}{\lambda(q)}<\infty .}        \tag{1}
$$
This uses the actual kinetic spin products, including the
possible influence of exterior sites.

## 2. The current at a random endpoint

For $x\in Y$ let $V_{x,N}(x+u)$ be the sum along a fixed
coordinate path of the finite kinetic currents probing $J_x$
as in [flow §2](wilson_static_flow_dec20.md). Put
$V_{x,N}(x)=0$. Along the path transport the generator from
$x$ by its prefix. For every fixed finite set of offsets (3)
of local changes yields
$$
 \begin{aligned}
   |V_{x,N}(x+u)|&\le C+o(1),\\
   \sum_{e\ {\rm unit\ steps}}
       [V_{x,N}(x+u+e)-V_{x,N}(x+u)]
      &=-\mathbf1_{x+u\in Y}\,a_{x,x+u}^{(N)}+o(1).
 \end{aligned}                                                       \tag{2}
$$
A product with an absent site is zero. The constant does
not depend on the chosen offsets. The errors are uniform
in $x$ at each fixed set. Indeed every violating sequence
has a further subsequence to which local changes §3 applies.
Here the expanding exclusion radius and the distance from
$B$ ensure that all occupied sites in this test belong to
$Y$. No convergence of the current at growing offsets is used.

Use the lazy walk with holding probability $1/2$ and probability
$1/12$ per directed step. Denote by $p_t(u)$ its mass at $u$
after $t$ steps from zero. Its Fourier multiplier in one step
is $r(q)=1-\lambda(q)/12\in[0,1]$. For fixed $t$, iterate
(2) from $u=0$ and average over $x$ to obtain
$$
 \begin{aligned}
 &\lim_{N\to\infty}
 \frac1{m_Y}\sum_{x\in Y\ {\rm sites}}\sum_{u\ {\rm sites}}
                        p_t(u)V_{x,N}(x+u)\\
 &\qquad=-\frac1{12}\sum_{\substack{0\le i<t\\{\rm walk\ times}}}
                           \sum_{u\ {\rm sites}}p_i(u)a(u)
 =-\int\frac{1-r(q)^t}{\lambda(q)}\,d\nu(q) .                       \tag{3}
 \end{aligned}
$$
The integrand at zero is $t/12$. By the first bound of (2)
and monotone convergence the integral in (1) is finite,
and $\nu$ has no atom at zero.

For the lower bound in (1), at each $x\in Y$ couple the
$d$ neighboring fundamentals in $Y$ first. Their total
spin $j$ is at most $d/2$. Its product with $J_x$ has
eigenvalues $j/2$ and $-(j+1)/2$ for $j>0$, zero for $j=0$,
by the two Casimir differences. Thus this product is at
least $-(d+2)/4\ge-2$. Use the common frame at $x$,
then average. It follows that
$$
 \int \lambda\,d\nu=6\cdot\tfrac34-\sum_{e\ {\rm unit\ steps}}a(e)
                \le\tfrac{13}{2},\qquad
 \int \lambda^{-1}\,d\nu\ge\frac{(3/4)^2}{13/2}=\frac9{104}.
$$

Two estimates will allow the same walk to be started at a
common root in a fixed window. First,
$$
 \sup_x G_{p_t}(x)\le\int_{[-\pi,\pi]^3}
             \frac{r(q)^t}{\lambda(q)}\,\frac{d^3q}{(2\pi)^3}
                           \longrightarrow0 .                       \tag{4}
$$
Use the Fourier formula of [spin comparison (1)](wilson_static_intertwiner_dec20.md)
and integrability. This also bounds $G_{p_t p_t}$.
Second, for any fixed $v$,
$$
       \sum_{u\ {\rm sites}}|p_t(u-v)-p_t(u)|\longrightarrow0 .       \tag{5}
$$
For one coordinate write the step distribution as a mixture
with weight $1/6$ on a fair choice of zero or that positive
step, and the rest a probability. The number of fair trials is binomial
with parameters $t,1/6$ and tends to infinity in probability. Conditional on their number
$b$ and on the other increments, the displacement on this
axis is a translate of the binomial with parameters $b,1/2$.
Its difference norm with the unit translate is twice its
largest atom, tending to zero. For even $b=2j$ that atom is
$\prod_{1\le i\le j\ {\rm factors}}(1-1/(2i))$, and the
odd case follows by convolution. Average, use the bound two,
and telescope over the fixed displacement. This proves (5).

## 3. Balls of all translates

For $L\ge2$ use the Euclidean ball of radius $L$ with
**continuous** center $w$ on the spatial torus of side $N$.
Write $v_L=4\pi L^3/3$ and $X=Y\cap B_L(w)$. For each fixed
$L$ take $N>8L$. In a common tree frame for that ball write
$\rho_X$ for its finite kinetic spin density. In the lifted
ball set
$$
  \tfrac12\operatorname{tr}(\rho_X H)=\sum_{x,y\in X\ {\rm sites}}G(x,y)
                     \operatorname{Re}\operatorname{tr}(\rho_X J_x\cdot J_y).
$$
This is the Green quadratic form, half the expected energy of
spin comparison (1). It is nonnegative by the Fourier formula.
Use zero for the empty ball. Then
$$
 \boxed{\displaystyle
 \lim_{L\to\infty}\lim_{N\to\infty}
    \frac1{m_Y v_L}\int_{[0,N)^3} \tfrac12\operatorname{tr}(\rho_X H)\,d^3w
           =\int\frac{d\nu}{\lambda}.}                               \tag{6}
$$
Cutoff limits here are on the chosen subsequence.

Indeed the overlap fraction $b_L(u)$ of two such balls
with center difference $u$ is their intersection volume
divided by $v_L$. For fixed $L$, the inner limit is
$$
    \sum_{u\ {\rm sites}} b_L(u)G(0,u)a(u)
       =\int (K_L*\lambda^{-1})(q)\,d\nu(q).
$$
The replacement by the common frame costs $o(1)$ since
there are a bounded number of offsets at fixed $L$.
Convolution uses probability Haar. The multiplier
$K_L(q)=\sum_{u\ {\rm sites}} b_L(u)e^{\mathrm i q\cdot u}$
is the periodization of
$$
 \frac{|\widehat{\mathbf1}_{B_L}(p)|^2}{v_L},\qquad
 \widehat{\mathbf1}_{B_L}(p)
  =4\pi\,\frac{\sin(L|p|)-L|p|\cos(L|p|)}{|p|^3}.
$$
The transform is the integral of $e^{-\mathrm i p\cdot w}$
over the ball, with value $v_L$ at zero, by radial integration.
The periodization has precisely the stated Fourier coefficients
by Plancherel and translation. The square is integrable.
The series over $p=q+2\pi j$, $j\in\mathbb Z^3$, converges
uniformly for fixed $L$ by the fourth power tail. Consequently
$K_L\ge0$, $\int K_L(q)d^3q/(2\pi)^3=1$, and in the centered
momentum cube
$$
                K_L(q)\le \frac{C L^3}{(1+L|q|)^4}.                 \tag{7}
$$
The nonzero images together are bounded by $C/L$.

For $s=|q|>0$ use the torus distance from zero.
There are absolute upper and lower bounds on
$\lambda(q)/s^2$ by the sine inequalities. In
$\int K_L(q-p)\lambda(p)^{-1}d^3p/(2\pi)^3$ the part with
$|p|\ge s/2$ is at most $C/s^2$. The rest is bounded by
$C L^3s/(1+Ls)^4\le C/s^2$ by (7) and radial integration.
For fixed $q\ne0$ this latter part tends to zero, and in
the first part (7) concentrates at $p=q$. The convolution
therefore tends to $1/\lambda(q)$ off zero with an integrable
majorant for $\nu$ by (1). This proves (6). The radial
fourth power bound avoids any regularity assumption on
$\nu$ along coordinate axes.

[Exact checks](check_wilson_static_average_dec20.py) test
the walk sign, positive multiplier, truncated potential,
neighbor products, continuous overlap and spectral lower
bound.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
