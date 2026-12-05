# Exact-sign overlap coupling flow: route `pyrite`, `campU`, `frosted` for the free charge-one polarization

Issue #305, route `adjoint_overlap`, C15 transfer row "coupling flow" (`pyrite`/`campU`). Human operator: Li Botao. Author: Claude subagent W14 (Anthropic); host re-check of T2(d), Lemma 2.2 (\(\|\delta\|\)), T3(c) constants, T5(a) and the \(c_N\) table against [coupling_flow_and_extraction.md](coupling_flow_and_extraction.md) 58–64. Proposed for distinct non-Claude review; no gate claimed.

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e`: [Qu] `YM/CF/Ember/Quote.lean`, [Sh] `Ember/Shelf.lean`, [Cg] `Ember/Cargo.lean`, [Cn] `Ember/Can.lean`, [Lt] `Ember/Light.lean`, [Dr] `Ember/Drab.lean`, [Hp] `Ember/Heap.lean`, [Mi] `Ember/Mica.lean`, [Rm] `Ember/Rum.lean`, [Or] `YM/CF/Fir/Origin.lean`, [Ka] `Fir/Kappa.lean`, [Mu] `Fir/Muff.lean`, [Na] `Fir/Navel.lean`, [Gr] `Fir/Graph.lean`, [Sd] `Fir/Side.lean`, [Ta] `YM/CF/Aroma/Tango.lean`, [Pl] `Aroma/Parlour.lean`, [Ne] `Aroma/Nest.lean`, [Ki] `Aroma/Kits.lean`, [Cy] `Aroma/Cyclone.lean`, [Ee] `YM/CF/Cascade/Eel.lean`.

## Setting

\(\Lambda_N=\mathbb Z_N^4\), fermions antiperiodic in \(x_0\), periodic in \(x_1,x_2,x_3\); gauge lattice = fermion lattice ([adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) 9); \(p=2\pi/N\), \(r=1/6\pi^2\).
\[
K_N=\{k:\ k_0\in\tfrac\pi N(2\mathbb Z+1),\ k_j\in\tfrac{2\pi}N\mathbb Z\}\ \mathrm{mod}\ 2\pi,\qquad K_N=pL,\ \ L=(\mathbb Z+\tfrac12)\times\mathbb Z^3,\qquad |k|\ge\tfrac p2,\qquad K_N\pm pe_a=K_N .
\]
Free symbol (`measure_and_chiral.md` 300–325):
\[
H_0(k)=\kappa+i\gamma\cdot s,\quad s_\mu=\sin k_\mu,\quad \kappa=-1+\tfrac12\hat k^2,\quad \hat k^2=\textstyle\sum_\mu4\sin^2\tfrac{k_\mu}2\ \ge\tfrac4{\pi^2}|k|^2\ \ (|k_\mu|\le\pi),
\]
\[
H=\gamma_5H_0,\quad \varepsilon=\mathrm{sgn}H,\quad D=\tfrac12(1+\gamma_5\varepsilon)\ (\texttt{spectral\_mass.md}\ 21),\quad D_m=m+(1-m)D\ (\texttt{measure\_and\_chiral.md}\ 45\text{–}59),
\]
\[
\omega^2=\kappa^2+|s|^2=1+\tfrac12\textstyle\sum_{\mu<\nu}\hat k_\mu^2\hat k_\nu^2\in[1,49],\qquad \omega+\kappa\ge\tfrac12\hat k^2,\qquad g:=\frac{\omega}{\omega+\kappa}\le\frac{2\omega}{\hat k^2}\le\frac{\pi^2\omega}{2|k|^2}.
\]
\[
\Pi^{D,1}_N(m;U)=\sum_{w\in\{\cos,\sin\}}\partial_s^2\big[-\log\det D_m(U^{s,w})\big]_{s=0},\quad U^{s,w}_{x,\hat1}=U_{x,\hat1}e^{isw(px_0)},\qquad c_N:=\frac{\Pi^{D,1}_N(0;1)}{N^4p^2};
\]
\(\Pi^{\rm Maj,adj}_N=4\Pi^{D,1}_N\) on Cartan backgrounds ([coupling_flow_and_extraction.md](coupling_flow_and_extraction.md) 54).

## 1. Donor statements and proof inputs

\[
\texttt{polar\_h}\ [\mathrm{Qu}{:}9\text{–}10]:\ \exists F,G\ \forall N\ge G\ \forall M\ \forall U{:}\texttt{Tween}\,T\,j\,M\,N\,\eta\,C,\quad\Big|\tfrac1{N^4}\textstyle\sum_xU.\texttt{valley}\,x-\tfrac{\mathrm{Re\,tr}\,T^2}{12\pi^2}\log N\Big|\le F ;
\]
proof [Qu:11–21]: `pyrite` [Qu:12], `campU` on \(\{\|\texttt{bark}\|\le10A\,\texttt{pinch}\}\) [Qu:17–18], `frosted (sunS T)` [Qu:19].
\[
\texttt{valley}\,k=\frac{\mathrm{Re}\big(\texttt{slab}(\texttt{bark}\,k,\texttt{pinch})+\texttt{slab}(\texttt{bark}\,k,-\texttt{pinch})\big)}{64\,\texttt{pinch}^2},\quad \texttt{slab}\,x\,z=\texttt{flame}(\texttt{river}\,x)\,0\,z-\texttt{flame}(\texttt{river}\,x)\,1\,z,\quad \texttt{flame}=\texttt{wheels}-\texttt{sear}\ [\mathrm{Sh}{:}11\text{–}13].
\]
`pyrite` [Sh:20]: \(\exists A\ge1,E>0\): \(A\,\texttt{pinch}\le\|\texttt{bark}\,k\|\Rightarrow|\texttt{valley}\,k-\texttt{latticeFieldEstimates}\,T(\texttt{bark}\,k)|\le E(\|\texttt{bark}\,k\|^{-3}+\texttt{pinch}\,\|\texttt{bark}\,k\|^{-5})\) [Lt:50]. `campU` [Cg:54]: \(\|\texttt{bark}\,k\|\le D\,\texttt{pinch}\), \((D+2)\texttt{pinch}\le1\) [Cg:15] \(\Rightarrow\exists B>0\): \(|\texttt{valley}\,k|\le B\,\texttt{pinch}^{-4}\). `frosted` [Hp:12]: `SnowH F r` [Dr:8–11], `MapH F A B e f` [Hp:9–11], Even N, \(8A\,\texttt{pinch}\le1\) \(\Rightarrow|\sum_kf\,k/N^4-r\log N|\le D\), \(D\) explicit [Hp:20]. `sunS` [Lt:73]: `SnowH (latticeFieldEstimates T) (tr(T T).re/12π²)`. Donor lattice: fermion momenta \((2k+1)\pi/N\) in all four directions [Mi:14], \(\texttt{pinch}=\pi/N\) [Mi:11], gauge field on `More N`.

Kernel:
\[
\texttt{fuel}\,j\,M\,p=(\texttt{Aop}\cdot\texttt{bar}\,j\,M\,p)\otimes1\ [\mathrm{Cn}{:}11],\quad \texttt{Aop}=\tfrac12(1+\gamma_5)\ [\mathrm{Gr}{:}10,13],\quad \texttt{bar}=\tfrac12+(\texttt{shell}-\tfrac12)\gamma_5+\gamma_5\,\texttt{zen}(\texttt{skin})\ [\mathrm{Gr}{:}12],
\]
`mass`, `shell`, `skin` [Na:13–15], \(\texttt{rad}=\texttt{Complex.sqrt}(\texttt{mag})\) [Or:15–16]; `start_bar` [Sd:13–27]:
\[
\texttt{bar}\,j\,1\,(\texttt{tmap}\,p)=\tfrac12\big(1+W^{-1}\gamma_5(\kappa+\slashed s)\big).
\]
Inputs of `pyrite` [Sh:21–49]: `stormL`−`quake` (valley an `Act t (−1)`) [Sh:23–26]; `Act.levy` [Sh:29]; `aureole` [Lt:51–72] (continuum second difference, constant from `rhub`, compactness) [Sh:30]; \(z=\texttt{pinch}/r\le1/16\) [Sh:31–37]; valley \(=V+Q\) [Sh:39–43]; \(V\le\tfrac D{64}r^{-3}\) [Sh:44]. Inputs of `campU` [Cg:17–53]: `gaugeX`, flame at \(|s|=\texttt{pinch}\) as `Act (tinc N) (−2)` from `edgeH` [Cn:13] via `chill_mag` [Cn:56–67] [Cg:36–42]; lower bounds by a component \(b\ne a\) and `cohere` [Cg:22–26]; `rail` `Act 1` [Cg:43–46]; `wheels` `Act −2` [Cg:48–51]; `sear` [Cg:52]. Properties of `fuel` used: exact square root `rad`; `fuel_p`: \(\texttt{fuel}\,\texttt{fuel}^*=\texttt{shell}\cdot\texttt{bins}\) [Cn:15–18]; `chill_mag`: \(\|\texttt{shell}\|\ge C r^2\) [Cn:56–67]; `sap`, `fossil`, `moisten`, `chillL` [Cn:35–47, 69–77]; Ward `witness` [Rm:51–53]. No polynomial approximant of sgn enters `pyrite`/`campU`.

`Foot` [Ta:13–20]: `oddM`, `realT`, `smooth: ContDiffAt ℝ ω J 0`, `curve: CurveH J` [Ki:24], `heft: flatV·J x = J x` near 0, `around: J 0 = subHub (fuel j M ∘ mel)`, `peak` (pure-gauge covariance at 0). `infrared` [Pl:11–12]: `Foot`, \(\texttt{bill}\,J\,\eta\le C\), \(\texttt{b2}(\texttt{Met}\,J)\,\eta\le C\) [Ne:28–29] \(\Rightarrow\)
\[
\Big|\frac{\texttt{room}\,J(\texttt{port}\,N)}{|\texttt{Site}(\texttt{More}\,N)|\,\texttt{pinch}^2}-\frac{\mathrm{tr}T^2}{12\pi^2}\log N\Big|\le F ,
\]
\[
\texttt{room}\,J\,q=\texttt{palmH}\,J(\texttt{amber}\,q)+\texttt{palmH}\,J(\texttt{zinnia}\,q),\quad \texttt{palmH}\,J\,x=\partial_s^2\,\texttt{cash}(\texttt{Met}\,J(s x))|_{0},\quad \texttt{cash}\,F=-\tfrac12\log\det F\ [\mathrm{Cy}{:}32\text{–}34],\quad \texttt{Met}\,J\,x=J x\,J(x)^*+(1-\texttt{flatV})\ [\mathrm{Ki}{:}28].
\]
`full` [Ee:41]: \(|H\,v|\le b\,y\,\texttt{date}\,y\).

## 2. Exact integrand

**Lemma 2.1.** \(\omega,\omega'\ge1\), \(\sigma,\sigma',\sigma''\in\{\pm\}\), \(\sigma\omega,\sigma''\omega\) at \(k\), \(\sigma'\omega'\) at \(k'\):
\[
\mathrm{sgn}^{[1]}(\sigma\omega,\sigma'\omega')=\begin{cases}0,&\sigma=\sigma'\\ \tfrac2{\omega+\omega'},&\sigma\ne\sigma'\end{cases};
\]
\(\mathrm{sgn}^{[2]}(\sigma\omega,\sigma'\omega',\sigma''\omega)\): \((\pm,\pm,\pm)\): 0; \((+,-,+)\): \(-\tfrac2{(\omega+\omega')^2}\); \((-,+,-)\): \(+\tfrac2{(\omega+\omega')^2}\); \((+,+,-),(-,+,+)\): \(-\tfrac1{\omega(\omega+\omega')}\); \((+,-,-),(-,-,+)\): \(+\tfrac1{\omega(\omega+\omega')}\); all \(|\mathrm{sgn}^{[2]}|\le\tfrac12\). Proof: \(\mathrm{sgn}^{[2]}(x,y,z)=(\mathrm{sgn}^{[1]}(x,y)-\mathrm{sgn}^{[1]}(y,z))/(x-z)\), confluent \(\partial_x\mathrm{sgn}^{[1]}(x,y)\). ∎

**Theorem T1.** \(N\ge2\):
\[
\Pi^{D,1}_N(0;1)=\sum_{k\in K_N}\pi_0(k),\qquad\sum_{k\in K_N}\pi_1(k)=0,\qquad \pi_a(k)=2\Big[\tau(k)+\sum_{q=\pm p}\beta_a(k,q)\Big],
\]
\[
c_N=\frac2{N^4}\sum_{k\in K_N}\mathrm{val}_N(k),\qquad \mathrm{val}_N(k):=\frac1{p^2}\sum_{q=\pm p}\varphi(k,q),\qquad \varphi:=\beta_0-\beta_1,\qquad \varphi(k,0)=0 .
\]
\(k'=k+qe_a\), \(t=\sin k'\), \(\kappa',\omega',g'\) at \(k'\), \(m_1=k_1+\tfrac q2\delta_{a1}\), \(c_2=\cos2m_1\), \(s_2=\sin2m_1\):
\[
\tau=-\frac{g\,(|s|^2\cos k_1+\kappa\sin^2k_1)}{\omega^3},\qquad Y=-(s\cdot t-s_1t_1)+c_2(s_1t_1-\kappa\kappa')+s_2(\kappa t_1+\kappa's_1),
\]
\[
t_2=-\frac{g\big[\omega^2(\omega+\omega')(\kappa'c_2-t_1s_2)-\kappa\omega^2\omega'+(2\omega+\omega')\kappa Y\big]}{\omega^3\omega'(\omega+\omega')^2},
\]
\[
\alpha=\sin m_1-\frac{\kappa\kappa'\sin m_1+\cos m_1(\kappa t_1+\kappa's_1)-\sin m_1\,s\cdot t}{\omega\omega'},
\]
\[
b^2=\sum_{\mu\ne1}\big(\cos m_1(\kappa t_\mu-\kappa's_\mu)-\sin m_1(s_1t_\mu-s_\mu t_1)\big)^2+\sin^2m_1\!\!\sum_{\mu<\nu;\,\mu,\nu\ne1}\!\!(s_\mu t_\nu-s_\nu t_\mu)^2,
\]
\[
t_3=\frac{g\,g'\,\big(\alpha^2+b^2/(\omega\omega')^2\big)}{2(\omega+\omega')^2},\qquad \beta_a(k,q)=t_2+t_3 .
\]
Proof. (1) \(D^\dagger=\gamma_5D\gamma_5\Rightarrow\det D\in\mathbb R\); \(\mathrm{spec}\,D\subset\{|2z-1|=1\}\) in conjugate pairs \(\Rightarrow\det D\ge0\);
\[
DD^\dagger=\tfrac14(1+\gamma_5\varepsilon)(1+\varepsilon\gamma_5)=\tfrac12(1+S),\quad S=\tfrac12\{\gamma_5,\varepsilon\},\qquad -\log\det D=-\tfrac12\log\det\tfrac12(1+S).
\]
(2) \(S(s)=S+sS_1+s^2S_2+O(s^3)\), \(\partial_s^2\log\det A=\mathrm{Tr}A^{-1}A''-\mathrm{Tr}A^{-1}A'A^{-1}A'\):
\[
\Gamma''=-\mathrm{Tr}\big((1+S)^{-1}S_2\big)+\tfrac12\mathrm{Tr}\big((1+S)^{-1}S_1(1+S)^{-1}S_1\big).
\]
(3) \(U=1\): \(\gamma_5H_0\gamma_5=H_0^\dagger\Rightarrow S(k)=\tfrac{H_0+H_0^\dagger}{2\omega}=\tfrac\kappa\omega\), \((1+S(k))^{-1}=g(k)\,1_4\), \(\det D(k)=\tfrac14\big(\tfrac{\omega+\kappa}\omega\big)^2\).
(4) \(K_1=P^-_1T_1+P^+_1T_1^*\), \(T_1\psi(x)=e^{iA(x)}\psi(x+\hat1)\), \(A=s\,w(px_a)\), \(H(s)=H+sH_1+s^2H_2\); \(w=\cos\): \(\langle k\pm pe_a|H_1|k\rangle=\tfrac12\gamma_5V_a\), \(V_0=\partial_{k_1}H_0(k)=\sin k_1+i\gamma_1\cos k_1\), \(V_1=e^{\mp ip/2}\partial_{k_1}H_0(k\pm\tfrac p2e_1)\); diagonal of \(H_2\): \(\tfrac14\gamma_5\partial_{k_1}^2H_0(k)\) (both \(a\)); \(V_a^\dagger V_a=1\); pure phases cancel in closed loops.
(5) Daleckii–Krein, \(P_\pm=\tfrac12(1\pm\varepsilon)\):
\[
\varepsilon_1=\sum\mathrm{sgn}^{[1]}(\lambda_i,\lambda_j)P_iH_1P_j,\qquad \varepsilon_2=\sum\mathrm{sgn}^{[1]}P_iH_2P_j+\sum\mathrm{sgn}^{[2]}(\lambda_i,\lambda'_j,\lambda_l)P_iH_1P'_jH_1P_l .
\]
(6) \(B=\gamma_5V_a\):
\[
\tau=-\tfrac14g\,\mathrm{tr}\big(\gamma_5\textstyle\sum\mathrm{sgn}^{[1]}P_i\gamma_5\partial_1^2H_0P_j\big),\qquad t_2=-\tfrac14g\,\mathrm{tr}(\gamma_5E_2),\qquad t_3=\tfrac18gg'\,\mathrm{tr}(S_aS_b),
\]
\[
E_2=\sum\mathrm{sgn}^{[2]}(\lambda_i,\lambda'_j,\lambda_l)P_iBP'_jBP_l,\qquad S_{a}=\tfrac12\{\gamma_5,E_1\},\qquad E_1(k\leftarrow k')=\sum\mathrm{sgn}^{[1]}P_iBP'_j=\frac{B-\varepsilon B\varepsilon'}{\omega+\omega'} ;
\]
traces = closed forms above (sympy; Check C2).
(7) \(\cos\): \(H_1=\tfrac12(E_++E_-)V\); \(\sin\): \(H_1=\tfrac1{2i}(E_+-E_-)V\); only \(E_\pm E_\mp\) survives the trace, coefficient \(\tfrac14\) for both; diagonal parts: \(\cos^2+\sin^2=1\) \(\Rightarrow\sum_w=2\times\)(cos value), no condition on \(N\).
(8) \(a=1\): \(\sum_{x_1=0}^{N-1}w(px_1)=0\Rightarrow e^{isw(px_1)}=e^{i(\alpha(x)-\alpha(x+\hat1))}\), \(\alpha\) single-valued: gauge transform of \(U=1\) preserving the fermion BC \(\Rightarrow\det D(U^{s,w})=\det D(1)\), \(\sum_k\pi_1(k)=0\).
(9) \(\tau\) independent of \(a\):
\[
\pi_0-\pi_1=2\sum_q\varphi,\qquad c_N=\frac{1}{N^4p^2}\sum_k(\pi_0-\pi_1)=\frac{2}{N^4}\sum_k\mathrm{val}_N ;
\]
\(q=0\): \(V_0=V_1\Rightarrow\varphi(k,0)=0\). ∎

**Lemma 2.2.** \(|t_2|\le3g\), \(0\le t_3\le2(g+g')\).
Proof. \(\|P_iBP'_jBP_l\|\le1\), Lemma 2.1: \(\|E_2\|\le2\cdot\tfrac12+4\cdot\tfrac12=3\Rightarrow|t_2|\le\tfrac14g\cdot4\cdot3\). \(\varepsilon=-\gamma_5+\delta\), \(\delta=\gamma_5\big((\omega+\kappa)+i\gamma\cdot s\big)/\omega\):
\[
\|\delta\|=\frac{\big((\omega+\kappa)^2+|s|^2\big)^{1/2}}{\omega}=\Big(\frac{2(\omega+\kappa)}{\omega}\Big)^{1/2}=(2/g)^{1/2}\le2 ;
\]
\(\tfrac12\{\gamma_5,B-\gamma_5B\gamma_5\}=0\):
\[
S_a=\frac{\tfrac12\{\gamma_5,\ \gamma_5B\delta'+\delta B\gamma_5-\delta B\delta'\}}{\omega+\omega'},\qquad \|S_a\|\le\frac{2(\|\delta\|+\|\delta'\|)}{\omega+\omega'}\le\|\delta\|+\|\delta'\| ,
\]
same for \(S_b\); \(t_3\le\tfrac18gg'\cdot4(\|\delta\|+\|\delta'\|)^2\le gg'(\|\delta\|^2+\|\delta'\|^2)=2(g+g')\); \(t_3\ge0\) from the closed form. ∎

## 3. Continuum integrand

\[
F(x)=\frac{8x_1^2}{|x|^6}+\frac{16x_1^2(x_0^2-x_1^2)}{|x|^8},\qquad \Phi(k):=\partial_q^2\varphi(k,q)|_{q=0}.
\]

**Theorem T2.** (a) \(\beta_a\) real-analytic on \(\{k\notin2\pi\mathbb Z^4,\ k+qe_a\notin2\pi\mathbb Z^4\}\), \(\beta_a(-k,-q)=\beta_a(k,q)\).
(b) \(G_a(\lambda;x,t):=\lambda^2\beta_a(\lambda x,\lambda t)\) (\(x\ne0\), \(x+te_a\ne0\)) is real-analytic and even in \(\lambda\) near \(\lambda=0\), locally uniformly in \((x,t)\).
(c) \(\Phi(\lambda x)=\lambda^{-4}\big[F(x)+\lambda^2\rho(\lambda,x)\big]\), \(\rho\) bounded for \(x\in S^3\), \(|\lambda|\le\lambda_0\).
(d)
\[
-8\le|x|^4F\le\tfrac92,\qquad |\nabla F|\le32|x|^{-5},\qquad \langle|x|^4F\rangle_{S^3}=\tfrac23,\qquad \int_{a<|x|<b}F=\tfrac{4\pi^2}3\log\tfrac ba,\qquad \frac2{(2\pi)^4}\cdot\frac{4\pi^2}3=r .
\]
(e) finite:
\[
E_1:=\sup_{k\in[-\pi,\pi]^4\setminus0}|k|^2|\Phi-F|,\quad E_2:=\sup_{0<|k|\le1,\ |q|\le|k|/4}|k|^6|\partial_q^4\varphi|,\quad E_2':=\sup_{|k|\ge1,\ |q|\le\frac15}|\partial_q^4\varphi| .
\]
Proof. (a) \(\omega\ge1\), \(\omega+\kappa\ge\tfrac12\hat k^2>0\); \(s,t,\sin m_1,s_2\) odd, \(\kappa,\omega,\cos m_1,c_2\) even \(\Rightarrow Y\), \(\kappa'c_2-t_1s_2\) even; \(\alpha\) and each \(b\)-summand odd.
(b) Building blocks
\[
\frac{\sin\lambda y}{\lambda},\quad \frac{1-\cos\lambda y}{\lambda^2},\quad \omega(\lambda x)=\big(1+\lambda^4(\cdots)\big)^{1/2},\quad \frac{(\omega+\kappa)(\lambda x)}{\lambda^2}=\frac{|x|^2}2+O(\lambda^2)\ne0 ,
\]
same at \(x+te_a\), \(\lambda^2g=\omega\big/\tfrac{\omega+\kappa}{\lambda^2}\), \(\alpha/\lambda\), \(b^2/\lambda^2\);
\[
\lambda^2t_2=(\lambda^2g)\cdot\frac{[\cdots]}{\omega^3\omega'(\omega+\omega')^2},\qquad \lambda^2t_3=\tfrac12(\lambda^2g)(\lambda^2g')\,\frac{\alpha^2/\lambda^2+(b^2/\lambda^2)/(\omega\omega')^2}{(\omega+\omega')^2};
\]
evenness from (a).
(c) \(\varphi(\lambda x,\lambda t)=\lambda^{-2}[G_0-G_1](\lambda;x,t)\Rightarrow\Phi(\lambda x)=\lambda^{-4}\,\partial_t^2[G_0-G_1](\lambda;x,0)=\lambda^{-4}\big[\Phi^c(x)+\lambda^2\rho\big]\); \(\Phi^c=F\): [coupling_flow_certified_constants.md](coupling_flow_certified_constants.md) Theorem 1.2 (symbolic); Check C4.
(d) On \(S^3\), \(u=x_0^2\), \(v=x_1^2\): \(|x|^4F=8v+16uv-16v^2\), extremes \(\tfrac92\) (\(v=\tfrac38,u=\tfrac58\)), \(-8\) (\(v=1\)); \(|\nabla F|^2=1024u^2v-1024uv^2+1024uv+2048v^3-1280v^2+256v\), increasing in \(u\), on \(u=1-v\): \(2304v-5376v^2+4096v^3\le1024\) (\(v=1\)); \(\langle v\rangle=\tfrac14\), \(\langle uv\rangle=\tfrac1{24}\), \(\langle v^2\rangle=\tfrac18\Rightarrow\langle|x|^4F\rangle=2+\tfrac23-2=\tfrac23\); \(\int_{a<|x|<b}F=2\pi^2\cdot\tfrac23\log\tfrac ba\).
(e) \(|k|\le\lambda_0\): (c) and Cauchy estimates for \(\partial_t^4[G_0-G_1]\) on \(|t|\le\tfrac14\); \(|k|\ge\lambda_0\): continuity on a compact set (only singularity of \(\beta_a\) on \([-\pi,\pi]^4\) at \(0\)). ∎

Certified ([coupling_flow_certified_constants.md](coupling_flow_certified_constants.md) §4–6): \(\tfrac{7\pi^2}8\le E_1\le8.63620\) (\(\Phi=\tfrac78\), \(F=0\) at \(k=(\pi,0,0,0)\)), \(438.92\le E_2\le1000\), \(290.49\le E_2'\le320\). The sampled \(E_2\approx184\), \(E_2'\approx114\) (C6) are below attained values.

## 4. Route `campU`, `pyrite`, `frosted`

**Theorem T3.** \(N\ge32\), \(R=4\), \(\bar\omega=\sqrt{19}/4\), \(Z(\rho):=\sum_{m\in L,|m|\le\rho}|m|^{-2}\), \(Z(5)=244.2095\).
(a) (`campU`) \(k\in K_N\), \(|k|\le4p\): \(|\mathrm{val}_N(k)|\le56\pi^2\bar\omega\,p^{-4}\).
(b) (`pyrite`) \(k\in K_N\), \(|k|>4p\):
\[
|\mathrm{val}_N(k)-F(k)|\le E_1|k|^{-2}+\frac{p^2}{12}\begin{cases}E_2|k|^{-6},&|k|\le1\\ E_2',&|k|>1\end{cases};
\]
on \([-\pi,\pi]^4\) the `MapH.scale` shape [Hp:11] with \(A=4\).
(c) (`frosted`)
\[
|c_N-r\log N|\le F_{\rm free}:=\frac{7\bar\omega}{4\pi^2}Z(5)+0.83085\,E_1+4.4735\cdot10^{-4}E_2+6.4256\cdot10^{-3}E_2'+3.4747+0.4822+r\log8\pi
\]
\(=51.198+0.83085E_1+4.4735\cdot10^{-4}E_2+6.4256\cdot10^{-3}E_2'\) \(\le60.877\) at the certified \(E\)'s ([coupling_flow_certified_constants.md](coupling_flow_certified_constants.md) §7). The earlier figure \(59.19\) used the sampled \(E_2,E_2'\) and is not a bound.
(d) \(c_\infty:=\lim_{N\to\infty}(c_N-r\log N)\) exists.
(e) \(\big|\Pi^{\rm Maj,adj}_N(0;1)/(N^4p^2)-\tfrac8{12\pi^2}\log N\big|\le4F_{\rm free}\).
Proof. (a) T1, Lemma 2.2:
\[
p^2|\mathrm{val}_N|\le\sum_{a,q}(|t_2|+t_3)\le20g(k)+2\sum_{a,q}g(k+qe_a);
\]
\(|k\pm pe_a|\le5p\le0.982\Rightarrow\hat k^2\le|k|^2\le1\), \(\omega^2\le1+\tfrac3{16}(\hat k^2)^2\Rightarrow\omega\le\bar\omega\); \(|k|\ge p/2\Rightarrow g\le2\pi^2\bar\omega p^{-2}\); constant \(28\cdot2\pi^2\bar\omega\).
(b) Taylor in \(q\), \(\varphi(k,0)=0\):
\[
\Big|\sum_{q=\pm p}\varphi(k,q)-p^2\Phi(k)\Big|\le\frac{p^4}{12}\sup_{|q|\le p}|\partial_q^4\varphi| ;
\]
\(p\le|k|/4\) (\(|k|\le1\)), \(p\le\tfrac15\) (\(|k|>1\)), T2(e).
(c) \(Q_k=k+[-\tfrac p2,\tfrac p2]^4\), \(U^>=\bigcup_{|k|>4p}Q_k\), \(\frac2{N^4}=\frac{2p^4}{(2\pi)^4}\):
\[
c_N=T_{\rm core}+T_{\rm tay}+T_{\rm art}+T_{\rm riem}+T_{\rm int},
\]
\[
T_{\rm core}=\tfrac2{N^4}\!\!\sum_{|k|\le4p}\!\!\mathrm{val}_N,\quad T_{\rm tay}=\tfrac2{N^4}\!\!\sum_{|k|>4p}\!\!(\mathrm{val}_N-\Phi),\quad T_{\rm art}=\tfrac2{N^4}\!\!\sum_{|k|>4p}\!\!(\Phi-F),
\]
\[
T_{\rm riem}=\tfrac2{(2\pi)^4}\!\!\sum_{|k|>4p}\!\int_{Q_k}\!(F(k)-F(y))\,dy,\qquad T_{\rm int}=\tfrac2{(2\pi)^4}\!\int_{U^>}\!F .
\]
\(T_{\rm core}\) (each \(k'\) hit at most 4 times):
\[
|T_{\rm core}|\le\frac2{N^4p^2}\Big[20\!\!\sum_{|k|\le4p}\!\!g+8\!\!\sum_{|k|\le5p}\!\!g\Big]\le\frac2{N^4p^2}\cdot28\cdot\frac{\pi^2\bar\omega}2\,p^{-2}Z(5)=\frac{7\bar\omega}{4\pi^2}Z(5)=47.186 .
\]
\(T_{\rm tay}\) (\(|y|\le|m|+1\le\tfrac54|m|\) on unit cells, \(|y|>3\), \(\#\{k\}\le N^4\)):
\[
|T_{\rm tay}|\le\frac{p^2}{6N^4}\Big[E_2p^{-6}\!\!\sum_{m\in L,|m|>4}\!\!|m|^{-6}+N^4E_2'\Big],\qquad \sum_{|m|>4}|m|^{-6}\le(\tfrac54)^6\!\int_{|y|>3}\!|y|^{-6}=\frac{\pi^2(5/4)^6}{9}=4.1833 ;
\]
\(\le4.4735\cdot10^{-4}E_2+\tfrac{p^2}6E_2'\), \(\tfrac{p^2}6\le6.4256\cdot10^{-3}\).
\(T_{\rm art}\) (\(|k|^{-2}\le(\tfrac54)^2|y|^{-2}\) on \(Q_k\), \(U_N\subset\{|y|\le2\pi+p\}\)):
\[
|T_{\rm art}|\le\frac{2E_1}{N^4}\sum_{|k|>4p}|k|^{-2}\le\frac{2E_1}{(2\pi)^4}\big(\tfrac54\big)^2\pi^2(2\pi+p)^2\le0.83085\,E_1 .
\]
\(T_{\rm riem}\) (\(|y-k|\le p\), \(|y|\ge\tfrac34|k|\) on \(Q_k\), \(|\nabla F|\le32|y|^{-5}\)):
\[
|T_{\rm riem}|\le\frac{2}{(2\pi)^4}\,32\big(\tfrac43\big)^5\sum_{|m|>4}|m|^{-5}\le\frac{32}{4\pi^2}\Big(\frac53\Big)^5\frac13=3.4747 .
\]
\(T_{\rm int}\): \(U^>\,\triangle\,(U_N\cap\{|y|>4p\})\subset\{3p\le|y|\le5p\}\), \(U_N\supset\{|y|\le\pi-p\}\supset\{|y|\le1\}\), \(U_N\subset\{|y|\le2\pi+p\}\), \(|F|\le8|y|^{-4}\):
\[
T_{\rm int}=\frac2{(2\pi)^4}\Big[\tfrac{4\pi^2}3\log\tfrac1{4p}+\epsilon\Big],\qquad |\epsilon|\le8\cdot2\pi^2\big[\log\tfrac53+\log(2\pi+p)\big];
\]
\(T_{\rm int}=r(\log N-\log8\pi)+\epsilon'\), \(|\epsilon'|\le\tfrac2{\pi^2}(0.5108+1.8686)=0.4822\).
(d) \(T_{\rm core}=\tfrac2{(2\pi)^4}\sum_{m\in L,|m|\le4}\sum_{t=\pm1}[G_0-G_1](p;m,t)\): finite sum, analytic and even in \(p\) (T2(b)); \(T_{\rm tay}\): termwise in \(m\), dominated by \(\tfrac{E_2}{12}|m|^{-6}\) plus \(O(p^2E_2')\); \(T_{\rm art}\): Riemann sum of a function continuous on \([-\pi,\pi]^4\setminus0\), majorant \(E_1|k|^{-2}\in L^1\); \(T_{\rm riem}=\tfrac2{(2\pi)^4}\sum_{m\in L,|m|>4,pm\in U_N}\int_{m+[-\frac12,\frac12]^4}(F(m)-F(y))\,dy\) (homogeneity), truncation of an absolutely summable series (majorant \(\propto|m|^{-5}\)); \(T_{\rm int}-r\log N\): inner shell \(N\)-independent (homogeneity), outer \(\to\int_{[-\pi,\pi]^4\cap\{|y|\ge1\}}F\). Rate not proved; numerically (C3) \(c_\infty=-0.039859\), \(c_N-r\log N-c_\infty\approx0.09\,N^{-2}\).
(e) \(\Pi^{\rm Maj,adj}=4\Pi^{D,1}\) ([coupling_flow_and_extraction.md](coupling_flow_and_extraction.md) 54), \(4r=\tfrac8{12\pi^2}\). ∎

## 5. Kernel identification and the `Foot` class

**Theorem T4.** (a) \(\texttt{fuel}\,j\,1\,(\texttt{tmap}\,p)=\big(P_+D_{\rm free}(p)\big)\otimes1\), \(P_\pm=\tfrac12(1\pm\gamma_5)\).
(b) \(\ker D(U)=0\Rightarrow-\log\det D(U)=2\,\texttt{cash}\big(P_+D(U)D(U)^\dagger P_++P_-\big)\); hence \(\Pi^{D,1}_N=2\sum_w\partial_s^2\,\texttt{cash}\big(\texttt{Met}(P_+D(U^{s,w}))\big)\) for \(\texttt{flatV}=P_+\otimes1\).
(c) \(J(U)=P_+D(U)\): `oddM` (\(M=1\)); `around` (a); `heft` (\(P_+J=J\)); `peak` (\(D(U^g)=gD(U)g^\dagger\)); `smooth` (\(\varepsilon\) analytic where \(H^2\ge\tfrac12\), [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) 46); \(J'(1),J''(1)\) exponentially decaying: free closed forms analytic in \(|\mathrm{Im}\,k_\mu|\le0.288\), \(\mathrm{Re}\,\omega^2\ge1-(\cosh y-1)\sum_{\nu\ne\mu}\hat k_\nu^2\ge\tfrac12\). T3 = `infrared` for this \(J\) at zero field, route BC, gauge lattice = fermion lattice.
Proof. (a)
\[
\texttt{extras}\,j\,1=0\ [\mathrm{Na}{:}10;\ \mathrm{Sd}{:}21],\quad \texttt{bloom}=1\ [\mathrm{Na}{:}11;\ \mathrm{Mu}{:}11],\quad \texttt{mass}\,j\,1=D+\texttt{Cminus}=2\,\texttt{rad}\ [\mathrm{Na}{:}13;\ \mathrm{Ka}{:}8,10;\ \mathrm{Sd}{:}22],
\]
`start_bar` [Sd:13–27]: \(\texttt{bar}\,j\,1=\tfrac12\big(1+\gamma_5H_0/\omega\big)=D_{\rm free}\), \(\texttt{Aop}=P_+\) [Gr:10,13], `fuel` [Cn:11].
(b) \(A=\tfrac12[\gamma_5,\varepsilon]\): \(A\gamma_5=-\gamma_5A\), \([A,S]=0\), \(A^\dagger A=1-S^2\); \(A:P_+\mathcal H\ominus\ker A\to P_-\mathcal H\ominus\ker A\) onto, intertwining \(S\); on \(\ker A\), \(S=\pm1\), \(S=-1\) excluded (zero mode of \(DD^\dagger\)), \(S=+1\) contributes 1 \(\Rightarrow\det_{P_+}\tfrac12(1+S)=\det_{P_-}\tfrac12(1+S)\), \(\det DD^\dagger=(\det_{P_+}\tfrac12(1+S))^2\); \(P_+DD^\dagger P_+=P_+\tfrac12(1+S)P_+\), \(\det D\ge0\) (T1(1)):
\[
\texttt{cash}=-\tfrac12\log\det_{P_+}\tfrac12(1+S)=-\tfrac14\log\det DD^\dagger=-\tfrac12\log\det D .
\]
(c) Clause by clause. ∎

`Foot` [Ta:13–20] is a class of kernel maps \(J\) near field \(0\); `infrared` [Pl:11–12] is evaluated at field \(0\) [Cy:33–34]: uniformity is over \((j,M)\) and over extensions of \(J\) with \(J(0)=\texttt{fuel}\,j\,M\), `bill`/`b2` bounds, leading vertex fixed by `peak`; not over backgrounds. Levels \(\ge1\): blocked \(D'_m=1-sQG_mQ^\dagger\) ([blocked_mass_law_and_index.md](blocked_mass_law_and_index.md) 9), free symbol not of `fuel` form; analogues of `fuel_p`, `chill_mag`, T2(b), Lemma 2.2 open.

## 6. Backgrounds

**Theorem T5.** (a) \(U_{x,0}=\exp\big(i\tfrac{\pi}{2N}\sigma_3\big)\), \(U_{x,j}=1\): all plaquettes \(=1\), \(U\in\mathrm{Adm}\); charge \(\pm1\) adjoint components have temporal holonomy \(-1\), with the antiperiodic seam \(+1\) \(\Rightarrow k=0\) allowed, \(D(0)=0\) (\(\det D(k)=\tfrac14\big(\tfrac{\omega+\kappa}\omega\big)^2\)) \(\Rightarrow\det D_0(U)=0\), \(\Pi_N(0;U)\) undefined for every \(N\) (\(N=2\): `flat_holonomy.md` 24–45, 103; index zero, 137–139).
(b) Constant Cartan background, charge-1 phases \(\theta_\mu\in(-\pi,\pi]\), \(K^\theta_N=K_N+\theta/N\), \(\delta_\theta:=\min_{k\in K^\theta_N}|k|/p>0\), \(N\ge32\):
\[
|c_N(\theta)-r\log N|\le F_{\rm free}+\frac{7\bar\omega}{4\pi^2}\big(16\delta_\theta^{-2}+144\pi^2-Z(5)\big)+\frac2{\pi^2}\log\frac{2\pi+2p}{2\pi+p}.
\]
(c) Nonconstant \(U\): no background-uniform bound here.
Proof. (b) T1(8): the gauge transform commutes with a constant Cartan background; T1, T2 with \(K_N\to K^\theta_N\); in T3(a),(c) only \(Z\) changes: \(Z_\theta(5)\le16\delta_\theta^{-2}+4\int_{|y|\le6}|y|^{-2}=16\delta_\theta^{-2}+144\pi^2\) (\(\le2^4\) points of \(L+\theta/2\pi\) with \(|m|<1\); \(|m|^{-2}\le4|y|^{-2}\) on cells for \(|m|\ge1\)); \(\{|y|\le\pi-p\}\subset U^\theta_N\subset\{|y|\le2\pi+2p\}\).
(c) T1(3) uses \((1+S)^{-1}=g\) diagonal on \(K_N\), false for nonconstant \(U\). \(\eta=\max\|U_{x,\mu}-1\|\), \(\gamma_N:=\|(1+S(1))^{-1}\|\le14\pi^2p^{-2}\); \(\|\varepsilon(U)-\varepsilon(1)\|\), \(\|S_i(U)-S_i(1)\|\le C\eta\), \(\|S_i\|\le C\) ([adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) 46, 58); \(C\eta\gamma_N\le\tfrac12\Rightarrow\)
\[
\|(1+S(U))^{-1}-(1+S(1))^{-1}\|\le2\gamma_N^2C\eta,\qquad |\Gamma''(U)-\Gamma''(1)|\le4N^4\dim_c\cdot C'\gamma_N^3\eta,\qquad |c_N(U)-c_N(1)|\le C''N^8\eta ;
\]
\(O(1)\) only for \(\eta\le cN^{-8}\); on Adm \(\|(DD^\dagger)^{-1}\|\) unbounded by (a). ∎

## 7. Transfer table

| donor | route | status |
|---|---|---|
| `fuel j 1` [Cn:11; Sd:13–27] | \(P_+D_{\rm free}\) | verbatim (T4(a)): donor \(M=1\) symbol is exact sign |
| `fuel_p` [Cn:15–18] | \(DD^\dagger=\tfrac12(1+S)\), free \((1+S)^{-1}=g\) | verbatim (T1(1),(3)) |
| `chill_mag` [Cn:56–67] | \(\omega+\kappa\ge\tfrac12\hat k^2\ge\tfrac2{\pi^2}\|k\|^2\) | verbatim, explicit |
| Tween `witness` [Rm:51–53] | pure gauge \(w(px_1)\), \(\sum\pi_1=0\) | verbatim (T1(8)) |
| `sunS` [Lt:73], `SnowH` [Dr:8–11] | T2(d), \(r=1/6\pi^2\) per Dirac | verbatim |
| `aureole` [Lt:51–72] via `rhub` | T2(c),(e): \(\|\Phi-F\|\le E_1\|k\|^{-2}\) | exact sign; finiteness proved, \(E_1\le8.63620\) certified |
| `pyrite` [Sh:20] | T3(b), exponent \(-2\) | redone |
| `campU` [Cg:54] | T3(a), \(B=56\pi^2\bar\omega\) | redone, explicit |
| `frosted` [Hp:12] (Even N, all antiperiodic, `More N`) | T3(c),(d): route BC, gauge = fermion lattice, \(N\ge32\) | redone; \(E\)'s certified, \(F_{\rm free}\le60.877\) |
| `sap`, `fossil`, `moisten`, `chillL`, `stormL`, `quake`, `levy` | closed forms + Taylor/Cauchy in \(q\) | not needed |
| `Foot`/`infrared` [Ta:13–20; Pl:11–12], \(M>1\) | blocked \(D'_m\) levels | open |
| `full` [Ee:41] | — | not addressed |
| uniformity in backgrounds | T5(b) constant Cartan; T5(a) fails at \(m=0\) on Adm | partial |

## Checks

Scripts `brute.py`, `dk.py`, `closed.py`, `sym.py`, `vec.py`, `climit.py`, `e1grid2.py`, `e1corner.py`, `refine2.py`, `consts.py`, `gradF2.py`, `zsum.py` (Claude scratch, not committed; max RSS 0.2 GB).
C1 (dense 1D-reduced \(4N\times4N\), 5-point FD, \(h=2\cdot10^{-3}\)): \(c_4=-0.009452480\), \(c_8=-0.0034132399\), \(c_{16}=0.0073500247\).
C2: matrix DK = brute to \(10^{-9}\) (\(N=4,8\)); \(|\sum\pi_1|/(N^4p^2)\approx10^{-17}\); closed forms vs matrix DK \(1.1\cdot10^{-15}\); sympy for \(\mathrm{tr}(\gamma_5E_2)\), \(\mathrm{tr}(S_aS_b)\).
C3 (route BC): \(N=8,16,32,64,128,256\): \(c_N=-0.0034132396,\ 0.0073500249,\ 0.0187643036,\ 0.0303935066,\ 0.0420816152,\ 0.0537831132\); \(c_N-r\log N=-0.0397611,-0.0398370,-0.0398540,-0.0398575\) (\(N\ge32\)). All antiperiodic \(N=8,\dots,128\): \(-0.0057524129,\ 0.0021215726,\ 0.0128723113,\ 0.0243572038,\ 0.0360105418\) (= [coupling_flow_and_extraction.md](coupling_flow_and_extraction.md) 58–64). Richardson slopes per \(\log2\): 0.0168907 (32,64,128), 0.0168881 (64,128,256); \(r=0.0168869\); increment ratios 4.47, 4.74; \(c_\infty=-0.0398587\).
C4 (40 digits): \((\lambda^4\Phi(\lambda x)-F(x))/\lambda^2\) constant to 5 digits for \(\lambda=10^{-2},10^{-3},10^{-4}\) (0.15003, −1.2799, 0.92595, −1.09025 in four directions).
C5 (Cauchy radius \(\le0.05\)): \(\sup|k|^2|\Phi-F|=8.6359=7\pi^2/8\) at \((\pi,0,0,0)\) (\(\Phi=0.875\)); 1.71 on \(|k|<0.1\); 5.36 at \((0,\pi,0,0)\), 3.70 at \((0,0,\pi,0)\).
C6: \(E_2\approx183.9\), \(E_2'\approx113.5\) (an earlier run with radius \(|k|/4\) hit branch points of \(\omega'\) near \(|\mathrm{Im}\,q|\approx0.7\); discarded). Underestimates: attained \(|k|^6\partial_q^4\varphi=-438.92\), \(\partial_q^4\varphi=-290.49\) ([coupling_flow_certified_constants.md](coupling_flow_certified_constants.md) §5–6).
C7: \(\max|t_2|/g=0.564\le3\), \(\max t_3/(g+g')=0.478\le2\) (\(4\cdot10^4\) points × 40 \((a,q)\)).
C8: \(|\nabla F|\) grid max 32.0 (from the polynomial \(|\nabla F|^2\) of T2(d)); \(|x|^4F\in[-8,4.5]\); \(\langle|x|^4F\rangle=2/3\).
C9: \(Z(4)=155.3585\), \(Z(5)=244.2095\) (2998 points), \(Z(6)=353.7741\).
Certification of \(E_1,E_2,E_2'\) and the symbolic proof of \(\Phi^c=F\): [coupling_flow_certified_constants.md](coupling_flow_certified_constants.md).
