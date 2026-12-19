# A narrower necessary Wilson interval at physical separation

19 December 2026 UTC. Li Botao, human operator. OpenAI Codex GPT-6
/root, derivation and checks. [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270)
november-majorana-source-pressure-20261201, Wilson–Majorana. C14 and C18 at B08,
D01 and E07. Earlier project results are cited at main
**f2b51c579cf9a6fb72dd770020e76d6913accfc5**.

## 1. Uniform signed estimate

Keep the signed Wilson–Majorana integral $I^\eta$ with negative
exponent and original charge divisor, periodic links and any
of the sixteen real spin signs. Set $Z_\eta=I^\eta[1]$,
$Z_4$ for antiperiodicity in all axes and $Z_1$ for
antiperiodicity only in time. Take any sufficiently large integer
side $N$, volume $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in
a compact positive interval and $\ell=1+\log\beta$.

Fix $0<\xi<1/2$, $\epsilon>0$, $\sigma=\xi/16$,
$A\ge\max(10^8,1000/\sigma)$. Use
$u=|m|$, $E_*=|\log(1+m)|$, $R$ of
[site potential (5)](wilson_line_penalty_dec19.md) and
$L=L_a\lceil R\ell^4/L_a\rceil$ with
$L_a=2^{\lceil(\log_2\beta)/3\rceil}$ **in the lower range**
$u\le K_*/\sqrt\beta$ below. Above it use
$L=8\lceil R\ell^4/8\rceil$. In both ranges $L$ is bounded
above and below by fixed positive multiples of $R\ell^4$.
For every fixed $c_0>0$, on the interval

$$
             c_0\ell^8\beta^{-2/3}\le u\le1/2592,                   \tag{1}
$$

