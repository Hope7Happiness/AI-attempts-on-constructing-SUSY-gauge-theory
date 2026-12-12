# Route Kato intertwiner \(X_K\): explicit uniform inverse at \(b=3\), \(s=1\)

Issue #305, route `adjoint_overlap`, C15 row 'coarse-level gaps' (route `Along` uniformity). Human operator: Li Botao. Author: Claude subagent W28 (Anthropic); host re-check of (2.1), (2.2) (\(D(p)(1-i\slashed w)=1\)), (2.6) (normality, \(X_K^{-1}=1+iH\), \(\delta=\|H\|(1+\|H\|^2)^{-1/2}\)), the decomposition (3.3) including \(T_1\) via \(Q'=A^{1/2}Q\) and \(T_5\) via \(Q'^\dagger Q'=\mathcal C(B^\dagger)\mathcal C(B)\), (3.6), (4.1)–(4.5), \(B_3\) of (4.3), \(\varepsilon_W^\rho-\varepsilon_W\) of (5.3) (by hand); consistency \(1/0.46505=2.1503=\sup\|\hat b\|\), \((2.1503^2-1)^{1/2}=1.9036=\sup\|H_b\|\); replay of `w28_assemble.py` and `w28_check_sym.py` from [along_uniform_inverse/](along_uniform_inverse/) (identical `assemble_out.json`, `check_sym_out.json`). Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`, local copies as [at 7]: [Op] `YM/CF/Peaks/Opening`, [Hb] `YM/CF/Peaks/Harbor`, [Pn] `YM/CF/Peaks/Pan`.
Route `claude_donor_transfer/`: [at] `along_transfer.md`, [biva] `blocked_involution_vs_art.md`, [BASC] `blocked_art_safe_certified.md`, [bus] `blocked_art_uniform_safe.md`, [ca] `centre_anchored_block.md`.
Scripts (folder `along_uniform_inverse/`; W24/W27 modules imported from [blocked_involution_vs_art/](blocked_involution_vs_art/), [along_transfer/](along_transfer/) by relative path): `w28_sym.py`, `w28_check_sym.py`, `w28_kernels.py`, `w28_kernels2.py`, `w28_check_kernels.py`, `w28_epi.py`, `w28_assemble.py`, `w28_lattice.py`, `w28_receipt.py`, `run_guard.sh`; outputs `check_sym_out.json`, `kernels_Nc*.json` (first generation, all 81 offsets; \(N_c=4\) used in `w28_check_kernels.py`), `kernels2_Nc*.json`, `check_kernels_out.json`, `epi_N32.json`, `assemble_out.json`, `lattice_R2_Nc4.json` (probe), `lattice_R6_Nc8.json`; logs `log_*.txt`, `time_*.txt`; `receipt.json` (sha256, peak RSS).

Notation [biva 9–16], [at 124–135]: \(\eta=\max_p\|1-U_p\|\), \(e=g(\eta)\), \(g(t)=t\sqrt{4-t^2}\), \(a=\sqrt{1-30e}\); Adm \(=\{\eta\le\frac1{120}\}\) [ca 9]; \(S=\mathrm{sgn}\,H\), \(D=\frac12(1+\chi S)\), hence \(\varepsilon=S\) [at 126]; \(Q=Q''(U)\), \(P=Q^\dagger Q\), \(G=(D+P)^{-1}\), \(\varepsilon''=\chi'(3-4QGQ^\dagger)\) [biva 16]; \(Q'=A^{1/2}Q\), \(\gamma\le A\le1\), \(\gamma=1-\frac83e+\frac{222}{81}e^2\) [biva 176–178]; \(\varepsilon_W=Q^\dagger\varepsilon''Q+\chi(1-P)\), \(P_f=\frac12(1+\varepsilon)\), \(W=\frac12(1+\varepsilon_W)\) [at (2.2)];
\[
X_K=WP_f+(1-W)(1-P_f)=\tfrac12(1+\varepsilon_W\varepsilon),\qquad \delta=\|P_f-W\|,\qquad \sigma_{\min}(X_K)=(1-\delta^2)^{1/2}\quad[\text{at }(5.1)].
\]
Kernels \(k_x(z)\) (dependence on \(x\) through \(o(x)\)), \(\mathcal C_U(k)=\sum_zM_{k(z)}\Theta_z(U)\), \(\llbracket k\rrbracket\), \(\Pi(k,l)\), \(X(z_1,z_2)\): [biva D2.1, L2.1–L2.4]; free kernels \(s\), \(B\), \(\mathfrak E\), \(1_c\) [biva L2.2(d),(f),(g)]; \(\delta_0\): \((\delta_0)_x(z)=\delta_{z0}1_4\).

## 1. Results

**Theorem 1 (uniform inverse).** \(\Lambda=\prod_\mu\mathbb Z_{L_\mu}\) (\(L_\mu=3L^c_\mu\), every \(L^c\)) or \(\mathbb Z^4\); \(U\in\mathrm{Adm}\); \(b\) the free inverse kernel (2.7); \(y(e)\), \(B(e)\) of (4.2)–(4.3). If \(y(e)\le\frac12\):
\[
X_K(U)\ \text{invertible},\quad X_K^{-1}=\mathcal C_U(b)\sum_{n\ge0}Y^n,\quad \|X_K^{-1}\|\le\frac{B(e)}{1-y(e)}\le2B(e),\quad \delta(U)\le\Big(1-\frac{(1-y(e))^2}{B(e)^2}\Big)^{1/2}\le\Big(1-\frac1{4B(e)^2}\Big)^{1/2}<1 .
\]
Thresholds (float, §4): with \(B=B_3\) (used constants, §6): \(y(e)\le\frac12\iff e\le e_K=1.8956\times10^{-5}\iff\eta\le\eta_K=9.4784\times10^{-6}\) (\(\eta\le1/105503\)); at \(e=e_K\): \(\|X_K^{-1}\|\le6.6748\), \(\delta\le0.98872\); at \(e=0\) (every flat \(U\in\mathrm{Adm}\), nontrivial holonomy and exact zero modes of \(D\) included): \(X_K^{-1}=\mathcal C_U(b)\), \(\|X_K^{-1}\|\le3.2945\), \(\delta\le0.95282\). Uniform in \(\Lambda\) (constants are \(\mathbb Z^4\) kernel norms, [biva L2.1]).

