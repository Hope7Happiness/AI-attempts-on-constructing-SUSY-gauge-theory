# A compulsory quadratic chiral mark and the fourth trace after cancellation

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Concurrent main
**73bc7bf50b21594b9e4f64d5e72087545ee82960**.

Use the [physical chiral mark (1)–(5)](overlap_chiral_mark_gate_dec19.md)
of #657 with its untwisted quartet hypothesis, original adjoint
half overlap $D$, $N=32b$, $b=3^i$, $V=N^4$, thermal seam and
positive exponent. For every quartet write $v_i$ for the
squared overlap singular value and
$$
 r_i(m)=\frac{m^2(1-v_i)}{v_i+m^2(1-v_i)},\qquad
 L(m)=\sum_{\substack{1\le i\le3V\\\mathrm{quartets}}}r_i(m),
 \qquad m_N=\frac1{2N},\qquad L_N=L(m_N).
$$
Keep $G=2N\,\mathrm{chir}\,D$, $J=(1+G^2)^{-1/2}$.
The two marks below will always be evaluated on the
**same links**, including at exact kernels.

## 1. The proposed mean in #657 cannot be polylogarithmic

For every admitted field,
$$
 \boxed{\displaystyle
  L(m)\ge \frac3{98}Vm^2\quad(0<m\le1),\qquad
          L_N\ge\frac3{392}N^2 .}                                    \tag{1}
$$
Indeed, in [the Wilson calculation (2)](massive_vacuum_bulk.md)
write $A=H_0=V_{\rm pol}S$ with $S=(A^\dagger A)^{1/2}$,
$\|S\|\le7$, $V_{\rm pol}=2D-1$. The shifts and their
inverses have disjoint oriented site supports in each
direction since $N>2$. The four spin directions give
$$
 \begin{aligned}
 96V&=\|A-A^\dagger\|_{\rm HS}^2\\
    &=\|(V_{\rm pol}-1)S-S(V_{\rm pol}^\dagger-1)\|_{\rm HS}^2\\
    &\le 28^2\|1-D\|_{\rm HS}^2
     =4\cdot28^2
       \sum_{\substack{1\le i\le3V\\\mathrm{quartets}}}(1-v_i).
 \end{aligned}
$$
The last equality is the overlap circle including all
complex multiplicities. The denominator of $r_i(m)$ is
at most one. This proves (1). It holds also under the
massless vacuum expectation $\mathbb E_0$ of #657 (3).
Thus (8) there is false for every fixed logarithmic
exponent. The implication from (8) to (9) is valid but
cannot supply the needed event. This obstruction does
not depend on a perturbative remainder or on any
exceptional near-zero quartet.

## 2. A test retaining just the required power

The original law need only be tested on a nonnegative
difference. Set $m=m_N$, $r_i=r_i(m)$ and
$j_i=(1+4N^2v_i)^{-1}$. Then
$$
 \begin{aligned}
 L(m)-\tfrac14L(2m)
     &=\sum_{\substack{1\le i\le3V\\\mathrm{quartets}}}
                      \frac{3r_i^2}{1+3r_i},\\
 0\le j_i-r_i
     &=\frac{4N^2 v_i^2}{(1+4N^2v_i)(1-v_i+4N^2v_i)}
           \le\frac1{4N^2}.
 \end{aligned}                                                       \tag{2}
$$
The first line uses $r_i(2m)=4r_i/(1+3r_i)$.
For the second use the bound on each denominator factor
by $4N^2 v_i$ from below for $v_i>0$, and zero difference
at $v_i=0$. Since $\operatorname{Tr}J^4=4\|j\|_2^2$
in counting norm on quartets, (2) gives
$$
 \boxed{\displaystyle
 \frac2{\sqrt3}\sqrt{L(m)-\tfrac14L(2m)}
 \le \sqrt{\operatorname{Tr}J^4}
 \le\frac4{\sqrt3}\sqrt{L(m)-\tfrac14L(2m)}+\frac{\sqrt3}2.}         \tag{3}
$$
Here $3/4\le3/(1+3r_i)\le3$. Thus polylogarithmic
expectations of the two quantities *under the square roots*
are equivalent, as are bounds of order $N^\eta$ for fixed
$\eta>0$. One can also use
$$
 \begin{aligned}
 L(m)-\tfrac m2\,\partial_m L(m)
   &=\sum_{\substack{1\le i\le3V\\\mathrm{quartets}}}r_i^2,\\
 \log\frac{p_{\sqrt2m}^2}{p_m p_{\sqrt3m}}
   &=\sum_{\substack{1\le i\le3V\\\mathrm{quartets}}}
               \log\left(1+\frac{r_i^2}{1+2r_i}\right).
 \end{aligned}                                                       \tag{4}
$$
Indeed $m\partial_m r_i=2r_i(1-r_i)$ and the single
quartet determinant ratio is $(1+r_i)^2/(1+2r_i)$.
Each log lies between $r_i^2/4$ and $r_i^2$, using
$x/(1+x)\le\log(1+x)\le x$. These formulas involve
positive masses before any logarithm. Taking the log of
a ratio of **integrated** partition functions instead would
change (4).

## 3. A lower count under the actual gauge integral

We give both sides of the spectral count on a shorter
range and a logarithmic lower bound on the corrected test.
Use $\beta/\log N$ in a compact positive interval and
write $E_f=1-\operatorname{Tr}U_f/2$ for the fundamental
face deficit. Fix sufficiently large $U$ and take
$$
    \sum_{\substack{f\\\mathrm{faces}}} E_f\le U V/\beta .
