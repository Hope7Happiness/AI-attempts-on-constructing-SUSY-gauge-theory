# A randomly translated dyadic transport for the two fine spectra

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18. Use [rectangles (3)](wilson_plane_rectangles_dec19.md)
at **68e0ef1142be9a7d2cc11161516ff265ee9e44e4** and the two separate
[operator domains](wilson_smoothed_transport_dec13.md).
In particular the fine gauge links and spatial spin are periodic
and the spin time is antiperiodic. Take $V=N^4$ and $\beta/\log N$
in a compact positive interval. For Wilson take every large integer
$N$ and $D_m=D_W(m)$ with real $m$ in a compact subinterval of
$(-1,\infty)$. For overlap take $N=32\cdot 3^i$, the original
smooth collar, the November half overlap $D$ and $D_m=m+(1-m)D$
with $0\le m\le1$. Write $A=\mathrm{chir}\,D_m$,
$A_{\rm f}$ for identity links with the same seam, and
$$
 \ell=1+\log\beta,\qquad T=\sqrt\beta/\ell^4,\qquad
 q_0=\ell^2/\sqrt\beta,\qquad q=\ell^5/\sqrt\beta.
$$

## 1. A single event for each action

For every fixed $B>0$, on an event of pure probability at least
$1-e^{-B V q_0^2}$ under each respective action, simultaneously
for all the indicated masses and $t\ge0$,
$$
 \boxed{\displaystyle
 \#\{i:\sigma_i(D_m)\le t\}\le C_B V(t^4+\ell^{20}/\beta^2).}         \tag{1}
$$
The count uses all complex slots, including exact kernels.
For $G_t=(A-\mathrm i t)^{-1}$, $0<t\le1$, and any site-diagonal
spin contraction $\Gamma$ with the color identity, on the same event
$$
 \boxed{\displaystyle
 V^{-1}|\operatorname{Tr}\Gamma(G_t-G_{t,\mathrm f})|
         \le C_B\left(\ell^8/\beta+q^4/t\right).}                    \tag{2}
$$
At height zero replace the last divisor by any positive lower
bound for the interacting gap, when available. These are auxiliary
columns for estimating the trace. The physical source rows in
the gauge integral are unchanged.

## 2. Random offsets with a common path above the meeting level

Use $r=1+\operatorname{dist}(x,y)$ in graph distance, and $P(x,y)$
the fixed coordinate-order transport of
[smoothed transport §2](wilson_smoothed_transport_dec13.md), from
the spinor at $y$ into the frame at $x$ with the spin phase
handled by the free kernel. Work on the integer lift around $y$
for $r\le 3T+2$. All displacements used below have size $O(T)$.
Let $D_*$ be the least dyadic integer at least $8T+8$.
Take the mean over all translations of a nested dyadic grid,
using a uniform offset in $\{0,\ldots,D_*-1\}^4$ on that lift.

For $d$ a power of two, let $x_d$ be the lower anchor of the
half-open $d$-cube containing $x$. In particular $x_1=x$.
For a chosen last scale $d$ use the ordered path with vertices
$$
                    x=x_1,\ x_2,\ x_4,\ \ldots,\ x_d,\ y
$$
and coordinate-order transport between successive vertices.
For $2^j\le r\le 2^{j+1}$ average the choices
$d=2^j,2^{j+1}$ with weights $(2^{j+1}-r)/2^j$ and
$(r-2^j)/2^j$. The mean over these weights and the common
grid defines $Q_y(x)$. It is contractive, $Q_y(y)=1$, and can
be extended by zero beyond the lifted region. There is no
period divisibility condition on the auxiliary grid.

For neighboring $x,x'$ couple the final scales by the minimum
of their weights at each common value and couple the leftovers
arbitrarily. The mass of unequal choices is at most $C/r$, by
piecewise linearity and $|r'-r|\le1$, also across a breakpoint.
Use one translation in both paths. If the choices agree and
the $d'$-anchors coincide for some $d'\le d$, all factors from
that anchor onward agree. For a single hop the probability that
the $d'$-anchors differ is exactly $1/d'$, by counting offsets
of the one coordinate that changes. Consequently the first
meeting at any dyadic $d'>1$ has probability at most $2/d'$.
On the remaining event of unequal final choices or no meeting,
use the two whole paths, of size $O(r)$, at probability at most
$C/r$.

For the first meeting at $d'$ cancel the common transporting
tail. The remaining difference, including the hop from $x$ to
$x'$, compares paths of total length at most $C d'$ and at
most $C\ell$ coordinate runs. For the remaining event use the
same bounds with size $C r$. Reorder the runs to fixed axis
order and cancel backtracking. Each interchange costs at most
$C|1-U_I|$ in adjoint Hilbert–Schmidt norm with sides at most
$C d'$ at that stage. This uses at most $C\ell^2$ interchanges.
For fixed displacement, translation offset measured from $y$,
scale choices and run indices, every rectangle is a fixed translate
as $y$ varies. There is no field-dependent choice of a path.

Write $b_y(x)$ for the largest of the eight one-hop defects
$\|O(x,x')Q_y(x')-Q_y(x)\|_{\rm HS}$, where $O$ is the adjoint
link. On the event of rectangles (3), for each $h\ge1$ split each
chord at $X_I=h$. Then $b_y(x)\le b_1+b_2$ and at fixed $x-y$
$$
 b_1\le C\ell^3\sqrt{h/\beta},\qquad
 \left(V^{-1}\sum_{\substack{y\\\mathrm{sites}}} b_2^2\right)^{1/2}
 \le C_B\ell^3\beta^{-1/2}(e^{-ch}+r q_0).                          \tag{3}
$$
Indeed at scale $d'$ each chord costs at most $C d'\sqrt{h/\beta}$
on the lower part. Its upper part has root mean square at most
$C_B d'\beta^{-1/2}(e^{-ch}+d'q_0)$ by rectangles (3).
Multiply by the probability $C/d'$ **before squaring**, by the
triangle inequality in the site norm of the averaged column.
Sum the interchanges at each of $O(\ell)$ levels. The last
event uses $r$ and $C/r$. Taking the sum of eight bounds
controls the maximum.

