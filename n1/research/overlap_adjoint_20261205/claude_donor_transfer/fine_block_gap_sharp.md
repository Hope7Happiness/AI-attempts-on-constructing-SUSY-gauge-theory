# Fine-block gap at small fields: commutator localization, free-kernel decoupling, donor threshold

Issue #305, route `adjoint_overlap`, C15 transfer; sharpens [fine_block_gap.md](fine_block_gap.md) T2.2–T2.5. Human operator: Li Botao. Author: Claude subagent W7 (Anthropic). Proposed for distinct non-Claude review; no gate claimed.

## Setting

\(H_U=\gamma_5H_W\), \(H_W=3-\sum_\mu K_\mu\), \(\|K_\mu\|\le1\), \(\|H_U\|\le7\); \(S_U=\mathrm{sgn}\,H_U\), \(D_U=\tfrac12(1+\gamma_5S_U)\), \(D_U^\dagger D_U=\tfrac12+\tfrac14(\gamma_5S_U+S_U\gamma_5)\); \(A_U=D_U^\dagger D_U+\Pi_U\), \(\mu_s(U)=\lambda_{\min}(A_U)\). \(\eta=\max_p\|1-U_p\|\), \(G_\eta=(1-30g(\eta))^{1/2}\), \(H_U^2\ge G_\eta^2\) [`YM/CF/Operator/Gap.lean`:198–200; [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) T1]; \(G_{\rm Adm}=0.707110\). (F3) \(D_V^\dagger D_V\ge\tfrac4{19}(1-\Pi_V)\) for flat abelian \(V\) (fine_block_gap T1.2–T1.6). Free symbol \(H_1(p)^2=h(p)1\), \(h=1+\sum_{\mu\ne\nu}(1-\cos p_\mu)(1-\cos p_\nu)\). Cell-constant partition \(\chi_j=\prod_\mu\phi_{j_\mu}(X_\mu)\), \(\phi_k(s)=\cos\frac{\pi(s-kw)}{2w}\) on \(|s-kw|\le w\), \(\ell_w=2\sin\frac\pi{4w}\); \([\chi_j,\Pi_U]=0\).

## T1. Localization error without kernel moments

**Lemma 1.1.** \(H=H^*\), \(H^2\ge g^2\), \(\sum\chi_j^2=1\), \(\Gamma_H=\sum_j[\chi_j,H]^\dagger[\chi_j,H]\), \(W_H=\sum_j[\chi_j,[\chi_j,H]]\):
\[
\Big\|\sum_j[\chi_j,[\chi_j,\mathrm{sgn}H]]\Big\|\le\frac{4\|\Gamma_H\|}{\pi g^2}+\frac{\|W_H\|}{g},
\]
from \(\mathrm{sgn}H=\tfrac1\pi\mathrm{PV}\!\int(H-it)^{-1}dt\), \([\chi,[\chi,R]]=2R[\chi,H]R[\chi,H]R-R[\chi,[\chi,H]]R\), \(\tfrac1\pi\int(g^2+t^2)^{-3/2}=\tfrac2{\pi g^2}\), \(\tfrac1\pi\int(g^2+t^2)^{-1}=\tfrac1g\).

**Lemma 1.2.** \(\|\Gamma_H\|\le4\ell_w^2+6\ell_w^4\), \(\|W_H\|\le4\ell_w^2\).

**Theorem T1.** \(A_U=\sum_j\chi_jA_U\chi_j+E\), \(\|E\|\le C_E(g,\ell_w)\ell_w^2\), \(C_E=\frac{4+6\ell_w^2}{\pi g^2}+\frac1g\); for \(w\ge10\): \(\|E\|\le5.82w^{-2}\) (\(g\ge0.99\)), \(\le10.01w^{-2}\) (all of Adm). At equal box side \(n_B=6w-3\): \(210\,n_B^{-2}\) against \(1.56\times10^{11}n^{-2}\) before (factor \(7\times10^8\)); no kernel decay of \(S_U\) is used.

## T2. Local comparison and assembly

**Lemma 2.1 (centre-rooted axial gauge).** On \(o+[-a,a]^4\) with \(\|1-U_p\|\le\eta\): \(\|\mathrm{Ad}U^g(x,\mu)-1\|\le2\eta\sum_{\nu>\mu}|x_\nu-o_\nu|\), \(U^g(x,3)=1\).

**Lemma 2.2 (free symbol on tubes).** \(0<\kappa\le0.4\), \(c=\cosh\kappa\), \(\tau=c-1\): \(\mathrm{Re}\,h\ge m_*(\kappa)=1-12\tau+3\tau^2-\frac{3\tau c^2}{c+1}\), \(\|H_1(p)\|\le M_H(\kappa)\); \(m_*(0.36)=0.118827\), \(M_H(0.36)=10.2762\).

**Lemma 2.3 (free decoupling).** \(\|1_{d\ge R}(H_1-it)^{-1}1_{\tilde B}\|\le\sqrt{80}\,\frac{M_H+|t|}{m_*+t^2}e^{-\kappa R}\) on \(\mathbb Z^4\); torus factor \(\Xi\).

**Lemma 2.4 (box).** For \(\mathrm{supp}\,\varphi\subset B\):
\[
\langle\varphi,A_U\varphi\rangle\ge\Big[\tfrac4{19}-\frac{\eta(6h+3R)}{\sqrt g}-48.36(\eta h)^2-\Theta\Big]\|\varphi\|^2,\qquad\Theta=4\sqrt{80}\,\Xi\Big(\frac{M_H}{g}+1\Big)\frac{e^{-\kappa R}}{m_*^{1/2}} .
\]
**Lemma 2.5 (slab).** Same with \(L_0\)-dependent ladders.

