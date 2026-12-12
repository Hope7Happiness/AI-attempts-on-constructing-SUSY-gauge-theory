# Certified Safe region for the blocked `art_3`

Issue #305, route `adjoint_overlap`, C15 row `painter`. Author: Claude subagent W11 (Anthropic); host re-check of Lemma 1.1, Lemma 1.3's convolution step, the T6 identity (random GW instance, \(10^{-15}\)), Theorem 3.1, T4 and T5 arithmetic. Proposed for distinct non-Claude review; no gate claimed. Sources: [BAS] [blocked_art_safe.md](blocked_art_safe.md), [AGSL] [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md), [Rv] [`overlap334-gap-review.md`](../overlap334-gap-review.md) ("The actual first-step form").

## Setting

\(b=3\), \(\theta=\tfrac12\), \(l\in\{-1,0,1\}^4\), \(t_l=(p+2\pi l)/3\):
\[
k=3-\textstyle\sum_\mu\cos t_\mu,\quad s=(\sin t_\mu)_\mu,\quad S=s\cdot s,\quad h=k^2+S,\quad \omega=\sqrt h,\quad w_l=\prod_\mu\big(\tfrac{1+2\cos t_{l\mu}}3\big)^2,
\]
\[
v=\theta\sum_lw_l\frac{s_l}{\omega_l+k_l},\qquad \varepsilon=\mathrm{chir}\frac{(1-v^2)+2i\slashed v}{1+v^2},\qquad E(z)=\int_{T^4}\varepsilon(p)e^{-ipz}\tfrac{d^4p}{(2\pi)^4},
\]
\[
T_o^z=T'^{z_{o1}}_{o1}\cdots T'^{z_{o4}}_{o4},\quad X_o=\sum_zE(z)\otimes T_o^z,\quad \mathrm{art}_3(V)=\langle X_o\rangle:=\tfrac1{24}\sum_oX_o,\quad e=g(\max_P\|1-V_P\|),\quad g(a)=a\sqrt{4-a^2},
\]
\[
m_0=\sum\|E\|,\quad m_1=\sum\|E\||z_0|,\quad M_2=\sum\|E\|\sigma_2(|z|),\quad
K_1=\tfrac12\sum_{z_1,z_2}\|E(z_1)E(z_2)\|\sum_{\mu\ne\nu}|z_{1\nu}||z_{2\mu}|\ \le 6m_1^2 .
\]

## T1. Second-order identity

**Lemma 1.1.**
\[
\mathrm{art}_3^2-1=\langle X_o^2-1\rangle-\langle(X_o-\mathrm{art}_3)^2\rangle .
\]
\[
\langle(X_o-\mathrm{art}_3)^2\rangle=\langle X_o^2\rangle-\langle X_o\rangle\mathrm{art}_3-\mathrm{art}_3\langle X_o\rangle+\mathrm{art}_3^2=\langle X_o^2\rangle-\mathrm{art}_3^2 .\ ∎
\]

**Lemma 1.2.** \(\|X_o-\mathrm{art}_3\|\le\tfrac12M_2e\).
\[
\|X_o-\mathrm{art}_3\|\le\langle\|X_o-X_{o'}\|\rangle_{o'}\le e\sum_z\|E(z)\|\langle\mathrm{inv}_{o,o'}(z)\rangle_{o'}=e\sum_z\|E(z)\|\tfrac12\sigma_2(|z|)\qquad\text{(BAS Lemma 2.5).}\ ∎
\]

**Lemma 1.3.** \(\langle\|X_o^2-1\|\rangle\le K_1e\).
\(\varepsilon^2=1\Rightarrow\sum_{z_1+z_2=z}E(z_1)E(z_2)=\delta_{z0}1\) (absolutely convergent, T2(c)):
\[
X_o^2-1=\sum_{z_1,z_2}E(z_1)E(z_2)\otimes\big(T_o^{z_1}T_o^{z_2}-T_o^{z_1+z_2}\big),
\]
\[
\|T_o^{z_1}T_o^{z_2}-T_o^{z_1+z_2}\|\le e\,\mathrm{cross}_o(z_1,z_2),\quad
\mathrm{cross}_o=\sum_{\mu<_o\nu}|z_{1\nu}||z_{2\mu}|,\quad
\langle\mathrm{cross}_o\rangle=\tfrac12\sum_{\mu\ne\nu}|z_{1\nu}||z_{2\mu}|\qquad\text{(BAS Lemmas 2.4, 2.5).}\ ∎
\]

