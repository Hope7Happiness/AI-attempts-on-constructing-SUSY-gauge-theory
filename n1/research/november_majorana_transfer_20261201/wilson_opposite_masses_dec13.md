# Comparing opposite Wilson masses in the positive-mass probability

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, derivation and finite diagnostics.
12 December 2026, Los Angeles.
Input main **36ce74a7a737778b05084f694b233a6ea264ac56**.

## 1. The same gauge field and the two signs of the mass

Use all sufficiently large integer sides $N$, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval. Keep the complete Wilson adjoint
Majorana field with negative exponent and division by
$\operatorname{Pf}(C)$, periodic gauge links and the
[original spin conventions (1)](wilson_signed_pressure_dec12.md)
**893f67f7d8ca929e450324d9ac63a467876355fd**.
For spin signs $\eta$, write $P_m^\eta$ for the oriented
fixed-field vacuum, $Z_\eta(m)$ for its integral with
$d\mu_\beta=e^{-\beta E}dU$ where $E=S_W/4$ is the total
fundamental half-trace deficit. The label 1 means temporal
antiperiodicity alone and 4 means all antiperiodic.
Write $Z_{\rm g}$ for the pure integral,
$\mathbb P_{\rm g}$ for the pure probability and
$f(m)=\log P_m^{(1)}(1)$ for the free thermal log.

Put $q=\beta^{-1/3}$ and take

$$
                 q\le u\le1/2592 .
$$

