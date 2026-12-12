# Route `massive`: free constants, historical interval claim and corrected status

> **Review correction, 2026-12-12:** The original complete-cover claim at the
> exact threshold \(3/20\) is invalidated. The interval-box and center calls
> could use different retained alias sets in their mean-value comparison.
> The old receipt now has `certified: false`; its statistics, logs, and
> previous numerical consequences are historical claims, not a valid proof.
> The repaired complete cover remains incomplete at this publication
> checkpoint. See [the independent review](pr381_independent_review.md)
> and the repaired receipt status in
> [along_certified_constants/](along_certified_constants/).
>
> Independently of that numerical replay,
> [the exact all-level calculation](all_level_free_gap_exact.md) proves
> \(\|X_K(1)^{-1}\|\le702027/256\) at every blocking level, including
> the infinite level. This quantifies the existing qualitative free-gap
> theorem in [W31](along_levels_uniform.md); the latter already proves
> existence of a common curved-field threshold. The separate
> [evaluated analytic constants](all_level_evaluated_constants_exact.md)
> now prove the exact actual-field condition \(\eta_b\le2^{-7001}\),
> with \(\|X_K(V)^{-1}\|\le2^{3585}\) at every physical blocking level.
> These new powers-of-two bounds do not reinstate the old interval claim
> or certify the old decimal tables. No C15 score change is claimed.


**Original author record (historical numerical claim; superseded by the review correction above).** Issue #305, route `adjoint_overlap`, C15 row 'one-step interface' (donor `massive`; certified constants for [along_all_levels.md] Theorem 2). Human operator: Li Botao. Author: Claude subagent W39 (Anthropic); host re-check of the b = 1 consequences by hand (\(X^{-1}=1+iH\Rightarrow\mathrm{Re}\,X=(1+H^2)^{-1}\); \(\lambda_{\min}(\mathrm{Re}\,\hat X_K)>0.15\Rightarrow\Vert H\Vert^2<\tfrac1{0.15}-1\), \(\Vert H\Vert<2.3805\), \(\Vert\hat b\Vert<2.5820\), \(\delta=\Vert H\Vert(1+\Vert H\Vert^2)^{-1/2}<0.92196\)); cover (3319 s) not replayed by the host. Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, rigour

Route `claude_donor_transfer/` (read only): [aal] `along_all_levels.md` (§2 (2.1)–(2.7), §5, §6, §8), `along_all_levels/w30_sym.py`; [aui] `along_uniform_inverse.md`; [bus] `blocked_art_uniform_safe.md`, `blocked_art_uniform_safe/w26_ivl_w11.py` (W11/W26 intervals).
Folder [along_certified_constants/](along_certified_constants/): `w39_cert.py` (repaired cover program; complete replay pending), `w39_check.py` (float checks), `run_guard.sh` (copy of `along_all_levels/run_guard.sh`), outputs `cert_b*_mu*.json`, `check.json`, logs `log_*.txt`, `time_*.txt` (`/usr/bin/time -l`), `explore/` (float exploration, not used in any bound).
Usage: `python3 -I <script> ROUTE_DIR [args] [out.json]`; every run under `run_guard.sh` (kill above 1900 MB), `OMP_NUM_THREADS=MKL_NUM_THREADS=OPENBLAS_NUM_THREADS=1`, one process at a time.
**Historical arithmetic description, replaced in the repaired program:** Rigour: binary64; every elementary operation of `w26_ivl_w11.R` rounded outward by `nextafter`; libm `sin`, `cos` widened by \(2\times10^{-15}\) relative \(+10^{-15}\) absolute (as W26); float sums of \(n\) terms widened by \(2n\,2^{-53}\sum|\cdot|\); `numpy.linalg.eigh` only produces congruence matrices \(V\), whose use is certified by \(\|V^HV-1\|_\infty<\frac12\) in interval arithmetic.

## 1. Historical numerical claim; no completed repaired certificate

