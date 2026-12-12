# Route `massive`: Kato intertwiner \(X_K\) at every block factor, one threshold

Issue #305, route `adjoint_overlap`, C15 row 'coarse-level gaps' (route `massive`, all block factors). Human operator: Li Botao. Author: Claude subagent W30 (Anthropic); host re-check of Lemma S (3.1), (2.2) (\(\varepsilon_W^2=1\)), (2.4), the Woodbury step of (2.1) (\(\kappa_t=t/(t+v_c^2)\)), (3.4) (\(e'\le9e\)), (3.5) against [aui (3.3)], (4.1)–(4.5) (right inverse and normality give \(X_K^{-1}\); \(1-\delta_b^2=\sigma_{\min}^2\)), the monotonicity and \(B\)-selection rules (5.1)–(5.2), \(C_U\) rows of (5.3) against the \(b=\infty\) rows, (5.6) (dropping \(B_3\) lowers \(e_{**}\)) (by hand); replay of `w30_assemble.py`, `w30_check_kern.py`, `w30_check_sym.py` from [along_all_levels/](along_all_levels/) (identical `assemble_out.json`, logs equal up to timings). Committed `w30_sym.py` differs from its `receipt.json` hash only by removal of an absolute-path fallback in `route_dir`. Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`, local copies as [at 7]: [El] `YM/CF/Peaks/Elysian` (`Along` 33–40, `massive` 44–62), [Me] `YM/CF/Tulip/Metro` (`funde` 8), [Gu] `YM/CF/Peaks/Guide` (`JointB` 24–27), [Op] `YM/CF/Peaks/Opening` (`righted` 34–45), [Hb] `YM/CF/Peaks/Harbor` (`seller` 45–59), [Vw] `YM/CF/Tulip/View` (`buysafe` 20–26).
Route `claude_donor_transfer/`: [at] `along_transfer.md`, [aui] `along_uniform_inverse.md`, [bus] `blocked_art_uniform_safe.md`, [BASC] `blocked_art_safe_certified.md`, [BAS] `blocked_art_safe.md`, [biva] `blocked_involution_vs_art.md`, [ca] `centre_anchored_block.md`, [acb] `blocked_art_centre_block.md`.
Scripts and outputs: folder [along_all_levels/](along_all_levels/) (W24, W26, W28 modules and data read from [blocked_involution_vs_art/](blocked_involution_vs_art/), [blocked_art_uniform_safe/](blocked_art_uniform_safe/), [along_uniform_inverse/](along_uniform_inverse/) by relative path): `w30_sym.py`, `w30_free.py`, `w30_check_sym.py`, `w30_check_det.py`, `w30_kernels.py`, `w30_check_kern.py`, `w30_assemble.py`, `w30_tables.py`, `w30_lattice.py`, `w30_receipt.py`, `run_guard.sh`, `run_batch_det.sh`, `run_batch_kernels.sh`; outputs `free_b*.json`, `det_b*.json`, `kernels_b*_Nc*.json`, `assemble_out.json`, `lattice_b*_R*_Nc*.json`; logs `log_*.txt`, `time_*.txt`; `receipt.json` (sha256, peak RSS).

