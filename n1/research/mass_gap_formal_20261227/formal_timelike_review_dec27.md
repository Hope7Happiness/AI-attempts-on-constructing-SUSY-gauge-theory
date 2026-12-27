# Independent review of the strict timelike vacuum estimates

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator.
OpenAI Codex GPT-6 /root authored the 18 modules.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I previously reviewed
[C1](formal_units_review_dec27.md)
**48cee4a8b4c238b6df3cc74f73a039287d0cafa5**,
[C2](formal_products_review_dec27.md)
**bdb971362cab942216243f256d430cbad3c373ad**,
[C3](formal_box_review_dec27.md)
**0e27c23b0bc82cf944251f88b1a783065f40d562** and
[C4](formal_boost_review_dec27.md)
**d22767b76a833f1dfb952d60f62e803f47f3fb87**.

**C5 ACCEPT** in the conditional $SU(2)$ deduction.
Proof input **e7b191dab83619608d1c5efc12123b379880a64e**,
tree **f4dea1b3c159297ca98b4c26bdb008be7a4bee6d**,
parent **562b3da3c7cd8f227f147db1bc2948e48f9f18d0**.
Frozen [rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826** and
[scope §4](README.md) at the proof input
**94ccbb28c69826657c357318c812acdbcf4010c4**.
[Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
§6 and Appendix C.2, TeX lines 957–1007 and 1769–1847,
SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | Theorem reports |
|---|---|---:|
| [SpatialSpectrum](XuGap/SpatialSpectrum.lean) | aad97248228d5149d6a31bd1e63afacf944152e2 | 3 |
| [ConeGeometry](XuGap/ConeGeometry.lean) | f5ed548046e56ee61b650a8229f4cfcc31120e75 | 8 |
| [CapTurn](XuGap/CapTurn.lean) | 0d5869cfef666deff1cc9d3e13eb99f76d611b81 | 7 |
| [CapGrid](XuGap/CapGrid.lean) | add5d7a49afabc3ee1c656c74974000b536a8f1d | 8 |
| [CapAverage](XuGap/CapAverage.lean) | 78cf52b6c78f0e9947dffa08b101ac1771a1dccb | 4 |
| [VacuumLocality](XuGap/VacuumLocality.lean) | fbce7e5d689ea929725918b42deb753b784f000a | 5 |
| [VacuumOrbit](XuGap/VacuumOrbit.lean) | 88fd2eec5347a74a88ccbe046009f8162e1c3e8d | 4 |
| [BandSplit](XuGap/BandSplit.lean) | 7c1d642689575fcc7fbb09d94057182daf634b03 | 3 |
| [TimelikeBand](XuGap/TimelikeBand.lean) | 43d9763a7f3c3771e2cc41038933405b2dd0806f | 4 |
| [InteriorBoost](XuGap/InteriorBoost.lean) | 81ad9ad8f0a6bef68fa7fa842fbab2ef213a7fc9 | 6 |
| [InteriorFrame](XuGap/InteriorFrame.lean) | 57ca34d3cb523039251a9177de9feccdd96d8343 | 2 |
| [TimelikeOdd](XuGap/TimelikeOdd.lean) | dc151e90b2d6d98ac525405269aa704971f5c8e4 | 4 |
| [VacuumVariation](XuGap/VacuumVariation.lean) | cf7cd9d61f38bfbae38251360464667b563d2a93 | 3 |
| [TimelikeEven](XuGap/TimelikeEven.lean) | 4ccfcc15fdc25f2a29db6c1af69ff0656899ecba | 1 |
| [TimelikeKernel](XuGap/TimelikeKernel.lean) | 27946eb00be64395edd234ec4a555b784e582d8a | 5 |
| [InteriorCharge](XuGap/InteriorCharge.lean) | 5ca2814261fae0ac9a9a73df6dc4525b220d2883 | 4 |
| [TimelikeAlgebra](XuGap/TimelikeAlgebra.lean) | d08faca84c1e43d759653a26aa67124be33a6c1f | 1 |
| [TimelikeCover](XuGap/TimelikeCover.lean) | 21985b3fc21beb483b09c68252cf53cf823657d1 | 4 |
| [Entry point](XuGap.lean) | 21abb77d5c3e204f264d2bc77c19e6284ba9c3be | imports |

The only direct predecessor in the earlier suite is
[CenteredBoost](XuGap/CenteredBoost.lean)
**720dc558cfd04f844d07cf032f602c63ea0d710d**.

## 1. Locality on the vacuum

For the full time-smeared odd field and its adjoint on the vacuum
write $v,w$ for the vectors. SpatialSpectrum supplies the spatial
translation isometries $U$, finite joint vector measures $\mu_v$,
the projected translation identity and the mass formula for the
projection onto each measurable set $S$. For a spatial box of
positive half-widths $b_0,b_1,b_2$ containing the spatial projection
of $S$, let $g$ be its boxKernel. Fubini is justified by
$\|g\|_1\mu_v(S)<\infty$. The multiplier plateau gives
$$
 \left\langle P(S)v,\int g(x)U(x)v\,d^3x\right\rangle
 =\mu_v(S)=\|P(S)v\|^2.
$$
Cauchy–Schwarz also gives the desired norm comparison when
$P(S)v=0$. In [OddAnticommutator](XuGap/OddAnticommutator.lean)
**d537a03478ef4c8a3c620380a080e0435dd6a31f** the adjoint
uses the conjugate kernel and reversed sites in the second square.
With common separation radius $R$, the pair vanishes beyond $R$
and is bounded by $\|v\|^2+\|w\|^2$ inside. The exact squared
kernel dilation in [SpatialDilation](XuGap/SpatialDilation.lean)
**a7f3f53f020cd4a02ca8a78609c9e2fa05c00ba9** gives
$$
 \begin{aligned}
 \mu_v(S)&\le \mathrm{vacuumCost}(R,v,w)\,b_0 b_1 b_2,\\
 \mathrm{vacuumCost}(R,v,w)
 &= (\|v\|^2+\|w\|^2)\operatorname{vol}(\overline B_R)
    \int\|\mathrm{spatialKernel}(x)\|^2\,d^3x .
 \end{aligned}
$$

VacuumOrbit.far supplies cross locality for every pair of rotations
at the same radius. For a rotation acting on states by $V$, the
four identities with coefficients $1,-1,-1,1$ give locality for
$v-Vv,w-Vw$. Self-locality of each rotated field alone would
leave the mixed terms. Strong continuity at the identity makes
the difference cost at most any prescribed $\varepsilon>0$ on
a square of angular parameters of radius $0<\delta\le1/2$,
independently of $E$.

## 2. Angular average and punctured cone limit

For $0<E\le1$ the boost of $0\le k^0\le E$ with
$|\mathbf k|< k^0$ has
$$
 \begin{aligned}
 p^0+p^3&=(k^0+k^3)/E,& p^0-p^3&=E(k^0-k^3),\\
 p^0&\le1,& |p^1|,|p^2|&\le E,\\
 0&<p^0-|\mathbf p|& &\le p^0-p^3\le 2E^2 .
 \end{aligned}
$$
The continuous inverse gives measurability of the image.
The enclosing thinBand has squared distance to the spatial
north pole scaled by $p^0$ bounded by $2E^2+4E^4\le9E^2$.
Below fixed energy $d>0$ the box of half-widths $E,E,d$
costs at most $\mathrm{vacuumCost}(R,v,w)dE^2$ in mass.

Above and including $d$, the proof implements a finite angular
average. Two plane reflections send the pole to
$(u,v',\sqrt{1-u^2-(v')^2})$ continuously at the identity.
Each of $u,v'$ runs through multiples of $8E/d$ beginning at zero
and strictly below $\delta$. The number of rotations satisfies
$$
 \left\lceil\frac{\delta d}{8E}\right\rceil^2 E^2
 \ge\frac{(\delta d)^2}{64}.