**Theorem 2 (locality of \(X_K^{-1}\), pine, lake).** Hypotheses of Theorem 1, \(y(e)\le\frac12\), \(\kappa>0\) with \(\beta_\kappa=4(e^\kappa-1)<a\), \(\delta_\kappa=\frac12\sigma(\kappa)<c''(e)\), \(\|X_K^{-1}\|\Delta_X(\kappa)<1\) ((5.2)–(5.4)). For \(x\in\Lambda_X\), \(y\in\Lambda_{Y}\), \(d_c\) the coarse \(\ell^1\) distance:
\[
\|X_K^{-1}(x,y)\|\le A_\kappa e^{-\kappa d_c(X,Y)},\quad \|\mathrm{pine}(x,y)\|\le(1+\tfrac{\sigma(\kappa)}2)(1+\tfrac{\Delta_W(\kappa)}2)A_\kappa e^{-\kappa d_c(X,Y)},\quad \|\mathrm{lake}(x,y)\|\le(1+\Delta_X(\kappa))(1+\tfrac{\sigma(\kappa)}2)e^{-\kappa d_c(X,Y)},
\]
\(A_\kappa=\|X_K^{-1}\|/(1-\|X_K^{-1}\|\Delta_X(\kappa))\). Values: §5 table.

**Corollary 3 (route `Along`, \(K=X_K\)).** Under Theorem 1, [at (1.19)] with \(K=X_K\), \(\mathrm{foal}=P_f\), \(\mathrm{wh}=W\) [at 101–106, 249–251]: \(\mathrm{lake}=X_KP_f=WX_K\), \(\mathrm{pine}=P_fX_K^{-1}W=X_K^{-1}W=P_fX_K^{-1}\),
\[
X_KP_fX_K^{-1}=W,\quad \mathrm{pine}\,\mathrm{lake}=P_f,\quad \mathrm{lake}\,\mathrm{pine}=W,\quad P_f\,\mathrm{pine}=\mathrm{pine},\quad \mathrm{pine}\,W=\mathrm{pine},\quad \|\mathrm{pine}\|\le\frac{B(e)}{1-y(e)} ;
\]
\(X_KP_f=WP_f=WX_K\) (definition of \(X_K\)) \(\Rightarrow\) all identities; donor counterpart (1.12) [at 60]. Unitary ticket \(X_K(1-(P_f-W)^2)^{-1/2}\) [at 251].

## 2. Free symbol (exact)

