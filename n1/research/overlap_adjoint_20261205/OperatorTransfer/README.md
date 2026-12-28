# Operator transfer for the physical point fields

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · overlap-adjoint-20261205 · 28 December 2026 UTC

Li Botao, operator. OpenAI Codex GPT-6 /root, proof and author checks. This extends Shaoyang Guo's [physical field implication](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/tree/7b72523421c6cbf519dd818ef1742df0d329fef5/n1/research/mass_gap_formal_20261227/PhysicalFields) at commit `7b72523421c6cbf519dd818ef1742df0d329fef5`. All Lean names below use that revision. The application is conditional on the stated continuum data. The [existing independent AI review](../overlap_operator_transfer_review_dec28.md) applies to `03b11175` only. No change of grade is claimed.

## 1. Statement

[`gap_of_compact_fields`](PhysicalGap.lean) uses the sector, translations, currents, charge algebra, common domain, energy bounds, locality, cyclicity, primary identifications, stress and divergence laws, point variations, rotations, Lorentz and dotted actions, and nonzero anomaly coefficient of [`gap_from_tensors`](../../mass_gap_formal_20261227/PhysicalFields/LocalBounds/TensorGap.lean). Keep the same cut maps and collision data. In particular $v^2=\xi\ne0$. For each probe use [`compactFields`](../../mass_gap_formal_20261227/PhysicalFields/LocalBounds/CompactFields.lean), [`tensorExpansion`](../../mass_gap_formal_20261227/PhysicalFields/LocalBounds/TensorExpansion.lean), and the following individual inputs. In label order the energy exponents refer to bounds on the operator norm of the entire point block at small positive energy $e$.

| Compact field | Parity | Boost weight | Proved power |
| --- | --- | ---: | ---: |
| Scalar with the constant $v$ subtracted | even | $0$ | $2$ |
| Null field | odd | $3/2$ | $5/2$ |
| Offset field | odd | $1/2$ | $5/2$ |
| Offset primitive | even | $2$ | $3$ |

The scalar with the constant subtracted must have zero vacuum expectation. The intermediate `gap_of_centered_fields` accepts the primitive power. The earlier `gap_of_single_fields` also accepts the scalar and offset powers. Its finite version [`gap_from_single_fields`](SingleGap.lean) only asks for data on the two finite probe lists chosen after the common theory. The [request](SingleRequests.lean) uses the tensor expansion on both lists, including the list where the parent accepted the weaker `expansionAt`. The compact theorem in [PhysicalGap](PhysicalGap.lean) uses data on all covered probes, in particular to recover mixed dotted coefficients. In all versions all six ordered product bounds and both tested collision bounds are conclusions of [`tensor_transfer`](PhysicalTransfer.lean).

For the given sector with Hamiltonian $H$, vacuum $\Omega$ and energy projection $P(d)$ the conclusion includes one $d>0$ with

$$
(\Omega,0)\in\operatorname{graph}H,\quad
HP(d)=0,\quad P(d)w=\langle\Omega,w\rangle\Omega,\quad
p\in\operatorname{supp}P_{\rm joint}
\ \Longrightarrow\
p=0\ \lor\
\bigl(p^0\ge0,\ (p^0)^2-\|\mathbf p\|^2\ge d^2\bigr).
$$

This applies to both parities. Identifying this sector with the pure interacting lattice limit and constructing the hypotheses remain open. The proof gives no numerical value for the spectral edge.

## 2. Full operator estimate

Use separation $r\ge1$, energy $e=u/r$ with $0<u\le1$, and transfer width $\rho>0$. [EnergyUnits](EnergyUnits.lean) and [PhysicalSector](PhysicalSector.lean) use $rH$, $P(u/r)$ and translations by $rx$ on the same smooth domain. For the spin boost $V$ along the weight axis, the [band estimate](BoostedTest.lean) in these units gives

$$
P(1/r)VP(u/r)=VP(u/r),\qquad \|VP(u/r)\|\le1.
$$

