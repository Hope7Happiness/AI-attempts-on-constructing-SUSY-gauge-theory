# Physical mass increments with both conditional means retained

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, derivation
and diagnostics. 12 December 2026, Los Angeles.
Input main **8df77dd2545b8dd2a37a0cc63685adc439a09f75**.
The [fixed-law Taylor estimates and physical variance identity](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7665993182)
and [joint tests](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7666005874)
were proposed by Li Botao and ChatGPT GPT-6.2.
We prove a fieldwise normalization inequality, extend the
estimates to all positive mass increments on each terminal
fiber and bound the change in both conditional means.

## 1. An inequality before any integration

Keep the full untwisted thermal half overlap, positive
exponent and collar of [the original measure](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**.
Use $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ in a
compact positive interval. Unless stated otherwise all
estimates are for sufficiently large $N$. For $0\le x=m^2\le1$
write the [physical polynomial](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27**
using the squared singular values $v_i$ of $D$ once per quartet,

$$
  \operatorname{Pf}(C[D+m(1-D)])
   =\prod_{i\ {\rm quartets}}\left(v_i+x(1-v_i)\right)
   =\sum_{\substack{0\le j\le3V\\{\rm mark\ counts}}}
                         x^j p_{2j}.
$$

All coefficients are nonnegative with sum one.
On **every** admitted field, including exact kernels,

$$
 \boxed{\displaystyle
 (j+1)p_{2j+2}\ge (3V/98-j)p_{2j},\qquad 0\le j<3V.}                 \tag{1}
$$

To see the constant, use [the Wilson polar decomposition](two_sided_low_mode_count.md)
**d99972aa42c991a3c4990bc64b7ed5df99848bba**,
$H_0=V_{\rm pol} S$, $S=(H_0^\dagger H_0)^{1/2}$,
$\|S\|\le7$, $2D=1+V_{\rm pol}$. In the November Wilson
stencil the forward and backward spin factors in one
direction are complementary projections $(1\mp\gamma_\mu)/2$.
Their difference in $H_0-H_0^\dagger$ is a signed
$\gamma_\mu$. Its product with the adjoint transport and
possible seam sign is unitary. All eight neighboring
columns at each site are distinct. Consequently in
Hilbert–Schmidt norm

$$
 \begin{aligned}
 96V&=\|H_0-H_0^\dagger\|_{\rm HS}^2
     \le4\|(V_{\rm pol}-1)S\|_{\rm HS}^2\\
 &\le 16\cdot49\|1-D\|_{\rm HS}^2
     =64\cdot49\sum_{i\ {\rm quartets}}(1-v_i).
 \end{aligned}
$$

The last identity uses $(1-D)^\dagger(1-D)=1-D^\dagger D$.
For each term of $p_{2j}$, replace one remaining $v_i$
by $1-v_i$. The new term is at least the old one times
$1-v_i$. Summing over all such choices counts each
new term $j+1$ times, proving (1) without division.
In particular for $0\le j\le3V/196$,

$$
              p_{2j}\ge\frac{(3V/196)^j}{j!}p_0\ge p_0 .
$$

For $x>0$ let $p_+(x)$ be the sum of all **nonconstant**
terms with their actual powers $x^j$. Then
$(3V/98)x p_0\le p_+(x)\le x$. This lower bound never
supplies an upper susceptibility estimate.

## 2. Which conditional probabilities are controlled

Take the actual gauge measure either unrestricted or at
any prescribed straight terminal products $W$. In this
note integrals and masses always refer to the chosen
measure. Use $P_{2j}=\int p_{2j}$, $Z_0=P_0$,
$Z_+(x)=\int p_+(x)$ and $Z_m=Z_0+Z_+(x)$.
Thus the notation $Z_0$ here also covers $Z_0(W)$
when $W$ is prescribed.

We use each of the following laws with its own integral.

* The densities $p_{2j}$ for every $0\le j\le3V/196$.
* The densities $p_+(x)$ and $p_0+p_+(x)$, $0<x\le1$,
  including all higher powers.
* Every density in [the prescribed pressure estimate (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/ce1fc6223e7c006cee78a02c1a00d589ce9fa766/n1/research/overlap_adjoint_20261205/overlap_prescribed_pressure_dec13.md)
  **005ec3d17102bb872084e78e511a3a28a1c0748e**.
  This includes the complete top at zero mass by summing
  its sectors.

For $E$ the sum of original fundamental half-trace
deficits all these probabilities obey

$$
           \mathbb E e^{\beta E/16}\le e^{C_r V},\qquad
           \mathbb E E\le C_r V/\beta,                               \tag{2}
$$

with $r=12\cdot32^4$. The third case follows at $h=0$
of the cited result. For the first two cases the ratio
of each density to its integral is bounded by $1/Z_0$
by (1) and the upper bounds $1,x,1$ respectively.
The pure fiber gauge integral with $e^{\beta E/16}$
is at most $Z_{\rm g}\exp(C_r V)$ with $Z_{\rm g}$
the unrestricted pure integral. Use the ball comparison of
§2 of the prescribed pressure proof directly with just $e^{\beta E/16}$, followed by
(4) of [the pure tail estimate](../joint65_20261211/overlap_physical_tails_dec12.md)
**92039632f5cde84b7544a7acff655c59e5091c05** at $h=0$.
The discarded faces cost at most $e^{-V^2/2}$ in pure units.
The prescribed and unrestricted vacuum integrals are both
at least $Z_{\rm g}e^{-C_r V}$ by the pressure result
and its free count. This proves (2) by Jensen.

## 3. A fixed-law analytic bound on the entire first lift

Use the shared coordinates $y$ consisting of **both**
the first coarse links and the original fine tree frames
of [the whole-coarse comparison §§2–4](../joint65_20261211/whole_coarse_haar_covariance_20261212.md)
**811434d856895a272c14a55992e59a220797a380**.
The prescribed terminal products are functions of $y$.
Under each law draw two full hard fields independently
given $y$, denoted by $U,U'$. Both $Q_3$ and $Q_b$ agree
at these endpoints. In fact the later tree transports
depend only on the first coarse links. At each $y$ the
same comparison words give the deterministic inequality

$$
 \sum_{e\ {\rm positive\ links}}\|U_e-U'_e\|^2
                         \le768(E(U)+E(U')).                         \tag{3}
$$

Use the word bound $384E$ at each end, the identical
tree and solved links, and invariance of chords under
the common frame rotations. We need (3) also when the
two conditional laws differ.

For fixed terminal rows $F_i,F_j$ of norm at most one use
the original first-lift observable

$$
 G_z=(D+z(1-D)+Q_3^TQ_3)^{-1},\qquad
 f_z=b^{-1} F_i Q_b G_z C^{-1}Q_b^T F_j^T .
$$

This is the coefficient (10) in
[the full lift (8)–(18)](../joint65_20261211/massless_top_law_fluctuations_20261212.md)
**1bcc5c2781bef940b84dc2e334cb4394e24fcae1**
continued in the probe $z$. The law in this step
is held fixed. In particular the retained variables,
the scalar, all cross terms and the final Berezin
integration in (9) there are not replaced by this reading.

For $|z|\le R=1/1248$, $\|G_z\|\le312$. After
the exponential distance conjugation of that proof with
$\alpha=2^{-20}$ its norm is at most 624.
Indeed the zero-probe bounds are 156 and 312,
$\|1-D\|\le1$ and the conjugated norm of $1-D$
is at most $1+32\alpha<2$. The Neumann series converges
in a neighborhood of the closed disk in each case.
Write $f_k=[z^k] f_z$ for the Taylor coefficients,
using $f_0$ also for the value at zero. For every
$k\ge0$ one has at every shared pair

$$
 \boxed{\displaystyle
 |f_k(U)-f_k(U')|^2
 \le R^{-2k} 2048\,312^4 (1+2^{20})^4 b^{-6}
           \sum_{e\ {\rm positive\ links}}\|U_e-U'_e\|^2 .}         \tag{4}
$$

To check (4), use
$G_z-G'_z=-(1-z)G_z(D-D')G'_z$.
The vector $C^{-1} Q_b^T F_j^T$ has site norm at most
$b^{-2}$. Equations (11)–(15) of the full lift give
the bound $1024\cdot312^2 b^{-4}(1+2^{20})^4/(1/2+t^2)$
times the edge sum for the squared right-vector difference
with the Wilson resolvent at height $t$. The left inverse
costs 312 and the left Wilson resolvent costs
$(1/2+t^2)^{-1/2}$. Sum the two sign terms with factor
$1/(2\pi)$, integrate $(1/2+t^2)^{-1}$ on $[0,\infty)$
and square, giving $1/2$. The factor $|1-z|^2\le4$
and the original squared mean dilation $b^{-2}$ give
the displayed constant and power of $b$. This bound
holds pointwise throughout the disk before the factor
$R^{-2k}$. Cauchy's coefficient formula gives (4).

Consequently the integrated conditional variance of $f_k$
is at most $C_r R^{-2k}/(\beta b^2)$ by (2)–(4) and
$V/b^4=32^4$. For two independent copies at fixed $y$
the variance equals half the mean squared difference.
All these bounds keep the squared row norms as additional
factors for arbitrary fixed rows.

## 4. A uniform bound on the physical increment

For a scalar function $f$ define $V(x;f)$ as the
integrated conditional variance times $Z_m$. Its first
argument is the squared physical mass, distinct from
the fine volume $V=N^4$. In each fiber of $y$ let
$z_0,z_+$ be the conditional **unnormalized** masses for
$p_0,p_+(x)$ against the same Haar reference, and
$h_0,h_+$ their respective means of $f$. Use zero at
a zero mass. Let $v_0,v_+$ be their unnormalized
variances. Integrals over $y$ use the common reference
marginal, including the prescribed products when applicable.
The exact increment is

$$
 V(x;f)-V(0;f)=
     \int v_+\,dy+
     \int\frac{z_0 z_+}{z_0+z_+}|h_0-h_+|^2\,dy .                    \tag{5}
$$

A zero denominator contributes zero. This follows by
expanding the square about the mixture mean. In particular
the first term includes every new fiber of positive
$z_+$ and zero $z_0$.

With $\log^+ t=\max(0,\log t)$, for every $0<x\le1$,

$$
 \boxed{\begin{aligned}
 0\le\frac{V(x;f_k)-V(0;f_k)}{Z_+(x)}
 &\le \frac{C_r R^{-2k}}{\beta b^2}
          \left(1+\frac{\log^+(Z_0/Z_+(x))}{V}\right)\\
 &\le \frac{C_r R^{-2k}}{\beta b^2}
          \left(1+\frac{\log^+(98/(3Vx))}{V}\right).
 \end{aligned}}                                                       \tag{6}
$$

There is also the deterministic upper bound
$C R^{-2k}/b^2$ by the uniform disk bound.
The first term of (5) is controlled by §3.
For the second let $e_0(y),e_+(y)$ be the conditional
mean energies. Whenever both masses are positive,
Jensen for one draw from each conditional law and
(3)–(4) give

$$
 |h_0-h_+|^2\le C R^{-2k} b^{-6}(e_0(y)+e_+(y)).
$$

The common weight $w=z_0 z_+/(z_0+z_+)$ is bounded by
$z_+$, which pays the $e_+$ integral by (2). For the
other mean use both $w\le z_0$ and $\int w\le Z_+(x)$.
Conditional Jensen and (2) give for $t\ge0$

$$
   \int_{e_0\ge t}w\,dy
        \le \min\{Z_+(x), Z_0\exp(C_r V-\beta t/16)\}.
$$

Integrate first to $(16/\beta)(C_r V+\log^+(Z_0/Z_+(x)))$
and then the decaying tail to infinity. This proves (6).
Thus the change due to the different means costs the
same order as the within-fiber variances whenever
$x\ge e^{-A V}$ for fixed $A>0$. For the normalized
variance the exact subtraction is

$$
 \frac{V(x;f)}{Z_m}-\frac{V(0;f)}{Z_0}
 =\frac{Z_+(x)}{Z_m}\left(
    \frac{V(x;f)-V(0;f)}{Z_+(x)}-\frac{V(0;f)}{Z_0}\right).          \tag{7}
$$

Hence its modulus for $f_k$ has the right side of (6)
times $Z_+(x)/Z_m$, up to an enlarged constant.

## 5. The derivative at zero

For the coefficient density $p_2$ use subscripts $1$ on
its mass $z_1$, conditional mean $h_1$ and unnormalized
variance $v_1$. At fixed cutoff the right derivative is

$$
 V'(0+;f)=
       \int v_1\,dy+
       \int_{\{z_0z_1>0\}}z_1 |h_0-h_1|^2\,dy .                      \tag{8}
$$

Indeed $p_+(x)/x$ tends to $p_2$. At $z_1=0$ both
terms divided by $x$ in (5) tend to zero. At $z_0=0$
the mixed term is zero for all $x$. The difference quotient
is nonnegative and bounded by
$4\|f\|_\infty^2 z_+/x$ by testing the vacuum mean, or
zero on missing fibers, in the variance minimum.
Since $p_+(x)/x\le1$ this is integrable at fixed cutoff.

For real $m$ the coefficient of $m^2$ in the expansion
through second order of the **normalized** integrated
conditional variance of $f_m$ at zero is

$$
 \operatorname{Var}_{0,\rm cond}(f_1)
 +2\operatorname{Re}\operatorname{Cov}_{0,\rm cond}(f_0,f_2)
 +\frac{V'(0+;f_0)}{Z_0}
 -\frac{P_2}{Z_0}\operatorname{Var}_{0,\rm cond}(f_0).
$$

The covariance here integrates the conditional complex
covariance in normalized vacuum units. Expand the probe
on the closed disk, and use (8) also for cross terms
by polarization. The linear coefficient is
$2\operatorname{Re}\operatorname{Cov}_{0,\rm cond}(f_0,f_1)$.
No higher differentiability of the conditional means is
needed for this expansion.

At zero the factor $w/x$ need no longer be bounded by
$z_0$ uniformly. Equation (6) does not imply the same
improved order for the second term of (8) at the first
coarse resolution. Neither an upper bound on $P_2/Z_0$
at the required scale nor a normalization of the complete
restored physical terminal source follows here.

[Finite tests](check_overlap_conditional_increments_dec13.py)
cover the stencil, mark inequality, mixture identities
including null fibers, and the disk and tail constants.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