(2.1) Every \(U\), \(D_c=2D''\) (\(s=1\)) [at (2.1)], \(\chi Q^\dagger=Q^\dagger\chi'\), \(Q^\dagger\chi'Q=\chi P\) [at 126]:
\[
\varepsilon_W=Q^\dagger\chi'(2D_c-1)Q+\chi(1-P)=\chi+2Q^\dagger\chi'(D_c-1)Q,\qquad X_K=\tfrac12(1+\chi\varepsilon)+Q^\dagger\chi'(D_c-1)Q\varepsilon=D+Q^\dagger\chi'(D_c-1)Q\varepsilon .
\]
(2.2) \(U=1\), coarse momentum \(k\), \(p_l=(k+2\pi l)/3\), \(l\in\{0,1,2\}^4\) [at 252]; \(a_l=-1+\sum_\mu(1-\cos p_{l\mu})\), \(\rho_l=(a_l^2+|\sin p_l|^2)^{1/2}\), \(w_l=\sin p_l/(\rho_l+a_l)\), \(q_l=e^{ip_l\cdot\mathbb 1}\prod_\mu\frac{1+2\cos p_{l\mu}}3\), \(\sum_l|q_l|^2=1\), \(\hat Q=(q_l1_4)_l\):
\[
\hat D=\oplus_lD(p_l),\ \ D(p)=\frac{\rho+a+i\slashed s}{2\rho},\ \ D(p)^{-1}=1-i\slashed w\ \ [\text{biva }277]\quad\big(D(1-i\slashed w)=\tfrac{(\rho+a)^2+s^2}{2\rho(\rho+a)}=1,\ s^2=\rho^2-a^2\big);
\]
\[
v=\tfrac12\sum_l|q_l|^2w_l,\quad \hat\varepsilon''=\varepsilon_3=\chi\frac{1+i\slashed v}{1-i\slashed v}\ \ [\text{BASC }12;\ \text{biva L2.2(g)}]\ \Rightarrow\ \hat D_c=\tfrac12(1+\chi\varepsilon_3)=(1-i\slashed v)^{-1} .
\]
(2.3) \(Z:=\hat D^{-1}\hat Q^\dagger=\oplus_l\bar q_l(1-i\slashed w_l)\), \(\kappa_v:=(1+2v^2)^{-1}\); \(\varepsilon\hat D^{-1}=\hat D^{-1}\chi\) [at (3.2)], \(\hat D^{-1}\chi=\chi(\hat D^{-1})^*\), \(\hat Q\hat D^{-1}\hat Q^\dagger=\sum_l|q_l|^2(1-i\slashed w_l)=1-2i\slashed v\):
\[
1+\hat Q\varepsilon\hat D^{-1}\hat Q^\dagger\chi'(\hat D_c-1)=1+(1-2i\slashed v)\,i\slashed v(1-i\slashed v)^{-1}=(1+2v^2)(1-i\slashed v)^{-1},\qquad (\hat D_c-1)(1-i\slashed v)=i\slashed v,
\]
\[
\hat b:=\hat X_K^{-1}=\hat D^{-1}-\kappa_v\hat D^{-1}\hat Q^\dagger\chi'\,i\slashed v\,\chi'\hat Q(\hat D^{-1})^*=\hat D^{-1}+\kappa_v\,Z\,i\slashed v\,Z^\dagger\qquad(\text{Woodbury}).
\]
(2.4)
\[
\hat b=1+iH_b,\quad H_b=-\oplus_l\slashed w_l+\kappa_vZ\slashed vZ^\dagger=H_b^*,\quad \hat b_{ll'}=\delta_{ll'}(1-i\slashed w_l)+\kappa_v\bar q_lq_{l'}(1-i\slashed w_l)\,i\slashed v\,(1+i\slashed w_{l'}).
\]
(2.5) \(\det D(p)=\big(\frac{\rho+a}{2\rho}\big)^2\), \(\det(1-i\slashed v)=(1+v^2)^2\):
\[
\det\hat X_K=\prod_l\Big(\frac{\rho_l+a_l}{2\rho_l}\Big)^2\frac{(1+2v^2)^4}{(1+v^2)^2}.
\]
(2.6) Every \(U\): \(V=\varepsilon_W\varepsilon\) unitary, \(X_K=\frac12(1+V)\) normal, \(X_K+X_K^*=2X_K^*X_K\); \(X_K\) invertible \(\Rightarrow X_K^{-1}+X_K^{-*}=X_K^{-1}(X_K+X_K^*)X_K^{-*}=2\):
\[
X_K^{-1}=1+iH,\ H=H^*,\qquad \|X_K^{-1}\|^2=1+\|H\|^2,\qquad \delta=\frac{\|H\|}{(1+\|H\|^2)^{1/2}} .
\]
Free (float, `w28_check_sym.py`): \(\sup_k\|H_b(k)\|=1.9036143\) at \(k_*=(0.33554,0.33554,0.33554,\pi)\), \(\sup_k\|\hat b\|=2.150290\), \(\delta=0.8852826\) (= [at (5.2)]).
(2.7) Kernel of \(\hat b\) (torus \(N=3N_c\), antiperiodic; \(\mathbb Z^4\): \(N^{-4}\sum_k\to81^{-1}(2\pi)^{-4}\int d^4k\)):
\[
b_x(z)=K(x,x+z),\qquad K(x,y)=N^{-4}\sum_k\sum_{l,l'}e^{ip_l\cdot x}\hat b_{ll'}(k)e^{-ip_{l'}\cdot y},
\]
dependence on \(x\) through \(o(x)\). \(\hat X_K\) real-analytic on \(\mathbb R^4\) (\(\rho_l>0\); \(\varepsilon_3\): [BASC T2(b)]), \(\min_k\sigma_{\min}(\hat X_K)=0.46505\) [at (5.2)] (float) \(\Rightarrow\hat b\) real-analytic, \(\llbracket b\rrbracket<\infty\). \(x_K:=\frac12(\delta_0+ws)\), \(w:=B^\dagger\mathfrak EB+\chi(\delta_0-B^\dagger B)\): \(\mathcal C_1(s)=S(1)\) [biva L2.6, \(e=0\)], \(\mathcal C_1(w)=\varepsilon_W(1)\) ((3.3), \(U=1\)), \(\mathcal C_1\) injective, multiplicative [biva L2.2(g)]:
\[
\mathcal C_1(x_K)=X_K(1),\quad \mathcal C_1(b)=X_K(1)^{-1},\quad x_Kb=bx_K=\delta_0 .
\]

## 3. Covariantization errors

(3.1) \(\mathcal C_U(\delta_0)=M_{1_4}\Theta_0=1\).
(3.2) [biva L2.6, 144–155], \(\varepsilon=S\):
\[
\|\varepsilon-\mathcal C_U(s)\|\le\Phi_\varepsilon(e):=\Sigma_s\frac ea .
\]
(3.3) New step. \(\Delta=\varepsilon''-\mathrm{art}_3(\Phi'_3U)\) [biva 23]; \(Q'=J^\dagger\mathcal C(B)\), \(Q'^\dagger Q'=\mathcal C(B^\dagger)\mathcal C(B)\) [biva 164]; \(\mathcal C(\mathfrak E)=J\,\mathrm{art}_3J^\dagger\) [biva L2.2(f)] \(\Rightarrow JJ^\dagger\mathcal C(\mathfrak E)JJ^\dagger=\mathcal C(\mathfrak E)\), \(JJ^\dagger\mathcal C(B)=\mathcal C(B)\) \(\Rightarrow Q'^\dagger\mathrm{art}_3Q'=\mathcal C(B^\dagger)\mathcal C(\mathfrak E)\mathcal C(B)\); \(\mathcal C(\chi k)=\chi\mathcal C(k)\) [biva L2.2(b)]:
\[
\varepsilon_W-\mathcal C_U(w)=T_1+T_2+T_3+T_4-\chi T_5,
\]
\[
T_1=Q^\dagger\varepsilon''Q-Q'^\dagger\varepsilon''Q'=Q^\dagger\big[(1-A^{1/2})\varepsilon''+A^{1/2}\varepsilon''(1-A^{1/2})\big]Q,\qquad T_2=Q'^\dagger\Delta Q',
\]
\[
T_3=\big[\mathcal C(B^\dagger)\mathcal C(\mathfrak E)-\mathcal C(B^\dagger\mathfrak E)\big]\mathcal C(B),\quad T_4=\mathcal C(B^\dagger\mathfrak E)\mathcal C(B)-\mathcal C(B^\dagger\mathfrak EB),\quad T_5=(P-Q'^\dagger Q')+\big(\mathcal C(B^\dagger)\mathcal C(B)-\mathcal C(B^\dagger B)\big).
\]
\(\|T_1\|\le2(1-\gamma^{1/2})\); \(\|T_2\|\le\|Q'\|^2\|\Delta\|\le F(e)\) [biva Theorem 1, 178]; \(\|\mathcal C(B)\|=\|JQ'\|\le1\), L2.4: \(\|T_3\|\le\Pi(B^\dagger,\mathfrak E)e\), \(\|T_4\|\le\Pi(B^\dagger\mathfrak E,B)e\); \(\|T_5\|\le(1-\gamma)+\Pi_{pp}e\) [biva 178, 186]:
\[
\|\varepsilon_W-\mathcal C_U(w)\|\le\Phi_W(e):=2(1-\gamma^{1/2})+F(e)+(1-\gamma)+\Pi_{pp}e+\big(\Pi(B^\dagger,\mathfrak E)+\Pi(B^\dagger\mathfrak E,B)\big)e .\tag{3.4}
\]
(3.5) \((B^\dagger)_x(z)=\frac19\delta_{z,-o(x)}\), \((B^\dagger\mathfrak E)_x(z)=\frac19\mathbb 1[z+o(x)\in3\mathbb Z^4]E(\frac{z+o(x)}3)\) [biva L2.2(d),(f)]; \(W_{kl}\) of L2.4, \(x=c+o\):
\[
W_{B^\dagger,\mathfrak E}(x,c+3Z)=\tfrac19\|E(Z)\|X(-o,3Z),\qquad W_{B^\dagger\mathfrak E,B}(x,c+3Z+o')=\tfrac1{81}\|E(Z)\|X(3Z-o,o') .
\]
\(\max_o\sigma_2(o)=6\), \(\sum_o\sigma_2(o)=216\), \(\sum_o|o_\mu|=54\), \(\sum_{t\in\{-1,0,1\}}|3Z_\mu-t|\le9|Z_\mu|+2\), \(|3Z-o|_1\le3|Z|_1+4\); \(m_0=\sum\|E\|\), \(S_1=\sum\|E(Z)\||Z|_1\):
\[
R_1\le\tfrac19(3m_0+\tfrac92S_1),\quad C_1\le12m_0+27S_1,\quad R_2\le\tfrac{16}3m_0+3S_1,\quad C_2\le7m_0+\tfrac92S_1 ;
\]
[BASC T2(e)] \(m_0\le7.553504\), \(S_1\le16.879503\) (bounds on \(n(\hat c)\ge\|E\|\), [BASC T2(a)]):
\[
\Pi(B^\dagger,\mathfrak E)\le\sqrt{R_1C_1}\le77.3764,\qquad \Pi(B^\dagger\mathfrak E,B)\le\sqrt{R_2C_2}\le108.2310 .
\]
(3.6) \(x_K=\frac12(\delta_0+ws)\), \(\|\mathcal C(w)\|\le1+\Phi_W\):
\[
X_K-\mathcal C_U(x_K)=\tfrac12\big[(\varepsilon_W-\mathcal C(w))\varepsilon+\mathcal C(w)(\varepsilon-\mathcal C(s))+\mathcal C(w)\mathcal C(s)-\mathcal C(ws)\big],\qquad \|X_K-\mathcal C_U(x_K)\|\le\Phi_X(e):=\tfrac12\big[\Phi_W+(1+\Phi_W)\Phi_\varepsilon+\Pi(w,s)e\big].
\]

## 4. Proof of Theorem 1; thresholds

(4.1) (2.7), (3.1):
\[
Y:=1-X_K\mathcal C_U(b)=\big[\mathcal C(x_Kb)-\mathcal C(x_K)\mathcal C(b)\big]-\big(X_K-\mathcal C(x_K)\big)\mathcal C(b).
\]
(4.2) L2.4, (3.6):
\[
\|Y\|\le y(e):=\Pi(x_K,b)\,e+\Phi_X(e)\,B(e),\qquad B(e)\ge\|\mathcal C_U(b)\| .
\]
(4.3) \(B(e)=\min(B_1,B_2,B_3)\); \(\mathcal C(b)^*=\mathcal C(b^\dagger)\) [biva L2.2(a)], \(c:=b^\dagger b\), \(\mathcal C(b^\dagger)\mathcal C(b)=\mathcal C(c)+E_1\), \(\mathcal C(c)^2=\mathcal C(c^2)+E_2\), \(\|E_1\|\le\Pi(b^\dagger,b)e\), \(\|E_2\|\le\Pi(c,c)e\):
\[
B_1=\llbracket b\rrbracket,\quad B_2^2=\llbracket c\rrbracket+\Pi(b^\dagger,b)e,\quad B_3^4=\llbracket c^2\rrbracket+\Pi(c,c)e+2\llbracket c\rrbracket\Pi(b^\dagger,b)e+\Pi(b^\dagger,b)^2e^2\quad(\|\mathcal C(b)\|^4=\|(\mathcal C(b^\dagger)\mathcal C(b))^2\|).
\]
(4.4) \(y\le\frac12\Rightarrow X_K\cdot\mathcal C(b)(1-Y)^{-1}=1\); \(X_K\) normal (2.6) \(\Rightarrow\ker X_K=\ker X_K^*=(\mathrm{ran}\,X_K)^\perp=0\Rightarrow X_K^{-1}=\mathcal C(b)(1-Y)^{-1}\), \(\|X_K^{-1}\|\le B/(1-y)\).
(4.5) [at (5.1)]: \(1-\delta^2=\sigma_{\min}(X_K)^2=\|X_K^{-1}\|^{-2}\ge(1-y)^2/B^2\). ∎
Donor: (4.1)–(4.4) = `righted` [Op:34–45] with \(A=X_K\), \(B=\mathcal C_U(b)\), \(A(1)B(1)=1\) (2.7); `curve` [Op:39–40] (\(\|Y\|\le\frac12\) on a neighbourhood, existential) replaced by (4.2); `driveway`, `series` [Op:41–44] = Neumann series. `seller` [Hb:45–59]: \(A=\mathrm{halves}\leftrightarrow X_K\) [at 136, (5.1)], \(B=\mathrm{dip}\,u+\mathrm{dip}\,\neg u\leftrightarrow\mathcal C_U(b)\), \(\mathrm{halves}(1)B(1)=1\) [Hb:57–59] \(\leftrightarrow\) (2.7).

`w28_assemble.py` (\(F\), \(\gamma\), \(c''\), \(\Sigma_s\) from W24 `w24_assemble.py`; \(\Pi(B^\dagger,\mathfrak E)+\Pi(B^\dagger\mathfrak E,B)\le185.6073\) certified (3.5); free kernel constants §6). Upper bounds rounded up, thresholds rounded down:

| constants | \(B\) | \(\lim_{e\to0}y(e)/e\) | \(e_K\) | \(\eta_K\) | \(1/\eta_K\) | \(B(e_K)\) | \(\|X_K^{-1}\|\le\) at \(e_K\) | \(\delta\le\) at \(e_K\) | \(\delta\le\) at \(e=0\) |
|---|---|---|---|---|---|---|---|---|---|
| used | \(B_1\) | 108380 | \(4.5951\times10^{-6}\) | \(2.2975\times10^{-6}\) | 435240 | 15.119 | 30.238 | 0.99946 | 0.99782 |
| used | \(B_2\) | 34066 | \(1.4468\times10^{-5}\) | \(7.2341\times10^{-6}\) | 138234 | 4.5059 | 9.0117 | 0.99383 | 0.97493 |
| used | \(B_3\) | 25679 | \(1.8956\times10^{-5}\) | \(9.4784\times10^{-6}\) | 105503 | 3.3374 | 6.6748 | 0.98872 | 0.95282 |
| raw \(N=36\) | \(B_3\) | 25044 | \(1.9434\times10^{-5}\) | \(9.7173\times10^{-6}\) | 102909 | 3.2740 | 6.5479 | 0.98827 | 0.95097 |

At \(e_K\) (\(B_3\), used): \(\Phi_W/e=13532.3\) (\(F/e=13336.1\)), \(\Phi_\varepsilon/e=44.931\), \(\Phi_X=0.13485\), \(e\,\Pi(x_K,b)=0.04999\), \(\Phi_XB=0.45001\). Linear coefficient \(25679=\Pi(x_K,b)+\frac12\big(\Phi_W'(0)+\Sigma_s+\Pi(w,s)\big)B_3(0)=2636.8+\frac12(13305.9+44.9+637.3)\times3.2945\); \(F'(0)=13109.6\) (98.5% of \(\Phi_W'(0)\)), \(\frac12F'(0)B_3(0)=21595\) (84.1% of 25679).

## 5. Proof of Theorem 2

(5.1) \(f(x)=\min(d_c(X(x),Y_0),n)\) (\(X(x)\): block of \(x\); \(n\ge\) diameter), \(\rho=e^{\kappa f}\), \(A^\rho=\rho A\rho^{-1}\), \((A^\rho)(x,y)=e^{\kappa(f(x)-f(y))}A(x,y)\). \(|f(x)-f(x\pm\hat\mu)|\le1\); \(f\) constant on blocks \(\Rightarrow P^\rho=P\), \(\chi^\rho=\chi\), \((Q^\dagger KQ)^\rho=Q^\dagger\rho_cK\rho_c^{-1}Q\), \(\rho_c=e^{\kappa f}\) on the coarse lattice.
(5.2) [biva Lemma 6 (i)–(ii), 301–311]: \(\beta_\kappa=4(e^\kappa-1)<a\),
\[
\|S^\rho-S\|\le\sigma(\kappa)=\frac{2\beta_\kappa}\pi\frac{\arccos(-\beta_\kappa/a)}{\sqrt{a^2-\beta_\kappa^2}},\qquad \|D^\rho-D\|\le\delta_\kappa:=\tfrac12\sigma(\kappa).
\]
(5.3) \(\lambda:=c''(e)=\frac1{14}\big(\frac12(1-\kappa_{ca}e)^2-1+\frac1{\sqrt2}\big)\), \(\kappa_{ca}=\sqrt{14}+\frac{\sqrt{222}}9\) [ca 123–125]; \(\mathrm{Re}(D+P)\ge\lambda\), \(\mathrm{Re}(D^\rho+P)\ge\lambda-\delta_\kappa\), \(\|G^\rho\|\le(\lambda-\delta_\kappa)^{-1}\); \(\|GQ^\dagger\|\le\lambda^{-1/2}\) [biva (3.2)], \(G^*=\chi G\chi\Rightarrow\|QG\|=\|GQ^\dagger\|\); \(\Delta_D=D^\rho-D\), \(G^\rho=G-G\Delta_DG^\rho\):
\[
\|QG^\rho\|\le\lambda^{-1/2}\Big(1+\frac{\delta_\kappa}{\lambda-\delta_\kappa}\Big)=\frac{\lambda^{1/2}}{\lambda-\delta_\kappa},\qquad \|Q(G^\rho-G)Q^\dagger\|=\|QG^\rho\Delta_DGQ^\dagger\|\le\frac{\delta_\kappa}{\lambda-\delta_\kappa},
\]
\[
\varepsilon_W^\rho-\varepsilon_W=-4Q^\dagger\chi'Q(G^\rho-G)Q^\dagger Q,\qquad \|\varepsilon_W^\rho-\varepsilon_W\|\le\Delta_W(\kappa):=\frac{4\delta_\kappa}{\lambda-\delta_\kappa}.
\]
(5.4) \(X_K^\rho-X_K=\frac12\big[(\varepsilon_W^\rho-\varepsilon_W)S^\rho+\varepsilon_W(S^\rho-S)\big]\):
\[
\|X_K^\rho-X_K\|\le\Delta_X(\kappa):=\tfrac12\big[(1+\sigma(\kappa))\Delta_W(\kappa)+\sigma(\kappa)\big].
\]
(5.5) \(\|X_K^{-1}\|\Delta_X<1\Rightarrow\|(X_K^\rho)^{-1}\|=\|(X_K^{-1})^\rho\|\le A_\kappa\); \(y\in\Lambda_{Y_0}\Rightarrow f(y)=0\), \(f(x)=d_c(X,Y_0)\): \(\|X_K^{-1}(x,y)\|\le A_\kappa e^{-\kappa d_c(X,Y_0)}\).
(5.6) \(\|P_f^\rho\|\le1+\frac\sigma2\), \(\|W^\rho\|\le1+\frac{\Delta_W}2\), \(\|X_K^\rho\|\le1+\Delta_X\); \(\mathrm{pine}^\rho=P_f^\rho(X_K^\rho)^{-1}W^\rho\), \(\mathrm{lake}^\rho=X_K^\rho P_f^\rho\). ∎
Donor: `Save` of the inverse [Op:45], [Hb:45] \(\leftrightarrow\) (5.5)–(5.6).

`w28_assemble.py`, \(B=B_3\), used constants; \(\kappa\) from \(\|X_K^{-1}\|_{\rm bound}\Delta_X(\kappa)=\frac12\) (so \(A_\kappa=2\|X_K^{-1}\|_{\rm bound}\)); \(\kappa\) rounded down, \(A\) up:

| \(e/e_K\) | \(e\) | \(c''(e)\) | \(\|X_K^{-1}\|\le\) | \(\kappa\) | \(\sigma(\kappa)\) | \(\Delta_W\) | \(\Delta_X\) | \(A_\kappa\) | pine prefactor |
|---|---|---|---|---|---|---|---|---|---|
| 1 | \(1.8956\times10^{-5}\) | 0.014786 | 6.6748 | \(2.645\times10^{-4}\) | \(1.0593\times10^{-3}\) | 0.14861 | 0.074910 | 13.350 | 14.349 |
| 0.5 | \(9.4784\times10^{-6}\) | 0.014789 | 4.4020 | \(3.936\times10^{-4}\) | \(1.5769\times10^{-3}\) | 0.22524 | 0.11359 | 8.8040 | 9.8032 |
| 0.1 | \(1.8956\times10^{-6}\) | 0.014792 | 3.4682 | \(4.924\times10^{-4}\) | \(1.9730\times10^{-3}\) | 0.28581 | 0.14418 | 6.9363 | 7.9353 |
| 0.01 | \(1.8956\times10^{-7}\) | 0.014793 | 3.3111 | \(5.141\times10^{-4}\) | \(2.0600\times10^{-3}\) | 0.29935 | 0.15102 | 6.6221 | 7.6211 |

\(\Delta_W\approx4\delta_\kappa/c''\approx270\kappa\): rate limited by \(c''(e)\approx0.0148\) (O4).

## 6. Constants

| constant | value used | status | source |
|---|---|---|---|
| \(\Pi_{pp}\) | \(16/3\) | exact | [biva 260] |
| \(\gamma(e)\), \(c''(e)\), \(\kappa_{ca}\), \(g\), \(\sigma(\kappa)\) | formulas | exact | [ca 92, 123–125], [biva 14, 303] |
| \(\Pi(B^\dagger,\mathfrak E)\) | \(\le77.3764\) (float 71.078) | certified from [BASC T2(e)] | (3.5) |
| \(\Pi(B^\dagger\mathfrak E,B)\) | \(\le108.2310\) (float 92.966) | certified from [BASC T2(e)] | (3.5) |
| \(\Sigma_s\) | 44.9179 | float (\(\times1.01\)) | [biva 268] |
| \(F(e)\) (\(F(e)/e\to13109.6\)) | `w24_assemble.F` | float (\(\times1.01\)) | [biva 29–46, 264–275] |
| \(\llbracket b\rrbracket\) | 15.1190 (raw \(N=36\): 14.3621) | float | (2.7), §6 table |
| \(\llbracket c\rrbracket\), \(\llbracket c^2\rrbracket\) | 20.1934, 117.800 (raw 19.0199, 109.279) | float | (4.3) |
| \(\Pi(x_K,b)\) | 2636.80 (raw 2480.59) | float | (4.2) |
| \(\Pi(w,s)\) | 637.344 (raw 606.252) | float | (3.6) |
| \(\Pi(b^\dagger,b)\), \(\Pi(c,c)\) | 7532.81, 24710.93 (raw 6992.86, 21540.02) | float | (4.3) |
| \(\llbracket b\rrbracket_\eta\) (\(e^{\eta|z|_1}\)-weighted), \(\eta=0.05,0.1\) | 24.998, 49.987 (raw 23.531, 44.960) | float | §6 table |
| \(\sup_k\|\hat b(k)\|\), \(\min_k\sigma_{\min}(\hat X_K)\) | 2.150290, 0.46505 | float | (2.6), [at (5.2)] |

Free kernel constants: torus \(N=3N_c\), all-antiperiodic, float64 (`w28_kernels2.py`); torus values \(\le\mathbb Z^4\) values (L2.1; periodization, monotone weights); used = geometric-tail extrapolation from \(N_c=8,10,12\) \(\times1.05\).

| \(N\) | \(\llbracket b\rrbracket\) | \(\llbracket c\rrbracket\) | \(\llbracket c^2\rrbracket\) | \(\llbracket x_K\rrbracket\) | \(\llbracket w\rrbracket\) | \(\llbracket s\rrbracket\) | \(\Pi(x_K,b)\) | \(\Pi(w,s)\) | \(\Pi(b^\dagger,b)\) | \(\Pi(c,c)\) | \(\llbracket b\rrbracket_{0.05}\) | \(\llbracket b\rrbracket_{0.1}\) | \(\llbracket b\rrbracket_{0.15}\) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12 | 11.5148 | 12.8918 | 56.487 | 6.6907 | 6.8535 | 7.24560 | 1145.46 | 403.356 | 2387.44 | 4238.4 | 16.146 | 23.652 | 36.20 |
| 18 | 13.4289 | 16.6173 | 86.377 | 7.0871 | 7.7964 | 7.32841 | 1930.36 | 552.539 | 4749.38 | 11186.8 | 20.398 | 33.409 | 59.39 |
| 24 | 14.0744 | 18.1029 | 99.951 | 7.1706 | 8.0018 | 7.33707 | 2290.21 | 593.655 | 6116.53 | 16539.3 | 22.326 | 39.433 | 79.22 |
| 30 | 14.2895 | 18.7426 | 106.221 | 7.1877 | 8.0450 | 7.33800 | 2428.93 | 603.846 | 6736.29 | 19799.3 | 23.167 | 42.956 | 95.20 |
| 36 | 14.3620 | 19.0198 | 109.278 | 7.1913 | 8.0539 | 7.33810 | 2480.58 | 606.251 | 6992.86 | 21540.0 | 23.530 | 44.960 | 107.58 |
| last ratio | 0.337 | 0.433 | 0.488 | 0.209 | 0.204 | 0.110 | 0.372 | 0.236 | 0.414 | 0.534 | 0.432 | 0.569 | 0.775 |

\(\llbracket b\rrbracket_{0.15}\): not converged (ratio 0.78); \(\eta\ge0.2\): ratio \(>1\) at \(N\le36\) (\(\llbracket b\rrbracket_{0.2}=350.6\), \(\llbracket b\rrbracket_{0.3}=10843\) at \(N=36\)). Max entry \(\max_o\max_{|z|_1=n}\|b_o(z)\|\): log-slope \(-0.299\) on \(n\in[12,36]\) (\(N=36\)).

## 7. Checks

(7.1) `w28_check_sym.py` vs dense \(324\times324\) symbols (`along_transfer/w27_free.py`, `blocks`); 14 \(k\): \(k_*\), \((0.1,0.2,0.3,0.4)\), \((\pi,0,0,0)\), \(\pi\mathbb 1\), \((0,0,0,0.05)\), \((0.3,0.2,0.1,0.05)\), \((\frac\pi2,\frac\pi2,0,0)\), \((10^{-3},0,0,0)\), 6 random (seed 28); max over \(k\) (float64):

| identity | max |
|---|---|
| (2.2) \(\|\hat D_c-(1-i\slashed v)^{-1}\|\) | \(2.5\times10^{-14}\) |
| (2.1) \(\|\hat X_K-[\hat D+\hat Q^\dagger\chi'(\hat D_c-1)\hat Q\hat\varepsilon]\|\) | \(3.4\times10^{-16}\) |
| (2.4) \(\|\hat X_K^{-1}-(1+iH_b)\|\) | \(3.4\times10^{-13}\) |
| (2.4) \(\|H_b-H_b^*\|\) | \(1.4\times10^{-14}\) |
| (2.5) \(\big|\log|\det\hat X_K|-\log\big(\prod_l(\frac{\rho_l+a_l}{2\rho_l})^2\frac{(1+2v^2)^4}{(1+v^2)^2}\big)\big|\) | \(1.5\times10^{-10}\) |
| (2.6) \(\|\hat X_K\hat X_K^*-\hat X_K^*\hat X_K\|\) | \(3.0\times10^{-15}\) |
| (2.6) \(|\delta_{\rm W27}-\|H_b\|(1+\|H_b\|^2)^{-1/2}|\) | \(1.7\times10^{-15}\) |
| (2.6) \(|\sigma_{\min}(\hat X_K)^{-1}-(1+\|H_b\|^2)^{1/2}|\) | \(3.1\times10^{-15}\) |

(7.2) `w28_check_kernels.py`: \((d,\alpha,\beta)\) forms of `w28_kernels2.py` for \(x_K,w,s,b,b^\dagger,c,c^2\) vs dense symbols at 6 \(k\): max relative error \(3.6\times10^{-12}\). `w28_kernels.py` (81 offsets) vs `w28_kernels2.py` (5 representative offsets) at \(N=12\): row sums and \(\max_oM_\sigma\) of \(b,b^\dagger,x_K,x_K^\dagger,w,s\): relative \(\le8.3\times10^{-14}\); \(\Pi(x_K,b)\), \(\Pi(w,s)\): relative \(\le3.4\times10^{-9}\).

(7.3) `w28_epi.py` (\(N=32\), W24 `w24_ekernel`): \(m_0=7.552615\le7.553504\), \(S_1=16.858771\le16.879503\) ([BASC T2(e)]); \(\Pi(B^\dagger,\mathfrak E)=71.078\) (\(R_1=9.925\) at \(o=(1,1,1,1)\), \(C_1=509.03\)) \(\le77.3764\); \(\Pi(B^\dagger\mathfrak E,B)=92.966\le108.2310\). \(w_{c+o}(3Z+o'-o)=\chi\delta_{Z0}\delta_{oo'}+\frac1{81}(E(Z)-\chi\delta_{Z0})\) \(\Rightarrow\) row sum \(R_w=\sum_{Z\ne0}\|E(Z)\|+\frac{80}{81}\|E(0)-\chi\|+\|\frac{80}{81}\chi+\frac1{81}E(0)\|=8.05614\) vs \(\llbracket w\rrbracket=8.05388\) (`w28_kernels2.py`, \(N=36\)).

(7.4) `w28_lattice.py`, \(L=(3,3,3,6)\) (\(V=162\), \(\dim=1944\)), time-antiperiodic; \(\varepsilon=S\), \(\varepsilon_W\), \(X_K\) dense (W24 `w24_lattice.py` 33–161); \(C_R(U):=\mathcal C_U(b\,\mathbb 1_{|z|_\infty\le R})\), \(b\) from torus \(N=3N_c\); \(Y_R:=1-X_KC_R\). Fields \(U(x,\mu)=B_\mu\exp(t f(x,\mu))\), \(f\) Gaussian (seed 20261205+28); `near1`: \(B_\mu=1\); `hol`: \(B_\mu=\exp(i\alpha_\mu\sigma_3)\), \(\alpha_\mu\) uniform on \([0,2\pi)\) (flat, nontrivial holonomy at \(t=0\)); \(t\) tuned to \(\eta\).

| \(R,N_c\) | field | \(\eta\) | \(\sigma_{\min}(X_K)\) | \(\delta\) | \(\|C_R\|\) | \(\|C_R-X_K^{-1}\|\) | \(\|Y_R\|\) | \(\|Y_R(U)-Y_R(U_0)\|/e\) | \(\|[X_K,X_K^*]\|\) |
|---|---|---|---|---|---|---|---|---|---|
| 2, 4 | near1 | 0 | 0.640279 | 0.768142 | 1.33151 | 0.75431 | 0.57733 | — | \(4.7\times10^{-15}\) |
| 2, 4 | near1 | \(10^{-5}\) | 0.640279 | 0.768142 | 1.33151 | 0.75431 | 0.57733 | 0.2228 | \(7.1\times10^{-15}\) |
| 2, 4 | near1 | \(10^{-3}\) | 0.640249 | 0.768168 | 1.33153 | 0.75441 | 0.57738 | 0.2229 | \(6.0\times10^{-15}\) |
| 2, 4 | hol | 0 | 0.636681 | 0.771127 | 1.42431 | 0.75431 | 0.57733 | — | \(4.4\times10^{-15}\) |
| 2, 4 | hol | \(10^{-5}\) | 0.636681 | 0.771127 | 1.42431 | 0.75431 | 0.57733 | 0.2112 | \(5.7\times10^{-15}\) |
| 2, 4 | hol | \(10^{-3}\) | 0.636676 | 0.771132 | 1.42431 | 0.75431 | 0.57733 | 0.2112 | \(6.7\times10^{-15}\) |
| 6, 8 | near1 | 0 | 0.640279 | 0.768142 | 1.62822 | 0.09332 | 0.06658 | — | \(4.7\times10^{-15}\) |
| 6, 8 | near1 | \(10^{-5}\) | 0.640279 | 0.768142 | 1.62822 | 0.09332 | 0.06658 | 0.2111 | \(7.1\times10^{-15}\) |
| 6, 8 | near1 | \(10^{-3}\) | 0.640249 | 0.768168 | 1.62831 | 0.09353 | 0.06671 | 0.2111 | \(6.0\times10^{-15}\) |
| 6, 8 | hol | 0 | 0.636681 | 0.771127 | 1.62822 | 0.09332 | 0.06658 | — | \(4.4\times10^{-15}\) |
| 6, 8 | hol | \(10^{-5}\) | 0.636681 | 0.771127 | 1.62822 | 0.09332 | 0.06658 | 0.2158 | \(5.7\times10^{-15}\) |
| 6, 8 | hol | \(10^{-3}\) | 0.636676 | 0.771132 | 1.62822 | 0.09332 | 0.06658 | 0.2158 | \(6.7\times10^{-15}\) |

\(R=6\): \(\|Y_R\|\le0.0668<\frac12\Rightarrow\|X_K^{-1}\|\le\|C_R\|/(1-\|Y_R\|)\le1.7447\) (observed \(\le1.5707\)); Theorem 1 at \(e\le e_K\): \(\|X_K^{-1}\|\le6.6748\), \(\delta\le0.98872\); observed \(\delta\le0.77114\). (O6): observed \(\|Y_R(U)-Y_R(U_0)\|/e\le0.223\) vs \(y'(0)=25679\).

(7.5) Peak RSS (`/usr/bin/time -l`, `receipt.json`): `lattice_R6_Nc8` 1328 MB, `lattice_probe` 1063 MB, `kernels2_Nc12` 1048 MB, all other runs \(\le\)772 MB; one process at a time; BLAS/OMP thread variables 1 (`w28_lattice.py`: 2).

## 8. Open

- (O1) Certification of \(\llbracket b\rrbracket,\llbracket c\rrbracket,\llbracket c^2\rrbracket,\Pi(x_K,b),\Pi(w,s),\Pi(b^\dagger,b),\Pi(c,c)\): float here (torus \(N\le36\), extrapolation). Reduction: \(b(o,o';Y):=b_{c+o}(3Y+o'-o)=81^{-1}(2\pi)^{-4}\int e^{-ik\cdot Y}S_{o,o'}(k)\,d^4k\), \(S_{o,o'}=\sum_{l,l'}e^{ip_l\cdot(\mathbb 1+o)}\hat b_{ll'}e^{-ip_{l'}\cdot(\mathbb 1+o')}\), \(2\pi\)-periodic, analytic for \(|\mathrm{Im}\,k_\mu|<\eta_b\); certified values need (a) interval enclosure of \(\hat b\) on \(\mathbb R^4+i[-\eta,\eta]^4\) from (2.4) in a form regular at \(k=0\) (\(w_0\), \(Z\) singular at \(p_0=0\), \(\hat b\) bounded), (b) interval FFT with alias bounds as [BASC T2(d),(f)] for the \(81^2\) blocks \((o,o')\). Parseval route of [bus Lemma P, 155–161] per block (\(\|S_{o,o'}(k+i\eta\sigma)\|\le81e^{8\eta/3}M_b(\eta)\), \(M_b(\eta)=\sup_{|\mathrm{Im}k_\mu|\le\eta}\|\hat b\|\), Frobenius \(\le2\|\cdot\|\), 16 orthants): \(\sum_{o',Y}\|b(o,o';Y)\|\le648\,e^{8\eta/3}\coth^2(\eta)\,M_b(\eta)\); \(\min_\eta e^{8\eta/3}\coth^2\eta=17.173\), \(M_b\ge2.150\) \(\Rightarrow\) bound \(\ge2.39\times10^4\) vs float \(\llbracket b\rrbracket=15.12\).
- (O2) \(\min_k\sigma_{\min}(\hat X_K)>0\) (existence of \(b\), (2.7)): float [at (5.2), O4]; interval check on the real torus with (2.4) (rank-4 structure) not done.
- (O3) \(F(e)\), \(\Sigma_s\) float [biva 346]; Theorem 1 thresholds inherit.
- (O4) Decay rate: Theorem 2 gives \(\kappa_K\sim10^{-4}\) (coarse \(\ell^1\)), limited by \(\Delta_W(\kappa)\propto\delta_\kappa/c''\); free \(b\) decays at \(\simeq0.30\) per fine \(\ell^1\) unit (profile, §7). Rate comparable to the free one needs \(e^{\kappa|z|_1}\)-weighted versions of \(\Phi_\varepsilon,\Phi_W\) (all [biva §5] constants weighted, [biva Lemma 6] for \(G\)); not done.
- (O5) Region \(\eta\le\eta_K\) vs Adm \(\frac1{120}\); \(b\ge9\) ([at O3]) not treated; non-gauge \(U\in\mathrm{Adm}\) with \(\eta>\eta_K\): not covered.
- (O6) Bound vs lattice (7.4): observed \(\|Y_R(U)-Y_R(U_0)\|/e\le0.223\) vs \(y'(0)=25679\) (factor \(\sim10^5\); \(F'(0)\) carries 84.1%, (4.2)); only \(L=(3,3,3,6)\), two field families, \(\eta\le10^{-3}\).
