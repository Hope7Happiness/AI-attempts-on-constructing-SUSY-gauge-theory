# Equilibrium limits of the massless thermal and complete terminal laws

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **859831affc8a35d4a4a461713a7fb379eba04ca4**.

Use the [pressure comparison (1)–(5)](overlap_cut_vacuum_dec19.md)
at **335b62276d839f30bc899daa92eb52e68241ac44**.
Here $\beta\ge0$ is fixed, $N=32\cdot3^i$, $V=N^4$. We first
identify a variational formula for the *original* pressure.
We then use it for the full terminal law with all the
vacuum-null fields retained. The limit here is an increase
in the number of sites at fixed bare parameters.

## 1. The three infinite-volume terms

Use the compact product of SU(2) link groups on the infinite
lattice restricted to the closed condition
$\|1-U_f\|\le1/120$ on every face $f$. Let $\nu$ be any
translation-invariant probability on this space. On a cube
of $L^4$ sites write $D_L(\nu)$ for the relative entropy of
its **internal link** marginal with respect to independent
probability Haar on those links. Here relative entropy
$D(\eta\Vert\lambda)$ is $\int q\log q\,d\lambda$ for
$q=d\eta/d\lambda$, and $+\infty$ without absolute continuity.
For the specific entropy with the opposite sign we have
$$
 h(\nu)=-\lim_{L\to\infty}L^{-4}D_L(\nu)
                =\inf_{L\ge4}(-L^{-4}D_L(\nu)).                    \tag{1}
$$
Indeed the relative entropy on disjoint link sets is
superadditive against product Haar, and dropping links
can only decrease it. Both follow by restricting the tests
in
$$
  D(\eta\Vert\lambda)=
     \sup_{\varphi\ \mathrm{continuous,\ real}}
       \left(\int\varphi\,d\eta-\log\int e^\varphi\,d\lambda\right)
$$
to sums on the disjoint sets. The formula follows from the
nonnegative entropy relative to the density $e^\varphi$
divided by its integral. For the reverse inequality truncate
$\log q$ between $-M,M$ and take $M$ to infinity, using
$e^{\max(-M,\min(M,\log q))}\le1+q$. A singular part is
tested by $M$ on a Haar-null set of positive mass and zero
elsewhere. At each finite truncation approximate the bounded
test in $L^1(\eta+\lambda)$ by equally bounded continuous
functions by regularity. Now tile a large cube of side $R$
by $\lfloor R/L\rfloor^4$ disjoint internal cubes. This
gives $D_R\ge\lfloor R/L\rfloor^4 D_L$ and proves (1).
The displayed supremum also proves lower semicontinuity
of each entropy and hence upper semicontinuity of $h$.

For the gauge contribution put
$$
  g_\beta(\nu)=\int
    \sum_{\substack{f\ \mathrm{positive\ coordinate\ faces}\\
                         \mathrm{based\ at\ the\ origin}}}
          \log W_\beta(U_f)\,d\nu .
$$
The six terms use the [original smooth weight](gauge_weight.md)
and $\log0=-\infty$. Truncation from below by $-M$ gives
continuous bounded integrands decreasing to this one,
so $g_\beta$ is upper semicontinuous and at most $6\beta$.
On the infinite lattice let $\operatorname{tr}_0$ trace the
twelve diagonal components at the origin. For $0<m\le1$ take
$$
 f_m(\nu)=\tfrac14\int\operatorname{tr}_0
                       \log(D_m^\dagger D_m)\,d\nu,\qquad
 f_0(\nu)=\inf_{0<m\le1} f_m(\nu).
$$
The massive functions are continuous by the uniform
finite-polynomial approximation in
[the cube calculation](overlap_cut_pressure_dec19.md).
They are nonpositive and decrease to $f_0$ as $m$ decreases
to zero by the circle identity. Thus $f_0$ is upper
semicontinuous, allowing value $-\infty$.

