# The first signed pressure correction on every compact Wilson mass interval

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **8861e770d53d9e487c427b0f4b0f36a67a853e77**.
[Plaquette comparison](wilson_gaussian_restriction_dec12.md)
**f9f317a2984e5fe7554d65dba6d6e336d8d3ba37**.
[Orientation and spin seams](wilson_restricted_sign_dec12.md)
**02602bbbc9d0ee3469d3271a432e3574a8c9e839**.
[Two pressure integrals](../joint65_20261211/joint_pressure_integral_dec12.md)
**d60c961bd7e1dedecddad16c665f0a551599f147**.

## 1. The fixed negative endpoint

Keep $Z_1,Z_4,Z_{\rm g}$ in the [original conventions](wilson_signed_pressure_dec12.md)
on the torus of side $N$, $V=N^4$. Use periodic gauge
links, periodic spatial spin in $Z_1$, antiperiodic
gluino time and $\beta=4/g^2$. Use the original full
adjoint Majorana field, negative exponent and division
by $\operatorname{Pf}(C)$. The physical measure is
the original Wilson plaquette weight $k$, with pure
probability $\mathbb P_{\rm g}$ and unnormalized
$d\mu_\beta$. Superscript $(1)$ below refers to
the actual thermal spin structure. Write
$p_{m,\rm f}=P_m^{(1)}(1)$ for the oriented free
Pfaffian and $a(m)$ for the Wilson integral (4)–(5)
of the two pressure integrals above.

Take $m\in J\Subset(-1,\infty)$ real and
$\beta/\log N$ in a fixed compact positive interval.
For all sufficiently large integer $N$,

$$
 \boxed{\left|\frac\beta V\log
             \frac{Z_1(k)}{Z_{\rm g}(k)\,p_{m,\rm f}}-a(m)\right|
                       \le C_J\beta^{-1/220}.}                      \tag{1}
$$

For $u=\beta^{-1}$ use the full thermal clipped product
$C_m(u)=\max_{0\le k'\le6V}u^{k'}W_{k'}$, with $W_{k'}$
the undivided maximum modulus for $2k'$ unit rows.
For every fixed $p\ge1$,

$$
 \boxed{0\le\frac1V\log\mathbb E_{\rm g}
      \left(\frac{Z_{\rm g}(k)\,C_m(u)}{Z_1(k)}\right)^p
                         \le C_{J,p}\beta^{-221/220}.}               \tag{2}
$$

Thus (1)–(2) use the true signed denominator at
$m=-1/2592$, $\beta=4\log N$ for both parities of
the multiples of three. This concerns the vacuum
and a simultaneous absolute numerator majorant.
The sign of the complete two-history Ward numerator
at that endpoint remains a separate question.

## 2. Lower bound on a multiple of eight

First take $8\mid N$. The missing range in (1) is
$m=-b$ with $b\ge\beta^{-111/440}$, by
[(1) of the two pressure integrals](../joint65_20261211/joint_pressure_integral_dec12.md)
with $M=1$. Take $R=b/2048$. Then

$$
 \beta R^2\ge 2048^{-2}\beta^{109/220},\qquad
        N b\ge N\beta^{-111/440}.
$$

In particular $\beta R^2\ge128$ eventually. In the
[plaquette comparison (1)](wilson_gaussian_restriction_dec12.md)
the per-site cost $D$ is smaller than every fixed
inverse power of $\beta$, uniformly in this range.
Use $w_R(U)=\prod_{f\ \mathrm{faces}} k_R(U_f)/k(U_f)$,
a measurable spatial and temporal gauge multiplier
between zero and one. By that comparison,

$$
 \mathbb E_{\rm g}w_R\ge e^{-VD},\qquad
                         Z_4(k)\ge Z_4(k_R).                         \tag{3}
$$

Write $\mathcal A$ for the good event of
[(7) of the two pressure integrals](../joint65_20261211/joint_pressure_integral_dec12.md)
on the full Wilson interval $J$. For thermal spin,
using also (6) there, it obeys

$$
 \begin{aligned}
 \mathbb P_{\rm g}(\mathcal A^c)&\le e^{-c V\beta^{-99/100}},\\
 C_m(u)&\ge p_{m,\rm f}
       \exp[V a(m)/\beta-C_J V\beta^{-221/220}]
                            &&\text{on }\mathcal A .
 \end{aligned}                                                       \tag{4}
$$

Here the grid error $N^{-1/20}$ is absorbed using
$\beta\le C\log N$. By $w_R\le1$ the intersection
integral satisfies
$\mathbb E_{\rm g}[w_R\mathbf1_{\mathcal A}]\ge
e^{-VD}-e^{-cV\beta^{-99/100}}\ge e^{-VD}/2$ eventually.
One does not need $VD$ small.

On the support of $w_R$ both signs are positive and
the thermal gap is at least $b/2>u$, so
$P_m^{(1)}=C_m(u)$. By [the seam bound (2)](wilson_restricted_sign_dec12.md)
the all-antiperiodic $P_m^{(4)}$ is bounded below by
$P_m^{(1)}e^{-V\zeta}$ with
$\zeta=C(Nb)^{-1}e^{-cNb}$. It follows that

