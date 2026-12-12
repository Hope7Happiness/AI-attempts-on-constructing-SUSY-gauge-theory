# Anisotropic adjoint overlap \(D(\xi)\): exact algebra, \(P_{\rm th}\), gap in \(\xi\), temporal kinetic counterterm, \(\beta_E\ne\beta_M\)

Issue #305, route `adjoint_overlap`, C15 row 'symmetry laws' (thermal counterterms). Human operator: Li Botao. Author: Claude subagent W19 (Anthropic); host re-check of (2.1)–(2.3), the Theorem G constants (mpmath), the (2.8) resolvent bound, the (2.9) substitution into [ag L3.3], (3.2)–(3.3') and the (3.8) chiral-block step. Proposed for distinct non-Claude review; no gate claimed.

## 0. Setting

Route (`n1/research/overlap_adjoint_20261205/`): [mc] `measure_and_chiral.md`, [sm] `spectral_mass.md`, [gw] `gauge_weight.md`, [vo] `verify_overlap.py`, [rn] `reflected_null_direction.md`, [fr] `fixed_resolution_chiral_reflection.md`; `claude_donor_transfer/`: [ag] `adjoint_gap_slack_locality.md`, [bm] `blocked_mass_law_and_index.md`, [sw] `sweep_uses_and_thermal_group.md`, [cab] `centre_anchored_block.md`, [cf] `coupling_flow_and_extraction.md`, [cfe] `coupling_flow_exact_sign.md`, [c15] `c15_transfer_map.md`.
Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`, paths under `YM/CF/`: [Gp] `Operator/Gap.lean`, [Gr] `Fir/Graph.lean`, [Sk] `Tap/Sink.lean`, [Ce] `Tap/Cerf.lean`, [Lm] `Tap/Limas.lean`, [Mt] `Tap/Mantel.lean`, [Bz] `Tap/Breeze.lean`, [Gm] `Tap/Gamin.lean`, [Pt] `Tap/Pallet.lean`, [Wt] `Haro/Weight.lean`, [Ul] `Exa/Unload.lean`, [Ag] `Song/Agape.lean`, [St] `Moen/Stave.lean`, [Se] `Operator/Series.lean`.

\(\Lambda=\prod_\mu\mathbb Z_{L_\mu}\), \(L_\tau\) even, \(\tau=3\) (route index 3, \(\gamma_4\)) [sw 0]; gluino antiperiodic in \(\tau\), periodic in space; links periodic [mc 25–26]. \((T_\mu\psi)(x)=s_\mu(x)(1_4\otimes\mathrm{Ad}\,U(x,\mu))\psi(x+\hat\mu)\), \(K_\mu=P^-_\mu T_\mu+P^+_\mu T_\mu^*\) [ag 12–16]; \(\mathrm{lap}_\mu,\mathrm{diff}_\mu,\mathrm{inc}_\mu=\mathrm{lap}_\mu+\gamma_\mu\mathrm{diff}_\mu=1-K_\mu\) [Gp 39–41].
\[
\xi_\tau=\xi,\ \ \xi_s=1\ (s\ne\tau),\ \ \xi>0;\qquad
H_0(\xi)=-1+\sum_\mu\xi_\mu\,\mathrm{inc}_\mu=(2+\xi)-\xi K_\tau-\sum_{s\ne\tau}K_s=H_0(1)+(\xi-1)\mathrm{inc}_\tau ,
\]
\[
H(\xi)=\mathrm{chir}\,H_0(\xi),\quad \varepsilon(\xi)=\mathrm{sgn}\,H(\xi),\quad D(\xi)=\tfrac12(1+\mathrm{chir}\,\varepsilon(\xi)),\quad P(\xi)=\tfrac12(1+\varepsilon(\xi)),\quad D_m(\xi)=m+(1-m)D(\xi),\quad C=\mathrm{spinJ}^{-1}\mathrm{chir}\ [\mathrm{mc}\ 45\text{–}50].
\]
Variant: \(H_0(\xi,r)=-1+\sum_\mu\xi_\mu(r_\mu\mathrm{lap}_\mu+\gamma_\mu\mathrm{diff}_\mu)\); §1 verbatim; §3.3'.

## 1. Exact algebra at each \(\xi\)

(1.1) [Gp 72–83] termwise, \(\xi_\mu\in\mathbb R\): \(\mathrm{inc}_\mu^*\mathrm{chir}=\mathrm{chir}\,\mathrm{inc}_\mu\Rightarrow H_0(\xi)^*\mathrm{chir}=\mathrm{chir}\,H_0(\xi)\Rightarrow H(\xi)^*=H(\xi)\), \(H(\xi)^2=H_0(\xi)^*H_0(\xi)\) [Gp 84–86].

(1.2) \(H(\xi)\) invertible (§2): \(\varepsilon^*=\varepsilon\), \(\varepsilon^2=1\); \(V=\mathrm{chir}\,\varepsilon\) unitary, \(V\,\mathrm{chir}\,V=\mathrm{chir}\,\varepsilon\,\varepsilon=\mathrm{chir}\);
\[
2D\,\mathrm{chir}\,D=\tfrac12(\mathrm{chir}+V\mathrm{chir}+\mathrm{chir}V+V\mathrm{chir}V)=\mathrm{chir}+\tfrac12(V\mathrm{chir}+\mathrm{chir}V)=\mathrm{chir}\,D+D\,\mathrm{chir},\qquad D^*=\tfrac12(1+\varepsilon\,\mathrm{chir})=\mathrm{chir}\,D\,\mathrm{chir}.
\]

(1.3) \(\mathrm{Ad}\,U\), \(s_\mu\) real; \(\gamma_\mu\mathrm{spinJ}=\mathrm{spinJ}\,\bar\gamma_\mu\) [vo 94]; \(\mathrm{chir}\) real, \([\mathrm{chir},\mathrm{spinJ}]=0\); \(\xi\) real \(\Rightarrow\mathrm{spinJ}^{-1}H(\xi)\mathrm{spinJ}=\overline{H(\xi)}\Rightarrow\mathrm{spinJ}^{-1}f(H)\mathrm{spinJ}=f(\bar H)=\overline{f(H)}\) (\(f\) real) \(\Rightarrow D_m(\xi)\mathrm{spinJ}=\mathrm{spinJ}\,\overline{D_m(\xi)}\).

(1.4) (1.2), (1.3), [mc 86–98]: \(D_m(\xi)^TC=CD_m(\xi)\), \((CD_m(\xi))^T=-CD_m(\xi)\); \(\overline{\mathrm{Pf}(CD_m(\xi))}=\mathrm{Pf}(CD_m(\xi))\) [mc 113–134].

(1.5) \(D_m=\tfrac{1+m}2+\tfrac{1-m}2\mathrm{chir}\,\varepsilon\Rightarrow\|D_mv\|\ge\min(m,1)\|v\|\) [mc 172–190]; \(\mathrm{Pf}(CD_1(\xi))=\mathrm{Pf}(C)=1\) [mc 141–145]; continuity in \(m\):
\[
\mathrm{Pf}(CD_m(\xi))>0\ (m>0),\qquad \mathrm{Pf}(CD(\xi))\ge0 .
\]
[sm 66–100] (factorization), [sm 121–166] (monotonicity, \(\mathrm{Pf}(CD_{-m})=(-1)^{\nu/2}\mathrm{Pf}(CD_m)\)): inputs normality of \(D(\xi)\), real structure, \(\mathrm{Pf}(CD_1)=1\); verbatim.
Free (\(U=1\)): \(H_0(\xi;p)=b_\xi+i\sum_\mu\xi_\mu\gamma_\mu\sin p_\mu\), \(b_\xi=-1+\sum_\mu\xi_\mu(1-\cos p_\mu)\); \(\mathrm{spec}\,D(\xi;p)=\tfrac12\big(1+(b_\xi\pm i|a_\xi|)/\omega_\xi\big)\), \(|a_\xi|^2=\sum\xi_\mu^2\sin^2p_\mu\ge\xi^2\sin^2p_\tau>0\) (\(p_\tau=(2n+1)\pi/L_\tau\)) \(\Rightarrow\mathrm{Pf}(CD(\xi))(1)>0\) ([mc 299–327] with weights).

(1.6) Gauge: \(T_\mu(U^h)=GT_\mu(U)G^T\), \(G=\oplus_x1_4\otimes\mathrm{Ad}\,h(x)\) \(\Rightarrow D_m(\xi)(U^h)=GD_m(\xi)(U)G^T\), \([G,C]=0\), \(\det G=1\Rightarrow\mathrm{Pf}\) invariant [mc 152–162]. Charge: \(h\equiv\epsilon=i\sigma_2\) [cab D3].

(1.7) Point group. \(g(x)=Rx+a\), \(R\hat\mu=\epsilon_\mu\widehat{\rho(\mu)}\), \(\sigma_g\), \(M_g\) (signs \(\varsigma_g\), lift \(S_R\)) as [cab D3]. Per direction:
\[
M_gT_\mu(U)M_g^{-1}=\begin{cases}T_{\rho(\mu)}(\sigma_gU)&\epsilon_\mu=+1\\ T_{\rho(\mu)}(\sigma_gU)^*&\epsilon_\mu=-1\end{cases}\quad(\varsigma_g(x)s_\mu(x)=s_{\rho(\mu)}(g(x))\varsigma_g(x+\hat\mu),\ [\mathrm{cab}\ \text{D3, Lemma 1}]),
\qquad S_R\gamma_\mu S_R^{-1}=\epsilon_\mu\gamma_{\rho(\mu)}\ [\mathrm{sw}\ 3.2(2);\ \S6],
\]
\[
\Rightarrow M_gP^\mp_\mu M_g^{-1}=P^{\mp\epsilon_\mu}_{\rho(\mu)},\qquad M_gK_\mu(U)M_g^{-1}=K_{\rho(\mu)}(\sigma_gU),
\]
\[
H_0(\xi)(\sigma_gU)-M_gH_0(\xi)(U)M_g^{-1}=-\sum_\mu(\xi_{\rho(\mu)}-\xi_\mu)\,M_gK_\mu(U)M_g^{-1}
=0\iff\rho(\tau)=\tau\ \text{or}\ \xi=1 .
\]
\(S_R\mathrm{chir}S_R^{-1}=\det R\,\mathrm{chir}\Rightarrow M_g\varepsilon(\xi)(U)M_g^{-1}=\det R\,\varepsilon(\xi)(\sigma_gU)\Rightarrow D(\xi)(\sigma_gU)=M_gD(\xi)(U)M_g^{-1}\), \(g\in P_{\rm th}\ltimes\) translations; \(S_R^TCS_R=C\) [sw 3.2(1)] \(\Rightarrow\mathrm{Pf}(CD_m(\xi)(\sigma_gU))=\det(M_g)^{-1}\mathrm{Pf}(CD_m(\xi)(U))\). For \(\rho(\tau)=\sigma\ne\tau\) (a lattice map only for \(L_\sigma=L_\tau\), all-axis antiperiodic [sw 4.1]): difference \(-(\xi-1)M_g(K_\sigma-K_\tau)M_g^{-1}\ne0\). Group of \(D(\xi)\), \(\xi\ne1\): \(P_{\rm th}\), not \(B_4\) (§6).

(1.8) Index.
\[
\nu(\xi,U)=\mathrm{Tr}\,\mathrm{chir}(1-D(\xi))=\tfrac12\mathrm{Tr}(\mathrm{chir}-\varepsilon(\xi))=-\tfrac12\mathrm{Tr}\,\varepsilon(\xi)\in\mathbb Z\quad[\mathrm{mc}\ 476\text{–}490;\ \mathrm{bm}\ \text{T4.1}].
\]
\((\xi,U)\mapsto\mathrm{Tr}\,\varepsilon\) continuous, integer valued on \(\{H(\xi,U)\ \text{invertible}\}\); segment \([1,\xi]\times\{U\}\subset\) gap domain for \(U\in\mathrm{Adm}\), \(|\xi-1|\le\xi_0\) (§2.6) \(\Rightarrow\)
\[
\nu(\xi,U)=\nu(1,U).
\]
Hence for \(D(\xi)\): [bm T4.2] with \(D_W(\xi)-1=H_0(\xi)\) (\(J_H=\mathrm{spinJ}\circ K\) commutes with \(H(\xi)\) by (1.3)); [bm T4.4] \(\nu=0\) on the flat component; [bm T4.7] (A09, modulo E1, E2) \(\nu(\xi,\cdot)\in4\mathbb Z\) on Adm; axial Jacobian \(e^{-i\alpha\nu(\xi,U)}\) [mc 398–436]; [bm T1–T3] (inputs: GW, \(\gamma_5\)-hermiticity, real structure, \(Q\) real spin-trivial): blocked GW with \(R'=1+s\), massive law, \(\mathcal Z_\alpha\rho^U_c=e^{i\alpha\nu(\xi,U)}\rho^U_c\), \(\nu\in4\mathbb Z\) on supp \(w\Rightarrow m_{\rm out}=Z_mm_{\rm in}\). Not re-derived for \(\xi\ne1\): [bm T2.4] constants (\(\gamma_k\in(\tfrac15,1]\)). \(\dim\ker D(\xi)\) may depend on \(\xi\); \(\nu\) does not.

## 2. Gap, norm, locality, analyticity in \(\xi\)

\(e=\max_{\mu<\nu}\|[T_\mu,T_\nu]\|=g(\max_p\|1-U_p\|)\), \(e\le e_*=g(\tfrac1{120})=\tfrac{\sqrt{57599}}{14400}\), \(1-30e_*=\tfrac12+\varepsilon_1\), \(\varepsilon_1=\tfrac12-\tfrac{\sqrt{57599}}{480}=4.3402966\times10^{-6}\) [ag T1].

(2.1) [Gp 100–109] \(\mathrm{inc}_\mu^*\mathrm{inc}_\mu=\mathrm{inc}_\mu^*+\mathrm{inc}_\mu=2\,\mathrm{lap}_\mu\); \(X_{\mu\nu}=\mathrm{inc}_\mu^*\mathrm{inc}_\nu+\mathrm{inc}_\nu^*\mathrm{inc}_\mu\) [Gp 201]:
\[
H(\xi)^2=1-\sum_\mu\xi_\mu(\mathrm{inc}_\mu+\mathrm{inc}_\mu^*)+\sum_\mu\xi_\mu^2\mathrm{inc}_\mu^*\mathrm{inc}_\mu+\sum_{\mu<\nu}\xi_\mu\xi_\nu X_{\mu\nu}
=1+2\xi(\xi-1)\mathrm{lap}_\tau+\xi\sum_{s\ne\tau}X_{\tau s}+\sum_{s<s';\,s,s'\ne\tau}X_{ss'} .
\]
(\(\xi=1\): [Gp 204–209].)

(2.2) \(0\le\mathrm{lap}_\tau\le2\) [Gp 50–57], \(X_{\mu\nu}\ge-5e\) [Gp 163–196]:
\[
\text{(G2)}\qquad H(\xi)^2\ge1-4\xi(1-\xi)_+-15(1+\xi)e .
\]

(2.3) \(\|\mathrm{inc}_\tau\|^2=\|2\mathrm{lap}_\tau\|\le4\), \(H(\xi)=H(1)+(\xi-1)\mathrm{chir}\,\mathrm{inc}_\tau\), Weyl:
\[
\text{(G3)}\qquad |H(\xi)|\ge\big(\sqrt{1-30e}-2|\xi-1|\big)_+ .
\]

(2.4) \(\|K_\mu\|\le1\) [ag Cor. 2.2]: (G4) \(\|H(\xi)\|\le(2+\xi)+\xi+3=5+2\xi\).

(2.5) Free: \(X_{\mu\nu}(p)=2a_\mu a_\nu\) (\(a_\mu=1-\cos p_\mu\), \(\{\gamma_\mu,\gamma_\nu\}=0\)),
\[
H(\xi;p)^2=1+2\xi(\xi-1)a_\tau+2\xi a_\tau\sum_sa_s+2\sum_{s<s'}a_sa_{s'},\qquad \inf_pH(\xi;p)^2=\min\big(1,(2\xi-1)^2\big)\quad(\xi>\tfrac12),
\]
attained at \(p=(0,0,0,\pi)\) for \(\xi<1\): (G3) sharp in \(\xi\) at \(e=0\).

(2.6) **Theorem G.** \(\xi_0=\tfrac1{20}\), \(U\in\mathrm{Adm}\), \(|\xi-1|\le\xi_0\):
\[
H(\xi)^2\ge\nu_0:=\big(\sqrt{\tfrac12+\varepsilon_1}-\tfrac1{10}\big)^2=0.3685823\ldots,\qquad \|H(\xi)\|\le M_0:=\tfrac{71}{10};
\]
\(\xi\ge1\): \(H(\xi)^2\ge\tfrac12+\varepsilon_1-15e_*(\xi-1)\ge0.4875044\). Donor `Safe` (\(A^2\ge\tfrac12\), \(\|A\|\le16\)) [Se 72–75] for \(\xi\in[1-\xi_-,1+\xi_+]\), \(\xi_-=\tfrac12(\sqrt{\tfrac12+\varepsilon_1}-\sqrt{\tfrac12})=1.5345\times10^{-6}\) (G3), \(\xi_+=\varepsilon_1/(15e_*)=1.7361\times10^{-5}\) (G2); on \(|\xi-1|\le\xi_0\): \(\mathrm{Safe}_{\nu_0}\) [ag T2(c)]. Cap \(\|1-U_p\|\le\tfrac1{173}\): \(e\le g(\tfrac1{173})=0.0115606\); (G3) at \(1-\xi_0\): \(0.501541\); (G2) at \(1+\xi_0\): \(0.644510\) \(\Rightarrow\mathrm{Safe}\) on \(|\xi-1|\le\xi_0\). Threshold: \(e\le\tfrac1{30}\big(1-(\sqrt{1/2}+\tfrac1{10})^2\big)=0.0116193\iff\mathrm{cap}\le0.0058097=1/172.127\).
\[
\sigma(\mathrm{slack}\,H(\xi))\subset\big[1-\tfrac{M_0^2}{256},\,1-\tfrac{\nu_0}{256}\big]=[0.8030859,\,0.9985602].
\]

(2.7) Locality. \(H(\xi)\) range 1 \(\Rightarrow\mathrm{approxP}(H(\xi),k)\) range \(2k-1\) [ag L3.1]; [ag L3.2] bound \(\tfrac12s^k\) independent of \((\nu,M)\); \(\rho_0=1-\nu_0/256\):
\[
\|P(\xi)-\mathrm{approxP}(H(\xi),k)\|\le\tfrac12\rho_0^k,\qquad \|P(\xi)(y,y')\|\le\tfrac12\rho_0^{\lfloor d/2\rfloor}\le e^{-d/1389}\ (d\ge1),\qquad 2/(-\log\rho_0)=1388.11 ;
\]
same for \(D(\xi)(y,y')\), \(y\ne y'\); \(U,V\in\mathrm{Adm}\) equal on \(B(y,2k-1)\): \(\|P_U(\xi)(y,y')-P_V(\xi)(y,y')\|\le\rho_0^k\).

(2.8) Lipschitz in \(\xi\). \(A,B\) hermitian, \(|A|\ge g_A\), \(|B|\ge g_B\):
\[
\mathrm{sgn}A-\mathrm{sgn}B=\frac1\pi\int_{\mathbb R}(A-is)^{-1}(B-A)(B-is)^{-1}ds,\qquad
\|\mathrm{sgn}A-\mathrm{sgn}B\|\le\frac{\|A-B\|}\pi\Big(\int\frac{ds}{g_A^2+s^2}\int\frac{ds}{g_B^2+s^2}\Big)^{1/2}=\frac{\|A-B\|}{\sqrt{g_Ag_B}};
\]
\[
\|D(\xi)-D(\xi')\|=\|P(\xi)-P(\xi')\|\le\frac{|\xi-\xi'|}{\sqrt{g_\xi g_{\xi'}}},\quad \|P(\xi)-P(1)\|\le1.5263\,|\xi-1|\le0.07632,\quad \|\partial_\xi D(\xi)\|\le g_\xi^{-1}\le\nu_0^{-1/2}=1.6472 .
\]

(2.9) Complex \((x,\zeta)\). \(N_\rho\), \(\mathrm{profile}_U\) as [ag 21–24]; \(H(x,\zeta)=\mathrm{chir}\big((2+\zeta)-\zeta K_\tau(x)-\sum_sK_s(x)\big)\). \(x\in N_\rho\) (base \(U\in\mathrm{Adm}\)), \(|\zeta-\xi|\le\rho_\zeta\), \(\xi\in[1-\xi_0,1+\xi_0]\); \(\|K_\mu(x)-K_\mu(U)\|<\rho\) [ag L2.3]:
\[
H(x,\zeta)-H(U,\xi)=\mathrm{chir}\Big((\zeta-\xi)\mathrm{inc}_\tau(U)-\zeta\big(K_\tau(x)-K_\tau(U)\big)-\sum_s\big(K_s(x)-K_s(U)\big)\Big),\quad\|\cdot\|\le\delta:=2\rho_\zeta+(4+\xi_0+\rho_\zeta)\rho,
\]
\[
\|\mathrm{slack}\,H(x,\zeta)\|\le r:=1-\frac{\nu_0+M_0^2-(M_0+\delta)^2}{256}<1\iff\delta<\delta_{\max}=\sqrt{M_0^2+\nu_0}-M_0=0.0259092 .
\]
(a) \(\rho=0\), \(\rho_\zeta=\tfrac1{80}\): \(\delta=\tfrac1{40}\), \(1-r=5.0615\times10^{-5}\). (b) \(\rho=\rho_\zeta=\tfrac1{256}\): \(\delta=0.0236481\), \(1-r=1.2586\times10^{-4}\).
\(\mathrm{polarity}(H(x,\zeta))=\tfrac{H}{16}\sum_kc_k\,\mathrm{slack}^k\) converges uniformly; terms polynomial in \((x,\zeta)\Rightarrow\) holomorphic; \(=\varepsilon(\xi)\) at \((\mathrm{profile}_U,\xi)\) [Se; ag T2]. [ag L3.3]:
\[
\|D(x,\zeta)(y,y')\|\le C_c\,r^{\lfloor d/2\rfloor}\ (d\ge1),\quad C_c=\frac{M_0+\delta}{32\sqrt{1-r}};\qquad \text{(a) }C_c=31.30,\ 2/(-\log r)=39513;\quad\text{(b) }C_c=19.84,\ 2/(-\log r)=15889 .
\]

(2.10) Real analyticity. \(U\in\mathrm{Adm}\), \(\xi\in[1-\xi_0,1+\xi_0]\): \(\zeta\mapsto D(U,\zeta)\) holomorphic on \(|\zeta-\xi|<\tfrac1{80}\); Cauchy, (a):
\[
\|\partial_\xi^nD(\xi)(y,y')\|\le n!\,80^n\,31.30\,(1-5.0615\times10^{-5})^{\lfloor d/2\rfloor}\quad(d\ge1);
\]
(b): jointly real-analytic in (link coordinates, \(\xi\)), uniformly on Adm \(\times[1-\xi_0,1+\xi_0]\).

## 3. Free symbol, kinetic coefficients, donor normal form

(3.1) \(U=1\), \(T_\mu\to e^{ip_\mu}\) [Gp 43–44]: \((\mathrm{chir}H_0(\xi;p))^2=b_\xi^2+\sum\xi_\mu^2\sin^2p_\mu=:\omega_\xi^2\),
\[
\varepsilon(\xi;p)=\mathrm{chir}H_0(\xi;p)/\omega_\xi,\quad D(\xi;p)=\tfrac12\big(1+H_0(\xi;p)/\omega_\xi\big),\quad P(\xi;p)=\tfrac12\big(1+\mathrm{chir}H_0(\xi;p)/\omega_\xi\big).
\]

(3.2)
\[
b_\xi=-1+\tfrac12\sum\xi_\mu p_\mu^2+O(p^4),\quad \omega_\xi=1+\tfrac12\sum(\xi_\mu^2-\xi_\mu)p_\mu^2+O(p^4),\quad \frac{b_\xi}{\omega_\xi}=-1+\tfrac12\sum\xi_\mu^2p_\mu^2+O(p^4),
\]
\[
D(\xi;p)=\tfrac12\sum_\mu\xi_\mu\,i\gamma_\mu p_\mu+\tfrac14\sum_\mu\xi_\mu^2p_\mu^2+O(p^3)\qquad(D+D^*=2D^*D\ \text{at}\ O(p^2)).
\]

(3.3)
\[
c_\mu(\xi)=\xi_\mu:\qquad c_t(\xi)=\xi,\quad c_s(\xi)=1,\quad \frac{c_t}{c_s}(\xi)=\xi,\quad \partial_\xi c_\mu\big|_{\xi=1}=\delta_{\mu\tau},
\]
\[
\partial_\xi D(\xi;p)=\tfrac12\Big(\frac{\mathrm{inc}_\tau(p)}{\omega_\xi}-\frac{H_0(\xi;p)\,\big(b_\xi(1-\cos p_\tau)+\xi\sin^2p_\tau\big)}{\omega_\xi^3}\Big)=\tfrac i2\gamma_\tau p_\tau+\tfrac\xi2p_\tau^2+O(p^3).
\]
\(\xi\mapsto c_t/c_s\) is the identity on \((0,\infty)\): invertible, \(d(c_t/c_s)/d\xi=1\).

(3.3') \(H_0(\xi,r)\): \(b=-1+\tfrac12\sum\xi_\mu r_\mu p_\mu^2\), \(\omega=1+\tfrac12\sum(\xi_\mu^2-\xi_\mu r_\mu)p_\mu^2\Rightarrow b/\omega=-1+\tfrac12\sum\xi_\mu^2p_\mu^2\): \(c_\mu=\xi_\mu\), \(O(p^2)\) term \(r\)-independent; \(\partial_{r_t}c_\mu=0\). Anisotropic Wilson parameter alone does not tune \(c_t/c_s\).

(3.4) Donor objects (read): \(\texttt{potion}\,j\,M\,W\,p=(1-\texttt{boot}\,j\,M\,p)\,W\,p\,\texttt{boot}\,j\,M\,p\) [Lm 16]; \(\texttt{boot}\,j\,M\,p=\texttt{bar}\,j\,M\,p\otimes1\) [Ce 16]; \(\texttt{boot}\,j\,M\,0=1-\texttt{bins}\) [Ce 17], \(\texttt{bins}=\texttt{Aop}\otimes1\) [Sk 48], \(\texttt{Aop}=\tfrac12(1+\mathrm{grading})\) [Gr 13], \(\texttt{bar}\,j\,N\,0=1-\texttt{Aop}\) [Gr 40]; \(\partial_s\texttt{boot}(\texttt{bout}\,i\,s)|_0=\texttt{boom}\,i=\texttt{taxi}\,i\otimes1\) [Ce 37, 20], \(\texttt{taxi}\,i=\tfrac12\mathrm{grading}\,\texttt{zen}(\texttt{step}\,i)=\tfrac i2\gamma_5\gamma_i\) [Ce 18, 24]; \(\texttt{bout}\,i\,t=t\,\texttt{step}\,i\) [Ce 9]; \(\texttt{petal}\,i=\tfrac i2\texttt{Aop}\,\gamma_i\) [Sk 11]; \(\texttt{zest}\,W\,i=\partial_t\texttt{potion}\,W(\texttt{bout}\,i\,t)|_0\), \(\texttt{zeus}\,W=\texttt{spaX}(\texttt{zest}\,W\,0)\,0\) [Lm 56–57]; \(\texttt{spaX}(\texttt{petal}\,i\otimes z)\,j=\delta_{ij}z\) [Sk 37]; `normalization` [Lm 59]; \(\texttt{waveB}\,z=(\texttt{Aop}-\tfrac12)\otimes z\) [Bz 8], `boot_wave` [Bz 22]; `NullW` [Pt 68–70]; `plankP` [Gm 11], `wave_o` [Ul 18].
Not decoded (used only through the cited lemmas): `heroP` internals (`mode`, `loft`, `porchY`, [Haro/Lantern.lean:16]), `headW`, `Reads`, `RailP`, `StackL`, `IncX`, `AxSym` internals (`sings`, `twoU`, `cadence`, `Thera.jazz`, `JetS`), `bar j M` for \(M>1\) (`muff`), `dg`/`partV`/`nursery` in `basisH` [Ul 35].
Product rule (\(W(\texttt{bout}\,i\,\cdot)\) differentiable at 0):
\[
(\ast)\qquad \partial_i\texttt{potion}\,W|_0=-\texttt{boom}_i\,W(0)(1-\texttt{bins})+\texttt{bins}\,\partial_iW(0)\,(1-\texttt{bins})+\texttt{bins}\,W(0)\,\texttt{boom}_i .
\]

(3.5) Route projector 1-jet: \(P(\xi;0)=\tfrac12(1-\mathrm{chir})=1-\texttt{Aop}=\texttt{bar}\,j\,M\,0\); \(\partial_iP(\xi;0)=\tfrac12\mathrm{chir}\,i\xi_i\gamma_i=\xi_i\,\texttt{taxi}_i\). \(\xi=1\): 1-jet of \(\texttt{bar}\,j\,M\) at 0 for every \((j,M)\). ([cfe T4(a)]: \(\texttt{bar}\,j\,1\) is the free projector; not re-derived here.)

(3.6) \(W_\xi:=(P(\xi;\cdot)-P(1;\cdot))\otimes1_3\), \(W_\xi(0)=0\); (\(\ast\)), \(\texttt{Aop}\,\mathrm{chir}=\texttt{Aop}\), \(\texttt{Aop}\gamma_i=\gamma_i(1-\texttt{Aop})\) [Sk 18]:
\[
\texttt{potion}\,W_\xi\,0=0,\qquad
\partial_i\texttt{potion}\,W_\xi|_0=(\xi_i-1)\,\texttt{Aop}\,\texttt{taxi}_i(1-\texttt{Aop})\otimes1=(\xi_i-1)\tfrac i2\texttt{Aop}\gamma_i\otimes1=\delta_{i\tau}\,\texttt{petal}\,\tau\otimes(\xi-1)1_3 .
\]
\(y:=(\xi-1)1_3\in\texttt{SpaceM}_{\rm route}=\mathbb R1_3\) [cf T4]: both \(C_\tau\) conditions [sw M3]; \(\texttt{spaX}\): \(z_t(W_\xi)=\xi-1\), \(z_s(W_\xi)=0\); independent of \((j,M)\) (only \(\texttt{boot}(0)\) enters since \(W_\xi(0)=0\)); exactly linear in \(\xi-1\).

(3.7) Rotation form. Projectors \(P,Q\), \(\|P-Q\|<1\), \(R=(P-Q)^2\) (commutes with \(P,Q\)), \(U'=QP+(1-Q)(1-P)=1+(Q-P)(2P-1)\):
\[
U'^*U'=PQP+(1-P)(1-Q)(1-P)=1-R,\quad U'P=QP=QU',\quad U(P\!\to\!Q)=U'(1-R)^{-1/2}\ \text{unitary},\ UPU^{-1}=Q,
\]
\[
\|U-1\|\le\frac{\|Q-P\|+\|Q-P\|^2}{\sqrt{1-\|Q-P\|^2}} .
\]
(2.8): \(\|P(\xi)-P(1)\|\le0.07632\Rightarrow\|U-1\|\le0.0824\); \(Z_\xi:=\log U(P(1)\!\to\!P(\xi))=\sum_{n\ge1}(-1)^{n+1}(U-1)^n/n\): anti-hermitian, real-analytic in \(\xi\), gauge- and \(P_{\rm th}\)-covariant, real-structure compatible, exponentially local; \(P(\xi)=e^{Z_\xi}P(1)e^{-Z_\xi}\).
Free: \(P(\xi;0)=P(1;0)\Rightarrow Z_\xi(0)=0\), \(Z_\xi=O(p)\); \(e^ZPe^{-Z}-P=[Z,P]+O(p^2)\), \((1-P)[Z,P]P=(1-P)ZP\); \(\texttt{boot}\) and \(P(1;\cdot)\) share the 0-jet \(\Rightarrow(1-\texttt{boot})Z_\xi\texttt{boot}-(1-P(1))Z_\xi P(1)=O(p^2)\):
\[
\texttt{potion}\,(Z_\xi\otimes1_3)\,0=0,\qquad \partial_i\texttt{potion}\,(Z_\xi\otimes1_3)|_0=\delta_{i\tau}\,\texttt{petal}\,\tau\otimes(\xi-1)1_3 .
\]
First order: \(\dot Z:=\partial_\xi Z_\xi|_1=\dot P(2P-1)=(1-P)\dot PP-P\dot P(1-P)=[\dot P,P]\) (\(P\dot PP=0=(1-P)\dot P(1-P)\)).
Donor counterterm chart: `knot_p` \(\texttt{Bop}\,P\,(\exp Z)=(1-P)ZP+\texttt{trick}\,P\,Z\,(\exp Z)\) [Gm 23], \(\texttt{trick}=O(z^2)\) (`starsE` [Gm 36–38]); `plankP` enters through \(\exp(\texttt{dg}(\texttt{partV}\ldots(-\texttt{plankP}\,N\,z)\ldots))\) [Ul 35–39].

(3.8) No site-diagonal \(C_\tau\). Site-diagonal translation-invariant operator \(\Rightarrow\) constant symbol \(W_0\) (as [Ul 18]). Chiral blocks \(W_0=\begin{pmatrix}a&b\\c&d\end{pmatrix}\); donor \(\gamma_i=\begin{pmatrix}0&\sigma_i\\\bar\sigma_i&0\end{pmatrix}\), \((\sigma_0,\sigma_1,\sigma_2,\sigma_3)=(-i\sigma_x,-i\sigma_y,-i\sigma_z,1)\) [vo 41–44]; \(\texttt{taxi}_i=\tfrac i2\begin{pmatrix}0&\sigma_i\\-\bar\sigma_i&0\end{pmatrix}\); (\(\ast\)):
\[
\texttt{potion}\,W_0\,0=\texttt{Aop}W_0(1-\texttt{Aop})=b,\qquad \partial_i\texttt{potion}\,W_0|_0\big|_{b=0}=\tfrac i2\begin{pmatrix}0&a\sigma_i-\sigma_id\\0&0\end{pmatrix}.
\]
Target \(\delta_{i\tau}\texttt{petal}\,\tau\otimes y\) (\(\tau=3\), \(\sigma_3=1\)): \(a-d=y\); \(a\sigma_k=\sigma_kd\) (\(k=x,y,z\)) \(\Rightarrow d=\sigma_ka\sigma_k\ \forall k\); \(a=\alpha+\beta\cdot\vec\sigma\Rightarrow\sigma_ka\sigma_k=\alpha+\beta_k\sigma_k-\sum_{j\ne k}\beta_j\sigma_j\Rightarrow\beta=0\Rightarrow a=d\Rightarrow y=0\). Target \(\sum_i\texttt{petal}\,i\otimes y_i\) solvable \(\iff y_0=\ldots=y_3\) (\(a=\alpha\), \(d=\alpha-y\); \(\texttt{waveB}\): \(\alpha=\tfrac12\)). Strengthens [sw M3]: no site-diagonal operator, any spin structure. Gauge covariance of a field-independent operator \(K\): \(x\ne y\Rightarrow(1\otimes\mathrm{Ad}\,h_x)K_{xy}=K_{xy}\ \forall h_x\Rightarrow K_{xy}=0\) (Ad irreducible, nontrivial) \(\Rightarrow\) site-diagonal. Hence every \(C_\tau\) depends on the links.

(3.9) Range-1 \(C_\tau\): \(C^{\rm nn}_\tau(y)=\tfrac y2\gamma_\tau\mathrm{diff}_\tau\); symbol \(\tfrac i2y\gamma_\tau\sin p_\tau\), \(W(0)=0\), \(\texttt{Aop}\,\tfrac i2\gamma_\tau(1-\texttt{Aop})=\texttt{petal}\,\tau\Rightarrow\partial_i\texttt{potion}|_0=\delta_{i\tau}\texttt{petal}\,\tau\otimes y\). Anti-hermitian; real structure; gauge covariant; \(r_\tau\): \(\gamma_\tau\mapsto-\gamma_\tau\), \(\mathrm{diff}_\tau\mapsto-\mathrm{diff}_\tau\Rightarrow\) invariant; spatial reflections, permutations: invariant.

## 4. Replacement of `plankP`; `treeK` with \((z,\xi)\)

(4.1) [sw M1–M2]: \(\mathrm{AxisP}_{\rm th}W\Rightarrow\texttt{zest}_iW=\texttt{petal}\,i\otimes z_{o(i)}(W)\).

(4.2) Counterterms: \(\texttt{plankP}(z)\) (jet \(z\,\texttt{petal}\,i\ \forall i\) [Bz 22, Ul 18]) \(\oplus\ C_\tau(y)\) (jet \(\delta_{i\tau}y\,\texttt{petal}\,\tau\)); \((z_s,z_t)=(z,z+y)\): onto \(\mathbb R1_3\times\mathbb R1_3\). Realisations of \(C_\tau(y)\), all link dependent (3.8):
(i) \(y\dot Z\), \(\dot Z=[\dot P,P]\) (3.7); (ii) \(C^{\rm nn}_\tau(y)\) (3.9); (iii) the family \(D(\xi)\), \(y=\xi-1\), via \(Z_\xi\) (3.7).
As rotation generators (donor form [Gm 23; Ul 35]): \(X\) anti-hermitian, real-structure compatible, \(P'=e^{yX}P(1)e^{-yX}\Rightarrow\varepsilon'=2P'-1\) hermitian involution \(\Rightarrow D'=\tfrac12(1+\mathrm{chir}\,\varepsilon')\): GW, \(\gamma_5\)-hermitian, real structure, \(CD'\) skew, \(\mathrm{Pf}(CD'_m)>0\) (§1 verbatim); \(\nu(D')=-\tfrac12\mathrm{Tr}\,\varepsilon'=-\tfrac12\mathrm{Tr}\,\varepsilon\) for all \(y\) (no gap needed); (ii): \(\|e^{yX}(x,x')\|\le(|y|/2)^d/d!\). Added to the action (\(D+C_\tau\)) GW fails.

(4.3) Donor `treeK` [Ag 78–82]: \(i\in\Theta S\,r\) [Ag 18–23]; `uZ` (uniform `IncX`), `cZ` (\(\forall X\), \(i\mapsto Z\,i\,X\,1\) continuous) [Ag 76]; \(\ell\): \(\mathrm{StackL}(Q\,i)S=-\texttt{plankP}(\texttt{riseV}\,i)\); \(f(i)=\texttt{zeus}(\texttt{heroP}(\mathrm{StackL}(Z\,i)S))\in\Theta S\,r\) (\(hv\)), continuous (\(\theta S\) [Ag 40–54], `seatC` [Ag 59]); `bow` [St 11]: \(\forall\) finite-dimensional \(E\), continuous \(f:\{\|x\|\le r\}\to\{\|x\|\le r\}\) has a fixed point; `crownZ` [Ul 31] \(\Rightarrow\) `NullW`.

(L) linear: \(E=\texttt{SpaceM}\times\texttt{SpaceM}\) (sup norm; route \(\mathbb R1_3\times\mathbb R1_3\)), \(i=(z,y)\);
\[
\ell_{\rm th}:\ \mathrm{StackL}(Q(z,y))S=-\texttt{plankP}(z)-C_\tau(y),\qquad f(z,y)=\big(z_s(V),\,z_t(V)-z_s(V)\big),\ V=\texttt{heroP}(\mathrm{StackL}(Z(z,y))S);
\]
fixed point \(\Rightarrow\texttt{zest}_i\big(V-\texttt{waveB}\,z-\widehat{C_\tau(y)}\big)=\texttt{petal}\,i\otimes\big(z_{o(i)}(V)-z-\delta_{i\tau}y\big)=0\) \(\Rightarrow\) `NullW` (`mark_T` [Ag 58]). Needs: \(\mathrm{AxisP}_{\rm th}\) of \(V\) and \(\widehat{C_\tau}\); `zeus_cost` per orbit [sw M5] for \(|z_t-z_s|\le r\); `uZ`, `cZ`; \(C_\tau(y)\) as \(\mathrm{StackL}\) of a `RegBudget` (open; `plankP` is `headW` of a site operator [Gm 11]).

(N) nonlinear, \(\xi\) as second parameter: bare kernel \(D(\xi)\), \(\mathrm{StackL}(Q(z))S=-\texttt{plankP}(z)\), \(V(z,\xi)=\texttt{heroP}(\mathrm{StackL}(Z(z,\xi))S)\), \(a(z,\xi)=z_t(V)-z_s(V)\); \(\kappa>0\), \(\xi=1+\tfrac{\xi_0}r\eta\), \(E=\texttt{SpaceM}\times\mathbb R\), \(e(z,\xi)=a(z,\xi)-\kappa(\xi-1)\):
\[
f(z,\eta)=\Big(z_s(V),\ \eta-\frac r{\kappa\xi_0}a\Big)=\Big(z_s(V),\ -\frac r{\kappa\xi_0}e(z,\xi)\Big);
\]
self-map \(\iff|z_s(V)|\le r\) and \(\sup_{\rm box}|e|\le\kappa\xi_0\); fixed point \(\Rightarrow z_s(V)=z\), \(a=0\Rightarrow\) `NullW`\((\texttt{potion}(V-\texttt{waveB}\,z))\). Alternative (Poincaré–Miranda, faces only): \(|z_s(V)|<r\) on \(z=\pm r\); \(a(z,1-\xi_0)<0<a(z,1+\xi_0)\). Free bare value: \(a=\xi-1\) (3.6) \(\Rightarrow\kappa=1\) at level 0; transport through the steps not computed.
Needs in \(\xi\):
(N1) `cZ` in \((z,\xi)\): \(D(\xi)(U)\) real-analytic in \(\xi\), constants uniform on Adm (2.7)–(2.10); Pfaffian minors polynomial in the entries; compact gauge domain, dominated convergence.
(N2) `uZ` uniform on \(|\xi-1|\le\xi_0\): \(\mathrm{Safe}_{\nu_0}\), \(\|H\|\le7.1\) (2.6) in place of `Safe`; locality (2.7); complex slack (2.9).
(N3) \(\sup_{\rm box}|e|\le\kappa\xi_0\): generated anisotropy (winding supports, range tails, \(L_\tau\ne L_\sigma\) [sw 3.7]) bounded by \(\xi_0=\tfrac1{20}\) times the transported slope: open.
(N4) if a tuned parameter must be holomorphic in the coupling \(b\) ([c15 30], `Certified` clause 2): joint holomorphy of \(a\) in \((b,\xi)\) (\(\xi\)-disc radius \(\tfrac1{80}\), (2.9)(a)) and \(\partial_\xi a\ne0\Rightarrow\xi_*(b)\) holomorphic (holomorphic implicit function theorem); `bow` gives existence only. Whether the donor applies clause 2 to the Brouwer-selected \(z\): not checked.
(L) vs (N): (L) keeps `mark_T` linearity, \(C_\tau\) link dependent; (N) keeps the exact overlap at every parameter value; (N) \(=\) (L) with \(C_\tau(y)\to Z_{1+y}\), equal free 1-jets (3.6)–(3.7).

## 5. Gauge side, \(\prod_PW_{\beta_{o(P)}}(U_P)\), \(o(P)=E\ (\tau\in P)\), \(M\) (else)

| route statement | survives \(\beta_E\ne\beta_M\) |
|---|---|
| [gw 24–77] support, cap \(\|1-U_p\|<\tfrac1{120}\) | yes: support from \(w\) only |
| [gw 88–93] \(H^2\ge\tfrac12\) | yes; \(D(\xi)\): §2 |
| [gw 104–152] positive type of \(W_\beta\) | yes, per orbit, \(\beta_E,\beta_M\ge0\) |
| [gw 154–193] temporal transfer \(T=PMKMP\ge0\) | yes: \(K\) from temporal plaquettes (\(W_{\beta_E}\) positive type, \(\beta_E\ge0\)); \(M\) from spatial plaquettes (\(W_{\beta_M}\ge0\), any real \(\beta_M\)) |
| [gw 195–199], [mc 541] joint RP | open, unchanged |
| [gw 201–245] Haar integration by parts | yes, \(W_{\beta_{o(p)}}\) in the middle line; open domain \(\|1-U_p\|<\tfrac1{100}\): \(1-30g(\tfrac1{100})=0.400008\); \(D(\xi)\): \(H(\xi)^2\ge(\sqrt{0.400008}-2|\xi-1|)^2\ge0.2835\) (\(|\xi-1|\le\tfrac1{20}\)) |
| [gw 247–263] | unchanged |
| [sm 19–182] | \(\beta\)-independent; \(D(\xi)\): (1.5) |
| [sm 184–226] \([m^j]Z_m\ge0\), \(Z_0\le Z_{m_1}\le Z_{m_2}\), \(m^{6|\Lambda|}Z_1\le Z_m\le Z_1\) | yes: needs only an \(m\)-independent nonnegative gauge factor |
| [mc 289–332] \(Z_0>0\) | yes: \(W_{\beta_E},W_{\beta_M}>0\) near 1; free \(D(\xi)\) nonsingular (1.5) |
| [mc 342–386] source bound | \(\beta\)-independent |
| [rn 7–25, 35] layer structure \(B\) (spatial), \(K\) (temporal), \(K\) inversion symmetric, support radius \(h_*\) | gauge inputs yes; certificate [rn 54] computed for \(D(1)\) only |
| [fr 31, 40] onsite reflected bound | weights: yes for \(\beta_E,\beta_M\ge0\); \(D(\xi)\) not re-checked |
| [sw M7–M9] | two `lureC`, two \(\Delta\), second test plane |

\(e^{(\beta/2)\mathrm{Tr}\,U}\) entire in \(\beta\): joint holomorphy in \((\beta_E,\beta_M)\) at fixed \(w\).

## 6. Checks

Floating point (numpy/LAPACK, dense, double); scripts `w19_check.py`, `consts.py`, receipt `w19_receipt.json` in Claude scratch, not committed. Finite checks; not proofs.

(6.1) Free symbol (§3). \(c_\mu\) from \(\partial_{p_\mu}D(\xi;0)=\tfrac i2c_\mu\gamma_\mu\), \(\xi\in\{0.8,0.9,0.95,1,1.05,1.1,1.25\}\): \(c=(1,1,1,\xi)\), \(|c_t/c_s-\xi|\le2.0\times10^{-11}\). \(O(p^2)\) of (3.2): residual\(/|p|^3=0.031\). \(P(1;0)-(1-\texttt{Aop})=0\); \(\max_i\|\partial_iP(1;0)-\texttt{taxi}_i\|=8.3\times10^{-12}\). (3.6), \(\xi\in\{0.9,0.95,1.05,1.1\}\): \(\max\|\partial_i\texttt{potion}\,W_\xi|_0-(\xi_i-1)\texttt{petal}_i\|=2.4\times10^{-12}\); \(\texttt{spot}\): \(z_i=\xi_i-1\) to \(10^{-7}\). \(\texttt{spot}(\texttt{petal}\,i)\,j=\delta_{ij}\) exact; `boot_wave` exact. (3.9): \(2.1\times10^{-11}\). (3.8), least squares over all \(4\times4\) \(W_0\): residual \(0.612372=\sqrt{3/4}\,\|\text{target}\|\) (\(\|\text{target}\|=0.707107\)); isotropic target \(1.6\times10^{-16}\). (3.3'): \(c_\mu\) unchanged under \(r_t\). (2.5), \(13^4\) grid on \([-\pi,\pi]^4\): \(\min H^2=0.81\) (\(\xi=0.95\)), \(1.0\) (\(\xi=1.05\)) \(=\min(1,(2\xi-1)^2)\). Spin lifts \(S_a=i\,\mathrm{chir}\,\gamma_a\), \(S_{ab}=i(\gamma_a-\gamma_b)\mathrm{chir}/\sqrt2\): \(S\gamma S^{-1}\), \(S^TCS=C\) to \(2.2\times10^{-16}\).

(6.2) Lattice \((3,3,3,6)\), \(\tau\) antiperiodic, \(\dim=1944\); \(\xi\in\{0.95,0.975,1,1.025,1.05\}\). Fields: free; random_A, random_B: \(U(x,\mu)=h_xe^{iv\cdot\sigma}h_{x+\hat\mu}^{-1}\), \(h\) Haar, \(|v|\le0.00206\); single_link: one link \(\|1-U\|=\tfrac1{120}(1-10^{-9})\), gauge rotated; flat_holonomy: \(U(x,\tau)=e^{i\pi\sigma_3/12}\), gauge rotated (adjoint charges \(\pm1\) periodic in \(\tau\)).

| field | cap | \(e\) | \(\min H^2\) at \(\xi=0.95,0.975,1,1.025,1.05\) | \(\max(\text{G2},\text{G3}^2)\) at same \(\xi\) | \(\dim\ker D\) |
|---|---|---|---|---|---|
| free | 0 | 0 | 0.822728, 0.909031, 1.000000, 1.006866, 1.014067 | 0.810000, 0.902500, 1.000000, 1.000000, 1.000000 | 0 |
| random_A | 0.0067707 | 0.0135412 | 0.822407, 0.908696, 0.998573, 1.006495, 1.013692 | 0.413919, 0.501341, 0.593763, 0.588685, 0.583607 | 0 |
| random_B | 0.0052730 | 0.0105460 | 0.822385, 0.908671, 0.998531, 1.006466, 1.013666 | 0.501530, 0.590075, 0.683620, 0.679665, 0.675711 | 0 |
| single_link | 0.0083333 | 0.0166665 | 0.822630, 0.908930, 0.999380, 1.006756, 1.013956 | 0.368582, 0.431793, 0.500004, 0.493754, 0.487504 | 0 |
| flat_holonomy | \(10^{-15}\) | \(10^{-15}\) | 0.810000, 0.902500, 1.000000, 1.000000, 1.000000 | 0.810000, 0.902500, 1.000000, 1.000000, 1.000000 | 8 |

\(e\) computed \(=\max\|[T_\mu,T_\nu]\|=g(\mathrm{cap})\) (random_A: \(0.013541232\) both). single_link: \(e=e_*(1-O(10^{-9}))\); G2 at \(1.05\): \(0.487504\) (2.6); G3\(^2\) at \(0.95\): \(\nu_0\). flat_holonomy: \(\min H^2=(2\xi-1)^2\) at \(\xi<1\) (\(p=(0,0,0,\pi)\) reached): (G2) attained.
\(\|H(\xi)\|\in[5.5025,5.7974]\le5+2\xi\). \(\nu=-\tfrac12\mathrm{Tr}\,\varepsilon\): \(|\nu|\le2.2\times10^{-13}\), all fields, all \(\xi\).
Identities, max entry over all fields and \(\xi\): GW \(1.2\times10^{-14}\); \(\gamma_5\)-herm. \(5.3\times10^{-16}\); \(DJ-J\bar D\) \(5.0\times10^{-15}\); \((CD)^T+CD\) \(5.0\times10^{-15}\); \(K^TCD+CDK\) (\(K=\mathrm{chir}(1-D)\)) \(5.9\times10^{-15}\); (G1) \(1.4\times10^{-14}\). Free: \(D\) on plane waves vs \(D(\xi;p)\), 4 momenta: \(\le3.8\times10^{-14}\).
(2.8): \(\|D(\xi)-D(1)\|\) vs \(|\xi-1|/\sqrt{g_\xi g_1}\): \(\xi=0.95\): \(0.02630\le0.05252\); \(0.975\): \(0.01282\le0.02561\); \(1.025\): \(0.01220\le0.02497\); \(1.05\): \(0.02380\le0.04985\) (random_A; other fields: norms within \(10^{-5}\), bounds within \(2\times10^{-4}\), all \(\le\) bound).

(6.3) Pfaffian (pivoted skew elimination), \(\mathrm{Pf}(CD_m)/\mathrm{Pf}(C)\):

| field | \(\xi\) | \(m\) | phase | \(\log\lvert\mathrm{Pf}\rvert\) | \(\tfrac12\log\lvert\det D_m\rvert\) |
|---|---|---|---|---|---|
| free | 0.95 | 0 | \(1+4\times10^{-17}i\) | \(-54.250671\) | \(-54.250671\) |
| free | 1.05 | 0 | \(1+5\times10^{-16}i\) | \(-52.275717\) | \(-52.275717\) |
| random_A | 0.95 | 1/4 | \(1-1\times10^{-16}i\) | \(-47.605145\) | \(-47.605145\) |
| random_A | 1.05 | 1/4 | \(1+2\times10^{-16}i\) | \(-46.277145\) | \(-46.277145\) |
| flat_holonomy | 0.95 | 1/16 | \(1+2\times10^{-16}i\) | \(-57.627043\) | \(-57.627043\) |
| flat_holonomy | 1.05 | 1/16 | \(1+3\times10^{-15}i\) | \(-56.069302\) | \(-56.069302\) |

\(|\text{phase}-1|\le3\times10^{-14}\); \(\det\) phase \(1\).

(6.4) Complex \(\zeta\), \(\|1-H(\zeta)^2/256\|\) vs (2.9) \(r\) (\(\rho=0\)): \(\zeta=0.95+\tfrac i{256}\): \(\le0.996836\) (\(r=0.998994\)); \(1.05-\tfrac i{256}\): \(\le0.996094\) (\(r=0.998994\)); \(1+\tfrac i{80}\): \(\le0.996101\) (\(r=0.999949\)); all five fields.

(6.5) Symmetry, \(\|D(\xi)(V)-MD(\xi)(U)M^{-1}\|_{\max}\): gauge (random \(h\)): \(3.4\times10^{-15}\) (random_A, \(\xi=1.05\)), \(3.3\times10^{-15}\) (flat, \(\xi=0.95\)). \(P_{\rm th}\) ([cab D3] link map, \(\varsigma_g\), \(S_R\)): \(\tau\)-reflection \(a_\tau=2\) and \(a_\tau=5\), \(x_1\)-reflection, \(x_1\leftrightarrow x_2\), \(\tau\)-translation by 1 (seam crossing): \(\le4.8\times10^{-15}\), both fields.
\(B_4\): \((3,3,3,3)\), antiperiodic in all four axes, \(|v|\le0.002\):

| \(\xi\) | \(x_1\leftrightarrow\tau\) | \(x_1\leftrightarrow x_2\) |
|---|---|---|
| 1 | \(1.9\times10^{-15}\) | \(2.1\times10^{-15}\) |
| 1.05 | \(4.8\times10^{-3}\) | \(2.1\times10^{-15}\) |

(6.6) Peak resident set \(1.13\) GB (`/usr/bin/time -l`), wall time 503 s.
