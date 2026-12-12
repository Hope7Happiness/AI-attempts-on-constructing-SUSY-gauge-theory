# Blocked `art`: Safe region uniform in the block factor \(b=3^k\)

Issue #305, route `adjoint_overlap`, C15 row `painter` (uniform in the block factor). Human operator: Li Botao. Author: Claude subagent W26 (Anthropic); host re-check of Lemmas G, R, N, P (by hand), the moment bounds of §6 from \(M_*=2.4\), \(\eta=0.3\) (\(A_0=\coth\eta\), \(A_1\), \(A_2\)), \(e_*\) (\(827989\,g(e_*)+3.39254\cdot10^6g(e_*)^2\le0.4985\)), the far/near split in `w26_cert.py`, the \(b\)-independence of [BASC 48–51], an independent float evaluation of \(|c|_2\) on \(|\mathrm{Im}\,p_\mu|=\eta\) (sampled sup \(1.33,1.41,1.27\) at \(b=3,9,27\); \(|c|_2=1\) on \(\mathbb R^4\)), and a replay of `w26_cert.py b9 0.3 32 6 24 2.4` from [blocked_art_uniform_safe/](blocked_art_uniform_safe/) (identical output: \(M\le2.3999898\), holo_ok, bound_ok, 73826 / 565387 boxes, 560 s, 0.35 GB). Proposed for distinct non-Claude review; no gate claimed.

Route folder `claude_donor_transfer/`: [BAS] `blocked_art_safe.md`, [BASC] `blocked_art_safe_certified.md`, [acb] `blocked_art_centre_block.md`. Donor `OpenAI-chiral-20261115@986dd35e`: [Vw] `YM/CF/Tulip/View.lean`, [Gd] `Tulip/Guard.lean`, [Sl] `Tulip/Sill.lean`, [Cu] `YM/CF/Fir/Cue.lean`, [Sd] `Fir/Side.lean`, [Gr] `Fir/Graph.lean`, [Nv] `Fir/Navel.lean`, [Hh] `Fir/Hearth.lean`, [Mf] `Fir/Muff.lean`, [Mr] `Fir/Marin.lean`, [Kp] `Fir/Kappa.lean`, [Md] `YM/Next/FREE_KERNELS/Moderate.lean`, [Ln] `FREE_KERNELS/Lines.lean`, [Al] `FREE_KERNELS/Aliases.lean`. Scripts, outputs, receipt: [blocked_art_uniform_safe/](blocked_art_uniform_safe/) (`w26_cert.py`, `w26_ivl_w11.py` = W11 `ivl.py`, `w26_estar.py`, `w26_check.py`, `w26_symbol.py`, `w26_moments.py`, `probe_sup.py`, `make_receipt.sh`; `cert_b9_03.out`, `cert_b27_03.out`, `estar.out`, `check.out`, `probe_sup.out`, `mom_*.json`; `receipt.txt`, byte-identical files). Replay: `python3 -I -W ignore w26_cert.py b9 0.3 32 6 24 2.4`, `... b27 0.3 32 6 24 2.4`, `python3 -I w26_estar.py`. Not committed (Claude scratch `w26/`): debugging and prototype scripts, `*.time`.

## 1. Donor: uniformity in \(M\)

