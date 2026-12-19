# Two uniform bounds on the missing collision variance

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at B08.5.
Li Botao, operator. OpenAI Codex GPT-6 /root, 19 December 2026 UTC.
Keep [the original law](overlap_link_fisher_dec19.md) and
[complete counts](overlap_count_energy_dec19.md) at
**9d10b138ef011c3c5099a7212fe54f7c14a37df1**, and
[the all-link derivative estimate (1)–(9)](overlap_integrated_fisher_dec19.md).
All statements hold uniformly for polynomial strengths $0<u\le1$.

## 1. Observation of the original sample

For an original gauge sample $U$ observe each link through an independent
$SU(2)$ heat kernel at time $t$. Denote the observed array by $Y$ and
keep the original origin fixed. For the joint translated law include the
origin among the observations. The generator $\Delta$ is the sum of
the squares of the unit link generators of the link calculation. Thus
the heat operator $P_t=\exp(t\Delta)$ acts on gauge data only.
Neither the Dirac matrix nor the terminal rows are evaluated at $Y$.
In particular nothing requires a sample $Y$ to satisfy the collar.

Write $q_t=P_t p_u/Z_u$ and $m(t,Y)=P_t(p_um_u)/(Z_u q_t)$ in this note,
with $p_u$ the density with respect to Haar and $m_u$ the physical
count mean at $U$. The ratio is $E_u[J\mid Y]$ by symmetry of the heat kernel. Let $\mathcal E(t)$ be its full gradient energy,
$$
 \mathcal E(t)=
  \int q_t \sum_{\substack{X=X_e^i\\\mathrm{links,\ colors}}}
                   |X m(t,Y)|^2\,dY .
$$
For a random origin, integration in the origin label is understood.
With $s=\beta^{-53/50}$ and any fixed $0<\delta<2$, put
$$
 t_-=(Vs)^{-4}\beta^{-\delta},\qquad
 t_+=\frac{\log V-(2-\delta)\log\beta}{24}.
