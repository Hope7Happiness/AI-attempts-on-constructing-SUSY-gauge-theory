Issue #305, route `adjoint_overlap`, C15 row `painter`/coarse step (certification of blocked_involution_vs_art.md constants). Human operator: Li Botao. Author: Claude subagent W29 (Anthropic); host re-check of the strip argument of §2.1, the residual identity \(gS=\tilde g-gE\) and the bounds (G5) (column sums, \(\bar G_0\le\max\tilde G_0/(1-\bar\varepsilon)\) given (G3)), the monotonicity of \(F\) in \(e\) and in each constant, the linear coefficient \(9875.484+1847.998+664.3068+535.9887+\tfrac{32}3=12934.45\) (by hand); replay of `assemble29.py` from the stored inputs (all constants, \(F/e\) table and thresholds identical; only `time_s` differs, so the committed `assemble_Nc15.json` is the replay output and its sha256 differs from `receipt.json`). Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources

[W24] = `claude_donor_transfer/blocked_involution_vs_art.md` (read-only): Theorem 1 :29–43 (\(F\) :33–43, linear coefficient :46); Corollary 2 :53–60; L2.2(g) :109; L2.2(h) :121; §5 definitions :233–262, float table :264–276, tail bound :279; Lemma 6 :301–313; §8.1 :346.
[W24s] = `claude_donor_transfer/blocked_involution_vs_art/` (read-only): `w24_common.py` (imported: \(\gamma_\mu\), chir, hops), `w24_gcol.py`:26–28, :80–95 (torus conventions), `w24_assemble.py`:7 (MARGIN), :25–56 (composites), :66–90 (\(F\), linear coefficient), `assemble_out.json` (float "raw", "used").
[AT] `claude_donor_transfer/along_transfer.md`:244 (\(\eta\le1/28013\Rightarrow F<1\), float).
[H] N. J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd ed., SIAM 2002, Ch. 3.
Scripts (this folder): `common29.py` (rigor model :3–11, `transform4` :242–256), `strip29.py`, `skernel29.py`, `gcol29.py`, `sigma29.py`, `assemble29.py`, `tables29.py`, `run_g.sh`, `chain.sh`, `receipt29.py`; `explore/` (probes, not used in any bound).

Rigor model (`common29.py`:3–11). (R1) binary64, round-to-nearest, \(|\delta|\le u=2^{-53}\) per \(+,-,\times,/,\sqrt{}\), plus \(2^{-1074}\) absolute. (R2) `nextafter` encloses one rounded op. (R3) dgemm: \(|\mathrm{fl}(x\cdot y)-x\cdot y|\le\gamma_n|x|\cdot|y|+n2^{-1074}\), \(\gamma_n=nu/(1-nu)\) [H]. (R4) \(\cos,\sin,e^x,\sqrt{},\operatorname{asinh}\) only through mpmath (50 digits), rounded outward; Fractions exact; \(F\) in `mp.iv`.

## 1. Constants

Upper bounds rounded up at 7 digits (`tables29.py`). Float raw, used: [W24 :264–276], `assemble_out.json`.

