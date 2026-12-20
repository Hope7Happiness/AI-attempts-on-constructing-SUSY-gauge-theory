# The best local action decrease under the full thermal law

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **b15f5ac0f49251a24e19824042bd3b2dc19fc424**.

Use [local fillings (1)–(7)](overlap_local_fillings_dec20.md)
at **0b888c9665fd4f46733626556989c255e3ccf926** and
[unrestricted collar (4)–(5)](overlap_unrestricted_collar_dec20.md)
at **824a2a9b7b92c0524ac8191635166e04f9d9e1b3**.
Keep the same $N=32\cdot3^i$, $V=N^4$, $T=1+\log N$,
$0\le\beta\le N$, $0\le m\le1$, all charges and
$p_m^{[r]}$ with $0\le r\le12V$. Use the original
normalization $Z_m$, including $Z_0$ at zero mass.
Only the original gauge support is used.

## 1. A simultaneous count

Fix an integer $R\ge0$. For every face $f$ let $M_f$
be the links of all faces at graph distance at most $R$
from $f$, with adjacency by shared link. Define
$$
       \Delta_f=S_{M_f}-L_{M_f}^*,\qquad
       T_u=1+\log(2+\beta+u) .
$$
This is the maximum possible decrease of the full gauge
action inside the angular chart on $M_f$ with the exterior
fixed. It is nonnegative and increases under enlargement
of the mask, by inclusion of trials and cancellation on
all unchanged faces.

For $z\ge0$ put $Y=N^3T^2+\sqrt{Vr}\,T^{3/2}+z$.
Outside a set of $p_m^{[r]}d\mu_\beta$ integral at most
$e^{-z}Z_m$, simultaneously for all $u\ge1$ we have
$$
 \boxed{\displaystyle
  \#\{f:\Delta_f>u\}
       \le C_R V u^{-3/2} T_u^{7/2}
           + C_R\frac{Y}{u}\mathbf1_{\{u\le C_R Y\}} .}             \tag{1}
$$
There is no trial regularity test on the left, even when
all the plaquettes around a link are close to the support
boundary. In particular for every $1<p<3/2$,
$$
 \boxed{\displaystyle
      \sum_{\substack{f\\\mathrm{faces}}}\Delta_f^p
          \le C_{R,p}(V T_0^{7p/3}+Y^p) .}                          \tag{2}
$$
For fixed deletion rank the term $Y^p$ in (2) costs
$o(V)$ at $z\le N$ and $1<p<4/3$.

## 2. The moving trial threshold

Take $u=2^j$ for integers $j\ge0$. First omit from the
count those faces for which some face $g$ incident on $M_f$
has $s_g^{-1}>u^2$. For $u^2\ge2/s_*$ use unrestricted
collar (5) at this threshold, with $s_*=1-\cos(4\arcsin(1/480))$
and tail parameter $z+\log 2$. There are at most $C_R$
choices of $f$ per $g$. The bound for this part is at most
$$
          C_R V u^{-7/3}T_u^{7/3}
          + C_R Y u^{-2}\mathbf1_{\{u^2\le C_R Y\}} .
$$
Here $1+\log(2+\beta+u^2)\le 2T_u$, and we have allowed
the positive surface term also for $r=0$. At smaller
$u$ increase the constant in (1) and use $6V$.

For the remaining faces in the count the current action
$S_{M_f}$ is at most $C_R(1+\beta+u^2)$ by the two sides of
[junctions (3)](overlap_collar_junctions_dec19.md).
Nonnegativity and the lower side give incident margin at
least $d=c_R/(1+\beta+u^2)$ at each local minimizer,
with $c_R>0$ chosen sufficiently small. Select greedily
a subfamily of $n$ of the remaining faces whose masks
have disjoint incident face sets. One selected face
eliminates at most $C_R$ candidates, so the original
remaining count is at most $C_R n$. Suppose $n>0$.
For the union $M$ of their masks, $n\le k=|M|\le C_R n$.
Their minimizing trials can all be inserted simultaneously,
giving
$$
                n u < S_M-L_M(d).                                  \tag{3}
$$

Write $D_*=\max(1,(V/k)^{1/3})$ and $L=T_{u+D_*}$ here.
The integral on the left of [local fillings (5)](overlap_local_fillings_dec20.md)
with $p_m^{[r]}$ in place of $H_{M,r}$, with the log
and division by $Z_m$ as there, has upper bound
$$
           C_R[N^3 T^2+(V/D_*) L^{7/3}+\sqrt{Vr}\,T^{3/2}].        \tag{4}
$$
Indeed use (2)–(4) there with this $d$ and
$t=\min\{D_* L^{2/3},(V/r)^{1/2}T^{3/2}\}$, omitting
the second term at zero. The bracket in (4) there costs
at most $C_R L$. With the first choice $T_t\le C L$,
and with the second use the bound with $T$ in (3) there.
The sum over masks costs $k\log(4eV/k)$ in the log,
absorbed by the second term of (4).

