# Blocked Ginsparg–Wilson relation, massive blocking law, \(\mathbb Z_4\) mass protection and index mod 4

Issue #305, route `adjoint_overlap`, C15 transfer rows "mass / axial law" and "index mod 4" (no donor analogue). Human operator: Li Botao. Author: Claude subagent W5 (Anthropic); host independent floating-point check of T1 (\(R'=1+s\): defect \(2\times10^{-15}\); \(R'=1\): \(0.73\)) and of the boxed law of T2.2 (residual \(6\times10^{-16}\)). Proposed for distinct non-Claude review; no gate claimed.

## 0. Setting

`measure_and_chiral.md` 33–50, 76–98, 136–145, 207–222, 391–436 (GW, \(\delta\lambda=i\alpha\,\mathrm{chir}(1-D)\lambda\)), 460–468, 476–497 (\(\nu=\mathrm{Tr\,chir}(1-D)\)), 509–523; `spectral_mass.md` 33–64, 94–100, 147–166, 207–210; [pfaffian_block_factorization.md](pfaffian_block_factorization.md); `uv20_exact_blocking.md` 36–44, 96–112; `ward20_source_derivative.md` 22–53; `onsite_axial_sources.md` 5–25; `nonabelian_center_index.md` 7–60 (A09) and `nonabelian_index_review.md` 5–15; `smooth_index_bridge.md` 41–177; `gauge_weight.md` 59–95.

\(\gamma_5=\mathrm{chir}\), \(D=\tfrac12(1+\gamma_5\varepsilon)\), \(\gamma_5D+D\gamma_5=2D\gamma_5D\), \(D^\dagger=\gamma_5D\gamma_5\). \(Q\) real, spin-trivial, \(Q\gamma_5=\gamma_5'Q\), \(S=QQ^\dagger\), \(\Pi=Q^\dagger Q\); \(L_m=D_m+s\Pi\), \(G_m=L_m^{-1}\), \(D'_m=1-sQG_mQ^\dagger\). (P): \(a=3,\beta=3^{-1/2},s=1,S=1\); (P\(_b\)): \(S=1\), \(s=2/(b-1)\); (E): \(S=Q^2\). \(\Delta_R(X)=\gamma_5X+X\gamma_5-2X\gamma_5RX\).

## T1. Blocked Ginsparg–Wilson relation

**Lemma M.** \(L=X+s\Pi\) invertible, \(X'=1-sQL^{-1}Q^\dagger\), \(R'=1+sS\):
\[
\Delta'_{R'}(X')=s\,QG\,\Delta_1(X)\,GQ^\dagger .
\]
(Expand \(\Delta_1(X)\) with \(X=L-s\Pi\); the seven sandwiched terms are \(\tilde K\gamma_5',\gamma_5'\tilde K,\tilde K\gamma_5'\tilde K,\gamma_5'S,\gamma_5'S\tilde K,\tilde K\gamma_5'S,\tilde K\gamma_5'S\tilde K\), \(\tilde K=QGQ^\dagger\); both sides agree using \([S,\gamma_5']=0\).)

**Theorem T1.** (a) \(L_0\) invertible ⇒ \(\Delta'_{1+sS}(D'_0)=0\); no inverse of \(D\). (b) \(L_0\) singular ((P), (P\(_b\)) only): \(D'_0=\lim_{m\downarrow0}D'_m=1-sQ(L_0|_{N_0^\perp})^{-1}Q^\dagger\), \(N_0=\ker D\cap\ker Q\), and \(\Delta'_{1+sS}(D'_0)=0\). (c) \(S=1\): \(\hat D'_0=(1+s)D'_0\) satisfies the GW relation (general \(S=QQ^\dagger\): \((1+sS)^{1/2}D'_0(1+sS)^{1/2}\)); (P): \(R'=2\); (P\(_b\)): \(R'=\tfrac{b+1}{b-1}\); (E): \(R'=1+Q^2\). (d) \(D'^\dagger_m=\gamma_5'D'_m\gamma_5'\), \((C'D'_m)^T=-C'D'_m\); \(\hat D'_0\) normal, \(\mathrm{spec}\subset\{|2z-1|=1\}\); \(\ker D'_0=Q\ker D\) chirality by chirality; \(\mathrm{Tr}\,\gamma_5'(1-\hat D'_0)=\nu\) when \(L_0\) invertible.

## T2. Massive blocking law

\[
\Delta_1(D_m)=2m(1-m)(1-D)\gamma_5(1-D),\qquad
\boxed{\Delta'_{R'}(D'_m)=2sm(1-m)\,QG_m(1-D)\gamma_5(1-D)G_mQ^\dagger}
\]
\(S=1\): \(\Delta'_{1+s}(D'_m)\gamma_5'=2sm(1-m)Y_mY_m^\dagger\succeq0\), \(Y_m=QG_m(1-D)\); \(\tau_{1+s}(D'_m)=Z_\tau(m;U)\,\tau_1(D_m)\), \(Z_\tau=s\|QG_m(1-D)\|_2^2/\|1-D\|_2^2\ge0\).

