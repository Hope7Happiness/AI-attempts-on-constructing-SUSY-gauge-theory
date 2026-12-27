# Scientific review of the distant insertion and the energy graph estimate

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E14.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct
same-family internal AI reviewer. I also reviewed
the earlier diagonal density and joint covariance scope.

**ACCEPT [Strip §§1–3, (1)–(5)](overlap_joint_stress_strip_dec27.md)**
at **40c69c612a2e1a577b0d0947da0c7f0fe7b9f679**.
I verified all nine inputs on disk and at
**ade80fd24045b1231746541b71eaa5e9afac5d37**.
All except Polarization and Real match input main
**6de947949c5d315ea0881985a37ab59bda31f45f** too.

I retain the analytic hypotheses of Strip, including the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**,
Proposition 118.6 and Lemma 118.7 on pp. 954–955
for the ordered insertions. Internal coincidences
use the adjoint completed products.
[Selection (1)–(3)](overlap_full_action_selection_dec26.md)
**c47c278f5e4a4b6394f08b686e5bd419a4420732**
fixes the almost-everywhere coupling choice with
$e=0$. Keep the massless adjoint Majorana overlap,
periodic fundamental $SU(2)$ links, four antiperiodic
spin axes, zero angle, trivial imposed center, all
saturations and the original vacuum denominator.
The cutoff limit at fixed period precedes the
selected period limit.

## 1. Reflection and the two heat intervals

Use [Outer (1), §§1–2](overlap_full_action_outer_dec26.md)
**f6e016a76ac6be44a09e20404bb25294e8abe6dc**.
With the shift convention there, time reflection
of $Y_{s-u}$ is the translate of $\mathbf\Theta Y_s$
by $+u e_4$. The other insertion is translated
by the same amount. Passing $E$ across the pair
costs $(-1)^{2|E||Y|}=1$ for homogeneous parities.
No order within $E$ has changed.

On one spatial patch use its oriented axis $a$.
If the spatial support of $E$ lies in a fixed
ball of radius $B$, the two groups after shifting
inward by $R/8$ have distances at least
$R/8-B$ and $R/8$ from the plane at $R/4$.
Take $R>8B$. In the reflected scalar product
moving the first positive vector away from the
plane by $R/8$ moves its reflected word in the
opposite direction. This recovers the original
first group. Thus the two translations give
$$
 \left\langle e^{-R H_a/8}\xi,\,
     e^{-R H_a/8} e^{-\mathrm i u P_{a,4}}\zeta_s\right\rangle
  =\left\langle \xi,\,
     e^{-R H_a/4-\mathrm i u P_{a,4}}\zeta_s\right\rangle .
$$
Here $H_a$ generates normal heat translation
and $P_{a,4}$ tangential translation along $e_4$.
[Positive energy (4)](overlap_full_action_cone_dec26.md)
**bcb145815c642316efb7af87b585df84a3adaf51**
holds on the entire completion in every oriented
coordinate frame. [Local §4 and corollary](overlap_diagonal_density_local_dec26.md)
**35515869cc1bde938293cc00fcd9a11ad9090df2**
also identifies the old subspace there. At spectral
energy $\lambda$ and momentum $p$ the exponent has
real part
$$
 -R\lambda/4+(\operatorname{Im}u)p
 \le -(R/4-|\operatorname{Im}u|)\lambda .
$$
All $u$ derivatives of the exponential are bounded
on compact substrips by the remaining heat margin. This proves the
holomorphic operator estimate.

## 2. Analytic continuation

I checked [Polarization (1)–(4)](overlap_joint_stress_polarization_dec27.md)
**b06d62a15c79d3fa6c583de635cfc99502ed052b**
including the midpoint argument. Agreement holds
on the open real set $s-u,s+u\in I$. Compact
translations of smooth tests give norm continuity
of the real vectors and of $\zeta_s$. Thus the
extension in $u$ is jointly continuous for real
$s$, including when the time supports overlap.