(1.1) Historical reported claim for (2.7) of [aal], invalidated by the alias-selection defect. Original files: `w39_cert.py`, `cert_b1_mu0.15.json`. The following table is retained only as the original unverified claim; float column: [aal (2.7)].

| \(b\) | historical claim (not certified): \(\min_k\lambda_{\min}(\mathrm{Re}\,\hat X_K)>\) | \(\sup_k\|\hat b\|<\) | \(\sup_k\|H_b\|<\) | \(\delta_{\rm free}(b)<\) | \(\min_k\sigma_{\min}(\hat X_K)>\) | float \(\sup\|\hat b\|\), \(\sup\|H_b\|\), \(\delta_{\rm free}\), \(\min\sigma_{\min}\) |
|---|---|---|---|---|---|---|
| 1 | 0.15 | 2.5820 | 2.3805 | 0.92196 | 0.38729 | 2.150290, 1.903614, 0.885283, 0.465054 |
| 3, 9, 27, 81, \(\infty\) | — | — | — | — | — | [aal (2.7)] (float) |

**Historical run report, invalid as a certificate:** \(b=1\) cover: 203339 boxes tested, 146762 reported accepted (all by (C.5)(ii)), depths 1–7, none failed; 3319 s; peak RSS 257 MB (`time_cert_b1_mu0.15.txt`).
**Conditional consequence only; the required repaired bound has not been established:** \(V=1\), \(b=1\), \(\mathbb Z^4\): \(X_K(1)\) has symbol \(\hat X_K\) [aal (2.3)] \(\Rightarrow\|X_K(1)^{-1}\|=\sup_k\|\hat b\|<2.5820\), \(\delta_1(V{=}1)<0.92196\).
(1.2) The old sampled-table inputs of Theorem 2 are unchanged. A distinct, evaluated analytic choice of the actual coarse-field threshold and complete kernel budgets is proved in [all_level_evaluated_constants_exact.md](all_level_evaluated_constants_exact.md); it does not certify the decimal entries below.
(1.3) O3 of [aal]: forms of \(\hat X_K\), \(\mathrm{Re}\,\hat X_K\) regular at \(k=0\): (C.3)–(C.4).

## 2. Exact reductions

(C.1) Domain. \(k\mapsto k+2\pi e_\mu\): \(p_l\mapsto p_{l+e_\mu}\) (indices mod 3, \(p\) mod \(2\pi\)), \(v_b\), \(\prod_\mu\frac{1+2\cos p_\mu}3\), \(e^{ip\cdot\mathbb 1}\) \(2\pi\)-periodic \(\Rightarrow\hat X_K(k+2\pi e_\mu)=\Pi\hat X_K(k)\Pi^{-1}\), \(\Pi\) a block permutation. Reflection \(R\) of \(\mathbb R^4\) in a hyperplane \(n^\perp\) of the hyperoctahedral group (\(n=e_\mu\) or \(\frac{e_\mu-e_\nu}{\sqrt2}\)): \(v_b(Rp)=Rv_b(p)\) ((2.1): \(\sin\) odd, \(\cos\), Fejér weight even, \(n\)-sum symmetric), \(p_l(Rk)\equiv Rp_{l'}(k)\) (mod \(2\pi\)), \(|q_l|\) invariant, \(q_l(Rk)=e^{i\phi_l}q_{l'}(k)\);
\[
S=\slashed n\gamma_5:\quad S\gamma_\nu S^{-1}=\gamma_\nu-2n_\nu\slashed n,\quad S\chi S^{-1}=-\chi\ \Rightarrow\ S\slashed vS^{-1}=\slashed{(Rv)},\quad S(\chi M)S^{-1}=-\chi SMS^{-1};
\]
in \(\hat X_K=\hat D+\hat Q^\dagger\chi(\hat D_c-1)\hat Q\hat c\) the factor \(\chi\) appears twice in the second term (\(\hat c=\chi(2\hat D-1)\)), signs cancel; the phases \(e^{i\phi_l}\) (blocks \(\bar q_l(\cdot)q_m\)) are removed by the diagonal unitary \(\oplus_le^{i\phi_l}1_4\). Hence \(\hat X_K(Rk)\) is unitarily equivalent to \(\hat X_K(k)\), and
\[
\sup_{k\in\mathbb R^4}f(\hat X_K(k))=\sup_{k\in F}f(\hat X_K(k)),\qquad F=\{0\le k_1\le k_2\le k_3\le k_4\le\pi\},
\]
for every unitarily invariant \(f\) (\(\|\hat b\|\), \(\|H_b\|\), \(\sigma_{\min}\), \(\lambda_{\min}(\mathrm{Re}\,\cdot)\)). Float check: (C.7)(d).