**Theorem 1.4.** For every coarse \(V\):
\[
\|\mathrm{art}_3(V)^2-1\|\le K_1e+\tfrac14M_2^2e^2 .
\]
(BAS T2(b): \(K_3e\), \(K_3=\tfrac12m_0M_2+6m_1^2\); the term \(\tfrac12m_0M_2e\) is absent here.)

## T2. Certified constants

**(a)** \(\Gamma_0=\mathrm{chir}\), \(\Gamma_\mu=i\,\mathrm{chir}\,\gamma_\mu\), \(\Gamma_a=\Gamma_a^*\), \(\{\Gamma_a,\Gamma_b\}=2\delta_{ab}\):
\[
\Big\|\sum_ac_a\Gamma_a\Big\|\le|\mathrm{Re}\,c|+|\mathrm{Im}\,c|=:n(c),\qquad c\in\mathbb C^5 .
\]
\(\varepsilon=\alpha\Gamma_0+\beta\cdot\Gamma\); on \(\mathbb R^4\): \(\alpha,\beta\) real, \(\alpha\) even, \(\beta\) odd \(\Rightarrow\hat\alpha\in\mathbb R\), \(\hat\beta\in i\mathbb R^4\),
\[
\|E(z)\|=|\hat\alpha(z)|+|\hat\beta(z)|=n(\hat c(z)).
\]

**(b)** At \(t_0=p/3\):
\[
a=w_0(\omega_0-k_0),\quad r=\sum_{l\ne0}\frac{w_ls_l}{\omega_l+k_l},\quad N=as_0+S_0r,\quad \tilde N=a^2+2a\,s_0\!\cdot r+S_0\,r\!\cdot r ;
\]
\(\omega_0^2-k_0^2=S_0\):
\[
v=\theta N/S_0,\quad v^2=\theta^2\tilde N/S_0\ \Rightarrow\ \alpha=\frac{S_0-\theta^2\tilde N}{S_0+\theta^2\tilde N},\quad \beta=\frac{2\theta N}{S_0+\theta^2\tilde N}.
\]
\(F=(\alpha,\beta)\) holomorphic on \(\{\mathrm{Re}\,h_l>0\ \forall l;\ \omega_l+k_l\ne0\ (l\ne0);\ S_0+\theta^2\tilde N\ne0\}\); \(F=\varepsilon\) on \(\mathbb R^4\); \(F(p+2\pi e_\mu)=F(p)\) near the real faces; permutations act on \(\beta\), \(p_\mu\to-p_\mu\) sends \(\beta_\mu\to-\beta_\mu\); \(n\) invariant.

**(c)** \(\kappa=(1.2,0.4,0.4,0.4)\), \(F\) holomorphic near \(\mathcal T=\{p+i\tau\kappa:\tau\in[0,1]\}\), \(\sigma_\mu=-\mathrm{sgn}\,z_\mu\):
\[
\frac d{d\tau}\int_{T^4}F(p+i\tau\sigma\kappa)e^{-i(p+i\tau\sigma\kappa)\cdot z}d^4p=0
\ \Rightarrow\ \|E(z)\|\le M\min_m e^{-1.2|z_m|-0.4\sum_{n\ne m}|z_n|},\qquad M=\sup_{\mathrm{Re}\,p}n\big(F(p+i\kappa)\big)\le100\ \text{((f))}.
\]

**(d)** \(p_n=(2n+1-N)\pi/N\), \(N=32\):
\[
E_N(z)=N^{-4}\sum_n\varepsilon(p_n)e^{-ip_n\cdot z}=\sum_{k\in\mathbb Z^4}(-1)^{\sum k}E(z+Nk),
\]
\[
\|E_N(z)-E(z)\|\le100\sum_mf_{1.2}(z_m)\prod_{n\ne m}g_{0.4}(z_n),\quad f_\kappa(x)=\frac{2\cosh(\kappa x)e^{-\kappa N}}{1-e^{-\kappa N}},\quad g_\kappa=e^{-\kappa|x|}+f_\kappa ;
\]
alias \(\le1.38\times10^{-7}\) on \(|z|_\infty\le15\); interval radius of \(\varepsilon(p_n)\) \(\le8.9\times10^{-13}\); FFT of midpoints, per-component error \(\le\bar r_a+2\times10^{-13}\); \(U(z)=n(\tilde E(z))+\mathrm{alias}(z)+1.5\times10^{-12}\) on the box, (c) outside (factorized 1D sums, union over \(|z_m|\ge16\)).

