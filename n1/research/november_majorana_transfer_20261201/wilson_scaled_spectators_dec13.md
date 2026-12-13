# Scaled Wilson face insertions at arbitrary times with the full exterior source

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

We prove the [mixed proposal of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7682335166)
and retain the full inverse square-root rate in $\beta$.
The [joint diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7682357267)
also tests the proposed interpolation.

## 1. Original signed comparison

Use [localized sources §§1–4](wilson_localized_sources_dec13.md)
**5b20357f95401a8a7230d5d7bec8b9a125533472** at $N^4=V$,
$\beta=4/g^2$, $\beta/\log N$ in a compact positive
interval and $-cg^2<m\le1/2592$ with
$0<c<c'<\alpha_*=2G_0+4I_W$ fixed. Keep the full
Wilson–Majorana integral, periodic gauge links and
spatial spin, antiperiodic time spin and charge $C$,

$$
 \begin{aligned}
 Z(\eta;U)&=\int \frac{d\lambda}{\operatorname{Pf}(C)}
      \exp(-\lambda^T CD_W(m)\lambda/2+\eta^T\lambda),\\
 P_m&=Z(0;U),\qquad Z_m=\int P_m\,d\mu_\beta,\qquad
                       d\mu_\beta=e^{-S_W/g^2}dU .
 \end{aligned}
$$

Here $dU$ is product Haar probability. Use the
transported thermal free kernel $K$ of
[geometric transport §3](wilson_geometric_transport_dec13.md)
**fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497**
and spin chirality $\mathrm{chir}$. For a measurable
rectangular complex matrix $T$ on the $12V$ rows with
any finite number of columns put

$$
 {\cal F}_T=P_m\exp(-\eta^T T^T K\,\mathrm{chir}\,C^{-1}T\eta/2),
 \qquad\|F\|_1^2=\sum_{I\ {\rm increasing\ tag\ subsets}}|F_I|^2 .
$$

Both orders enter the skew part. Take a deterministic
real diagonal envelope $W$ with entries $w_i$, put
$L=\sum_{i\ {\rm coordinates}}w_i^2$ and impose
$TT^\dagger\le W^2$.

For every oriented elementary face $f$ let
$H_f=\|\sqrt\beta(U_f-1)\|_{\rm HS}$, with squared
Hilbert–Schmidt norm given by the trace of the
adjoint times the matrix. Allow any scalar gauge
spectator $S$ dominated in absolute value by

$$
                 C_S\prod_{i=1}^d H_{f_i}
$$

or by a bounded sum of such products with uniformly
bounded scalar coefficients. The number $d$ is fixed.
Every time, spatial placement, orientation, coincidence
and repetition is permitted. Additional measurable
unscaled factors of bounded norm can be included
inside the contractions.

Uniformly for this family, with constants depending
on the stated fixed parameters,

$$
 \boxed{\begin{aligned}
 \frac1{Z_m}\int |S|\|Z(T\eta;U)-{\cal F}_T\|_1\,d\mu_\beta
   &\le C e^{CL^2}\left[L/\sqrt\beta+V e^{-\kappa/g^4}\right],\\
 \frac1{Z_m}\int |S|\|Z(T\eta;U)\|_1\,d\mu_\beta
   &\le C e^{CL^2}(1+Ve^{-\kappa/g^4}).
 \end{aligned}}                                                       \tag{1}
$$

These estimates include any measurable dual exterior
test of coefficient norm at most one. The supremum
over allowed $T$ may be taken inside the integral.
Indeed $T=WU'$ with $U'$ contractive by division of
the nonzero rows. Its transpose and all exterior
powers contract by singular value decomposition.
Equality of the supremum with the norm at $W$
follows by including that diagonal matrix.

## 2. The scalar moments in the original units

Write $\nu=|P_m|d\mu_\beta/Z_m$, $G$ for the empty
bad set of [full remainder (1)](wilson_exterior_remainder_dec13.md)
**7da3123227c4ac05c641441b8b5232e962a77e7d**, and
$\Omega_S$ there for an exact nonempty bad set
(here the subscript denotes a set of boxes).
We have $P_m>0$ on $G$,
$\nu(G^c)\le V e^{-\kappa/g^4}$ by the empty source
coefficient of that estimate, and $\nu(1)\le2$
eventually. For every fixed finite $p\ge1$,

$$
          \int |S|^p\,d\nu\le C_p .                                 \tag{2}
$$