| constant | definition | float raw | used \(\times1.01\) | certified \(\le\) | cert/raw\(-1\) | method |
|---|---|---|---|---|---|---|
| \(s_\sigma\) | [W24 :235] | 32.0534 | 32.3740 | 32.06137 | +0.025% | §2.2, `skernel29.py`:56–101 |
| \(s_*\) | [W24 :235] | 5.14805 | 5.19953 | 5.148197 | +0.003% | §2.2 |
| \(\Sigma_s\) | [W24 :236] | 44.4732 | 44.9179 | 44.50950 | +0.082% | §2.4, `sigma29.py` |
| \(K_g\) | [W24 :239] | 11.8188 | 11.9369 | 11.82902 | +0.087% | §2.3, `gcol29.py`, `assemble29.py`:115–157 |
| \(R_{gd}=C_{gd}\) | [W24 :242] | 402.909 | 406.938 | 405.4071 | +0.620% | §2.3 |
| \(\Pi_{gd}\) | [W24 :262] | 402.909 | 406.938 | 405.4071 | +0.620% | \(\sqrt{RC}\) |
| \(R_{gp}\) | [W24 :245] | 137.348 | 138.721 | 138.2775 | +0.677% | §2.3 |
| \(C_{gp}\) | [W24 :248] | 133.819 | 135.157 | 134.6575 | +0.626% | §2.3 |
| \(\Pi_{gp}\) | [W24 :262] | 135.572 | 136.928 | 136.4555 | +0.652% | \(\sqrt{RC}\) |
| \(R_{Bg}\) | [W24 :251] | 773.549 | 781.284 | 778.7012 | +0.666% | §2.3 |
| \(C_{Bg}\) | [W24 :251] | 11.4916 | 11.6065 | 11.58906 | +0.848% | §2.3 |
| \(\Pi_{Bg}\) | [W24 :262] | 94.2830 | 95.2258 | 94.99688 | +0.757% | \(\sqrt{RC}\) |
| \(R_\beta\) | [W24 :254] | 0.542389 | | 0.5441650 | +0.327% | §2.3 |
| \(C_\beta\) | [W24 :254] | 38.1236 | | 38.14944 | +0.068% | §2.3 |
| \(\beta\) | [W24 :254] | 4.54729 | 4.59276 | 4.556269 | +0.198% | \(\sqrt{R_\beta C_\beta}\) |
| \(\Pi_{BgB}\) | [W24 :257] | 38.7881 | 39.1760 | 39.00029 | +0.547% | §2.3 |
| \(\Pi_{pp}\) | [W24 :260] | \(16/3\) | \(16/3\) | \(16/3\) exact | 0 | §2.5 |

Infinite-volume lattice sums of free kernels: \(s_\sigma,s_*\) (kernel \(s\)), \(\Sigma_s\) (\(r_y\), \(y\in\mathbb R\)), \(K_g,\Pi_{gd},\Pi_{gp},\Pi_{Bg},\beta,\Pi_{BgB}\) (\(g\), \(k=gB^\dagger\); \(\Pi_{gd}\) also \(s\)). Finite exact: \(\Pi_{pp}\).

## 2. Certification chains

### 2.1 Strip bound (`strip29.py`)

\(\eta=\tfrac{11}{32}\), \(\sigma\in\{\pm1\}^4\), \(\hat K\) analytic on \(\{x+i\tau\sigma:x\in\mathbb R^4,\ 0\le\tau\le\eta\}\):
\[
\tfrac{d}{d\tau}\int_{[-\pi,\pi]^4}\hat K(x+i\tau\sigma)e^{i(x+i\tau\sigma)\cdot z}dx=0\ \Rightarrow\ \|K(z)\|\le e^{-\eta|z|_1}\,(2\pi)^{-4}\!\int\|\hat K(x+i\eta\sigma_z)\|dx\le e^{-\eta|z|_1}\,\mathrm{avg}_K .
\]
\(H(P_\mu p)=-R_\mu H(p)R_\mu^\dagger\), \(R_\mu=\gamma_\mu\mathrm{chir}\); majorants below depend on \(\|H\|,\rho^2\) only \(\Rightarrow\sigma_z\to(1,1,1,1)\).
Boxes: \(64^4\) grid, sorted indices with permutation multiplicity (766480 boxes); per box \(hs\ge\|a+i\gamma\cdot\sin p\|\), \(m\le\mathrm{Re}\,\rho^2\), \(i\le|\mathrm{Im}\,\rho^2|\):
\[
\min\mathrm{Re}\,\rho^2\big|_{\tau=\eta}\ge0.25973,\qquad \min\mathrm{Re}\,\rho^2\big|_{0\le\tau\le\eta}\ge0.24014\ (\cosh\tau\in[1,\cosh\eta],\ \sinh\tau\in[0,\sinh\eta])\ \Rightarrow\ \rho=\sqrt{\rho^2},\ (\rho^2+y^2)^{-1}\ \text{analytic},
\]
\[
\|\hat s\|\le\frac{hs}{|\rho^2|^{1/2}}:\ \mathrm{avg}_s\le1.6912110,\qquad \|\hat r_y^{\,k}\|\le\frac{(hs+y)^k}{((m+y^2)^2+i^2)^{k/2}}\ (\texttt{sigma29.py}:36\text{–}53).
\]

### 2.2 \(s\): \(s_\sigma,s_*\), marginals of \(\|d\|\) (`skernel29.py`, \(N=128\))