For the Fourier step the substitution
$(x,y)=(s-u,s+u)$ has Jacobian two and the
phase is $e^{-2\mathrm i p u}$ because the
first slot is antilinear. Integrating by parts
$2n$ times in $u$ uses only the separate Cauchy
bounds and the $2n$ cutoff derivatives. For
derivative order $j$, $n=j+2$, the majorant
of Polarization (3) has exact moment
$$
 \int_{\mathbb R}|p|^j\min\{1,(Cn/|p|)^n\}\,dp
 =2(Cn)^{j+1}\big(1+1/(j+1)\big).
$$
The cutoffs all equal one on one smaller interval,
so this gives a common factorial bound there.

For the midpoint cosine expansion, the coefficients
are uniformly bounded on compact $u$ sets by joint
continuity. On the initial disk the analytic germ
allows a uniform imaginary shift in the angle.
Each three-circles step at $h/2,h,2h$ halves the
exponential rate. A finite chain preserves a
positive rate at every required $\mathrm i t$.
The cosine map has nonzero derivative at $\pi/2$,
so the paired kernel is jointly holomorphic near
$(\bar z,z)$ in Polarization (4). Its coefficient
of equal orders $n,n$ is the squared norm of
the vector Taylor coefficient. A polydisk bound
$M$ at radius $\delta$ yields $\sqrt M\,\delta^{-n}$
for that vector coefficient. Compact paths have
a common smaller radius, and the germs agree
on overlaps by uniqueness. Simple connectivity
gives one extension. Its squared norm is exactly
$K(s,\mathrm i t)$ at $z=s+\mathrm i t$.
No uniform analytic radius in $R$ is needed
in the midpoint step.

## 3. Powers and scope

[Tempered (1)–(3)](overlap_diagonal_density_tempered_dec26.md)
**d86d12b4a6a882aa7330ddf524ee465583071b7c**
applies in the original coordinates to arbitrary
translates of the fixed boxes, including joint
tests. The four copies of the fixed list bound
$\|\xi\|$ uniformly. Each of the two moving
profiles has at most $C R^3$ unit-box pieces,
and the norm squared for a pair uses four
profiles of size at most $C R^{-l}$ each.
Consequently
$$
 \|\zeta_s\|\le C R^6 (R^{-4l})^{1/2},
 \qquad
 \|v_R(s+\mathrm i t)\|\le C R^{3-l}.
$$
This is per patch. The six patches cover since
$1/\sqrt3>1/2$. Sum the vectors after extension.

Outer §1 gives $H$ as the positive common time
derivative, whereas differentiating the shift
$s$ gives $-b'$. A power of $1+H$ differentiates
only the time profiles and the compact joint test
of $E$, with unchanged margins and spatial power.
The graph of $(1+H)^k$ is closed, so projection
onto its orthogonal complement annihilates the
holomorphic pair of proposed vectors by uniqueness
from the real interval. This gives holomorphy in
every indicated energy graph norm.

All 13 [density tests](check_overlap_diagonal_density_dec26.py)
**6bd707868fcaac215ac8fd51e842d97cf4b8a22b**
passed. I separately checked the heat and
imaginary displacement signs for 10,140 spectral
tuples including the strip boundary, using the
single mode $e^{-R\lambda/8-\mathrm i p z/2}$.
Its squared modulus at $s+\mathrm i t$ is
$e^{-R\lambda/4+pt}$. I checked the paired Taylor
coefficients through degree 40 and the common
derivative expansion through power 20.

[Space (1)–(7)](overlap_joint_covariance_space_dec27.md)
**dcce0ee26b06aea69c6e367e3b429ebc3ff73e83**
identifies the physical completion.
[Operators (1)–(5)](overlap_schedule_operators_dec26.md)
**5fdc4007b02847b5bae766d53876d553a19fee4e**
and [Real (1)–(3)](overlap_joint_stress_real_dec27.md)
**2963efb39779780601048ba6d19fcc145df15187**
supply the separate operator setting and smearing.
For $\partial_j\chi_R$ this lemma gives $l=1$,
hence a bound $C R^2$ for $|t|\le\theta R$
with $\theta<1/4$. It concerns a fixed compact
completed product with a positive time margin.
The constant can depend on its test. Uniform
control for arbitrary Hilbert norm limits and
continuation of separate internal coincident
times do not follow. I assign no grade or
formal verification.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