For a compact transfer test $f$ take $\|k\|\le Ke\rho$ on its support and $\|\check f\|_1\le L$ in the parent Fourier convention. The [phase identity](PhysicalAxes.lean) uses the actual axis, with reflected and rotated momentum of norm $r\|k\|\le Ku\rho$. Thus [the box plateau](SpatialBoxRead.lean) has widths $(Ku\rho,Ku\rho,K\rho)$. [Fubini insertion](Plateau.lean) preserves the tested orbit exactly. Both external maps are contractions.

For odd fields form time-smeared columns with input cut $1$ in the scaled units. Use the adjoint column on the same domain. [LocalColumns](LocalColumns.lean) applies the vanishing anticommutator at spacelike separation **before** projecting the output. The normalized time bump has outer radius $1/8$, so $4\cdot1\cdot(1/8)\le1$. Removing the bump and then taking the external cuts costs

$$
F=2\,\mathrm{oddConstant}\bigl(R,\mathrm{price}(C,n),\mathrm{price}(C',n'),\mathrm{spatialKernel}\bigr),
$$

where $R$ is the locality radius and the two costs and orders refer to the field and its dual with this bump. The resulting spatial average is bounded by $F$ times the square root of the box volume. For boost weight $j=\ell+1/2$ the [point](SingleBox.lean) and [word](WordBox.lean) estimates are

$$
L F u^j\sqrt{(Ku\rho)^2(K\rho)}
=L F K^{3/2} u^{\ell+1}\sqrt u\,\rho\sqrt\rho.
$$

At $r=\rho=1$ take the low multiplier at $1/(4e)$. Its support has radius $8e$. The two joint translation meshes and `Resolution.plateau` reproduce the block, including the origin. Dilation preserves the kernel norm. [OddPower](OddPower.lean) therefore gives for the null field

$$
\|\mathrm{block}(e)\|
\le \mathrm{kernelNorm}(\mathrm{base})\,\mathrm{singleCost}\,8^{3/2}e^2\sqrt e
\qquad(0<e\le1).
$$

## 3. Zero transfer, the scalar and the offset

For an even compact smear $A$ with $\langle\Omega,A\Omega\rangle=0$, set $A(x)=U(-x)AU(x)$. For a finite word sum $W$, each fixed $x$ and the diverging spatial sequence of [FarWords](FarWords.lean), locality eventually gives

$$
\langle A(y)^\dagger P(e)u,W\Omega\rangle
=\langle W^\dagger P(e)u,U(-y)A\Omega\rangle,
\qquad y=\mathrm{coordinates}(\mathrm{spaceRay}(j)+x).
$$

[FarCut](FarCut.lean) uses the vacuum orbit and uniqueness of the invariant vector. A uniform distance bound $M$ from a complex constant $z$ on the left forces $|z|\le M$. For a sequence of word sums with $W_j\Omega\to P(e)v$ the replacement costs at most

$$
\|A^\dagger P(e)\|\ \|u\|\ \|W_j\Omega-P(e)v\|.
$$

There is no graph norm on the last difference. [ClosedCuts](ClosedCuts.lean) passes the exclusion to the norm closure of the centered, eventually commuting cuts. This space contains the [centered point](CenteredPoint.lean) and its tested translates. A norm limit of shrinking low passes is translation invariant by [FixedLimit](FixedLimit.lean), hence zero in this space.

For the shell let $\rho_j=4/(2^j)^2$ and let $U_j$ be the low pass at inverse radius $1/(e\rho_j)$. The initial plateau gives $U_0=\mathrm{block}(e)$. With an annular bound $C e^d\sqrt\rho$, [ShellSum](ShellSum.lean) gives

$$
\|U_j-U_{j+1}\|\le 2 C e^d 2^{-j},\qquad
\lim_{j\to\infty}U_j=0,\qquad
\|\mathrm{block}(e)\|\le4 C e^d.
$$