## 2. Variational identity

For $0\le m\le1$,
$$
 \boxed{\displaystyle
 P(m,\beta)=\max_{\nu\ \mathrm{translation\ invariant}}
          \{h(\nu)+g_\beta(\nu)+f_m(\nu)\}.}                         \tag{2}
$$
First at $m>0$ use the internal integral $Q_L$ of the
cube calculation. If the right hand side at a given $\nu$
is finite, the finite entropy inequality gives
$$
  \log Q_L\ge -D_L(\nu)
       + L^2(L-1)^2 g_\beta(\nu)
       + L^4 f_m(\nu)-C L^3(1+\log(1/m))^2 .
$$
In fact the expected internal gauge logarithm counts
$L^2(L-1)^2$ faces of each orientation, and the mirror
extension used for $F_m$ differs from the sampled infinite
field by at most the cube comparison (1) on this trace.
The entropy inequality follows also by taking entropy
relative to the normalized internal density. Divide by
$L^4$ and pass to the limit. At $m=0$ take the decreasing
infimum for each fixed $\nu$.

For the other inequality write $w_N$ for the full product
of gauge weights on the torus. For a probability $\eta_N$
on its links with Haar density, let $\nu_N$ be its periodic
lift averaged over the $V$ translations. We use only laws
supported on the admitted fields. For any subsequence
$\nu_N\to\nu$ weakly, if $D_N^{\rm tor}$ denotes entropy
on **all** torus links against product Haar, then
$$
 \begin{aligned}
  \limsup_N -V^{-1}D_N^{\rm tor}(\eta_N)&\le h(\nu),\\
   V^{-1}\mathbb E_{\eta_N}\log w_N&=g_\beta(\nu_N),\\
   |V^{-1}\mathbb E_{\eta_N}\log p_\delta-f_\delta(\nu_N)|
       &\le C(1+\log(1/\delta))^2/N
                                      \qquad (0<\delta\le1).
 \end{aligned}                                                       \tag{3}
$$
For the first line average $\eta_N$ by torus translations
before taking its entropy. Convexity decreases entropy, and
the disjoint $L$-cube inequality bounds the new entropy
below by $\lfloor N/L\rfloor^4 D_L(\nu_N)$. Take the limit
for each $L$ and then use (1). The last line applies cube
(1) with the seam external to the cut-open torus, comparing
with the periodic infinite gauge extension and tracing
over the full fundamental cell. Seam location does not
affect the determinant. No infinite determinant is used.

Choose $\eta_N$ with normalized density $w_N p_m/Z_m$.
On its support the finite entropy identity is
$$
 P_N(m,\beta)=V^{-1}
   \left[-D_N^{\rm tor}(\eta_N)+
                  \mathbb E_{\eta_N}(\log w_N+\log p_m)\right].
$$
All three quantities are finite since the factors are
bounded above at fixed $N$ and $x|\log x|$ is bounded
near zero. For $m=0$ increase $\log p_0$ to $\log p_\delta$
with arbitrary fixed $\delta>0$, and for $m>0$ set
$\delta=m$. By compactness take any weak limit of the
averaged lifts. Apply (3), upper semicontinuity and
pressure convergence, and finally let $\delta$ decrease
to zero in the massless case. This proves (2) including
attainment and shows every such limit is a maximizer.

## 3. The complete physical top law

Let $\eta_N$ now have density $w_N T_b/\int T_b\,d\mu_\beta$,
with the original fixed terminal resolution, rank $r$, any
origin, and transported trees of
[the terminal criterion](terminal_normalization_equivalence.md).
For every fixed $\delta>0$ up to one,
$$
  0\le T_b\le C_r p^{[r]}
                \le C_r \delta^{-r/2}p_\delta .                     \tag{4}
