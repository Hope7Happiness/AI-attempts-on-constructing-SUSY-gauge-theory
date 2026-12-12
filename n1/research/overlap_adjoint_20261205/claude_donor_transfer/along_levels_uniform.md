# Route `massive`: one Kato-intertwiner threshold for all block factors (uniformity in \(b\))

Issue #305, route `adjoint_overlap`, C15 row 'coarse-level gaps' (route `massive`, uniformity in the block factor). Human operator: Li Botao. Author: Claude subagent W31 (Anthropic); host re-check of (2.2) (\(\varepsilon(\frac{3\pi}2+2\pi h_b)=\pi+\frac{\varepsilon\pi}2\)), (2.6)–(2.7) (\(\varepsilon\)-uniform majorant), (2.10)–(2.12), (3.7)–(3.12) (\(\sigma_*>0\) by pointwise positivity and compactness of \(K_1\times[-\pi,\pi]^4\)), Lemma K, Lemma Π, (6.2)–(6.5) (barred majorants dominate [aal (3.3)–(3.7), (4.2)–(4.3)] in cases (R), (J)) (by hand); replay of `w31_sanity.py` S1–S2 from [along_levels_uniform/](along_levels_uniform/) (output equal up to `time_s`). Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags, notation

Route `claude_donor_transfer/`: [aal] `along_all_levels.md` (W30), [aui] `along_uniform_inverse.md`, [at] `along_transfer.md`, [bus] `blocked_art_uniform_safe.md`, [BASC] `blocked_art_safe_certified.md`, [biva] `blocked_involution_vs_art.md`; donor tags [El], [Gu] as [aal 7].
Scripts and outputs (folder [along_levels_uniform/](along_levels_uniform/); float checks §7, not used in §2–§6): `w31_sanity.py` (`python3 -B w31_sanity.py ROUTE_DIR [S1 … S6]`, `ROUTE_DIR` = route folder `claude_donor_transfer/`; imports `along_all_levels/w30_sym.py` read-only), `run_guard.sh` (copy of `along_all_levels/run_guard.sh`), `sanity_S1_S2.json`, `sanity_S3_S4.json`, `sanity_S5_S6.json`, `log_s12.txt`, `log_s34.txt`, `log_s56.txt`, `time_s12.txt`, `time_s34.txt`, `time_s56.txt`.

