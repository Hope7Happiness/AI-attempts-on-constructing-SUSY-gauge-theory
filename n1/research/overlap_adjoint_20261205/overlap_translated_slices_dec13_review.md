# Independent review of translated overlap slices

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/C18 route. Human operator: Li Botao. Reviewer: OpenAI Codex GPT-6 /root/scope. Review date: 12 December 2026.

## Verdict

I accept the translated-slice projection estimate under the separately pinned centered-matrix estimate and the other suppliers named by the note. The rectangle geometry, averaging order, constants, recurrence, and final norm statement are internally consistent. The result remains a conditional projection/source estimate. It does not by itself establish a normalized massless vacuum estimate, a one-origin conclusion for a non-translation-invariant law, or completion of C14/C18.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | `8d9415e0e547501cbba13015790b62b40ad33232` |
| Reviewed tree | `19b851fe75623a5c59e88ecad4a30476bd87ffb1` |
| Reviewed parent | `abc3f865e557edf18fdae66bb28c53ba5fc408dc` |
| Input main | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` |
| Input-main tree | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Note | `n1/research/overlap_adjoint_20261205/overlap_translated_slices_dec13.md` |
| Note blob | `657578a2cabe486a8636ac620ef87b9526c7b781` |
| Checker blob | `dce0d9c7559577affd45f2feac1019e8439ea522` |

The cited supplier pins are:

```text
uv20_exact_blocking.md                         f1c9be16f985bef85869c7c86f04981537aa3ca4
overlap_translated_frames_dec13.md             b148ebff2e2eaeef515ed56939e415a8c227c4b7
overlap_sign_variance_dec13.md                 e6f834fd697e2ae401ebe5343cc22cca387a9234
centered-estimate commit                       abc3f865e557edf18fdae66bb28c53ba5fc408dc
```

The centered matrix estimate is treated as an independent supplier, as requested. No claim below reproves its Haar-centered concentration bound.

## Replay and independent checks

The pinned checker was replayed:

```text
cd /Users/libotao/.codex/worktrees/susy-both-100/susy
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_translated_slices_dec13.py
141723 exact assertions
```

The input-to-commit whitespace check was clean:

```text
git diff --check 8df77dd2545b8dd2a37a0cc63685adc439a09f75..8d9415e0e547501cbba13015790b62b40ad33232
```

Distinct finite checks also passed.

1. For levels 2 through 10, exact rational checks verified H rho'=81 rho, the diagonal factor H rho'/81^2=rho/81, and the complete geometric strip partition from L_0 through ell.

2. An independent exact matrix-unit model with disjoint child supports, Q_Y Q_Y^T=2 tau rho' 1, Q_Z Q_Z^T=rho' 1, and rational rho,tau verified the positive-semidefinite inequality for A^2 and the resulting norm bound.

3. Independent periodic root and gap counts passed for b=9,27,81,243,729, n=2,5,7, all three child offsets, and several strip widths. The fine-root multiplicity was three times the coarse-root multiplicity, and each selected gap count was nL.

4. An independent recurrence stress test with the normalized X inequality remained finite and reached the deterministic terminal bound for all tested beta and n.

The finite checker and these checks concern combinatorics and scalar/matrix algebra. They do not prove the supplied centered estimate, the Wilson/overlap measure hypotheses, or the physical source normalization.

## Rectangle restriction and diagonal recurrence

Let b=3^h, ell=b/3, n=N/b, eta=beta^{-1/220}, and rho=|R|/b^4. Restricting columns of the block coisometry to the retained rectangle gives

$$
Q_{b,x,R}Q_{b,x,R}^T=\rho\,1.
$$

Consequently

$$
Q_{b,x,R}^TQ_{b,x,R}
\le \rho D_{b,x,R},
$$

where D_{b,x,R} is the diagonal indicator of retained fine columns. Averaging over all fine origins gives the pointwise bound

$$
\overline P_{b,R}\le \rho^2\,1,
$$

which proves the first term in equation (1), without an expectation or translation-invariance assumption.

For an allowed child offset, the restricted child rectangle has fraction

$$
\rho'=\frac{81\rho}{H},
$$

where H=3^k and k is the number of full parent sides. The parent coefficient is 1/9 per allowed child. Root counting gives the fixed-offset average \overline P_{ell,R'}/81; including the parent square coefficient gives

$$
\frac{H}{81^2}\overline P_{\ell,R'}.
$$

Since r_ell >= r_b and M_ell=rho'^{-1}||\overline P_{ell,R'}||_{L^{r_ell}}, its norm is at most

$$
\frac{H}{81^2}\rho'M_\ell=\frac{\rho}{81}M_\ell.
$$

The seam sign changes the transport but cancels in the square. The root-count identity is therefore valid with the antiperiodic temporal seam retained.

## Off-diagonal geometry and averaging order

For distinct allowed children Y,Z, choose an axis with Y_mu<Z_mu. The length-ell fundamental edge on that axis occurs once in the upper path to Z and not in the upper path to Y. Taking the last L links of that edge and using transverse shifts

$$
p=(\ell/3)^3
$$

places the selected segments at disjoint transverse coordinates modulo ell. Different parent interiors are disjoint, and no selected links share a plaquette. The lower Y paths with gap g>=L avoid the selected links; the later Z paths remain in their later child. This remains true across the periodic seam because the argument is formulated modulo the period.

The ternary gap partition is

$$
0\le g<L_0,
\qquad L\le g<3L,
\qquad L=L_0,3L_0,\ldots,\ell/3,
$$

with L_0 the smallest ternary power at least eta ell. It covers every gap, and has O(log beta) intervals because L_0/ell is bounded below by a fixed power of eta.

For one interval, write

$$
A_j=Q_{Y,L}^T U_jQ_Z+Q_Z^TU_j^TQ_{Y,L}.
$$

The selected adjoint word is the only selected-link dependence in G_j; all coefficients in A_j use the common unselected exterior. The two child supports are disjoint, so the cross terms vanish and

$$
A_j^2
\le \rho'Q_{Y,L}^TQ_{Y,L}
   +2\tau\rho'Q_Z^TQ_Z.
$$

The note applies the centered matrix inequality to each matrix entry before averaging base origins. It first bounds the averaged square matrix, then takes its probability moment. This order is essential: replacing it by an average of pointwise operator norms would not give the stated bound. No translation invariance of the probability law is used in this step; adding a fixed transverse shift only permutes the deterministic origin average.

## Constants in the centered interval estimate

The number of words is

$$
M=pn^4=\frac{V}{2187\ell}.
$$

For L=tau ell, the selected-word threshold and moment order obey

$$
\frac{k_0+\log(2d)+r_b}{p}
\le C\frac{n^4\eta}{\tau},
\qquad
\frac{V\eta}{\beta r_b}\ge\frac{b}{2\beta}.
$$

The first inequality follows from V/(Lp)=2187n^4/tau; the second follows from r_b=ceil(Veta/b). In the nontrivial regime n^4eta<1, the fine length ell is exponentially large in beta along the prescribed N=32*3^i sequence, so the centered estimate requirements M<=V beta^{-221/220} and L>=C beta are eventually satisfied.

The order inequality gives, for each entry,

$$
C\left(\theta\tau(\rho')^2M_\ell
+\frac{n^4\eta}{\theta\tau}
+n^4e^{-b/(2\beta)}\right).
$$

Taking the infimum over positive theta yields

$$
C\rho'\sqrt{n^4\eta M_\ell}
+C n^4e^{-b/(2\beta)}.
$$

Since rho'>=ell^{-4} and b is exponentially large in beta in this regime, the exponential term is bounded by C rho'eta. The end interval 0<=g<L_0 is controlled by Cauchy--Schwarz and contributes at most C(rho')^2L_0/ell<=C rho'eta. Thus all intervals cost

$$
C\log\beta\left(\rho'\sqrt{n^4\eta M_\ell}+\rho'\eta\right).
$$

Summing the H(H-1)/2 unordered child pairs, using Hrho'=81rho, and restoring the common 1/81 parent factor gives

$$
M_b\le\frac{M_\ell}{81}
+C\log\beta\left(\sqrt{n^4\eta M_\ell}+\eta\right).
$$

This reproduces equation (7), including the cancellation of the interval-width factor tau.

## Recurrence and final projection bound

At width ell, the period parameter is 3n. Set

$$
X_b=\frac{M_b}{n^4\eta}.
$$

Then the diagonal term becomes exactly X_ell, and equation (7) gives

$$
X_b\le X_\ell+C\log\beta(\sqrt{X_\ell}+1),
\qquad
\sqrt{X_b}\le\sqrt{X_\ell}+C'\log\beta.
$$

At the first finer period for which (3^j n)^4eta>=1, the deterministic bound M<=1 gives a terminal X bounded by one. Since each step multiplies the period parameter by three, there are O(log beta) steps. Iterating the square-root inequality gives X_b<=C(log beta)^4, hence

$$
M_b\le Cn^4\eta(\log\beta)^4.
$$

Multiplying by rho and combining with the pointwise rho^2 bound proves equation (1) for every retained rectangle.

## Scope and final interpretation

Equation (1) is an averaged projection estimate over fine origins, with the operator norm taken after that deterministic origin average and before the probability moment. Under a translation-invariant law, covariance of the tested positive matrix gives the specified-origin expectation. For the pinned massless terminal-top law, which is not assumed translation invariant, the proof controls only the origin average. It does not justify choosing a different field-dependent matrix for each origin and then applying equation (7).

The result is conditional on the centered matrix estimate at abc3f865, the translated-frame estimate, the exact transported blocking, and the stated collar and thermal boundary conditions. It does not prove normalized division by a massless vacuum density, a full interacting source theorem, reflection positivity, continuum reconstruction, or the closure of C14/C18.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