For the color trace use an independent path from the left factor
$Q_y(x)^*$. For any two real orthogonal transport matrices $R,S$,
$3-\operatorname{tr}(R^*S)=\|R-S\|_{\rm HS}^2/2$. Apply this
separately to its pairings with the two paths in the difference.
Each comparison now uses $C\ell^2$ rectangles of lengths at most
$Cr$, without a meeting probability. Cauchy–Schwarz and rectangles
(3) at threshold zero yield
$$
 \frac1V\sum_{\substack{y\\\mathrm{sites}}}
 |\operatorname{tr}_{\rm color}Q_y(x)^*
                 [O(x,x')Q_y(x')-Q_y(x)]|
   \le C_B\ell^4(r^2+r^4 q_0^2)/\beta
   \le C'_B\ell^4 r^2/\beta .                                       \tag{4}
$$
Here $r q_0\le C/\ell^2$. Adjacent sites and exponents in the
overlap contour comparison below may change the fixed constants.

## 3. Projected errors

Take $\chi_y(x)=1$ through $r=T$, zero from $2T$ on, and linear
in between. As in [the projected residual free estimate (4)](../joint65_20261211/joint_projected_residual_dec12.md),
for $0\le t\le1$ the free block norm at either height is at most $C r^{-3}$.
Use columns $K_t(x,y)=Q_y(x)\chi_y(x)G_{t,\mathrm f}(x,y)$,
$L_t=(A-\mathrm i t)K_t-1$. For an orthogonal projection $P$ of
rank at most $Vv^4$, $q\le v\le4$, we obtain
$$
 \begin{aligned}
 \|P K_{\pm t}\|_{\rm HS}&\le C\sqrt V\,v,\\
 \|P L_{\pm t}\|_{\rm HS}&\le C_B\sqrt{V/\beta}\,\ell^4 v,\\
 |\operatorname{Tr}\Gamma K_{-t}^* L_t|&\le C_B V\ell^8/\beta.
 \end{aligned}                                                      \tag{5}
$$
These estimates hold also at $t=0$ without using the interacting
inverse.

Here are the shell sums. For $R\le r<2R$ the first column costs
$C\sqrt V\min(R^{-1},v^2R)$ by its squared entries or its row
and column sums. Their dyadic sum gives the first claim.
The cutoff commutator in $L_t$ has Hilbert–Schmidt bound
$C\sqrt V/T^2$ by the unit-step Lipschitz bound on the cutoff
and the $r^{-3}$ free columns, as in
[smoothed transport §3](wilson_smoothed_transport_dec13.md).
The height term cancels. For the other error use the block bound
(5) there, namely $C r^{-3}$ times a convolution of $b_y$ with
an exponentially decaying kernel. For Wilson this is just the
nearest-neighbor estimate. For overlap the resolvent on the
fixed contour about the positive Wilson spectrum intertwines
the two frames with one Wilson hopping error between the two
resolvents. The second identity there moves $Q_y^*$ through
the left resolvent at the cost of a second hopping error.
Only the fixed gap $H^2\ge1/2$ is used in these contour bounds.
Terms beyond $3T$ in this computation cost exponentially little,
using the cutoff support within $2T$ and bounded link errors.
Polynomial ratios in neighboring distances are absorbed by
the exponential. In particular (4) gives the trace per volume
at cost at most
$$
 C_B\left(T^{-2}+
 \sum_{\substack{R\le4T\\\mathrm{dyadic\ shells}}}
           R^{-2}\ell^4 R^2/\beta\right)\le C'_B\ell^8/\beta .