we have
$$
 \boxed{\begin{aligned}
 0&\le1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N},\\
 \frac{1}{Z_\eta}\left|I^\eta\left[
          P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
 &\le C_{h,\xi}u^{-h}
     e^{\epsilon k+C(p+\Lambda/L)-(1-\xi)E_* D}
                               \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                      \tag{2}
$$

Use the same products as [curvature endpoint §1](wilson_curvature_endpoint_dec16.md).
Thus $P$ has $k$ ordinary factors of fixed stencil link radius
and degrees through $R$, with $p$ transport entries of total
length $\Lambda$ at fixed endpoints. For fixed $h$ keep the
ordered deterministic rows at arbitrary supports including
the allowed bounded fixed-cube polynomial multipliers.
Use full Euclidean norms on the deterministic lists and let
$D$ be the least sum of distances over pairings of their
supports, zero for no rows. Distance is the maximum shortest
cyclic coordinate distance, minimized over sites for two sets.
For ordered site rows of arbitrary even degree replace
$C_{h,\xi}u^{-h}e^{-(1-\xi)E_* D}$ by
$2(C u^{-5})^h e^{-E_* D/200000}$ with constants independent
of $h$. Odd degrees vanish.

## 2. Removal of the auxiliary potential

Choose $K_*$ as in [the root endpoint (1)](wilson_root_endpoint_dec15.md).
For $u\ge K_*/\sqrt\beta$ that result implies (2) since its
transport length is at least the length used here. In the
remaining range take $C_*=K_*^2$. Use
[line sign (8)–(12)](wilson_line_sign_dec19.md),
[site potential (1)–(7)](wilson_line_penalty_dec19.md)
and [signed cuts (1)–(13)](wilson_line_cuts_dec19.md).
These supply precisely the ordered product estimate needed
in [restoration §§2–4](wilson_root_scale_dec15.md) and
[curvature endpoint §3](wilson_curvature_endpoint_dec16.md).
We check the dependence on the change of potential and scales.

* At fixed links use the same real site scalar $q_x$ on
  all seams. In $B^\eta(t)=C D_W^\eta(m)+\mathrm i J(q+t1)$,
  $J=C\,\mathrm{chir}$, the added term is skew, diagonal in
  sites, and carries no hopping signs. The uniform singular
  bound of site potential (6) holds even at an original kernel.
  Hence the [ordered identities (3), (4), (6)](wilson_onsite_propagation_dec13.md)
  hold with this scalar. In the trace difference for the
  logarithm of the shifted ratio the common leading term at
  infinity cancels. The inverse uses the actual residual
  $1-Q_S B^\eta(t)$ and the truncated polynomial inverse $Q_S$
  with $S=\lceil A\log\beta/E_*\rceil$. Their steps are the
  short lifts since $R+1<N/2$. The field dependence of $q$
  never changes the seam attached to a hop.
* In the vacuum difference restore the unmarked cycles at the
  reference seam. Every surviving term contains a winding
  trace or marked cycle. For external rows keep the open paths.
  At retained pairs in the original charge basis expand the
  shifted insertion as $1-\mathrm i q_x\lambda_1\lambda_2$.
  Including the retained pair edge this costs at most twelve
  explicit potentials per site. Select the first passages of
  levels $S+1$ apart on one winding or at most $h$ open paths,
  with the two extra residuals and last inverse allowed as in
  restoration §3. The selected radius-$4R$ cubes have multiplicity
  at most $C(1+R/(S+1))$ per path by the preceding disjoint level
  intervals in the lift. Since $u/2\le E_*\le2u$ this is fixed.
  For arbitrary site degree select no open paths. Thus the
  overlaps needed in signed cuts are fixed before choosing
  the thresholds. Apply its (2) before removing the restrictions
  in any numerical path sum.
* For $w=\lceil1/u\rceil$,
  $C(w^4+(S+1)^4)\le C'\ell^4u^{-4}\le\beta^3$ eventually.
  With $\tau=1-8\sigma$ the weighted sum of either residual
  step uses
  $C\beta^3(\beta^{-5\sigma A}+\beta^{-3A/200000})\le\beta^{-100}$
  at $t\le\beta^2$. This includes both the selected weight
  $\tau E_*$ per assigned step of length and the ordinary
  $E_*/200000$ per actual step of length. A final inverse at
  fixed ends costs $C_\sigma/u$, a summed intermediate one at
  most $C u^{-1}\beta^{3+A}\le\beta^{2A}$.
  One pair and its possible reinsertion cost
  $2\beta^{-30A}(1+2\beta^{-30A} C^2\beta)\le4\beta^{-30A}$.
  These spare powers pay for the coordinate cost $Cw^4$ on
  normalized boxes whenever there is a residual or an internal
  pair. Without either use the full matrix element directly.
  At $t>\beta^2$ the trace difference requires a residual,
  giving $C/t^2$ per start. These bounds give the same absolute
  summability at fixed cutoff as in curvature endpoint §3.

In particular summing over at most $12V$ starts with the
factorials of the trace exponential and of the enumerated
disjoint marked cycles gives
$$
 |Z_\eta/Z_4-1|
 \le C V\beta^{3A}e^{-\tau E_* N}
       \exp(C V\beta^{3A}e^{-E_*N/200000}) .
$$
Here $E_*N/\log N\to\infty$ uniformly. Use the empty reflection
bound $|Z_\eta|\le Z_4$ and reality to obtain the first part
of (2). For the second use $w^2<N$ to partition each axis into
$w$- or $(w+1)$-site intervals. After extracting rate
$(1-\xi)E_*$ the remaining kernel between boxes at cyclic
index distance $j$ is bounded by
$\exp[-\xi E_*w\max(j-1,0)/2]$ times the fixed-end price.
There are at most $C(1+j)^3$ boxes per shell and $E_*w\ge1/2$.
The row and column sums and $Z_4/Z_\eta\le2$ give the fixed
degree estimate by Cauchy–Schwarz and the sum over matchings.
At arbitrary site degree discard repeated coordinates before
summing the final end over unused ones. Without selecting
paths the cost per pair is bounded by
$$
 C u^{-1}\sum_{\substack{j\ge0\\{\rm site\ shells}}}
 (1+j)^3 e^{-(1/40000-1/200000)E_*j}\le C'u^{-5}.
$$
This proves (2) with the unmodified normalization.

## 3. Physical readings

For the thermal partition $Z_N=Z_1$ let $p_+,p_-$ be the even
and odd probabilities. With $x=e^{-(1-\xi)E_*N}$, (2) gives
$$
  0<2p_-=1-Z_{\rm periodic}/Z_1\le x/(1-x),\qquad
                  p_-/p_+\le x/(2-3x)\le x
$$
eventually. Take $3\mid N$, $\beta=4\log N$, $t=N/3$
and the original full and electric clover–gluino readings
$c_i,e_i$ of [curvature endpoint §4](wilson_curvature_endpoint_dec16.md),
with both placements, spatial sink, point probe, centered unit
difference $\partial_0^c$ and two independent histories:
$$
 \begin{aligned}
 \widehat\delta_t/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P_t/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
                -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}