**(e)** \(M=100\), pair ball \(|z_i|_1\le10\):

| | certified upper bound | BAS (numerical) |
|---|---|---|
| \(m_0\) | 7.553504 | 7.5526 |
| \(m_1\) | 4.219876 | 4.2147 |
| \(M_2\) | 18.051969 | 17.932 |
| \(\sum\|E\||z|_1\) | 16.879503 | |
| \(K_1\) | 81.1088 | (\(6m_1^2\le106.844\)) |
| \(\tfrac14M_2^2\) | 81.4684 | |
| \(K_3\) | | 174.30 |

\(K_1\le79.3196+1.7892\): ball part \(\|E_1E_2\|\le\|\tilde E_1\tilde E_2\|(1+10^{-12})+10^{-15}+\eta_1n_2+n_1\eta_2+\eta_1\eta_2\) over \(8361^2\) pairs; remainder \(\tfrac12\sum_{\mu\ne\nu}(m^{\rm out}_{1\nu}m_{1\mu}+m_{1\nu}m^{\rm out}_{1\mu})\), \(m^{\rm out}_1\le0.035332\).

**(f)** Boxes \(\mathrm{Re}\,p\in[-\pi,\pi]^4\), side \(2\pi/32\), \(j_1\le j_2\le j_3\), widened by \(10^{-13}\); IEEE double with outward rounding on \(+,-,\times,\div,\sqrt{}\); sin, cos, sinh, cosh, exp from libm widened by \(2\times10^{-15}\) relative \(+10^{-15}\) absolute; principal \(\sqrt h\) only where \(\mathrm{Re}\,h>0\) is enclosed. Naive interval form; on failure
\[
q(B)\subset q(c)+\sum_\mu\partial_\mu q(B)[-h_\mu,h_\mu]+\Big(\sum_\mu i\kappa_\mu\partial_\mu q(B)\Big)[-h_\tau,h_\tau]
\]
(forward-mode interval derivatives); on a second failure 16-fold bisection (and halving in \(\tau\)). End slice \(\tau=1\): 191488 boxes, complete at depth 2, 514558 accepted, \(\max n(F)\le99.9991\). Tube \(\tau\in[0,1]\) (10 slabs, holomorphy conditions only): 1914880 boxes, complete at depth 3, 5242792 accepted.

**(g) Assumptions.** libm sin, cos, exp, sinh, cosh within 1 ulp; FFT over \(2^{20}\) points with \(|\alpha|,|\beta_\mu|\le1\): error \(\le2\times10^{-13}\) per coefficient; LAPACK 2-norm of \(4\times4\) products: relative error \(<10^{-12}\).

## T3. Safe region

**Theorem 3.1.** \(\max_P\|1-V_P\|\le a_3=1/327\):
\[
e\le g(1/327)=6.11620\times10^{-3},\qquad \|\mathrm{art}_3(V)^2-1\|\le81.1088\,e+81.4684\,e^2\le0.499126<\tfrac12,
\]
\(\mathrm{Safe}(\mathrm{art}_3(V))\) (buysafe), \(\|\mathrm{art}_3(V)\|\le\sqrt{3/2}\). Threshold \(e_*=6.1268\times10^{-3}\), \(g^{-1}(e_*)=3.0634\times10^{-3}\). Fine: \(\max_p\|1-U_p\|\le1/2943\Rightarrow\|1-V_P\|\le9/2943=1/327\). \(3/40=24.5\,a_3\), \(g(3/40)=0.149894=24.47\,e_*\) (BAS, uncertified: \(e_*=2.869\times10^{-3}\), fine \(1/6275\), factor 52.3).

Safe\(_\nu\): \(a\le1/327\), \(\delta(a)=81.1088\,g(a)+81.4684\,g(a)^2\):
\[
\|\mathrm{art}_3\|\le\sqrt{1+\delta}=:M,\qquad \mathrm{art}_3^2\ge1-\delta=:\nu,\qquad M\le16,\qquad M^2+\nu=2\le512,
\]
\[
\sigma(\mathrm{slack}\,\mathrm{art}_3)\subset\big[1-\tfrac{1+\delta}{256},\,1-\tfrac{1-\delta}{256}\big].
\]

All of Adm (\(\|1-V_P\|\le3/40\), \(e=0.149894\)):
\[
\tfrac14M_2^2e^2=1.8305>\tfrac12 ;
\]
both Lemma 1.2 and \(K_1\) must be replaced; without the second-order term the requirement is \(K_1\le3.336\). Numerical (BAS Checks): \(\|\mathrm{art}_3^2-1\|/e\le0.98\), \(\|\mathrm{art}_3^2-1\|\le0.166\) at \(3/40\). \(\ell^1\) pair class (numerical, \(R=3\)): signed linearized coefficient 17.0, constant-field Schur coefficient 14.0, both \(>3.336\).