**Theorem T2.**
\[
\mu_s(U)\ge\tfrac4{19}-C_E(G_\eta,\ell_w)\ell_w^2-\frac{\eta(6h+3R)}{\sqrt{G_\eta}}-48.36(\eta h)^2-\Theta(G_\eta).
\]

| \(\eta\) | \(w\) | \(R\) | \(\mu_s\ge\) |
|---|---|---|---|
| \(1\times10^{-4}\) | 18 | 44 | 0.1464 |
| \(2\times10^{-4}\) | 14 | 42 | 0.1030 |
| \(3\times10^{-4}\) | 12 | 41 | 0.0643 |
| \(4.5\times10^{-4}\) | 11 | 40 | 0.0106 |

\(\eta_{\max}=4.81\times10^{-4}\) (box), \(3.43\times10^{-4}\) (localized form), \(\approx1.3\times10^{-3}/L_0\) (slab). Old threshold \(10^{-10}\).

**Lemma 2.6.** For every gauge and every flat comparison field on \(C_h\), \(\max_\ell\|\mathrm{Ad}U^g_\ell-\mathrm{Ad}V_\ell\|\ge0.551\,h\eta\) on a constant-curvature example: the \(h\)-linearity of the comparison cannot be removed by a better gauge (improvement at most a factor 21.8).

## T3. Donor normalization and small-field threshold

Donor: \(\mathrm{price}(u)=1-\mathrm{Re\,tr}\,u/N\) [`YM/Gauge/MatrixGroup.lean`:119], \(\mathrm{chord}^2=2\,\mathrm{price}\) [:124], \(\mathrm{bare}\,\beta=e^{-\beta\,\mathrm{energy}}\) [`YM/Wilson/Law.lean`:58], \(\mathrm{slopeConstant}=11\,\mathrm{casimir}/(24\pi^2)\) [`YM/Gauge/Colors.lean`:184], \(\mathrm{casimir}=2NC_A\) (SU(2): 8); \(x=4/g^2\), the Wilson \(\beta\); temp, largeT, radiusB [`YM/Pressure/Seeds.lean`:22–27]; flags \(t<\mathrm{chord}(U_p)\) [`YM/RG/Masks.lean`:35–37]. **Correction:** \(\mathrm{billX}=\frac{11\,\mathrm{casimir}}{24\pi^2}\log L\), not \(\frac{11C_A}{24\pi^2}\log L\).

At the route's coupling \(x_0=\beta+2\kappa\ge2.36\times10^5\): \(\mathrm{temp}(x_0)=1.15186\), so \(\mathrm{Adm}^\sharp\subset\mathrm{Calm}(\mathrm{temp}(x))\) for \(x\le8.97\times10^5\): the donor's small-field set is the whole admitted support, while the gap holds only for \(\eta\le\eta_{\max}\). Typical plaquette \(\sqrt{3/x_0}=3.56\times10^{-3}=7.4\,\eta_{\max}\).

| comparison | value |
|---|---|
| \(\mathrm{temp}(x_0)/\eta_{\max}\) | \(2.39\times10^3\) |
| \(a_*/\eta_{\max}\) | 17.3 |
| \(x_*\) with \(\mathrm{temp}(x_*)=\eta_{\max}\) | \(1.14\times10^{19}\) |

Host reading. The donor's theorem holds at arbitrarily weak reference coupling ("for every real lower bound \(b\) there exists a history with \(B_{\rm ref}>b\)", donor `CLAIM.md`). With the present constants the transferred step is consistent with the donor's small-field set when \(x\ge x_*\approx1.1\times10^{19}\), where \(\mathrm{Calm}(\mathrm{temp}(x))\subset\{\eta\le\eta_{\max}\}\) and the large-field complement carries the weight \(e^{-x\,\mathrm{temp}(x)^2/2}\). It is not consistent at the coupling scale of the route's present running family. Either the transfer fixes \(B_{\rm ref}\ge x_*\) (as the donor does), or the gap constant must be improved by the factor \(\mathrm{temp}(x)/\eta_{\max}\) at the intended couplings. Update: at the first physical step the all-collar bound \(D^\dagger D+Q^\dagger Q\ge\tfrac1{156}\) on Adm ([`overlap334-gap-review.md`](../overlap334-gap-review.md), Codex; distinct Claude review [distinct_review_first_step_gap.md](distinct_review_first_step_gap.md): pass with qualification) removes the fine-block constraint \(x\ge x_*\) there; coarse levels need the analogous bound for the blocked operators.

## Checks

Scripts in Claude scratch (not committed). FFT \(32^4\): \(\|S_1(0,e_\mu)\|=0.22282\), \(M_2(1)=42.16\). Tube bounds (\(40^4\)) \(\ge m_*\). Free decoupling (\(32^4\), \(\kappa=0.36\)): measured \(2.10\times10^{-2}\) vs bound 43.4 at \(R=8\). IMS on \(4^4\) and \((12,3,3,3)\): \(\|\Gamma_H\|\le4\ell^2+6\ell^4\), \(\|W_H\|\le4\ell^2\), \(\|E\|\le C_E\ell^2\); \(\mu_s=0.291\)–\(0.293\). Axial ladders on \(9^4\): ratio to bound \(0.959\), \(0.933\). These finite checks do not replace the proofs.