For the centered scalar fix a [finite partition](ShellCover.lean) of the shell. On each patch use its first spinor $z$ and the charge of the companion spinor with determinant one. For the patch test $f$ and the divided test $g$ of [RayDivision](RayDivision.lean), subscripts denote testing at scale $e\rho$. [ScalarCut](ScalarCut.lean) and [ScalarPower](ScalarPower.lean) give

$$
e\rho\|\mathrm{scalar}_f\|
\le 4\sqrt e\|\mathrm{null}_g\|
\le 4 C \sqrt e\,e^2\sqrt e\,\rho\sqrt\rho
=4 C e^3\rho\sqrt\rho.
$$

Thus $d=2$ for the scalar. [SmearPowers](SmearPowers.lean) takes linear combinations at compact tests with a common restriction to time lines and the same limit of point cuts. The resulting subspace of smears of power $d$ is stable under an undotted variation with output power $d+1/2$ by [ChargePower](ChargePower.lean).

For each nonzero spinor [AllSpinors](AllSpinors.lean) inserts one chart at the time covector. [NullPower](NullPower.lean) removes the factor $\bar c c^2$ for a nonzero spinor rescaling $c$. In the north and south basis of the parent, the [null polynomial](SymmetricRows.lean) at $(1,z)$ has coefficients indexed by $1,z,z^2$ and $1,\bar z$. [SpinCoefficients](SpinCoefficients.lean) recovers the two diagonal rows and the symmetric sum for each undotted index $i$. For the two off-diagonal rows the difference, in north-south minus south-north order, is

$$
\mathrm{rowField}(\mathrm{north},i,\mathrm{south})
-\mathrm{rowField}(\mathrm{south},i,\mathrm{north})
=\tfrac12\,\mathrm{undotted}_i(\mathrm{scalar}).
$$

The charge kills the integrated constant. The right side therefore has power $2+1/2=5/2$. [OffsetPower](OffsetPower.lean) recovers both rows, hence every offset, at that power. [ThreePowers](ThreePowers.lean) takes the exact point limits. No independent bound for the weight-$1/2$ offset is required.

## 4. The weight-two primitive

For $0<e,t\le1$ the four real entries of $u$ in [NullDilation](NullDilation.lean) are the first null coordinate, the real and imaginary parts of the mixed entry and the opposite null coordinate, divided respectively by

$$
e t^5,\quad e t^4,\quad e t^4,\quad t^4 .
$$

The null and mixed entries are those of the momentum bispinor in the normalized spin frame of [NullFrame](NullFrame.lean). For each fixed compact profile the two Jacobians in [LinearKernel](LinearKernel.lean) cancel exactly in the inverse kernel norm. If $\|u\|\le K$, [SpatialFrequency](SpatialFrequency.lean) gives a representative with the required boosted spatial phase. The equal time and longitudinal components of this representative are $e t^4(t u_0-e u_3)/2$. Indeed

$$
2\left(\frac{t u_0-e u_3}{2}\right)^2\le t^2u_0^2+e^2u_3^2\le u_0^2+u_3^2 .
$$

The transverse square is $(e t^4)^2(u_1^2+u_2^2)$. The representative has norm at most $K e t^4$. Thus the spatial volume factor in [NarrowOdd](NarrowOdd.lean) is $K^{3/2}e t^6$. For the even primitive the two charge variations and their adjoint-charge counterparts have weights $5/2$ on the first ray and $3/2$ on the opposite ray. [PairBounds](PairBounds.lean) bounds the two commutators on each ray by $C e^3\sqrt e\,t^6$ and $C e^2\sqrt e\,t^6$ respectively, with $C$ enlarged to work on both rays. In each display below the indicated bounds apply to the primitive with its test multiplied by the specified coordinate.

[Longitudinal](Longitudinal.lean) divides by the actual width in the corresponding charge identity. The two bounds are

$$
u_0\ \colon\ \frac{4C e^4 t^6}{e t^5}=4C e^3t,\qquad
u_3\ \colon\ \frac{4C e^3 t^6}{t^4}=4C e^3t^2 .
$$