## T4. Complex slack

\(\|x-\mathrm{profile}_V\|_\infty<\rho\), \(V\) as in Theorem 3.1: \(\|x_h\|\le1+\rho\), \(\|x_h-u_h\|<\rho\),
\[
\Big\|\prod_{k=1}^nx_k-\prod_{k=1}^nu_k\Big\|\le\sum_{k=1}^n(1+\rho)^{k-1}\rho=(1+\rho)^n-1 .
\]
\(\mathrm{art}_3(x)-\mathrm{art}_3(V)=[\mathrm{reserveP}(x)-\mathrm{reserveP}(V)]+[\mathrm{reserveP}(\mathrm{ice}\,x)-\mathrm{reserveP}(\mathrm{ice}\,V)]^*\), \(\widehat{\mathrm{bar}}(z)=\tfrac12(\delta_{z0}+E(z))\):
\[
\|\mathrm{art}_3(x)-\mathrm{art}_3(V)\|\le\Delta(\rho):=\sum_z\|E(z)\|\big((1+\rho)^{|z|_1}-1\big).
\]
\(\mathrm{slack}(A+D)=\mathrm{slack}A-(AD+DA+D^2)/256\):
\[
\|\mathrm{slack}\,\mathrm{art}_3(x)\|\le1-\frac{2-(\sqrt{1+\delta}+\Delta(\rho))^2}{256}<1\iff\Delta(\rho)<\sqrt2-\sqrt{1+\delta}.
\]
\(\Delta(0.010)\le0.171681\), \(\Delta(0.011)\le0.189027<\sqrt2-\sqrt{3/2}=0.189469\):
\[
\rho=0.011,\qquad \|\mathrm{slack}\,\mathrm{art}_3(x)\|\le1-4.879\times10^{-6}
\]
(sufficient radius; AGSL T2(b) / [Rv]: \(H\) radius \(\le\sqrt2/8\)).

## T5. Locality of \(\mathrm{funde}_3=\mathrm{projector}(\mathrm{art}_3)\)

