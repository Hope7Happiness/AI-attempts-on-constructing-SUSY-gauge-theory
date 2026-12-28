# Independent review of gradient elimination on two real circles

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap. Li Botao, operator.
OpenAI Codex GPT-6 /root authored the 18 modules.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed the
[C5 timelike estimate](formal_timelike_review_dec27.md)
**e0cc845b8658755a67b8a5854e3b1dcdb55eb41f** and
[C6 displacement estimate](formal_displacement_review_dec27.md)
**2188a482124a45593f768c6d8ecc23da8924573c**.

**C7 ACCEPT** in the conditional two-site $SU(2)$ deduction.
Proof input **73218fa6f98f6e8c76782025a3400ad8f9e506af**,
tree **7b7388eda3c11c043531348de59b14825c21036a**,
parent **bf98aac1b5c48fb2550342c34fd0ada62658018c**.
Frozen [rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826** and
[scope §4](README.md) at the proof input
**808e35bd9a4790adfcadca87b461a8f2a7bfb998**.
[Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
Appendix C.3, TeX lines 1848–1889, §6 lines 957–1007 and
1044–1069, with conventions and identities in 699–711, 799–827,
905–918, 940–955 and 1515–1524.
SHA-256 **8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | Theorem reports |
|---|---|---:|
| [SpinRay](XuGap/SpinRay.lean) | cdc4d4f3363797b89878536303de19ddb6281588 | 7 |
| [PolePair](XuGap/PolePair.lean) | 57feed601d86a66dca07fd4082a653d1d286b597 | 6 |
| [PolarCircle](XuGap/PolarCircle.lean) | 499efae6ec01b45548af8a8e571fcba27ef1c2f5 | 5 |
| [PolarCover](XuGap/PolarCover.lean) | 1f1c40c577da7c2b929b05da331ac384a41ea110 | 5 |
| [TwoCircles](XuGap/TwoCircles.lean) | dc06b31a22ca787a3986475e7e15bfa27d046098 | 2 |
| [PolarBasis](XuGap/PolarBasis.lean) | 36220d86be600fedc7536a9faa24a9114e2f9bdc | 4 |
| [SpinTests](XuGap/SpinTests.lean) | fb41cab5f3670fe12af53d5e67b947efcadef275 | 6 |
| [CircleGradient](XuGap/CircleGradient.lean) | c1d5aa01b4001caddcb30de0c693783f043d6ccb | 6 |
| [PolarCurl](XuGap/PolarCurl.lean) | f50b7a7b2129a6aafe0db7dfc4b58b539aa5912e | 5 |
| [NestedShell](XuGap/NestedShell.lean) | 12a294cf4f24914df482ca7eac759b0bd902971d | 5 |
| [FixedInverse](XuGap/FixedInverse.lean) | d2a0b061d4113da32b13e75cd8b339499027d10c | 5 |
| [ShellQuotient](XuGap/ShellQuotient.lean) | fc6f67412c564b1d1c5dacd3edef166e03ba2dc3 | 6 |
| [RootRemoval](XuGap/RootRemoval.lean) | 1b7bb2e77a616b06b7742e8c48e39efa15e94e37 | 3 |
| [PolarRead](XuGap/PolarRead.lean) | 434119f7e97b3ce334c1888c6aafa69dfc95543c | 4 |
| [RayScale](XuGap/RayScale.lean) | e87d7d0669a8558e3cc8cad6e1d381141e1a187a | 6 |
| [RootedGradient](XuGap/RootedGradient.lean) | c39928d8a511b5289c34a334f7154d79fa1ace37 | 2 |
| [CircleMotion](XuGap/CircleMotion.lean) | ebe95ee522ba5dca2429b6f73b0c54ae8700f601 | 2 |
| [CurlBound](XuGap/CurlBound.lean) | b82d5db0a14184889b43240bfe2e72f11e23758d | 4 |
| [Entry point](XuGap.lean) | bfd3a86a5616f00b786cd801feadb0c9d4eb25bd | imports |

Direct predecessor imports are
[RootedBound](XuGap/RootedBound.lean)
**278de83ed820e068237b84a19eb6f4a2ecd2a66b** and
[SpinWeight](XuGap/SpinWeight.lean)
**0a57e533a83e5581ae5e1de1bb2d573def8242bf**.

## 1. Admissible directions for all nonzero transfers

For lower momentum components $k_\mu$, the undotted spinor $u$
and dotted spinor $z$, the tested bilinear form uses
[Superalgebra](XuGap/Superalgebra.lean)
**8cc14b81903cf99fe85c7baf9abdfcb4b241f8db**,
$$
 k(u,z)=u^t
 \begin{pmatrix}
 k_0+k_3&k_1-i k_2\\
 k_1+i k_2&k_0-k_3
 \end{pmatrix}z.
$$
At $z=\bar u$ this equals $k_\mu n^\mu$ for the future null
ray with time entry $|u_0|^2+|u_1|^2$ and spatial entries
$2\Re(u_1\bar u_0),-2\Im(u_1\bar u_0),|u_0|^2-|u_1|^2$.
These spinor subscripts label Lean components.
Rescaling $u$ by the positive inverse square root of the time
entry normalizes the ray. The symbol scales quadratically,
the dotted primitive linearly and the measured field cubically.
Hence ray_scale_cancel loses no factor.

Write $p=(1,\zeta)$ and $q=(-\bar\zeta,1)$ for the two pole
spinors. Their null rays have opposite spatial parts.
If one pole failed for each $\zeta=0,1,i$, then
$|k_1|=|k_2|=|k_3|=|k_0|$. Failure at $\zeta=2$ would require
$|4k_1-3k_3|=5|k_0|$. The left side is either $|k_0|$ or
$7|k_0|$, forcing $k=0$. Thus pole_exists also covers rank one.

For small fixed $t>0$ the four additional spinors
$p\pm t q,p\pm it q$ remain admissible by continuity.
For either $\lambda=t$ or $\lambda=it$ the unit real normal $w$
to the rays of $p,q,p+\lambda q$ exists by dimension. The pole
sum forces $w^0=0$. The two rays of $p\pm\lambda q$ sum to twice
the ray of $p$ plus $2|\lambda|^2$ times the ray of $q$.
Thus both lie on the same circle perpendicular to $w$.

For the rank-one transfer $(1,0,0,1)$ choose $\zeta=1$, $t=1/2$.
Both pole pairings are two. The other four pairings are
$2|1-\lambda|^2$, equal to $1/2,9/2,5/2,5/2$ in the order
$+t,-t,+it,-it$. In general all six nonvanishing conditions
are open. [Subdivision](XuGap/Subdivision.lean)
**59914d282cc5917da5b6d4e8bb89b17ab7b7bb8f**
gives a finite smooth subdivision of every fixed compact
shell test whose closed support avoids zero. Each piece has
closed support inside one frame region, independent of the
energy and relative transfer.

## 2. A fixed physical inverse and the two estimates

For the scalar vacuum value $v\ne0$ and unit spatial offset $w$,
[SimpleRoot](XuGap/SimpleRoot.lean)
**85b4c2df3b85de5e8b19585151f783492f34d29e** gives
$$
 L_w(k)=2v\cos(k\cdot w/2),\qquad
 |L_w(k)|\ge 7|v|/4\quad\text{for }|k\cdot w|\le1 .
$$
The plateau is one through radius $1/2$ and supported in the
unit ball. Its division by $L_w$ in
[RootTest](XuGap/RootTest.lean)
**6262758747a2402cc15fb1d9b3dc0c9d94d6819e** gives one smooth
compact test $d$ for the whole circle. For energy $0<E\le1/8$,
[TransferBand](XuGap/TransferBand.lean)
**c40fbe7c289d44abd22c862e1b24dddad3a35b29**
has frequencies $\|k\|\le4E\le1/2$. With relative transfer
$s>0$ and $\tau=sE$ the two tests at scales $\tau$ and one give
$$
 d(k)\,2v\cos\big((k/\tau)\cdot(\tau w)/2\big)\,\chi(k/\tau)
 =\chi(k/\tau).
$$
NestedShell proves this multiplier composition on the orbit by
two bounded finite-wave limits. The first tested translates
have a common bound given by the original wave bound times the
inverse kernel's integral norm. This justifies the second limit.

For the timelike projection $P(E)$ and vacuum $\Omega$,
ShellTranslations assumes contractions in operator norm and
on $X\mapsto\|P(E)X\Omega\|$. Smoothing by $d$ therefore
costs at most the integral norm of its inverse kernel in both.
For $0<s\le S$ with $S$ fixed, equality of two shell classes
at exponents $7/2,1/2$ means their difference $X$ satisfies
$$
 \|X(E,s)\|\le C E^{7/2}\sqrt s,\qquad
 \lim_{E\downarrow0}\frac{\|P(E)X(E,s)\Omega\|}{E^{7/2}}=0
 \quad\text{at fixed }s .
$$
The first constant is uniform in both variables. The algebraic
quotient uses precisely this submodule after restricting energy
to $E\le1/8$. It involves no closure of the error space.

## 3. Recovery on the tests

CircleData fixes a linear primitive for each $w$ before the
spinor and test are chosen. CircleMotion.primitive identifies
its tested value with the C6 integrated primitive. The
generator identity and [ShellDerivative](XuGap/ShellDerivative.lean)
**6ba4e02feac91fdb46e839baf8a7a0317fbf8f78** put $k(u,\bar u)$
on the rescaled test and give the factor $i\tau$. Here and
below $k$ in a test symbol denotes the test variable.
The C6 rooted estimate, physical inverse and homogeneity yield
the following equality in the quotient. Write $A_\chi$ for
the tested spin form and $G_w$ for the resulting smoothed
gradient functional, including $i\tau$,
$$
 A_\chi(u,\bar u,\bar u)=G_w(\bar u)\big(\chi\,k(u,\bar u)\big).
$$
The same $G_w$ works for all admissible directions on that
circle. No size bound on the primitive is used.

At either common pole $p$, testing with
$\chi\,k(u,z)/k(p,\bar p)$ gives
$$
 A_{\chi\,k(u,z)/k(p,\bar p)}(p,\bar p,\bar p)
 =G_w(\bar p)\big(\chi\,k(u,z)\big).
$$
The identical formula holds at $q$. The reciprocal is smooth
on the support and multiplication never enlarges it.
The left sides are common to both circles. Since $\bar p,\bar q$
are a basis with determinant $1+|\zeta|^2$, their two readings
determine the gradient at every dotted argument on this patch,
even if the original primitives differed.

Subtract this interpolated form from $A_\chi$ and call the
residual $B$. The two pole values vanish. Write
$X=B(p,\bar p,\bar q)+B(p,\bar q,\bar p)$ and
$Z=B(q,\bar p,\bar q)+B(q,\bar q,\bar p)$ for its mixed terms.
Evaluation at $p+\lambda q$ gives
$$
 0=\lambda B(q,\bar p,\bar p)+\bar\lambda X
      +\bar\lambda^2 B(p,\bar q,\bar q)+|\lambda|^2 Z .
$$
Adding and subtracting the equations for each opposite pair gives
$$
 \begin{aligned}
 \lambda=\pm t&\Longrightarrow\quad B(q,\bar p,\bar p)+X=0,\quad B(p,\bar q,\bar q)+Z=0,\\
 \lambda=\pm it&\Longrightarrow\quad B(q,\bar p,\bar p)-X=0,\quad B(p,\bar q,\bar q)-Z=0.
 \end{aligned}
$$
Thus $B(u,z,z)=0$ for all spinors. This recovers the diagonal
without imposing symmetry on the dotted slots. All operations
are valid in a complex module.

At each pole the two curl tests reduce to the identical product
$\chi\,k(u,z)k(y,z)/k(p,\bar p)$ for undotted arguments $u,y$.
Their difference vanishes in the quotient, and the finite
subdivision sums back to the original test. This proves the
conclusion of Appendix C.3 using six distinct real samples, with
no inverse invariant mass and no pointwise assumption on the
spectral distribution.

## 4. Curl, variations and scope

The actual curl is $i\tau$ times the difference
$$
 A_{\chi\,k(u,z)}(y,z,z)-A_{\chi\,k(y,z)}(u,z,z)
$$
before passing to classes. Taking the two coordinate spinors in
Lean order $1,0$ and dotted component $0$ gives
$\partial_{1\,0}a_{0\,0}-\partial_{0\,0}a_{1\,0}$, the sign of
[FirstDescent](XuGap/FirstDescent.lean)
**1ca39776534a6bf7564e3a94b11e1be9bd71da9c**.
The curl has exponents $9/2,3/2$. For either band charge the
rotated variation costs $4\sqrt E$ on operators and at most
$2\sqrt E$ on projected vacuum vectors by annihilation and
commutation. Hence
$$
 E^{7/2}s^{1/2}(sE)\sqrt E=E^5s^{3/2}.
$$
JointInterior.curl_action and lowShell_estimates give the
operator bound through $E=1/8$ and the strict projected vacuum
limit after division by $E^5$ for each fixed $s>0$ in range.

A1, A2 and H1 still require a common continuum realization
of the compressed spinor, translated orbits, transfer waves,
charges, C6 product data and unfiltered circle primitives.
The C7 result assumes this compatibility, including the
projection and translation bounds. It proves the elimination.
Both charge choices on the given field are covered. Applying
the estimate to an adjoint field requires its corresponding
data. The real tensor and exclusion of null spectral contributions
belong to D1 and D2. No construction grade or mass-gap decision.

## 5. Checks

I matched the proof tree, parent, 18 modules, entry import,
two direct predecessors, nine package revisions in
[lake-manifest.json](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683** and the restrictions
of [verify.py](verify.py)
**1d32dea430aaa6ac8484e5054f7db54ebc799e51**.
I ran read_inputs and audit on the individual logs. All 83
theorem reports matched the declarations and the successful
gradient build. Reported axioms were within propext,
Classical.choice and Quot.sound. The clean Lean replays are
separate.

For all 14,640 nonzero integer transfers with components from
$-5$ to $5$, I checked the Pauli identity and selected admissible
samples from the four pole choices and $t=2^{-j}$ for integers
$j$ from zero through five. There were 156 rank-one and 14,484
rank-two transfers. In 80 cases the first three pole choices
all failed. On each of the 24 candidate frames the six field
evaluations had rank six and replacing the conjugate spinor by
the same spinor gave rank four. On every selected frame the
eight equations, counting both shared poles on each circle,
had rank eight in the six field and four primitive coefficients.
These rank checks used reduction modulo 65537 with $i$ sent to
256. I also checked 972 rational combinations of energy, relative
transfer and frequency for the physical pairing and squared
power identity. Omitting the scale on the offset changed the
pairing in 864 cases.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026, 18:15:57 UTC.
