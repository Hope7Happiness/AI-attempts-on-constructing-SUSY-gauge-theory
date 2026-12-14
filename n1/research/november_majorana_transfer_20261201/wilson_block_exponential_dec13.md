# Exponential square moments of each Wilson inverse block after parallel transport

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proofs and exact diagnostics.
13 December 2026, Los Angeles. Input main
**468ccf41cf0011d40676fa10e60f9961fd9c7ca2**.

## 1. A bound uniform in the two sites and the inverse perturbation

Use the original thermal Wilson–Majorana law on $V=N^4$
with $\beta=4/g^2$, $\beta/\log N$ in a fixed compact
positive interval, both parities of $N$ sufficiently large.
Take the strict residual interval
$-cg^2<m\le1/2592$, $0<c<c'<2G_0+4I_W$ fixed.
Keep the gauge links and spatial spin periodic, gluino
time antiperiodic, the negative exponent and charge $C$.
With $D=D_W(m)$ and product Haar probability $dU$,
write

$$
  d\mu_\beta=e^{-S_W/g^2}dU,\qquad
  P_m=\operatorname{Pf}(-CD)/\operatorname{Pf}(C),\qquad
  Z_m=\int P_m\,d\mu_\beta .
$$

Use the exact sectors, shifted matrices $M_S$,
shifted vacua $p_S$, exterior remainders $R_S$ and
fixed squared radius $t_0$ of
[exterior restoration (1)](wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d**.
Thus on the sector of exactly the bad boxes $S$,
$M_S=D+c'g^2 P_S$ where $P_S$ projects on their
sites. Above the fixed upper endpoint $m_1$ of the
residual argument take $S=\varnothing$ everywhere.
Use the finite positive measure

$$
          d\nu_*=\frac{|p_S|\|R_S\|_{t_0}}{Z_m}\,d\mu_\beta
                        \qquad\text{on }\Omega_S .
$$

On $G=\Omega_\varnothing$ it is exactly the original
measure $P_m\,d\mu_\beta/Z_m$. Its total mass is at most
$1+V e^{-\kappa/g^4}$ and its mass on $G^c$ at most
$V e^{-\kappa/g^4}$. As $R_S$ has constant coefficient
$P_m/p_S$, the measure dominates $|P_m|\,d\mu_\beta/Z_m$.

Let $D_{\rm f}$ be the matrix at identity links and
$U(x,y)$ the adjoint transport from $y$ to $x$ along
ordered shortest coordinate runs with a fixed tie
rule. It acts trivially on spin. Put

$$
 \begin{aligned}
     F(x,y)&=U(x,y)D_{\rm f}^{-1}(x,y),\\
     X(x,y)&=\sup_{\|E\|_{\rm op}\le(c'-c)g^2/4}
           \left\|(M_S+E)^{-1}(x,y)-F(x,y)\right\|_{\rm HS}.
 \end{aligned}
$$

The supremum is over arbitrary complex matrices on
all slots. The seam sign is included in the thermal
free block. The norm on blocks is Hilbert–Schmidt.
There are constants $a>0$, $C_1<\infty$ independent
of the two sites, masses and cutoffs such that

$$
             \boxed{\displaystyle
                \int e^{a\beta X(x,y)^2}\,d\nu_*\le C_1 .}          \tag{1}
$$

This is a bound at each specified pair. It does not
take a supremum over the entire volume. On the bad
sectors only the shifted inverse is used. All original
source coefficients there still require the exterior
remainder, including on singular fields.

## 2. A one-face estimate for all six planes

Let $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ for
a fundamental elementary face. We first prove for
some fixed $\alpha>0$,

$$
             \int e^{\alpha\beta E_f}\,d\nu_*\le C_2 .               \tag{2}
$$

With the signed density $P_m/Z_m$ against $d\mu_\beta$
the spatial cases are [all periods (1)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**.
For a temporal face take $\alpha=1/2$. By the
[one-transition identity §2](../joint65_20261211/wilson_thermal_tails_dec12.md)
**bdd92061d8a44a6f38bc55222cb440319b45cd2e**
the insertion replaces the temporal convolution
at one spatial bond by that at $\beta/2$. This
kernel identity at a single time uses no slab
partition. To see the comparison in the physical
trace, work in temporal gauge on the transition.
The fundamental face becomes the bond difference
there. The two central convolutions commute with
the site gauge averages. In the centering with
the square roots of the spatial and Fock density
at the ends, the single insertion therefore has
the ratio of traces

$$
      \frac{\operatorname{Tr}(T_*^{N-1} T_*')}
           {\operatorname{Tr}(T_*^N)},\qquad
                0\le T_*'\le 2^{3/2}T_* ,
$$

where $T_*$ is the original positive transfer.
The inequality follows by congruence from the
one-bond eigenvalues
$\lambda_l(x)=2e^{-x}I_{l+1}(x)/x$ for doubled
spin $l\ge0$ and modified Bessel function $I_\nu$.

Indeed $I_{\nu+1}(x)/I_\nu(x)$ is increasing
at positive $x$ for integer $\nu\ge1$. It is the
logarithmic derivative of $x^{-\nu}I_\nu(x)$
by its power series. This last function is a
positive constant times the integral of
$e^{xt}(1-t^2)^{\nu-1/2}$ on $[-1,1]$, by expanding
and integrating the even powers. The derivative
of the mean of $t$ is its variance. Thus it suffices
to bound $\lambda_0(\beta/2)/\lambda_0(\beta)$.
In the integral of $e^{-x t}\sqrt{t(2-t)}$ on $[0,2]$
for $\lambda_0(x)$, put $t=2s$ at $x=\beta/2$
and enlarge the resulting interval from $[0,1]$
to $[0,2]$ after bounding $2-2s\le2-s$.
This gives the displayed factor. Congruence with
$T_*^{(N-1)/2}$ preserves trace order. This works
also at the seam by translation of the face.

Use a common smaller $\alpha$ in all six planes.
The signed temporal estimate just proved also
works for $0<\alpha\le1/2$ by the same substitution
with $1/(1-\alpha)$ in place of two. The difference
from the signed integral in (2) is at most
$2e^{2\alpha\beta} V e^{-\kappa/g^4}$, bounded
since $\log V\le C\beta$. This proves (2).

For the moment norm $\|Y\|_p=(\int |Y|^p\,d\nu_*)^{1/p}$
and every real $p\ge2$, (2) gives

$$
       \big\|\,\|1-\operatorname{Ad}U_f\|_{\rm HS}\,\big\|_p
                                           \le C\sqrt{p/\beta}.     \tag{3}
$$

Use the adjoint chord bound by a constant times
$\sqrt{E_f}$ and maximize $t^{p/2}e^{-\alpha\beta t}$
over $t\ge0$. This estimate is uniform under
translations, orientation changes and repetitions.
It assumes no independence between faces.

## 3. A column estimate at a radius chosen by the moment

Write $H=\operatorname{Re}D_W(0)+g^2 1$ and let
$\mathrm{chir}$ be spin chirality. Put
$A=\mathrm{chir}\,D$ and $B=\mathrm{chir}(M_S+E)$.
Here $A$ is Hermitian but $B$ need not be.
By [residual inverse (1), §3](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
and [local rows (2)](wilson_residual_local_rows_dec13.md)
**ed33a822c6568f28a0dab68df37631abf69d9868**,

$$
 \begin{aligned}
        \|H^{1/2}B^{-1}H^{1/2}\|_{\rm op}&\le C,\\
        \|H^{-1/2}v\|_{\ell^2}&\le C\|v\|_{\ell^{4/3}},\qquad
        \|B-A\|_{\rm op}\le C/\beta .
 \end{aligned}                                                       \tag{4}
$$

The sequence norms use counting measure on sites
and Euclidean length on each block. Chirality
commutes with $H$. Above $m_1$ the first bound uses
accretivity and bounded $H$ instead. In particular
every inverse block is bounded by a constant by
testing both ends on one site. Constants in estimates
are distinct from the charge matrix.

Let $r_y(z)=1+\operatorname{dist}(z,y)$ using
periodic graph distance. For real $p\ge2$ take
$T=(\beta/p)^{1/4}$, first treating $T\ge4$.
Use a cutoff $\chi$ equal to one through $T$,
zero from $2T$ and linear in between. With
$G_{\rm f}=(\mathrm{chir}\,D_{\rm f})^{-1}$ put

$$
   K(z,y)=U(z,y)\chi(r_y(z))G_{\rm f}(z,y),\qquad L=AK-1 .
$$

The [free thermal bound (4)](../joint65_20261211/joint_projected_residual_dec12.md)
**de8fad41c9713a4df50a3ffc14457a67f5e0e9d4**
is $\|G_{\rm f}(z,y)\|_{\rm HS}\le C r_y(z)^{-3}$.
Thus columns $K_y$ (all twelve slots at $y$)
have bounded Hilbert–Schmidt norm by summing
squares. For $s\ge2$, $r=r_y(z)$,

$$
       \big\|\,\|L(z,y)\|_{\rm HS}\,\big\|_s
       \le C\sqrt{s/\beta}\,r^{-2}\mathbf1_{\{r\le3T\}}
                       +C T^{-4}\mathbf1_{\{T/2\le r\le3T\}}.       \tag{5}
$$

Indeed in the column expansion of
[smoothed transport §3](wilson_smoothed_transport_dec13.md)
**56b8bcd110ac5a454d97577885003321cd1de5c7**
use a single ordered path to each endpoint.
The cutoff commutator uses a difference at most
$1/T$ times the free bound on the annulus.
For a neighboring site $z'$, compare the path to
$z$ with the path to $z'$ followed by its final step
to $z$. Move that last step through the later
coordinate runs and cancel collinear inverses.
The discrepancy costs at most $C r$ elementary
face chords, since each interchange of perpendicular
unit steps has the face between them. The routes at
$r\le3T$ fit in one lifted displacement box with
$3T+2<N/2$. The spin seam stays in the free stencil
and its kernel. The adjoint transports have norm
one. Apply (3) and triangle inequality, then multiply
by $C r^{-3}$ and add the eight neighbors.
The central term of the stencil commutes with color,
and $U(y,y)=1$. This proves (5).

Use the column norm with $H^{-1/2}$ acting on its
left. Minkowski on the sum of powers $4/3$ in (4)
allows the scalar $L^s$ norm to be taken on each
block first. Since a shell of integer radius $r$
has at most $C r^3$ sites, (5) gives

$$
 \begin{aligned}
 \big\|\,\|H^{-1/2}L_y\|_{\rm HS}\,\big\|_s
 &\le C\sqrt{s/\beta}
       \left(\sum_{\substack{1\le r\le3T\\{\rm distance\ shells}}}
                          r^{3-8/3}\right)^{3/4}
       +C(T^4 T^{-16/3})^{3/4}\\
 &\le C(T\sqrt{s/\beta}+T^{-1}).
 \end{aligned}
$$

This uses (4) on the fixed twelve columns separately.
Let $L'=B K-1$, $L''=B^\dagger K-1$.
The additional column terms after $H^{-1/2}$ are
bounded deterministically by $C/(g\beta)$ using
$H\ge g^2 1$. Thus

$$
 \left\|\,\sup_E\big(\|H^{-1/2}L'_y\|_{\rm HS}
                +\|H^{-1/2}L''_y\|_{\rm HS}\big)\,\right\|_{2p}
                      \le C (p/\beta)^{1/4}.                        \tag{6}
$$

## 4. The two-sided calculation

Multiply out the identity

$$
          B^{-1}=K-K^\dagger L'+(L'')^\dagger B^{-1} L' .
$$

At the $(x,y)$ block the last term with supremum over
$E$ has $L^p$ norm at most $C\sqrt{p/\beta}$
by (4), Hölder on the two column norms and (6).
In $K^\dagger L'$ the part $K^\dagger(B-A)K$ costs
$C/\beta$ at any block by the two bounded columns.
For $K^\dagger L$ the first term of (5) costs at most

$$
 C\sqrt{p/\beta}\sum_{z\ {\rm sites}}r_x(z)^{-3}r_y(z)^{-2}
                                    \le C'\sqrt{p/\beta}.
$$

Indeed split according to the smaller radius and
bound the product by its inverse fifth power. The
second term costs at most $CT^{-4}$ times the sum
of $r_x(z)^{-3}$ over $r_x(z)\le2T$, hence $CT^{-3}$.
Returning from $K$ to the full transported kernel
costs at most $CT^{-3}$ by the free bound even at
ties. Both costs are bounded by $C\sqrt{p/\beta}$.
Multiply by chirality on the right to restore
the Wilson inverse. For $T<4$ the deterministic
block bound in (4) and the free bound suffice since
$\sqrt{p/\beta}>1/16$. This proves

$$
                    \|X(x,y)\|_p\le C\sqrt{p/\beta}
                                           \qquad(p\ge2).             \tag{7}
$$

The pointwise supremum is measurable by continuity
in $E$ on each sector. Sum the exponential series
using $p=2j$ and $j!\ge(j/e)^j$ for integers $j\ge1$.
Its nonconstant terms are bounded by a geometric
series for small enough $a$. This proves (1).

For any deterministic $b_x\ge0$, write
$L_b=\sum_{x\ {\rm sites}}b_x>0$ and $W(x)=\sqrt{b_x}\,1$
on spin and color. The following two consequences
hold with the same constants:

$$
 \begin{aligned}
 \int\exp\left[\frac{a\beta}{L_b^2}\sup_E
       \|W((M_S+E)^{-1}-F)W\|_{\rm HS}^2\right]d\nu_*&\le C_1,\\
 \int\exp\left[\frac{a\beta}{L_b^2}
      \left(\sum_{x\ {\rm sites}} b_x X(x,x)\right)^2\right]
                                                d\nu_*&\le C_1 .
 \end{aligned}                                                       \tag{8}
$$

For the first use Jensen with weights $b_x b_y/L_b^2$
on ordered site pairs. For the second apply Cauchy
to the sum and Jensen with $b_x/L_b$. The estimates
involve no cost for the number or diameter of
the weighted sites. Their dependence on the total
weight is explicit. At $L_b=0$ both weighted errors
vanish.

[Exact checks](check_wilson_block_exponential_dec13.py)
test the two residuals for a non-Hermitian perturbation,
unit-step interchanges and seams, radial integration
factors, the shell sums and the weighted compression.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
