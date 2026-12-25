# Cancellation of the scale logarithms in the integrated ket norm

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap C14.2, C18 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Use [common §§1–3](overlap_volume_common_dec25.md)
through **a6f8cf6552486397428511e998596a365d5f02fc**
and [November §7.1, §7.3.1, (7.4), (11.3)](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).
We integrate the norm left over after all the substitutions
to level $j$, relative to probability Haar and the reference
tag law there. The constant below is independent of the
cutoff $N$, the observing level $j<N$, the selected side
$d$ and the real spin character. In contrast to the
supremum estimate there is **no $x_j$ or $\log x_j$**
multiplying the volume.

Use the original density $\mathcal H_j$ of
[division §1](overlap_gram_division_dec25.md) and
the four comparison densities of common (1). On the
same sequences after the stated onsets we have
$$
 \boxed{\displaystyle
 \max\left\{\frac{\int\|\mathcal H_j\|}{\mathcal Z},
       \max_{0\le r\le3}
       \frac{\int\|\widetilde{\mathcal H}_{r,j}\|}{\widetilde Z_0}
       \right\}
                 \le \exp(C_{L,h} V_j+w_0 V_0) .}                  \tag{1}
$$
Here $n_j=n_0 d L^j$, $V_j=n_j^4$ and
$x_j=x+j\ell$. The fixed $n_0$ is chosen in
[first boxes §1](overlap_division_small_dec24.md).
The $V_0$ term is kept separate. At a fixed additional
period one may use its own $w_0$.

## 1. Keep three plaquettes per spatial link triple

Let $t=\tau(x_j)=x_j^{-1/2}S_{x_j}$ with
$S_y=\exp((\log\log y)^2)$.
For a plaquette product $U_p$ write
$r_p=(2-\operatorname{Tr}U_p)^{1/2}$ for its
fundamental chord, and set
$$
                   f_t(r)=\min(r^2,tr).
$$
At this level take out the **own** scalar $u_j$ of
the chosen density, writing tildes on both for a
comparison. The argument on the actual branches gives
$$
 \left\|e^{-u_j}\mathcal H_j\right\|
   \le \exp\left\{C_{L,h}V_j-c x_j
                \sum_{\substack{p\\\mathrm{plaquettes}}}
                                      f_t(r_p)\right\}.             \tag{2}
$$
In fact the direct term in (7.4) has coefficients
$c_d/2$ on $r_p^2$ below the cut and $b_f$ on $t r_p$
above it. Both have fixed positive lower bounds at
the chosen smoothing index. The channel averages
are over permutations and changes of orientation,
which preserve the chord sum. The retained row
squares are nonnegative with either result of the
selector. Use the real band $\beta_j\ge x_j/2$.
Each active cubic or quartic path has all of its
curvature arguments bounded by $t$, by the strict
good indicators, even when the support winds.
By §7.3.1, Theorems 8.1 and 9.1 and
[reset (3)](overlap_occupied_reset_dec24.md),
blob **24c9d1a2838b102f244d857bf10b0a29ab61f043**,
their summed absolute contribution per site is
at most $C_L x_j(t^3+t^4)$, uniformly bounded.
The unscaled loop term costs at most $C_L\Upsilon t^2$
with $\Upsilon$ bounded by every fixed positive power
of $x_j$ after delay.

The stationary scalar and the sum of absolute
matrix entries of the graph cost at most $C_L V_j$
on the repaired arguments, as in first boxes §1.
The wedge has norm one before the graph. Bound
the exterior exponent and the disjoint family by
the exponentials of the regular and packing sums,
including the signed mass on comparison histories.
These sums cost at most $C_{L,h}V_j$ by common (2),
[step (1)–(3)](overlap_gram_step_dec25.md)
and reset (1). Predicates only restrict those
bounds. In particular at a flag we have kept
the linear **positive** direct price in (2).
We have not required a quadratic estimate there.
This proves (2) in both cases.