$$
The overlap term with two hopping errors uses (3) at $h=1$,
costing at most $C_B\ell^6/\beta$ after summing $R^{-2}$.
This fits the same final bound.

On each shell the two bounds in (3) give, respectively, operator
norm $C R\ell^3\sqrt{h/\beta}$ and Hilbert–Schmidt norm
$C_B\sqrt{V/\beta}\ell^3(R^{-1}e^{-ch}+q_0)$ on the two errors.
Split blocks in proportion to the two positive upper bounds.
For $vR<1$ choose $h=1+C\log(1/(vR))$ with $e^{-ch}\le vR$.
The projected cost of the first uses
$v^2R\sqrt h\le C v$. For $vR\ge1$ use the entire
Hilbert–Schmidt estimate at $h=1$. Thus the total per shell
is at most $C_B\sqrt{V/\beta}\ell^3(v+q_0)$.
Sum the shells and use $T^{-2}=\ell^8/\beta\le\ell^4 v/\sqrt\beta$
to prove (5).

For the projection onto eigenvalues of $A$ of modulus at most
$t$, put $Vv^4$ equal to its rank. If $v\ge q$, $A K_0=1+L_0$
and (5) imply $v^2\le C t v+C_B\ell^4 v/\sqrt\beta$.
Otherwise (1) already holds. For (2) use
$$
          G_t=K_t-K_{-t}^* L_t+L_{-t}^*G_t L_t .
$$
The diagonal of $K_t$ is free. By (1), (5) and the trace
Cauchy–Schwarz inequality, the last term on the band of modulus
through $q$ costs at most $C_B V\ell^8 q^2/(\beta t)
\le C_B V q^4/t$. Successive dyadic bands above $q$, of lower
edge $v$, cost at most $C_B V\ell^8 v/\beta$ each. Enlarge
the rank parameter by a fixed multiple or use the full space.
The matrix norm is bounded, so the geometric sum proves (2).

## 4. The opposite Wilson masses on the same physical law

Use $Z_i(m)$ for the original partition with time alone ($i=1$)
or all four spin signs ($i=4$) antiperiodic, and $f(m)$ for the
logarithm of the free thermal Pfaffian. Use the signed Pfaffian
$P_m^\eta$ and the floored product $C_m^\eta$ of
[plane phase §1](wilson_plane_phase_dec19.md), and
$\mathbb P_{+u}^{(4)}$ for the positive probability with density
$P_{+u}^{(4)}/Z_4(+u)$ against the Wilson gauge integral.
For $\ell^{80}/\beta\le u\le1/\sqrt\beta$, $m=\pm u$ and
every large integer $N$, set
$$
                 \rho=u\ell^8/\beta+\ell^{21}/\beta^2.
$$
For either $i$, all real seams $\eta$ and fixed $p\ge1$,
$$
 \boxed{\begin{aligned}
 \left|\log\frac{Z_i(m)}{Z_4(+u)}-f(m)+f(+u)\right|&\le C V\rho,\\
 \log E_{+u}^{(4)}
 \left(\frac{Z_4(+u)C_m^\eta(1/\beta)}
              {Z_i(m)P_{+u}^{(4)}}\right)^p&\le C_p V\rho .
 \end{aligned}}                                                      \tag{6}
$$

For the proof take the pure event in §1 at $B=2$. At thermal
spin put $F_m(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2)$.
The two derivatives in $m,t$ are half the real trace of
$\mathrm{chir}\,G_t$ and half the imaginary trace of $G_t$,
respectively. Indeed $dA/dm=\mathrm{chir}$ and cyclicity in
the logarithmic derivative combines the two terms in $d(A^2)$.
For $|m|\le u$ and $1/\beta\le t\le u$ subtract the free
derivatives and apply (2). Join $(-u,1/\beta)$ to $(+u,1/\beta)$
by the two vertical segments and the horizontal at height $u$.
The divided cost is bounded by
$$
 C\left(\frac{4u\ell^8}{\beta}
           +2q^4+2q^4\log(\beta u)\right)\le C'\rho .
$$
The remaining two free steps to height zero cost $C/\beta^2$
in these units by the [thermal inverse square sum](../joint65_20261211/thermal_mass_response_dec12.md).
Thus
$$
 |F_{-u}(1/\beta)-F_{+u}(1/\beta)-f(-u)+f(+u)|\le CV\rho .
                                                                    \tag{7}