For each $k,j$ add $z+\log(16V)+(j+1)\log2$ to the bound
in (4) in exponential Markov. The sum of the exceptional
integrals over $1\le k\le4V$ and $j\ge0$ is at most
$e^{-z} Z_m/4$. The extra logarithms and $j+1$ can be
absorbed by $C(V/D_*) L^{7/3}$. Thus (3) implies
$$
                n u\le C_R[(V/D_*) L^{7/3}+Y] .
$$
If the second term suffices with twice the constant,
integrality gives $u\le2C_R Y$. Otherwise
$u\le C'_R D_*^2 L^{7/3}$. For $D_*>u$ use
$n\le k=V/D_*^3<V/u^3$. For $D_*\le u$ use
$L\le2 T_u$ and
$n\le4V/D_*^3\le C''_R V u^{-3/2}T_u^{7/2}$.
This proves (1) at the dyadic thresholds. Using the
next lower such threshold proves it for every real
$u\ge1$ after increasing the constants.

For (2) integrate the count against $p u^{p-1}du$.
Up to $a=T_0^{7/3}$ use $6V$. On $u=a v$, $v\ge1$,
$T_u\le C T_0(1+\log v)$. The resulting first integral
costs at most
$$
       C_{R,p}V a^{p-3/2} T_0^{7/2}
           \int_1^\infty v^{p-5/2}(1+\log v)^{7/2}\,dv
                   \le C'_{R,p} V a^p .
$$
The second integral is bounded by
$C_{R,p}Y\int_0^{C_R Y} u^{p-2}\,du\le C'_{R,p}Y^p$.

## 3. The vacuum and the complete terminal density

Let $\mathbb E_m$ use $p_m\,d\mu_\beta/Z_m$. At zero mass
also let $\mathbb E_{\rm top}$ use the complete nonnegative
terminal top density $T_b$ of
[the fixed-resolution criterion](terminal_normalization_equivalence.md)
times $d\mu_\beta$, divided by its own integral, at $b=N/32$.
The full number $r$ of terminal spin-colour rows is fixed.
At all sufficiently large $N$,
$$
            2^{-r/2}p_0\le T_b\le C_r p_0^{[r]} .
$$
Use [the top lower bound](terminal_spectral_probability.md)
and local fillings §6, including exact zero modes. Thus an
exception of deleted integral $e^{-z} Z_0$ costs at most
$C'_r e^{-z}$ in this probability. This comparison uses
no upper bound on the top integral in vacuum units.

For either expectation $\mathbb E$ and $1<p<4/3$,
$$
 \boxed{\displaystyle
  \mathbb E\left[\frac1V
          \sum_{\substack{f\\\mathrm{faces}}}\Delta_f^p\right]
                    \le C_{R,p} T_0^{7p/3}.}                        \tag{5}
$$
Indeed for fixed $r$ one has
$(N^3 T^2+\sqrt{Vr}\,T^{3/2})^p/V\le C_{p,r}$,
by $3p<4$. Integrate (2) with its exponential exception
in $z$. More explicitly the positive part of the $p$-th
root of the sum divided by a sufficiently large constant
minus $V^{1/p}T_0^{7/3}+N^3T^2+\sqrt{Vr}\,T^{3/2}$
has tail at most $C_r e^{-z}$ at $z$. Its $p$-th moment
is bounded. For $\mathbb E_m$ use $r=0$ in (2) and
translation invariance to bound also any single
$\mathbb E_m\Delta_f^p$ by the right side of (5).
Only the spatial mean is claimed in the top law.

## 4. Localized tests on the separated spectral event

For a fixed spectral event exactly as in
[saturated comparison (1)](overlap_collar_saturation_dec19.md)
at **82d068e424fefd9d3a06ece20c8bb4970ccc9c08**,
use its neutral case or its charged two-plane case, both
with denominator $Z_0$. One has
$$
  \int_{\mathcal A\cap\{\max_f\Delta_f>C_R(T^3+z)\}}
                   p_{\rm hard}\,d\mu_\beta\le e^{-z} Z_0 .            \tag{6}
$$
Each $M_f$ has bounded size. If $L_{M_f}^*\le N^5$
then the minimum has all margins at least $N^{-6}$ for
large $N$, so the fixed-margin-power comparison there
with $B=6$ applies. Use $z+\log(12V)$ as its extra parameter
and sum over faces. Otherwise one needs $S_{M_f}$ larger
than $N^5+C_R(T^3+z)$. The upper bound of junctions (3)
and the extensive exponential estimate of
[contact §3](overlap_collective_contact_dec19.md) exclude
this with integral at most $e^{-z} Z_0/2$ on using
$p_{\rm hard}\le1$. The separated event from the earlier comparison
is needed in (6) alone.

[Exact checks](check_overlap_local_action_dec20.py) cover
the packing on periodic lattices, the varying margin,
selection powers and integrated exponents. Equation (5)
is an estimate within each of two probability laws.
It does not identify their normalizations.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