$$
The parity estimate and [balanced derivatives (6)](wilson_balanced_derivatives_dec14.md)
give the bound of curvature endpoint (5) throughout (1).
In particular with $\xi=1/4$ and $E_*t\ge uN/6$,
$$
 F_N=\max\left\{\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
                 \frac{N^{10}|P_t|}{Z_N^2g^4}\right\}
              \le C N^{10} e^{-Nu/4}\longrightarrow0
$$
uniformly there. Thus for every sequence on the **full** cap
$|m|\le1/2592$ with $F_N\ge\kappa>0$ eventually, use (1)
for every fixed $c_0>0$ and the separate
[dual upper endpoint](../chiral_flow_20261216/wilson/dual.md)
with $\alpha_*=2G_0+4I_W$ to conclude
$$
 \boxed{\displaystyle
   \frac{\beta^{2/3}|m|}{(1+\log\beta)^8}\longrightarrow0,
    \qquad m\le-\alpha_* g^2+C_\kappa g^{2+2/17}.}                  \tag{3}
$$
The previous [left-hand power](wilson_centered_endpoint_dec16.md)
was $251/450$. The ratio of the new bounding scale to that
one is $\ell^8\beta^{-49/450}\to0$.
If also $t_N^4|m|\to21/2$ at a growing earlier separation
$t_N$, then $t_N\ell^2/\beta^{1/6}\to\infty$.
For separated odd groups with distance at least $cN$, fixed
$h,k,p$, $\Lambda=O(N)$ and polynomial total absolute coefficients
including row norms, the first conclusion of (3) follows from
a nonzero lower limit in modulus alone. Each pairing crosses
and $1/(uL)\to0$, so (2) tends to zero uniformly on (1).
More generally for fixed $h$ this holds if $k\le C_1 uN$,
$p+\Lambda/L=o(uN)$ and the total absolute coefficient times
row-norm products is at most $\exp(o(uN))$ along the portion
in (1). Choose $\epsilon$ with $\epsilon C_1<(1-\xi)c/4$,
then use $E_*\ge u/2$ and $\log(1/u)=o(uN)$ there.

Finally for [the signed thermal series (9)–(11)](wilson_thermal_contacts_dec19.md),
on (1) we may take $a=3E_*/4$ in (9)–(10), using $\xi=1/4$.
For $\beta/\log N$ in the fixed compact interval, outside
$$
  -c_0\ell^8\beta^{-2/3}<m<
             -\alpha_*g^2+(C_0+1)g^{2+2/17}
$$
on the cap, the choice $a=g^{2+2/17}/4$ therefore works by
that note's positive and dual bounds, with $C_0$ as there.
For two odd groups separated in time by at least $\rho N$
with fixed $\rho>0$ this gives an upper bound
$\beta^{-3/4}\exp(-3\rho N g^{2+2/17}/16)$ on the nonconstant
absolute sum at $|z|\le c\sqrt\rho\,Ng^{2+2/17}/(4\sqrt\beta)$.
A lower bound $\exp[-o(Ng^{2+2/17})]$ at these strengths would
therefore imply the first conclusion of (3).

None of these implications proves a signal floor. Even at
$m=-1/2592$ the magnitude estimate permits either sign of an
exponentially small numerator. The regular Ward quotient, the
critical interacting trajectory and physical composite bounds
on it remain open. In particular the lower edge of (1) divided
by $g^2$ is $(c_0/4)\ell^8\beta^{1/3}$, which diverges.

[Finite checks](check_wilson_covariant_strips_dec19.py) include
the restoration scales and the two different mass comparisons.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