$$
The first upper bound is [the complete contact expansion
of §4](overlap_cut_integral_dec19.md). For the second
one use $\sigma_i(D_\delta)\ge\max(\delta,\sigma_i(D))$
on the first $r$ and remaining slots respectively.
The same upper bound holds for the supremum of absolute
unit-row readings. Their normalizing logs divided by $V$
converge to $P(0,\beta)$ by vacuum (4)–(5).
Consequently the entropy proof using (3) still applies,
with an additional
$(\log C_r+(r/2)\log(1/\delta))/V$ tending to zero.
This also applies after conditioning any of the three
massless laws on events of probability $\exp[-o(V)]$,
since only the logarithm of that probability is added
to the finite log normalization on the left. Thus all
weak limits of the averaged lifts in these cases are
in the *same* maximizing set of (2) at zero. There is
no assumed uniqueness.

In fact for a single gauge sample let its empirical law
be the uniform measure on translations of its infinite
periodic extension. For every closed set $\mathcal F$
of invariant laws, all three massless probabilities obey
$$
 \limsup_N V^{-1}\log\Pr\{\text{empirical law}\in\mathcal F\}
 \le \max_{\nu\in\mathcal F}
       \big[h(\nu)+g_\beta(\nu)+f_0(\nu)\big]-P(0,\beta),             \tag{5}
$$
with the empty maximum $-\infty$. To verify it use a
metric for weak convergence given by a sum of $2^{-j}$
times absolute differences on a countable dense sequence
in the unit ball of continuous real functions, $j\ge1$.
Such balls are convex. Cover the compact set $\mathcal F$
by finitely many balls of radius $1/k$ centered there.
On a subsequence attaining a finite left side choose a
diagonal sequence of increasing sizes such that the logs
of the covering numbers divided by $V$ tend to zero as
$k\to\infty$. Intersect the event with its most probable
covering ball at each size and condition. The normalized
log probability has the same limit. The averaged lift
is the mean empirical law in the ball, so every accumulation
point belongs to $\mathcal F$. Use (3)–(4) on the conditioned
densities, retaining the normalized log probability on the
left. This proves (5). In particular any closed set
disjoint from the maximizing set has strictly negative
upper rate.

## 4. Spectral tail at every massless maximizer

For such a maximizer let $\mu$ be the expected local spectral
measure of $|D|$ at the origin, traced over all twelve
components. Thus $\mu([0,1])=12$. By (2), all terms at
this maximizer are finite and
$$
 f_0(\nu)=\tfrac12\int\log x\,d\mu(x)>-\infty .
$$
This follows by monotone convergence, so $\mu(\{0\})=0$.
At each site the zero projection has zero expected local
trace. Positivity and the countable site basis imply the
infinite operator has trivial kernel almost surely under
$\nu$. This gives no positive spectral gap.
Using (2) at $m=e^{-t}$ with the same law gives
$$
 \begin{aligned}
 \tfrac14\int\log\left(1+e^{-2t}(x^{-2}-1)\right)\,d\mu(x)
       &= f_{e^{-t}}(\nu)-f_0(\nu)\\
       &\le P(e^{-t},\beta)-P(0,\beta)\\
       &\le C (1+\log t)^{2+a}t^{-a}
 \end{aligned}
$$
by vacuum (3), with $a=(\sqrt5-1)/2$. For $0<x\le e^{-2t}$
the logarithm is at least $2\log(1/x)-2t\ge\log(1/x)$.
Hence for all sufficiently large $t$,
$$
 \boxed{\displaystyle
  2t\,\mu([0,e^{-2t}])\le
  \int_{[0,e^{-2t}]}\log(1/x)\,d\mu(x)
          \le C(1+\log t)^{2+a}t^{-a}.}                              \tag{6}
$$
The estimate is uniform over maximizers and for
$0\le\beta\le B'\log t$ with fixed $B'$. The local law
result takes fixed bare parameters before the spectral
limit. It does not control the finite terminal least
singular value or discard any saturated source sector.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