$$
At a common $p^0\ge d$, distinct centers differ by at least $8E$
in one transverse coordinate. Each window has radius at most $3E$.
Thus closed windows are disjoint. All lie in the rotation-invariant
strip $0<p^0-|\mathbf p|\le2E^2$. VacuumOrbit.cov evaluates the
rotated vector mass on the original window as the original mass
on the rotated window, with the inverse rotation in the preimage.

The projection inequality for $v=Vv+(v-Vv)$ costs a factor two
on each squared norm. The residual uses the box $E,E,1$.
Averaging and adding the low band gives VacuumOrbit.bound,
$$
 \frac{\mu_v(\mathrm{thinBand}(E))}{E^2}
 \le\mathrm{vacuumCost}(R,v,w)d+2\varepsilon
 +\frac{128\,\mu_v(\mathrm{coneStrip}(2E^2))}{(\delta d)^2}.
$$
For target $a>0$ choose $d$ making the first term below $a/3$,
then $\varepsilon=a/6$ and its $\delta$. The intersection of the
strips over all positive widths is empty, even if the spectral
measure charges the cone or the origin. Finite-measure continuity
from above makes the third term below $a/3$ for sufficiently
small $E$. This proves the needed angular improvement directly,
without a Haar integral or a singular radial weight. Taking square
roots gives the norm divided by $E$ tending to zero on every
measurable subset of the band.

## 3. Strict odd estimate

InteriorFrame fixes a single point vector $b$ at unit energy,
the full $v,w$ and one time bump of outer radius at most $1/4$.
For $S$ inside that band the nesting and flow commutation identities
put the same time average on $P(S)b$.
[ShortTime](XuGap/ShortTime.lean)
**340d1b4190e961d98ead1cb131590cb8586490b9** gives
$\|P(S)b\|\le2\|P(S)v\|$. In particular this holds for
$S=\mathrm{boostedInterior}(E)$.

