# Blocked-level `art`: donor decode, explicit Safe region, coarse projector

Issue #305, route `adjoint_overlap`, C15 transfer row `painter` ([adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) T4, open item). Human operator: Li Botao. Author: Claude subagent W9 (Anthropic). Proposed for distinct non-Claude review; no gate claimed. **The constants \(K_b\), \(m_0,m_1,M_2\) below are numerically computed kernel moments, not certified bounds.**

Donor `OpenAI-chiral-20261115@986dd35e`, `YM/CF/`: [Gd] `Tulip/Guard.lean`, [Vw] `Tulip/View.lean`, [Ky] `Tulip/Key.lean`, [Vt] `Tulip/Volt.lean`, [Me] `Tulip/Metro.lean`, [Tg] `Tulip/Tag.lean`, [Ln] `Tulip/Lens.lean`, [Sl] `Tulip/Sill.lean`, [Bi] `Tulip/Bill.lean`, [Cl] `Tulip/Cloud.lean`, [Se] `Operator/Series.lean`, [Tr] `Cubes/Transport.lean`, [Gr] `Fir/Graph.lean`, [Sd] `Fir/Side.lean`, [Nv] `Fir/Navel.lean`, [Or] `Fir/Origin.lean`, [Mf] `Fir/Muff.lean`, [Cu] `Fir/Cue.lean`; [Ro] `YM/Lattice/Route.lean`.

## Setting