\(s_\pm=\sqrt{1\pm\delta}\), \(c=(s_-+s_+)/2\), \(\Gamma=\{|\lambda-c|=c\}\): \(\mathrm{dist}(\Gamma,\mathrm{spec})\ge d_\Gamma=s_-\), \(|\Gamma|=2\pi c\). \(f\) 1-Lipschitz in \(d_1\): \(\|e^{\kappa f}T_o^ze^{-\kappa f}-T_o^z\|\le e^{\kappa|z|_1}-1\) (AGSL Lemma 1.1):
\[
\|\mathrm{art}_3^{(\kappa)}-\mathrm{art}_3\|\le N(\kappa):=\sum\|E\|(e^{\kappa|z|_1}-1),\qquad \|(\lambda-\mathrm{art}_3^{(\kappa)})^{-1}\|\le(d_\Gamma-N(\kappa))^{-1},
\]
\[
\|\mathrm{funde}_3(y,y')\|\le\frac{c}{d_\Gamma-N(\kappa)}e^{-\kappa d_1(y,y')}\quad(f=d_1(\cdot,y')).
\]
\(\delta=\tfrac12\): \(c=\frac{1+\sqrt3}{2\sqrt2}\), \(d_\Gamma=2^{-1/2}\); \(N(0.02)\le0.350773<d_\Gamma/2=0.353553\):
\[
\|\mathrm{funde}_3(y,y')\|\le(1+\sqrt3)e^{-0.02\,d_1(y,y')}\qquad(\text{BAS numerical }\kappa=0.0202).
\]
Field dependence: \(U,V\) in the Theorem 3.1 region, \(U=V\) on \(B(y,r)\); \((\mathrm{art}_U-\mathrm{art}_V)(w,w+z)=0\) unless \(d_1(y,w)+|z|_1>r\), norm \(\le2\|E(z)\|\);
\[
\mathrm{funde}_U-\mathrm{funde}_V=(2\pi i)^{-1}\oint R_U(\mathrm{art}_U-\mathrm{art}_V)R_V\,d\lambda,\qquad 1_{d+|z|>r}\le e^{\frac\kappa2(d+|z|_1-r)},
\]
\[
\|(\mathrm{funde}_U-\mathrm{funde}_V)(y,y')\|\le\frac{2c\,S(\kappa/2)\tilde N(\kappa/2)}{d_\Gamma(d_\Gamma-N(\kappa))}e^{-\kappa r/2},\qquad S(a)=\coth(a/2)^4,\quad \tilde N(a)=\sum\|E\|e^{a|z|_1};
\]
\(\kappa=0.02\), \(\tilde N(0.01)\le7.725372\):
\[
\le2\sqrt2(1+\sqrt3)\coth(0.005)^4\cdot7.725372\,e^{-0.01r}\le9.56\times10^{10}e^{-0.01r}.
\]

## T6. Exact blocked involution on all fine Adm ([Rv] first-step form)

[Rv] on fine Adm: \(D^*D+Q^*Q\ge1/156\), \(\mathrm{Re}(D_m+Q^*Q)\ge m+(1-m)/156\), \(\mathrm{Re}\,D_m^{-1}\ge1\), \(D'^{-1}=1+QD_m^{-1}Q^*\), \(\|D'\|\le\tfrac12\). \(G=(D+P)^{-1}\), \(P=Q^*Q\), \(QQ^*=1\), \(D'=1-QGQ^*\); \(DG=1-PG\):
\[
(1-P)DGQ^*=(1-P)Q^*-(1-P)PGQ^*=0,
\]
\[
D'+D'^*-4D'^*D'=QG^*\big[-2(D+P)^*(D+P)+3(D+P+(D+P)^*)-4P\big]GQ^*=QG^*(D+D^*-2D^*D)GQ^* .
\]
\(D+D^*=2D^*D\) (half-normalized overlap) \(\Rightarrow D'+D'^*=4D'^*D'\) on all fine Adm (invertibility of \(D\) not used). \(\mathrm{chir}\,D'\,\mathrm{chir}=D'^*\); \(\varepsilon'(U):=\mathrm{chir}(4D'(U)-1)\):
\[
\varepsilon'^*=\varepsilon',\qquad \varepsilon'^2=(4D'^*-1)(4D'-1)=1 .
\]
\(\varepsilon'(1)=\mathrm{chir}(2\hat D_3'-1)=\varepsilon_3\), \(\hat D'_3=(1+s_3)D'=2D'\) (BAS Lemma 2.2(a)); \(\mathrm{Safe}(\varepsilon'(U))\) on all fine Adm with \(\|\varepsilon'^2-1\|=0\); on any fine complex domain with \(D(x)+P\) invertible and convergent polarity series, \(\varepsilon'(x)^2=1\) (identity theorem), \(\mathrm{slack}\,\varepsilon'(x)=\tfrac{255}{256}\); no radius derived.
\(\varepsilon'\) depends on all fine links inside each block; donor `reserveP` [Gd:35] is a fixed kernel tensored with coarse transport, holomorphic in coarse \(x\). No bound on \(\|\mathrm{art}_3(V)-\varepsilon'(U)\|\) is derived. \(\mathrm{reserveP}:=\tfrac12(1+\varepsilon'(U))\) is a route change: Safe exact; fine-link holomorphy and locality of \(D'\) then need proofs.

## Approaches

(A) \(\|\sum_zc(z)\otimes\Theta_z\|\) bounded only through \(\sum_z\|c(z)\|\); no sup-norm symbol bound; no finite-range \(H_3(V)\) with \(\mathrm{sign}\,H_3(1)=\varepsilon_3\). (B) T1–T3: \(174.30\) (numerical) \(\to81.1088+81.4684\,e\) (certified). (C) T6.

## Checks

\(F\) vs BAS \(\varepsilon_3\) at real \(p\): \(2\times10^{-15}\); interval enclosures contain float values. Mean-value overestimation (box width 0.049): median 1.18, max 1.90. Float \(\sup n(F)\) at \(\tau=1\): about 13. \(2\times10^6\) random tube points: \(\mathrm{Re}\,h_l\ge0.61\), \(|\omega_l+k_l|\ge0.38\), \(|S_0+\theta^2\tilde N|\ge0.23\). \(K_1\) upper bound for ball radius \(R=6,8,10\): 85.725 (provisional \(M=60\)), 82.083, 81.109. Scripts `ivl.py`, `ivlad.py`, `cert_grid.py`, `cert_hyb.py`, `cert_sums2.py` and outputs `hyb_end.out`, `hyb_tube.out`, `sums_M100_R10.out` (Claude scratch, not committed; peak 250 MB). These finite checks do not replace the proofs.
