# Technical review of the Wilson exclusion bound with the full one-loop coefficient

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4) for the specified original compact Wilson law and signals. No blocking, major or minor error found.** The coefficient in the necessary upper bound on the rescaled bare mass is $-\alpha_*$. The argument reaches the endpoint by taking lower limits at fixed thresholds first. It gives a necessary displacement conditional on a signal, with no lower bound on that signal.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `e5ee1838c405d909faaca2b7bbe1d19eccd61a8a` | `ec67403df117d096e0056082352993438bd7087d` |
| Direct parent | `be701412769ae0cdfe982778ccf561abfa936d68` | `8eb3de5666bbd6bee70268021e9d4f6e52cc2d95` |
| [Reviewed proof commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/98143eea0d7912c0c8da8e68cda1d4ed6c1ff4e6) | `98143eea0d7912c0c8da8e68cda1d4ed6c1ff4e6` | `ee22a37e4c6b1ba69243e5453d9c7ef54e735d06` |

The ten direct local pins and nineteen local pins of the seven preceding proofs match both the parent and the reviewed trees. The direct diff adds only the proof and checker. The archived transfer theorem below is byte-identical to [the source cited for the parity seam](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md#5-physical-thermal-traces-the-temporal-holonomy-and-all-source-insertions).

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` |
| `check_wilson_one_loop_exclusion_dec13.py` | `c949c05c20cbea970e1060d28f7ce0fd984c6afd` |
| `wilson_residual_symbol_dec13.md` | `9651b85ba674f31e42fba0a50e92872f6205a1c5` |
| `check_wilson_residual_symbol_dec13.py` | `cbac4d3e1dea63f0544c3b0291da4a16614bddf7` |
| `wilson_conditional_cell_dec13.md` | `ae12745cb80c2d26aa15180f94f03dff62f90fa7` |
| `check_wilson_conditional_cell_dec13.py` | `00f0d6f10c77973fc69331e35dc422b53fa4ef8d` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` |
| `check_wilson_residual_boxes_dec13.py` | `2ff853577c495160b8d6e34d8ba2493064a7a680` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` |
| `check_wilson_residual_inverse_dec13.py` | `57a9a5613abd5bcfb1dffab714e9310fc1b8efb1` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` |
| `check_wilson_defect_cost_dec13.py` | `9df6ef8d35628fc1f19fc902c54bcf502840caf0` |
| `wilson_defect_exterior_dec13.md` | `0c714bb29691da2bb622e73988fe60d271efcd0e` |
| `check_wilson_defect_exterior_dec13.py` | `bdbd8447907f1389d3e484f5e6cefbebcef064a2` |
| `wilson_residual_winding_dec13.md` | `fce50a0781c00b6744b5cc14fec820e9b6c51dbe` |
| `check_wilson_residual_winding_dec13.py` | `c1b0077e1908ea29f57cf31e0b36a873944e2ac4` |
| `../wilson_one_loop_mass/README.md` | `8a954411ce6965136d7b3a86de3bac30eded3cf9` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` |
| `../wilson_local_gauge_marginal/README.md` | `8393ae439dccc08b75f87427447bc717fb9dd9af` |
| `wilson_exterior_edge_dec13.md` | `f3d78af4382a42ef9dcbe48d0dbc83b989024a2d` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` |
| `../cliff40_20261126/15/b08_bv_current_defect_20261201/construction_manifest.json` | `a220d46f9b2b9331fda57c727d194036b121e7f4` |
| `wilson_ward_secants_dec13.md` | `4d4076ae3516b42ea1f5d877a5e11deb2d3a573e` |
| `../stage45_20261128/thermal_schur_mass.md` | `214b365f1b1466a1a9c3ba459c7307dc2b97a20a` |
| `wilson_covariant_edge_dec13.md` | `be16e92015dd5c80f91023adca936f9ce0fb6647` |
| `wilson_angular_moment_dec13.md` | `8c61d191f92e930d7d02bc487107a062a5aeb294` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` |
| `../joint65_20261211/wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` |
| `../joint65_20261211/wilson_ward_spectrum_dec12.md` | `97f6c47e5794e30a89ba47fc406adecfbc8832a6` |
| `../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/original_ward_common_zero_geometry.md` | `878b4443251dbf02417eccb338b9781de718b051` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` |

## Spin, color and the sign of the displacement

Keep $N^4$ sites, periodic compact gauge links and spatial spin, antiperiodic time spin and the complete signed Majorana integral with exponent $-\lambda^T C D_W(m)\lambda/2$ divided in the Berezin measure by $\operatorname{Pf}(C)$. Here $C$ is the charge matrix and the Wilson operator uses onsite coefficient $4+m$. The coupling is $\beta=4/g^2$, with $\beta/\log N$ in a fixed compact positive interval, and $|m|\le1/2592$.

At dimensionless momentum $q$ put $\hat q_\mu=2\sin(q_\mu/2)$, $W(q)=\hat q^2/2$ and $F(q)=W(q)^2+\sum_{\mu\ {\rm axes}}\sin^2 q_\mu$. Write $G_0,I_W$ for the integrals of $1/\hat q^2,1/F$ with measure $d^4q/(2\pi)^4$ on $[-\pi,\pi]^4$. The fundamental generators $\sigma_j/2$ give the adjoint quadratic Casimir two. In the one-loop inverse propagator the two-linear-vertex contribution is subtracted from the quadratic contraction. Thus the shift is

$$
 2\int_{[-\pi,\pi]^4}
 \frac{2-[1-4W(q)/F(q)]}{\hat q^2}\,\frac{d^4q}{(2\pi)^4}
 =2G_0+4I_W=\alpha_* .
$$

There is no closed gluino loop supplying a half here. Solving the formal scalar mass equation reverses the sign since $D_W(m)=D_W(0)+m1$. The proof under review uses the integral value, without assuming that the interacting tuning has such a power series.

## Audit of the compact-law argument

1. **Residual symbol.** On the auxiliary periodic cell the constant spin-color vector has the same value at each site. Its Fourier coefficient cancels the inverse square root of the volume at the linear vertex. The transverse projector $\Pi(q)=1-\hat q\hat q^T/\hat q^2$ has trace three. The squared edge norm has prefactor $1/2$ and color factor two. Its contribution is $3/\hat q^2$. The transverse spin vertex has squared mean $2\sum_{\mu\ {\rm axes}}\cos^2(q_\mu/2)\Pi_{\mu\mu}(q)/\hat q^2$ on every unit vector by the Clifford anticommutator. Minimizing the derivative response with residual weight $\rho$ gives the additional multiplier $\rho W/(W+\rho F)$. The resulting full mean integrand is

$$
 \frac3{\hat q^2}+
 \frac{\rho F}{W+\rho F}\left(\frac4F-\frac1{\hat q^2}\right).
$$

Since $F\ge2W$ the loss from $\alpha_*$ in the limiting mean is at most $(4I_W-G_0)/(1+2\rho)$. This allows strict intermediate thresholds below $\alpha_*$ with a fixed finite $\rho$. At cell side $L$, deleting at most $C_0L^3$ real input dimensions and $C_0L^3$ complex output dimensions costs at most a constant times $L^{-1/2}$ in normalized mean by the frequency split at $L^{-1/4}$. Variance is bounded by a constant times $L^{-2}$. Polarization involves only twelve components. The deterministic deletions may depend on fixed exterior data.

2. **Conditional compact cell.** In a fixed tree frame, smooth completions have internal angles bounded by $C_Lg^{1/4}$. Every free link has all incident faces internal. The curl form restricted to nontree free links has trivial kernel by path independence and the zero tree increments. The fundamental chord has linear coefficient half the curl length, and the action per face is twice the chord squared. The quadratic action is consequently half the squared curl. For fixed $L$ recenter the free variables at the conditional stationary point and scale by $g$. The Hessian lower bound on a small fixed ball gives an integrable Gaussian majorant. Smooth numerator configurations lie in this ball, while restricting the denominator to it only increases the upper bound. The assumed conditional log variation of the positive weight and Haar Jacobian give ratios tending to one on bounded scaled sets. Because no wrap face uses a free edge, extension by zero and projection off gradients and constants is an isometry in the face metric. The whole deterministic drift on the twelve constant inputs is projected out before estimating the scaled remainder. This avoids dividing a quadratic error of size $g^{1/2}$ by $g$. Only the conditional cell comparison takes this Gaussian limit.

3. **Boxes.** For $0<c<c'<\alpha_*$ choose the cell test strictly above $c'$ and below $\alpha_*$. The cell side can be fixed after the log variation constant is fixed, before taking the coupling sufficiently small. Successive conditioning bounds joint smooth failures because other disjoint cell tests use none of the current free links. The rough-face negative exponent with magnitude at least a fixed positive multiple of $g^{-3/2}$ per box site dominates the boundary cost bounded by a constant times $1/(Rg^2)$ for box scale $R=\lfloor a_0/g\rfloor$. The scalar variance of $|v|$ uses unitary transport and implies a norm loss at most $(\sqrt\epsilon+4\sqrt{c'}a_0)^2$ on an omitted site fraction $\epsilon$. Both can be chosen small within the fixed gap. The retained outputs give the deterministic inequality, for $D_0=D_W(0)$ and bad-box covering projection $P_S$,

$$
 \operatorname{Re}D_0+\rho D_0^\dagger D_0+c'g^2P_S\ge c'g^2 1 .
$$

This holds for every unitary scalar seam phase. Flat seam phases are removable within each box.

4. **Shifted inverse.** Write $h_0=c'g^2$, $D_S=D_0+h_0P_S$, $b=m+cg^2>0$, $d=(c'-c)g^2$ and $m_1=\min(1/2592,1/(24\rho))$. The residual inequality gives $\operatorname{Re}D_S+2\rho D_S^\dagger D_S\ge(h_0-2\rho h_0^2)1$. The positive solution $u$ of $u+2\rho u^2=h_0-2\rho h_0^2$ obeys $u\ge h_0-4\rho h_0^2$. For $m<0$ the reverse triangle inequality gives least singular value at least $m+u$. For $0\le m\le m_1$ the excess square above $(m+u)^2$ on a unit vector $v$ is bounded below by $(1-4m\rho)(\|D_Sv\|^2-u^2)\ge0$. Thus the available norm margin is at least $b+3d/4$. This leaves inverse norm $D=2/d$ after a perturbation of norm at most $b+d/4$. The weighted estimate with $H=\operatorname{Re}D_0+g^2 1$ controls the inverse between two factors $H^{1/2}$. The returning-walk bound gives $\operatorname{Tr}(PH^{-1}P)\le C_1 n$ for a projection $P$ on $n$ sites. Hence a two-sided compression has trace norm at most $C_2n$, and a one-sided compression at most $C_2n/g$. These costs are needed separately.

5. **Sector comparison.** Fix $S$ before conditioning. Once unselected boxes are good, every assignment in the remaining fiber is covered by $S$. The shifted Pfaffian modulus is positive there and its log derivative uses only the two-endpoint inverse compression, uniformly bounded. Under this same weight, the exact sector probability is at most $e^{-b_1 n_S}$ and the no-bad-box probability at least one half eventually, where $n_S$ counts covered sites and $b_1>0$ is fixed. On the good set the shift costs at most $\exp(C_3g^2n_S)$ relative to the original vacuum. On the bad sector the reverse comparison factors out the shifted matrix and remains valid at zeros of the original one. Any fixed cost $\exp(Agn_S)$ can be absorbed before summing sectors. The positive real orientation follows from the leading coefficient $(-1)^{6N^4}=1$ and invertibility up to positive masses. The original real partition is bounded below by $1-N^4e^{-\kappa/g^4}$ times its positive good integral for some fixed $\kappa>0$.

6. **Exterior restoration.** On a bad sector subtract $t h_0P_S$ from the shifted matrix for complex $|t|\le2$. The relative determinant $\Delta(t)$ equals one at zero and is unchanged by diagonal similarities. By the one-sided trace estimate it has modulus at most $e^{C_4g n_S}$. The product of the largest inverse singular values costs this bound divided by $|\Delta(t)|$ just once per exterior power. For the two-row estimate needed here the weighted inverse directly supplies $D e^{-as}$ times that determinant cost, where $a=\log(1+b)$ and $s$ is the cyclic distance. Multiplying the undivided polynomial by $\Delta^2$ cancels negative powers before continuity at zeros. The disk division bound uses $\Delta(0)=1$ and the Poisson kernel at one of limiting maximum three. All resulting exponential losses fit the sector estimate. The distance factor survives on every sector.

7. **Winding.** For one changed sign the common shifted annulus has radii $e^{\pm aN}$ since distributing the modulus costs $e^a-1=b$. The spin rank two and three colors bound each seam rank by $6N^3$. The reciprocal Laurent factors give a shifted Pfaffian ratio within $48N^3e^{-aN}$ of one for $N^3e^{-aN}\le1/1000$. The sign is fixed at real mass by positivity and throughout the disk by connectedness. The restoring determinant on the annulus has opposite-sign difference bounded by $4e^{-aN}e^{C_4gn_S}/(1-e^{-aN})$. The normalized sum of the two shifted-to-original Pfaffian polynomials has value one at restoration parameter zero. Multiplying the difference by this sum and using disk division recovers the first power of $e^{-aN}$ even at singular restored matrices. The sector loss thus multiplies the winding bound. An additive exceptional probability here would be too large.

## Thermal exponents in (2)

Write $Z_{\rm antiperiodic}$ and $Z_{\rm periodic}$ for the two time signs with spatial spin periodic. The original positive physical transfer $T$ commutes with fermion parity $\Pi$. The ordinary coherent trace has the minus seam and inserting $\Pi$ gives the plus seam. The gauge projection, temporal holonomy and all normalization factors agree. Thus the odd thermal probability is

$$
 p_-=\frac{\operatorname{Tr}[(1-\Pi)T^N]}{2\operatorname{Tr}T^N}
     =\frac12\left(1-\frac{Z_{\rm periodic}}{Z_{\rm antiperiodic}}\right).
$$

The restored winding bound and the positive good-integral lower estimate give $p_-\le C_5N^3e^{-aN}$ in the small winding range. Otherwise $C_5\ge1000$ suffices by $p_-\le1$.

The matrix $M(t)$ is the positive form of the eight electric and magnetic clover–gluino outputs divided by $g$, with both temporal placements retained. For a unit polarization the two marked strips supply their two transfer steps on each side. The remaining gaps are $t-2,N-t-2$ for $4\le t\le N/2$. In the original Grassmann integrals each mark has one gluino row at its center. The gauge clover coefficients are bounded by compactness. The squared norm of each row is at most $C_6 N^3N^{-3}/g^2=C_6/g^2$, including the adjoint mark. Thus the one-row versus one-row exterior bound at distance $t$ gives

$$
 \|M(t)\|\le C_7 g^{-2} D e^{-at}
            =\frac{2C_7}{c'-c}g^{-4}e^{-at}.
$$

There is no extra spatial volume factor or reduction of the propagation length. This bound needs no small winding assumption. For $m>m_1$ the earlier shifted winding (4) and exterior edge (6) at thresholds $1/1280,1/640$ apply on the remaining positive part of the cap. Their exponent is at least $\log(1+m_1)>0$. If $m_1=1/2592$ that part is empty.

For an odd bounded slice operator $B$ and $p_+=1-p_-$, trace Hölder with exponents $N/(N-t),N/t$ on the opposite parity blocks gives

$$
 0\le\frac{\operatorname{Tr}(T^{N-t}B^\dagger T^tB)}{\operatorname{Tr}T^N}
 \le \|B\|^2\big(p_+^{1-t/N}p_-^{t/N}+p_-^{1-t/N}p_+^{t/N}\big)
 \le2\|B\|^2 p_-^{t/N}.
$$

The last bound uses $t/N\le1/2$. Both parity orders are retained.

## Necessity and the endpoint in (1) and (3)

If the stated limsup exceeds $-\alpha_*$, choose $0<c_0<c<c'<\alpha_*$ with $m\ge-c_0g^2$ on a subsequence. Then $b\ge(c-c_0)g^2$ and eventually the two branches of (2) both have exponent at least $(c-c_0)g^2/2$. Indeed $\log(1+x)\ge x/(1+x)$ for $x\ge0$. The logarithms of the three prefactors

$$
 C_5N^3,\qquad \frac{2C_7}{c'-c}g^{-4},\qquad
 2N^{2p}(C_5N^3)^{t/N}
$$

are bounded above by a fixed multiple of $\log N$ because $g^{-2}=\beta/4$ lies between fixed positive multiples of $\log N$. Divide by $Ng^2$ in the first bound and by $tg^2$ in the others. The costs vanish when $tg^2/\log N\to\infty$ and $\|B\|\le N^p$ with $p$ fixed. Each corresponding subexponential lower signal is impossible on this subsequence. A polynomial lower bound at fixed positive $t/N\le1/2$ satisfies the hypothesis.

For $m/g^2\to-\alpha$ finite with $\alpha<\alpha_*$ fix $\max(0,\alpha)<c<c'<\alpha_*$. Eventually $m\le m_1$, $b>0$ and

$$
 \frac{b}{g^2(1+b)}\le\frac a{g^2}\le\frac b{g^2},
 \qquad \frac a{g^2}\longrightarrow c-\alpha .
$$

Both lower limits of the negative logarithms in (3) are at least $c-\alpha$. Taking the supremum over fixed thresholds proves the endpoint without uniformity in $c'-c$. For $\alpha\ge\alpha_*$ use $p_-\le1$ and $r^t/(1+r^N)\le1$ for each positive transfer ratio $r$. The bounded total two-weight mass in `2 of the current threshold proof and (6) of the odd spectrum proof bounds $\|M(t)\|$ uniformly. This gives zero as a lower bound in (3), including at equality.

## Original Ward products in (4)

For $N\ge36$, $3\mid N$, $t=N/3$, $g^2=1/\log N$ use the positive thermal partition $Z_N$ and the strict Wronskian sign in (5) of the original common-zero geometry. In each $\gamma_0=\pm1$ half let $F_\pm$ sum the two diagonal forms of the full electric plus magnetic outputs, and $B_\pm$ sum the corresponding full-adjoint and electric mixed forms. With the unit centered difference $\partial_0^c$ the source reads $R_\pm=-\partial_0^c F_\pm$ and $W_\pm=-\partial_0^c B_\pm$. Translation of the two $N^{-3/2}$ profiles recovers one fixed probe and one summed sink. The fermion exchange sign cancels the minus from the probe adjoint $-C\gamma_0$. The full and electric derivative readouts are therefore

$$
 \begin{aligned}
 c_2/g^2&=F_++F_-, & c_1/g^2&=F_+-F_-,\\
 \tau_1/g^2&=-W_+-W_-, &\tau_2/g^2&=-W_++W_- .
 \end{aligned}
$$

Using $S_0=\gamma_0\chi-2T_0$ cancels the two electric-square terms. The numerator $P$, determinant $\widehat\delta$ and Wronskian $W$ retain independent signed products. Direct multiplication gives

$$
 \begin{aligned}
 \frac{P}{Z_N^2g^4}
 &=\frac{(\partial_0^c c_1)\tau_1-(\partial_0^c c_2)\tau_2}{g^4}
 =2(R_+W_--R_-W_+),\\
 \frac{\widehat\delta}{Z_N^2g^4}
 &=\frac{c_1\tau_2-c_2\tau_1}{g^4}
 =2(F_+W_-+F_-W_+),\\
 \frac{W}{g^4}
 &=\frac{c_1\partial_0^c c_1-c_2\partial_0^c c_2}{g^4}
 =2(F_-R_++F_+R_-)>0 .
 \end{aligned}
$$

Each full coefficient row has norm $\sqrt2$, each electric row norm one. There are two terms per spin half and the absolute centered-difference weights sum to one. Each of the six forms has modulus at most $4\max_{j\in\{-1,0,1\}}\|M(t+j)\|$, whence

$$
 0<\frac{|P|+|\widehat\delta|}{Z_N^2g^4}+\frac{W}{g^4}
 \le192\left(\max_{j\in\{-1,0,1\}}\|M(t+j)\|\right)^2 .
$$

All three clocks obey the range of (3) and $(t+j)/t\to1$. Taking the upper limit of the log divided by $2tg^2$ gives $-\max(0,\alpha_*-\alpha)$ as the upper bound. Without a ratio limit the same three clocks contradict a subexponential lower bound on this sum along the violating subsequence in (1).

## Replay and scope

From the repository root, with the reviewed revision supplying every script,

```sh
set -eo pipefail
rev=98143eea0d7912c0c8da8e68cda1d4ed6c1ff4e6
base=e5ee1838c405d909faaca2b7bbe1d19eccd61a8a
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git show "$rev:$sub/check_wilson_one_loop_exclusion_dec13.py" | python3 -I -B -
for f in "$sub"/check_wilson_{residual_symbol,conditional_cell,residual_boxes,residual_inverse,defect_cost,defect_exterior,residual_winding}_dec13.py; do
    git show "$rev:$f" | python3 -I -B -
done
```

```text
Wilson one-loop exclusion: 55630 exact checks
Wilson residual symbol: 14663 exact checks
Wilson conditional cell: 10581 exact checks
Wilson residual boxes: 33531 exact checks
Wilson residual inverse: 33569 exact checks
Wilson defect cost: 7002 exact checks
Wilson defect exterior: 19241 exact checks
Wilson residual winding: 12601 exact checks
```

The first count splits into 7,296 parity tests, 1,459 slope tests and 46,875 determinant tests. These finite identities leave the uniform estimates and the quantifier order to the analytic argument above. The reverse mass inequality, existence of a signal, physical Ward quotient, a regular root, the lower sign at $-1/2592$, the finite prefix and an interacting trajectory remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