\[
\texttt{painter}\ [\text{Vw}:27\text{–}28]:\quad \exists e>0\ \exists v\ \forall M{:}\texttt{Male}\ \forall N\ (v\le N):\ \texttt{Guard}\,U\,e\Rightarrow\texttt{Safe}(\texttt{art}\,N\,j\,M).
\]
\[
\texttt{painter}\Leftarrow\texttt{male\_e}\,[\text{Vw}:12\text{–}19]\Leftarrow\texttt{maleP}\,[\text{Vw}:9\text{–}11]\Leftarrow\texttt{tube\_uniform}\,[\text{Gd}:32\text{–}34]\Leftarrow\texttt{tub\_bill}\,[\text{Cu}:11\text{–}19]+\texttt{barBudget}\,[\text{Sd}:34\text{–}37],
\]
\[
\texttt{Lively}\,f:=\exists a,r,e>0\,\exists v\,\forall i\,\forall N\ge v:\ \texttt{Solo}\,a\,r\,(f\,i\,N)\,e\ [\text{Sl}:11\text{–}12],\qquad
\texttt{Moderate}\,w\,f:=\exists\eta,C>0\,\forall i:\ \texttt{SafeCube}\,\eta\,(Cw_i)\,f_i\ [\text{Md}:101\text{–}106],
\]
\[
\texttt{Firm}\,w\,f:=\exists\eta,c>0\,\forall i\,\forall p\in\texttt{realCube}\,\eta:\ c\,w_i\le\|f_i\,p\|\ [\text{Md}:108\text{–}109],\qquad
\texttt{tub\_bill}:\ \texttt{Pay}\,w\,f\Rightarrow\exists\sigma,C>0\,\forall i:\ \texttt{Width}\,\sigma\,(Cw_i)\,(\texttt{tub}\,f_i),\ \sigma=\tfrac13\min(\theta,\texttt{zone})\ [\text{Cu}:13].
\]
\(M\)-uniform estimates (index \(i=M\) quantified after \(\eta,C,c\)):
\[
\text{(D1)}\ \texttt{aliasAt}\,p\,l\in\texttt{cube}(\eta/L)\ [\text{Al}:73\text{–}74];\qquad
\text{(D2)}\ \|\texttt{plank}_M z\|\le e^{M|\mathrm{Im}\,z|}\ [\text{Ln}:127]\overset{\rm (D1)}\le e^{\eta};
\]
\[
\text{(D3)}\ \|\texttt{plank}_L(\texttt{aliasAt}\,p\,l\,i)\|\le B\,(1+|l_i|)^{-1},\ B\ \text{independent of }L\ [\text{Ln}:200\text{–}211];
\]
\[
\text{(D4)}\ \texttt{mixL}=N^{-1}\textstyle\sum_l\texttt{muff}(\texttt{alias})^2\,\texttt{bGraph}(\texttt{alias})\ [\text{Nv}:9],\ \texttt{muff}=(\prod_i\texttt{plank})^j\ [\text{Mf}:9]\Rightarrow\texttt{extras\_pay},\texttt{bloomPay},\texttt{massPay}\ [\text{Mr}:27,43,45];
\]
\[
\text{(D5)}\ \texttt{invMass}\ [\text{Mr}:53\text{–}87]:\ \|p\|<t:\ |\texttt{mass}(p)-\texttt{mass}(0)|\le1,\ \texttt{mass}(0)=2\ [\text{Nv}:49]\ (\text{Cauchy},\ [\text{Mr}:64\text{–}75]);
\]
\[
\|p\|\ge t:\ \mathrm{Re}\,\texttt{mass}\ge\mathrm{Re}\,D\ge\tfrac12\mathrm{Re}\,\texttt{divisor}\ge\tfrac12\texttt{meter.low}^2t^2\ [\text{Nv}:44;\ \text{Kp}:39;\ \text{Mr}:76\text{–}87],\quad t=\min(\tfrac r2,\tfrac r{C+2});
\]
\[
\text{(D6)}\ \texttt{shell}=D/\texttt{mass}\ [\text{Nv}:14]=(1+\texttt{mixL}\cdot\texttt{mixL})^{-1}\ [\text{Hh}:8\text{–}10],\ \texttt{shellPay}=\texttt{D\_cost}\cdot\texttt{invMass}\ [\text{Mr}:88\text{–}89],\ \texttt{bar}\ [\text{Gr}:12].
\]
\(M\) enters only through (D2)–(D3); \(\mathrm{Im}\,\texttt{aliasAt}=\mathrm{Im}\,p/L\) (D1) turns \(e^{L|\mathrm{Im}\,z|}\) into \(e^{|\mathrm{Im}\,p|}\); no \(M\to\infty\) limit; \(\eta,C,c,t,B\) non-explicit.

Route block [BAS 9, 23–28]: \(\texttt{plank}_M z=M^{-1}\sum_{|m|\le(M-1)/2}e^{imz}=\beta_M(z)\) [Ln:34–38], \(w_l=\prod_\mu\beta_b(t_{l\mu})^2=\texttt{muff}^2|_{j=1}\), \(v_b\leftrightarrow\texttt{mixL}\), \(\varepsilon_b\leftrightarrow2\,\texttt{bar}-1\).

| donor | route (this note) |
|---|---|
| (D1)–(D3) | Lemma B (explicit \(H\), \(\cosh\tfrac\eta2\)) |
| \(\texttt{bGraph}=\texttt{gD}^{-1}\texttt{sine}\) bounds | Lemma G (explicit \(\gamma,\kappa,u_*\)) |
| (D5) Firm | \(f\neq0\), \(q<1\) by interval arithmetic (T3) |
| \(\texttt{tub\_bill}\) | Lemma P (Parseval on \(p+i\eta\sigma\)) |

## 2. Setting