\(s(z)=\mathrm{chir}(A(z)+c(z)\cdot\gamma)\), \(A,c\) real, \(\|s(z)\|=|A|+|c|_2\). \(s_N(z)=\sum_m s(z+Nm)\): half-grid cosine/sine transforms of interval symbols; `transform4`:
\[
e_k=L_1e_{k-1}+(\gamma_n(1+u)+u)L_1\max|X_{k-1}|+2n2^{-1074}\max(1,\max|X_{k-1}|):\quad |A_N-\hat A|\le e_A=3.203\cdot10^{-14},\ |c_N-\hat c|\le e_c=1.309\cdot10^{-14}.
\]
\(|z|_\infty\le63\):
\[
\|s(z)\|\le B(z)=\min\Big(|\hat A|+|\hat c|_2+e_A+2e_c+\mathrm{avg}_s\sum_\mu \alpha(z_\mu)\prod_{\nu\ne\mu}a(z_\nu),\ \ \mathrm{avg}_s e^{-\eta|z|_1}\Big),
\]
\(a(t)=\sum_me^{-\eta|t+Nm|}\), \(\alpha(t)=a(t)-e^{-\eta|t|}\); \(|z|_\infty>63\): \(\mathrm{avg}_se^{-\eta|z|_1}\), \(F_k=\sum_{t\in\mathbb Z}|t|^ke^{-\eta|t|}\), \(E_k=\sum_{|t|\le63}\):
\[
s_\sigma\le6\!\!\sum_{|z|_\infty\le63}\!\!B|z_0||z_1|+6\,\mathrm{avg}_s(F_1^2F_0^2-E_1^2E_0^2)=32.05981+0.00157,\qquad s_*\le\sum B|z_0|+\mathrm{avg}_s(F_1F_0^3-E_1E_0^3)=5.148147+0.000049 .
\]
\(d=\tfrac12(1+\mathrm{chir}\,s)\Rightarrow\|d(u)\|\le\tfrac12(\delta_{u,0}+\|s(u)\|)\):
\[
m(t)=\!\!\sum_{u_0=t}\!\|d(u)\|\le\tfrac12\Big(\delta_{t,0}+\!\!\sum_{u_0=t,|u|_\infty\le63}\!\!B(u)+\mathrm{avg}_se^{-\eta|t|}(F_0^3-E_0^3)\Big),\quad m_\perp(t)=\!\!\sum_{u_0=t}\!\|d(u)\||u_1|\ \text{(weight }|u_1|,\ F_1F_0^2-E_1E_0^2),
\]
\(|t|>63\): \(m\le\tfrac12\mathrm{avg}_se^{-\eta|t|}F_0^3\), \(m_\perp\le\tfrac12\mathrm{avg}_se^{-\eta|t|}F_1F_0^2\). Values: \(m(0,1,3,10,25)\le2.397,\ 0.6400,\ 0.05362,\ 1.710\cdot10^{-4},\ 1.54\cdot10^{-8}\).

### 2.3 \(g\), \(k=gB^\dagger\) (`gcol29.py`, `assemble29.py`)

