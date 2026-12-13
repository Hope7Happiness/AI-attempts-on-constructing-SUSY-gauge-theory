# A quadratic bound for centered matrices on the thermal overlap measure

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, C14 and C18, adjoint overlap.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles. Input main
**8df77dd2545b8dd2a37a0cc63685adc439a09f75**.

## 1. Signed entries

Keep the [full adjoint measure](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**.
The November [Safe.polar_square, Safe.polar_star, WilsonFrame.overlap and gw](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
**87963f7dd352d0ef4ef29b075298251b2d95ad86**
use the safe Hermitian kernel. Its spectral signs square to
one and are real. On the original admitted support the adjoint
extension has $H^2\ge1/2$. Thus the product of chirality and
the sign is unitary, and we retain $D=(1+\mathrm{chir}\,
\mathrm{polarity}(H))/2$ on all twelve coordinates per site.
Use the positive Berezin exponent, periodic gauge links and
spatial spin, antiperiodic temporal spin and the original
plaquette collar. Let $N=32\cdot3^i$, $V=N^4$,
$\beta/\log N$ in a fixed compact positive interval,
$s=\beta^{-221/220}$ and $\eta=\beta s=\beta^{-1/220}$.

Use any of the three probabilities of
[the translated projection estimate §1](overlap_translated_frames_dec13.md)
**b148ebff2e2eaeef515ed56939e415a8c227c4b7**.
These are the actual mass law for $D_m=D+m(1-D)$ at
$0\le m\le1$, the homogeneous mass coefficient law through
$j_{\rm f}(1/2)$ or the zero-mass terminal top law at
width $N/32$ in its own normalization. The law need not
be translation invariant here.

Take $M$ words under the hypotheses of
[many-line cancellation (1)](many_line_cancellation_dec12.md)
**9d13ac721afe9b4e173afa9430683a304a91c39b**
and [the coefficient extension (7)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**.
Each word $W_j$ has $L\ge C\beta$ distinct selected positive
links, each used once. The selected sets are disjoint.
No two selected links share a plaquette and all other
factors use only the unselected links $\mathcal F$.
Let $G_j(W_j,\mathcal F)$ be real of modulus at most one
and Haar centered in its word. For any subset $S$ of
$q\ge1$ words and any exterior function $f$ of modulus
at most one, these inputs give

$$
 \left|\mathbb E f(\mathcal F)
             \prod_{j\in S}G_j\right|\le\exp(CVs-cqL/\beta).          \tag{1}
$$

Indeed drop the other words from the list of tests and
include their selected links among the untested links.
No gauge integration has been omitted.

For each word take an $\mathcal F$-measurable Hermitian
matrix $A_j$ of size $d\le 24V$ and norm at most one.
The matrices may overlap and need not commute. For a
real variable $y$ let $y_+=\max(y,0)$ and for a
Hermitian matrix let $\lambda_{\max}$ denote its largest
eigenvalue. Put $k_0=\lceil A V\eta/L\rceil$ with fixed
sufficiently large $A$. For $M\le Vs$, $1\le r\le V$
and every deterministic $\theta>0$,

$$
 \boxed{\begin{aligned}
 &\left\|\left(\lambda_{\max}\left(
 \ \pm\sum_{j\ {\rm words}}G_j A_j
             -\frac{\pi\theta}{4}\sum_{j\ {\rm words}} A_j^2
                    \right)\right)_+\right\|_{L^r}\\
 &\hspace{25mm}\le
   \frac{C(k_0+\log(2d)+r)}{\theta}+M e^{-Vs/r}.
 \end{aligned}}                                                       \tag{2}
$$

Here $\|\cdot\|_{L^r}$ is the probability moment norm
under the indicated law. Either sign works.
This form keeps the variance matrix **inside** the
order inequality. For example it can be averaged over
origins before taking its norm.

## 2. The law on the signs

Introduce signs $\xi_j$ independent conditional on all
links, with conditional mean $G_j$. Relative to independent
fair signs $\epsilon_j$, their density at fixed exterior is

$$
 w(\epsilon)=\mathbb E\left[
       \prod_{j\ {\rm words}}(1+\epsilon_j G_j)
                                  \,\middle|\,\mathcal F\right].
$$

A Walsh monomial is $\prod_{j\in S}\epsilon_j$. These
monomials form an orthonormal basis in fair probability
by independence. For the coefficient of each nonempty
monomial, (1) with $f$ the sign of its conditional
coefficient bounds its mean absolute value by the
right side of (1). Split $w=u+v$ below degree $k_0$
and at or above $k_0$, respectively. Thus

$$
        \mathbb E\|v\|_\infty\le
        2^M e^{CVs-ck_0L/\beta}\le e^{-Vs}.                         \tag{3}
$$

The supremum is over signs. If $k_0>M$ the high part is
empty. Bounds on the low part need no count of subsets.

In the next calculation norms use only fair signs.
For any real polynomial $u$ of degree at most $k$ on
the sign cube,

$$
          \|u\|_4\le 3^{k/2}\|u\|_2,\qquad
          \|u\|_2\le 3^k\|u\|_1 .                                   \tag{4}
$$

To see the first assertion write $u=a+\epsilon_M b$
with degrees at most $k,k-1$ respectively and induct
on the number of signs. The constant case is immediate.
Writing $x=\|a\|_2^2$, $y=\|b\|_2^2$, the fourth moment
is at most

$$
 \|a\|_4^4+6\|a\|_4^2\|b\|_4^2+\|b\|_4^4
            \le 3^{2k}(x^2+2xy+y^2/9)\le 3^{2k}(x+y)^2 .
$$

The second assertion follows by
$\|u\|_2\le\|u\|_1^{1/3}\|u\|_4^{2/3}$.
Since $w\ge0$ has mean one, $\|u\|_1\le1+\|v\|_\infty$.
For any exterior-dependent sign event whose fair
probability is at most $p$ at every exterior, use
Cauchy–Schwarz on $u$ and integrate (3). Its probability
in the auxiliary sign law is at most

$$
                    2\cdot3^{k_0}\sqrt p+e^{-Vs}.                   \tag{5}
$$

## 3. The matrix exponential

Fix the exterior. We give the trace bound directly.
For Hermitian $H,B$ the second derivative of
$\operatorname{Tr}e^{H+tB}$ at zero is

$$
 \int_0^1\operatorname{Tr}
    (B e^{(1-v)H}B e^{vH})\,dv
       \ \le\ \operatorname{Tr}(B^2 e^H).
$$

Differentiate the exponential series and use cyclicity.
The integral form follows since integrating
$(1-v)^i v^j/(i!j!)$ gives $1/(i+j+1)!$.
In an eigenbasis of $H$, each squared matrix entry of
$B$ is multiplied by the integral of the exponential
of the convex combination of its two eigenvalues.
This is nonnegative and at most the mean of their
exponentials. Symmetry of the squared entries gives
the bound and also proves trace convexity.

For independent real standard Gaussians $g_j$ and fixed
Hermitian $B_j$ put

$$
 H_t=\sqrt t\sum_{j\ {\rm words}}g_j B_j
                       -\frac t2\sum_{j\ {\rm words}} B_j^2 .
$$

For $0<t\le1$, differentiate $\mathbb E\operatorname{Tr}e^{H_t}$.
Gaussian integration by parts in the linear term gives
one half the expected sum of second directional derivatives
at $H_t$ in directions $B_j$. This is at most
$\frac12\mathbb E\operatorname{Tr}((\sum_{j\ {\rm words}}B_j^2)e^{H_t})$,
which cancels the derivative of the compensator.
All derivatives on compact subintervals are dominated by
a polynomial times the exponential of a linear bound in
the absolute Gaussian variables. Continuity at zero gives
$\mathbb E\operatorname{Tr}e^{H_1}\le d$. Conditional on
their signs, the Gaussian means are the signs times
$\sqrt{2/\pi}$. Apply convexity with
$B_j=\pm\theta\sqrt{\pi/2}\,A_j$. For fair signs,

$$
 \mathbb E_{\rm fair}\operatorname{Tr}\exp\left(
   \pm\theta\sum_{j\ {\rm words}}\epsilon_j A_j
              -\frac{\pi\theta^2}4\sum_{j\ {\rm words}}A_j^2
                               \right)\le d .                        \tag{6}
$$

For the positive part of the largest eigenvalue in
(2) with signs replacing $G_j$, the fair tail above
$z\ge0$ is therefore at most $d e^{-\theta z}$.
By (5) its auxiliary tail is bounded by

$$
 \min(1,2\cdot3^{k_0}\sqrt d\, e^{-\theta z/2})
                          +e^{-Vs}\mathbf1_{\{z<M\}} .
$$

The positive part cannot exceed $M$. The first tail
is that of a nonnegative shift of an exponential of
mean $2/\theta$. Its $L^r$ norm is at most
$C(k_0+\log(2d)+r)/\theta$, by rounding $r$ up and
using $l!\le l^l$ for the integer moment $l$.
Integrating the second term costs at most $M e^{-Vs/r}$
in that norm. Finally the positive part of the largest
eigenvalue is convex, by testing all unit columns and
zero. Conditional Jensen over auxiliary signs proves
(2) in the original law. In particular no inverse
of the physical Dirac matrix entered this estimate.

[Exact diagnostics](check_overlap_sign_variance_dec13.py)
test the conditional sign change, the degree splitting,
trace derivatives and the matrix-order step.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