\(b=3^k\), \(\varepsilon=1/b\), \(h_b=\frac{b-1}2\), \(\theta=\frac2{b+1}\), \(b\theta=\frac2{1+\varepsilon}\); \(t_n=\varepsilon(p+2\pi n)\), \(n\in\{-h_b..h_b\}^4\) [BAS 24]; \(\beta_b(z)=\frac{\sin(bz/2)}{b\sin(z/2)}=b^{-1}\sum_{|m|\le h_b}e^{imz}\), \(w(t)=\prod_\mu\beta_b(t_\mu)^2\);
\[
u_\mu=1-\cos t_\mu,\ U=\textstyle\sum u_\mu,\ k=U-1,\ s=\sin t,\ e=2\sum_{\mu<\nu}u_\mu u_\nu,\ h=k^2+s\cdot s=1+e,\ \omega=\sqrt h,\ g=\frac{s}{\omega+k}\ \ [\text{BASC }9].
\]
\(l=0\): \(P=\sin(\varepsilon p)/\varepsilon\), \(\Sigma=P\cdot P\), \(a=w(t_0)(\omega_0-k_0)\); \(\varepsilon\,s_0=\varepsilon^2P\), \(\omega_0^2-k_0^2=\varepsilon^2\Sigma\):
\[
v_b=\theta\sum_nw(t_n)g(t_n)=b\theta\Big(\frac{aP}{\Sigma}+\rho\Big),\qquad \rho=\varepsilon\sum_{n\ne0}w(t_n)g(t_n)\qquad[\text{BAS }25;\ \text{BASC }66\text{–}71].
\]
\[
\mathcal N=\{-1,0\}^4\setminus0\ \cup\ \{me_\nu:m\in\{1,-2,2\}\},\quad \mathcal F_b=\{-h_b..h_b\}^4\setminus(\{0\}\cup\mathcal N),\quad \rho=\rho_{\mathcal N}+\rho_{\mathcal F}.
\]
\(q=p+2\pi n\), \(\hat u_\mu=\frac{q_\mu^2}2\mathrm{sinc}^2\frac{\varepsilon q_\mu}2\), \(\hat U=\sum\hat u_\mu\), \(\hat e=2\sum_{\mu<\nu}\hat u_\mu\hat u_\nu\) (\(u=\varepsilon^2\hat u\), \(e=\varepsilon^4\hat e\), \(\omega-1=e/(\omega+1)\)):
\[
\varepsilon\,w(t_n)g(t_n)=\prod_\mu\Big[\frac{\mathrm{sinc}(q_\mu/2)}{\mathrm{sinc}(\varepsilon q_\mu/2)}\Big]^2\frac{q\,\mathrm{sinc}(\varepsilon q)}{\hat U+\varepsilon^2\hat e/(\sqrt{1+\varepsilon^4\hat e}+1)}\qquad(\text{regular at }\varepsilon=0).\tag{2.1}
\]
\[
N=aP+\Sigma\rho_{\mathcal N},\ \tilde N=a^2+2aP\cdot\rho_{\mathcal N}+\Sigma\rho_{\mathcal N}\cdot\rho_{\mathcal N},\ f=\Sigma+(b\theta)^2\tilde N,\ \alpha_V=\frac{\Sigma-(b\theta)^2\tilde N}f,\ \beta_V=\frac{2b\theta N}f,\ N\cdot N=\Sigma\tilde N.\tag{2.2}
\]
Tube \(T_\eta=\{|\mathrm{Im}\,p_\mu|\le\eta\}\); cells \(x=\pi\xi\), \(\xi\in[\xi^-,\xi^+]\subset[0,1]^4\); \(n(c)=|\mathrm{Re}\,c|+|\mathrm{Im}\,c|\), \(\|\sum c_a\Gamma_a\|\le n(c)\) [BASC 56–58]; \(|c|_2^2=\sum|c_a|^2\).

## 3. Far aliases