(G1) Source \(S=\delta_y1_4\) (\(y=c_0+o\), \(o=1^d0^{4-d}\)) or \(S=B^\dagger\delta_{c_0}\). \(\tilde g\): antiperiodic torus \(N=45=3\cdot15\) (conventions [W24s] `w24_gcol.py`:26–28, :80–95), restricted to FD = 15 whole cells per axis, \(t=x-y\in[L_\mu,L_\mu+44]\) (\(L=-22\) for \(o_\mu=0\), \(-23\) for \(o_\mu=1\)), zero outside. \(E=(d+p)\tilde g-S\), \(g(d+p)=1\) [W24 :109]:
\[
gS=\tilde g-gE .
\]
(G2) \(n(x)\ge\|\tilde g(x)\|\): \(\mu=\hat\lambda_{\max}(1+2^{-30})\), interval \(LDL^\dagger\) of \(\mu1-X^\dagger X\), all pivots \(>0\Rightarrow\|X\|^2<\mu\) (`gcol29.py`:148–193; 0 fallbacks). \(\tilde G_0=\sum n\), \(\tilde G_\nu=\sum n|t_\nu|\), \(\tilde P_{gp},\tilde P_{Bg}\) with [W24 :245, :251] weights (`gcol29.py`:215–271).
(G3) \(\bar G_0=\sup_z\sum_x\|g(x,z)\|<\infty\), \(\bar G_\nu<\infty\): proof of Lemma 6 [W24 :301–313] with \((D,P'',c'')\to(d,p,c''(0))\), \(\mathrm{Re}(d+p)\ge c''(0)>0\) [W24 :109].
(G4) \(\varepsilon=\sum_x\|E(x)\|\), \(\varepsilon_\nu=\sum_x\|E(x)\||x_\nu-y_\nu|\). BB = FD\(+[-3,3]^4\), periodic \(N_B=51\):
\[
E=\underbrace{d^{(N_B)}\tilde g+p\tilde g-S}_{x\in\mathrm{BB}}-\underbrace{\textstyle\sum_{m\ne0}d(\cdot+N_Bm)\tilde g}_{\text{alias}}+\underbrace{d\tilde g}_{x\notin\mathrm{BB}},\qquad \{x+N_Bm:x\in\mathrm{BB},m\ne0\}=\mathbb Z^4\setminus\mathrm{BB},
\]
\[
\varepsilon\le\sum_{\mathrm{BB}}\|E_{\rm comp}\|_F+\mathrm{err}+2\sum_{x'}n(x')\sum_\mu\!\!\sum_{u:\,x'_\mu+u\notin\mathrm{BB}_\mu}\!\!m(u),
\]
\(E_{\rm comp}\): exact-matrix DFT (stacked real dgemm), \(\hat d(2\pi n/N_B)\) interval-enclosed, \(p\tilde g\) = cell means (FD = union of cells), \(-S\); err = \(\ell^2\) forward/propagation bounds \(+\) \(\ell^1\) last stage \(+\) additions (`gcol29.py`:321–409). \(\varepsilon_\nu\): weights \(|t_\nu|\) on BB, \(\max_{\rm BB}|t_\nu|\cdot\)(alias), \(|t'_\nu|m+m^{(\nu)}\) beyond (\(m^{(\nu)}=|u|m\) for \(\mu=\nu\), \(m_\perp\) for \(\mu\ne\nu\)) (`gcol29.py`:410–482).
(G5) \(|x_\nu-y_\nu|\le|x_\nu-z_\nu|+|z_\nu-y_\nu|\), \(P_1\le1\), \(\tfrac1{18}\sum_{\mu\ne\nu}|o_\mu|\le\tfrac16\):
\[
G_0\le\tilde G_0+\varepsilon\bar G_0,\quad \bar G_0\le\frac{\max\tilde G_0}{1-\bar\varepsilon};\qquad G_\nu\le\tilde G_\nu+\varepsilon\bar G_\nu+\varepsilon_\nu\bar G_0,\quad \bar G_\nu\le\frac{\max\tilde G_\nu+\max\varepsilon_\nu\bar G_0}{1-\bar\varepsilon};
\]
\[
P_{gp}\le\tilde P_{gp}+\varepsilon\bar P_{gp}+\tfrac32\Big(\sum_\nu\varepsilon_\nu\Big)\bar G_0,\qquad P_{Bg}\le\tilde P_{Bg}+\varepsilon\bar P_{Bg}+\tfrac16\Big(\sum_\nu\varepsilon_\nu\Big)\bar G_0\quad(\bar P\ \text{as}\ \bar G_\nu);
\]
\[
C_\beta\le\tilde C+\varepsilon_k\bar G_0,\quad R_\beta\le\tilde R+\varepsilon_k\bar G_{\rm cls},\quad \bar G_{\rm cls}=\sup_{z,o'}\!\!\sum_{o(x)=o'}\!\!\|g(x,z)\|\le\frac{\max\widetilde{\rm cls}}{1-\bar\varepsilon},\quad \Pi_{BgB}\le\tilde P_{BgB}+\varepsilon_k\bar P_{Bg}+\tfrac16\Big(\sum_\nu\varepsilon_{k,\nu}\Big)\bar G_0 .
\]
(G6) Reduction to \(o=1^d0^{4-d}\): \(d(P_\mu p)=R_\mu d(p)R_\mu^\dagger\); \(V=(\gamma_\mu-\gamma_\nu)/\sqrt2\): \(d(q)=Vd(p)V^\dagger\), \(q_\mu=-p_\nu,q_\nu=-p_\mu,q_\lambda=-p_\lambda\); cells \(3X+\{0,1,2\}^4\) invariant under \(x_\mu\to2c_{0\mu}-x_\mu\) and axis permutations; spinor identities checked to \(8.9\cdot10^{-16}\) (`assemble29.py`:51–84). \(\Rightarrow G_0(o)\) depends on \(d(o)\), \(G_\nu(o)\) on \(d(o),[o_\nu\ne0]\). Row sums = column sums: \(\|g(x,y)\|=\|g(y,x)\|\) [W24 :121].

| \(d(o)\) | \(\tilde G_0\) | \(G_0\le\) | \(\tilde G_\nu\) in/out | \(G_\nu\le\) in/out | \(\varepsilon\) | \(\varepsilon_\nu\) in/out | \(P_{gp}\le\) | \(P_{Bg}\le\) |
|---|---|---|---|---|---|---|---|---|
| 0 | 7.319396 | 7.323244 | – / 9.352386 | – / 9.429127 | \(3.254\cdot10^{-4}\) | – / 0.005934 | 65.65938 | 4.879861 |
| 1 | 8.864359 | 8.869454 | 12.96275 / 12.82885 | 13.06110 / 12.92242 | \(4.308\cdot10^{-4}\) | 0.007582 / 0.007178 | 89.69573 | 7.034307 |
| 2 | 10.01371 | 10.01971 | 15.86312 / 15.22006 | 15.97393 / 15.32543 | \(5.070\cdot10^{-4}\) | 0.008506 / 0.008046 | 107.8755 | 8.655460 |
| 3 | 11.00423 | 11.01101 | 18.13692 / 17.26631 | 18.25812 / 17.38193 | \(5.733\cdot10^{-4}\) | 0.009272 / 0.008800 | 124.1575 | 10.19302 |
| 4 | 11.82154 | 11.82902 | 19.97990 / – | 20.11019 / – | \(6.324\cdot10^{-4}\) | 0.009939 / – | 138.2775 | 11.58906 |

\(\bar\varepsilon\le6.324\cdot10^{-4}\), \(\bar G_0\le11.82902\), \(\bar G_\nu\le20.11019\), \(\bar P_{gp}\le138.2775\), \(\bar P_{Bg}\le11.58906\), \(\bar G_{\rm cls}\le1.127143\). Parts of \(\varepsilon\) (\(d=4\)): BB \(3.49\cdot10^{-4}\), err \(1.22\cdot10^{-4}\), alias+beyond \(1.61\cdot10^{-4}\).
\(k\): \(\tilde C\le38.13217\), \(\tilde R\le0.5425199\), \(\tilde P_{BgB}\le38.82496\), \(\varepsilon_k\le1.459544\cdot10^{-3}\), \(\max_\nu\varepsilon_{k,\nu}\le0.02008855\).
Composites [W24 :242–257], `assemble29.py`:157–184 (Fractions; \(\sqrt{}\) rounded up):
\[
K_g=\max G_0,\ R_{gd}=\max_o[\tfrac14s_\sigma G_0+\tfrac34s_*G_1],\ C_{gd}=\tfrac14s_\sigma K_g+3s_*\max G_\nu,\ C_{gp},R_{Bg}\ \text{over }81\ \text{offsets via }(d(o),[o_\nu\ne0]),\ \beta=\sqrt{R_\beta C_\beta}.
\]

### 2.4 \(\Sigma_s\) (`sigma29.py`, \(N=112\) for \(r,ir^2\); \(N=80\) for \(r^3\))

(S1) \(W=\gamma_0\gamma_2\): \(H(-p)=WH(p)^*W^\dagger\Rightarrow r_{-y}(z)h(\pm\hat\nu)=W\,(r_y(z)h(\pm\hat\nu))^*W^\dagger\Rightarrow\sigma_{-y}=\sigma_y\), \(\Sigma_s=\tfrac2\pi\int_0^\infty\sigma_y\frac{dy}{\sqrt{1+y^2}}\).
(S2) \(K=\alpha+\mathrm{chir}(\beta+c\cdot\gamma)\), \(c\) real, \(h(\pm\hat\nu)=-\mathrm{chir}P^\mp_\nu\):
\[
Kh(\pm\hat\nu)=-\big[(\beta\pm c_\nu)+(\alpha\,\mathrm{chir}-c_\perp\cdot\gamma_\perp)\big]P^\mp_\nu,\quad \mathrm{Ran}P^\mp_\nu\xrightarrow{\beta\pm c_\nu}\mathrm{Ran}P^\mp_\nu,\ \mathrm{Ran}P^\mp_\nu\xrightarrow{\alpha\mathrm{chir}-c_\perp\cdot\gamma_\perp}\mathrm{Ran}P^\pm_\nu,
\]
\[
\sum_\pm\|K(z)h(\pm\hat\nu)\|\le T_\nu=\sum_\pm\sqrt{(\beta\pm c_\nu)^2+(|c_\perp|_2+|\alpha|)^2}.
\]
\(r=\frac{H+iy}{D}\), \(ir^2=\frac{i(P-y^2)-2yH}{D^2}\), \(r^3=\frac{(P-3y^2)H+i(3yP-y^3)}{D^3}\), \(P=\rho^2\), \(D=P+y^2\).
(S3) \(r_{y+\delta}=\sum_{n\ge0}(i\delta)^nr^{n+1}\) (\(q=|\delta|\|r\|_1<1\)); \(w_\nu(z_1+z_2)\le w_\nu(z_1)+w_\nu(z_2)\), \(\|Lh\|\le\|L\|\), \(\sum_\nu w_\nu=\tfrac32|z|_1\):
\[
\sigma(KL)\le\|K\|_1\sigma(L)+3\|K\|_{1,|z|_1}\|L\|_1,\qquad \sigma(r^{n+1})\le\|r\|_1^{n-2}\sigma(r^3)+3(n-2)\|r\|_1^{n-3}\|r\|_{1,|z|_1}\|r^3\|_1\ (n\ge3),
\]
\[
\sigma_{y+\delta}\le\varphi(\delta)=\sigma(r+i\delta r^2)+\frac{\delta^2\sigma(r^3)}{1-q}+\frac{3\|r\|_{1,|z|_1}\|r^3\|_1|\delta|^3}{(1-q)^2}\quad(\varphi\ \text{convex on}\ [-\Delta,\Delta]).
\]
Each \(\sigma(\cdot)\), \(\|\cdot\|_1\): per site \(\min(\text{computed}+\text{uniform error}+\text{alias},\ \text{strip})\), outside \(|z|_\infty\le R\): \(3\,\mathrm{avg}_K\cdot4(F_1F_0^3-E_1E_0^3)\) (`sigma29.py`:129–184); \(\mathrm{avg}_{r+i\delta r^2}\le\mathrm{avg}_r+|\delta|\mathrm{avg}_{r^2}\).
(S4) Nodes \([y_j,y_{j+1}]\), \(y_j=\mathrm{fl}(\sinh(j/20))\), \(j\le106\) (\(y_{106}=100.166\)); centre \(y_c\), \(\Delta\ge\) half-width, \(\delta_i=-\Delta+i\Delta/2\); on \([y_c+\delta_i,y_c+\delta_{i+1}]\), \(w=(1+y^2)^{-1/2}\):
\[
\int\sigma_yw\,dy\le c_+\varphi(\delta_{i+1})+c_-\varphi(\delta_i),\quad c_\pm=\int w\,\tfrac12\big(1\pm\tfrac{y-m}{d}\big)dy=\tfrac12W_0\pm\tfrac{W_1}{2d}\ge0 .
\]
(S5) \(\sigma_y\le3\|r_y\|_{1,|z|_1}\le\frac{24}{y^2(1-11/y)^2}\) [W24 :279]: \(\frac2\pi\int_Y^\infty\le\frac{24}{\pi(1-11/Y)^2Y^2}=9.61\cdot10^{-4}\).
Node \(y_c=0.12536\), \(\Delta=0.02520\): \(\mathrm{avg}_{r,r^2,r^3}\le0.7031,0.8312,1.6655\); \(\|r\|_1\le7.1302\), \(\|r\|_{1,|z|_1}\le31.527\), \(\sigma(r^3)\le117.26\), \(\|r^3\|_1\le7.885\), \(\sigma(r_{y_c})\le72.311\). \(\max_jq\le0.1835\).
\[
\Sigma_s\le\tfrac2\pi\cdot\textstyle\sum_{\rm nodes}+9.61\cdot10^{-4}=44.508533+0.000961\le44.50950 .
\]

### 2.5 \(\Pi_{pp}\)

[W24 :260] formula, Fractions over \(81\times81\) offsets (`assemble29.py`:87–96): rows \(d(o)=0,\dots,4\): \(0,1,\tfrac{22}9,\tfrac{109}{27},\tfrac{16}3\); \(\Pi_{pp}=\tfrac{16}3\).

## 3. Certified \(F(e)\), thresholds

\(F\) of [W24 :33–43] in `mp.iv` (`assemble29.py`:188–204), constants of §1 (no margin). \(F\) nondecreasing in each constant; \(\gamma'(e)<0\), \(a\) decreasing, \(K_{GQ}=\min\) of nondecreasing \(\Rightarrow F\) increasing in \(e\); \(g(\eta)=\eta\sqrt{4-\eta^2}\) increasing on \([0,\sqrt2]\). \(F(g(1/n))<t\) certified \(\Rightarrow\eta\le1/n\Rightarrow F(g(\eta))<t\).
\[
F(e)=12934.45\,e+O(e^2):\quad4\beta(\Pi_{gd}+\Pi_{gp})\le9875.484,\ 2\beta^2\Sigma_s\le1847.998,\ 4\beta^2(\tfrac83+\Pi_{pp})\le664.3068,\ 4(\Pi_{Bg}+\Pi_{BgB})\le535.9887,\ \tfrac{32}3
\]
(W24 used: 13109.6 [W24 :46]).

| \(e\) | \(10^{-7}\) | \(10^{-6}\) | \(10^{-5}\) | \(10^{-4}\) |
|---|---|---|---|---|
| \(F(e)/e\le\) | 12935.60 | 12945.94 | 13050.34 | 14197.01 |

| \(t\) | \(e_t\ge\) | \(\eta_t\ge\) | \(\eta\le\) (certified) | \(\eta\le\) (W24 used, same code) | [W24 :55–60], [AT :244] |
|---|---|---|---|---|---|
| \(1\) | \(7.23413\cdot10^{-5}\) | \(3.61706\cdot10^{-5}\) | \(1/27647\) | \(1/28013\) | \(1/28013\) |
| \(1-2^{-1/2}\) | \(2.21979\cdot10^{-5}\) | \(1.10989\cdot10^{-5}\) | \(1/90099\) | \(1/91310\) | \(1/91310\) |
| \(\sqrt{3/2}-1\) | \(1.71116\cdot10^{-5}\) | \(8.55581\cdot10^{-6}\) | \(1/116880\) | \(1/118454\) | \(1/118454\) |
| \(\tfrac12\) | \(3.73729\cdot10^{-5}\) | \(1.86864\cdot10^{-5}\) | \(1/53515\) | \(1/54231\) | \(1/54231\) |
| \(\tfrac1{10}\) | \(7.67858\cdot10^{-6}\) | \(3.83929\cdot10^{-6}\) | \(1/260465\) | \(1/263984\) | \(1/263984\) |

\(F(g(1/27647))\le0.999990\), \(F(g(1/90099))\le0.292891<1-2^{-1/2}\).

## 4. Open items

1. (R3): error bound assumed for the dgemm/`einsum`/`np.sum` of the numpy build used (any order of rounded \(+,\times\), FMA); not verified for that library build. (R4): mpmath trusted.
2. Imported, not re-derived: Theorem 1 and \(F\) [W24 :29–43], §5 definitions and their L2.4 reductions [W24 :231–262], L2.2(g),(h) [W24 :109, :121], (G3) via the proof of Lemma 6 [W24 :301–313].
3. Constants not certified: none. Theorem-level threshold of [AT :244] (\(1/28013\), float) now certified at \(\eta\le1/27647\).
4. No independent re-implementation; no non-Claude review.

## 5. Files

`receipt.json`: sha256 of scripts, of `w24_common.py`, `assemble_out.json` (read-only imports), of outputs (`strip_11_32_K64.{json,npy}`, `skernel_N128.json`, `gnorm_Nc15_*.json`, `gres_Nc15_*_b3.json`, `tmp_cols/{n,meta}_Nc15_*`, `sig_nodes/*`, `sigma_s.json`, `assemble_Nc15.json`), peak RSS per run (max 1129.4 MB, `gcol29.py resid 15 B 3`). Replay: `chain.sh`. Committed in [blocked_involution_certified_constants/](blocked_involution_certified_constants/): scripts, JSON outputs, `tmp_cols/meta_*.json`, `sig_nodes/`, logs, `receipt.json`. Not committed (size; sha256 in `receipt.json`; regenerated by `chain.sh`): `strip_11_32_K64.npy` (35 MB, `strip29.py 11 32 64`), `tmp_cols/n_Nc15_*.npy` (188 MB, `run_g.sh 15 3`), `explore/` (probes).