(C.2) Normal form. (2.3): \(\hat X_K^{-1}=1+iH\), \(H=H^*\) (\(k\notin2\pi\mathbb Z^4\)) \(\Rightarrow\)
\[
\mathrm{Re}\,\hat X_K=\tfrac12\big[(1+iH)^{-1}+(1-iH)^{-1}\big]=(1+H^2)^{-1},\qquad \lambda_{\min}(\mathrm{Re}\,\hat X_K)=\frac1{1+\|H\|^2}=\sigma_{\min}(\hat X_K)^2,
\]
\[
\|\hat b\|^2=1+\|H\|^2=\lambda_{\min}^{-1},\qquad \delta=\frac{\|H\|}{(1+\|H\|^2)^{1/2}}=(1-\lambda_{\min})^{1/2}\quad((2.4)).
\]
\(\mathrm{Re}\,\hat X_K\) is continuous on \(\mathbb R^4\) ((2.6)); \(\lambda_{\min}(\mathrm{Re}\,\hat X_K(k))>\mu\) on \(F\) \(\Rightarrow\) \(\sup_{k\notin2\pi\mathbb Z^4}\|\hat b\|<\mu^{-1/2}\), \(\sup\|H_b\|<(\mu^{-1}-1)^{1/2}\), \(\delta_{\rm free}(b)<(1-\mu)^{1/2}\), \(\min\sigma_{\min}>\mu^{1/2}\) (minimum over compact \(F\)).

(C.3) Forms regular at \(k=0\) (O3). \(v\in\mathbb R^4\), \(\slashed v^2=v^2\):
\[
D=(1-i\slashed v)^{-1}=\alpha+i\slashed\beta,\quad \alpha=\frac1{1+v^2},\ \beta=\frac v{1+v^2};\qquad \mathrm{Re}\,D=\alpha,\quad D-1=(\alpha-1)+i\slashed\beta,\quad c=\chi\big((2\alpha-1)+2i\slashed\beta\big).
\]
\(w:=v/v^2\) (\(v=w/w^2\)): \(\alpha=\frac{w^2}{1+w^2}\), \(\beta=\frac w{1+w^2}\). (2.1) at level \(b\), \(t_n=\frac{p+2\pi n}b\), \(g(t)=\frac{\sin t}{\omega+\kappa}\), \(\kappa=\sum(1-\cos t)-1\), \(\omega=(\kappa^2+S)^{1/2}\), \(S=\sum\sin^2t\):
\[
\omega^2-\kappa^2=S\ \Rightarrow\ g=\frac{w_s}{w_s^2},\quad w_s(t)=\frac{\sin t}{\omega-\kappa},\qquad \omega\pm\kappa=\frac S{\omega\mp\kappa},
\]
\[
v_b(p)=A\,g(t_0)+r,\quad A=\theta_bF_0(p),\quad r=\theta_b\sum_{n\ne0}F_n(p)g(t_n)\quad(b=1:\ A=1,\ r=0),
\]
\[
F_n(p)=\prod_\mu f(p_\mu,n_\mu),\quad f(p,0)=\Big(\frac{\mathrm{sinc}(p/2)}{\mathrm{sinc}(p/2b)}\Big)^2,\quad f(p,n)=\frac{\sin^2(p/2)}{b^2\sin^2\frac{p+2\pi n}{2b}}\ (n\ne0),
\]
\[
v_b=\frac u{w_s^2},\quad u=Aw_s+w_s^2r,\quad u^2=w_s^2\,\mathrm{den},\quad \mathrm{den}=A^2+2A\,w_s\!\cdot r+w_s^2r^2\ \Rightarrow\ w=\frac{v_b}{v_b^2}=\frac u{\mathrm{den}} .
\]
\(p\to0\): \(w_s\to0\), \(A\to\theta_b\), \(\mathrm{den}\to\theta_b^2\): \(w\), \(\alpha\), \(\beta\) analytic at \(p=0\). Coarse symbol ((2.1)), \(s=|q_0|^2\), \(r_c=\sum_{l\ne0}|q_l|^2v_b(p_l)\):
\[
v_c=t\big(s\,v_b(p_0)+r_c\big)=A_c\,g(t_0)+r'_c,\qquad A_c=tsA,\quad r'_c=t\big(s\,r(p_0)+r_c\big),
\]
same \(w\)-form; \(k\to0\): \(A_c\to t\theta_b\). Every enclosure is the intersection of the \(v\)-form and the \(w\)-form (an invalid form, division by an interval containing 0, gives \((-\infty,\infty)\)).