**Lemma B.** \(p=x+iy\), \(x_\mu=\pi\xi_\mu\in[0,\pi]\), \(|y_\mu|\le\eta\), \(|n_\mu|\le h_b\), \(D=|\xi_\mu+2n_\mu|\in[D^-,D^+]\), \(\varepsilon\le\varepsilon_{n_\mu}:=\min(\varepsilon_g,\frac1{2|n_\mu|+1})\):
\[
|\beta_b(t_{n\mu})|\le B:=\min\Big(\cosh\tfrac\eta2,\ \frac{S_\mu}{H}\Big),\quad S_\mu=\big(\sin^2\tfrac{\pi\xi_\mu^+}2+\sinh^2\tfrac\eta2\big)^{1/2},\quad H=\tfrac\pi2D^-\,\mathrm{sinc}\big(\tfrac{\varepsilon_{n_\mu}\pi D^+}2\big).
\]
\[
|\beta_b(t)|\le b^{-1}\textstyle\sum_{|m|\le h_b}\cosh(m\,\mathrm{Im}\,t)\le\cosh(h_b\eta/b)\le\cosh\frac\eta2;
\]
\[
|\sin\tfrac{bt}2|=|\sin\tfrac{p_\mu}2|\le S_\mu,\quad b|\sin\tfrac t2|\ge b\sin\tfrac{\varepsilon\pi D}2=\tfrac{\pi D}2\mathrm{sinc}\tfrac{\varepsilon\pi D}2\ge H\quad(\tfrac{\varepsilon\pi D}2\le\tfrac\pi2,\ \mathrm{sinc}\downarrow).\ ∎
\]