By the real-part gap at $+u$, $P_{+u}^{(4)}>0$ on every
field. Indeed the real part of $D_W(+u)$ is at least $u$
and the sign at large positive mass is positive.
Write $\mathbb P_{+u}^{(4)}$ for the resulting probability.
For any spin signs $\eta$, let $C_m^\eta(\beta^{-1})$
be the product of the singular values once per skew pair,
floored at $\beta^{-1}$ as in
[the clipped moment §2](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**.

We prove for $i=1,4$, $m=\pm u$ and each fixed $p\ge1$,

$$
 \boxed{\begin{aligned}
 &\left|\log\frac{Z_i(m)}{Z_4(+u)}-f(m)+f(+u)\right|
                    \le C V u\,\frac{1+\log\beta}{\beta},\\
 &\log\mathbb E_{+u}^{(4)}
   \left(\frac{Z_4(+u)\, C_m^\eta(\beta^{-1})}
                    {Z_i(m)\,P_{+u}^{(4)}}\right)^p
                    \le C_p V u\,\frac{1+\log\beta}{\beta}.
 \end{aligned}}                                                       \tag{1}
$$

The expectation is of the $p$th power. The denominator
$Z_i(-u)$ is the signed integral. The gain is in the
cost per site as $u$ decreases. The comparison can be
used with factors of small probability under the
**positive mass at the same modulus**.

## 2. Motion at height $q$ and return to the physical axis

Use the [joint counting event (1)–(5)](../joint65_20261211/joint_projected_residual_dec12.md)
**de8fad41c9713a4df50a3ffc14457a67f5e0e9d4**
and [two-sided traces (1)–(2)](../joint65_20261211/joint_two_sided_trace_dec12.md)
**be27dd1d34698ed9d6bf8ee6f4358e87922b3ace**.
Denote the good event by $\mathcal A$, with complement
of pure probability at most $e^{-B Vq^2}$ for a fixed
$B>0$. The event is common to the real mass interval.
Use temporal antiperiodicity alone in this calculation.
With $A=\mathrm{chir}\,D_W(m)$ introduce

$$
 F_m(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2),\qquad
 G_t=(A-it)^{-1},\quad t>0 .
$$

A subscript $\mathrm f$ denotes free links at that same
mass and seam. For $-u\le m\le u$ differentiation gives

$$
 \begin{aligned}
  \partial_m F_m(q)&=\tfrac12\operatorname{ReTr}G_q\,\mathrm{chir},\\
  |\partial_m(F_m(q)-F_{m,\rm f}(q))|
     &\le C_B V[\beta^{-1}(1+\log\beta)+q^4/q]
               \le C_B V(1+\log\beta)/\beta .
 \end{aligned}
$$

This uses the spin test $\mathrm{chir}$ in the first
trace bound. In particular no inverse at a negative
real mass without a shift occurs. At each endpoint
$m=\pm u$, use (2) of the trace bound from height
$q$ down to $\beta^{-1}$ for the **difference from free**.
The error is at most
$C_B V[q/\beta+q^4\log(q\beta)]$.
On free links the remaining change from $\beta^{-1}$
to zero costs at most $CV\beta^{-2}$, by
$\log(1+y)\le y$ and the inverse second moment on
[the thermal grid §2](../joint65_20261211/thermal_mass_response_dec12.md)
**8ce6b397e8c87036f9fdb1c252c96a0a04980f4c**.
Thus on $\mathcal A$,

$$
 \left|F_m(\beta^{-1})-F_{+u}(\beta^{-1})
                          - f(m)+f(+u)\right|
             \le C_B V u(1+\log\beta)/\beta .                       \tag{2}
$$

For a different seam the change to $F_m(\beta^{-1})$
costs at most $C N^3\log\beta$ by rank interlacing.
Indeed changing the stencil on the seam touches at
most $8N^3$ sites. All regularized singular values lie
between $\beta^{-1}$ and a constant. This error fits
(2) even at $u=q$.

Everywhere $C_m^\eta(\beta^{-1})\le\exp F_m^\eta(\beta^{-1})$.
At any endpoint with singular gap at least $u/2$,
the error in replacing the regularized log by
$\log|P_m^\eta|$ is at most $C_B V\beta^{-2}$
on $\mathcal A$. In fact the thermal count through
height $h$ is at most $C_B V(h^4+q^4)$. For the other
seams add $C N^3$ by rank. On dyadic bands starting
at $u/2$, summing the counts times the inverse squared
lower edges gives a bound
$C_B[V(1+q^4/u^2)+N^3/u^2]\le C'_B V$.
Apply $\log(1+y)\le y$ to the regularization.
In particular at $+u$ this replacement is always valid
on the event. We obtain on $\mathcal A$

$$
       \log\frac{C_m^\eta(\beta^{-1})}{P_{+u}^{(4)}}
                \le f(m)-f(+u)+C_B V u(1+\log\beta)/\beta .          \tag{3}
$$

If $P_m^\eta>0$ and its gap is at least $u/2$,
the reverse inequality with negative error holds as
well, and the floor product equals $P_m^\eta$.

## 3. Cost of the exceptional set

We detail why dividing by the positive anchor does not
lose the gain on $\mathcal A^c$. Use the
[transported determinant (2)](../joint65_20261211/transported_resolvent_dec12.md)
**29b4b06c515540e9473371e487e814a2859debd6**,
including the Wilson extension to every period in
[the signed comparison §2](../joint65_20261211/wilson_signed_comparison_dec12.md)
**1b60d1049d5084f067b900aaf554094ca3f539dd**.
At height $\beta^{-1}$, for all fields,

$$
 \left|\log C_m^\eta(\beta^{-1})-f(m)\right|
 \le C[(1+E)(1+\log\beta)^2+V\beta^{-4}+N^3\log\beta].
$$

Here the floor log also obeys the rank comparison.
At $+u$ the floor is inactive. For each fixed $p$
the log of the pure mean of the exponential of $p$
times this upper bound is at most
$C_p V(1+\log\beta)^2/\beta=o(Vq^2)$,
using $\log\mathbb E_{\rm g} e^{\beta E/2}\le9V\log2$
and concavity. This estimates both signs of the log
displacement. In particular

$$
   \left|\log\frac{Z_4(+u)}{Z_{\rm g}}-f(+u)\right|
                  \le C V(1+\log\beta)^2/\beta
$$

by the upper moment and Cauchy–Schwarz for the reciprocal.
Thus, for every fixed $p\ge0$,

$$
 \mathbb E_{+u}^{(4)}
  \left[\mathbf1_{\mathcal A^c}
   \left(e^{f(+u)-f(m)}
          \frac{C_m^\eta(\beta^{-1})}{P_{+u}^{(4)}}\right)^p\right]
                         \le e^{-B Vq^2/3} .                         \tag{4}
$$

Indeed in pure units the integrand contains powers $p$
and $1-p$ of the two centered products up to the last
normalizing exponential. Apply Cauchy–Schwarz with
the pure event and then the two-sided log estimate.
Combining (3)–(4) proves the upper bound for the first
line of (1), using $|P_m^\eta|\le C_m^\eta$ at $p=1$.
It also proves the second line once the signed lower
bound is known.

## 4. The actual signed lower bound

First let $8\mid N$. Take $R=u/2048$ and the
[Gaussian face kernel comparison (1)](wilson_gaussian_restriction_dec12.md)
**81db7883b8dac9461a4493044bf8440fa6d6ae2f**.
For $k$ the original face factor and $k_R$ its positive
definite restriction, use the multiplier
$w_R=\prod_{f\ {\rm faces}}k_R(U_f)/k(U_f)$.
Thus $0\le w_R\le1$ and $\beta R^2\ge\beta^{1/3}/2048^2$.
With $D=C\beta^{1536}e^{-c\beta R^2}$ that comparison
gives **both**

$$
  Z_4(-u;k)\ge Z_4(-u;k_R),\qquad
  \mathbb E_{+u}^{(4)}w_R
     =\frac{Z_4(+u;k_R)}{Z_4(+u;k)}\ge e^{-VD}.
$$

The first inequality is for integrated quantities.
Only the second uses a positive probability on link
histories. In particular by (4) at $p=0$,

$$
    \mathbb E_{+u}^{(4)} w_R\mathbf1_{\mathcal A}
                          \ge \tfrac12 e^{-VD}
$$

eventually since $D$ decreases faster than every inverse
power of $\beta$. We do not require $VD\to0$.
By [the restricted orientation and gap (1)](wilson_restricted_sign_dec12.md)
**14f86db51fda6831c02d9430ae7229d6d4124eb2**,
on the support of $w_R$ the complete $P_{-u}^{(4)}$
is positive with gap at least $u/2$.
We may now discard the complement of $\mathcal A$
in the **restricted** integral and apply the reverse
of (3). Hence

$$
 \begin{aligned}
 \frac{Z_4(-u;k)}{Z_4(+u;k)}
 &\ge\mathbb E_{+u}^{(4)}
     \left[w_R\mathbf1_{\mathcal A}
                     \frac{P_{-u}^{(4)}}{P_{+u}^{(4)}}\right]\\
 &\ge\tfrac12\exp[f(-u)-f(+u)-C_B V u(1+\log\beta)/\beta-VD].
 \end{aligned}
$$

This proves the lower bound on the indicated sides.

For any integer $N$ use $n=8\lceil N/8\rceil$ at the
**same** $u,\beta$. At each mass the log densities
of $Z_1$ at the two sizes differ by at most $C/N$ by
[the four-period surface bound (1)](../joint65_20261211/signed_surface_dec12.md)
**57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f**.
At each side the difference between the log densities
for $Z_1,Z_4$ has the same bound by the spin comparison
in §1. The free thermal log densities also differ by
at most $C/N$ by the grid estimate there, or directly
by integrating the log gradient bounded by $C/|p|$
away from the cells touching zero. These last cells
cost at most $C N^{-4}(1+\log N)$ by the temporal shift.
Thus the lower bound transfers at cost $CV/N$
in log units on side $N$. It applies to $i=1,4$,
and the case $m=+u$ needs just the spin comparison.
This completes (1).

In particular $u(1+\log\beta)/\beta$ replaces the
larger per-site cost from the pure comparison at
$u=\beta^{-\alpha}$ for $1/220<\alpha\le1/3$.
The reference measure for the remaining expectation
has changed to $\mathbb P_{+u}^{(4)}$. Its required
joint face tails must still be proved in that law.
No cutoff-independent absolute-to-signed ratio is
claimed by (1).

[Finite checks](check_wilson_opposite_masses_dec13.py)
test the shifted trace, the mass and height changes,
floors, seam costs and positive anchor accounting.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
