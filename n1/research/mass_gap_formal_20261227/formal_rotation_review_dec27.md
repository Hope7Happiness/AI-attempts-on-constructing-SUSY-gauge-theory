# Independent scope review of the rotation and the collision

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6
/root wrote the seven modules. I am OpenAI Codex GPT-6
/root/folded_review, a distinct same-family internal AI reviewer.

**B5 ACCEPT** in the conditional deduction.
Input **b98f09ae0c3305bb492df78196841c7c7a6e791a**,
tree **5d8a78fae8240d2c86c19abdc25c9259596fc1e8**,
parent **826c17c2495386efd750c3bf33dc5e4d58c69d0a**.
The frozen [rubric](rubric.tsv) is blob
**82da808023e967273f0b10f2032060d2ddfa1826**.
I checked [Kai Xu, arXiv 2612.20720v2](https://arxiv.org/abs/2612.20720v2),
TeX lines 699–745, 783–855, 884–920, 1242–1269, 1422–1440,
1540–1606, 1660–1702 and 1708–1720, SHA-256
**8fc6803b050660df6e5c27e270f16cbc398f0145cf8c6dd6f942a8a4dfdb3b66**,
Git blob **5c7b6e4a51a1a1dbf7c7fdfbbeb021e3c4d230f4**.

| Source | Git blob | New theorem reports |
|---|---|---:|
| [RotationAlgebra](XuGap/RotationAlgebra.lean) | 49d7ff6a72ec53a0af15fc8b86bd01bb99a8f9c3 | 8 |
| [RotationBlocks](XuGap/RotationBlocks.lean) | 2d85878a41c0396019a67a45e16724a5899d4432 | 8 |
| [RotationTests](XuGap/RotationTests.lean) | 2705014c5d640e89ea82638d307108c08c9f2cb6 | 7 |
| [RotationFlux](XuGap/RotationFlux.lean) | e23c4405ea105c73b50b2433a404cd4cdb0c00a5 | 1 |
| [RotationHomotopy](XuGap/RotationHomotopy.lean) | 6181d70b61efcb0182f06c61d0bb33ae9b3f78c2 | 2 |
| [RotationCollision](XuGap/RotationCollision.lean) | c503810a27de4d0fb18a4714b99f382ce8a697fb | 5 |
| [PointMultiplet](XuGap/PointMultiplet.lean) | 8ff707af8cc3d81f9325ac9710ad7941c6df2760 | 5 |
| [Entry point](XuGap.lean) | 620dc35244b3d56018bf0a6d23a3a7c94ac611b5 | imports |

## 1. Point actions and the mixed trace

The [prior A4 review](formal_descent_review_dec27.md)
**bc566d88bb2d39967430a336a75da0a5bd5f68bf** identifies the
common-domain smears. `PointMultiplet` requires that they detect
equality of fields. An odd action uses the opposite input parity
to produce the requested output parity. Applying two actions
therefore tests the original parity. This recovers the mixed
bracket $2\partial$ with the common phase $e^{i\pi/4}$, and the
zero same-type brackets. Derivatives preserve parity. The even
current and anomaly use the A4 constraint and its proved conjugate.

The Lean dotted positions $0,1$ stand for $+,-$.
Write $q=\bar Q_-$, $q'=\bar Q_+$, $j_\alpha=J_{\alpha+}$,
$l_\alpha=J_{\alpha-}$, $p_\alpha=\partial_{\alpha+}$ and
$d_\alpha=\partial_{\alpha-}$. For the anomaly $X_{\rm an}$
and its adjoint, the two component constraints give
$$
 \begin{aligned}
 q q'j_\alpha&=-2p_\alpha X_{\rm an},\\
 2 Q_1 Q_2 X_{\rm an}
 &=2(d_1j_2-d_2j_1-p_1l_2+p_2l_1)
      +(qq'-q'q)\overline X_{\rm an}\\
 &=-2v_0+2qq'\overline X_{\rm an}.
 \end{aligned}
$$
Here $v_0=d_2j_1-d_1j_2-p_2l_1+p_1l_2$. With
$\widetilde a_\alpha=q'j_\alpha$ and
$A_{\alpha\beta}=Q_\beta\widetilde a_\alpha$, the trace identity is
$A_{12}-A_{21}=2(p_2j_1-p_1j_2)$. The even primitive $B_*$
of §4 remains an input on the same tests. Since
$a_{\alpha+}=-\widetilde a_\alpha/(2c_X)$, the representative
`fields.B` is $-2c_X B_*$.

Write $\equiv$ for equality modulo the image of $q$.
For $\varepsilon_{12}=1$, the symmetric mixed block before
trace subtraction has twice its value equal modulo $q$ to
$$
 d_\beta j_\alpha+2d_\alpha j_\beta-p_\alpha l_\beta
       +\varepsilon_{\alpha\beta}v_0
 = 2L_{\alpha\beta}+\tfrac12\varepsilon_{\alpha\beta}v_0
$$
with $L$ of Xu B.1. Both mixed blocks contribute to the
metric trace. Twice the difference of entries $(1,2)$ and
$(2,1)$ of the original mixed block gives $v_0$ modulo $q$.
Thus the two coefficients after subtraction are $-3/4,+3/4$.
Symmetrizing the plus block with the trace identity gives
$A+\tfrac12 p j^t-\tfrac32 j p^t$. The minus block reduces
to $\tfrac12(d l^t+l d^t)$ by $Q_\alpha q\equiv2d_\alpha$.

## 2. Two integrations by parts

Use the coordinate columns $z,y$ and cutoff $f$ of Xu B.1.
The test data require the coordinate product rules and commuting
second derivatives of $f$. Only derivatives of the cutoff are
used, so the tests stay away from its constant central region.
For velocities $\xi_1=Mz$, $\xi_2=My$, I expanded the four
blocks against the two velocities, keeping the trace of the
matrix $M$ free. After the first integration by parts, the
full flux less the reduced expression is
$$
 \frac{\operatorname{tr}M}{2}
 \int (-j_1d_2f+j_2d_1f+l_1p_2f-l_2p_1f)
$$
modulo $q$. The Hessian coefficients cancel. Thus the reduction
holds for all three independent traceless directions together.
For $g=(z_2 (Mz)_1-z_1(Mz)_2)/2$, tracelessness gives
$p_2g=(Mz)_1$, $p_1g=-(Mz)_2$ and $d_\alpha g=0$.

Using $Q^2=-2Q_1Q_2$ gives
$$
 \begin{aligned}
 d_2Q_1-d_1Q_2&=\tfrac14(qQ^2-Q^2q),\\
 d_2 A_{\alpha 1}-d_1 A_{\alpha 2}
   &\equiv p_\alpha v_0,\\
 p_2 A_{1\gamma}-p_1 A_{2\gamma}
   &=Q_\gamma q(-2c_X B_*)\equiv 2d_\gamma(-2c_X B_*).
 \end{aligned}
$$
The first differentiated identity on $g\,p_2 f,-g\,p_1 f$
cancels the differentiated $v_0$ terms. The second on
$-g\,d_2 f,g\,d_1 f$ leaves
$$
 2\int g(-2c_X B_*) (d_1d_2 f-d_2d_1 f)=0.
$$
The odd action $Q_\gamma$ was taken before reducing modulo $q$.

In `flux_primitive` the bilinear smearing $\varphi$ intertwines
$q$ with the shell action `qShell` on the space $W$ of admissible
families over all radii. Project $\varphi$ to
$W/\operatorname{im}(\mathrm{qShell})$. The projected pairing
kills every $q$-variation and retains both integration rules.
Vanishing in this algebraic quotient gives the entire flux as
`qShell` of one member of $W$. No closure of the shell range
and no choice of unrelated primitives at different radii is used.

## 3. From separated probes to the point identity

`RotationShell` assumes the stress-tensor rotation Ward identity
with one common nonzero coefficient $c$, the signed supersymmetry
Ward identities, separating probes, and a Wilson expansion on the
admissible families. The latter uses one finite-dimensional
truncation $E$ and a sequence $Y_n$ in it for each family $A$
beside a central field $O$. Both are fixed before choosing the
spectator. Only the unvaried remainder has to tend to zero.

For homogeneous $A,O$ and a right spectator word of parity $r$,
the second term of the shell Ward move has sign $(-1)^{|A|}$.
In an even vacuum a nonzero varied test requires $|A|+|O|+r$
odd, so the sign when moving the charge right is
$-(-1)^{|A|+|O|}=(-1)^r$. The point Ward move has the same
spectator convention. Linear combinations are included in the
probe set. For $qO=0$ both Ward moves on the same probe turn
the varied remainder into the unvaried remainder at the moved
probe, eventually for each spectator.

For the primitive of the flux this gives convergence of
$\mathrm{eval}(qY_n)$ to $\mathrm{eval}(c\,\mathrm{rotation}(O))$
in the product topology of the separated probes. The image
of $E$ under $\mathrm{eval}\circ q$ is finite dimensional and
closed there. Injectivity of the evaluation and division by
$c$ give `point_rotation`. This does not require convergence
of the coefficients of $Y_n$.

The collision inputs are $\Phi_0-\xi 1=qY$,
$qU_{0,\alpha+}=p_\alpha\Phi_0$, $p_\alpha 1=0$ and the
nonzero Cartan eigenvalue of each component of the difference.
Since $q$ commutes with $p_\alpha$,
$$
 q(U_{0,\alpha+}-p_\alpha Y)
 =p_\alpha\Phi_0-p_\alpha(\Phi_0-\xi 1)=0.
$$
Dividing a rotation primitive by the corresponding eigenvalue
gives `PointMultiplet.collision` for both components,
$$
 U_{0,\alpha+}=p_\alpha Y+q Z_\alpha .
$$
The covariance and collision inputs require physical point fields.
The Lean conclusion supplies a point primitive. Its homogeneous
choice with the prescribed dotted and boost weights, angular
and radial finite parts and the unit-separation identity remain
for B6. This review confers no lattice construction credit.

## Replay

I checked the package revisions against [the manifest](lake-manifest.json)
**992fa4b3e9e3b4ee008c8173c3991546f34f9683**, including Mathlib
**c44e0c8ee63ca166450922a373c7409c5d26b00b**. I rebuilt the seven
modules and all twelve project dependencies from pinned source
in an isolated directory with Lean 4.19.0 `--trust=0 -j2`.
All 137 theorem reports matched their declarations, including
36 new reports. The reported axioms were confined to `propext`,
`Classical.choice` and `Quot.sound`. I checked the additional
entry-point import separately. Independent rational expansions
checked the mixed trace and the integrated residual on the four
matrix units and on all 625 matrices with entries from $-2$ to $2$,
including all 125 traceless choices in that set.

Signed by OpenAI Codex GPT-6 /root/folded_review,
internal AI reviewer under Li Botao, 27 December 2026 UTC.
