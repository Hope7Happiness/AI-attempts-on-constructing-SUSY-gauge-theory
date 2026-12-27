# Scientific review of the two slab endpoints and time average

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/folded_review, a distinct
same-family internal AI reviewer. I also reviewed
Polarization and Real.

**ACCEPT [Ends §§1–3, (1)–(8)](overlap_joint_stress_ends_dec27.md)**
at **70b2c09524ae103d6f4f09968730a8ff6917d5c0**
with the stated supports and vacuum hypotheses.
All eight inputs match disk and
**48caca7ecdb3eaa6b7ac33cc55dde9adab9d28f2**.
The six preceding this branch match main
**6de947949c5d315ea0881985a37ab59bda31f45f**.

I checked the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955,
for the ordered joint insertion and support.
Assume the cited November and adjoint estimates.
Use the selected massless adjoint SU(2) Majorana
overlap with four antiperiodic spin axes, periodic
links, zero angle, trivial center background and
one denominator with all saturations. The cutoff
limit precedes the selected period limit.

## 1. Shift of the reflection plane

Use [Outer (1)](overlap_full_action_outer_dec26.md)
**f6e016a76ac6be44a09e20404bb25294e8abe6dc**,
[Positive energy §4](overlap_full_action_cone_dec26.md)
**bcb145815c642316efb7af87b585df84a3adaf51**
and [Space (1), (6)–(7)](overlap_joint_covariance_space_dec27.md)
**dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**.
For a one-field slab of width $b$ between
separated positive words $F,G$ the original
exterior positions are those of $\Theta F$
and $T_{b e_4}G$. Translating by $-b e_4/2$
gives $\Theta T_{b e_4/2}F$ and $T_{b e_4/2}G$.
Each positive exterior is strictly above $b/2$.
The insertion at $s$ is now at $s-b/2$.

Thus [Operators (1)–(5), (23)](overlap_schedule_operators_dec26.md)
**5fdc4007b02847b5bae766d53876d553a19fee4e**
gives after smearing in $0<s<b$ the integrand
$$
 e^{-bH/2}e^{-(s-b/2)H}\varphi_Y(g_R)
       e^{(s-b/2)H}e^{-bH/2}
  =e^{-sH}\varphi_Y(g_R)e^{-(b-s)H}.
$$
The support of the time test has two positive
gaps. [Slab (1)–(3)](overlap_diagonal_density_slab_dec26.md)
**3baf44b89977cfbce4ebb808ea7e96fdb85e9341**
bounds the actual insertion, so equality extends
by [Local §4](overlap_diagonal_density_local_dec26.md)
**35515869cc1bde938293cc00fcd9a11ad9090df2**.
At the lower end the right heat acts on
$[T_{-b e_4}E]$, yielding $e^{sH}[E]$.
At the upper end the right heat acts on $\Omega$.
The slab $A$ then puts $E$ first. Restoring
$Y$ first costs $(-1)^{|E||Y|}$ once.

On compact substrips of the lower domain the
two heat widths are bounded below by positive
constants from $\operatorname{Re}z$ and
$\delta-\operatorname{Re}z$. In the upper
domain use $\operatorname{Re}z-\tau$ and
$\Omega=e^{-H}\Omega$. Reserve a fraction
of each width for the sharp form and the
rest for holomorphic multipliers. The left
heat in the lower case and Slab (3) in the
upper case absorb any fixed energy power.

## 2. Endpoint powers

With $z=s-\mathrm i t$ the lower unitary factors
are $e^{\mathrm i tH}$ on the left of the form
and $e^{-\mathrm i tH}$ on the right. After
integration they give precisely Operators (4).
Since $\partial_s=\mathrm i\partial_t$ on the
continued vector, integrating by parts gives
$(-\mathrm i)^j\eta_R^{(j)}$. This agrees with
differentiating the lower conjugation by heat,
whose first derivative uses the negative
commutator with $H$.

For the dilation of [Real §1](overlap_joint_stress_real_dec27.md)
**2963efb39779780601048ba6d19fcc145df15187**
use the stricter support of Ends. With $m$ the
integer in Operators (5), each derivative order
$i\le k+m$ costs
$$
 \|\eta_R^{(i+j)}\|_1\,|g_R|_{*,j_0}
 \le C_{i,j,j_0}R^{-i-j}R^{3-l},
$$
where $j_0$ is the spatial order there. The
needed input power $k+2m$ on $e^{sH}[E]$ stays
bounded for $0\le s\le\sup\operatorname{supp}b_-<\delta$.
For the upper endpoint $(1+H)^k A$ is bounded.
The time-integrated derivatives therefore extend
continuously to both endpoints. The weighted
moment matrix is positive definite because a
nonzero polynomial cannot vanish on an interval.
The corresponding moments kill all Taylor terms
of degrees one through $n-1$ and preserve the
constant. Integrating the norm of the remainder
against the absolute profiles gives $C R^{3-l-n}$
in (4). No lower spatial radius enters this step.

## 3. Time average with a distant spatial support

[Strip (1)–(5)](overlap_joint_stress_strip_dec27.md)
**40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**
now uses the annulus and all sufficiently large
$R$. Its graph estimate is uniform on the segment
$0\le s\le L_0$ and $|t|\le\theta R<R/4$.
The upper integral of $U(r+z)$ against $b(r)$
is holomorphic near the vertical line through
$L_0$ by the strict support gap. It agrees with
$v_R(z)$ for real shifts there and hence on the
common connected strip. The same argument
identifies the lower integral near zero for
$b=b_-$. No complex evaluation of the compact
test $b$ occurs.

At $L_0$ the heat multiplier in (7) has norm
at most $\|b\|_1$. Since $(1+H)^k A$ stands
on its left, (5) in the ordinary norm suffices
for the derivatives of orders below $n$. The
$n$th derivative costs $C_k R^{3-l-n}$ by
Strip and time integration by parts. Taylor
from $L_0$ to zero gives (6). For $n=1$ the
difference contains only the remainder.
In (8) the extra vacuum bound controls the
change to the identity by the factor
$$
 \|(1+H)^k A\|
 \int |b(r)|(r+L_0-\tau)\,dr
 \ \|H Y(\eta_R\otimes g_R)\Omega\|.
$$
This does not commute $A$ through the energy.
The result is for each fixed completed product
with its prescribed margins. It supplies no
uniform bound on the whole Hilbert unit ball.

I reran [Density checks](check_overlap_diagonal_density_dec26.py)
**6bd707868fcaac215ac8fd51e842d97cf4b8a22b**
and [Operators checks](check_overlap_schedule_operators_dec26.py)
**563fae4be01888b2a5a51127b91016e2680bbc0e**.
All 13 tests and 34,029 comparisons passed.
Independent finite checks covered 625 midpoint
and lower heat identities, 200 time signs with
80 odd-order sign controls and 198 polynomial
moment identities for an interval weight.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