$$
For all sufficiently large $N$ both times are positive and $t_-<t_+$.
Let $d(u)=E_u m_u$ and $x_i$ be the conditional quartet probabilities
of [the collision calculation (3)–(4), (17)](overlap_identity_collision_dec19.md).
Then
$$
 \boxed{\displaystyle
 0\le E_u\!\sum_{\substack{1\le i\le l\\\mathrm{quartets}}}x_i^2
       -\left[d(u)-u d'(u)+2\int_{t_-}^{t_+}\mathcal E(t)\,dt\right]
 \le C_{l,\delta}\beta^{-\delta}.}                                  \tag{1}
$$
The two discarded ranges are estimated separately. In particular,
even if the observation retains the source origin, no order-one
part of the variance can be read at $t_+$ or later.

## 2. Variance identity and short times

For $t>0$ both $q_t$ and $q_t m(t,Y)$ solve the heat equation, and
$q_t$ is strictly positive. Put $v(t)=\int q_t(m(t,Y)-d(u))^2\,dY$.
Integrating twice by parts on the compact groups gives
$$
 \begin{aligned}
 v'(t)
 &=\int \left[2m(t,Y)\Delta(q_t m(t,Y))-m(t,Y)^2\Delta q_t\right]dY\\
 &=-2\mathcal E(t).
 \end{aligned}
$$
At zero $v(0)=\operatorname{Var}_u m_u$. The right limit follows by
bounded convergence at fixed cutoff, since the products in both
heat equations are continuous, and $0\le m(t,Y)\le l$. Where
$p_u=0$, the integrand is bounded by $l^2q_t$ tending to zero.
At infinity the origin by itself has mean $d(u)$ for each choice
by translation, so $v(t)\to0$.

The bi-invariant heat kernel commutes with the link derivatives.
With the count label $j$ tilted by $u^j b_j$, differentiating the
ratio gives
$$
 X m(t,Y)=E_u[(J-m(t,Y))\,X\log b_J(U)\mid Y].
$$
The weighted scores are defined only on positive densities. The
Taylor bound of count energy §2 and $X b_j=0$ at zeros justify the
identity. Jensen and [the summed (9)](overlap_integrated_fisher_dec19.md)
for the count densities give
$$
 \mathcal E(t)\le
 \frac{l^2}{Z_u}\sum_{\substack{0\le j\le l,\ X\\\mathrm{counts,\ link\ generators}}}
     \int_{\{b_j>0\}}u^j\frac{(Xb_j)^2}{b_j}\,dU
 \le C_l (Vs)^4,\qquad
 0\le v(0)-v(t_-)\le C_l\beta^{-\delta}.                             \tag{2}
$$

## 3. The mean square of the face deficit

Let $E_f=1-\operatorname{Tr}(U_f)/2$ be a single original face deficit.
For any set $S$ of faces one has
$$
 \mathbb E_{\rm g}\exp\!\left(\frac{\beta}{6}
               \sum_{\substack{f\in S\\\mathrm{faces}}} E_f\right)
                 \le C^{|S|}.                                        \tag{3}
$$
Indeed use the three axis groups in integrated Fisher §2, with
[the half-coupling comparison (1)–(4)](original_plaquette_one_face_comparison.md)
on each selected kinetic face. Each replacement costs at most $2^{3/2}$
in operator order. The Schatten and ordinary Hölder steps are
unchanged. For $0\le y\le2$ and small absolute $c>0$,
$$
 e^{c\beta y^2}-1\le c\beta y^2 e^{2c\beta y}
                \le C\beta^{-1} e^{\beta y/6}.
$$
Expand the product over faces and use (3) on every subset. This gives
$\mathbb E_{\rm g}\exp(c\beta\sum_{f\ \mathrm{faces}}E_f^2)
 \le(1+C/\beta)^{6V}$. By [the real second moment in #640, §1](overlap_thermal_chart_dec19.md)
the logarithmic cost of Cauchy–Schwarz from pure probability to $E_u$
is at most $C_l V s$. Since $s\le1/\beta$, Jensen gives
$$
                E_u\sum_{\substack{f\\\mathrm{faces}}} E_f^2
                          \le C_l V/\beta^2.                         \tag{4}
$$
This estimate is for the original sample at any fixed source origin.

## 4. A uniform high-temperature observation bound

At fixed $U$ let $Q_t^U$ denote the observation probability after
independently rotating every vertex frame by normalized Haar.
The product heat kernel is applied after these rotations. Since
$p_u$ and $m_u$ are gauge invariant, the joint law of $(m_u,Y)$
is unchanged by this extra averaging. The reference $Q_t^1$ uses
identity links with the same random frames. For all $U$ and all
$t$ above an absolute constant, the relative entropy satisfies
$$
 \boxed{\displaystyle
 D(Q_t^U\Vert Q_t^1)
    \le C e^{-24t}\sum_{\substack{f\\\mathrm{faces}}}E_f^2
                         +C V e^{-30t}.}                             \tag{5}
$$
Here $D(P\Vert Q)=\int\log(dP/dQ)\,dP$. The reference is solely an
observation distribution. No lower bound on the probability of a
flat gauge background is involved.

To prove (5) expose links in any deterministic order. Put $z=e^{-3t}$.
The heat density on the unit three-sphere with normalized Haar is
$$
 k_t(A)=\sum_{\substack{d\ge1\\\mathrm{representation\ dimensions}}}
              d\,e^{-(d^2-1)t}\chi_d(A)
         =1+2z\operatorname{Tr} A+O(e^{-8t}).
$$
Indeed the central characters $\sin(d\theta)/\sin\theta$ are orthonormal
for class Haar and have value $d$ at the identity. Applying the radial
Laplacian $\partial_\theta^2+2\cot\theta\,\partial_\theta$ gives
eigenvalue $1-d^2$. The bound $|\chi_d|\le d$ makes the tail uniform.
For $e=(y,y')$ and vertex frames $h$, put
$$
      L_e=k_t(Y_e^{-1}h_y U_e h_{y'}^{-1})-1 .
$$
These satisfy $\sup|L_e|\le C z$, and integration over either endpoint
frame gives zero with the other held fixed. Condition on the earlier
observations. The posterior of the frames has density proportional to
the product of $1+L_{e'}$ over earlier edges. The predictive Haar
density at $e$ is one plus the posterior expectation of $L_e$.

Hold frames outside graph distance four from the endpoints fixed,
integrating all frames at distance at most four. Factors wholly outside
cancel. At most an absolute constant of factors remain. Expand the
numerator for the expectation of $L_e$ into edge subsets containing
$e$. Every subset of at most four edges with a leaf among the integrated
vertices gives zero by integrating that leaf. In the component of $e$
every vertex is integrated at those orders. This component must contain
a cycle and has at most four edges. On the simple hypercubic torus
$N\ge32$ it must be an elementary plaquette, using all four edges.
Its other three edges must be among the earlier observations.
The finite local denominator is $1+O(z)$ uniformly in the fixed
frames. The total contribution of all higher orders is $O(z^5)$.

For a surviving square take the leading fundamental term on each edge.
Replacing even one by the remainder costs at most $C z^3 e^{-8t}
\le C z^5$. Orient the edges around the square, using invariance of the
trace under inversion and cyclic shifts. Integrating three consecutive
frames joins the traces, giving a factor $1/2$ per join by fundamental
orthogonality. The final conjugation integral gives
$\operatorname{Tr} U_f\,\operatorname{Tr} Y_f/2$. Thus the four
factors $2z$ give the conditional density
$$
    1+z^4\sum_{\substack{f\ni e\\\mathrm{other\ edges\ earlier}}}
                        \operatorname{Tr}U_f\operatorname{Tr}Y_f
       +O(z^5).                                                       \tag{6}
$$
The uniform error persists after averaging the exterior frames under
their actual posterior. In particular the reference density is at
least $1/2$ for sufficiently large $t$. The pointwise difference of
the two predictive densities is at most
$C z^4\sum_{f\ni e\ \mathrm{faces}} E_f+C z^5$.
For normalized densities $p,q$ with $q\ge1/2$ use
$D(p\Vert q)\le\int (p-q)^2/q$. Each link belongs to six faces
and each face has four edges. Summing the conditional entropy bounds
by the chain rule proves (5).

## 5. Long times and the collision

At fixed origin let $Q_t$ be the actual marginal of $Y$ after frame
averaging. Bayes' rule and the bound $0\le m_u\le l$ give
$$
 v(t)\le \tfrac12 l^2 E_u D(Q_t^U\Vert Q_t)
       \le \tfrac12 l^2 E_u D(Q_t^U\Vert Q_t^1).
$$
Indeed the difference of posterior and prior means is bounded by
$l$ times total variation. The entropy bound on squared variation
follows by partitioning at the positive part of the density difference
and applying Jensen, then using the binary entropy second derivative
$1/[p(1-p)]\ge4$. The mean posterior entropy relative to the prior
equals the first expected entropy above by the joint density formula.
Changing its reference adds $D(Q_t\Vert Q_t^1)\ge0$. The same proof
works for each revealed origin, with identical prior mean.

Consequently
$$
       v(t)\le C_l V(\beta^{-2}e^{-24t}+e^{-30t}),\qquad
       v(t_+)\le C_{l,\delta}\beta^{-\delta},                        \tag{7}
$$
since $V e^{-30t_+}=V^{-1/4}\beta^{(2-\delta)5/4}$.
Equations (2), (7) and $v'(t)=-2\mathcal E(t)$ prove (1) by the
exact collision identity. Thus a fixed strict upper margin below
one for the bracket in (1) at a fixed strength suffices at all large
cutoffs. The middle integral and the pressure terms in that bracket
are still needed. The estimate does not replace the variance by
the variance of a conditional mean at a single arbitrary time.

At any cutoff, the argument includes every common-zero stratum
with its actual density, every charged saturation and the thermal
seam. Its bounds do not establish the full normalization, a
continuum estimate or a milestone change.

## 6. Finite checks

Run `python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_collision_heat_dec19.py`.
The 42,853 exact assertions check the factorial bounds, Fourier
recurrence, sign average, fundamental four-frame contraction with
orientation reversals and a one-character heat flow. Uniform measure
on the eight quaternion units integrates these frame polynomials
exactly because each variable has degree at most two and its first
two moments agree with those of the unit three-sphere. Higher heat
modes, cutoff uniformity and the interacting variance require the
analytic arguments.
