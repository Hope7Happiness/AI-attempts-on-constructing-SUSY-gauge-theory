# Independent review of the displacement integral and endpoints

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap. Li Botao, operator.
OpenAI Codex GPT-6 /root authored the 17 modules.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed the
[B7 motion](formal_motion_review_dec27.md)
**6244fe0b170c52e77870370a62df92d8a467dbfd**,
[C4 boosts](formal_boost_review_dec27.md)
**d22767b76a833f1dfb952d60f62e803f47f3fb87** and
[C5 timelike estimate](formal_timelike_review_dec27.md)
**e0cc845b8658755a67b8a5854e3b1dcdb55eb41f**.

**C6 ACCEPT** in the conditional two-site $SU(2)$ deduction.
Proof input **147577e08dff5f307da064a0a770777c718b4b4d**,
tree **4e2649a2bbce506829ffca527fb255ec3ebbd2ca**,
parent **0dbd0f4fea2ca8d642bbb20ab43e0678c9dd2626**.
Frozen [rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826** and
[scope §4](README.md) at the proof input
**d32db4034dc3f5be7d3a04243dbe11c11bae55ef**.
[Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
§6, TeX lines 957–1069, with the identities and inputs in
799–827, 856–955, 1608–1632, 1686–1702 and 1706–1798.
SHA-256 **8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | Theorem reports |
|---|---|---:|
| [RadialIntegral](XuGap/RadialIntegral.lean) | 0aab2d16b6949a1dc71e66a982349fabbe1ee4f3 | 4 |
| [ShellEstimate](XuGap/ShellEstimate.lean) | 8c0d264cb4c7d1da96c6ea4565d1cf9d2753989f | 5 |
| [ShellTransform](XuGap/ShellTransform.lean) | 1d012b6739e434a400f81097e7894210083efafb | 5 |
| [ShellCharges](XuGap/ShellCharges.lean) | 943d6c917456069c192457ce23dca975d869f54e | 4 |
| [RadialShell](XuGap/RadialShell.lean) | 1f13e770d0844b3b2ab60c53b2ea2848402876d5 | 1 |
| [FieldShell](XuGap/FieldShell.lean) | 5e0d4dd17a571b991f84fe5725ad4f69684e556f | 4 |
| [HighDerivative](XuGap/HighDerivative.lean) | 5c2a4c03d2d20555de139240394a819933c1cf43 | 4 |
| [PairScaling](XuGap/PairScaling.lean) | 67fb024b06a4846ab83a10c4a1c17d4c5704cb6f | 5 |
| [ScaledMotion](XuGap/ScaledMotion.lean) | 17da58f74e9fc1d8a03eac6380aee93cb6215733 | 4 |
| [RadialPower](XuGap/RadialPower.lean) | f185ca466d27e36f0acdfa74ffa2af157c4b6d33 | 4 |
| [FarEndpoint](XuGap/FarEndpoint.lean) | b4bcc208338cbb18ed32beabf43eca4b1b25f218 | 4 |
| [ScaledPairFrame](XuGap/ScaledPairFrame.lean) | ebd54f50a193d701e422b18b51f04775e94b2ec3 | 3 |
| [UnitTerms](XuGap/UnitTerms.lean) | d50a504007f932c4b0fc38b5891f4e5bcc7c654a | 2 |
| [DisplacementError](XuGap/DisplacementError.lean) | 9909a9319f1fc7f50a964c0b27f3e2f5cb8dbed0 | 2 |
| [DisplacementKey](XuGap/DisplacementKey.lean) | 8e5d8d40da0aaf1d1d0b19a376c46a878d0226e1 | 3 |
| [ScalarBound](XuGap/ScalarBound.lean) | 300993adcdcb8ba6bd5512d35a27cb5655da3adf | 3 |
| [RootedBound](XuGap/RootedBound.lean) | 278de83ed820e068237b84a19eb6f4a2ecd2a66b | 3 |
| [Entry point](XuGap.lean) | 47100163eee401f8aad89e7a78a9b1f8d6d1d34e | imports |

Direct predecessor imports are
[MainIdentity](XuGap/MainIdentity.lean)
**e88029e72fcdb2038eba601cf1c7e0b8bd36a2e6**,
[CenteredBoost](XuGap/CenteredBoost.lean)
**720dc558cfd04f844d07cf032f602c63ea0d710d** and
[TimelikeCover](XuGap/TimelikeCover.lean)
**21985b3fc21beb483b09c68252cf53cf823657d1**.

## 1. The products at fixed separation

For separation $r$ along the unit spatial direction $w$, Xu's
sites about $X$ are $x=X+rw/2$ and $y=X-rw/2$. The scalar
fluctuation is $\sigma=S-v$ about the vacuum value $v$. Take
the retained null direction $n$ perpendicular to $w$. In
[RelativeMotion](XuGap/RelativeMotion.lean)
**09cdc142bc96f439df2aa0af30524bd240ff828c**,
$a,e,b$ denote $a_n,a_w,b_{wn}$ at the indicated site.
With $t=\log r$, [SmearedPair](XuGap/SmearedPair.lean)
**8a06de985f06aab7b59c76f2c05896917cd23a23** uses the following
ordered words before the tested linear maps,
$$
 \begin{aligned}
 W_r &=a(x)\sigma(y)+\sigma(x)a(y),\\
 N_r &=\tfrac r2\big(e(x)\sigma(y)-\sigma(x)e(y)\big),\\
 M_r &=\tfrac r2\big(b(x)\sigma(y)-\sigma(x)b(y)
                 +e(x)a(y)+a(x)e(y)\big).
 \end{aligned}
$$
The reversed velocity and odd interchange give a plus on
$a(x)e(y)$. Centering removes every isolated $rb$ term.

For the rotated dotted charge $q$, $\partial_n S=q a_n$ uses a single odd
variation of the weight-$3/2$ descendant. With energy $E>0$,
transfer $\tau>0$ and $s=\tau/E$, scalar_divided costs
$4\sqrt E\,E^{5/2}s^{3/2}/\tau=4E^2\sqrt s$ times the patch
constant. The finite cover and centered sum in scalar_centered
give $E^2$ with geometric factor $1/(1-4^{-1/2})=2$.
The powers used for the other components are $5/2$ for both
one-form components and $3$ for the two-form. These are the
point estimates before multiplying, distinct from boost weights
$3/2,1/2,2$ along the offset-preserving boost.

PairScaling multiplies the individual fields in the original
algebra before read or lift. The powers are $3+2=5/2+5/2=5$
inside $M_r$ and $5/2+2=9/2$ inside $W_r$. The rescaled velocity
is $1/2$, so at every smear index the two outputs are exactly
$r^4 M_r$ and $r^{9/2} W_r$. No intermediate low-energy
projection occurs.

The motion, its two products and its limiting reads are tied by
[MotionLimit](XuGap/MotionLimit.lean)
**95e2176342d5a72ceac43f1f744bd763c32fb394**.
ScaledPairFrame.inside and endpt give the limits of these same
rescaled products as shell reads. The unscaled limits in exactPart
and far give a second computation of each limit. By uniqueness,
with all displayed fields tested on the chosen patch,
$$
 r^4(M_r)_\tau=\mathrm{shellRead}(\chi,srE,\mathrm{even}(t,rE)),
 \qquad
 R^{9/2}(W_R)_\tau=\mathrm{shellRead}(\chi,s,\mathrm{odd}(E)),
 \qquad R=E^{-1}.
$$
The rescaled field realizations and convergence are inputs.
Their quantitative shell decay is derived.

## 2. The expanding interval and the order of limits

Fix the compact test $\chi$ with $k\cdot n\ne0$ on its closed
support. The reciprocal test of TransferPatch.even_bound is
chosen once. The constant in the even bound is independent of
$t,E,s$ because ScaledPairFrame.fixed has one common frame
bound for $t>0$. For $0<E\le1$ and $0<t\le\log E^{-1}$,
$$
 0<rE\le1,\qquad
 \|(M_r)_\tau\|\le C r^{-4}(rE)^3\sqrt s
                  = C E^3\sqrt s\,e^{-t}.
$$
Consequently integration in $dt=dr/r$ costs at most
$CE^3\sqrt s$ since $\int_0^\infty e^{-t}\,dt=1$.
The exact finite integral of the majorant has factor $1-E$.
An uncanceled linear term would give
$\int_1^{E^{-1}}r^{-2}(rE)^3\,dr/r=E^2(1-E)$.

Write $P(E)$ for the physical timelike projection and $\Omega$
for the vacuum. At fixed $t>0$, the rescaled family uses
$P((rE)/r)=P(E)$. For each fixed $s>0$ in range,
$$
 \frac{\|P(E)(M_r)_\tau\Omega\|}{E^3}
 =r^{-1}\frac{\|P(E)r^4(M_r)_\tau\Omega\|}{(rE)^3}
 \longrightarrow 0 .
$$
This is the C5 limit at rescaled energy $rE$ with $r$ held fixed.
For every fixed $t>0$ the interval eventually contains $t$.
The exactPart RayLimit gives interval integrability. The bounded
vacuum evaluation commutes with the integral at each $E$.
After zero extension to the positive half-line, the projected
norm divided by $E^3$ is bounded by
$C\sqrt s\,\|\Omega\|e^{-t}$. Dominated convergence in
radial_integral_strict proves the strict integrated limit.
The lower endpoint is null for $dt$. The proof requires no
uniform strict limit as the separation increases.

## 3. Unit terms, endpoint and variation

The unit primitive $Z_{w,n}$ uses weight two on the same patch,
hence the same $E^3\sqrt s$ estimate and fixed-$s$ strict limit.
For each high-spin point term of $Y_>$, UnitTerms supplies an
odd frame of weight $j\ge3/2$ and the actual directional
derivative. [ShellDerivative](XuGap/ShellDerivative.lean)
**6ba4e02feac91fdb46e839baf8a7a0317fbf8f78** places
$k\cdot n$ on the fixed test and supplies $i\tau$.
The estimate for the finite sum follows from
$$
 \tau E^{j+1}s^{3/2}=E^{j+2}s^{5/2}
 \le E^{7/2}s^{5/2}.
$$
The finite expansion can use rotated extremal point components.
The weight assumption concerns the chosen terms of the expansion.

At the moving endpoint the rescaled energy is exactly one.
The uniform terminal odd frame gives
$$
 \|(W_R)_\tau\|\le C E^{9/2}s^{3/2},\qquad
 \frac{\|P(E)(W_R)_\tau\Omega\|}{E^{7/2}}
 \le C E s^{3/2}\|\Omega\|\longrightarrow0 .
$$
No C5 limit at a moving site is used. JointInterior.contract
and charge_actions supply projection contractivity and the two
charge actions from the band superalgebra. The rotated graded
variation has operator cost $4\sqrt E$ and projected vacuum
cost $2\sqrt E$, using vacuum annihilation and commutation with
the projection. The phase has modulus one.

For $0<s\le S$ with fixed upper bound $S$, weakening the two
higher powers of $s$ costs at most $\max(S,1)^2$ and
$\max(S,1)$ respectively. In Xu's notation the output
displacementError on this shell is
$$
 \left(q\left(Z_{w,n}+\int_1^{E^{-1}}M_r\,\frac{dr}{r}\right)
          +\partial_nY_>-W_{E^{-1}}\right)_\tau .
$$
The theorem displacement_remainder gives its operator norm
at most $CE^{7/2}\sqrt s$ with one constant and the norm of
its projected vacuum vector divided by $E^{7/2}$ tending to
zero at each fixed $s>0$ in range.

## 4. Matching the primitive

The two singleton offsets in ScaledPairFrame.key enter
[RootTest](XuGap/RootTest.lean)
**6262758747a2402cc15fb1d9b3dc0c9d94d6819e**
as $\pm\tau w/2$ on the rescaled test. On physical transfer
$k$ the root is $2v\cos(k\cdot w/2)$ at separation one.
The sign of the far term is negative. The unit identity hU
and the two singleton readings hx, hy are explicit hypotheses.

[RayGradient](XuGap/RayGradient.lean)
**f0f571f9bb738fa70d6101ca60ec434fd653c3d1**
matches both centered scalars, both displaced one-forms at
the selected spinor $z$, and the lift at every smear index.
It identifies the integrated word with the motion gradient.
Given the limits for every spinor, integratedPrimitive_linear
forms one complex linear map before evaluation,
$$
 z\longmapsto K_w(z)+\int_1^{E^{-1}}N_r(z)\,\frac{dr}{r}.
$$
ScaledPairFrame.rooted then estimates the rooted shell minus
the derivative of this very map at $z$. The derivative and
charge may depend on the retained direction. Sharing the
primitive across several directions requires using the same
$K$, RayGradient and limiting $N$ in their realizations.
Linearity for one such family cannot identify unrelated input
families.

## 5. Scope and checks

The conditional estimate uses the B6–B7 unit and motion data,
uniform separated-field frames from the C1–C4 setting and
fixed-frame C5 data. It does not assume either the integrated
bound or its strict remainder. A1, A2 and H1 still require the
common physical realization, including identification of the
scaled products with the regularized fields, uniform frame
bounds, unit decomposition, charge and derivative intertwinings,
and compatible primitives and tests across directions.
ShellEstimate.after_derivative counts the extra factors
$(sE)\sqrt E$ once the test is appropriate. Uniform gradient
elimination remains C7. Applying the B4 reciprocal to this family
of tests requires compatible estimates in the composed proof.
No real tensor, null exclusion, construction grade or mass-gap
decision follows from C6 alone.

I checked the proof tree and parent, the 17 modules, entry point,
three direct predecessor imports, nine package revisions in
[lake-manifest.json](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683** and the restrictions
in [verify.py](verify.py)
**1d32dea430aaa6ac8484e5054f7db54ebc799e51**.
I ran read_inputs and audit against the individual declaration
logs and matched all 60 reports to the successful displacement
build. The reported axioms lie in the allowed set of propext,
Classical.choice and Quot.sound. The clean Lean replays are
separate.

With seed 305122706, I evaluated both rescalings on 512 ordered
two-by-two integer matrix samples at square separations.
Doubling the velocity or omitting the centering of the two-form
terms failed all 512 tests. Reversing the sign of the last odd
product failed 511 and reversing the order of the first odd
product failed 502. I also checked 12,096 exact rational cases
of rescaled energy, ratio, majorant and endpoint powers. For
a fixed-separation decay factor $(rE)^m$ with integer $m$ from
two through nine the normalized radial integral is
$$
 \int_1^{E^{-1}}\frac{(rE)^m}{r}\,\frac{dr}{r}
 =\frac{E-E^m}{m-1}.
$$
The factor $(rE)^m$ is one at the moving endpoint, while the integral
tends to zero.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026, 17:43:32 UTC.
