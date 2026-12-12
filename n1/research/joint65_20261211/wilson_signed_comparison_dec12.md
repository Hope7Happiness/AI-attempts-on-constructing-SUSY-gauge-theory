# A signed Wilson comparison for all rows and a space-dependent complex mass

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana, C14 and C18 at the B08 interface.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **9cc248044e78044d4f25d7c2b365d0b67b80a875**.
[Clipped Wilson rows](wilson_clipped_rows_dec12.md)
**a3692eb1715cd1563bf41fe4c18118a5ec70b7e3**.
[Two-sided inverse estimates](joint_two_sided_trace_dec12.md)
**d5050662939f9eae94e5ea8c3ac930bc74ee2f63**.

## 1. Size of the full source polynomial in the original vacuum units

Use every sufficiently large integer side $N$, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval. Keep periodic space and links, antiperiodic
gluino time, the negative exponent, $\operatorname{Pf}(C)$
division, $D_W$, $I_m(H)$ and $P_m$ of the clipped rows.
Put $d\mu_\beta=e^{-S_W/g^2}dU$ with product Haar probability,
$Z_m=\int P_m\,d\mu_\beta$ and $Z_{\rm g}=\int d\mu_\beta$.
For real $m>-1$ the [original transfer](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
gives $Z_m>0$ even when $P_m$ takes both signs.

Let $q=\beta^{-1/3}$. For any fixed $M_0\ge1$ use the domain

$$
       N^{-2}\le a\le M_0 q^2,\qquad |m|\le a,\qquad
                \max_x|\delta_x|\le M_0 a,                           \tag{1}
$$

where $m$ is real and $\delta_x$ complex. On all twelve
coordinates at site $x$ take the scalar mass $m+\delta_x$.
Write $D_{m+\delta}$ for this full Wilson matrix and let

$$
 F_{m+\delta}(a)=\tfrac14\operatorname{Tr}
             \log(D_{m+\delta}^*D_{m+\delta}+a^2),\qquad
 f(m)=\log P_m(1)
$$

where $1$ denotes identity gauge links with the same spin seam. The
[exterior identity (3)](../joint60_followup_20261209/wilson/full_source_negative_mass_bound.md)
gives $e^{F_{m+\delta}(a)}$ as the complete Hilbert norm
of the ordinary-source polynomial at $h^2=a$. It uses only
unitary skew congruence and hence holds also for complex
site masses.

Use the positive Wilson probability at mass $a$ only
to express moments, $\mathbb E_a$ denoting integration
against $P_a\,d\mu_\beta/Z_a$. For every fixed $p\ge1$,

$$
 \boxed{
 \log\mathbb E_a\left[\left(
   \sup_{\delta\ \mathrm{in}\ (1)}
   \frac{Z_a}{Z_m P_a}\exp\!\left(
       F_{m+\delta}(a)-\frac{f'(m)}{V}
          \operatorname{Re}\sum_{x\ \mathrm{sites}}\delta_x\right)
                 \right)^p\right]
          \le C_{p,M_0} V a q^2 .}                                  \tag{2}
$$

The derivative in $f'$ is additive. In particular with $C(a)$ the clipped
product at the original real mass,

$$
 \boxed{1\le\frac{\int |P_m|\,d\mu_\beta}{Z_m}
      \le\frac{\int C(a)\,d\mu_\beta}{Z_m}
      \le\frac{\int e^{F_m(a)}\,d\mu_\beta}{Z_m}
      \le \exp(C_{M_0} V a\beta^{-2/3}).}                            \tag{3}
$$

For $|m|\le M/\beta$, $M\ge1$ fixed, take $a=M/\beta$.
The log cost in (3) is at most $C_M V\beta^{-5/3}$
without a strict subpole restriction or a divisibility
condition on the period. The cost is still extensive.

## 2. The real anchor and the exceptional fields

Let $\mathcal B$ be the exceptional gauge set of the
[projected residual proof](joint_projected_residual_dec12.md)
with pure probability at most $e^{-B V q^2}$. We may
take $B$ as large a fixed constant as needed. Uniformly
in (1), for all sufficiently large $N$,

$$
       \mathbb P_a(\mathcal B)\le e^{-B V q^2/3}.                    \tag{4}
$$

Here is the change of measure, including $a$ much smaller
than $\beta^{-1}$. Put $u=\beta^{-1}$, and take the
[transported determinant (1)–(2)](transported_resolvent_dec12.md)
at height $u$ and the indicated real mass. The fieldwise
proof applies to every period: only the shifted-grid
count, the centered displacements, the Lipschitz cutoff
and the hop identity enter on Wilson. In particular the
Wick orientation on odd periods is the continuation from
positive mass, since the negative exponent contributes
$(-1)^{6V}=1$. With $E=S_W/4$ the total face deficit,

$$
 \log P_a-f(a)\le C(1+E)(1+\log\beta)^2+C V u^4 .
$$

The pure log moment of $\beta E/4$ is at most $C V$
by [the one-face convolution comparison (3)](overlap_physical_tails_dec12.md)
with constant collar. The proof uses positive scalar
transfers in each axis and Schatten Hölder at the
integer period, valid for both parities. Alternatively,
apply (4) of the [strip estimate](joint_strip_law_dec12.md)
to $r=1,h=0$ on each of the six planes and use Hölder
to get this bound with a smaller fixed positive coefficient.
By concavity at power $C(1+\log\beta)^2/\beta$ it follows that

$$
 \log\mathbb E_{\rm g}\big[(P_a e^{-f(a)})^2\big]
                              \le C V(1+\log\beta)^2/\beta .
$$

At $a\ge u$ the clipped product at $u$ equals $P_a$
by accretivity. Its lower comparison on $\beta E\le C_0 V$
therefore gives $\log(Z_a/Z_{\rm g})-f(a)\ge
-C V(1+\log\beta)^2/\beta$, since the pure shell has
probability at least one half for large fixed $C_0$.
For $0<a<u$ start at $u$ and use
[the transfer slope (10)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md)
and the [free slope bound](thermal_mass_response_dec12.md)
at cost at most $C V u$. Cauchy–Schwarz now proves (4)
because $(1+\log\beta)^2/\beta=o(q^2)$.

Write $S_a=\partial_a\log P_a$. By (6) of the two-sided
proof on $\mathcal B^c$, including its statement for
individual sites,

$$
 \sum_{x\ \mathrm{sites}}
    \left|\tfrac12\operatorname{tr}_x D_W(a)^{-1}
                    -f'(a)/V\right|\le C_{B,M_0} V q^2 .             \tag{5}
$$

Here $\operatorname{tr}_x$ is the full site trace.
For $a\ge q^2$ use the first trace estimate there directly.
For smaller $a$ use $1/a\le N^2\le Vq^2$ eventually.
The individual free derivatives are equal by translation
including the real seam signs. On every field the heat
count from §4 there gives for $G=D_W(a)^{-1}$

$$
 \|G\|_1\le C(V+1/a),\qquad
 \|G\|_{\rm HS}^2\le C[V(1+\log(1/a))+a^{-2}].                       \tag{6}
$$

Indeed integrate $C(1+Vt^2)$ against $t^{-2}$ or
$2t^{-3}$ between $a$ and one. On $\mathcal B^c$
the stronger estimate from the same proof gives

$$
 a^2\|G\|_{\rm HS}^2\le C_{B,M_0} V a q^2,
$$

using $a\log(q^2/a)\le q^2$ below $q^2$ and
$1\le V a q^2$ eventually. For $a\ge q^2$ the
$t^4+q^4$ count from $a$ to one suffices.
These estimates and (4) give
$|\mathbb E_a S_a-f'(a)|\le C_{B,M_0}V q^2$.
Convexity in $\log(1+m)$ of the original signed pressure
now implies

$$
 \begin{aligned}
 \log(Z_m/Z_a)
 &\ge \log((1+m)/(1+a))(1+a)\mathbb E_a S_a\\
 &\ge (m-a) f'(a)-C_{B,M_0} V a q^2 .                               \tag{7}
 \end{aligned}
$$

The Taylor remainder in the log costs $C V a^2$. This
uses the positive law only at the anchor, with the
derivative of the true partition there.

## 3. Complete complex perturbation

Let $\Delta$ multiply all slots at $x$ by $m-a+\delta_x$.
Conjugate the positive matrix defining $F_{m+\delta}(a)$
by $G$ on the right and $G^*$ on the left. The result
is $(1+\Delta G)^*(1+\Delta G)+a^2 G^*G$.
Thus by $\log x\le x-1$ on its eigenvalues,

$$
 F_{m+\delta}(a)-\log P_a
 \le \tfrac12\operatorname{ReTr}(\Delta G)
       +\tfrac14(\|\Delta G\|_{\rm HS}^2+a^2\|G\|_{\rm HS}^2).       \tag{8}
$$

On $\mathcal B^c$ the right side is at most

$$
    (m-a)f'(a)
      +\frac{f'(m)}V\operatorname{Re}\sum_{x\ \mathrm{sites}}\delta_x
      + C_{B,M_0} V a q^2 .
$$

Indeed use (5) on the linear term, the good squared
bound on the rest and $|f''|\le CV$ for the change
of centering. Combining with (7) proves the required
pointwise upper estimate on this set. On all fields,
(6) and $a\ge N^{-2}$ bound the right side of (8)
by $C_{M_0}Va$. The real centering and
$|\log(Z_a/Z_m)|$ cost at most $C_{M_0}Va$ by the
free bound and (10) of the transfer proof. Choose $B$
so $B/3$ exceeds the resulting constant times $pM_0$
by at least one. Equation (4) then bounds the exceptional
contribution to the moment by $e^{-V q^2}$. The supremum
is measurable by continuity and compactness. This proves
(2). Setting $\delta=0,p=1$ gives (3) by the singular
product formula.

## 4. Source consequence

The [two skew-block averages (1)](wilson_clipped_rows_dec12.md)
apply to $D_{m+\delta}$: the charge product stays skew,
and the Hermitian part of $D_{m+\delta}$ is at least
$W-(1+M_0)a$. In particular for any $2k$ nonzero
measurable rows define

$$
 \rho(H_i)=\min\{\|H_i\|_{4/3},a^{-1/2}\|H_i\|_2\}.
$$

The $4/3$ norm uses counting on sites and Euclidean
spin-color norm there. With a constant $C_1$ depending
on $M_0$, the supremum over all rows and all $0\le k\le6V$
of

$$
       \frac{|I_{m+\delta}(H)|}{C_1^k\prod_{i=1}^{2k}\rho(H_i)}
$$

is pointwise at most $e^{F_{m+\delta}(a)}$. Hence (2)
also holds replacing the exponential of $F$ by this
supremum. For a gauge spectator take its conjugate
Hölder norm in the positive anchor probability outside
the moment bound. At zero increment the real signed
denominator is unchanged, and every exact-kernel
saturation is included. A cutoff-independent bound at
physical resolution and an actual Ward-mass choice remain
open.

[Finite checks](check_wilson_signed_comparison_dec12.py)
test the nonnormal log determinant comparison, the sign
of the tangent and the two spectral counting regimes.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