$$
The complement costs at most $e^{-2V}$ in massless vacuum
units, even for the gauge integral alone, by the
[upper action tail (1)–(2)](massless_source_action_range.md).
For all large $N$, on this one event,
$$
 \boxed{\displaystyle
 c V u^4\le\operatorname{rank}\mathbf1_{[0,u]}(|D|)
               \le C V u^4,\qquad C_0\beta^{-1/4}\le u\le1.}        \tag{5}
$$
All constants may depend on $U$. The upper bound follows
from [the localized count (1), (4)](plaquette_low_mode_count.md)
since $N^{-4}+\beta^{-1}\le C u^4$. We prove the other direction.

Use the covariant Laplacian
$L=\sum_{\mu\ \mathrm{directions}}[1-(T_\mu+T_\mu^\dagger)/2]$
of that proof, distinct from the scalar function $L(m)$.
For $R=A+1$ write each summand as
$\Pi_-(1-T_\mu)+\Pi_+(1-T_\mu^\dagger)$ where
$\Pi_\pm=(1\pm\gamma_\mu)/2$ for that direction.
The projections commute with the shifts. The squared norm
of this summand on a column equals twice the directional
Laplacian form, and likewise for its adjoint. Therefore
$$
 \begin{aligned}
 \|R\|&\le8,\qquad
 \max(\|R\psi\|,\|R^\dagger\psi\|)
                         \le\sqrt{8\langle\psi,L\psi\rangle},\\
 \|(S-1)\psi\|&\le\|(S^2-1)\psi\|
       =\|(-R-R^\dagger+R^\dagger R)\psi\|
                         \le10\sqrt{8\langle\psi,L\psi\rangle},\\
  2D&=R+V_{\rm pol}(1-S),\qquad D^\dagger D\le242 L .
 \end{aligned}                                                       \tag{6}
$$

In a nonwrapping cube of $l^4$ sites choose a root $y$,
and identify the color frames by the paths from $y$ to
each $x$ changing coordinates in order $1,2,3,4$.
There is a choice of root such that in the resulting frame
$$
   \sum_{\substack{e\\\mathrm{internal\ bonds}}}
                \|1-\operatorname{Ad} U_e\|^2
        \le C l^2
            \sum_{\substack{f\\\mathrm{internal\ faces}}} E_f .      \tag{7}
$$
Indeed for a bond from $x$ to $x+\hat\mu$, commute the
last step backwards through all later directions $j>\mu$
of the path to $x$. Each interchange costs a face chord
and leaves the other transports unitary. The remaining
step along $\mu$ combines with its segment, including
possible cancellation. At most $3l$ interchanges occur.
By Cauchy–Schwarz and the squared adjoint chord bound
$8E_f$ the squared discrepancy is at most $24l$ times
the sum of the deficits swept. Average over independent
uniform $x,y$, taking zero for bonds leaving the cube.
For a given swept $\mu,j$ face all three coordinates other
than $j$ must agree with the prescribed values of $x$
for coordinates below $j$ and $y$ above $j$. Thus its
probability of use is at most $l^{-3}$, and the segment
passes it at most once. Multiply by $l^4$ to sum over
$x$ and take a root no worse than the mean. This proves
(7), including reversed sweeps of the same unoriented faces.

Tile by $\lfloor N/l\rfloor^4$ internal cubes. At least
half have total internal deficit at most $C U l^4/\beta$
by the action bound, for $2\le l\le N/2$. In each such
cube choose a fixed unit spin-color column in the frame
of (7) times the normalized scalar Dirichlet ground state,
zero outside. The ground state is the product of the four
factors $\sqrt{2/(l+1)}\sin(\pi k/(l+1))$ at local
coordinates $k=1,\ldots,l$. Its supremum is at most
$4/l^2$, and its scalar form is $4(1-\cos(\pi/(l+1)))$.
Separate the scalar difference and the transport error
on each internal bond. External bonds see one zero and
cost the usual Dirichlet term even at the spin seam.
The covariant form is consequently at most
$$
                  C(l^{-2}+U l^2/\beta).
$$
For a linear combination of these orthonormal columns
each bond meets at most two supports. The form bound
on the span therefore costs at most twice this constant.
For $l^4\le\beta$, (6) and min–max give at least $cV/l^4$
complex slots below or at $C_1/l$. Choose $C_1\ge2$ and
$l=\lceil C_1/u\rceil$. Increasing $C_0$ ensures that
$l^4\le\beta$ and that the cubes fit, proving (5).

## 4. Size of the compensated quantity

Integrate the lower side of (5) in the
[exact fourth-trace formula (4)](overlap_collective_moment_gate_dec19.md)
with $t=2Nu$. The contribution from
$2NC_0\beta^{-1/4}\le t\le2N$ is bounded below by
$$
 c\int_{2NC_0\beta^{-1/4}}^{2N}\frac{t^5}{(1+t^2)^3}\,dt
                  \ge c'\big(\tfrac14\log\beta-\log C_0\big).
$$
The upper side gives at most $C(1+\log\beta)$ on **this
range**. Thus by (3) the corrected mark
$L(m_N)-L(2m_N)/4$ is at least $c''\log\beta$ for
sufficiently large $N$ on the full action event. This
applies in particular with probability at least
$1-e^{-2V}$ under the original massless vacuum and at
least $1-C_r e^{-2V}$ under the full fixed-resolution
terminal law by [the terminal bound (5)](overlap_cut_vacuum_dec19.md)
and the uniform fixed-degree upper bound in the action
tail proof. No saturation is removed. The lower count is
at mesoscopic thresholds and does not give the needed upper
estimate at $u$ of order $1/N$. The upper test after
cancellation in (3) and the source integral on its
complement remain open.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
