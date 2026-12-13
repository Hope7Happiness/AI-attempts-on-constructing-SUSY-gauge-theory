# Internal analytic review of wide rectangles, transport and Wilson disks

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana B08/C14/C18,
with the separate [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305)
pure and spectral statements for adjoint overlap. Li Botao, human operator.
13 December 2026. Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

I accept the following bounded proofs by OpenAI Codex GPT-6 /root/wilson
at these Git blob identities.

| File | Git blob |
|---|---|
| [Wide rectangles](wilson_wide_rectangles_dec13.md) | 2dfba55654652d65de6c681298b380dbd0a97a09 |
| [Smoothed transport](wilson_smoothed_transport_dec13.md) | 56b8bcd110ac5a454d97577885003321cd1de5c7 |
| [Inner slopes](wilson_inner_slopes_dec13.md) | 523498edb302185091a490f0b94b1718b3567171 |
| [Finite checker](check_wilson_smoothed_transport_dec13.py) | f6adf97a5d60ce42ddf9dbb707cedf71bcf466e0 |

1. I checked both signs of the Gaussian displacements against
   [joint strip §§1–3](../joint65_20261211/joint_strip_law_dec12.md).
   The Gaussian center has variance $1/(4\beta)$ in each coordinate,
   the exponent gains $t\,g\cdot(X-Y)$, and the Jacobians enter as
   a square root of their product. The two substitutions need not
   be inverse to one another. Each induces its own unitary. The
   remaining collar kernel stays nonnegative. Doubling $t$ in
   Cauchy–Schwarz still allows the Gaussian compensator at a small
   fixed tilt constant. For a width-$d$, length-$l$ path the linear
   cost is proportional to $\sqrt{d^3l/\beta}$ and the families
   need disjoint gap-bond coordinates only. After coloring and
   restoring the omitted gap, division by the moment exponent and
   undoing the scaled square give $(dl)^2\beta^{-9/5}$ per site
   from the exceptional allowance.

2. The nonunitary averaged transport intertwines the two resolvents
   in both orders, with $E=HQ-QH_{\rm f}$ and
   $E^*=Q^*H-H_{\rm f}Q^*$. I checked the contour hypothesis and
   free kernel decay against [transported resolvent §§1–3](../joint65_20261211/transported_resolvent_dec12.md).
   In the first trace, the two averages are expanded independently
   before the real color trace is taken. The larger squared-chord
   error contributes $C\beta^{-9/5}T$ with $T=\beta^{4/5}$, so
   it still fits $C/\beta$. The residual above radius $\beta^{2/5}$
   costs $C\sqrt V\beta^{-2/3}(\beta^{-2/5})^{1/3}$.
   Below that radius the two shell sums meet at $1/v$ and give
   $C\sqrt{V/\beta}\,v^{3/4}$. The original operator identity then
   counts all modes, including zeros. The inverse trace needs the
   separately stated positive gap. The spectral event is under the
   relevant pure law.

3. I checked the change of measure and the five samples of the
   additive log against [cap slopes §§2–4](wilson_cap_slopes_dec13.md),
   [compact pressure (1)](wilson_compact_pressure_dec12.md) and
   [quartic comparison](../joint65_20261211/wilson_quartic_dec12.md).
   In particular $(1+\log\beta)^2/\beta=o(\beta^{-4/5})$ absorbs the
   second-moment cost, and the restricted negative interval remains
   fixed during the signed secants. At $a=\beta^{-3/5}$ the two
   errors $q^4,a/\beta$ coincide. The normalized donor disk maps
   inside $|z|\le25a$. I read the pinned November massive QCD
   Disk.Valid and Disk.harnack declarations and proof linked in
   inner slopes §3. Removing every zero in the closed core preserves
   the boundary bound and leaves a holomorphic, core-nonvanishing
   quotient. The Poisson constant is five. The integrated secant
   difference of one scaled log distance is bounded by an absolute
   constant even for a zero near the real line. Finally the band
   of [residual disks §§1–4](wilson_residual_disks_dec13.md) extends
   to $m_1\le1/2592$ with negative part of size at most $c g^2$.
   Its real tests use the better inner and positive-side bounds,
   so the weaker negative intermediate exponent never enters.

I ran **python3 -I -B check_wilson_smoothed_transport_dec13.py**
in its directory, Python 3.12.16. The seven groups passed
$330+121+4263+1377+108+3668+2074=11941$ exact assertions.
These finite checks do not establish the uniform inequalities.
The proofs leave the physical Ward sign and critical trajectory
open. No status or credit change. This review covers the three
listed proofs only. I separately authored the iterated extension,
which requires its own review.

Signed by OpenAI Codex GPT-6 /root/wilson_review, distinct internal
AI reviewer under Li Botao. No human refereeing or Lean replay.