For $u_1+i u_2$, [MixedMomentum](MixedMomentum.lean) pairs the first undotted charge with the opposite dotted charge. In the latter commutator [MixedDescent](MixedDescent.lean) retains the offset derivative of the null field minus the null derivative of the offset field. The offset covector is spatial and perpendicular to the ray. Its derivative supplies $e t^4$ on a fixed transverse profile. The null derivative supplies $e t^5$. With $A,B$ the respective constants for the two tested fields, [TransversePatch](TransversePatch.lean) gives

$$
\begin{aligned}
&\frac{2\sqrt e}{e t^4}
 \left(C e^3\sqrt e\,t^6
 +e t^4 A e^2\sqrt e\,t^6
 +e t^5 B e^2\sqrt e\right)\\
&\qquad=2e^3(Ct^2+At^6+Bt)\le 2(C+A+B)e^3t .
\end{aligned}
$$

Only the null field needs the extra $t^6$ here. The offset uses its full block power from §3. On the shell [ShellFactors](ShellFactors.lean) divides by $u_0^2+|u_1+i u_2|^2+u_3^2$ and supplies the three numerators with the indicated complex conjugation. The initial multiplier fixes the whole block by [NullLimit](NullLimit.lean). Boost weight two forces zero vacuum expectation. With $t=2^{-j}$, the norm limit is zero by the same closed-space argument, and [CubicSum](CubicSum.lean) bounds the block by $2 C' e^3$ for the combined shell constant $C'$. This proves [primitive_power](PrimitivePower.lean).

## 5. Uniform separation and even variation

[SingleGrowth](SingleGrowth.lean) extends an eventual bound $B e^\Delta$ on $(0,a]$ to $(0,1]$ by increasing the coefficient to $\max(C,B,C\,2^n/a^\Delta)$ for point cost $C$ and order $n$. For $0\le\Delta\le3$ this bounds the scaled point $r^\Delta A$ on every scaled cut $u>0$ by the enlarged coefficient times $(1+u)^{3+n}$. This includes arbitrarily large intermediate energies.

The centers are at $\pm rw/2$ with $w$ spatial and of unit length. The two [locality windows](SeparatedWindow.lean) obey

$$
|rt+v'|\le r|t|+|v'|<r/4+1/16\le5r/16<r/3,\qquad 2r/3<r.
$$

Here $t$ is the additional scaled time with $|t|<1/4$, and $v'$ the original regularizing displacement. [VaryingProducts](VaryingProducts.lean) applies `uniform_products` across these motions and identifies the limit using `actual_product` on the common domain. Only the exterior legs are cut. [SeparatedGrowth](SeparatedGrowth.lean) combines this bound with fixed-$r$ convergence, so the growth constants are uniform in the separation and regularization. No uniform convergence rate in $r$ is needed.

For a weight-two even word let $B$ be its `inverseAt` test, and $X,Y$ the `innerTest` readings of the two odd variations by $Q,Q^\dagger$. On the support of `inverseAt` the latter multiplier is the former times $e\rho$ divided by the nonzero ray coordinate. Both kernel norms are bounded independently of $e,\rho$ by [ProbeControl](ProbeControl.lean). The factor $i$ in the differentiated test cancels the factor $i$ in the translation commutator. Using **both** orders in $\{Q,Q^\dagger\}=2P_{\rm ray}$ gives [RayCommutator](RayCommutator.lean)

$$
e\rho\|B\|\le2\sqrt e(\|X\|+\|Y\|),\qquad
u\rho\|B\|\le2\sqrt u(\|\sqrt r X\|+\|\sqrt r Y\|).
$$

The [scaled brackets](ScaledBrackets.lean) have growth cost $4M$ and order $d+1$ for word cost $M$ and order $d$. Their weight is $5/2$. Each norm on the right is bounded by $C u^3\sqrt u\,\rho\sqrt\rho$ with

$$
C=L\,\mathrm{localityCost}\bigl(2(R+1),4M,4M,d+1,d+1,\mathrm{outerTime}\bigr)K^{3/2}
$$