**Lemma G.** \(t=\tau+i\sigma\in\mathbb C^4\), \(\tau\ne0\), \(|\tau_\mu|\le\tau_\infty\le\pi\), \(|\sigma_\mu|\le\delta_0\le\delta\), \(\lambda=\delta_0/|\tau|\), \(u_*=\max(\frac2{\pi^2},\frac12-\frac{\tau_\infty^2}{24})\), \(c=\cosh\delta-1\), \(s_h=\sinh\delta\), \(t_2\ge|\tau|\);
\[
\gamma=1-6c\cosh\delta-6s_h^2-\frac{2\lambda^2\cosh\delta}{u_*},\quad \kappa=2+\frac{4\lambda^2\cosh^2\delta}{u_*},\quad h_-=1-(6c\cosh\delta+6s_h^2)\min(8,\tfrac{t_2^2}2).
\]
\(\gamma>0,\ h_->0\Rightarrow\) \(\mathrm{Re}\,h\ge h_-\), \(\mathrm{Re}(\omega+k)\ge\gamma U_r\), \(g\) holomorphic at \(t\), \(|g(t)|\le\frac{\sqrt\kappa}{\gamma\sqrt{u_*}\,|\tau|}\).
\[
U_r:=\textstyle\sum(1-\cos\tau_\mu)\in[u_*|\tau|^2,\min(8,\frac{|\tau|^2}2)],\qquad u_\mu=r_\mu-c'_\mu+ib_\mu,
\]
\[
r_\mu=(1-\cos\tau_\mu)\cosh\sigma_\mu\ge0,\ c'_\mu=\cosh\sigma_\mu-1\in[0,c],\ b_\mu=\sin\tau_\mu\sinh\sigma_\mu,\ b_\mu^2\le2s_h^2(1-\cos\tau_\mu);
\]
\[
\mathrm{Re}\,e=\sum_{\mu\ne\nu}\big[(r_\mu-c'_\mu)(r_\nu-c'_\nu)-b_\mu b_\nu\big]\ge-6c\sum r_\mu-3\sum b_\mu^2\ge-(6c\cosh\delta+6s_h^2)U_r\ge h_--1;
\]
\[
\mathrm{Re}\,\omega\ge\sqrt{\mathrm{Re}\,h}\ge1+\min(0,\mathrm{Re}\,e),\qquad
\mathrm{Re}(\omega+k)\ge\textstyle\sum(r_\mu-c'_\mu)+\min(0,\mathrm{Re}\,e)\ge U_r-4(\cosh\delta_0-1)-(6c\cosh\delta+6s_h^2)U_r,
\]
\[
4(\cosh\delta_0-1)\le2\delta_0^2\cosh\delta_0=2\lambda^2|\tau|^2\cosh\delta_0\le\frac{2\lambda^2\cosh\delta}{u_*}U_r\ \Rightarrow\ \mathrm{Re}(\omega+k)\ge\gamma U_r;
\]
\[
|s|^2=\textstyle\sum(\sin^2\tau_\mu+\sinh^2\sigma_\mu)\le2U_r+4\delta_0^2\cosh^2\delta\le\kappa U_r,\qquad |g|\le\frac{\sqrt{\kappa U_r}}{\gamma U_r}\le\frac{\sqrt\kappa}{\gamma\sqrt{u_*}|\tau|}.\ ∎
\]
Alias \(n\): \(\tau=\varepsilon\pi(\xi+2n)\), \(|\tau|=\varepsilon\pi L\), \(L=|\xi+2n|_2\ge L^-\), \(\delta_0=\varepsilon\eta\), \(\lambda=\frac\eta{\pi L}\le\frac\eta{\pi L^-}\) (\(\varepsilon\) cancels), \(\delta=\varepsilon_{\max}\eta\), \(\varepsilon_{\max}=\min(\varepsilon_g,\frac1{2|n|_\infty+1})\), \(\tau_\infty=\min(\pi,\varepsilon_{\max}\pi D^+_{\max})\), \(t_2=\min(2\pi,\varepsilon_{\max}\pi L^+\)):
\[
\varepsilon|w(t_n)g(t_n)|\le\frac{C_\rho W}{L^-},\qquad W=\prod_\mu B_\mu^2,\quad C_\rho=\frac{\sqrt\kappa}{\gamma\sqrt{u_*}\,\pi}.\tag{3.1}
\]

**Lemma F.** \(\varepsilon_g=\frac19\) (\(b=9\)): \(\bar\rho_{\mathcal F}:=\sum_{n\in\mathcal F_9}C_\rho W/L^-\ge|\rho_{\mathcal F}|_2\) (\(|n|_\infty\le4\), complete). \(\varepsilon_g=\frac1{27}\) (all \(b\ge27\)), \(K=6\):
\[
\bar\rho_{\mathcal F}:=\sum_{n\in\mathcal F,\,|n|_\infty\le K}\frac{C_\rho W}{L^-}+C_T\sum_{\nu_0}\frac{S_{\nu_0}^2}{2(2K-1)^2}\prod_{\mu\ne\nu_0}\Big(\sum_{|m|\le K}B_\mu(m)^2+\frac{S_\mu^2}{2K-1}\Big)\ge|\rho_{\mathcal F}|_2,
\]
\(C_T\): (3.1) constants at \(u_*=\frac2{\pi^2}\), \(\delta=\eta\min(\frac1{27},\frac1{2K+3})\), \(\lambda=\frac\eta{\pi(2K+1)}\), \(t_2=2\pi\).
\[
|n_{\nu_0}|>K\Rightarrow L\ge D_{\nu_0}\ge2K+1,\quad H\ge D\ (\mathrm{sinc}\ge\tfrac2\pi),\quad B\le S/D,\quad \sum_{|m|>K}D^{-p}\le2\sum_{m>K}(2m-1)^{-p}\le\frac{(2K-1)^{1-p}}{p-1}.\ ∎
\]

## 4. Representation, holomorphy, pointwise bound

**Lemma R.** On a box \(Q\) (Re \(p\) in a cell, \(|\mathrm{Im}\,p_\mu|\le\eta\)) assume (H): \(\mathrm{Re}\,h(t_0)>0\); \(\mathrm{Re}(1+\varepsilon^4\hat e_n)>0\), \(\hat U_n+\varepsilon^2\hat e_n/(\cdot)\ne0\) (\(n\in\mathcal N\)); \(f\ne0\); \(\gamma,h_->0\) (\(n\in\mathcal F\)); \(q:=\sqrt2\,b\theta\,\bar\rho_{\mathcal F}\,\nu<1\), \(\nu:=\frac{|\Sigma|+b\theta\,n(N)}{|f|}\). Then
\[
A^{-1}:=\frac{\Sigma+ib\theta\slashed N}f,\qquad \tilde\varepsilon:=\mathrm{chir}\big(2(1-ib\theta A^{-1}\slashed\rho_{\mathcal F})^{-1}A^{-1}-1\big)
\]
is holomorphic on \(Q\) and \(\tilde\varepsilon=\varepsilon_b\) on \(Q\cap\mathbb R^4\).
\[
\Sigma\ne0:\ V:=b\theta N/\Sigma,\ 1+V\cdot V=f/\Sigma,\ (1-i\slashed V)^{-1}=\frac{1+i\slashed V}{1+V\cdot V}=A^{-1},\ 1-i\slashed v_b=(1-i\slashed V)(1-ib\theta A^{-1}\slashed\rho_{\mathcal F}),
\]
\[
\tilde\varepsilon=\mathrm{chir}(2(1-i\slashed v_b)^{-1}-1)=\varepsilon_b\ [\text{BAS }31],\qquad \|b\theta A^{-1}\slashed\rho_{\mathcal F}\|\le b\theta\,\nu\,n(\rho_{\mathcal F})\le q<1 .
\]
Gluing: on \(\{\Sigma\ne0,\,1+v_b\cdot v_b\ne0\}\) (dense) every \(\tilde\varepsilon_Q\) equals \(\mathrm{chir}(2(1-i\slashed v_b)^{-1}-1)\), which is \(2\pi\)-periodic (\(v_b\) is a sum over \((\mathbb Z/b)^4\), \(w,g\) \(2\pi\)-periodic) and covariant under signed permutations and \(p\mapsto\bar p\) [BASC 73]; identity theorem \(\Rightarrow\) one \(2\pi\)-periodic \(\tilde\varepsilon\), holomorphic on \(|\mathrm{Im}\,p_\mu|<\eta\), continuous on \(T_\eta\), once (H) holds on a cover of \(\{0\le\xi_1\le\dots\le\xi_4\le1\}\times[-\eta,\eta]^4\). Faces: \(\mathrm{Re}\,\Sigma\ge(9\sin\frac\pi9)^2-4(9\sinh\frac\eta9)^2>0\).

**Lemma N.** Under (H), \(c=(\alpha,\beta)\) of \(\tilde\varepsilon=\alpha\Gamma_0+\beta\cdot\Gamma\), \(c_V=(\alpha_V,\beta_V)\), \(\Delta:=\frac{2\sqrt2\,b\theta\,\bar\rho_{\mathcal F}\nu^2}{1-q}\):
\[
\alpha_V^2+\beta_V\cdot\beta_V=\frac{(\Sigma-(b\theta)^2\tilde N)^2+4(b\theta)^2\Sigma\tilde N}{f^2}=1,\qquad \alpha^2+\beta\cdot\beta=1\ (\tilde\varepsilon^2=1),
\]
\[
\textstyle\sum c_a^2=1\Rightarrow|c|_2^2=1+2|\mathrm{Im}\,c|_2^2,\qquad |c-c_V|_2=\tfrac12\|\tilde\varepsilon-\varepsilon_V\|_{HS}\le\|\tilde\varepsilon-\varepsilon_V\|=2\|B^{-1}-A^{-1}\|\le\Delta,
\]
\[
|c|_2\le\min\Big(\sqrt{1+2|\mathrm{Im}\,c_V|_2^2}+\Delta,\ \sqrt{1+2(|\mathrm{Im}\,c_V|_2+\Delta)^2}\Big),\qquad B^{-1}-A^{-1}=B^{-1}(ib\theta\slashed\rho_{\mathcal F})A^{-1},\ \|B^{-1}\|\le\frac\nu{1-q}.\ ∎
\]

## 5. Parseval moments

**Lemma P.** \(\tilde\varepsilon\) as in Lemma R, \(M\ge\sup_{x\in\mathbb R^4,\sigma\in\{\pm1\}^4}|c(x+i\eta\sigma)|_2\). Then
\[
\sum_z\|E_b(z)\|^2e^{2\eta|z|_1}\le32M^2 .
\]
\(\hat c(z)=e^{\eta'\sigma\cdot z}(2\pi)^{-4}\int c(x+i\eta'\sigma)e^{-ix\cdot z}dx\) (\(\eta'<\eta\), Cauchy + periodicity), \(O_\sigma=\{\sigma_\mu z_\mu\le0\}\):
\[
\sum_{z\in O_\sigma}|\hat c(z)|_2^2e^{2\eta'|z|_1}\le(2\pi)^{-4}\int|c(x+i\eta'\sigma)|_2^2dx\xrightarrow{\eta'\uparrow\eta}\le M^2,\quad \textstyle\bigcup_\sigma O_\sigma=\mathbb Z^4,\quad \|E(z)\|\le n(\hat c(z))\le\sqrt2|\hat c(z)|_2 .\ ∎
\]
\(A_0=\coth\eta=\sum_ne^{-2\eta|n|}\), \(A_1=\frac1{2\sinh^2\eta}=\sum|n|e^{-2\eta|n|}\), \(A_2=\frac{\cosh\eta}{2\sinh^3\eta}=\sum n^2e^{-2\eta|n|}\); \(\sigma_2^2=\sum_6z_\mu^2z_\nu^2+2\sum_{12}z_\mu^2|z_\nu z_\rho|+2\sum_3|z_1z_2z_3z_4|\); Cauchy–Schwarz:
\[
m_0\le\sqrt{32}MA_0^2,\quad m_1\le\sqrt{32}M\sqrt{A_2A_0^3},\quad M_2\le\sqrt{32}M\sqrt{6A_2^2A_0^2+24A_2A_1^2A_0+6A_1^4},\quad K_1\le6m_1^2\ [\text{BASC }19].
\]

## 6. Theorem

**Certified (T7):** \(\eta=0.3\) (binary double \(0.299999999999999988898\)), (H) on all boxes, and
\[
\sup_{x,\sigma}|c_b(x+i\eta\sigma)|_2\le M_9=2.39999\ (b=9),\qquad \le M_{27}=2.40000\ (\text{all }b=3^k\ge27),\qquad M_*=2.4 .
\]
**Theorem.** For every \(k\ge2\), \(E=E_{3^k}\):
\[
m_0\le159.981,\quad m_1\le371.481,\quad M_2\le3683.77,\quad K_1\le827989,\quad \tfrac14M_2^2\le3.39254\times10^{6} .
\]
\(k=1\): \(K_1\le81.1088\), \(\frac14M_2^2\le81.4684\) [BASC 98–99]. [BASC 48–51] (Lemmas 1.1–1.3 [BASC 24–46] use only \(\varepsilon_b^2=1\), \(\sum\|E_b\|(1+|z|_1)^2<\infty\), [BAS 40]; [acb 115–118]): \(\|\mathrm{art}_b(V)^2-1\|\le K_1e+\frac14M_2^2e^2\), \(e=g(\max_P\|1-V_P\|)\), \(g(a)=a\sqrt{4-a^2}\le2a\) [BASC 15].
\[
e_*:=301/1000000000\ (=3.01\times10^{-7}):\qquad \forall k\ge1\ \forall V:\ \max_P\|1-V_P\|\le e_*\Rightarrow e\le g(e_*)\le6.02\times10^{-7},
\]
\[
\|\mathrm{art}_{3^k}(V)^2-1\|\le827989\,g(e_*)+3.39254\times10^{6}\,g(e_*)^2\le0.4985<\tfrac12\quad(k\ge2);\qquad k=1:\ e_*<\tfrac1{327}\ [\text{BASC }114\text{–}118].
\]
\(\mathrm{art}^*=\mathrm{art}\) [Vw:37] \(\Rightarrow\)
\[
\mathrm{art}_{3^k}(V)^2\ge1-\tfrac12=\tfrac12,\qquad \|\mathrm{art}_{3^k}(V)\|\le\sqrt{3/2}\le16,\qquad \mathrm{Safe}\ (\texttt{buysafe}\ [\text{Vw}:20\text{–}26]).
\]

## 7. Certified computation (T7)

`w26_cert.py` (interval arithmetic of [BASC 104] via W11 `ivl.py`, unmodified; outward rounding; libm widened by \(2\times10^{-15}\) rel \(+10^{-15}\) abs).
(a) Far: Lemmas B, G, F per level-0 cell \(\xi\in\prod[i_\mu,i_\mu+1]/32\), \(i_1\le\dots\le i_4\); children inherit \(\bar\rho_{\mathcal F}\).
(b) \(l=0\) and \(\mathcal N\): (2.1)–(2.2) with \(\mathrm{sinc}\) Taylor polynomials (degree \(2m\)) plus remainder \(\frac{|w|^{2m+2}}{(2m+3)!(1-|w|^2/((2m+4)(2m+5)))}\), derivative remainder \(\frac{|w|^{2m+1}}{(2m+2)!(1-|w|^2/((2m+3)(2m+4)))}\); \(\mathrm{sinc}(q/2)=\sin(q/2)/(q/2)\) for \(n_\mu\ne0\); \(\varepsilon=\frac19\), \(b\theta=\frac95\) (\(b=9\)); \(\varepsilon\in[0,\frac1{27}]\), \(b\theta\in[\frac{54}{28},2]\) (\(b\ge27\), including \(b\to\infty\)).
(c) (H): naive enclosure on 8-dimensional boxes, bisection of the longest edge until accepted.
(d) Bound on \(x+i\eta\sigma\), \(\sigma_1=+1\) (8 patterns; \(\sigma\to-\sigma\) by \(\bar p\)): centered form \(Q(\mathrm{box})\subset Q(\mathrm{centre})+\sum_\mu\partial_\mu Q(\mathrm{box})(p_\mu-p^c_\mu)\) (forward-mode holomorphic derivatives), met with the naive enclosure; \(\alpha_V,\beta_V\) also via \(V=b\theta N/\Sigma\) where \(0\notin\Sigma(\mathrm{box})\); Lemma N; bisection until \(\le\) target.

| | \(b=9\) | \(b\ge27\) |
|---|---|---|
| level-0 cells | 52360 | 52360 |
| (H): boxes accepted / max depth | 73826 / 4 | 172056 / 8 |
| \(\max q\) on accepted (H) boxes | 0.99999890 | 0.99999366 |
| \(\min\gamma\), \(\min h_-\) (Lemma G) | 0.9823, 0.9199 | 0.9915, 0.9911 |
| \(\max\bar\rho_{\mathcal F}\) (level 0) | 0.09520 | 0.09392 |
| bound items accepted / max depth | 565387 / 4 | 925757 / 6 |
| certified \(\sup|c|_2\le\) | 2.39999 | 2.40000 |
| holo_ok, bound_ok | True, True | True, True |
| time [s], peak RSS [MB] | 699, 264 | 1453, 304 |

## 8. Numerical moments (not certified)

`w26_moments.py`: grid \(N^4\), symmetry-reduced, FFT; \(K_1^{(6)}\): pair sum over \(|z_i|_1\le6\) with exact \(4\times4\) norms (lower estimate of \(K_1\)).

| | \(m_0\) | \(m_1\) | \(M_2\) | \(6m_1^2\) | \(K_1^{(6)}\) | \(N\) |
|---|---|---|---|---|---|---|
| \(b=\)3 | 7.552615 | 4.214693 | 17.93208 | 106.582 | 66.554 | 32 |
| \(b=\)9 | 8.854876 | 5.417672 | 24.01723 | 176.107 | 99.778 | 24 |
| \(b=\)9 | 8.854883 | 5.417704 | 24.01783 | 176.109 | 99.778 | 32 |
| \(b=\)27 | 9.319714 | 5.908123 | 26.86866 | 209.435 | 113.691 | 24 |
| \(b=\)27 | 9.319737 | 5.908227 | 26.87058 | 209.443 | 113.691 | 32 |
| \(b=\)\(\infty\), \(K=8\) | 9.551057 | 6.171916 | 28.52081 | 228.555 | 121.080 | 24 |
| \(b=\)\(\infty\), \(K=8\) | 9.551297 | 6.172883 | 28.52615 | 228.627 | 121.079 | 32 |
| \(b=\)\(\infty\), \(K=12\) | 9.550164 | 6.170505 | 28.51805 | 228.451 | 121.062 | 24 |
| \(b=\)\(\infty\), \(K=16\) | 9.549933 | 6.170141 | 28.51736 | 228.424 | 121.057 | 24 |

\(b=3\) reproduces [BAS 48–50], [BASC 94–96]. \(b=9\): [BAS 48–50] lists \(8.849,5.401,23.79\) (differs in the 3rd–4th digit; \(N=24,32\) here agree to relative \(3\times10^{-5}\)). \(b\to\infty\): \(v_\infty=4\sum_{l}\prod_\mu\big[\frac{2\sin(p_\mu/2)}{p_\mu+2\pi l_\mu}\big]^2\frac{p+2\pi l}{|p+2\pi l|^2}\), truncated \(|l|_\infty\le K\) (not periodic; far-field \(\|E\|\sim10^{-6}\)). Moments increase with \(b\).

Float \(\sup_{x,\sigma}|c(x+i\eta\sigma)|_2\) (grid + 600 random \(x\), not certified):

| \(\eta\) | 0.15 | 0.3 | 0.4 | 0.5 | 0.6 |
|---|---|---|---|---|---|
| \(b=9\) | 1.1006 | 1.4386 | 1.8798 | 2.6975 | 4.608 |
| \(b\to\infty\) (\(K=6\)) | 1.1227 | 1.5397 | 2.1061 | 3.2497 | 6.576 |

## 9. Open

(i) \(e_*\) vs fine Adm (\(3/40\) [BAS 54]): Lemma P and \(K_1\le6m_1^2\) lose \((\bar m_1/m_1)^2\approx3625\). (ii) Coarse-to-fine: \(\|1-V_P\|\le b^2\max_p\|1-U_p\|\) [BAS 11] gives fine threshold \(e_*/9^k\); uniformity holds for the coarse condition only (donor `Guard` is coarse [BAS 54]). (iii) T7 rests on floating-point interval code (assumptions as [BASC 110]); independent re-run and audit of `w26_cert.py` needed.

## Checks

`w26_check.py` (b9, b=9, 40 random cells, float, not part of the proof): enclosures contain float values: True; \(|\rho_{\mathcal F}|_2\le\bar\rho_{\mathcal F}\): True (max ratio 0.153, median 0.073); \(|c|_2\le M_{\rm box}\): True (min margin 0.63).

`w26_check.py` (b27, b=27,81, 40 random cells, float, not part of the proof): enclosures contain float values: True; \(|\rho_{\mathcal F}|_2\le\bar\rho_{\mathcal F}\): True (max ratio 0.132, median 0.062); \(|c|_2\le M_{\rm box}\): True (min margin 0.49).

`w26_estar.py` (mpmath interval, 60 digits): `safe`=True, `a_star_le_1_327`=True, \(\|\mathrm{art}\|\le1.22412\), \(\mathrm{art}^2\ge0.501549\).