$$
 \begin{aligned}
 Z_4(k)&\ge Z_4(k_R)\\
       &\ge Z_{\rm g}(k)e^{-V\zeta}
               \mathbb E_{\rm g}[w_R\mathbf1_{\mathcal A} C_m(u)]\\
       &\ge \tfrac12 Z_{\rm g}(k)p_{m,\rm f}
       \exp[V a(m)/\beta-C_J V\beta^{-221/220}-V(D+\zeta)] .
 \end{aligned}                                                       \tag{5}
$$

The first step used monotonicity only for the
four-antiperiodic integral. The second removed part
of an integral with **pointwise** positive sign on
the entire restricted support. No part of the
unrestricted thermal signed integral has been dropped.

For the final change of spin at the original weight,
[(1) of the signed pressure proof](wilson_signed_pressure_dec12.md)
gives $\log Z_1(k)\ge\log Z_4(k)-72V/((1+m)N)$.
The loss per site is $O_J(1/N)$ as $J$ is compact.
This proves the lower bound in (1) on these periods.

## 3. All integer sides and every denominator

For arbitrary $N$ take $n=8\lceil N/8\rceil$ and
use (5) at that side, at the **same** $\beta,m$.
The log-density errors for $Z_1(k)$ and $Z_{\rm g}(k)$
between the two sides are bounded by $C_J/N$ from
[the four-period surface estimate (1)](../joint65_20261211/signed_surface_dec12.md)
and [the pure version §3](../joint65_20261211/thermal_mass_response_dec12.md).
Indeed both sides can subtract their common joint
infinite-volume limit at those fixed parameters,
with $\log(1+\beta)/N^4$ absorbed. The free thermal
grid cell error of §2 there is $C_J/N$ as well.
The function $a(m)$ is independent of the period.
Thus the lower bound carries over.

At the original $N$ the upper estimate follows from
$Z_1(k)\le\int C_m(u)d\mu_\beta$ and the **clipped**
expansion (3) of the two pressure integrals at $p=1$,
valid on $J$ without a sign condition. This proves
(1). Use its lower bound and that same expansion at
the stated $p$ to obtain (2), with the lower inequality
by Jensen. These upper bounds include every kernel
and saturated minor. The proof does not assume that
the signed comparison measure is a probability.

## 4. Signed response and the source sheets

With $f(m)=\log p_{m,\rm f}$, uniformly on $J$,

$$
 \boxed{\frac1V\left|\partial_m\log Z_1(k)-f'(m)\right|
                  \le C_J\beta^{-221/440}.}                         \tag{6}
$$

Here the derivative holds $\beta$ fixed. For the
proof take $\tau=\log(1+m)$ and use (1) on a
slightly larger compact mass interval. The log
partition as a function of $\tau$ is convex by
[the transfer coefficients](wilson_signed_pressure_dec12.md).
The free log has second derivative in $\tau$
bounded by $C_J V$ by [the free grid estimate (2)](../joint65_20261211/thermal_mass_response_dec12.md).
For a secant of length $h$ either way the free
error per site costs $C_J h$. The contribution
of $a(e^\tau-1)/\beta$ costs $C_J/\beta$ by
its proved Lipschitz bound. The remaining error
costs $C_J\beta^{-221/220}/h$. Take
$h=\beta^{-221/440}$ and divide the derivative
by $1+m$ to obtain (6).

Consequently the [centered mass disk (4) and
ordered sheet bound (7)](../joint65_20261211/wilson_sheet_mass_disk_dec12.md)
hold for every center in $J$ with outer radius

$$
                         r=c_J\beta^{221/440}/V .                    \tag{7}
$$

Indeed on the inner real increments $|s|\le r$
the centered log partition is between zero and
$C_J V(\beta^{-221/440}r+r^2)\le1/2$ for small
$c_J$ and large $N$. This is the sole pressure
input to the complex bound there at radius $r/4$
in the logarithmic variable. The noncommuting
canonical transfer coefficients, all contact
placements and all time slices retain their original
estimates. The volume-independent sheet bound
in that note has its stated powers of $\beta$.
There is no assertion that the mixing determinant
has no zeros in these disks.

For example, for every measurable gauge event
$\mathcal B$, (2) at $p=2$ gives simultaneously

$$
 \frac1{Z_1(k)}\int_{\mathcal B}
       \max_{0\le k'\le6V}\beta^{-k'} W_{k'}\,d\mu_\beta
 \le \exp(C_J V\beta^{-221/220})\,\mathbb P_{\rm g}(\mathcal B)^{1/2}.
                                                                         \tag{8}
$$

In particular the [strip exception](../joint65_20261211/joint_projected_residual_dec12.md)
of probability $e^{-B V\beta^{-2/3}}$ costs at most
$e^{-B V\beta^{-2/3}/3}$ at large $N$. Even the
absolute Wilson vacuum at fixed negative mass divided
by its own integral inherits this latter estimate,
since that integral is at least $Z_1(k)$. The total
absolute comparison in signed units still costs an
extensive logarithm. In particular the proof does
not transfer a power-small absolute error on the
good set into a relative signed Ward estimate.

[Finite checks](check_wilson_compact_pressure_dec12.py)
test the pressure exponents, change of measure,
secants and the two different spin comparisons.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
