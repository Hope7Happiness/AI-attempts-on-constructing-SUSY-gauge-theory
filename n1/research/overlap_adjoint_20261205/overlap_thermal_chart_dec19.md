# Thermal holonomy under the full adjoint-overlap source law

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. C14, C18. Li Botao, operator.
OpenAI Codex GPT-6, 19 December 2026. The initial scope reviewer
`/root/scope_o` identified the fundamental-trace obstruction, adjoint
replacement, mixed-angle sign and random-origin argument.
`/root` supplies the uniform moment proof, exponential estimates,
flat-field exclusion and integration. Input main
`cc7b3e03fc40ee28ed852a0b6107dc36de185dd6`.

The fundamental chart [of #617, (1)–(3)](overlap_averaged_holonomy_comparator_dec17.md)
has exponentially small probability of a fixed positive temporal margin
when used on the whole law. The adjoint chart below has the required
differential and gives
$$
 \boxed{\displaystyle 0\le \bar b\le C l e^{-cN^3},\qquad
 d_0\le 1/16+C l e^{-cN^3}+\sqrt{\bar v+\bar q}.}                  \tag{1}
$$
Here $l=3\cdot32^4$ and the terms are precisely the discarded weight,
mean mark, conditional variance and squared conditional mean of
[the origin identity (11)–(12)](overlap_mark_origin_average_dec17.md)
using the new predictor. Both expectation terms inside the square
root are still needed.

## 1. A bound uniform in the inserted strength

Keep $N=32b$, $b=3^i$, $V=N^4$, with $\beta/\log N$ in a compact
positive interval. Use the original smooth plaquette collar,
positive Majorana exponent, periodic gauge and spatial variables,
antiperiodic spin time and all twelve fine coordinates per site.
For the adjoint kernel on this support $H^2\ge1/2$. The November
[Safe.polar_square, Safe.polar_star, WilsonFrame.overlap and gw](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
give a self-adjoint involution by spectral signs and
$D=(1+\mathrm{chir}\,\mathrm{polarity}(H))/2$. The product of
the involutions is unitary, so $\operatorname{Re}D=D^*D$.
There is no assumption that $D$ is invertible.

At **any fixed source origin** use $Q_b$ of
[the complete transported rows](uv20_exact_blocking.md),
$P=Q_b^*Q_b$, $x_b=2/(b+1)$. Write $E_r$ for expectation in the
positive law with density $p(rx_bP)$ relative to the original
gauge weight, divided by its integral, $0\le r\le1$.
As in [the terminal polynomial (1)–(2)](terminal_quadratic_response.md),
at $x=rx_b$ this density before division is
$$
 (1-x)^{2l}\operatorname{Pf}\!\left(C[D+xP/(1-x)]\right).
$$
Every coefficient in $x^2$ is nonnegative, including the exact
kernel residues, so its integral is at least $Z_0$. We use this
polynomial through both endpoints. In particular the proof does
not pay a negative power of $r$.

Put $\eta=\beta^{-3/50}$ and $s=\eta/\beta$. For any $q$ centered
tests of the [many-line theorem (1)–(2)](many_line_cancellation_dec12.md)
on $L\ge C\beta$ selected positive links per word, the product
expectation in this law has modulus at most
$$
                  \exp(CVs-cqL/\beta).                             \tag{2}
$$
Recall that all selected bonds occur once, no two share a plaquette,
and all other factors depend only on unselected links. Each test has
modulus at most one and integral zero in the respective Haar word.

To verify the strength uniformity, use the contours $u=\beta^{-1}$ of
[imaginary shifts (1)–(5)](imaginary_link_shifts_dec12.md).
The continued coisometry uses algebraic transpose on the return path.
Every row before physical dilation has norm at most $e^{8bu}$ by
the disjoint block supports, $b^{-2}$ entries and path length
at most $4(b-1)$. Expand the insertion into its $2l$ charge pairs.
Picking $j$ pairs costs at most $(e^{16bu}/u)^j C_0(i\tau;u)$
in the undivided coefficient, by the clipped minor bound (4) there.
The bound for the full polynomial is consequently
$$
             (1-x+x e^{16bu}/u)^{2l} C_0(i\tau;u).
$$
The logarithm of the prefactor is at most
$C_l(1+N/\beta+\log\beta)$, whose quotient by $Vs$ tends to zero.
At the vacuum endpoint
[the reflected pressure application, §1](../transport_bounds_20261216/low.md)
bounds the second moment of
$(Z_{\rm g}/Z_0)\sup C_0(i\tau;u)$ by $e^{CVs}$.
It uses the mass $m'^2=A u^2/(1+A u^2)$ of the clipped comparison,
the free inverse square sum and [reflected pressure (1)–(2)](overlap_reflected_pressure_dec16.md).
This proves the required contour hypothesis in the actual units of
$E_r$. In particular it proves (2) after the full gauge integration,
also for a convex mixture over origins. The pure gauge collar always
stays on the real variables.

## 2. Averaged measurements and their large deviations

Let $W_x$ be all positive straight coarse gauge links of the
$32^4$ lattice based at fine site $x$. For any measurable real
$F$ with $|F|\le1$ on this product and product Haar $dW$, put
$$
 X_F=V^{-1}\sum_{\substack{x\\\rm fine\ sites}}F(W_x)-\int F\,dW.
$$
For all sufficiently large $N$, all $r$ and each even $k$ in
$C_0 N^3\eta\le k\le c_0 N^3$, we have
$$
 \|X_F\|_{L^k(E_r)}
       \le C\sqrt{k/N^3}+C e^{-cN/\beta}.                           \tag{3}
$$
All constants may depend on the fixed grid. In particular
$$
 \|X_F\|_{L^1(E_r)}\le C\beta^{-3/100},\qquad
 \Pr_r\{|X_F|>\delta\}\le C_\delta e^{-c_\delta N^3}
 \quad(0<\delta<1\ \text{fixed}).                                   \tag{4}
$$
The function may depend on $N$. These are uniform bounds on each
test. They do not claim total variation convergence of a discrete
empirical measure to continuous Haar for a single sample.

Here is the extension of the
[packed moment proof (3)–(6)](full_terminal_haar_dec12.md).
Telescope over the four directions, integrating earlier directions
against Haar. For a fixed direction, divide by two and center the
test in all the coarse links of that direction with the other
directions held fixed. Let $a_0=32^4$ be their number.
In that direction the packing of §2 there supplies $p\ge c N^3$
origins. Indeed the excluded differences are
$b(Y-Z)+t\hat\mu+v$ with $|t|<b$ and $v$ zero or a signed
transverse unit vector. There are at most $7(2b-1)32^4$ such
differences. All translates of the packing work. Within any
packed list the positive segments in the given direction are
disjoint and no two selected links share a face.

Telescope the centered test over its $a_0$ arguments. Each term
is centered in a single length-$b$ word with the remaining links
as exterior data. On $k$ distinct packed origins (2) therefore
bounds the product mean by $a_0^k e^{CVs-ckb/\beta}$.
For clarity, draw independent signs given the links, with means
equal to the centered tests. For their sum $X$ use $H_0=1$,
$H_1=X$, $H_{j+1}=XH_j-j(p-j+1)H_{j-1}$. This is $j!$ times
the elementary symmetric function at degree $j$.
For even $k\le p$ the cited tridiagonal root bound gives
$|X|^k\le2^kH_k(X)+(10\sqrt{kp})^k$.
Conditional Jensen and $k!\binom pk\le p^k$ give the packed
mean bound
$$
                 10\sqrt{k/p}+2a_0\exp(CVs/k-cb/\beta).
$$
Averaging over all translates of the packing recovers all origins.
Choose $C_0$ large enough to absorb the positive exponential cost
for every permitted $k$. Sum the four directions and restore the
factor two. This proves (3). Take the smallest admissible even
$k$ for the first bound in (4). For the second take an even
$k$ just below $\gamma_\delta N^3$ for a sufficiently small
fixed $\gamma_\delta>0$ so the right side of (3) is at most
$\delta/2$ and apply Markov's inequality.

A useful version of (4) holds if a fine origin is drawn uniformly
**independently** of the gauge field and the physical source origin.
For any measurable $|G|\le1$ of that field and source origin,
$$
 \left|E_r\left[G\,V^{-1}\sum_{\substack{x\\\rm fine\ sites}}F(W_x)\right]
             - E_r[G]\int F\,dW\right|\le C\beta^{-3/100}.           \tag{5}
$$
This follows from the first bound in (4) separately at each source
origin. It keeps arbitrary kernel indicators and terminal singular
events as $G$. Even for such an event, the error is **additive**.
Under $dW$ the four fundamental Polyakov loops at the common base
are independent Haar since they use disjoint lists of coarse links.
For the conjugacy angle $\theta_0$ of the temporal loop, the resulting
probability of $\Delta(\theta_0)=|\pi-2\theta_0|\ge h$ is
$$
      1-\frac{2}{\pi}\int_{(\pi-h)/2}^{(\pi+h)/2}\sin^2\theta\,d\theta
      =1-\frac{h+\sin h}{\pi}.                                      \tag{6}
$$
For the vacuum, translation invariance already gives the one-origin
claim without $G$. At nonzero strength (5) allows a fresh predictor
origin but does not identify it with a source-pinned one.

## 3. The fundamental and adjoint temporal margins

Use the fundamental Polyakov loop $P_\mu(x)$ in direction $\mu$
based at $x$. The [original average](overlap_averaged_holonomy_comparator_dec17.md)
is $I_\mu=(2V)^{-1}\sum_{x\ \mathrm{sites}}\operatorname{ReTr}P_\mu(x)$.
On the principal inverse branch
$\Delta(\arccos I_0)=2\arcsin |I_0|$. Haar gives zero mean for
the trace. For any fixed $0<h<\pi$, (4) gives
$$
 \Pr_r\{\Delta(\arccos I_0)\ge h\}
 =\Pr_r\{|I_0|\ge\sin(h/2)\}\le C_h e^{-c_h N^3}.                   \tag{7}
$$
In particular on this choice of coordinate the contribution
$E_{\rm bar}[f_{\rm av}\bar m]$ is at most $C_h l e^{-c_hN^3}$.
Here $E_{\rm bar}$ and $\bar m$ are the enlarged law and the
density-weighted translated mark of [#616, (3)–(5)](overlap_mark_origin_average_dec17.md).
The discarded contribution then differs from the full mean by
at most this amount. The local differential of #617 remains valid.
Equation (7) concerns its use on the whole gauge law.

Use instead the adjoint readings
$$
 J_\mu=\frac1{3V}\sum_{\substack{x\\\rm fine\ sites}}
                  \operatorname{Tr}_{\rm ad}P_\mu(x),\qquad
 J_{0i}=\frac1{3V}\sum_{\substack{x\\\rm fine\ sites}}
          \operatorname{Tr}_{\rm ad}\!\left(P_0(x)P_i(x)\right)
       \quad(i=1,2,3).
$$
Both use irreducible nontrivial characters. The product of the two
distinct Haar loops is Haar. The seven averages are therefore covered
by (3)–(4) with zero reference mean. Write $c_\mu=(3J_\mu-1)/2$ and
$c_{0i}=(3J_{0i}-1)/2$ for the corresponding averaged double-angle cosines.
On the event that all seven $|J|$ are at most $1/12$,
$$
 -5/8\le c_\mu,c_{0i}\le-3/8,\qquad
 c_0c_i-c_{0i}\ge 9/64+3/8=33/64.                                  \tag{8}
$$
Choose $\bar\theta_0=\tfrac12\arccos c_0$ and
$\bar\theta_i=\tfrac12\arccos c_i$ on this chart. Indeed for commuting
flat fields the cosines are $\cos(2\theta_\mu)$ and
$\cos(2\theta_0+2\theta_i)$, and $c_0 c_i-c_{0i}$ is
$\sin(2\theta_0)\sin(2\theta_i)$. Fixing the temporal Weyl sign
therefore fixes the relative signs in (8). Central shifts of individual
angles by $\pi$ have identical adjoint holonomies. Constant-link flat
representatives with the same adjoint holonomies differ by a periodic
adjoint gauge transformation, obtained by parallel transport from one
base point. It intertwines the adjoint Dirac operator, all transported
rows and their boundary signs. The temporal margin is
$$
 \Delta(\bar\theta_0)=\arccos(-c_0)\ge\arccos(5/8)>\pi/4 .             \tag{9}
$$

Take $f_{\rm av}$ equal to one on the seven bounds $|J|\le1/24$
and zero if any $|J|\ge1/12$, with values in $[0,1]$ in between.
For instance multiply seven smooth cutoffs with these plateaux.
The chart is gauge and translation invariant. Outside its smooth
neighborhood extend the predictor by the flat value with all angles
$\pi/3$. No extension changes the measured current, density or source.
On a commuting flat in this chart use
$U_{x,\mu}(t)=\exp(it B_\mu(x))H_{\theta,x,\mu}$ as in #617.
The neutral component is $B_\mu^3(x)\sigma_3$. Direct differentiation
at the representative with the chosen branches gives
$$
 \begin{aligned}
 DJ_\mu[B]&=-\frac43\sin(2\theta_\mu)\frac N V
                    \sum_{\substack{x\\\rm fine\ sites}} B_\mu^3(x),\\
 D\bar\theta_\mu[B]&=\frac N V
                    \sum_{\substack{x\\\rm fine\ sites}} B_\mu^3(x).
 \end{aligned}                                                       \tag{10}
$$
Each link occurs $N$ times and the trace with an off-diagonal
generator vanishes. Thus (10) returns the neutral constant variation
in the fine-link angle after division by $N$, kills all nonconstant
Fourier modes and kills infinitesimal gauge variations. With the
actual translated densities included, [#616, (8)–(10)](overlap_mark_origin_average_dec17.md)
gives zero first variation of the mark discrepancy at regular
safe flats of this chart. No global Taylor bound follows from (10).

Fix the existing reduced strength $a=a_h/(256\sqrt l)$ with
$h=\pi/4$ from [the flat margin (3)–(6)](overlap_reduced_mark_flat_margin_dec16.md).
By (9) its comparator mark is at most $1/16$ on the cutoff support.
The true translated mark satisfies $0\le\bar m\le l$ through all
kernel sectors. At $r=a$, the union bound in (4) now gives
$$
 \bar b=E_{\rm bar}[(1-f_{\rm av})\bar m]
        \le l\sum_{\substack{J\\\text{seven averages}}}
                      \Pr_{\rm bar}(|J|>1/24)\le C l e^{-cN^3}.
$$
For $\bar z=\bar m(U)-\bar m(H_{\rm av}(U))$ and any conditioning
containing the predictor and cutoff, let $z_{\rm mean}$ be the
conditional mean. The two remaining terms in (1) are
$$
 \bar v=E_{\rm bar}[f_{\rm av}(\bar z-z_{\rm mean})^2],
 \qquad \bar q=E_{\rm bar}[f_{\rm av} z_{\rm mean}^2].
$$
Conditional orthogonality and Cauchy–Schwarz give (1). This is an
estimate for the actual $d_0$, since each translated origin has the
original integrated mark. The statement on a fixed margin does not
assign the gauge field to a perturbative tube.

## 4. Exclusion of uniformly small flat-field errors

The failure of small-field comparison can itself be measured in the
adjoint representation. Fix two different axes and take the ordered
rectangular loop $W(x)$ of side lengths $L$ and one at $x$, with
$L=\lceil D\beta\rceil$ for sufficiently large fixed $D$. Write
$$
 X=\frac1{3V}\sum_{\substack{x\\\rm fine\ sites}}\operatorname{Tr}_{\rm ad} W(x).
$$
Then for all sufficiently large $N$,
$$
                    \Pr_r\{X>1/2\}\le C e^{-c V/\beta}.             \tag{11}
$$
To see this, select the positive long side only. The opposite
long side and both short sides are exterior factors. Two starting
sites conflict only if the transverse difference is zero or a
signed transverse unit step and the longitudinal segments overlap.
There are at most $7(2L-1)$ excluded differences, including zero.
Thus a greedy packing has $p\ge V/(14L)$ origins. The normalized
adjoint trace is bounded by one and centered in each selected
word at fixed exterior. Use the same proof as (3) with $a_0=1$,
$k$ the largest even integer at most $\gamma p$, and $L$ instead
of $b$. The bound is
$$
                 10\sqrt\gamma+2\exp(CVs/k-cL/\beta).
$$
Choose $\gamma$ so the first term is at most $1/8$.
Since $Vs/k\le C'\eta L/(\gamma\beta)$ eventually, the exponent
is at most $-cL/(2\beta)$ for all sufficiently large $N$.
Choose $D$ to make the second term at most $1/8$ and apply Markov.
This uses (2) directly, with no upper bound $p\le Vs$.

For any flat field $H$ let $d_\mu(H)^2$ be the mean over sites of
$\|\operatorname{Ad}U_{x,\mu}-\operatorname{Ad}H_{x,\mu}\|_{\rm HS}^2/6$.
It can be evaluated after any choice of site frames. For
$W_H(x)=1$ the telescoping difference of the two ordered products,
unitarity, and Cauchy–Schwarz give
$$
 1-X=\frac1{6V}\sum_{\substack{x\\\rm fine\ sites}}
               \|\operatorname{Ad}W(x)-1\|_{\rm HS}^2
       \le (2L+2)^2\max_\mu d_\mu(H)^2 .
$$
Averaging over $x$ at every step is what removes any dependence
on the multiplicity of a link. The same proof works for all
adjoint-flat fields. On the complement of (11), simultaneously
for every choice of $H$ including field-dependent ones,
$$
                  \max_\mu d_\mu(H)\ge\frac1{\sqrt2(2L+2)}.          \tag{12}
$$
Thus the chart (8) has large weight even though uniform closeness
to a flat field on the $1/N$ link scale fails. The remaining
condition $\limsup(\bar v+\bar q)<(15/16)^2$ would give a strict
mean below one, but neither (9) nor (12) controls that interacting
quadratic. The full original normalized hierarchy and the multiscale
vacuum estimate remain open.
