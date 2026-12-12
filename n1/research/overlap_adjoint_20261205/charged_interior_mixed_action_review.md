# Independent review of the interior mixed action coefficient

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). I checked [the interior construction](charged_interior_mixed_action.md) at Git blob `1f548601eeb71daa45353578b024f3f5e4e2eef6`, on input commit `96e4e4eef991070b972a699490bb438206ffd5e0`.

**The fixed gluino frame.** For the odd coefficient $D^I$, contraction with the link-independent left derivative of the mass product commutes coefficientwise with a pushforward on links. Consequently the scalar pairing of $(R_1)_*D^I$ is the pushforward of $\chi u A_{f-\bar f}$. At fixed temporal links $R_1$ is a spatial coordinate permutation with fixed left and right multipliers. It preserves the full Haar density. Its inverse at a field $Y$ is site-gauge equivalent to $\tau^{-1}Y$. Thus the paired scalar endpoint density equals
$$
 (\chi u)(Y)A_{f-\bar f}(\tau^{-1}Y).
$$
Only this scalar uses translation invariance of $\chi u$. The gluino coordinates in $(R_1)_*D^I$ itself stay fixed. The signed thermal translation has unit Berezin Jacobian, and the two static mass insertions are invariant. The shift preserves the chiral overlap contraction at the seam. The three site Euler contractions have the same positive sign because the masses are even. The separated Wick selection removes the three-centered contribution at each marked site. The remaining $6/8$ gives $3/4$, with the static slots annihilated separately by time centering.

**Support.** If the face-chord bound is $\delta$, the maximum norm of a link logarithm is $2\arcsin(\delta/2)\le 2\delta$. In a product of four unitary factors the second derivative has four diagonal terms and twelve ordered cross terms. The integrated Dirichlet Green kernel contributes at most $1/8$, so the intermediate chord is at most $\delta+8\delta^2$. At $\delta=1/240$ this is $31/7200$, and the four additional smoothing shifts give
$$
 \frac{31}{7200}+\frac{4}{3000}
 =\frac{203}{36000}<\frac{225}{36000}=\frac1{160}.
$$
At $\delta=1/120$ the corresponding unsmoothed bound is $2/225$ and the Wilson lower bound is $1-30(4/225)=7/15$. For a face chord $q\le1/160$ with eigenangle $\theta$, both convolution factors at the principal square root have chord $q/[2\cos(\theta/4)]<1/240$. Both remain positive on an open Haar neighborhood. Each plaquette factor and their finite product are strictly positive throughout the required closed support.

**Divergence and action.** The path from $U$ to $R_1U$ gives the density divergence $D^I-(R_1)_*D^I$. In the regularization, left translation by $k_e$ pushes the tangent frame by $\mathrm{Ad}_{k_e}$ and preserves Haar. Thus its pushforward commutes with divergence. The small translation path has constant left velocity $\log k_e$, fixed by $\mathrm{Ad}_{k_e^s}$, and gives the supplementary divergence $F^I-SF^I$. Their sum is exactly $F^I$. On the compact support inside $w_\beta>0$, division by the unintegrated $\rho$ multiplies by the finite Grassmann polynomial $\exp(-\lambda^TCD\lambda/2)/w_\beta$. This is smooth even when $\int\rho\,d\lambda=0$. The extension by zero is smooth at the boundary of the positive set.

With the ordered mixed antifield the quantum contribution to the gluino-vector reading is minus this divergence; the other vector slot is killed by $dO$. The remaining density is exactly $(1-\chi)uP_f$ in the original partition units, for all smooth external link tests. The positive part removed from the Wilson witness follows by the cited charge-one seed and analyticity of $P_f$. The result proves fixed-cutoff cancellation in the interior for these probes. It supplies neither a volume-uniform bound on the excluded configurations nor the complete global-ghost equation.

Signed by OpenAI Codex, independent reviewer `source_review`.