**T2.3.** (P), (P\(_b\)), \(m\in[0,1)\): \(\Delta'_{1+s}(D'_m)=0\iff m=0\) or \(\mathrm{ran}Q^\dagger\subset\ker(1-D)\) (then \(D'_m=(1+s)^{-1}\)). No additive mass term, pointwise in \(U\).

**T2.4.** (P), \(L_0\) invertible: \(\mathrm{spec}\,\hat D'_m\ni\frac{(1+s)m}{s\gamma_k}+o(m)\), \(\gamma_k\in\mathrm{spec}\,\Gamma\subset(0,1]\), \(\Gamma_{ij}=\langle Qv_i,Qv_j\rangle\), \(v_j\) an orthonormal basis of \(\ker D\). On all of Adm \(\gamma_k\in(\tfrac15,1]\), slopes \(2/\gamma_k\in[2,10)\) ([`overlap334-gap-review.md`](../overlap334-gap-review.md), Codex).

**T2.5.** \(\mathrm{Ev}(D'^{-1}_m)-(1+s)=sQ[\mathrm{Ev}(D_m^{-1})-1]Q^\dagger\), \(\mathrm{Ev}(D_m^{-1})-1=m(1-m)F_m\), \(F_m=(1-D^\dagger D)[D^\dagger D+m^2(1-D^\dagger D)]^{-1}\succeq0\).

**T2.6.** The form \(\hat D'_m=m'+(1-m')\,\mathrm{GW}\) holds iff \(\hat D'_m\) is normal with spectrum on the circle of real diameter \([m',1]\); in general \(D'_m\) is not normal and the form fails for every \(m'\). In the commuting case \([\Pi,D]=0\), \(S=1\):
\[
\hat D'_m=m'+(1-m')X_m,\quad m'=\frac{(1+s)m}{s+m},\quad X_m=\kappa_m\hat D'_0[1-(1-\kappa_m)\hat D'_0]^{-1},\ \kappa_m=\tfrac s{s+m};\qquad m'=0\iff m=0 .
\]

## T3. Gauge-averaged statement

Hypothesis: \(QQ^\dagger=1\) ((P)), or \(QQ^\dagger\) a \(U\)-independent scalar. Completing the fine and coarse source contacts gives \(a^{-1}1+\beta^2QQ^\dagger\); for (E), \(QQ^\dagger=Q^2\) depends on the gauge translations and T3 is not proved (review [`donor334-four-reviews.md`](../donor334-four-reviews.md), Codex).

Per \(U\) with \(N_0=0\): \(T'_U=\gamma_5'(1-(1+s)D'_0(U))\) satisfies \(T'^T_UC'D'_0+C'D'_0T'_U=0\), \(\mathrm{Tr}\,T'_U=\nu(U)\); it depends on \(U\) and does not pass through \(\int dU\).

**U-independent operator.** \(\tilde F(\theta)=\int d\chi\,e^{\theta^T\chi}F(\chi)\), \(\kappa=\frac{1+s}a\),
\[
(\mathcal Z_\alpha F)^\sim(\theta)=e^{-\frac\kappa2\theta^TC'\theta}\Big[e^{\frac\kappa2\theta'^TC'\theta'}\tilde F(\theta')\Big]_{\theta'=e^{i\alpha\gamma_5'}\theta},
\]
site-diagonal, \(\mathcal Z_\alpha\mathcal Z_{\alpha'}=\mathcal Z_{\alpha+\alpha'}\), \(\mathcal Z_{2\pi}=1\). Lemma F: \(e^{\frac\kappa2\theta^TC'\theta}\tilde\rho^U_c(\theta)=\hat Z_m(\beta Q^T\theta;U)\), \(\hat Z_m=e^{-\frac12\eta^TC^{-1}\eta}Z_m\). Lemma A (onsite doubled generator \(\mathbb L\), `onsite_axial_sources.md` 7–23): \(\hat Z_0(e^{i\alpha\gamma_5}{}^T\eta;U)=e^{i\alpha\nu(U)}\hat Z_0(\eta;U)\). Hence
\[
\boxed{\mathcal Z_\alpha\rho^U_c=e^{i\alpha\nu(U)}\rho^U_c\quad(m=0,\ \text{every }U)},\qquad
\mathcal Z_\alpha\rho_c=\int dU_{\rm free}\,w\,e^{i\alpha\nu(U)}\rho^U_c .
\]
If \(\nu\in4\mathbb Z\) on \(\mathrm{supp}\,w\): \(\mathcal Z_{\pi/2}\rho_c=\rho_c\).

**Forced coefficient.** \(\hat g=e^{\frac\kappa2\theta^TC'\theta}\tilde\rho_c=\sum_Ig_I\theta_I\); per \(U\), \(g^U_I\ne0\Rightarrow k_+(I)-k_-(I)=\nu(U)\). massTest := same-chirality block of the quadratic part:
\[
\Pi_{\rm same}[M-\kappa ZC']=0,\qquad M_{ab}=\int d\chi\,\chi_a\chi_b\rho_c,\quad Z=\int d\chi\,\rho_c .
\]

**Source of an additive term.** \(\Pi_{\rm same}\Sigma_m=(1-m)p(m)[m^{r+1}F^\perp_m+m^{r-1}P_0]C^{-1}\), so \(\Pi_{\rm same}\Sigma_0(U)\ne0\) only when \(\dim\ker D(U)=2\), which forces \(\nu\equiv2\pmod4\). If \(\nu\in4\mathbb Z\) on \(\mathrm{supp}\,w\):
\[
\mathrm{massTest}(m)=m\,\check Z(m),\qquad m_{\rm out}=Z_m\,m_{\rm in},\ \text{no additive term}.
\]
This is a finite-cutoff selection rule conditional on the index input; \(m_{\rm out}=Z_mm_{\rm in}\) for a local renormalized coefficient further needs the extraction of that coefficient and the uniform renormalization construction.
Iterated steps: \(\kappa_{k+1}=a_{k+1}^{-1}+\beta^2_{k+1}\kappa_k\) ((P): \(\kappa_1=\tfrac23\), \(\kappa_k\to\tfrac12\)); \(\mathcal Z\) commutes with every step.

## T4. Index mod 4

T4.1: \(\nu=-\tfrac12\mathrm{Tr\,sign}H\) is constant on components of the admitted set (\(H^2\ge\tfrac12\)).

T4.2: \(J_H=\mathrm{spinJ}\circ K\) commutes with \(H\), \(J_H^2=-1\);
\[
(-1)^{\nu/2}=\mathrm{sign\,Pf}(C(D_W-1))=\mathrm{sign\,Pf}(CD_{-m})\ (m>0),\qquad
\nu\in4\mathbb Z\iff\mathrm{Pf}(C(D_W(U)-1))>0\iff\dim\ker D(U)\in4\mathbb Z .
\]
T4.3: the real structure alone does not force \(4\mathbb Z\) (random quaternionic-Hermitian \(H\) realize \(\nu\equiv2\)).
T4.4 (proved): \(\nu=0\) on the component of the flat fields (twisted free overlaps, connectedness of flat fields).
T4.5: abelian fields \(U=\mathrm{diag}(u,\bar u)\): \(\nu_{\rm adj}=2\nu_1(u^2)\); with Lüscher's abelian index theorem (external) \(\nu_{\rm adj}\in8\mathbb Z\).
T4.6: \(2\otimes2=\mathrm{adj}\oplus1\) reduction; additivity on \(\mathcal U\times\mathcal U\) would give \(\nu_{\rm adj}=4\nu_{\rm fund}\) (not proved).
T4.7: A09 (`nonabelian_center_index.md` 7–11, commit `dfa1742e`) at \(B=0\) gives \(\nu\in4\mathbb Z\) on the whole admitted set, modulo [E1] Yuan, arXiv:2612.01398v1 §§4.2–4.3, and [E2] Aoki–Fukaya–Furuta–Matsuo–Onogi–Yamaguchi, LMP 116, 57 (2026), Def. 3.3, Lemma 3.4, Thm 3.8. The "open" status of index mod 4 in `CONTINUE.md` 109–111 and in this workstream's map predates A09.

T4.8: without E1 + E2, remaining: \(\mathrm{Pf}(C(D_W(U)-1))>0\) on \(\mathcal U\setminus\mathcal U_0\), or the T4.6 additivity. The statement that an additive term at \(m=0\) comes only from \(\dim\ker D=2\) sectors needs neither.

## Checks

Scripts `check_t1t2.py`, `check_t2b.py`, `check_t3.py`, `check_t4.py` (Claude scratch, not committed). Exact (Fraction, \(N=16\to8\), \(\nu\in\{0,\pm2\}\), \(s\in\{1,2\}\)): Lemma M, T1, the boxed law, \(\ker D'_0=Q\ker D\), \(\mathrm{Tr}\,T'=\nu\); \(D'_m\) not normal and \([D'_m,D'_0]\ne0\); commuting-case Möbius law and \(m'\); E04 law with \(R'=1+Q^2\); singular \(L_0\) limit. Grassmann algebra (8 fine, 4 coarse, 4 source generators): Lemma F to \(3\times10^{-17}\); selection \(k_+-k_-=\nu\) at \(m=0\); same-chirality coefficient \(0\) at \(\nu=0\), \(-0.153\) at \(\nu=2\), broken at \(m=\tfrac14\). Index: 300 random quaternionic-Hermitian \(H\) satisfy T4.2 (232 with \(\nu\equiv0\), 68 with \(\nu\equiv2\)); \(2^4\) adjoint lattice (192 dims): free, flat \(\mathrm{Ad}\)-holonomy and flat abelian fields give \(\nu=0\), \(\min H^2=1\), \(\mathrm{Pf}(C(D_W-1))>0\). These finite checks do not replace the proofs.