Block \(b=3^k\), \(Q_b\) box average with coefficient \(b^{-2}\) and tree transport, \(Q_bQ_b^\dagger=1\) [uv20 33–46, 162–172]; \(s_b=2/(b-1)\). Coarse links \(V(X,\mu)\) = ordered products of \(b\) fine links [uv20 66–71, 152–160]; \((T'_\mu\psi)(X)=s_\mu(X)\mathrm{Ad}V(X,\mu)\psi(X+\hat\mu)\);
\[
e(V)=\max_{\mu<\nu}\|[T'_\mu,T'_\nu]\|=g\big(\max_P\|1-V_P\|\big),\qquad \|1-V_P\|\le b^2\max_p\|1-U_p\|\le b^2/120\ \text{on Adm}.
\]

## T1. Donor objects

`bar` [Gr:11–12, 51–60]: \(\mathrm{bar}=U_ZAU_Z^*\), \(A=\tfrac12(1+\gamma_5)\), \(U_Z=(1-Z)(1+\mathrm{mixL}^2)^{-1/2}\), \(Z=\mathrm{zen}(\mathrm{mixL})\); the free blocked \(P_H\) [`firm_bar` Sd:9–12; `start_bar` Sd:13–27].
`reserveP` [Gd:35]: \(\tfrac1{24}\sum_o\sum_z\widehat{\mathrm{bar}}(z)\otimes\mathrm{wind}\cdot\mathrm{track}_x(\mathrm{leap}\,z\,o)\), straight axis-ordered transport [Vt:10–19; Ky:9,26–27; Ro:26–36]; \(\mathrm{reserveP}(1)=\mathrm{plates}(\mathrm{bar})\otimes1\) [Gd:18–39].
`art` [Gd:36]: \(\mathrm{reserveP}(x)+\mathrm{reserveP}(\mathrm{ice}\,x)^*-1\); holomorphic, Lively [Tg:39–47; Vw:9–11]; \(\mathrm{art}(1)^2=1\) [Gd:40–49; Vw:44].
Safe via `buysafe` [Vw:20–26] (\(\|A^2-1\|\le\tfrac12\Rightarrow\) Safe), `male_e` [Vw:12–19], `estate` [Sl:35–70] (cap \(m=ey/Z\), non-explicit \((w,y,d)\)), `painter` [Vw:27–39] (non-explicit \(e\)).

## T2. Route `art` and explicit Safe region

\[
t_l=(p+2\pi l)/b,\quad w_l=\prod_\mu\Big[\frac{\sin(bt_{l,\mu}/2)}{b\sin(t_{l,\mu}/2)}\Big]^2,\quad
v_b=\theta_b\sum_lw_l\frac{\sin t_l}{\omega(t_l)+\mathrm{kin}(t_l)},\quad\theta_b=\tfrac2{b+1},
\]
\[
\varepsilon_b=\mathrm{chir}\frac{(1-v_b^2)+2i\slashed v_b}{1+v_b^2},\qquad E_b(z)=\int\varepsilon_b(p)e^{-ipz}\frac{d^4p}{(2\pi)^4}.
\]

**Lemma 2.2.** (a) Woodbury: \(\hat D_b'^{-1}=1-i\slashed v_b\), \(\hat D'_b=(1+i\slashed v_b)/(1+v_b^2)\), \(\mathrm{chir}(2\hat D'_b-1)=\varepsilon_b\), \(\varepsilon_b^2=1\). (b) \(b=1\): \(\varepsilon_1=\mathrm{sign}\,H(p)\). (c) \(L_0(p)\) invertible on \(T^4\), so \(\varepsilon_b\) is real-analytic and \(\|E_b(z)\|\le Ce^{-\kappa_0|z|_1}\).

**Definition 2.3.**
\[
\Theta_z=\tfrac1{24}\sum_oT'^{z_{o1}}_{o1}\cdots T'^{z_{o4}}_{o4},\qquad
\mathrm{art}_b(V)=\sum_zE_b(z)\otimes\Theta_z(V)\ \ (\text{real }V),\qquad \mathrm{art}_b(V^g)=G\,\mathrm{art}_b(V)G^{-1}.
\]
\(m_0=\sum\|E_b\|\), \(m_1=\sum\|E_b\||z_0|\), \(M_2=\sum\|E_b\|\sigma_2(|z|)\), \(K_b=\tfrac12(m_0M_2+12m_1^2)\).

**Lemma 2.4.** \(\|[X^m,Y^n]\|\le|m||n|\|[X,Y]\|\) for unitaries. **Lemma 2.5.** \(\|\Theta^{o'}_z-\Theta^o_z\|\le e\,\mathrm{inv}_{o,o'}(z)\), \(\|\Theta^o_{z_1}\Theta^o_{z_2}-\Theta^o_{z_1+z_2}\|\le e\,\mathrm{cross}_o(z_1,z_2)\); averages \(\tfrac12\sigma_2(|z|)\), \(\tfrac12\sum_{\mu\ne\nu}|z_{2\mu}||z_{1\nu}|\).

**Theorem T2.** (a) \(e(V)=0\Rightarrow\mathrm{art}_b(V)^2=1\), \(\mathrm{projector}(\mathrm{art}_b(1))=\Pi_b\). (b) \(\|\mathrm{art}_b(V)^2-1\|\le K_b\,e(V)\) for every \(V\). (c) \(e(V)\le1/(2K_b)\Rightarrow\mathrm{Safe}(\mathrm{art}_b(V))\), \(\|\mathrm{art}_b\|\le\sqrt{3/2}\).

(d) Numerical moments (not certified):

| | \(b=3\) | \(b=9\) |
|---|---|---|
| \(m_0\) | 7.5526 | 8.849 |
| \(m_1\) | 4.2147 | 5.401 |
| \(M_2\) | 17.932 | 23.79 |
| \(K_b\) | 174.30 | 280.3 |
| \(e_*=1/(2K_b)\) | \(2.869\times10^{-3}\) | \(1.784\times10^{-3}\) |

\(b=3\): Safe for \(\max_p\|1-U_p\|\le\eta_{\rm art}=1.594\times10^{-4}=1/6275\); admitted fields give \(e\le g(3/40)=0.14989=52.3\,e_*\): **the admitted set is not covered by this bound**. \(b\ge9\): admissibility of the fine field gives \(\|1-V_P\|\le81/120\), no coarse small-field control; a current-level small-field condition (the donor's `Guard`) is a separate input. Numerically the true constant is \(\le0.98\) (Checks); the loss is the \(\ell^1\) moment bound, to be replaced by a sup-norm symbol calculus.

The naive choice \(R=Q_bP_HQ_b^T\) (example in [majorana_fock_and_projector.md](majorana_fock_and_projector.md) T2.5) is **not Safe even at \(U=1\)**: \(\min_p(2Q_3P_HQ_3^T-1)^2=0.0448<\tfrac12\). The τ-relation holds for it, but `reserveP` must be the covariantized free blocked projector above.

(e) Complex slack: \(\|\mathrm{art}_b(x)-\mathrm{art}_b(V)\|\le\Delta(\rho)=\rho\sum\|E_b(z)\||z|_1(1+\rho)^{|z|_1-1}\); \(\|\mathrm{slack}\|<1\iff\Delta<\sqrt2-\sqrt{3/2}=0.18947\); \(b=3\): \(\Delta(1/100)=0.1730\).

## T3. Majorana compatibility and locality of \(\mathrm{funde}_b\)

\(\tau(\varepsilon_b)=\varepsilon_b\), \(\Theta_z^T=\Theta_{-z}\) ⇒ \(\tau(\mathrm{art}_b(V))=\mathrm{art}_b(V)\); for \(e(V)\le e_*\), \(\mathrm{funde}_b=\mathrm{projector}(\mathrm{art}_b)\) is a star projection with \(C\,\mathrm{funde}_b^TC^{-1}=\mathrm{chir}\,\mathrm{funde}_b\,\mathrm{chir}\); Majorana draw (majorana T2.4) with \(N=C\,\mathrm{chir}\). Decay (contour with centre and radius \(c_0=(\sqrt3+1)/(2\sqrt2)\), \(d_\Gamma=2^{-1/2}\)): \(\|\mathrm{funde}_b(x,x')\|\le(1+\sqrt3)e^{-\kappa d_1(x,x')}\), \(\kappa\le\kappa_*\) (\(0.0202\) for \(b=3\), \(0.0159\) for \(b=9\)). Field dependence: \(\le\frac{4c_0}{d_\Gamma^2}N_{\kappa/2}S(\kappa/2)e^{-\kappa r/2}\).

## Checks

Scripts in Claude scratch (not committed), peak memory about 200 MB. Free \(6\times3^3\) (648 dims): \(QQ^T=1\), blocked GW defect \(2.0\times10^{-15}\), \(\varepsilon'^2=1\) to \(4\times10^{-15}\), \(\tau(\varepsilon')=\varepsilon'\), symbol agreement \(3\times10^{-15}\); naive \(2QP_HQ^T-1\) eigenvalues \(\pm0.7454\). Kernel moments at \(N=24,32\) agree to 4–5 digits; \(\max\|E_3\|\) on shells \(|z|_1=0..11\) from \(0.745\) to \(5.7\times10^{-6}\). Adjoint tori \(4\times3^3\), \(6\times3^3\) (kernel truncated at \(|z|_1\le7\)): random fields \((\|\mathrm{art}^2-1\|-\mathrm{base})/e\in[0.13,0.30]\), coherent fields \(0.60\)–\(0.98\); at \(\|1-V_P\|=3/40\): \(\|\mathrm{art}^2-1\|\le0.166\), \(\min|\mathrm{eig}|\ge0.913\). These finite checks do not replace the proofs.
