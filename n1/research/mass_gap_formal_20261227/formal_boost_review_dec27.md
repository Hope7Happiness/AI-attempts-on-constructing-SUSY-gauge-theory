# Independent scope review of the boost and centering argument

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator.
OpenAI Codex GPT-6 /root authored the 26 modules.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I previously reviewed
[C1](formal_units_review_dec27.md)
**48cee4a8b4c238b6df3cc74f73a039287d0cafa5**,
[C2](formal_products_review_dec27.md)
**bdb971362cab942216243f256d430cbad3c373ad** and
[C3](formal_box_review_dec27.md)
**0e27c23b0bc82cf944251f88b1a783065f40d562**.

**C4 ACCEPT** in the conditional $SU(2)$ deduction.
Proof input **3bc10610386feb6aba0e2959893f00210db9c434**,
tree **f3e7ce97f10b6b420141ddc41a45b06324e6d285**,
parent **4389351951c3d0d7d885a6ddcad02f286ae80fcb**.
Frozen [rubric](rubric.tsv)
**82da808023e967273f0b10f2032060d2ddfa1826** and
[scope §4](README.md) at the proof input
**c6b499380ecef598137e291f1e4aeef5f406b861**.
[Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX lines 966–1005, 1706–1726 and 1769–1817, SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | Theorem reports |
|---|---|---:|
| [BoostGeometry](XuGap/BoostGeometry.lean) | d9e5641ddc364ce6191cd3d0b417be15bfc2bcc2 | 7 |
| [FiniteWaves](XuGap/FiniteWaves.lean) | 062b052e1dd911b144151274871a5ef4c7d27477 | 5 |
| [WavePlateau](XuGap/WavePlateau.lean) | 72efb253b6c6174c8404e72b6f4185c221576de9 | 1 |
| [BoostPatch](XuGap/BoostPatch.lean) | c9da003b93160ee1b6986a1fe27ebebfebf10f68 | 5 |
| [OddBoost](XuGap/OddBoost.lean) | 8629d6d11e6c31541f470a44f2ff6fa863118f1d | 3 |
| [KernelDivision](XuGap/KernelDivision.lean) | e944a66040ceec2bc3b838b0ecb256519e0284ba | 3 |
| [ShellDerivative](XuGap/ShellDerivative.lean) | 6ba4e02feac91fdb46e839baf8a7a0317fbf8f78 | 4 |
| [BandActions](XuGap/BandActions.lean) | 0f4fd76f9795a0edf216be69726545d5183f4d5c | 7 |
| [EvenBoost](XuGap/EvenBoost.lean) | 16a99589c38d2c6ee8d1aa8c3eb75ad8e1479bde | 4 |
| [SpinPolynomial](XuGap/SpinPolynomial.lean) | c3dac58ec8c63da95d049074a4d3779eb59f7f76 | 4 |
| [ExtremalSpan](XuGap/ExtremalSpan.lean) | d659eee6970914e7e32d32ad7316ed35559f4047 | 4 |
| [NullChart](XuGap/NullChart.lean) | e3bc25cb0311dfad2e1c076c184ecf80c2bc9170 | 5 |
| [Subdivision](XuGap/Subdivision.lean) | 59914d282cc5917da5b6d4e8bb89b17ab7b7bb8f | 5 |
| [AngularCover](XuGap/AngularCover.lean) | 107507385925f49360daccade8c2e56e1f3fa6e1 | 6 |
| [AngularBoost](XuGap/AngularBoost.lean) | d99af73438fa7c57bd7a3ca471b6e57bd76ff920 | 5 |
| [VacuumHull](XuGap/VacuumHull.lean) | a11ef7f4dac8e07bb91385b0cb20fbe2511ba6bf | 4 |
| [PointForm](XuGap/PointForm.lean) | 8d785e5e95382897b814b1ee3e93172c31d240b7 | 4 |
| [ExcludesConstant](XuGap/ExcludesConstant.lean) | eef3bf4bc567bb8615806fada4e72325ab6277b5 | 4 |
| [CenteredLocal](XuGap/CenteredLocal.lean) | ac036af4b1c7b7aa913dc1996cf5a61603902216 | 3 |
| [ShiftLimit](XuGap/ShiftLimit.lean) | 1c853b606b0644da790c8510d21937a90167c762 | 4 |
| [RecoverCentered](XuGap/RecoverCentered.lean) | 4370b270a2d4e81c63069d0aa94e7d378adfd415 | 4 |
| [TransferBand](XuGap/TransferBand.lean) | c40fbe7c289d44abd22c862e1b24dddad3a35b29 | 8 |
| [CenterSum](XuGap/CenterSum.lean) | 4f48f5c41464f26b1c230b7f3fa345db4414d4ae | 5 |
| [CenteredBoost](XuGap/CenteredBoost.lean) | 720dc558cfd04f844d07cf032f602c63ea0d710d | 3 |
| [InnerBoost](XuGap/InnerBoost.lean) | 16474409a208bbea21a2e08abbb4f0bf870ad1a0 | 3 |
| [SpinWeight](XuGap/SpinWeight.lean) | 0a57e533a83e5581ae5e1de1bb2d573def8242bf | 6 |
| [Entry point](XuGap.lean) | fdb208a79b86a8ab790beeaa36b07f321e78f2c4 | imports |

## 1. One orbit for both tests

At energy $0<E\le1$ the rapidity is $\eta=\log(1/E)$.
In the adapted frame, for transfer $k$, the boosted components satisfy
$$
 k'_0+k'_3=(k_0+k_3)/E,\qquad k'_0-k'_3=E(k_0-k_3).
$$
For each external momentum $p$ with $|p_3|\le p_0\le E$,
$$
 0\le p'_0=\frac{(E^{-1}+E)p_0+(E^{-1}-E)p_3}{2}
 \le p_0/E\le1.
$$
For a test $g$ supported in radius $R$ and transfer scale $\tau>0$,
[TransferPatch](XuGap/TransferPatch.lean)
**11849c8e682863a618d0182db0a812aa0d233867** and
[OffsetTransfer](XuGap/OffsetTransfer.lean)
**3a7c73fecfbd720e44180664274b92a14c1db008** give the Fourier
multiplier $g(k/\tau)$ using the translation $-2\pi x/\tau$.
Every active frequency therefore has $\|k\|\le R\tau$, unchanged
by the spatial isometry. The transverse widths are each
$R\tau$ and
$$
 |k'_3|\le\frac{(E^{-1}-E)|k_0|+(E^{-1}+E)|k_3|}{2}
 \le R\tau/E.
$$
The spatial multiplier is one there. BoostOrbit.insert uses the
same finite waves for the original translation and the boosted
spatial translation. The bound on each whole finite sum against
the integrable kernels justifies both norm limits by dominated
convergence. No absolute summability of the coefficients is used.

For a field of boost weight $j$, OddFrame.box uses
[OddBox](XuGap/OddBox.lean)
**6fd316d9b0f1b7f10ec7460ce1536121dd28f993**
with the time bump of radius at most $1/4$. Its constant $K$
includes the factor two for removing the time smear. The remaining
push is contractive and the inverse boost costs $e^{-j\eta}=E^j$.
Thus for the compressed odd orbit $A$,
$$
 \begin{aligned}
 \|\mathrm{shellRead}(g,\tau,A)\|
 &\le \|\mathcal F^{-1}g\|_1 K E^j
       \sqrt{(R\tau)^2R\tau/E}\\
 &=\|\mathcal F^{-1}g\|_1 K R^{3/2}E^{j+1}(\tau/E)^{3/2}.
 \end{aligned}
$$

## 2. Both charge orders

For the compressed physical charges $Q,\bar Q$ in the chosen
spin frame with translation generator $P$,
[ChargeBounds](XuGap/ChargeBounds.lean)
**5d67320dae17a63b0b42fe45444d91ac25a4a174** supplies
$$
 Q\bar Q+\bar Q Q=2P,\qquad \|Q\|,\|\bar Q\|\le2\sqrt E .
$$
ChargePush.inner applies the left and right intertwinings
separately to the high-band field. The factor $\sqrt E$ changes
$E^j$ to $E^{j+1/2}$ for both inner variations. BoostOrbit.map
transports the finite sums. This needs no multiplicativity of
the compressed push. Superalgebra.even_direction supplies the
directional data from these inputs and the two odd frames.

For an even $A$ with derivative $\partial_v A=i[P,A]$ in the
chosen null direction $v$, each variation carries the phase
$e^{i\pi/4}$ of [GradedVariation](XuGap/GradedVariation.lean)
**c0afdf9dbf882f65d2700f4b369f39c2835ddb2a**. Hence
$$
 i\big(\{Q,[\bar Q,A]\}+\{\bar Q,[Q,A]\}\big)
 =i[Q\bar Q+\bar Q Q,A]=2\partial_v A.
$$
For $k_\mu v^\mu\ne0$ on the closed support of $g$,
patch_divide gives a smooth compact $d$ supported there with
$d(k)k_\mu v^\mu=g(k)$. The inverse kernel has directional
derivative $2\pi i\mathcal F^{-1}g$. Integration by parts gives
$$
 -\frac{2\pi}{\tau}\mathrm{shellRead}(d,\tau,\partial_v A)
 =-2\pi i\,\mathrm{shellRead}(g,\tau,A).
$$
Each outer variation costs $4\sqrt E$. Summing the two bounds
and dividing by $2\tau$ gives
$$
 \|\mathrm{shellRead}(g,\tau,A)\|
 \le 4\|\mathcal F^{-1}d\|_1 K R^{3/2}
 \frac{\sqrt E}{\tau}E^{j+3/2}(\tau/E)^{3/2}
 =4\|\mathcal F^{-1}d\|_1 K R^{3/2}E^{j+1}\sqrt{\tau/E}.
$$

## 3. Angular uniformity

For spin coordinate $z\in\mathbb C$, the frame $(1,z)$ and
$(-\bar z,1)$ has determinant $1+|z|^2$ and boost eigenvalues
$e^{\eta/2},e^{-\eta/2}$. The dotted frame is conjugate.
Symmetric degrees $m,n$ give extremal weight $j=(m+n)/2$ in
dimensions $m+1,n+1$. Contracting with lower momentum components
gives the future null direction
$$
 v=\frac{(1+|z|^2,2\Re z,-2\Im z,1-|z|^2)}{1+|z|^2}.
$$
If the pairing vanished for $z=0,1,-1,i$, all four momentum
components would vanish. The admissible spin coordinates form a
nonempty open set for every nonzero transfer.

Any annihilating polynomial on $(z,\bar z)$ there vanishes on
the entire real chart by restriction to lines. For independent
$z,w$, continue the line with center $p=(z+\bar w)/2$ and
direction $q=(z-\bar w)/(2i)$ to parameter $i$. The arguments
become $(p+iq,\bar p+i\bar q)=(z,w)$. All coefficients vanish,
so extremal_finite supplies a basis in the admissible open set.

The finitely many nonvanishing conditions for each basis persist
in a neighborhood. On the compact support away from zero,
angular_cover selects finitely many such patches and bumps $b_i$.
At each point of that support some bump equals one. The ordered
pieces $b_i\prod_{h<i}(1-b_h)$ therefore sum to one, with their
closed supports inside the corresponding patches. The basis
coefficients, reciprocal tests and costs are fixed before $E,\tau$.
This gives odd_angular and even_angular for point tensors.
Separated products use only supplied eigencomponents for boosts
fixing their offsets.

## 4. Vacuum uniqueness and the shell sum

For a vector $v$ orthogonal to the vacuum $\Omega$, minimize
the norm on the closed real convex hull of its translates.
Every translation preserves norm and maps this hull into itself.
The unique minimizer is fixed and orthogonal to $\Omega$, hence
zero by vacuum uniqueness.

For a fixed bra $w$, suppose the matrix element along every fixed
translate of the spatial ray is eventually within $M$ of a scalar
$z$. Each finite convex combination $u$ of translates of $v$
uses a common sufficiently late point of the ray. Thus
$$
 |z|\le M+\|w\|\,\|u\|\quad\Longrightarrow\quad |z|\le M
$$
by closure at zero. This step needs no decay rate or uniform
onset in the translation.

For compact smears $B$, CenteredLocal assumes
$\langle\Omega,B(0)\Omega\rangle=0$, vacuum covariance and
eventual graded locality on the common domain. For a local word
$W$, commute $B$ through $W$ and move the adjoint of the twisted
word to the bra. The previous argument applies to $v=B(0)\Omega$.
With the smooth energy seminorms $p_r$ of
[EnergyDomain](XuGap/EnergyDomain.lean)
**a6db13ce2b00c39f2769d5c46939426a825f25f1**,
PointForm.bound gives $4C p_{m+2}(u)p_{m+2}(v)$ for the absolute
matrix element on smooth vectors $u,v$ at block growth order $m$
and constant $C$. The bound on each full interval sum contributes a factor of two. Approximation
of the ket in this seminorm and of the position kernel in $L^1$
extends the exclusion uniformly in translation. CenteredBand.realize
transfers it to all matrix elements of the compression.

Let $\chi$ be centerTest, equal to one through radius four and
zero from radius eight. TransferBand assumes bounded finite waves
of frequencies of norm at most $4E$ and contractive translations.
On these actual waves the first test at scale $E$ recovers $A(0)$.
The difference of tests at scales $\tau$ and $\tau/4$ is the test
with profile $\chi(k)-\chi(4k)$ at scale $\tau$. It vanishes
through radius one. At scale $E4^{-l}$, the successive differences
at every translation have norm at most $CE^{j+1}4^{-lq}$, where
$q=3/2$ for odd fields and $q=1/2$ for even fields.

For each translation $x$ the kernel shift $\tau x/(2\pi)$
tends to zero. For position kernel $f$ and shift $a$,
$$
 0\le |f(y+a)|+|f(y)|-|f(y+a)-f(y)|\le2|f(y)|.
$$
Dominated convergence and translation invariance of the integral
give the same norm limit at every fixed $x$. The geometric tail
then gives uniform convergence in $x$. CenteredBand.no_constant
forces each matrix element of the common limit to vanish.
CenteredBand.sum and uniform_centered give
$$
 \|A(0)\|\le\frac{CE^{j+1}}{1-4^{-q}}
 =\begin{cases}
   8CE^{j+1}/7 & \text{odd},\\
   2CE^{j+1} & \text{even}.
  \end{cases}
$$

## 5. Verification and scope

I checked every changed Lean blob, the imports, all nine package
revisions in the [manifest](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683** and the
[verifier](verify.py)
**1d32dea430aaa6ac8484e5054f7db54ebc799e51** restrictions.
All 116 theorem reports matched the declarations and successful
build log. The reported axioms lie in the allowed set of
propext, Classical.choice and Quot.sound. The clean Lean replay
is separate.

As exact finite controls, I checked 11,529 boost boxes on
integer transfers of norm at most four for reciprocal energies
one through nine. Keeping longitudinal width four failed in
5,152 cases. I also checked 729 forward-band pairs. In 15,625
graded three-by-three matrix cases both charge orders gave
the mixed commutator. Omitting either order failed in 13,056
cases for each omission.

For all 80 nonzero transfers with entries in $\{-1,0,1\}$ and
both degrees zero through four, the admissible Gaussian integer
chart points with coordinates from $-3$ to $3$ had full evaluation
rank in all 2,000 cases after reduction modulo 101 with $i$ sent
to 10. Replacing $\bar z$ by $z$ lost rank in all 1,280 cases
of positive degrees. I checked 5,130 finite telescoping identities
on a piecewise linear plateau with the same radii and 200 exact
geometric tails at ratios $1/8$ and $1/2$.

A1, A2 and H1 still require the common physical realization,
including the dense local words, compact smears, joint spectral
waves, alignment of spin and momentum frames, boost covariance,
charge intertwinings and uniform odd frames. C4 uses these inputs
to derive the estimates and remove the constant. The strict
timelike vacuum improvement at fixed positive relative transfer
belongs to C5. No lattice grade or mass-gap decision.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026, 16:04:30 UTC.