For the vacuum $\Omega$, the compressed family $A$ of weight $j$
and the timelike cutoff $P(E)$, TimelikeOdd.cov is the boost
identity with factor $\exp(-j\log(1/E))=E^j$. Thus
$$
 \frac{\|P(E)A(E,0)\Omega\|}{E^{j+1}}
 =\frac{\|P(\mathrm{boostedInterior}(E))b\|}{E}
 \longrightarrow 0 .
$$
Translation covariance and the bounded vacuum evaluation map
give the same limit for a fixed shell test at any scale function,
at cost shellCost of that test. The fixed frame is essential.
Neither the norm improvement nor a rate is an input.

## 4. Timelike support and the even estimate

JointInterior assumes the self-adjoint projection identities and
joint spectral calculus. For the energy compression core and
massOperator given by energy squared minus spatial momentum squared,
$$
 \|\mathrm{massOperator}\,(\mathrm{core}(E,x))\|^2
 =\int_{\mathrm{forwardCut}(E)}
       ((k^0)^2-|\mathbf k|^2)^2\,d\mu_x(k).
$$
On this forward band the positivity set of the integrand is
precisely timelikeCut. The integral vanishes exactly when
$P(E)x=0$. No positive lower bound on the mass enters.

By [ChargeSpectrum](XuGap/ChargeSpectrum.lean)
**66ae8ed9717364aa22b3be21e3716776ccf76d10** and
[ChargeBounds](XuGap/ChargeBounds.lean)
**5d67320dae17a63b0b42fe45444d91ac25a4a174** the two compressed
charges preserve the energy band and form an adjoint pair.
Both commute on the invariant domain with all four generators,
hence with massOperator. This preserves the kernel for both
charges. Orthogonality now gives commutation with $P(E)$.
The high-energy bound puts the zero-energy vacuum inside the
band, so both charges annihilate it. Superalgebra.timelike
derives TimelikeEven from this data, the translation derivative
and the two odd frames of weight $j+1/2$.

On a closed admissible patch, patch_divide gives a fixed inverse
directional multiplier. [ShellDerivative](XuGap/ShellDerivative.lean)
**6ba4e02feac91fdb46e839baf8a7a0317fbf8f78** returns $i\tau$
times the original test. Let $x$ be the even projected vacuum
norm and $y,z$ the two projected odd inner norms for the divided
test. The outer variations drop the vacuum-side terms and keep
both orders with their unit phases. Each charge costs $2\sqrt E$.
The mixed relation contributes the same factor two on the left.
At fixed $s=\tau/E>0$,
$$
 \tau x\le\sqrt E(y+z),\qquad
 0\le\frac{x}{E^{j+1}}
 \le\frac1s\left(\frac{y}{E^{j+3/2}}+\frac{z}{E^{j+3/2}}\right)
 \longrightarrow0 .
$$

[AngularCover](XuGap/AngularCover.lean)
**107507385925f49360daccade8c2e56e1f3fa6e1** gives fixed finite
patches and spin expansions. Applying strict_sum twice proves
timelike_odd_angular and timelike_even_angular. Division by the
fixed positive factors $s^{3/2}$ and $s^{1/2}$ respectively
preserves the limits. This argument gives no uniform strict
rate at $s=0$. For separated fields only boosts fixing the
offsets enter, with separation fixed.

## 5. Checks and scope

I checked the 18 changed modules and entry import against the
proof tree, the nine package pins in [lake-manifest.json](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683** and the restrictions of
[verify.py](verify.py)
**1d32dea430aaa6ac8484e5054f7db54ebc799e51**.
All 76 theorem reports matched the declarations and the successful
build log. The reported axioms lie in the allowed set of propext,
Classical.choice and Quot.sound. The clean replay is separate.

As exact finite controls I checked 420 rational grids including
13 integral ceiling arguments and 2,482 one-coordinate separation
comparisons. With energy reciprocal to integers one through nine,
I checked boost inversion and bounds on 7,713 timelike and 711
null or zero momenta on the grid of spacing $E/5$. For the
projection $\operatorname{diag}(1,0)$ and integer two-by-two
matrices with entries from $-3$ to $3$, all 49 cases preserving
the kernel in both adjoint orders commuted. In all 294 cases
preserving it in the first order alone commutation failed.

A1 and A2 still require the common fields, domains, compact
smears, joint measures and covariant translation, rotation and
boost actions. H1 must identify the frame and charge data with
those same objects throughout the deduction. C5 supplies the
strict fixed relative-transfer estimate. The displacement integral C6,
removal of the null contribution D2, construction score and mass-gap decision
remain outside this acceptance.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026, 16:50:50 UTC.