$$
Rank interlacing changes the regularized log by at most $C N^3\ell$
under any spin change. If the corresponding gap is at least $u/2$,
dyadically summing (1) with the added seam rank $C N^3$ yields
$$
 V^{-1}\sum_{\substack{j\\\mathrm{complex\ slots}}}\sigma_j^{-2}
       \le C\left(1+\frac{\ell^{20}}{(\beta u)^2}
                          +\frac1{N u^2}\right)\le C'.
$$
Consequently at such a gap removing the regularization costs
at most $C V/\beta^2$ and the floor is inactive. This applies
everywhere at $+u$ on the event. At any gap the regularized
log dominates the log of the floored product.

In detail, for
$X=e^{f(+u)-f(m)} C_m^\eta(1/\beta)/P_{+u}^{(4)}$ we now have
$\log X\le C V\rho$ there, and $\log X\ge-C V\rho$ there
at gap at least $u/2$. On the complement $\mathcal A^c$,
for any fixed $p\ge0$,
$$
 E_{+u}^{(4)}[\mathbf1_{\mathcal A^c} X^p]\le e^{-V q_0^2/3}.
$$
Use the [all-field estimate, two pressures §3](wilson_curvature_pressure_dec16.md)
at powers $p,1-p$ and zero center. The positive denominator
has no active floor. The free-subtracted log moment under the
pure law costs $C_p V\ell^2/\beta$ for any fixed multiple,
by the total-energy exponential there. This is $o(Vq_0^2)$,
so Cauchy–Schwarz gives the claim. In particular
$\log E_{+u}^{(4)}X^p\le C_p V\rho$. For $p=1$ this gives
the upper bound for the partition by $P_m^\eta\le C_m^\eta$.

For the lower bound first use the regular grid of
[plane form §§3–4](wilson_plane_form_dec19.md),
$M=(N/L_a)^4$ cells, and the local scalar $G=\mathbf1_{h_B=0}$.
By [plane phase §2](wilson_plane_phase_dec19.md) the signed
reflection seminorm of $1-G$ at either sign of the mass is
at most $d=e^{-c\beta/\ell^6}$. Hence
$1-d\le\|G\|_{\square,m}\le1+d$. On passage in every cell
both Pfaffians are positive and the gaps are at least $u/2$.
Under the positive mass law passage intersected with $\mathcal A$
has probability at least $(1-d)^M-e^{-Vq_0^2/3}\ge(1-d)^M/2$
because $d/L_a^4=o(q_0^2)$. Integrate the lower bound for $X$
on that intersection. The entire passing integral at $-u$ is
at most $(1+d)^M Z_4(-u)$, so
$$
 \frac{Z_4(-u)}{Z_4(+u)}
  \ge\frac12\left(\frac{1-d}{1+d}\right)^M
                e^{f(-u)-f(+u)-C V\rho}.
$$
The extra log cost is at most $\log 2+3Md=o(V\rho)$.
This comparison retains all failures in the original denominator.

For any period compare to $2L_a\lceil N/(2L_a)\rceil$ at the
same $\beta,u$. The two signed log densities and the free one
have correction at most $C/N=o(\rho)$ as in
[two pressures §4](wilson_curvature_pressure_dec16.md).
This includes the change between $i=1,4$. Substituting the
restored partition comparison in the moment of $X$ proves (6).
In particular with $s$ of plane form (1),
$$
 (16s)^4\rho\le C_{K_1}\left(\frac{\ell^{20}}{(\beta u)^3}
                    +\frac{\ell^{33}}{(\beta u)^4}\right)=o(1).       \tag{8}
$$

## 5. The full positive overlap law

For the [complete source law at strength $r$](../overlap_adjoint_20261205/overlap_thermal_chart_dec19.md)
use the original positive overlap exponent. Keep every source
origin and $0\le r\le1$. At each origin the local insertion is
$rx_bP$, $P=Q_b^*Q_b$, $b=N/32$, $x_b=2/(b+1)$. The second moment
of the density relative to the pure probability is bounded by
$\exp(C V\beta^{-53/50})$ by §1 there at real links, using the
full source polynomial including the saturated kernels. Thus
taking allowance $2B+2$ in §1 above gives for the failure event
$$
 \mathbb P_r(\mathcal A^c)
       \le e^{CV\beta^{-53/50}-(B+1)Vq_0^2}\le e^{-BVq_0^2}.          \tag{9}
$$
The event is common to all these probabilities, so the same bound
holds for a mixture of origins. In particular the expectation of
the count in (1) is at most $C'_B V(t^4+\ell^{20}/\beta^2)$
by the trivial $12V$ on failure. This is still an extensive
bound at $t=1/b$. It gives no bounded physical low-quartet count,
collision estimate or conditional variance at terminal resolution.

[Exact checks](check_wilson_plane_spectrum_dec19.py) test offset
couplings, run exchanges, shell sums, derivatives, floor and
opposite-mass powers. The probability inputs are analytic.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