Level \(b\in\{1\}\cup\{3^k:k\ge1\}\) (\(b=\infty\): limit symbols [bus 226]). \(\Lambda=\prod_\mu\mathbb Z_{L_\mu}\), \(L_\mu=3L^c_\mu\), or \(\mathbb Z^4\) (level-\(b\) lattice), links \(V\), \(T_\mu=T_\mu(V)\) [biva 11], \(\eta_b=\max_P\|1-V_P\|\), \(e=g(\eta_b)\ge\max_{\mu<\nu}\|[T_\mu,T_\nu]\|\), \(g(t)=t\sqrt{4-t^2}\) [biva 14], [BAS 11]. Coarse \(V'=\Phi'_3(V)\) [ca 19–23], \(T'_\mu=T_\mu(V')\), \(\eta'=\max_P\|1-V'_P\|\le9\eta_b\) [acb 32–43].
\[
\mathrm{art}_L(V)=\sum_zE_L(z)\otimes\Theta_z(V)\ [\text{BAS Def. 2.3}],\qquad \varepsilon_b=\mathrm{sgn}\,\mathrm{art}_b(V)\ (b\ge3),\qquad \varepsilon_1=S=\mathrm{sgn}\,H\ [\text{biva }16]\ \ (\texttt{funde}\ [\text{Me}:8]:\ M=1\mapsto\texttt{dome}),
\]
\[
\varepsilon_c=\mathrm{sgn}\,\mathrm{art}_{3b}(V'),\quad Q=Q''(V)\ [\text{ca 25–32}],\quad P=Q^\dagger Q,\quad \varepsilon_W=Q^\dagger\varepsilon_cQ+\chi(1-P),\quad P_f=\tfrac12(1+\varepsilon_b),\quad W=\tfrac12(1+\varepsilon_W),
\]
\[
X_K=WP_f+(1-W)(1-P_f)=\tfrac12(1+\varepsilon_W\varepsilon_b),\qquad \delta_b=\|P_f-W\|\qquad[\text{at (5.1)}].
\]
\(\rho_L(e)=K_1(L)e+\frac14M_2(L)^2e^2\) (\(K_1,M_2\) of \(E_L\) [BASC 19]); \(\varphi(r)=r/(1+\sqrt{1-r})\); \(\mathcal C_V\), \(\llbracket\cdot\rrbracket\), \(\Pi\), \(B\), \(\mathfrak E\), \(\delta_0\): [biva D2.1, L2.1–L2.4], [aui 15]; \(\gamma=1-\frac83e+\frac{222}{81}e^2\) [ca 90–95]; \(\Pi_{pp}=\frac{16}3\) [biva 260].

## 1. Results

**Theorem 1 (level \(b\)).** \(b\in\{1\}\cup\{3^k:k\ge1\}\); \(\Lambda\) as in §0 (every \(L^c\)) or \(\mathbb Z^4\); every \(V\); \(e=g(\eta_b)\), \(e'=g(\eta')\le9e\) (3.4); \(y_b\), \(B_b\) of (4.2)–(4.3). Hypotheses:
\[
\text{(i)}\ b\ge3:\ \rho_b(e)\le\tfrac12;\ \ b=1:\ \eta_1\le\tfrac1{120};\qquad \text{(ii)}\ \rho_{3b}(e')\le\tfrac12;\qquad \text{(iii)}\ y_b(e,e')\le\tfrac12 .
\]
Then: \(\mathrm{art}_b(V)\) (\(b\ge3\)), \(\mathrm{art}_{3b}(V')\) self-adjoint with \(\|\mathrm{art}^2-1\|\le\frac12\) (`buysafe` [Vw:20–26]); \(\varepsilon_b,\varepsilon_c,\varepsilon_W\) self-adjoint unitary; \(P_f,W\) star projections;
\[
X_K\ \text{invertible},\quad X_K^{-1}=\mathcal C_V(b_b)\sum_{n\ge0}Y^n,\quad \|X_K^{-1}\|\le\frac{B_b}{1-y_b}\le2B_b,\quad \delta_b\le\Big(1-\frac{(1-y_b)^2}{B_b^2}\Big)^{1/2}\le\Big(1-\frac1{4B_b^2}\Big)^{1/2}<1 ;
\]
\(e=0\) (flat \(V\), every holonomy): \(X_K^{-1}=\mathcal C_V(b_b)\), \(\|X_K^{-1}\|\le B_b(0)\). Constants: \(\mathbb Z^4\) kernel norms, uniform in \(\Lambda\) [biva L2.1].

**Theorem 2 (one threshold, all block factors).** \(C_U\): componentwise maximum of the free constants (6.1) over \(b\in\{3,9,27,81,\infty\}\); \(E\)-moments (6.2): maximum over the levels, float or certified; \(B=\min(B_1,B_2)\) (5.2); \(e_{**}:=\min\big(e_{**}(b{=}1),e_{**}(C_U)\big)\) (5.1), \(\eta_{**}:=g^{-1}(e_{**})\); \(e_*=3.01\times10^{-7}\) (\(\eta\)-threshold of `buysafe` at every level, certified [bus 180]); \(e_K=1.8956\times10^{-5}\), \(\eta_K=9.4784\times10^{-6}\) (\(b=1\), coarse \(\varepsilon''\), float [aui 23]):

| \(E\)-moments | coarse | \(e_{**}\) | \(\eta_{**}\) | \(\|X_K^{-1}\|\le\) | \(\delta_b\le\) | \(\eta_{**}/e_*\) | \(e_{**}/e_K\) |
|---|---|---|---|---|---|---|---|
| float | (J) \(\eta'\le\eta_b\) | \(2.2085\times10^{-5}\) | \(1.1042\times10^{-5}\) | 23.636 | 0.99911 | 36.69 | 1.165 |
| float | (R) (3.4) | \(1.7736\times10^{-5}\) | \(8.8684\times10^{-6}\) | 23.587 | 0.99911 | 29.46 | 0.9357 |
| certified | (J) \(\eta'\le\eta_b\) | \(9.7321\times10^{-8}\) | \(4.8660\times10^{-8}\) | 23.384 | 0.99909 | 0.1616 | \(5.134\times10^{-3}\) |
| certified | (R) (3.4) | \(1.9721\times10^{-8}\) | \(9.8608\times10^{-9}\) | 23.383 | 0.99909 | 0.03276 | \(1.040\times10^{-3}\) |

Every \(b\in\{1,3,9,27,81,\infty\}\), and every \(b=3^k\) whose constants (6.1) are \(\le C_U\) (O2); every \(\Lambda\) of §0 or \(\mathbb Z^4\); every \(V\) with \(\eta_b\le\eta_{**}\) (row (J): and \(\eta'\le\eta_b\)): (i)–(iii) of Theorem 1 hold, \(X_K\) invertible, \(\|X_K^{-1}\|\) and \(\delta_b\) bounded by the row, \(\delta_b<1\), Corollary 3 holds. \(e_{**}\) depends neither on \(b\) nor on \(\Lambda\). Status (6.3): free constants float (O1); moments float or certified; no row certified.
(5.1), (5.3): \(b\ge3\): constants \(\le C_U\), \(e\le e_{**}\le e_{**}(C_U)\); \(b=1\): \(e_{**}\le e_{**}(1)\), \(\|X_K^{-1}\|\le7.0810\), \(\delta_1\le0.98998\). ∎

**Corollary 3 (`Along` at every level).** Under Theorem 1 at level \(b\), [at (1.19)] with \(K=X_K\), \(\mathrm{foal}=P_f\), \(\mathrm{wh}=W\): \(\mathrm{lake}=X_KP_f=WX_K\), \(\mathrm{pine}=P_fX_K^{-1}W=X_K^{-1}W=P_fX_K^{-1}\),
\[
X_KP_fX_K^{-1}=W,\quad \mathrm{pine}\,\mathrm{lake}=P_f,\quad \mathrm{lake}\,\mathrm{pine}=W,\quad P_f\,\mathrm{pine}=\mathrm{pine},\quad \mathrm{pine}\,W=\mathrm{pine},\quad \|\mathrm{pine}\|\le\frac{B_b}{1-y_b} ;
\]
\(\varepsilon_b^2=\varepsilon_W^2=1\Rightarrow X_KP_f=\frac14(1+\varepsilon_b+\varepsilon_W\varepsilon_b+\varepsilon_W)=WX_K\) \(\Rightarrow\) all identities ([at 197–201], [aui Cor. 3]). Donor: `massive` [El:44] with `JointB` [Gu:24–27] at one \(e\) for all \(M\); `funde` at \(M\) and \(L\cdot M\) [Me:8], [El:54–60].

## 2. Free step \(b\to3b\) (exact)

(2.1) [BAS 23–28], [bus 56–62]: \(v_b(p)=\theta_b\sum_{n\in\{-h_b..h_b\}^4}w(t_n)g(t_n)\), \(t_n=\frac{p+2\pi n}b\), \(\theta_b=\frac2{b+1}\); \(v_1=w\) [biva 277]; \(v_\infty\) [bus 226];
\[
D_b(p)=(1-i\slashed v_b)^{-1},\qquad c_b=\chi(2D_b-1)=\chi\frac{(1+i\slashed v_b)^2}{1+v_b^2},\qquad c_b^2=1,\ c_b^*=c_b\ [\text{BAS 31}],\qquad E_b(z)=\int c_b(p)e^{-ipz}\tfrac{d^4p}{(2\pi)^4}.
\]
Aliases \(p_l=\frac{k+2\pi l}3\), \(l\in\{0,1,2\}^4\), \(q_l=e^{ip_l\cdot\mathbb 1}\prod_\mu\frac{1+2\cos p_{l\mu}}3\), \(\sum_l|q_l|^2=1\) [acb 28]; [at 207–211] (one step \(t=\frac{t_{3b}}{t_b}\)):
\[
D_{3b}(k)^{-1}=(1-t)+t\sum_l|q_l|^2D_b(p_l)^{-1},\quad t=\frac{b+1}{3b+1}\ \Longleftrightarrow\ v_{3b}(k)=t\sum_l|q_l|^2v_b(p_l)\qquad(t_1=\tfrac12,\ t_\infty=\tfrac13).
\]
(2.2) Every \(V\). \(D:=\frac12(1+\chi\varepsilon_b)\), \(D_c:=\frac12(1+\chi'\varepsilon_c)\), \(Q\chi=\chi'Q\) [acb 140], \(Q^\dagger\chi'Q=\chi P\):
\[
\varepsilon_W=Q^\dagger\chi'(2D_c-1)Q+\chi(1-P)=\chi+2Q^\dagger\chi'(D_c-1)Q,\qquad X_K=\tfrac12+\tfrac12\chi\varepsilon_b+Q^\dagger\chi'(D_c-1)Q\varepsilon_b=D+Q^\dagger\chi'(D_c-1)Q\varepsilon_b .
\]
\(\varepsilon_W^*=\varepsilon_W\), \(\varepsilon_W^2=Q^\dagger\varepsilon_cQQ^\dagger\varepsilon_cQ+\chi(1-P)\chi(1-P)=P+1-P=1\) (\(QQ^\dagger=1\), \(Q(1-P)=0\), \([\chi,P]=0\)).
(2.3) \(V=1\), coarse momentum \(k\notin2\pi\mathbb Z^4\): \(\varepsilon_b(1)=\mathrm{art}_b(1)\), \(\varepsilon_c(1)=\mathrm{art}_{3b}(1)\) (\(c^2=1\)), \(Q''(1)=Q_3(1)\) [acb 13–24], symbols \(\hat D=\oplus_lD_b(p_l)\), \(\hat D_c=(1-i\slashed v_c)^{-1}\), \(v_c:=v_{3b}(k)\), \(\hat Q=(q_l1_4)_l\); \(\hat D\hat\varepsilon=\chi\hat D\Rightarrow\hat\varepsilon\hat D^{-1}=\hat D^{-1}\chi=\chi(\hat D^{-1})^*\):
\[
\hat Q\hat D^{-1}\hat Q^\dagger=\sum_l|q_l|^2(1-i\slashed v_l)\overset{(2.1)}=1-\tfrac it\slashed v_c,\qquad \hat D_c-1=i\slashed v_c(1-i\slashed v_c)^{-1},
\]
\[
\mathcal U:=\hat D^{-1}\hat Q^\dagger\chi'(\hat D_c-1),\ \ \mathcal V:=\hat Q\hat\varepsilon:\quad 1+\mathcal V\mathcal U=1+\hat Q\hat D^{-1}\hat Q^\dagger(\hat D_c-1)=\big[(1-i\slashed v_c)+(1-\tfrac it\slashed v_c)i\slashed v_c\big](1-i\slashed v_c)^{-1}=\Big(1+\frac{v_c^2}t\Big)(1-i\slashed v_c)^{-1},
\]
\[
\hat b:=\hat X_K^{-1}=(1-\mathcal U(1+\mathcal V\mathcal U)^{-1}\mathcal V)\hat D^{-1}=\hat D^{-1}-\kappa_t\hat D^{-1}\hat Q^\dagger\chi'\,i\slashed v_c\,\chi'\hat Q(\hat D^{-1})^*=\hat D^{-1}+\kappa_tZ\,i\slashed v_c\,Z^\dagger,\quad \kappa_t=\frac t{t+v_c^2},\ Z=\oplus_l\bar q_l(1-i\slashed v_l),
\]
\[
\hat b=1+iH_b,\quad H_b=-\oplus_l\slashed v_l+\kappa_tZ\slashed v_cZ^\dagger=H_b^*,\quad \hat b_{ll'}=\delta_{ll'}(1-i\slashed v_l)+\kappa_t\bar q_lq_{l'}(1-i\slashed v_l)\,i\slashed v_c\,(1+i\slashed v_{l'})\qquad(b=1:\ [\text{aui (2.4)}]).
\]
(2.4) Every \(V\) [aui (2.6)]: \(X_K\) normal, \(X_K\) invertible \(\Rightarrow X_K^{-1}=1+iH\), \(H=H^*\), \(\delta_b=\|H\|(1+\|H\|^2)^{-1/2}\).
(2.5) Sylvester, \(\det(1-i\slashed v)=(1+v^2)^2\):
\[
\det\hat X_K(k)=\det\hat D\,\det(1+\mathcal V\mathcal U)=\prod_l(1+v_l^2)^{-2}\,\Big(1+\frac{v_c^2}t\Big)^4(1+v_c^2)^{-2}>0\qquad(k\notin2\pi\mathbb Z^4;\ b=1:\ [\text{aui (2.5)}]).
\]
(2.6) \(k\to0\): \(|v_0|\to\infty\); \(l\ne0\): \(p_l\notin2\pi\mathbb Z^4\), \(v_l\) bounded, \(q_l(0)=0\) (\(1+2\cos\frac{2\pi}3=0\)); \(s:=|q_0|^2\to1\), \(r:=\sum_{l\ne0}|q_l|^2v_l\to0\), \(v_c=t(sv_0+r)\) (2.1); \(c_b=\chi\frac{1-v_b^2+2i\slashed v_b}{1+v_b^2}\to-\chi\) (\(p\to0\)), \(c_b\) real-analytic on \(\mathbb R^4\) [BAS 31]:
\[
\hat X_K\ \text{continuous on }\mathbb R^4,\qquad \det\hat X_K(k)=\frac{(1+v_c^2/t)^4}{(1+v_0^2)^2(1+v_c^2)^2}\prod_{l\ne0}(1+v_l^2)^{-2}\ \to\ \lim s^4\prod_{l\ne0}(1+v_l^2)^{-2}=\prod_{l\ne0}\big(1+v_b(\tfrac{2\pi l}3)^2\big)^{-2}>0 .
\]
**Lemma F.** Every \(b\in\{1,3,9,\dots\}\cup\{\infty\}\): \(\min_k\sigma_{\min}(\hat X_K(k))>0\), i.e. \(\delta_{\rm free}(b):=\sup_k\|\hat P_f-\hat W\|<1\); \(\hat b\) real-analytic; \(\llbracket b_b\rrbracket<\infty\).
\(\hat X_K\) continuous, \(2\pi\)-periodic up to the relabelling \(l\mapsto l+e_\mu\), \(\det\hat X_K\ne0\) on \(\mathbb R^4\) ((2.5), (2.6)) \(\Rightarrow\) compactness. \(b=\infty\): (2.1) at \(t=\frac13\) (limit \(b\to\infty\) of both sides). ∎
(2.7) Float (`w30_free.py`, grid \(0\le k_1\le\dots\le k_4\le\pi\), step \(\frac\pi{12}\), Nelder–Mead from the 5 largest values; \(b\ge27\): search with alias cutoff 4, refinement with the full sum):

| \(b\) | \(t\) | alias cutoff | \(k_*\) | \(\sup_k\|H_b\|\) | \(\sup_k\|\hat b\|\) | \(\delta_{\rm free}(b)\) | \(\min_k\sigma_{\min}(\hat X_K)\) |
|---|---|---|---|---|---|---|---|
| 1 | \(\frac12\) | — | (0.3355, 0.3355, 0.3355, 3.1416) | 1.903614 | 2.150290 | 0.885283 | 0.465054 |
| 3 | \(\frac25\) | — | (0.4152, 0.4152, 0.4152, 3.1416) | 3.026369 | 3.187304 | 0.949507 | 0.313745 |
| 9 | \(\frac5{14}\) | — | (0, 0, 0, 2.7779) | 3.796762 | 3.926246 | 0.967021 | 0.254696 |
| 27 | \(\frac{14}{41}\) | — | (0, 0, 0, 2.7809) | 4.151590 | 4.270328 | 0.972195 | 0.234174 |
| 81 | \(\frac{41}{122}\) | 13 | (0, 0, 0, 2.7821) | 4.284181 | 4.399341 | 0.973823 | 0.227307 |
| \(\infty\) | \(\frac13\) | 13 | (0, 0, 0, 2.7828) | 4.353522 | 4.466895 | 0.974619 | 0.223869 |

\(b=1\) reproduces [aui (2.6)], [at (5.2)]. Increments of \(\sup\|H_b\|\): \(1.123,0.770,0.355,0.133,0.069\) (\(b=1\to3\to9\to27\to81\to\infty\)); \(\delta_{\rm free}\) increasing in \(b\), \(\le0.974619\) on the computed \(b\) (float).

(2.8) Kernels on \(\mathbb Z^4\) [aui (2.7)]: \(b_b\) (symbol \(\hat b\)), \((s_b)_x(z)=E_b(z)\), \(w_b:=B^\dagger\mathfrak E_{3b}B+\chi(\delta_0-B^\dagger B)\), \((\mathfrak E_{3b})_x(z)=\mathbb 1[o(x)=0]\mathbb 1[z\in3\mathbb Z^4]E_{3b}(z/3)\), \(x_K:=\frac12(\delta_0+w_bs_b)\). [biva L2.2(d),(f),(g)] (proofs use only \(T^{\pm3}_\mu J=JT'^{\pm1}_\mu\), valid for every kernel \(E\)), \(Q''(1)=Q'(1)\):
\[
\mathcal C_1(s_b)=\varepsilon_b(1),\quad \mathcal C_1(w_b)=\mathcal C_1(B^\dagger)J\,\mathrm{art}_{3b}(1)J^\dagger\mathcal C_1(B)+\chi(1-Q'^\dagger Q')=\varepsilon_W(1),\quad \mathcal C_1(x_K)=X_K(1),\quad x_Kb_b=b_bx_K=\delta_0\ (\text{Lemma F}).
\]

## 3. Covariantization errors at level \(b\)

(3.1) **Lemma S.** \(A=A^*\), \(\|A^2-1\|\le r<1\): \(\lambda\in\mathrm{spec}\,A\Rightarrow|\lambda^2-1|\le r\Rightarrow|\lambda|\ge\sqrt{1-r}\);
\[
\|\mathrm{sgn}\,A-A\|=\sup_\lambda\big||\lambda|-1\big|=\sup_\lambda\frac{|\lambda^2-1|}{|\lambda|+1}\le\varphi(r)=\frac r{1+\sqrt{1-r}}\le r .
\]
(3.2) \(\mathrm{art}_L(V)=\mathcal C_V(s_L)\) (D2.1 with \(k_x(z)=E_L(z)\)); \(\mathrm{art}_L^*=\mathrm{art}_L\) (\(E_L(z)^*=E_L(-z)\), \(\Theta_z^*=\Theta_{-z}\); [biva 62]); [BASC 48–51] at level \(L\) ([bus 178]: proof uses only \(c_L^2=1\), the moments, and \(\|[T_\mu^m,T_\nu^n]\|\le|m||n|e\) [BAS 40]):
\[
\|\mathrm{art}_L(V)^2-1\|\le\rho_L(e),\qquad e\ge\max_{\mu<\nu}\|[T_\mu(V),T_\nu(V)]\| .
\]
(3.3) (3.1), (3.2), \(\rho_b(e)\le\frac12\):
\[
\|\varepsilon_b-\mathcal C_V(s_b)\|\le\Phi_{\varepsilon,b}(e):=\varphi(\rho_b(e))\quad(b\ge3);\qquad \Phi_{\varepsilon,1}(e)=\Sigma_s\frac ea\quad[\text{biva L2.6}].
\]
(3.4) [biva L2.2(e)] \(T_\mu^{\pm3}J=JT'^{\pm1}_\mu\Rightarrow T_\mu^3T_\nu^3J=JT'_\mu T'_\nu\), \(J^\dagger J=1\); [BAS 40]:
\[
[T'_\mu,T'_\nu]=J^\dagger[T_\mu^3,T_\nu^3]J,\qquad \max_{\mu<\nu}\|[T'_\mu,T'_\nu]\|\le9e;\qquad e'=g(\eta')\le g(9\eta_b)\le9g(\eta_b)=9e\ \ [\text{acb 32–43}].
\]
(3.5) As [aui (3.3)] with \(\varepsilon''\to\varepsilon_c\), \(\Delta\to\Delta_c:=\varepsilon_c-\mathrm{art}_{3b}(V')\), \(\mathfrak E\to\mathfrak E_{3b}\), \(Q'=A^{1/2}Q\), \(\gamma\le A\le1\) [ca 90–95] (proof uses \(1-\delta_de\ge0\), \(\delta_d\le3\)), \(\|\varepsilon_c\|=1\):
\[
\varepsilon_W-\mathcal C_V(w_b)=T_1+T_2+T_3+T_4-\chi T_5,\qquad T_1=Q^\dagger\big[(1-A^{1/2})\varepsilon_c+A^{1/2}\varepsilon_c(1-A^{1/2})\big]Q,\qquad T_2=Q'^\dagger\Delta_cQ',
\]
\(T_3,T_4,T_5\) as [aui (3.3)]; \(\|T_2\|\le\|\Delta_c\|\le\varphi(\rho_{3b}(e'))\) ((3.1), (3.2) on \(\Lambda'\)):
\[
\|\varepsilon_W-\mathcal C_V(w_b)\|\le\Phi_{W,b}(e,e'):=2(1-\gamma^{1/2})+\varphi(\rho_{3b}(e'))+(1-\gamma)+\Pi_{pp}e+\big(\Pi(B^\dagger,\mathfrak E_{3b})+\Pi(B^\dagger\mathfrak E_{3b},B)\big)e .
\]
(3.6) [aui (3.5)] with \(m_0=m_0(3b)\), \(S_1=\sum\|E_{3b}(Z)\||Z|_1=4m_1(3b)\) (\(\|E(Z)\|\) invariant under signed permutations of \(Z\) [BASC 73]):
\[
\Pi(B^\dagger,\mathfrak E_{3b})\le\sqrt{R_1C_1},\ \ \Pi(B^\dagger\mathfrak E_{3b},B)\le\sqrt{R_2C_2},\quad R_1=\tfrac19(3m_0+\tfrac92S_1),\ C_1=12m_0+27S_1,\ R_2=\tfrac{16}3m_0+3S_1,\ C_2=7m_0+\tfrac92S_1 .
\]
(3.7) [aui (3.6)], \(\|\varepsilon_b\|=1\), \(\|\mathcal C_V(w_b)\|\le1+\Phi_{W,b}\):
\[
\|X_K-\mathcal C_V(x_K)\|\le\Phi_{X,b}:=\tfrac12\big[\Phi_{W,b}+(1+\Phi_{W,b})\Phi_{\varepsilon,b}+\Pi(w_b,s_b)e\big].
\]
No comparison of \(\varepsilon_b\) with a fine overlap and of \(\varepsilon_c\) with a blocked involution enters ([biva] \(F(e)\), 84.1% of \(y'(0)\) in [aui 144], is absent).

## 4. Proof of Theorem 1

(4.1) (2.8), \(\mathcal C_V(\delta_0)=1\): \(Y:=1-X_K\mathcal C_V(b_b)=\big[\mathcal C(x_Kb_b)-\mathcal C(x_K)\mathcal C(b_b)\big]-\big(X_K-\mathcal C(x_K)\big)\mathcal C(b_b)\).
(4.2) L2.4, (3.7): \(\|Y\|\le y_b(e,e'):=\Pi(x_K,b_b)\,e+\Phi_{X,b}(e,e')\,B_b(e)\).
(4.3) \(B_b=\min(B_1,B_2,B_3)\ge\|\mathcal C_V(b_b)\|\), \(c=b_b^\dagger b_b\): \(B_1=\llbracket b_b\rrbracket\), \(B_2^2=\llbracket c\rrbracket+\Pi(b_b^\dagger,b_b)e\), \(B_3^4=\llbracket c^2\rrbracket+\Pi(c,c)e+2\llbracket c\rrbracket\Pi(b_b^\dagger,b_b)e+\Pi(b_b^\dagger,b_b)^2e^2\) [aui (4.3)].
(4.4) \(y_b\le\frac12\): \(X_K\mathcal C(b_b)(1-Y)^{-1}=1\); \(X_K\) normal \(\Rightarrow X_K^{-1}=\mathcal C(b_b)(1-Y)^{-1}\), \(\|X_K^{-1}\|\le B_b/(1-y_b)\).
(4.5) \(1-\delta_b^2=\sigma_{\min}(X_K)^2\ge(1-y_b)^2/B_b^2\) [at (5.1)]. (i)–(ii) \(\Rightarrow\) (3.3), (3.5) and Safe. ∎
Donor: `righted` [Op:34–45] with \(A=X_K\), \(B=\mathcal C_V(b_b)\), \(A(1)B(1)=1\) (2.8); `curve` (existential) replaced by (4.2); `seller` [Hb:45–59].

## 5. Thresholds

(5.1) \(\gamma'(e)=-\frac83+\frac{444}{81}e<0\) (\(e<\frac{54}{111}\)); \(\varphi,\rho_L,1-\gamma,1-\gamma^{1/2}\) nondecreasing; \(\Phi_{\varepsilon,b},\Phi_{W,b},\Phi_{X,b},B_i,y_b\) ((3.3)–(3.7), (4.2)–(4.3)) nondecreasing in \(e\), \(e'\) and in every constant (nonnegative coefficients). With \(e'=e\) (J), \(e'=9e\) (R):
\[
e_{**}(C):=\sup\{e:\ \rho_b(e)\le\tfrac12,\ \rho_{3b}(e')\le\tfrac12,\ y_b(e,e')\le\tfrac12\},\qquad C\le C'\Rightarrow e_{**}(C)\ge e_{**}(C'),
\]
\[
e\le e_{**}(C):\quad \|X_K^{-1}\|\le\frac{B(e)}{1-y_b(e,e')}\le\frac{B(e_{**})}{1-y_b(e_{**},e'_{**})},\qquad \delta_b\le\Big(1-\frac{(1-y_b)^2}{B^2}\Big)^{1/2}\quad(4.4),\ (4.5).
\]
Bisection (200 steps), `w30_assemble.py`. Every row of (5.3): \(y_b(e_{**})=\frac12\) binding, \(\rho_b,\rho_{3b}\le0.348\) at \(e_{**}\) (\(C_U\): \(\le0.147\)).
(5.2) \(B_i\) enters \(B\) only if all its constants converged in (6.1) (\(r<0.9\)): \(B_1\): \(\llbracket b_b\rrbracket\); \(B_2\): \(\llbracket c\rrbracket,\Pi(b_b^\dagger,b_b)\); \(B_3\): \(\llbracket c\rrbracket,\Pi(b_b^\dagger,b_b),\llbracket c^2\rrbracket,\Pi(c,c)\). \(\Pi(c,c)\): \(r\ge0.92\) for \(b\ge9\) \(\Rightarrow B=\min(B_1,B_2)\) (\(b\ge9\), \(C_U\)); \(B=\min(B_1,B_2,B_3)\) (\(b=1,3\)).
(5.3) Level \(b\) (constants (6.1) at \(b\), moments (6.2) at \(b\), \(3b\); \(b=1\): \(\Phi_{\varepsilon,1}=\Sigma_s\frac ea\)); row \(C_U\): Theorem 2:

| \(b\) | moments | coarse | \(B\) | \(y'(0)\) | \(e_{**}\) | \(\eta_{**}\) | \(\|X_K^{-1}\|\le\) at \(e_{**}\) | \(\delta_b\le\) at \(e_{**}\) | \(\|X_K^{-1}\|\le\), \(\delta_b\le\) at \(e=0\) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | float | (J) | \(\min(B_1,B_2,B_3)\) | 4176.3 | \(1.1646\times10^{-4}\) | \(5.8229\times10^{-5}\) | 7.0781 | 0.98997 | 3.2945, 0.95282 |
| 1 | float | (R) | \(\min(B_1,B_2,B_3)\) | 4892.7 | \(9.8729\times10^{-5}\) | \(4.9364\times10^{-5}\) | 7.0089 | 0.98977 | 3.2945, 0.95282 |
| 1 | certified | (J) | \(\min(B_1,B_2,B_3)\) | 4150.8 | \(1.1720\times10^{-4}\) | \(5.8598\times10^{-5}\) | 7.0810 | 0.98998 | 3.2945, 0.95282 |
| 1 | certified | (R) | \(\min(B_1,B_2,B_3)\) | 4685.2 | \(1.0332\times10^{-4}\) | \(5.1660\times10^{-5}\) | 7.0270 | 0.98982 | 3.2945, 0.95282 |
| 3 | float | (J) | \(\min(B_1,B_2,B_3)\) | 9394.9 | \(5.1999\times10^{-5}\) | \(2.5999\times10^{-5}\) | 11.2311 | 0.99603 | 5.1869, 0.98124 |
| 3 | float | (R) | \(\min(B_1,B_2,B_3)\) | 11259 | \(4.3032\times10^{-5}\) | \(2.1516\times10^{-5}\) | 11.0953 | 0.99593 | 5.1869, 0.98124 |
| 3 | certified | (J) | \(\min(B_1,B_2,B_3)\) | 1.1139e+06 | \(4.0813\times10^{-7}\) | \(2.0407\times10^{-7}\) | 10.3813 | 0.99535 | 5.1869, 0.98124 |
| 3 | certified | (R) | \(\min(B_1,B_2,B_3)\) | 9.7033e+06 | \(4.6595\times10^{-8}\) | \(2.3298\times10^{-8}\) | 10.3747 | 0.99534 | 5.1869, 0.98124 |
| 9 | float | (J) | \(\min(B_1,B_2)\) | 17283 | \(2.8781\times10^{-5}\) | \(1.4390\times10^{-5}\) | 20.1408 | 0.99877 | 9.9454, 0.99493 |
| 9 | float | (R) | \(\min(B_1,B_2)\) | 21533 | \(2.3030\times10^{-5}\) | \(1.1515\times10^{-5}\) | 20.0911 | 0.99876 | 9.9454, 0.99493 |
| 9 | certified | (J) | \(\min(B_1,B_2)\) | 4.1932e+06 | \(1.1364\times10^{-7}\) | \(5.6821\times10^{-8}\) | 19.8919 | 0.99874 | 9.9454, 0.99493 |
| 9 | certified | (R) | \(\min(B_1,B_2)\) | 2.0663e+07 | \(2.3010\times10^{-8}\) | \(1.1505\times10^{-8}\) | 19.8911 | 0.99874 | 9.9454, 0.99493 |
| 27 | float | (J) | \(\min(B_1,B_2)\) | 20706 | \(2.4026\times10^{-5}\) | \(1.2013\times10^{-5}\) | 22.1123 | 0.99898 | 10.9248, 0.99580 |
| 27 | float | (R) | \(\min(B_1,B_2)\) | 25802 | \(1.9227\times10^{-5}\) | \(9.6135\times10^{-6}\) | 22.0601 | 0.99897 | 10.9248, 0.99580 |
| 27 | certified | (J) | \(\min(B_1,B_2)\) | 4.6076e+06 | \(1.0386\times10^{-7}\) | \(5.1930\times10^{-8}\) | 21.8507 | 0.99895 | 10.9248, 0.99580 |
| 27 | certified | (R) | \(\min(B_1,B_2)\) | 2.2699e+07 | \(2.1041\times10^{-8}\) | \(1.0521\times10^{-8}\) | 21.8498 | 0.99895 | 10.9248, 0.99580 |
| 81 | float | (J) | \(\min(B_1,B_2)\) | 22025 | \(2.2589\times10^{-5}\) | \(1.1294\times10^{-5}\) | 22.8435 | 0.99904 | 11.2875, 0.99607 |
| 81 | float | (R) | \(\min(B_1,B_2)\) | 27290 | \(1.8183\times10^{-5}\) | \(9.0913\times10^{-6}\) | 22.7914 | 0.99904 | 11.2875, 0.99607 |
| 81 | certified | (J) | \(\min(B_1,B_2)\) | 4.7612e+06 | \(1.0065\times10^{-7}\) | \(5.0325\times10^{-8}\) | 22.5762 | 0.99902 | 11.2875, 0.99607 |
| 81 | certified | (R) | \(\min(B_1,B_2)\) | 2.3453e+07 | \(2.0395\times10^{-8}\) | \(1.0198\times10^{-8}\) | 22.5752 | 0.99902 | 11.2875, 0.99607 |
| \(\infty\) | float | (J) | \(\min(B_1,B_2)\) | 22534 | \(2.2094\times10^{-5}\) | \(1.1047\times10^{-5}\) | 23.6125 | 0.99910 | 11.6911, 0.99634 |
| \(\infty\) | float | (R) | \(\min(B_1,B_2)\) | 27987 | \(1.7744\times10^{-5}\) | \(8.8721\times10^{-6}\) | 23.5674 | 0.99910 | 11.6911, 0.99634 |
| \(\infty\) | certified | (J) | \(\min(B_1,B_2)\) | 4.9312e+06 | \(9.7322\times10^{-8}\) | \(4.8661\times10^{-8}\) | 23.3832 | 0.99909 | 11.6911, 0.99634 |
| \(\infty\) | certified | (R) | \(\min(B_1,B_2)\) | 2.4291e+07 | \(1.9722\times10^{-8}\) | \(9.8608\times10^{-9}\) | 23.3824 | 0.99909 | 11.6911, 0.99634 |
| \(C_U\) (\(b\ge3\)) | float | (J) | \(\min(B_1,B_2)\) | 22534 | \(2.2086\times10^{-5}\) | \(1.1043\times10^{-5}\) | 23.6358 | 0.99910 | 11.6911, 0.99634 |
| \(C_U\) (\(b\ge3\)) | float | (R) | \(\min(B_1,B_2)\) | 27987 | \(1.7737\times10^{-5}\) | \(8.8685\times10^{-6}\) | 23.5861 | 0.99910 | 11.6911, 0.99634 |
| \(C_U\) (\(b\ge3\)) | certified | (J) | \(\min(B_1,B_2)\) | 4.9312e+06 | \(9.7321\times10^{-8}\) | \(4.8661\times10^{-8}\) | 23.3833 | 0.99909 | 11.6911, 0.99634 |
| \(C_U\) (\(b\ge3\)) | certified | (R) | \(\min(B_1,B_2)\) | 2.4291e+07 | \(1.9722\times10^{-8}\) | \(9.8608\times10^{-9}\) | 23.3824 | 0.99909 | 11.6911, 0.99634 |

(5.4) \(\varphi'(0)=\frac12\), \(\gamma'(0)=-\frac83\):
\[
y'(0)=\Pi(x_K,b_b)+\tfrac12\big(\Phi_W'(0)+\Phi_\varepsilon'(0)+\Pi(w_b,s_b)\big)B(0),\quad \Phi_W'(0)=\tfrac{16}3+\Pi_{pp}+\Pi_{BE}+\Pi_{BEB}+\tfrac12K_1(3b)\,\tfrac{e'}e,\quad \Phi_{\varepsilon,b}'(0)=\tfrac12K_1(b)\ (b\ge3),\ \Sigma_s\ (b=1):
\]

| | moments | coarse | \(\Pi(x_K,b_b)\) | \(\frac12\Phi_W'(0)B(0)\) | \(\frac12\Phi_\varepsilon'(0)B(0)\) | \(\frac12\Pi(w_b,s_b)B(0)\) | \(y'(0)\) |
|---|---|---|---|---|---|---|---|
| \(C_U\) | float | (J) | 13507.7 | 2275.0 | 681.7 | 6069.2 | 22533.6 |
| \(C_U\) | float | (R) | 13507.7 | 7728.2 | 681.7 | 6069.2 | 27986.8 |
| \(C_U\) | certified | (J) | 13507.7 | 2491548.1 | 2420025.1 | 6069.2 | 4931151.2 |
| \(C_U\) | certified | (R) | 13507.7 | 21851784.8 | 2420025.1 | 6069.2 | 24291395.9 |
| \(b=1\) | float | (J) | 2636.8 | 415.6 | 74.0 | 1049.9 | 4176.3 |
| \(b=1\) | float | (R) | 2636.8 | 1132.0 | 74.0 | 1049.9 | 4892.7 |
| \(b=1\) | certified | (J) | 2636.8 | 390.1 | 74.0 | 1049.9 | 4150.8 |
| \(b=1\) | certified | (R) | 2636.8 | 924.5 | 74.0 | 1049.9 | 4685.2 |

(5.5) \(C_U\):

| moments | coarse | \(e/e_{**}\) | \(e\) | \(y\) | \(B\) | \(\|X_K^{-1}\|\le\) | \(\delta_b\le\) |
|---|---|---|---|---|---|---|---|
| float | (J) | 1 | \(2.2086\times10^{-5}\) | 0.500000 | 11.8179 | 23.6358 | 0.999105 |
| float | (J) | 0.5 | \(1.1043\times10^{-5}\) | 0.249418 | 11.7547 | 15.6607 | 0.997959 |
| float | (J) | 0.1 | \(2.2086\times10^{-6}\) | 0.049790 | 11.7038 | 12.3171 | 0.996699 |
| float | (J) | 0 | \(0.0000\times10^{0}\) | 0.000000 | 11.6911 | 11.6911 | 0.996335 |
| float | (R) | 1 | \(1.7737\times10^{-5}\) | 0.500000 | 11.7930 | 23.5861 | 0.999101 |
| float | (R) | 0.5 | \(8.8685\times10^{-6}\) | 0.249098 | 11.7422 | 15.6374 | 0.997953 |
| float | (R) | 0.1 | \(1.7737\times10^{-6}\) | 0.049676 | 11.7013 | 12.3130 | 0.996697 |
| float | (R) | 0 | \(0.0000\times10^{0}\) | 0.000000 | 11.6911 | 11.6911 | 0.996335 |
| certified | (J) | 1 | \(9.7321\times10^{-8}\) | 0.500000 | 11.6917 | 23.3833 | 0.999085 |
| certified | (J) | 0.5 | \(4.8661\times10^{-8}\) | 0.244872 | 11.6914 | 15.4826 | 0.997912 |
| certified | (J) | 0.1 | \(9.7321\times10^{-9}\) | 0.048184 | 11.6912 | 12.2830 | 0.996680 |
| certified | (J) | 0 | \(0.0000\times10^{0}\) | 0.000000 | 11.6911 | 11.6911 | 0.996335 |
| certified | (R) | 1 | \(1.9722\times10^{-8}\) | 0.500000 | 11.6912 | 23.3824 | 0.999085 |
| certified | (R) | 0.5 | \(9.8608\times10^{-9}\) | 0.244578 | 11.6912 | 15.4763 | 0.997910 |
| certified | (R) | 0.1 | \(1.9722\times10^{-9}\) | 0.048103 | 11.6911 | 12.2819 | 0.996680 |
| certified | (R) | 0 | \(0.0000\times10^{0}\) | 0.000000 | 11.6911 | 11.6911 | 0.996335 |

(5.6) \(C_U\), \(B=\min(B_1,B_2,B_3)\) with \(\Pi(c,c)\) of (6.1) (not converged) and \(100\times\) it:

| moments | coarse | \(\Pi(c,c)\) | \(B(0)\) | \(e_{**}\) | \(\eta_{**}\) | \(\|X_K^{-1}\|\le\) at \(e_{**}\) |
|---|---|---|---|---|---|---|
| float | (J) | — (\(B_3\) dropped) | 11.6911 | \(2.2086\times10^{-5}\) | \(1.1043\times10^{-5}\) | 23.6358 |
| float | (J) | used (6.1) | 7.4231 | \(2.5432\times10^{-5}\) | \(1.2716\times10^{-5}\) | 15.9233 |
| float | (J) | \(100\times\) used | 7.4231 | \(2.4313\times10^{-5}\) | \(1.2156\times10^{-5}\) | 18.2660 |
| float | (R) | — (\(B_3\) dropped) | 11.6911 | \(1.7737\times10^{-5}\) | \(8.8685\times10^{-6}\) | 23.5861 |
| float | (R) | used (6.1) | 7.4231 | \(2.1429\times10^{-5}\) | \(1.0714\times10^{-5}\) | 15.7663 |
| float | (R) | \(100\times\) used | 7.4231 | \(2.0315\times10^{-5}\) | \(1.0157\times10^{-5}\) | 17.8262 |
| certified | (J) | — (\(B_3\) dropped) | 11.6911 | \(9.7321\times10^{-8}\) | \(4.8661\times10^{-8}\) | 23.3833 |
| certified | (J) | used (6.1) | 7.4231 | \(1.4955\times10^{-7}\) | \(7.4774\times10^{-8}\) | 14.8533 |
| certified | (J) | \(100\times\) used | 7.4231 | \(1.4934\times10^{-7}\) | \(7.4669\times10^{-8}\) | 14.8756 |
| certified | (R) | — (\(B_3\) dropped) | 11.6911 | \(1.9722\times10^{-8}\) | \(9.8608\times10^{-9}\) | 23.3824 |
| certified | (R) | used (6.1) | 7.4231 | \(3.0286\times10^{-8}\) | \(1.5143\times10^{-8}\) | 14.8477 |
| certified | (R) | \(100\times\) used | 7.4231 | \(3.0278\times10^{-8}\) | \(1.5139\times10^{-8}\) | 14.8522 |

## 6. Constants

(6.1) Free kernel constants on the torus \(N=3N_c\) (`w30_kernels.py`, method [aui §6]; \(b=1\): W28 [aui 179–209]); \(a_N\): value at the largest \(N\), \(d_N=a_N-a_{N-6}\), \(r\): ratio of the last two differences; used \(=1.05\max\big(a_N,\,a_N+d_N\frac r{1-r}\big)\) if \(0<r<0.9\) (conv), else \(1.05\,a_N\) (not in \(B\), (5.2)). Float.

| \(b\) | constant | \(N=12\) | \(N=18\) | \(N=24\) | \(N=30\) | \(N=36\) | ratio | used | conv |
|---|---|---|---|---|---|---|---|---|---|
| 1 | \(\llbracket b_b\rrbracket\) | 11.5148 | 13.4289 | 14.0744 | 14.2895 | 14.362 | 0.337 | 15.1189 | yes |
| 1 | \(\llbracket c\rrbracket\) | 12.8918 | 16.6173 | 18.1029 | 18.7426 | 19.0198 | 0.433 | 20.1933 | yes |
| 1 | \(\llbracket c^2\rrbracket\) | 56.4868 | 86.3769 | 99.9515 | 106.221 | 109.278 | 0.488 | 117.799 | yes |
| 1 | \(\Pi(x_K,b_b)\) | 1145.46 | 1930.36 | 2290.21 | 2428.93 | 2480.58 | 0.372 | 2636.8 | yes |
| 1 | \(\Pi(w_b,s_b)\) | 403.356 | 552.539 | 593.655 | 603.846 | 606.251 | 0.236 | 637.343 | yes |
| 1 | \(\Pi(b_b^\dagger,b_b)\) | 2387.44 | 4749.38 | 6116.53 | 6736.29 | 6992.86 | 0.414 | 7532.81 | yes |
| 1 | \(\Pi(c,c)\) | 4238.43 | 11186.8 | 16539.3 | 19799.3 | 21540 | 0.534 | 24710.9 | yes |
| 3 | \(\llbracket b_b\rrbracket\) | 18.4706 | 22.9214 | 24.941 | 25.8415 |  | 0.446 | 27.8945 | yes |
| 3 | \(\llbracket c\rrbracket\) | 30.7263 | 43.0347 | 49.3017 | 52.7771 |  | 0.555 | 59.9588 | yes |
| 3 | \(\llbracket c^2\rrbracket\) | 249.488 | 443.911 | 554.281 | 615.02 |  | 0.550 | 723.822 | yes |
| 3 | \(\Pi(x_K,b_b)\) | 2161.08 | 4044.58 | 5191.87 | 5790.67 |  | 0.522 | 6766.61 | yes |
| 3 | \(\Pi(w_b,s_b)\) | 374.989 | 515.108 | 567.542 | 585.602 |  | 0.344 | 624.845 | yes |
| 3 | \(\Pi(b_b^\dagger,b_b)\) | 6932.8 | 16149.1 | 23672.2 | 28439.8 |  | 0.634 | 38522.8 | yes |
| 3 | \(\Pi(c,c)\) | 25713.2 | 80332.9 | 139141 | 189365 |  | 0.854 | 507352 | yes |
| 9 | \(\llbracket b_b\rrbracket\) | 22.8694 | 29.2891 | 32.534 | 34.1172 |  | 0.488 | 37.4067 | yes |
| 9 | \(\llbracket c\rrbracket\) | 44.9739 | 65.7403 | 77.2292 | 84.0804 |  | 0.596 | 98.9116 | yes |
| 9 | \(\llbracket c^2\rrbracket\) | 499.513 | 966.286 | 1257.83 | 1421.47 |  | 0.561 | 1712.37 | yes |
| 9 | \(\Pi(x_K,b_b)\) | 2843.15 | 5608.66 | 7515.63 | 8621.42 |  | 0.580 | 10655 | yes |
| 9 | \(\Pi(w_b,s_b)\) | 494.109 | 698.303 | 780.7 | 812.249 |  | 0.383 | 873.416 | yes |
| 9 | \(\Pi(b_b^\dagger,b_b)\) | 11018.3 | 27784.6 | 43538.9 | 54780.4 |  | 0.714 | 86922.8 | yes |
| 9 | \(\Pi(c,c)\) | 55085.6 | 189177 | 354593 | 513653 |  | 0.962 | 539336 | no |
| 27 | \(\llbracket b_b\rrbracket\) |  | 32.0741 | 35.9162 | 37.8511 |  | 0.504 | 41.8046 | yes |
| 27 | \(\llbracket c\rrbracket\) |  | 77.0166 | 91.3658 | 100.097 |  | 0.608 | 119.351 | yes |
| 27 | \(\llbracket c^2\rrbracket\) |  | 1303.17 | 1726.77 | 1965.63 |  | 0.564 | 2388.19 | yes |
| 27 | \(\Pi(x_K,b_b)\) |  | 6306.83 | 8591.43 | 9965.08 |  | 0.601 | 12638.2 | yes |
| 27 | \(\Pi(w_b,s_b)\) |  | 774.943 | 871.003 | 909.147 |  | 0.397 | 980.98 | yes |
| 27 | \(\Pi(b_b^\dagger,b_b)\) |  | 33898.3 | 54499.2 | 69832.2 |  | 0.744 | 120184 | yes |
| 27 | \(\Pi(c,c)\) |  | 259904 | 502032 | 744084 |  | 1.000 | 781288 | no |
| 81 | \(\llbracket b_b\rrbracket\) |  | 33.0992 | 37.1696 | 39.2415 |  | 0.509 | 43.4592 | yes |
| 81 | \(\llbracket c\rrbracket\) |  | 81.374 | 96.8698 | 106.358 |  | 0.612 | 127.407 | yes |
| 81 | \(\llbracket c^2\rrbracket\) |  | 1447.48 | 1930.48 | 2203.31 |  | 0.565 | 2685.35 | yes |
| 81 | \(\Pi(x_K,b_b)\) |  | 6565.3 | 8995.18 | 10474.2 |  | 0.609 | 13413.5 | yes |
| 81 | \(\Pi(w_b,s_b)\) |  | 802.338 | 903.536 | 944.191 |  | 0.402 | 1020.06 | yes |
| 81 | \(\Pi(b_b^\dagger,b_b)\) |  | 36306.4 | 58897.3 | 75955.2 |  | 0.755 | 134970 | yes |
| 81 | \(\Pi(c,c)\) |  | 290179 | 566422 | 846167 |  | 1.013 | 888475 | no |
| \(\infty\) | \(\llbracket b_b\rrbracket\) |  | 33.6318 | 37.8225 | 39.9673 | 41.0743 | 0.516 | 44.368 | yes |
| \(\infty\) | \(\llbracket c\rrbracket\) |  | 83.6823 | 99.7944 | 109.689 | 116.361 | 0.674 | 136.682 | yes |
| \(\infty\) | \(\llbracket c^2\rrbracket\) |  | 1527.16 | 2043.6 | 2335.59 | 2527.07 | 0.656 | 3036.35 | yes |
| \(\infty\) | \(\Pi(x_K,b_b)\) |  | 6699.83 | 9206.47 | 10741.7 | 11632.6 | 0.580 | 13507.7 | yes |
| \(\infty\) | \(\Pi(w_b,s_b)\) |  | 816.408 | 920.288 | 962.246 | 978.517 | 0.388 | 1038.27 | yes |
| \(\infty\) | \(\Pi(b_b^\dagger,b_b)\) |  | 37591.3 | 61261.4 | 79264.5 | 91416.8 | 0.675 | 122490 | yes |
| \(\infty\) | \(\Pi(c,c)\) |  | 306880 | 602231 | 903258 | 1.18041e+06 | 0.921 | 1.23943e+06 | no |

\(C_U\): \(\Pi(b_b^\dagger,b_b)\) from \(b=81\), all others from \(b=\infty\).
(6.2) \(E\)-moments at level \(L\) (f / c): float \(=1.01\times\) W26 `mom_*.json` [bus 210–234] (\(K_1=6m_1^2\), \(S_1=4m_1\); \(L\ge81\): \(b=\infty\) values, moments increase with \(b\) [bus 226]); certified: \(L=3\) [BASC 94–99], \(L\ge9\) [bus 176] (\(S_1=4m_1\)); \(\Pi_{BE}+\Pi_{BEB}\): (3.6).

| level \(b\) | \(L\) | \(m_0\) f / c | \(S_1\) f / c | \(K_1\) f / c | \(\frac14M_2^2\) f / c | \(\Pi_{BE}+\Pi_{BEB}\) (at \(3b\)) f / c |
|---|---|---|---|---|---|---|
| 1 | \(3b\) | 7.6281 / 7.5535 | 17.0274 / 16.8795 | 108.7 / 81.1088 | 82.01 / 81.4684 | 187.30 / 185.61 |
| 3 | \(b\) | 7.6281 / 7.5535 | 17.0274 / 16.8795 | 108.7 / 81.1088 | 82.01 / 81.4684 |  |
| 3 | \(3b\) | 8.9434 / 159.981 | 21.8875 / 1485.92 | 179.6 / 827989 | 147.1 / 3.39254e+06 | 233.75 / 12224.81 |
| 9 | \(b\) | 8.9434 / 159.981 | 21.8875 / 1485.92 | 179.6 / 827989 | 147.1 / 3.39254e+06 |  |
| 9 | \(3b\) | 9.4129 / 159.981 | 23.8692 / 1485.92 | 213.7 / 827989 | 184.1 / 3.39254e+06 | 252.14 / 12224.81 |
| 27 | \(b\) | 9.4129 / 159.981 | 23.8692 / 1485.92 | 213.7 / 827989 | 184.1 / 3.39254e+06 |  |
| 27 | \(3b\) | 9.6468 / 159.981 | 24.9384 / 1485.92 | 233.2 / 827989 | 207.5 / 3.39254e+06 | 261.90 / 12224.81 |
| 81 | \(b\) | 9.6468 / 159.981 | 24.9384 / 1485.92 | 233.2 / 827989 | 207.5 / 3.39254e+06 |  |
| 81 | \(3b\) | 9.6468 / 159.981 | 24.9384 / 1485.92 | 233.2 / 827989 | 207.5 / 3.39254e+06 | 261.90 / 12224.81 |
| \(\infty\) | \(b\) | 9.6468 / 159.981 | 24.9384 / 1485.92 | 233.2 / 827989 | 207.5 / 3.39254e+06 |  |
| \(\infty\) | \(3b\) | 9.6468 / 159.981 | 24.9384 / 1485.92 | 233.2 / 827989 | 207.5 / 3.39254e+06 | 261.90 / 12224.81 |

(6.3) Status.

| quantity | status | source |
|---|---|---|
| (6.1), \(b\ge3\) | float | `w30_kernels.py`, `kernels_b*_Nc*.json` |
| (6.1), \(b=1\) | float | [aui 179–209] |
| (2.7): \(\sup_k\|H_b\|\), \(\sup_k\|\hat b\|\), \(\delta_{\rm free}(b)\) | float | `w30_free.py` |
| (6.2) float column | float | W26 `mom_*.json` \(\times1.01\) |
| (6.2) certified column, \(L=3\) | certified | [BASC 94–99] |
| (6.2) certified column, \(L\ge9\) | certified | [bus 176] |
| \(\Pi_{BE}+\Pi_{BEB}\) | as its moments | (3.6) |
| \(\Pi_{pp}=\frac{16}3\); \(\gamma\); \(\varphi\); \(\rho_L\) | exact | [biva 260]; [ca 90–95]; (3.1); (3.2) |
| \(\Sigma_s\) (\(b=1\)) | float | [biva 346] |
| \(e_{**}\), \(\eta_{**}\), \(\|X_K^{-1}\|\), \(\delta_b\) bounds of Theorem 2, (5.3)–(5.6) | float | (6.1) |

## 7. Checks

(7.1) `w30_free.py`, dense \(324\times324\) symbols at 10 \(k\) per \(b\) (\(k_*^{(1)}\), \((0.1,0.2,0.3,0.4)\), \((\pi,0,0,0)\), \(\pi\mathbb 1\), \((0,0,0,0.05)\), \((\frac\pi2,\frac\pi2,0,0)\), \((10^{-3},0,0,0)\), 3 random, seed 20261235); max over \(k\) and \(b\in\{1,3,9,27,81,\infty\}\) (float64):

| identity | max |
|---|---|
| (2.1) \(\|\hat D_c^{-1}-[(1-t)+t\hat Q\hat D_b^{-1}\hat Q^\dagger]\|\) | \(1.4\times10^{-12}\) |
| (2.1) \(|v_c-v_{3b}|\), \(v_{3b}\) direct: \(b=1,3,9\); \(b=27\) (\(v_{81}\) exact, 2 \(k\)) | \(9.7\times10^{-13}\) (\(|v_{3b}|\le3.9\times10^3\)) |
| (2.1) same, \(b=81,\infty\) (both sides alias cutoff 13; \(b=\infty\): fixed point \(v_c=v_\infty\)) | \(2.3\times10^{-5}\) (\(|v|\le4.0\times10^3\)) |
| (2.2) \(\|\hat X_K-[\hat D+\hat Q^\dagger\chi'(\hat D_c-1)\hat Q\hat c_b]\|\) | \(3.3\times10^{-16}\) |
| (2.3) \(\|\hat X_K\hat b-1\|\), \(\|H_b-H_b^*\|\) | \(4.1\times10^{-12}\), \(1.8\times10^{-12}\) |
| (2.4) \(\|[\hat X_K,\hat X_K^*]\|\), \(\|\hat\varepsilon_W^2-1\|\), \(\|c_b^2-1\|\) | \(3.9\times10^{-15}\), \(4.1\times10^{-15}\), \(8.3\times10^{-16}\) |
| \(\|H_b\|\) under signed permutations of \(k\) (\(b\le27\); \(b=81,\infty\)) | \(8.0\times10^{-15}\); \(3.7\times10^{-6}\) (cutoff) |

(7.2) `w30_check_det.py`, every \(b\in\{1,3,9,27,81,\infty\}\): (2.5) \(\big|\log|\det\hat X_K|-\log(\text{formula})\big|\le1.1\times10^{-13}\) at 8 generic \(k\) and 8 small \(k\) (\(|k|=10^{-1},\dots,10^{-4}\), two directions), \(\det\hat X_K\) real positive; (2.6) at \(|k|=10^{-4}\): \(\det\hat X_K/\prod_{l\ne0}(1+v_b(\frac{2\pi l}3)^2)^{-2}=1-O(10^{-8})\), \(\|c_b(p_0)+\chi\|\le3.3\times10^{-5}\);

| \(b\) | 1 | 3 | 9 | 27 | 81 | \(\infty\) |
|---|---|---|---|---|---|---|
| \(\|H_b(k)\|\), \(|k|=10^{-4}\), \(k\parallel e_4\) | 0.577372 | 0.866059 | 1.039270 | 1.113504 | 1.140637 | 1.154719 |
| \(\max_{|k|\le0.1}\|H_b(k)\|\) (8 points) | 0.6006 | 0.9004 | 1.0804 | 1.1575 | 1.1857 | 1.2003 |

(7.3) `w30_check_sym.py`: \(b=1\): \(v_c\) vs W28 \(v\): \(2.2\times10^{-16}\), \(v_c\) vs direct \(v_3\): \(6.7\times10^{-16}\); (2.1) vs direct \(v_{3b}\): \(b=3\) \(2.3\times10^{-15}\), \(b=9\) \(2.3\times10^{-14}\), \(b=27\) (exact \(v_{81}\)) \(1.7\times10^{-13}\); alias cutoff 13 vs exact at \(b=81\): \(1.9\times10^{-5}\) (\(|v|\le0.67\)); `vtable` vs direct (\(b=3,9\), \(N=12\)): \(7.2\times10^{-16}\).
(7.4) `w30_check_kern.py`: `kernels_b1_Nc4.json` vs W28 `kernels2_Nc4.json`, 10 constants: max relative deviation \(1.5\times10^{-15}\).
(7.5) `w30_lattice.py`: \(\Lambda=(3,3,3,6)\) (\(\dim=1944\), time-antiperiodic), \(\Lambda'=(1,1,1,2)\); fields `near1`, `hol`, \(C_R\), \(Y_R=1-X_KC_R\) as [aui 229] with \(b_b\) of (2.8) (torus \(N=24\)), \(R=6\); \(E_b\), \(E_{3b}\): FFT of \(c_b\), \(c_{3b}\) on the antiperiodic \(32^4\) grid, kept \(|z|_1\le16\) (fine), \(|Z|_1\le24\) (coarse); dropped \(\sum\|E\|\): \(E_3\) \(1.1\times10^{-4}\), \(E_9\) \(7.1\times10^{-7}\) (\(b=3\)); \(E_9\) \(2.6\times10^{-4}\), \(E_{27}\) \(1.5\times10^{-6}\) (\(b=9\)); \(\mathrm{pine}=P_fX_K^{-1}W\); Along: max of \(\|\mathrm{pine}\,\mathrm{lake}-P_f\|,\|\mathrm{lake}\,\mathrm{pine}-W\|,\|P_f\mathrm{pine}-\mathrm{pine}\|,\|\mathrm{pine}\,W-\mathrm{pine}\|,\|X_KP_fX_K^{-1}-W\|\). Float64.
\(b=3\):

| field | \(\eta_b\) | \(\eta'/\eta_b\) | \(\|\mathrm{art}_b^2-1\|\) | \(\|\mathrm{art}_{3b}^2-1\|\) | \(\delta_b\) | \(\sigma_{\min}(X_K)\) | \(\|X_K^{-1}\|\) | \(\|\mathrm{pine}\|\) | \(\|Y_R\|\) | \(\|Y_R(V)-Y_R(V_0)\|/e\) | \(\|\mathrm{art}_b^2-1\|/e\) | \(\|\mathrm{art}_{3b}^2-1\|/e'\) | Along, max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V=1 | 0 | — | 1.99e-05 | 1.88e-09 | 0.869669 | 0.493636 | 2.0258 | 2.0258 | 0.1772 | — | — | — | 1.4e-14 |
| near1_eta=1e-4 | 0.0001 | 0.867 | 6.41e-05 | 0.000125 | 0.869671 | 0.493633 | 2.0258 | 2.0258 | 0.1772 | 0.42 | 0.32 | 0.719 | 2.3e-14 |
| near1_eta=1e-3 | 0.001 | 0.867 | 0.000636 | 0.00125 | 0.869687 | 0.493604 | 2.0259 | 2.0259 | 0.1774 | 0.42 | 0.318 | 0.72 | 1.5e-14 |
| near1_eta=1e-2 | 0.01 | 0.867 | 0.00636 | 0.0125 | 0.869849 | 0.493317 | 2.0271 | 2.0271 | 0.1790 | 0.421 | 0.318 | 0.721 | 1.2e-14 |
| hol_flat | 1.57e-16 | — | 1.99e-05 | 5.94e-09 | 0.869669 | 0.493636 | 2.0258 | 2.0258 | 0.1772 | — | — | — | 1.3e-14 |
| hol_eta=1e-3 | 0.001 | 1.05 | 0.000679 | 0.00124 | 0.869669 | 0.493636 | 2.0258 | 2.0258 | 0.1772 | 0.353 | 0.339 | 0.594 | 1.3e-14 |

\(b=9\):

| field | \(\eta_b\) | \(\eta'/\eta_b\) | \(\|\mathrm{art}_b^2-1\|\) | \(\|\mathrm{art}_{3b}^2-1\|\) | \(\delta_b\) | \(\sigma_{\min}(X_K)\) | \(\|X_K^{-1}\|\) | \(\|\mathrm{pine}\|\) | \(\|Y_R\|\) | \(\|Y_R(V)-Y_R(V_0)\|/e\) | \(\|\mathrm{art}_b^2-1\|/e\) | \(\|\mathrm{art}_{3b}^2-1\|/e'\) | Along, max |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V=1 | 0 | — | 4.56e-05 | 3.56e-09 | 0.903123 | 0.429383 | 2.3289 | 2.3289 | 0.2454 | — | — | — | 1.4e-14 |
| near1_eta=1e-4 | 0.0001 | 0.867 | 7.65e-05 | 0.000115 | 0.903124 | 0.429380 | 2.3289 | 2.3289 | 0.2454 | 0.44 | 0.383 | 0.663 | 1.8e-14 |
| near1_eta=1e-3 | 0.001 | 0.867 | 0.00066 | 0.00115 | 0.903137 | 0.429353 | 2.3291 | 2.3291 | 0.2456 | 0.44 | 0.33 | 0.663 | 1.8e-14 |
| near1_eta=1e-2 | 0.01 | 0.867 | 0.00662 | 0.0115 | 0.903265 | 0.429084 | 2.3305 | 2.3305 | 0.2474 | 0.44 | 0.331 | 0.664 | 1.1e-14 |
| hol_flat | 1.57e-16 | — | 4.56e-05 | 1.37e-08 | 0.903123 | 0.429383 | 2.3289 | 2.3289 | 0.2454 | — | — | — | 1.3e-14 |
| hol_eta=1e-3 | 0.001 | 1.05 | 0.000703 | 0.00122 | 0.903123 | 0.429382 | 2.3289 | 2.3289 | 0.2454 | 0.385 | 0.352 | 0.582 | 1.1e-14 |

\(b=3\): \(V=1\): \(\big|\delta_b-\max_{k\in\{(0,0,0,\frac\pi2),(0,0,0,\frac{3\pi}2)\}}\|\hat P_f-\hat W\|\big|=3.0\times10^{-7}\) (symbol value 0.869669); all fields: \(\|[X_K,X_K^*]\|\le6.7\times10^{-15}\), \(\|X_K^{-1}+X_K^{-*}-2\|\le1.6\times10^{-14}\) ((2.4)), \(\|\varepsilon_W^2-1\|\le1.2\times10^{-14}\), \(|\sigma_{\min}(X_K)-\sqrt{1-\delta_b^2}|\le3.4\times10^{-15}\); \(\|Y_R\|\le0.1790<\frac12\Rightarrow\|X_K^{-1}\|\le\|C_R\|/(1-\|Y_R\|)\le2.7766\) (observed \(\le2.0271\)); \(\|Y_R(V)-Y_R(V_0)\|/e\le0.421\) vs \(y'(0)=9394.9\) ((5.3), float, (J)), \(\|\mathrm{art}_b^2-1\|/e\le0.340\) vs \(K_1(3)\le81.1088\) ((6.2), certified); peak RSS 1339 MB.
\(b=9\): \(V=1\): \(\big|\delta_b-\max_{k\in\{(0,0,0,\frac\pi2),(0,0,0,\frac{3\pi}2)\}}\|\hat P_f-\hat W\|\big|=1.5\times10^{-7}\) (symbol value 0.903123); all fields: \(\|[X_K,X_K^*]\|\le7.4\times10^{-15}\), \(\|X_K^{-1}+X_K^{-*}-2\|\le2.0\times10^{-14}\) ((2.4)), \(\|\varepsilon_W^2-1\|\le2.0\times10^{-14}\), \(|\sigma_{\min}(X_K)-\sqrt{1-\delta_b^2}|\le1.0\times10^{-14}\); \(\|Y_R\|\le0.2474<\frac12\Rightarrow\|X_K^{-1}\|\le\|C_R\|/(1-\|Y_R\|)\le3.6030\) (observed \(\le2.3305\)); \(\|Y_R(V)-Y_R(V_0)\|/e\le0.440\) vs \(y'(0)=17283.0\) ((5.3), float, (J)), \(\|\mathrm{art}_b^2-1\|/e\le0.383\) vs \(K_1(9)\le827989\) ((6.2), certified); peak RSS 1237 MB.
(7.6) Every run under `run_guard.sh` (`/usr/bin/time -l`, kill above 1900 MB), one process at a time; peak RSS per run: `receipt.json`; maximum 1339 MB (`lat_b3_R6_Nc8_RA16_RC24_NE32`).

## 8. Open

- (O1) Free kernel constants of §6: float (torus \(N\le30\), \(b=\infty\): \(N\le36\); geometric-tail extrapolation \(\times1.05\), (6.1)); \(\Pi(c,c)\) not converged for \(b\ge9\) (\(r\ge0.92\)), not used (5.2); certification route as [aui 252] per \(b\).
- (O2) Uniformity in \(b\): computed \(b\in\{3,9,27,81\}\) and \(b=\infty\) (alias cutoff 13); \(b\ge243\) not computed. Route to a proof: joint continuity of \(c_b\) in \((\varepsilon,p)\in[0,\frac1{27}]\times\mathbb R^4\), \(\varepsilon=\frac1b\) ([bus (2.1), Lemma F, §7(b)]), with (2.5)–(2.6) at \(\varepsilon=0\), gives \(\sup_b\delta_{\rm free}(b)<1\) by compactness; not written out. Uniformity of \(\llbracket b_b\rrbracket,\Pi(x_K,b_b),\dots\) in \(b\): float only.
- (O3) \(\sup_k\|H_b(k)\|\): float (grid + Nelder–Mead); Lemma F is qualitative. Certified enclosure needs (2.3) in a form regular at \(k=0\) ((2.6)).
- (O4) \(E\)-moments: float \(K_1\le6m_1^2\) (W26 FFT moments \(\times1.01\)); certified \(K_1\le827989\), \(\frac14M_2^2\le3.39254\times10^6\) [bus 176] give the certified rows of (5.3) and Theorem 2 (loss \((\bar m_1/m_1)^2\approx3625\) [bus 237]). \(\Sigma_s\) (\(b=1\)) float [biva 346].
- (O5) Donor `JointB` with an independent coarse field \(U.2\) and follow term [Gu:27]: route coarse field \(\Phi'_3(V)\) (follow \(=0\)) [at 137–140]; row (J) uses only \(e'\le e\) (observed \(\eta'/\eta_b=1.05\) on `hol`, (7.5)); row (R) needs no hypothesis (3.4).
- (O6) Locality (Combes–Thomas, [aui Thm 2]) at level \(b\): needs \(\|\varepsilon_c^\rho-\varepsilon_c\|\) for \(\varepsilon_c=\mathrm{sgn}\,\mathrm{art}_{3b}\) in place of [aui (5.3)]; not done.
- (O7) Lattice check (7.5): only \(L=(3,3,3,6)\), \(b=3,9\), \(R=6\), two field families, \(10^{-4}\le\eta\le10^{-2}\) (above \(\eta_{**}\)).