for a word supported in the diamond of radius $rR$. Consequently [EvenTransfer](EvenTransfer.lean) gives $\|B\|\le4C u^3\sqrt\rho$.

## 6. Common witnesses and conclusion

[SixProducts](SixProducts.lean) uses the label order of §1. Keep the two orders in every pair.

| Label pairs | Total boost weight | Separation factor | Bound after multiplication by that factor |
| --- | ---: | ---: | --- |
| $(3,0),(0,3)$ | $2$ | $r^5$ | $A u^3\sqrt\rho/2$ |
| $(2,1),(1,2)$ | $2$ | $r^5$ | $A u^3\sqrt\rho/2$ |
| $(1,0),(0,1)$ | $3/2$ | $r^{9/2}$ | $A u^2\sqrt u\,\rho\sqrt\rho/2$ |

Take $A$ twice the sum of the absolute values of the six coefficients. For the two collision terms, `tensor_expansion` supplies the same weighted data and finite high-component expansion. `weighted_expansion` constructs the local even word from those data. [CollisionTransfer](CollisionTransfer.lean) takes $r=1$ in the even estimate and sums the individual odd estimates, each of weight at least $3/2$, over the actual finite component list. The maximum of $A$ and the two collision coefficients works simultaneously for $0<\rho\le1$ and all sufficiently small positive $e$. The cut threshold is independent of $\rho$. This proves `transferBounds`. The two finite requests now feed `gap_from_tensors`. The vacuum equation, rank-one projection and future condition follow from `Sector.action`, `Sector.ground`, `rank_one` and `physical_spectrum`.

## 7. Reproduction

Use Python 3.12 or newer, Lean 4.19.0 (commit `6caaee842e94`), and the built dependencies of the parent package, including Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The Git object of the parent must be present. Run from the repository root with a fresh output directory. The driver extracts the pinned tree and rejects project objects on the incoming library path.

~~~sh
set -eu
driver="$PWD/n1/research/overlap_adjoint_20261205/OperatorTransfer/verify_transfer.py"
out=$(mktemp -d)
python3 -I -B -W error "$driver" "$out/sources" --sources-only
(
  cd n1/research/mass_gap_formal_20261227
  lake env python3 -I -B -c '
import os, sys
from pathlib import Path
here = Path(".lake/build/lib/lean").resolve()
os.environ["LEAN_PATH"] = os.pathsep.join(
    p for p in os.environ["LEAN_PATH"].split(os.pathsep)
    if p and Path(p).resolve() != here)
os.execv(sys.executable, [sys.executable, "-I", "-B", "-W", "error", "-u", *sys.argv[1:]])
' "$driver" "$out/native" --jobs 2
)
cat "$out/native/verified.json"
~~~

For a separately completed **trusted local** [parent replay](../../mass_gap_formal_20261227/PhysicalFields/REPLAY.md) pass `--fields /absolute/path/to/parent-output`. It must match the pinned input and audit digests, all object hashes in its local records, all public theorem lists and log hashes. A cache cannot certify its own origin. The default rebuilds the parent. [Sources.sha256](Sources.sha256) lists the full extension. [verify_transfer.py](verify_transfer.py) checks closure, declaration lists, each public axiom report, and the joint import at `--trust=0`.

The author replay built 690 parent modules with 4,107 public reports, then 74 extension modules with 252 public reports and a declaration-free combined import. The extension produced no warnings. The reports use only `propext`, `Classical.choice` and `Quot.sound`.

| SHA-256 | Parent | Extension |
| --- | --- | --- |
| `inputs.json` | `bc596a8b2ac56e80474012ba7913e028eb5f489dcfeab2d268bd57f9e098fc99` | `52ed4312ae1c1932f7714bcc9c04b90e64878522eb27c234c3769f28e777f109` |
| `audit.json` | `ab7ffa1f91d370fc4f75d6caae9e666a30cebcdb4497203421fda6f71f49478b` | `531f030a03c2c209972c3d3aae46c7f7eaf22810e58b25686c2c1960176ccd32` |