\(b\in\{1\}\cup\{3^k:k\ge1\}\), \(\varepsilon=1/b\); \(K=\{3^{-j}:j\ge1\}\cup\{0\}\), \(K_1=\{1\}\cup K\) (compact; \(\varepsilon=0\leftrightarrow b=\infty\) [bus 226]; \(\varepsilon\in K_1\Rightarrow\varepsilon/3\in K\leftrightarrow\) level \(3b\)). \(S_\eta=\{p\in\mathbb C^4:|\mathrm{Im}\,p_\mu|<\eta\}\), \(\bar S_\eta\) its closure, \(A_\eta=[-\frac{3\pi}2,\frac{3\pi}2]^4+i[-\eta,\eta]^4\), \(\mathrm{sinc}\,z=\sin z/z\). \(\Gamma_0=\chi\), \(\Gamma_\mu=i\chi\gamma_\mu\), \(c=\alpha\Gamma_0+\beta\cdot\Gamma\), \(|c|_2=|(\alpha,\beta)|_2\), \(\|c\|\le n(c)\le\sqrt2|c|_2\) [BASC 56–58]. \(v_b,c_b,D_b,\theta_b,h_b,\beta_b,w\): [aal (2.1)], [bus 56]; \(u_\mu,U,k,s,e(t),h,\omega,g\): [bus 58]; \(\hat X_K,\hat\varepsilon_W,p_l,q_l,\hat Q,H_b,\hat b,\delta_{\rm free}\): [aal (2.1)–(2.4), Lemma F]; \(\llbracket\cdot\rrbracket,R,C\) [biva D2.1], \(X(z_1,z_2)\) [biva L2.3], \(\Pi\) [biva L2.4]; \(\varphi,\rho_L,\gamma(e),g(t)=t\sqrt{4-t^2},\eta_b,e,e'\), (R), (J): [aal §0, (3.4), Thm 2].

## 1. Results

**Theorem U (free symbols and constants, uniform in \(b\)).** There are \(0<\eta_2\le\eta_1\le\frac1{10}\), \(\sigma_*>0\), \(M_c<\infty\) (§2–§3) such that for every \(\varepsilon\in K_1\):
(a) \(c^{(\varepsilon)}\) (\(=c_b\) on \(\mathbb R^4\), \(b=1/\varepsilon\); \(=c_\infty\) at \(\varepsilon=0\)) extends to a \(2\pi\)-periodic function holomorphic on \(S_{\eta_1}\); \((\varepsilon,p)\mapsto c^{(\varepsilon)}(p)\) continuous on \(K_1\times\bar S_{\eta_1}\); \((c^{(\varepsilon)})^2=1\); \(|c^{(\varepsilon)}|_2\le M_c\); \(c^{(\varepsilon)}(0)=-\chi\).
(b) \(\hat X_K^{(\varepsilon)}\) of (3.2): holomorphic on \(S_{\eta_1}\), \(=\hat X_K\) of [aal (2.2)–(2.3), (2.6)] on \(\mathbb R^4\), continuous on \(\mathbb R^4\) (\(k\in2\pi\mathbb Z^4\) included), \(\hat X_K^{(\varepsilon)}(0)=1\oplus\bigoplus_{l\ne0}D_b(\frac{2\pi l}3)\).
(c) \(\min_{k\in\mathbb R^4}\sigma_{\min}(\hat X_K^{(\varepsilon)}(k))\ge\sigma_*\); \(\sup_k\|H_b(k)\|\le(\sigma_*^{-2}-1)^{1/2}\); \(\delta_{\rm free}(b)\le(1-\sigma_*^2)^{1/2}<1\); \(\lim_{k\to0}\|H_b(k)\|=\|H_b(0)\|=\max_{l\ne0}|v_b(\frac{2\pi l}3)|\).
(d) \(\hat b^{(\varepsilon)}=(\hat X_K^{(\varepsilon)})^{-1}\) holomorphic on \(S_{\eta_2}\), \(\|\hat b^{(\varepsilon)}\|\le2\sigma_*^{-1}\) on \(\bar S_{\eta_2}\).
(e) \(\sup_{b\in\{1\}\cup\{3^k\}\cup\{\infty\}}\) of \(\llbracket b_b\rrbracket,\Pi(x_K,b_b),\Pi(w_b,s_b),\llbracket c\rrbracket,\llbracket c^2\rrbracket,\Pi(b_b^\dagger,b_b),\Pi(c,c)\): finite (4.2)–(4.4); \(\sup_{L\in\{3^k\}\cup\{\infty\}}\) of \(m_0,m_1,M_2,K_1,S_1\) of \(E_L\): finite ((5.1) certified, (5.2) without T7); \(\Sigma_s<\infty\) (5.3).

**Theorem T (one threshold, all block factors).** Barred constants (6.1) (finite by U(e)), \(\bar\rho,\bar y\) (6.2), \(e_0=g(\frac1{120})\):
\[
e_T:=\max\{e\in[0,e_0]:\ \bar\rho(9e)\le\tfrac12,\ \bar y(e)\le\tfrac12\}>0,\qquad \eta_T:=g^{-1}(e_T)\in(0,\tfrac1{120}]\ \ (g:[0,\sqrt2]\to[0,2]\ \text{increasing}),\qquad \delta_*:=\Big(1-\frac1{4\bar B^2}\Big)^{1/2}<1
\]
(\(e_T\) is not the `buysafe` \(e_*\) of [bus 180]). For every \(b\in\{1\}\cup\{3^k:k\ge1\}\), every \(\Lambda\) of [aal §0] or \(\mathbb Z^4\), every \(V\) with \(\eta_b\le\eta_T\) (\(\Leftrightarrow e\le e_T,\ \eta_b\le\sqrt2\)), coarse case (R) (\(e'\le9e\), no hypothesis) and (J) (\(\eta'\le\eta_b\)): hypotheses (i)–(iii) of [aal Thm 1, 25–33] hold, \(y_b(e,e')\le\bar y(e)\le\frac12\);
\[
X_K\ \text{invertible},\qquad \|X_K^{-1}\|\le2\bar B,\qquad \delta_b\le\delta_*<1,
\]
and [aal Cor. 3, 47–52] (`Along`) holds at every \(b\) with the one threshold \(\eta_T\). Donor: `massive` [El:44] with `JointB` [Gu:24–27] at one threshold for all \(M\).

Status: exact; \(e_T,\eta_T,\sigma_*,\eta_1,\eta_2\) exist (compactness), not evaluated (O1). No float input; no T7 ((5.2) in place of [bus 170–178]).

## 2. Fine symbols on a strip, uniform in \(\varepsilon\)

(2.1) **Lemma G′.** [bus Lemma G, 89–111] holds with \(|\tau_\mu|\le\tau_\infty<2\pi\) and \(u_*:=\frac12\mathrm{sinc}^2\frac{\tau_\infty}2\). \(\tau_\infty\) enters [bus 89–111] only through \(U_r\ge u_*|\tau|^2\) [bus 95]:
\[
1-\cos\tau_\mu=2\sin^2\tfrac{\tau_\mu}2=\tfrac12\tau_\mu^2\,\mathrm{sinc}^2\tfrac{\tau_\mu}2\ge\tfrac12\mathrm{sinc}^2\tfrac{\tau_\infty}2\,\tau_\mu^2\qquad(|\tfrac{\tau_\mu}2|\le\tfrac{\tau_\infty}2<\pi,\ \mathrm{sinc}\ \text{decreasing on }[0,\pi]).
\]
\(\mathrm{Re}\,h\ge h_-\) uses only \(U_r\le8\) [bus 101, 104] (no condition on \(\tau\)). ∎
(2.2) \(\eta_0:=\frac1{10}\); \(\varepsilon\in K\setminus0\), \(p\in A_{\eta_0}\), \(n\in\{-h_b..h_b\}^4\), \(q=p+2\pi n\), \(t_n=\varepsilon q\):
\[
|\mathrm{Re}\,t_{n\mu}|\le\varepsilon(\tfrac{3\pi}2+2\pi h_b)=\pi+\tfrac{\varepsilon\pi}2\le\tfrac{7\pi}6=:\tau_\infty,\qquad |\mathrm{Im}\,t_{n\mu}|\le\varepsilon\eta_0\le\tfrac{\eta_0}3=:\delta,\qquad n_\mu\ne0:\ |\mathrm{Re}\,q_\mu|\ge2\pi|n_\mu|-\tfrac{3\pi}2\ge\tfrac\pi2|n_\mu| ;
\]
\(n\ne0\): \(|\tau|=\varepsilon|\mathrm{Re}\,q|\ge\frac{\varepsilon\pi}2\), \(\lambda=\varepsilon\eta_0/|\tau|\le\frac{2\eta_0}\pi=\frac1{5\pi}\).
(2.3) \(\sin\frac{7\pi}{12}=\frac{\sqrt6+\sqrt2}4\Rightarrow u_*=\frac{36+18\sqrt3}{49\pi^2}\ge\frac18\); \(\cosh x-1\le\frac{x^2}2\cosh x\), \(\sinh x\le x\cosh x\), \(\delta=\frac1{30}\):
\[
6c\cosh\delta+6s_h^2\le\tfrac1{99},\qquad \frac{2\lambda^2\cosh\delta}{u_*}\le\frac{16\cosh\delta}{25\pi^2}\le\tfrac{13}{200}\ \Rightarrow\ \gamma\ge\tfrac{23}{25},\quad h_-\ge1-\tfrac8{99}\ge\tfrac{91}{100},\quad \kappa\le2+\frac{32\cosh^2\delta}{25\pi^2}\le\tfrac{213}{100};
\]
\[
C_g:=\frac{2\sqrt\kappa}{\pi\gamma\sqrt{u_*}},\qquad C_\beta:=\frac{4\cosh(\eta_0/2)}{\pi\,\mathrm{sinc}(7\pi/12)} .
\]
(2.4) \(b=1\): \(t=p\in\bar S_{\eta_0}\), \(\delta=\eta_0\): \(6c\cosh\delta+6s_h^2\le\frac1{11}\Rightarrow\mathrm{Re}\,h\ge\frac3{11}\) (2.1); \(c_1=\chi(a+i\slashed s)/\rho\) [aui (2.2)], \(a=k\), \(a^2+s\cdot s=h\), \(\rho=\sqrt h\) \(\Rightarrow\) \(c_1\) holomorphic, \(2\pi\)-periodic on \(S_{\eta_0}\), continuous and bounded on \(\bar S_{\eta_0}\).
(2.5) \(\beta_b(t_{n\mu})=\frac{\sin(q_\mu/2)}{b\sin(\varepsilon q_\mu/2)}\) [bus 56], \(|\sin(x+iy)|^2=\sin^2x+\sinh^2y\), \(b|\sin\frac{\varepsilon\mathrm{Re}\,q_\mu}2|=\frac{|\mathrm{Re}\,q_\mu|}2\mathrm{sinc}\frac{\varepsilon\mathrm{Re}\,q_\mu}2\), \(|\frac{\varepsilon\mathrm{Re}\,q_\mu}2|\le\frac{7\pi}{12}\):
\[
|\beta_b(t_{n\mu})|\le\cosh\tfrac{\eta_0}2\ \ [\text{bus }83];\qquad n_\mu\ne0:\ |\beta_b(t_{n\mu})|\le\frac{2\cosh(\eta_0/2)}{\mathrm{sinc}(7\pi/12)\,|\mathrm{Re}\,q_\mu|}\le\frac{C_\beta}{|n_\mu|} .
\]
(2.6) \(F(\varepsilon,p,n):=\varepsilon w(t_n)g(t_n)\) = [bus (2.1)] form; \(n\ne0\), \(p\in A_{\eta_0}\); (2.1)–(2.5):
\[
|F|_2\le\prod_\mu|\beta_b(t_{n\mu})|^2\,\frac{\varepsilon\sqrt\kappa}{\gamma\sqrt{u_*}|\tau|}\le C_g\prod_\mu G(n_\mu),\quad G(0)=\cosh^2\tfrac{\eta_0}2,\ G(m)=\frac{C_\beta^2}{m^2};\qquad \sum_{n\in\mathbb Z^4}\prod_\mu G(n_\mu)=\Big(\cosh^2\tfrac{\eta_0}2+\tfrac{\pi^2}3C_\beta^2\Big)^4 .
\]
(2.7) \(\varepsilon=0\): [bus (2.1)] at \(\varepsilon=0\) (\(\hat U\to\frac12q\cdot q\)): \(F(0,p,n)=\prod_\mu\mathrm{sinc}^2\frac{q_\mu}2\,\frac{2q}{q\cdot q}\); \(n\ne0\): \(\mathrm{Re}(q\cdot q)\ge\frac{\pi^2}4-4\eta_0^2>0\Rightarrow F(\varepsilon,p,n)\to F(0,p,n)\) (\(\varepsilon\to0\), fixed \(n\)), \(|F(0,p,n)|_2\le C_g\prod_\mu G(n_\mu)\).
(2.8) [bus (2.2)] with \(\rho\) over all \(n\ne0\), \(\varepsilon\in K\), \(p\in A_{\eta_0}\):
\[
P=p\,\mathrm{sinc}(\varepsilon p),\ \Sigma=P\cdot P,\ a=\prod_\mu\Big[\frac{\mathrm{sinc}(p_\mu/2)}{\mathrm{sinc}(\varepsilon p_\mu/2)}\Big]^2\big(\omega(\varepsilon p)-k(\varepsilon p)\big),\ \rho=\sum_{0\ne n,\ |n|_\infty\le h_b}F(\varepsilon,p,n)\ (h_\infty=\infty),\ b\theta=\frac2{1+\varepsilon},
\]
\[
N=aP+\Sigma\rho,\quad\tilde N=a^2+2aP\cdot\rho+\Sigma\rho\cdot\rho,\quad f=\Sigma+(b\theta)^2\tilde N,\quad \alpha=\frac{\Sigma-(b\theta)^2\tilde N}f,\quad \beta=\frac{2b\theta N}f;\qquad \varepsilon=0:\ P=p,\ a=2\prod_\mu\mathrm{sinc}^2\tfrac{p_\mu}2 .
\]
(2.9) \(\varepsilon p\in[-\frac\pi2,\frac\pi2]^4+i[-\delta,\delta]^4\Rightarrow\mathrm{Re}\,h(\varepsilon p)\ge h_->0\) (2.1); \(|\frac{\varepsilon p_\mu}2|<\pi\Rightarrow\mathrm{sinc}\frac{\varepsilon p_\mu}2\ne0\); (2.6)–(2.7), M-test (\(\varepsilon>0\) isolated in \(K\)) \(\Rightarrow\) \(P,\Sigma,a,\rho,N,\tilde N,f\) continuous on \(K\times A_{\eta_0}\), holomorphic in \(p\) on \(A^\circ_{\eta_0}\).
(2.10) \(p\in[-\frac{3\pi}2,\frac{3\pi}2]^4\) real: \(N,\tilde N\) real, \(N\cdot N=\Sigma\tilde N\) [bus (2.2)]; \(p\ne0\): \(\Sigma=\sum_\mu(\sin\varepsilon p_\mu/\varepsilon)^2>0\) (\(|\varepsilon p_\mu|\le\frac\pi2\); \(\varepsilon=0\): \(|p|^2\)), \(\tilde N=N\cdot N/\Sigma\ge0\), \(f\ge\Sigma>0\); \(p=0\): \(\Sigma=0\), \(a=2\), \(f=4(b\theta)^2\), \(\alpha=-1\), \(\beta=0\).
(2.11) \(p\) real, \(p\ne0\): \(V:=b\theta N/\Sigma=v_b\) (\(\varepsilon>0\), [bus 62]), \(=4\sum_{n\in\mathbb Z^4}\prod_\mu\mathrm{sinc}^2\frac{q_\mu}2\frac q{|q|^2}=v_\infty\) (\(\varepsilon=0\), [bus 226]); \(1+V\cdot V=f/\Sigma\):
\[
\alpha=\frac{1-V\cdot V}{1+V\cdot V},\quad \beta=\frac{2V}{1+V\cdot V},\quad \alpha\Gamma_0+\beta\cdot\Gamma=\chi\frac{(1+i\slashed V)^2}{1+V^2}=c_b\ \ [\text{aal (2.1)}].
\]
(2.12) \(f_*:=\min_{K\times[-\frac{3\pi}2,\frac{3\pi}2]^4}f>0\) ((2.9), (2.10), compactness); \(f\) uniformly continuous on \(K\times A_{\eta_0}\) \(\Rightarrow\exists\,\eta_1\in(0,\eta_0]\): \(|f|\ge f_*/2\) on \(K\times A_{\eta_1}\).
(2.13) \(c^{(\varepsilon)}:=\alpha\Gamma_0+\beta\cdot\Gamma\) on \(K\times A_{\eta_1}\); \(\alpha^2+\beta\cdot\beta=\frac{(\Sigma-(b\theta)^2\tilde N)^2+4(b\theta)^2\Sigma\tilde N}{f^2}=1\) [bus 144], \(\{\Gamma_a,\Gamma_b\}=2\delta_{ab}\) \(\Rightarrow(c^{(\varepsilon)})^2=1\).
(2.14) Gluing as [bus 140]: \(O_\mu:=A^\circ_{\eta_1}\cap(A^\circ_{\eta_1}-2\pi e_\mu)\) convex, \(O_\mu\cap\mathbb R^4\) open, nonempty, \(\cap\,2\pi\mathbb Z^4=\emptyset\); \(c^{(\varepsilon)}(\cdot+2\pi e_\mu)=c^{(\varepsilon)}\) on \(O_\mu\cap\mathbb R^4\) ((2.11); \(v_b\): \(n\mapsto n+e_\mu\) mod \(b\) [bus 140]; \(v_\infty\): \(n\mapsto n+e_\mu\) in \(\mathbb Z^4\)) \(\Rightarrow\) on \(O_\mu\) (identity theorem) \(\Rightarrow\) \(2\pi\)-periodic extension to \(\bar S_{\eta_1}\), holomorphic on \(S_{\eta_1}\), continuous on \(K\times\bar S_{\eta_1}\).
(2.15) \(c^{(1)}:=c_1\) (2.4). \(M_c:=\sup_{K_1\times\bar S_{\eta_1}}|c^{(\varepsilon)}|_2<\infty\) (periodicity, compactness of \(K\times A_{\eta_1}\), (2.4)); \(\|c^{(\varepsilon)}\|\le\sqrt2M_c\).
(2.16) \(v^{(\varepsilon)}:=\beta/(1+\alpha)=b\theta N/\Sigma\): continuous on \(K\times([-\pi,\pi]^4\setminus0)\), \(=v_{1/\varepsilon}\) (\(\varepsilon>0\)), \(=v_\infty\) (\(\varepsilon=0\)) ((2.10)–(2.11)).
**Lemma A** (= Theorem U(a)). (2.12)–(2.15); \(c^{(\varepsilon)}(0)=-\chi\): (2.10), \(\varepsilon=1\): \(a=-1\), \(s=0\), \(\rho=1\). ∎

## 3. \(\hat X_K\) for all \(\varepsilon\in K_1\)

(3.1) \(\beta_3(z)=\frac{1+2\cos z}3=\frac{\sin(3z/2)}{3\sin(z/2)}\); \(q_l=e^{ip_l\cdot\mathbb 1}\prod_\mu\beta_3(p_{l\mu})\), \(q^\natural_l:=e^{-ip_l\cdot\mathbb 1}\prod_\mu\beta_3(p_{l\mu})\) (\(=\bar q_l\) on \(\mathbb R^4\)); \(\hat Q=(q_l1_4)_l\), \(\hat Q^\natural=(q^\natural_l1_4)_l^T\); \(\hat Q\hat Q^\natural=\sum_l\prod_\mu\beta_3(p_{l\mu})^2=1\) (entire, \(=\sum_l|q_l|^2=1\) on \(\mathbb R^4\) [aal 59]).
(3.2) \(\varepsilon\in K_1\), \(\kappa\in\bar S_{\eta_1}\) (\(|\mathrm{Im}\,p_{l\mu}|\le\eta_1/3\)):
\[
\hat c:=\bigoplus_lc^{(\varepsilon)}(p_l(\kappa)),\quad \hat c_c:=c^{(\varepsilon/3)}(\kappa),\quad \hat\varepsilon_W:=\hat Q^\natural\hat c_c\hat Q+\chi(1-\hat Q^\natural\hat Q),\quad \hat X_K^{(\varepsilon)}:=\tfrac12(1+\hat\varepsilon_W\hat c).
\]
\(\kappa\in\mathbb R^4\): [aal (2.2)] \(X_K=\frac12(1+\varepsilon_W\varepsilon_b)\), \(\varepsilon_W=Q^\dagger\varepsilon_cQ+\chi(1-P)\), symbols \(\varepsilon_b\to\hat c\), \(\varepsilon_c\to\hat c_c\), \(Q\to\hat Q\) \(\Rightarrow\hat X_K^{(\varepsilon)}=\hat X_K\) at level \(b=1/\varepsilon\) (\(\varepsilon=0\): \(b=\infty\), [aal 90–91]).
(3.3) \(|q_l|,|q^\natural_l|\le\bar q:=e^{4\eta_1/3}\big(\frac{1+2\cosh(\eta_1/3)}3\big)^4\), \(\|\hat Q\|,\|\hat Q^\natural\|\le9\bar q\), \(\|\hat c\|,\|\hat c_c\|\le\sqrt2M_c\):
\[
\|\hat\varepsilon_W\|\le M_W:=1+81\bar q^2(1+\sqrt2M_c),\qquad \|\hat X_K^{(\varepsilon)}\|\le M_X:=\tfrac12(1+\sqrt2M_WM_c).
\]
(3.4) Lemma A \(\Rightarrow\hat X_K^{(\varepsilon)}\) holomorphic on \(S_{\eta_1}\), continuous on \(K_1\times\bar S_{\eta_1}\) (\(\varepsilon=1\) isolated).
(3.5) \(p_l(\kappa+2\pi e_\mu)=p_{l+e_\mu}(\kappa)\), \(p_{l+e_\mu}=p_{l'}+2\pi e_\mu\) for \(l_\mu=2\) (\(l'_\mu=0\)); \(e^{2\pi i}=1\), \(\beta_3\), \(c^{(\varepsilon)}\) \(2\pi\)-periodic \(\Rightarrow\hat X_K^{(\varepsilon)}(\kappa+2\pi e_\mu)=\Pi_\mu\hat X_K^{(\varepsilon)}(\kappa)\Pi_\mu^T\) (\(\Pi_\mu\): permutation of \(l\)).
(3.6) Composition [aal (2.1)], [at 208–212], direct: \(\kappa\in\mathbb R^4\setminus2\pi\mathbb Z^4\), \(t=\frac{\kappa+2\pi m}{3b}\), \(m=l+3n\) (\(l\in\{0,1,2\}^4\), \(n\in\{-h_b..h_b\}^4\): complete residue system mod \(3b\)), \(p_l=bt-2\pi n\):
\[
\beta_3(p_{l\mu})\beta_b(t_\mu)=\beta_3(bt_\mu)\beta_b(t_\mu)=\frac{\sin(3bt_\mu/2)}{3b\sin(t_\mu/2)}=\beta_{3b}(t_\mu),
\]
\[
\frac{b+1}{3b+1}\sum_l|q_l|^2v_b(p_l)=\frac{\theta_{3b}}{\theta_b}\,\theta_b\sum_{l,n}\prod_\mu\beta_3(p_{l\mu})^2\,w_b(t)g(t)=\theta_{3b}\sum_mw_{3b}(t)g(t)=v_{3b}(\kappa)
\]
(\(w_{3b}g\) \(2\pi\)-periodic in \(t\); \(b=1\): \(w_1=1\), \(\theta_1=1\), \(v_1=g=w\) [aui (2.2)]).
(3.7) \(\varepsilon>0\), \(\kappa\in\mathbb R^4\setminus2\pi\mathbb Z^4\): [aal (2.3), (2.5)] (input from [aal (2.1)]: (3.6) only):
\[
\det\hat X_K=\prod_l(1+v_l^2)^{-2}\Big(1+\frac{v_c^2}{t_b}\Big)^4(1+v_c^2)^{-2}>0,\qquad v_l=v_b(p_l),\ v_c=v_{3b}(\kappa),\ t_b=\frac{b+1}{3b+1}.
\]
(3.8) \(\varepsilon=0\), \(\kappa\in\mathbb R^4\setminus2\pi\mathbb Z^4\): \(p_l\notin2\pi\mathbb Z^4\); (3.4), (2.16), \(t_b\to\frac13\):
\[
\det\hat X_K^{(0)}(\kappa)=\lim_{\varepsilon\to0}\det\hat X_K^{(\varepsilon)}(\kappa)=\prod_l(1+v_\infty(p_l)^2)^{-2}\big(1+3v_\infty(\kappa)^2\big)^4\big(1+v_\infty(\kappa)^2\big)^{-2}>0 .
\]
(3.9) \(\kappa\in2\pi\mathbb Z^4\) ((3.5): \(\kappa=0\)): \(q_0(0)=q^\natural_0(0)=1\), \(q_{l\ne0}(0)=q^\natural_{l\ne0}(0)=0\) (\(\beta_3(\frac{2\pi}3)=\beta_3(\frac{4\pi}3)=0\)); \(c^{(\varepsilon)}(0)=c^{(\varepsilon/3)}(0)=-\chi\) (Lemma A); \(c^{(\varepsilon)}(\frac{2\pi l}3)=\chi(2D_b(\frac{2\pi l}3)-1)\) [aal (2.1)]:
\[
\hat\varepsilon_W(0)=(-\chi)\oplus\bigoplus_{l\ne0}\chi,\qquad \hat c(0)=(-\chi)\oplus\bigoplus_{l\ne0}c^{(\varepsilon)}(\tfrac{2\pi l}3),\qquad \hat X_K^{(\varepsilon)}(0)=1\oplus\bigoplus_{l\ne0}D_b(\tfrac{2\pi l}3),\quad D_b=(1-i\slashed v_b)^{-1},
\]
\[
\sigma_{\min}(\hat X_K^{(\varepsilon)}(0))=\min_{l\ne0}\big(1+v_b(\tfrac{2\pi l}3)^2\big)^{-1/2}>0,\qquad \hat X_K^{(\varepsilon)}(0)^{-1}=1+iH_b(0),\ \ H_b(0)=0\oplus\bigoplus_{l\ne0}\big(-\slashed v_b(\tfrac{2\pi l}3)\big),\ \ \|H_b(0)\|=\max_{l\ne0}|v_b(\tfrac{2\pi l}3)|
\]
(\(\frac{2\pi l}3\notin2\pi\mathbb Z^4\); \(\varepsilon=0\): (2.16)). (3.4): \(\hat X_K^{(\varepsilon)}\) continuous at \(0\), \(\|H_b\|=(\|\hat X_K^{-1}\|^2-1)^{1/2}\) \(\Rightarrow\lim_{k\to0}\|H_b(k)\|=\|H_b(0)\|\) (limit of [aal (2.6)]).
(3.10) \(\sigma_*:=\min_{K_1\times[-\pi,\pi]^4}\sigma_{\min}(\hat X_K^{(\varepsilon)}(\kappa))>0\): (3.7)–(3.9) pointwise; \(|\sigma_{\min}(A)-\sigma_{\min}(B)|\le\|A-B\|\), (3.4), compactness; (3.5): \(=\min\) over \(K_1\times\mathbb R^4\).
(3.11) \(\kappa\in\mathbb R^4\): \(\hat c,\hat\varepsilon_W\) self-adjoint unitary, \(\hat X_K=\frac12(1+\hat V)\), \(\hat V=\hat\varepsilon_W\hat c\) unitary; [aui (2.6)], [at (5.1), 249]: \(\hat X_K^{-1}=1+iH_b\), \(\|\hat X_K^{-1}\|^2=1+\|H_b\|^2\), \(1-\delta_{\rm free}(k)^2=\sigma_{\min}^2\) \(\Rightarrow\) Theorem U(c).
(3.12) \(\hat X_K\) uniformly continuous on \(K_1\times([-\pi,\pi]^4+i[-\eta_1,\eta_1]^4)\) \(\Rightarrow\exists\,\eta_2\in(0,\eta_1]\): \(\|\hat X_K^{(\varepsilon)}(x+iy)-\hat X_K^{(\varepsilon)}(x)\|\le\frac{\sigma_*}2\) (\(|y_\mu|\le\eta_2\)) \(\Rightarrow\sigma_{\min}\ge\frac{\sigma_*}2\) on \(\bar S_{\eta_2}\) ((3.5)); \(\hat b^{(\varepsilon)}\) holomorphic on \(S_{\eta_2}\), \(\|\hat b^{(\varepsilon)}\|\le2\sigma_*^{-1}\). Theorem U(b)–(d): (3.2), (3.4), (3.9)–(3.12). ∎

## 4. Kernel constants

(4.1) Offset basis [aui 252], \(o\in\{-1,0,1\}^4\):
\[
\mathcal U(\kappa)_{o,l}=\tfrac19e^{ip_l(\kappa)\cdot(\mathbb 1+o)}1_4,\quad \mathcal U^\natural(\kappa)_{l,o}=\tfrac19e^{-ip_l(\kappa)\cdot(\mathbb 1+o)}1_4;\qquad \kappa\in\mathbb R^4:\ \mathcal U^\natural=\mathcal U^*,\ \mathcal U^*\mathcal U=1\ \Big(\sum_{o_\mu}e^{2\pi i(l-l')_\mu(1+o_\mu)/3}=3\delta_{l_\mu l'_\mu}\Big);
\]
\[
\mathcal U(x+iy)=\Delta(y)\mathcal U(x),\quad \mathcal U^\natural(x+iy)=\mathcal U(x)^*\Delta(y)^{-1},\quad \Delta(y)=\mathrm{diag}_o\,e^{-y\cdot(\mathbb 1+o)/3},\quad \|\Delta(y)^{\pm1}\|\le e^{8\eta/3}\ (|y_\mu|\le\eta).
\]
Coarse-translation-invariant kernel \(a\), alias symbol \(\hat A\) (\(b_b,x_K,w_b,s_b\leftrightarrow\hat b,\hat X_K,\hat\varepsilon_W,\hat c\) [aal (2.8)], [aui (2.7)]); \(\hat S:=\mathcal U\hat A\,\mathcal U^\natural\) (\(=81^{-1}S\) of [aui 252]), \(2\pi\)-periodic:
\[
a(o,o';Y):=a_{c+o}(3Y+o'-o)=(2\pi)^{-4}\int_{[-\pi,\pi]^4}e^{-i\kappa\cdot Y}\hat S_{oo'}(\kappa)\,d^4\kappa,\qquad \|\hat S(\kappa)\|\le e^{16\eta/3}\|\hat A(\kappa)\| .
\]
**Lemma K.** \(\hat A\) holomorphic on \(S_\eta\), continuous on \(\bar S_\eta\), \(M:=e^{16\eta/3}\sup_{\bar S_\eta}\|\hat A\|\), \(\tilde a_x(z):=\|a_x(z)\||z|_1\), \(\Omega(\eta):=8\coth^4\frac\eta2+6\coth^3\frac\eta2\sinh^{-2}\frac\eta2\):
\[
\|a(o,o';Y)\|\le Me^{-\eta|Y|_1},\qquad R(a),C(a)\le81M\coth^4\tfrac\eta2,\qquad R(\tilde a),C(\tilde a)\le81M\,\Omega(\eta).
\]
\(\kappa_\mu\to\kappa_\mu-i\eta'\,\mathrm{sgn}\,Y_\mu\), \(\eta'\uparrow\eta\) (periodicity); \(x=c+o\), \(z=3Y+o'-o\): \((o',Y)\leftrightarrow z\) (rows), \((o,Y)\leftrightarrow z\) (columns); \(|z|_1\le3|Y|_1+8\); \(\sum_{m\in\mathbb Z}e^{-\eta|m|}=\coth\frac\eta2\), \(\sum_m|m|e^{-\eta|m|}=(2\sinh^2\frac\eta2)^{-1}\) \(\Rightarrow\sum_Y(3|Y|_1+8)e^{-\eta|Y|_1}=\Omega(\eta)\). ∎
**Lemma Π.** \(X(z_1,z_2)\le\frac34|z_1|_1|z_2|_1\); \(\Pi(k,l)\le\frac34\llbracket\tilde k\rrbracket\llbracket\tilde l\rrbracket\).
\(\sigma_2(z)\le\frac12|z|_1^2\), \(\min(a^2,b^2)\le ab\), \(\sum_{\mu\ne\nu}|z_{1\mu}||z_{2\nu}|\le|z_1|_1|z_2|_1\) \(\Rightarrow X\le\frac14|z_1|_1|z_2|_1+\frac12|z_1|_1|z_2|_1\); \(W_{kl}(x,y)\le\frac34\sum_{z_1}\tilde k_x(z_1)\tilde l_{x+z_1}(y-x-z_1)\), \(R(\tilde k\tilde l)\le R(\tilde k)R(\tilde l)\), \(C(\tilde k\tilde l)\le C(\tilde k)C(\tilde l)\) \(\Rightarrow\Pi(k,l)=\llbracket W_{kl}\rrbracket\le\frac34\llbracket\tilde k\rrbracket\llbracket\tilde l\rrbracket\). ∎
(4.2) Lemma K at \(\eta=\eta_2\); (2.15), (3.3), (3.12); \(\llbracket k\rrbracket\le\max(R,C)\):
\[
\llbracket b_b\rrbracket\le162\,\sigma_*^{-1}e^{16\eta_2/3}\coth^4\tfrac{\eta_2}2,\quad \llbracket\tilde b_b\rrbracket\le162\,\sigma_*^{-1}e^{16\eta_2/3}\Omega(\eta_2),\quad \llbracket\tilde x_K\rrbracket\le81M_Xe^{16\eta_2/3}\Omega(\eta_2),\quad \llbracket\tilde w_b\rrbracket\le81M_We^{16\eta_2/3}\Omega(\eta_2),\quad \llbracket\tilde s_b\rrbracket\le81\sqrt2M_ce^{16\eta_2/3}\Omega(\eta_2).
\]
(4.3) Lemma Π: \(\Pi(x_K,b_b)\le\frac34\llbracket\tilde x_K\rrbracket\llbracket\tilde b_b\rrbracket\), \(\Pi(w_b,s_b)\le\frac34\llbracket\tilde w_b\rrbracket\llbracket\tilde s_b\rrbracket\); right sides of (4.2)–(4.3) independent of \(\varepsilon\in K_1\).
(4.4) \(b_b^\dagger\): symbol \(\hat b(\bar\kappa)^*\) (holomorphic on \(S_{\eta_2}\), \(\le2\sigma_*^{-1}\)); \(c=b_b^\dagger b_b\): \(\hat b(\bar\kappa)^*\hat b(\kappa)\) (\(\le4\sigma_*^{-2}\)); \(c^2\) (\(\le16\sigma_*^{-4}\)); Lemmas K, Π \(\Rightarrow\llbracket c\rrbracket,\llbracket c^2\rrbracket,\Pi(b_b^\dagger,b_b),\Pi(c,c)\) bounded independently of \(\varepsilon\in K_1\) (\(\Pi(c,c)\): finite at every \(b\); float non-convergence for \(b\ge9\) [aal (5.2)] is a torus-extrapolation effect).

## 5. \(E\)-moments, \(\Sigma_s\)

(5.1) Certified [bus 174–178] (T7 [bus 170–173]; [bus §7, 190–208], \(\varepsilon\in[0,\frac1{27}]\) including \(b\to\infty\) [bus 194]): \(L=3^k\), \(k\ge2\): \(m_0\le159.981\), \(m_1\le371.481\), \(M_2\le3683.77\), \(K_1\le827989\), \(\frac14M_2^2\le3.39254\times10^6\); \(L=3\): [BASC 94–99] (\(K_1\le81.1088\), \(\frac14M_2^2\le81.4684\), \(m_0\le7.553504\), \(S_1\le16.879503\)); \(S_1=4m_1\) [aal (3.6)]. Rests on interval code (assumptions [BASC 110]; audit open [bus 237(iii)]).
(5.2) Without T7: Lemma A and [bus Lemma P, 155–161] (proof uses only: holomorphic on \(S_\eta\), continuous on \(\bar S_\eta\), \(2\pi\)-periodic, \(|c|_2\le M\)) at \(\eta=\eta_1\), \(M=M_c\), every \(\varepsilon\in K\), \(E^{(\varepsilon)}=E_{1/\varepsilon}\) [aal (2.1)]:
\[
\sum_z\|E^{(\varepsilon)}(z)\|^2e^{2\eta_1|z|_1}\le32M_c^2;\qquad [\text{bus }163\text{–}165]:\ m_0\le\sqrt{32}M_cA_0^2,\ m_1\le\sqrt{32}M_c\sqrt{A_2A_0^3},\ M_2\le\sqrt{32}M_c\sqrt{6A_2^2A_0^2+24A_2A_1^2A_0+6A_1^4},
\]
\(K_1\le6m_1^2\) [BASC 19], \(S_1=4m_1\); \(A_0=\coth\eta_1\), \(A_1=(2\sinh^2\eta_1)^{-1}\), \(A_2=\cosh\eta_1/(2\sinh^3\eta_1)\); uniform in \(L\in\{3^k\}\cup\{\infty\}\).
(5.3) \(\Sigma_s\) [biva 236] (\(b=1\) only). \(|y|\ge22\): \(\sigma_y\le24y^{-2}(1-11/|y|)^{-2}\le96y^{-2}\) [biva 279]. \(|y|\le22\): free \(\hat h\) trigonometric polynomial, \(\hat h=\hat h^*\), \(\hat h^2\ge1\) on \(\mathbb R^4\) ([biva 14], \(e=0\)) \(\Rightarrow\|(\hat h-iy)^{-1}\|\le(1+y^2)^{-1/2}\) on \(\mathbb R^4\); compactness of \([-22,22]\times[-\pi,\pi]^4\) \(\Rightarrow\exists\,\eta_s>0\): \(\|(\hat h(p)-iy)^{-1}\|\le2\) on \([-22,22]\times\bar S_{\eta_s}\); contour shift \(\Rightarrow\|r_y(z)\|\le2e^{-\eta_s|z|_1}\);
\[
\sigma_y\le3\sum_z\|r_y(z)\||z|_1\ [\text{biva }279]\le12\coth^3\tfrac{\eta_s}2\sinh^{-2}\tfrac{\eta_s}2,\qquad \Sigma_s=\frac1\pi\int_{\mathbb R}\frac{\sigma_y\,dy}{\sqrt{1+y^2}}\le\frac1\pi\Big[528\coth^3\tfrac{\eta_s}2\sinh^{-2}\tfrac{\eta_s}2+\frac{96}{22^2}\Big]<\infty .
\]
Theorem U(e): (4.2)–(4.4), (5.1)–(5.3). ∎

## 6. Proof of Theorem T

(6.1) \(L\in\{3^k:k\ge1\}\), \(b\in\{1\}\cup\{3^k:k\ge1\}\):
\[
\bar K_1=\sup_LK_1(L),\ \bar M_2=\sup_LM_2(L),\ \bar m_0=\sup_Lm_0(L),\ \bar S_1=\sup_LS_1(L),\ \bar B=\sup_b\llbracket b_b\rrbracket,\ \bar\Pi_x=\sup_b\Pi(x_K,b_b),\ \bar\Pi_w=\sup_b\Pi(w_b,s_b),\ \Sigma_s .
\]
(6.2) \(\bar R_1,\bar C_1,\bar R_2,\bar C_2\): [aal (3.6)] at \((\bar m_0,\bar S_1)\);
\[
\bar\rho(e)=\bar K_1e+\tfrac14\bar M_2^2e^2,\qquad \bar\Phi_\varepsilon(e)=\max\Big(\varphi(\bar\rho(e)),\ \frac{\Sigma_se}{\sqrt{1-30e}}\Big),
\]
\[
\bar\Phi_W(e)=2(1-\gamma(e)^{1/2})+\varphi(\bar\rho(9e))+(1-\gamma(e))+\tfrac{16}3e+\big(\sqrt{\bar R_1\bar C_1}+\sqrt{\bar R_2\bar C_2}\big)e,
\]
\[
\bar\Phi_X(e)=\tfrac12\big[\bar\Phi_W+(1+\bar\Phi_W)\bar\Phi_\varepsilon+\bar\Pi_we\big],\qquad \bar y(e)=\bar\Pi_xe+\bar\Phi_X(e)\bar B .
\]
(6.3) \(e\in[0,e_0]\), \(e_0=g(\frac1{120})<\frac1{60}\): \(\gamma'<0\) [aal (5.1)]; \(\varphi,\bar\rho,e(1-30e)^{-1/2}\) increasing; \(\bar\rho(9e)\le\frac12\Rightarrow\varphi(\bar\rho(e)),\varphi(\bar\rho(9e))\) defined; \(\bar\rho(0)=\bar y(0)=0\) (\(\gamma(0)=1\), \(\varphi(0)=0\)), continuity \(\Rightarrow\{e\in[0,e_0]:\bar\rho(9e)\le\frac12,\ \bar y(e)\le\frac12\}=[0,e_T]\), \(e_T>0\).
(6.4) \(\eta_b\le\eta_T\le\frac1{120}\): \(e=g(\eta_b)\le e_T\); \(9\eta_b\le\frac3{40}<\sqrt2\Rightarrow e'\le9e\) [aal (3.4)] (R); (J): \(e'\le e\).
(i) \(b\ge3\): \(\rho_b(e)\le\bar\rho(e)\le\bar\rho(9e)\le\frac12\); \(b=1\): \(\eta_1\le\frac1{120}\). (ii) \(\rho_{3b}(e')\le\bar\rho(9e)\le\frac12\).
(iii) [aal (5.1)] (nondecreasing in \(e\), \(e'\), every constant); \(B_b\le B_1=\llbracket b_b\rrbracket\le\bar B\) [aal (4.3)]; \(\Phi_{\varepsilon,b}\le\bar\Phi_\varepsilon\) (\(b\ge3\): \(\varphi(\rho_b(e))\); \(b=1\): \(\Sigma_se/a\), \(a=\sqrt{1-30e}\), [aal (3.3)]); \(\Phi_{W,b}(e,e')\le\bar\Phi_W(e)\) [aal (3.5)–(3.6)]; \(\Phi_{X,b}\le\bar\Phi_X\) [aal (3.7)]:
\[
y_b(e,e')=\Pi(x_K,b_b)\,e+\Phi_{X,b}(e,e')\,B_b(e)\le\bar y(e)\le\tfrac12 .
\]
(6.5) [aal Thm 1]: \(\|X_K^{-1}\|\le\frac{B_b}{1-y_b}\le2\bar B\), \(\delta_b\le\big(1-\frac{(1-y_b)^2}{B_b^2}\big)^{1/2}\le\big(1-\frac1{4\bar B^2}\big)^{1/2}=\delta_*\); [aal Cor. 3]. ∎

## 7. Checks (float64; S1 mpmath; not used in §2–§6)

`w31_sanity.py` under `run_guard.sh`, one process at a time, BLAS/OMP threads 1.
(7.1) S1 (\(\eta_0=\frac1{10}\), \(\tau_\infty=\frac{7\pi}6\), \(\delta=\frac1{30}\), \(\lambda=\frac1{5\pi}\)): \(u_*=0.138907\), \(\gamma=0.931610\), \(h_-=0.919963\), \(\kappa=2.116836\), \(C_g=2.667643\), \(C_\beta=2.418665\); \(b=1\) (\(\delta=\frac1{10}\)): \(h_-=0.276996\).
(7.2) S2: (2.8) vs W30 `v_direct` \(\to(\alpha,\beta)\) of [aal (2.1)] at 16 real \(p\) (12 random in \([-\frac{3\pi}2,\frac{3\pi}2]^4\); \((10^{-3},0,0,0)\), \((10^{-5},2\cdot10^{-5},0,-10^{-5})\), \((\pi,0,0,0)\), \((\frac{3\pi}2,\frac{3\pi}2,0.3,-1.4)\)): max deviation \(1.1\times10^{-15}\) (\(b=3\)), \(3.2\times10^{-15}\) (9), \(3.0\times10^{-14}\) (27), \(3.0\times10^{-14}\) (\(\infty\), alias cutoff 13 both sides); imaginary parts 0; \(c^{(1/3)}(0)\), \(c^{(0)}(0)\): \((\alpha,\beta)=(-1,0)\); \(f(0,0)=16\).
(7.3) S3: 102 \(p\in A_{1/10}\) (100 random, 2 boundary points); \(n\): \(|n|_\infty\le\min(h_b,5)\) and 6 aliases with \(|n_\mu|=h_b\):

| \(b\) | max \(\varepsilon\lvert g(t_n)\rvert_2/C_g\) | max \(\lvert\beta_b(t_{n\mu})\rvert\,\lvert n_\mu\rvert/C_\beta\) | min Re \(h(t_n)\) | max \(\lvert\mathrm{Re}\,t_{n\mu}\rvert/\frac{7\pi}6\) |
|---|---|---|---|---|
| 3 | 0.3130 | 0.3767 | 1.0356 | 1.0000 |
| 9 | 0.3382 | 0.3729 | 1.00046 | 0.9048 |
| 27 | 0.3412 | 0.3725 | 1.0000057 | 0.8730 |
| 81 | 0.3416 | 0.3724 | 1.00000007 | 0.8624 |
| 243 | 0.3416 | 0.3724 | 1.0000000009 | 0.8589 |

(7.4) S4: (3.9) vs [aal (7.2), 350–353]:

| \(b\) | \(\max_{l\ne0}\lvert v_b(\frac{2\pi l}3)\rvert\) | W30 \(\lVert H_b(k)\rVert\), \(\lvert k\rvert=10^{-4}\) |
|---|---|---|
| 1 | 0.577350 | 0.577372 |
| 3 | 0.866025 | 0.866059 |
| 9 | 1.039230 | 1.039270 |
| 27 | 1.113461 | 1.113504 |
| 81 (cutoff 13) | 1.140632 | 1.140637 |
| \(\infty\) (cutoff 13) | 1.154714 | 1.154719 |

\(b=1,3,9\): \(\hat X_K(0)\) of (3.2): \(|\mathrm{block}_0-1|\le1.2\times10^{-16}\), off-diagonal of block 0 \(\le6\times10^{-16}\); \(\sigma_{\min}(\hat X_K(0))=0.866025,\,0.755929,\,0.693375\) \(=(1+\|H_b(0)\|^2)^{-1/2}\); at \(k=(0,0,0,10^{-6})\): \(0.866025,\,0.755929,\,0.693375\); (3.2) vs W30 dense \(\hat X_K\) at 3 real \(k\): \(\le7.9\times10^{-15}\).
(7.5) S5: \(f\) of (2.8), min on the real grid \(0\le p_1\le\dots\le p_4\le\frac{3\pi}2\) (7 nodes): 6.237 (\(b=3\)), 8.442 (9), 9.071 (27), 9.362 (\(\infty\), cutoff 8); min \(|f|\) at \(|\mathrm{Im}\,p_\mu|=0.05\) / \(0.10\) (153 points): 7.751 / 7.302, 9.727 / 9.542, 10.059 / 10.296, 9.586 / 10.150.
(7.6) S6: \(\sigma_{\min}(\hat X_K^{(\varepsilon)}(x+iy\sigma))\), \(\sigma=(1,-1,1,1)\), \(k_*=(0.33554,0.33554,0.33554,\pi)\):

| \(b\) | \(x\) | \(y=0\) | 0.03 | 0.06 | 0.10 |
|---|---|---|---|---|---|
| 1 | \(k_*\) | 0.4651 | 0.4482 | 0.4310 | 0.4077 |
| 3 | \(k_*\) | 0.3153 | 0.3004 | 0.2855 | 0.2653 |
| 9 | \(k_*\) | 0.2583 | 0.2444 | 0.2303 | 0.2115 |
| \(\infty\) (cutoff 6) | \(k_*\) | 0.2288 | 0.2153 | 0.2019 | 0.1839 |
| \(\infty\) (cutoff 6) | \((0,0,0,2.78)\) | 0.2238 | 0.2158 | 0.2071 | 0.1946 |

All \(x\in\{0,\pi\mathbb 1,(0.1,0.2,0.3,0.4),k_*,(0,0,0,2.78)\}\), all \(b\), all \(y\): \(\ge0.1839\) (\(b=\infty\), \(k_*\), \(y=0.10\)).
(7.7) Peak RSS (`/usr/bin/time -l`): S1–S2 330 MB (4.1 s), S3–S4 407 MB (12.4 s), S5–S6 354 MB (79.7 s); no guard warnings.

## 8. Open

- (O1) \(e_T,\eta_T\) not evaluated: \(f_*,\eta_1,\sigma_*,\eta_2,M_c,\eta_s\) from compactness. Explicit value needs certified \(f_*\), \(\eta_1\) (enclosure of (2.8) on \(K\times A_\eta\), \(\varepsilon\in[0,\frac1{27}]\) as one interval family as [bus 194]), \(\sigma_*\) (enclosure of (3.2) on \(K_1\times[-\pi,\pi]^4\), regular at \(\kappa=0\) by (3.9)), \(\eta_2\); then (4.2)–(4.4), (5.2) give \(\bar B,\bar\Pi_x,\bar\Pi_w\), moments. Lemma K/Π bounds exceed float \(\llbracket\cdot\rrbracket\) by large factors (cf. [aui 252]: \(\ge2.39\times10^4\) vs 15.12 at \(b=1\)).
- (O2) Used as stated: [aal Thm 1] (W30; host re-check, no distinct review), [aal (2.2)–(2.4)], [bus (2.1)–(2.2), Lemma P], [biva D2.1, L2.1, L2.4, L2.6], [aui (2.6), 252]. Re-checked here by hand: [bus Lemma G] proof (basis of (2.1)), [aal (2.5)] Sylvester step, [aal (2.1)] via (3.6).