Indeed each $H_f^{2j}$ with fixed integer $j\ge1$
is a gauge-invariant polynomial on a single bounded
spacetime patch. The signed [patch theorem (1)](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16** bounds
its expectation by a constant, since the free
one-color covariance is an orthogonal projection.
The mass interval lies in a fixed compact subinterval
of $(-1,\infty)$. Its integral against $\nu$ differs
from this signed expectation by at most
$C_j\beta^j V e^{-\kappa/g^4}$ by the deterministic
face bound. Choose $2j\ge pd$ and apply Hölder
on the positive finite measure to all face factors
and a constant, with the case $d=0$ immediate.
No joint free limit at separated times has been assumed.

## 3. Translating a higher power

Let $A=\mathrm{chir}\,D_W(m)$,
$X=A^{-1}-K$ on invertible fields, and
$q=(\log\beta)/\sqrt\beta$. Denote by $\mathcal A$
the geometric event in
[inverse moments §§2–4](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**.
For $p=5/4$ the estimates **on** $G\cap\mathcal A$
in that proof give

$$
  \operatorname{Tr}|X|^p
        \le C V(\beta^{-p/2}+q^{4-2p})\le C' V\beta^{-p/2},
            \qquad |X|=(X^\dagger X)^{1/2}.                         \tag{3}
$$

For clarity the residual gap on $G$ from
[residual inverse (1)](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
is at least $c_0/\beta$ also at nonnegative mass
(using accretivity above its upper endpoint).
Hence the low count in inverse moments (3) is
bounded by $CVt^2$ through $t=q$, and is zero below
the gap. In (4) of that proof the term involving
the least eigenvalue divided by $V$ can be dropped
using this count. The geometric count $CVq^4$ at
$q$ and integration split at $q^2$ give $CVq^{4-2p}$
for the low inverse. The low $K$ contribution costs
$CVq^{4-p}$ by its list bound. The high dyadic bands
from $q$ have costs
$CV\beta^{-p/2}v^{4-2p}\log^p(2+1/v)$ at lower
end $v$ by inverse moments (5) and §3.
The sum is geometric with a polynomial logarithmic
factor, and $q^{3/2}\le C\beta^{-5/8}$. This proves
(3) without using a higher moment of an inverse
divided by a small physical Pfaffian outside $G$.

Set $Y=X\,\mathrm{chir}\,C^{-1}$ on invertible fields
satisfying the last bound in (3) with its fixed
constant, and zero elsewhere. This rule is covariant
under the signed lattice translations, even if the
tiling defining $G$ is not. By the polar trace bound
in localized sources §3, the arithmetic mean inequality
and spectral Jensen at each coordinate,

$$
 \begin{aligned}
 \|WYW\|_{\rm tr}^p
    &\le \tfrac12 L^{p-1}
         \operatorname{Tr} W^2(|Y|^p+|Y^\dagger|^p),\\
 \int_{G\cap\mathcal A}
       \|W X\,\mathrm{chir}\,C^{-1}W\|_{\rm tr}^p\,d\nu
    &\le C L^p\beta^{-p/2}.                                         \tag{4}
 \end{aligned}
$$

Here $\|\cdot\|_{\rm tr}$ sums singular values.
For the first line at $L>0$ divide the weighted
trace by $L$ before taking power $p$. At zero
weight the inequality is immediate. For the
second line enlarge the right-hand integral to
the whole space. Each diagonal integral is bounded
by the corresponding site trace integral, which by
translation invariance is $1/V$ times the integral
of the full trace. The unitary spin factors preserve
the singular values. Apply (3) on the retained set.

## 4. Restoring every coefficient

On $G$ the normalized Gaussian and comparison
two-forms have norms bounded by $CL$ by localized
sources §4. Their difference in norm is bounded by
the trace norm in (4), using antisymmetrization.
By localized sources (2) and Hölder with exponents
$5/4,5$ in (4),(2), the integrated weighted error
on $G\cap\mathcal A$ costs $C e^{CL^2}L/\sqrt\beta$.
On $G\setminus\mathcal A$ use the individual norm
bounds, $|S|\le C\beta^{d/2}$ (for $\beta\ge1$)
and the estimate
$\nu(G\setminus\mathcal A)\le C e^{-c_1 Vq^2}$
of [diffuse sources §3](wilson_diffuse_sources_dec13.md)
**3ad8274b4ac47574d13d6dd2ed699f9055a93571**.
For the individual source on $G$ simply use (2).

On each nonempty sector localized sources §4 bounds
either norm by $|p_S|\|R_S\|_{t_0}e^{CL^2}$ with its
shifted vacuum $p_S$, exact exterior multiplier $R_S$
and fixed squared radius $t_0$. Sum by full remainder
(1), absorbing $\beta^{d/2}$ by decreasing $\kappa$.
This includes every singular field and proves (1)
with the original signed divisor. In particular there
is no assumption that the physical critical mass
lies in this strict interval.

[Exact checks](check_wilson_scaled_spectators_dec13.py)
test polar localization, the translated moment,
signed scalar transfer, the Hölder exponents and
the low powers in (3).

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