(C.4) Reduction of \(\mathrm{Re}\,\hat X_K-\mu\) to \((4N_S+8)\times(4N_S+8)\) (Haynsworth). (2.2)–(2.3) at \(V=1\): \(\hat X_K=\hat D+UW\), \(U_l=\bar q_l\chi(D_c-1)\), \(W_l=q_lc_l\) (\(4\times4\) blocks, \(l\in\{0,1,2\}^4\)):
\[
\mathrm{Re}\,\hat X_K-\mu=\Delta+GJG^*,\quad \Delta=\oplus_l(\alpha_l-\mu)1_4,\quad G=[U,W^*],\quad J=\tfrac12\begin{pmatrix}0&1_4\\1_4&0\end{pmatrix},\quad \mathrm{In}(J)=(4,4,0),
\]
\[
G_l=\bar q_l\,[\chi(D_c-1),\,c_l],\qquad G_l^*G_l=|q_l|^2\begin{pmatrix}(1-\alpha_c)1_4&P_l\\P_l^*&1_4\end{pmatrix},\quad P_l=(D_c-1)^*(2D_l-1)
\]
(\((D_c-1)^*(D_c-1)=\frac{v_c^2}{1+v_c^2}=1-\alpha_c\), \(c_l^*c_l=1\)). \(\mathcal K=\begin{pmatrix}\Delta&G\\G^*&-J^{-1}\end{pmatrix}\); \(S\ni0\) a set of \(N_S\) aliases, \(\Delta_r=\oplus_{l\notin S}(\alpha_l-\mu)1_4>0\) assumed; Haynsworth twice:
\[
\mathrm{In}\,\mathcal K=\mathrm{In}(-J^{-1})+\mathrm{In}(\mathrm{Re}\,\hat X_K-\mu)=\mathrm{In}\,\Delta_r+\mathrm{In}\,K',
\]
\[
K'=\begin{pmatrix}\oplus_{l\in S}(\alpha_l-\mu)1_4&\big(a_l\chi(D_c-1)\big)_{l\in S}&\big(a_lc_l\big)_{l\in S}\\ \cdot&-\Omega_0(1-\alpha_c)1_4&-2-P\\ \cdot&\cdot&-\Omega_01_4\end{pmatrix}\ (\text{Hermitian, }4N_S+8),\qquad \omega_l=\frac{|q_l|^2}{\alpha_l-\mu}\ (l\notin S),
\]
\[
\Omega_0=\sum_{l\notin S}\omega_l,\quad \Omega_1=\sum_{l\notin S}\omega_l(2\alpha_l-1),\quad B=\sum_{l\notin S}\omega_l\beta_l,\quad P=\sum_{l\notin S}\omega_lP_l=(\alpha_c-1)\Omega_1+i\big(2(\alpha_c-1)\slashed B-\Omega_1\slashed\beta_c\big)+2\slashed\beta_c\slashed B,
\]
\(a_l=\prod_\mu\frac{1+2\cos p_{l\mu}}3\) (phases of \(\bar q_l\), \(l\in S\), removed by the congruence \(\oplus_{l\in S}e^{i\phi_l}1_4\oplus1_8\)). Dimensions \(324+8=4(81-N_S)+(4N_S+8)\):
\[
\mathrm{Re}\,\hat X_K-\mu>0\iff\mathrm{In}\,\mathcal K=(328,4,0)\iff\mathrm{In}\,K'=(4N_S+4,4,0)\qquad(\alpha_l>\mu,\ l\notin S).
\]
\(K'\) contains only \(\alpha_l,\beta_l,|q_l|^2,a_l\) and \(\alpha_c,\beta_c\): regular at \(k=0\) by (C.3). The repaired program chooses the retained alias set once from the interval box, records it, and passes exactly that same ordered set to the center evaluation and every derivative. Selection may differ between distinct boxes. The previous code selected it again at the center; that implementation did not satisfy the stated fixed-set premise.

(C.5) Box test, box \(Q=\prod_\mu[k_\mu^-,k_\mu^+]\), centre \(k_c\), half-widths \(h_\mu\); required: \(\alpha_l>\mu\) (\(l\notin S\)) on \(Q\) (interval lower bound) and one of
**Required implementation condition:** the same retained alias set is frozen throughout the interval derivative and center calculations for this box. The repaired program enforces this condition explicitly.
(i) direct: \([K']\supset K'(Q)\) (interval evaluation of (C.3)–(C.4)); \(V\) eigenvectors of \(\mathrm{mid}[K']\), \(e_V\ge\|V^HV-1\|_\infty\), \(e_V<\frac12\); \([M]\supset V^H[K']V\); discs \(D_i=[m_{ii}-R_i,m_{ii}+R_i]\), \(R_i=\sum_{j\ne i}|m_{ij}|\):
\[
0\notin\cup_iD_i,\ \#\{i:D_i\subset(-\infty,0)\}=4\ \Rightarrow\ \mathrm{In}(V^HK'(k)V)=(4N_S+4,4,0)\ \text{(Gershgorin, homotopy }m_{ii}+s\,m_{ij})\ \Rightarrow\ \mathrm{In}\,K'(k)=(4N_S+4,4,0)\ \text{(Sylvester)};
\]
(ii) mean value: forward-mode derivatives in the same interval arithmetic give \([\partial_\mu K']\supset\partial_\mu K'(Q)\);
\[
K'(k)=K'(k_c)+\sum_\mu(k-k_c)_\mu\int_0^1\partial_\mu K'(k_c+s(k-k_c))ds\ \Rightarrow\ \|K'(k)-K'(k_c)\|\le\varepsilon:=\sum_\mu h_\mu N_\mu,
\]
\[
N_\mu=\frac{\max_i(|c_{ii}|+R_i)}{1-e_V}+\big(\|\mathrm{rad}\|_1\|\mathrm{rad}\|_\infty\big)^{1/2}\quad(c=V^H\,\mathrm{mid}[\partial_\mu K']\,V;\ \text{Ostrowski: }|\lambda_i(C)|\le|\lambda_i(V^HCV)|/\lambda_{\min}(V^HV));
\]
at \(k_c\) (point interval): Gershgorin as in (i), \(d=\min_i\mathrm{dist}(D_i,0)\), \(|\lambda_i(K'(k_c))|\ge d/(1+e_V)\) (Ostrowski); Weyl: \(\varepsilon<d/(1+e_V)\Rightarrow\mathrm{In}\,K'(k)=\mathrm{In}\,K'(k_c)=(4N_S+4,4,0)\) on \(Q\).
Cover: boxes of side \(\pi/m\) meeting \(F\) (\(\max_{j\le i}k_j^-\le k_i^+\)); a failed box is halved in the two directions of largest \(h_\mu N_\mu\) (4 children meeting \(F\)), up to depth \(d_{\max}\).

## 3. Theorem 2 inputs

(5.1)–(5.3) of [aal]: \(e_{**}=\min(e_{**}(1),e_{**}(C_U))\), \(y_b=e\,\Pi(x_K,b_b)+\Phi_X(e,e')B(e)\), \(\Phi_X=\frac12[\Phi_W+(1+\Phi_W)\Phi_\varepsilon+e\,\Pi(w_b,s_b)]\), \(B=\min\big(\llbracket b_b\rrbracket,(\llbracket c\rrbracket+e\,\Pi(b_b^\dagger,b_b))^{1/2}\big)\), \(\Phi_W,\Phi_\varepsilon\) from (6.2), \(\gamma\), \(\varphi\), \(\Pi_{pp}\), \(\Sigma_s\). (2.7) enters only Lemma F (qualitative).

| input | value used (\(C_U\); \(b=1\)) | status |
|---|---|---|
| \(\llbracket b_b\rrbracket\) | 44.368; 15.1189 | float (6.1) |
| \(\llbracket c\rrbracket\) | 136.682; 20.1933 | float (6.1) |
| \(\Pi(x_K,b_b)\) | 13507.7; 2636.8 | float (6.1) |
| \(\Pi(w_b,s_b)\) | 1038.27; 637.343 | float (6.1) |
| \(\Pi(b_b^\dagger,b_b)\) | 134970 (\(b=81\)); 7532.81 | float (6.1) |
| \(K_1,\frac14M_2^2,m_0,S_1\) (certified column) | 827989, \(3.39254\times10^6\), 159.981, 1485.92 | certified [bus 176], [BASC 94–99] |
| \(\Pi_{pp},\gamma,\varphi,\rho_L\) | \(\frac{16}3\); [ca 90–95]; (3.1); (3.2) | exact |
| \(\Sigma_s\) (\(b=1\)) | [biva 346] | float |

Rows of [aal] Theorem 2 with every certified input of this note (none of them enters (5.1)) and float (6.1) marked:

| \(E\)-moments | coarse | (6.1) | \(e_{**}\) | \(\eta_{**}\) | \(\|X_K^{-1}\|\le\) | \(\delta_b\le\) |
|---|---|---|---|---|---|---|
| certified | (J) | float | \(9.7321\times10^{-8}\) | \(4.8660\times10^{-8}\) | 23.384 | 0.99909 |
| certified | (R) | float | \(1.9721\times10^{-8}\) | \(9.8608\times10^{-9}\) | 23.383 | 0.99909 |

Certified \(\eta_{**}\): none (every row uses float (6.1)).

## 4. Original numerical-table gaps

(G.1) (6.1), every \(b\): not certified. \(\llbracket k\rrbracket=(\mathcal R\,\mathcal C)^{1/2}\), \(\mathcal R=\sup_x\sum_{z\in\mathbb Z^4}\|k_x(z)\|\) needs [aui 252] (a) an enclosure of \(\hat b\) (and of the symbols of \(c,x_K,w_b,s_b\)) on a strip \(k+i\tau\sigma\), \(|\tau|\le\eta\), and (b) interval torus sums with an aliasing bound. (C.2) and (C.4) use \(H=H^*\), i.e. real \(k\); on the strip \(\mathrm{Re}\,\hat X_K\ne(1+H^2)^{-1}\) and the reduction to \(K'\) is lost; (C.3) stays valid (analytic forms). Float strip data: (G.4).
(G.2) (2.7), \(b\in\{3,9,27,81,\infty\}\): not certified. (C.3)–(C.5) apply unchanged (\(b\ge3\): \(A=\theta_bF_0\), \(r\ne0\)); point test at \(b=3\): (C.7)(b). Cost per box (\(N_S=4\), `explore/ex11.py`): \(b=1\) 14.6 ms, \(b=3\) 64.8 ms; the \(n\)-sum of (2.1) has \(b^4\) terms per alias point (\(b=9\): 6561, \(b=27\): 531441); the \(b=1\) cover needed \(2.0\times10^5\) boxes at \(\mu/\min\lambda_{\min}=0.69\).
(G.3) Uniformity in \(b\) (O2): no enclosure of \(v_b\) uniform in \(\varepsilon=\frac1b\in[0,\frac1{243}]\) here; (2.1) has \(b^4\) terms per point; \(b=\infty\) an infinite sum ([bus 226]) requiring a tail bound. \(C_U\) and \(\sup_b\delta_{\rm free}(b)\) remain float.
(G.4) Float strip data (`explore/ex1.py`, `explore/log_ex1_b1.txt`; \(b=1\), 154 real \(k\), shifts \(k+i\tau\sigma\), \(\sigma\in\{(1,1,1,1),(1,-1,1,-1)\}\), dense \(324\times324\), float64; not a bound):

| \(\tau\) (coarse) | 0 | 0.15 | 0.3 | 0.45 | 0.6 | 0.9 |
|---|---|---|---|---|---|---|
| \(\max\|\hat X_K^{-1}\|\) | 2.1503 | 2.6457 | 3.5226 | 5.5252 | 12.7333 | 25.0851 |
| \(\min\sigma_{\min}\) | 0.4651 | 0.3780 | 0.2839 | 0.1810 | 0.0785 | 0.0399 |

## 5. Checks

(C.7) `w39_check.py` (`check.json`, float64, W30 `w30_sym.py` as reference), \(b=1,3\):
(a) \(v\)-form point enclosures contain W30 `v_direct` at \(6\times81\) alias points; widths \(\le8.3\times10^{-14}\) (\(b=1\)), \(1.2\times10^{-12}\) (\(b=3\)).
(b) at \(k_*\) of [aal (2.7)] and 5 random \(k\): (C.5) on the point box certifies \(\mu=\lambda_{\min}-10^{-6}\) and not \(\mu=\lambda_{\min}+10^{-6}\) (\(\lambda_{\min}\) from W30 `dense`): 12/12; \(\lambda_{\min}(k_*)=0.2162748\) (\(b=1\)), \(0.0984358\) (\(b=3\)) \(=\min\sigma_{\min}^2\) of [aal (2.7)].
(c) \(|\lambda_{\min}(\mathrm{Re}\,\hat X_K)-(1+\|H_b\|^2)^{-1}|\le7\times10^{-16}\) at the same points ((C.2)).
(d) \(\max|\|H_b(sk)\|-\|H_b(k)\||\) over the 384 signed permutations \(s\), 4 random \(k\): \(5.3\times10^{-15}\) (\(b=1\)), \(8.4\times10^{-15}\) (\(b=3\)) ((C.1)).
`explore/` (float, not used in any bound): `ex4`–`ex10` (development of (C.4)–(C.5); `ex10`: \(N_S\in\{1,4,8\}\)), `log_cert_b1_mu0.15_NS1_aborted.txt` (\(N_S=1\) run, stopped at depth 6).

## 6. Historical runs of the invalidated original program

| run | command (folder `along_certified_constants/`) | time | peak RSS |
|---|---|---|---|
| `cert_b1_mu0.15` | `w39_cert.py ROUTE_DIR 1 0.15 8 16 cert_b1_mu0.15.json 4` | 3319 s | 257 MB |
| `check` | `w39_check.py ROUTE_DIR check.json` | 29 s | 209 MB |

All under `run_guard.sh`, one process at a time, threads 1.