For a single Haar variable $U$ on $SU(2)$, the angle
$\theta\in[0,\pi]$ has density $2\sin^2\theta/\pi$
and $r=2\sin(\theta/2)$. Thus with $v=\sqrt{x_j}\,r$
$$
 \begin{aligned}
 \int e^{-c x_j f_t(r)}\,dU
  &=\frac{2}{\pi}\int_0^2
            r^2(1-r^2/4)^{1/2} e^{-c x_j f_t(r)}\,dr\\
  &\le \frac{2 x_j^{-3/2}}{\pi}
       \int_0^\infty v^2 e^{-c\min(v^2,v)}\,dv
   \le C x_j^{-3/2}.
 \end{aligned}
$$
Here $\sqrt{x_j}\,t\ge1$. Keep only the three
space-time planes, omitting the last time step in
each. Condition the product Haar law on the temporal
links. The remaining prices form chains along time
of spatial links of one fixed orientation and origin.
Each plaquette reads two consecutive links of this
chain and two fixed group factors. Integration from
the last end of a chain gives the single Haar integral
regardless of the preceding link, by translation
and inversion invariance. The first spatial link in
each chain has probability integral one. The chains
use disjoint spatial links. The bound has removed
the remaining tag dependence before this integration.
There are exactly $3n_j^3(n_j-1)$ paid plaquettes, so
$$
     \int\left\|e^{-u_j}\mathcal H_j\right\|
      \le\exp\left\{C_{L,h}V_j-
             \tfrac92(V_j-n_j^3)\log x_j\right\}.                   \tag{3}
$$

## 2. Match the power from the retained scalar

Apply reset (7) at $l+1\to l$. The single bond
noise integral has logarithm $-\tfrac32\log\beta_{l+1}$
up to a bounded term. The $4V_l$ output link
normalizers therefore contribute **positively**.
The number of non-tree links is $(3L^4+1)V_l$.
The flat precision and its inverse have uniform
bounds at fixed $L$. The Gram logarithm, its wave
change and the short constants cost $C_{L,h}V_l$
by reset §4 and common §§2–3. Since
$|\log(\beta_{l+1}/x_{l+1})|\le\log2$, we obtain
$$
 \begin{aligned}
 (3L^4+1)V_l-4V_l&=3(V_{l+1}-V_l),\\
 \left|u_{l+1}-u_l-
          \tfrac92(V_{l+1}-V_l)\log x_{l+1}\right|
                                      &\le C_{L,h}V_l .
 \end{aligned}                                                       \tag{4}
$$
The bound holds on the original fit and on the
thermal comparison fit. For the latter every
spatial character may instead be compared at $j$
to character zero by common (3). No bare scalar
normalization occurs in the difference in (4).

Sum (4) for $0\le l<j$. Using $\log x_{l+1}\le\log x_j$,
the original vacuum lower bound and its factor-$1/2$
comparison version from division §1 give in both cases
$$
 \frac{e^{u_j}}{\mathcal Z}\le
   2\exp\left\{w_0 V_0+C_{L,h} V_j
                     +\tfrac92(V_j-V_0)\log x_j\right\},           \tag{5}
$$
where on a comparison the numerator uses
$\widetilde u_{r,j}$ and the denominator $\widetilde Z_0$.
The possible excess logarithm from (3) and (5) is
at most $\tfrac92 n_j^3\log x_j$. This costs at most
$C_L V_j$ since $n_0\ge C_L b(x)$ and
$b(x_j)\le 2^j b(x)$ as in common §3.
This proves (1).

In particular at $j=0$ one has
$D\le (C_{L,h}+w_0)V_0$ for the **whole** spin
ratio. For a product bounded using suprema of the
local norms, (1) replaces $C A_j$ in the numerator
of [copies (1)](overlap_volume_copies_dec25.md)
by $C_{L,h}V_j+w_0 V_0$. It need not give the
reference-law integral $\mathcal B(F)$ in that
sharpened estimate. At $s=j=\lceil3\log_L d\rceil$
and bounded cell widths the resulting bound is now
independent of $d$ and $j$ in cell units. Control
of joint insertions at arbitrary separations needs
an additional argument.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
