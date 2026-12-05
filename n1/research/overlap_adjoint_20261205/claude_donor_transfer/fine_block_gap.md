# Physical fine-block gap: free bound, small-field perturbation, large-field status

Issue #305, route `adjoint_overlap`, C15 transfer: the open input isolated in [pfaffian_block_factorization.md](pfaffian_block_factorization.md) T1 (1.6). Human operator: Li Botao. Author: Claude subagent W4 (Anthropic); host check of the T1.2 polynomial identity (sympy, exact), \(\gamma(1/4)=4/19\), the \(P_3\) Neumann spectrum \(\{0,1,3\}\) and \(C_1\). Proposed for distinct non-Claude review; no gate claimed.

## Setting

Route: `measure_and_chiral.md` 25–28, 45–59; `spectral_mass.md` 21–26 (\(D=(1+\mathrm{chir}\,\mathrm{sgn}H)/2\)); [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) (\(K_\mu\), \(H_0=3-\sum K_\mu\), \(g(a)=a\sqrt{4-a^2}\), Lemma 2.1); `uv20_exact_blocking.md` 27–45 (cells \(3X+\{0,1,2\}^4\), tree transport, coefficient \(1/9\), \(QQ^\dagger=1\)), 61–63 (cells avoid the seam), 360–363; `gauge_weight.md` 22–45, 74–76.

\(A_U=D_U^\dagger D_U+\Pi_U\), \(\Pi_U=Q_U^\dagger Q_U\), \(\mu_s(U)=\lambda_{\min}(A_U)\) (physical map, \(s=1\)).

(F0) \(D=(1+V)/2\), \(V\) unitary ⇒ \(D^\dagger D=\mathrm{Re}D\), \(\|D\|\le1\). (F1) \(m\in[0,1]\): \(\|(D_m+Q^\dagger Q)^{-1}\|\le((1-m)\mu_s+m)^{-1}\le\mu_s^{-1}\). (F2) \(\mu_s(U^g)=\mu_s(U)\).

## Donor mechanism

`OpenAI-chiral-20261115@986dd35e`: fluctuation objects `ticketT`, `foal`, `wh`, `lake` [`YM/CF/Peaks/Coeur.lean:10-13`], exact flat-field algebra `illumine` [Coeur:51-59]; inverted quantity `chargeA` and `fire` [`YM/CF/Dial/Beet.lean:51-64`]; invertibility as \(\|X-1\|\le\tfrac12\) (`Joy` [`Dial/Bastion.lean:26-28`], `moist` [`Dial/Moose.lean:13-39`]) from vanishing at the flat vacuum plus analytic continuity (`pay_small` [`Dial/Stick.lean:35-40`]) on a neighbourhood of size \(e\) only asserted to exist (`Still` [`Dial/Dame.lean:12`]; `Gild` [`Dial/Press.lean:47-51`]). Large fields: flags, exact covers by forced activities [`Scree/Locus.lean:11-19`; `Scree/Brief.lean:36,64-71`]; `RelayZ.eligible` requires `JointB` smallness [Locus:76]. **The donor uses no spectral gap of a fluctuation operator and inverts only on small fields.**

## T1. Free field

**Theorem T1.** \(U=1\), all \(s>0\), \(L_\mu\in3\mathbb Z\), \(L_0\) even: \(\mu_s(1)\ge\min(4/19,s)\); the infimum over volumes is \(\le\tfrac14\) (numerically \(=\tfrac14\)).

Symbol: \(K_\mu(p)=\cos p_\mu-i\gamma_\mu\sin p_\mu\), \(t_\mu=\sin^2(p_\mu/2)\), \(T=\sum t_\mu\), \(b=-1+2T\), \(\omega^2=b^2+|S|^2\ge1\), \(D^\dagger D(p)=d(p)=\tfrac12(1+b/\omega)\).

T1.2: \(d\ge\gamma(T)\), \(\gamma(x)=4x/(4+3x)\): for \(T\le\tfrac12\), \(d\ge T\ge\gamma(T)\); for \(T\ge\tfrac12\), \(\omega^2\le3T^2+1\) and
\[
(2T-1)^2(3T+4)^2-(5T-4)^2(3T^2+1)=-3T^2(T-4)(13T-8)\ge0\quad(T\in[\tfrac45,4]).
\]
T1.3: \(X=T(p)\) satisfies \(\langle\psi,X\psi\rangle=\tfrac14\sum_{x,\mu}|\psi(x)-s_\mu(x)\psi(x+\hat\mu)|^2\ge\tfrac14\bigoplus_X\Delta_N\), \(\mathrm{spec}\,\Delta_N(P_3^{\square4})=\{\sum\lambda_\mu:\lambda_\mu\in\{0,1,3\}\}\), so \(X\ge\tfrac14(1-\Pi)\).
T1.4: \(\gamma\) operator monotone, \([D^\dagger D,X]=0\): \(A\ge\gamma(\tfrac14)(1-\Pi)+s\Pi=\tfrac4{19}(1-\Pi)+s\Pi\). ∎
T1.5: aliases \(p_k=q+2\pi k/3\), \(\hat w(p)=\prod_\mu(1-\tfrac43t_\mu)\); at \(q^*=(0,\pi/3,0,0)\), \(q'=(0,-\pi/3,0,0)\): \(d=\tfrac14\), \(w=\tfrac23\), \(f(q^*)\le\tfrac14\).
T1.6: constant abelian \(V=e^{i\alpha_\mu\sigma_3}\): \(\mu_s(V)\ge\min(4/19,s)\), \(H_V^2\ge1\).

## T2. Small-field perturbation

(L1) \(\|\mathrm{sgn}A-\mathrm{sgn}B\|\le\|A-B\|/\sqrt{ab}\) for \(A^2\ge a^2\), \(B^2\ge b^2\). (L2) Combes–Thomas: \(\|1_Z(H-it)^{-1}1_Y\|\le(2/r)e^{-\kappa d(Y,Z)}\), \(r=(g^2+t^2)^{1/2}\), \(4(e^\kappa-1)\le r/2\). (L3) \(\|\mathrm{sgn}H(x,y)\|\le\pi^{-1}J_1(g)q_g^{d-1}\), \(q_g=8/(8+g)\), \(J_1\le4+4\log((8+g)/g)\). (L4) transport bounds, \(\|\mathrm{Ad}A-\mathrm{Ad}B\|=g(\|A-B\|)\). (L5) \(\|(Q_{U^g}-Q_V)\psi\|\le\sqrt{56/3}\,\varepsilon\|\psi\|\) on a cell.

**T2.1.** \(U\in\mathrm{Adm}\), gauge \(g\), constant abelian \(V\), \(\varepsilon=\max_\ell\|\mathrm{Ad}U^g(\ell)-\mathrm{Ad}V(\ell)\|\): \(\mu_s(U)\ge\tfrac4{19}-C_1\varepsilon\), \(C_1=2^{9/4}+2\sqrt{56/3}=13.3978\).

**T2.2 (local).** If \(\|\mathrm{Ad}U^g(\ell)-\mathrm{Ad}V(\ell)\|\le\varepsilon\) on \(B^{+R}\): \(\langle\phi,A_U\phi\rangle\ge(\tfrac4{19}-C_1\varepsilon-C_2e^{-\kappa_0R})\|\phi\|^2\) for \(\mathrm{supp}\,\phi\subset B\), \(C_2=2^{17/4}\), \(\kappa_0=\log\tfrac98\).

**T2.3 (IMS decoupling).** Cell-constant partition \(\chi_j\) of width \(w_c\), \(\sum_j\chi_j^2=1\), \([\chi_j,\Pi_U]=0\); \(A_U=\sum\chi_jA_U\chi_j+E\), \(\|E\|\le C_3w_c^{-2}\), \(C_3=(3\pi^2/16)M_2\), \(M_2=\sup_x\sum_yd^2\|\mathrm{sgn}H(x,y)\|\); \(C_3\le1.08\times10^9\) for \(\max\|1-U_p\|\le3\times10^{-4}\).

**T2.4 (gauge fixing).** Non-wrapping box of side \(n\) with \(\|1-U_p\|\le\eta\): \(V=1\), \(\varepsilon\le6n\eta\). Slab \(\mathbb Z_{L_0}\times[0,n-1]^3\): \(V=(R_0,1,1,1)\), \(\varepsilon\le6nL_0\eta\).

**T2.5 (assembly).** \(\|1-U_p\|\le\eta\le3\times10^{-4}\), \(n=12w_c+2R\), \(L_i>n\):
\[
\mu_s(U)\ge\tfrac4{19}-6C_1n\,n_0\,\eta-C_2e^{-\kappa_0R}-C_3w_c^{-2},\qquad n_0=1\ (L_0>n),\ n_0=L_0\ \text{otherwise}.
\]
Instances: \((w_c,R)=(282467,160)\), \(\eta\le10^{-10}\), \(L_0>n\): \(\mu_s\ge0.1697\); \((174916,148)\), \(\eta\le10^{-16}\), any \(L_0\): \(\mu_s\ge0.1398\); hence \(\|(D_m+Q^\dagger Q)^{-1}\|\le5.9\) (resp. \(7.2\)) for \(m\in[0,1]\). Localized form holds for \(\langle\psi,A_U\psi\rangle\) when every \(\chi_j\psi\ne0\) satisfies the box or slab hypothesis.

## T3. Large-field blocks

Not covered: plaquettes with \(\eta_*<\|1-U_p\|\le1/120\); spatial periods \(L_i\le n\). Missing uniform statement (\(G_{LF}\)): \(\inf_{\mathrm{supp}\phi\subset B}\langle\phi,A_U\phi\rangle/\|\phi\|^2\ge c_1>0\) for all \(U\in\mathrm{Adm}\). Numerically rough fields give \(\mu_s\approx0.77\). Update: for the physical first step (\(s=1\)) the reviewer's calculation in [`overlap334-gap-review.md`](../overlap334-gap-review.md) (Codex) gives \(c_1=\tfrac1{156}\) on all of Adm (distinct review [distinct_review_first_step_gap.md](distinct_review_first_step_gap.md): pass with qualification) (tree-frame internal chords \((6,4,2,0)e\), \(e\le\tfrac1{60}\); polar identity [`plaquette_low_mode_count.md`](../plaquette_low_mode_count.md) (3)); earlier all-field inverse bound 29241 under C01. T3(a)–(e) below remain the route without (\(G_{LF}\)); T2.5 constants apply only to the covered boxes, slabs and admitted spatial periods.

The donor needs no gap there. Route analogue without (\(G_{LF}\)): \(F=\{p:\|1-U_p\|>\eta_*\}\), \(F_+\) the cells within distance \(n\) of \(F\), \(S=\Lambda\setminus F_+\):
(a) \(\mathrm{Re}(1_SL1_S)\ge(1-m)\mu_S+m\), \(\mu_S\ge0.1398\);
(b) Lemma S in order \((S,F_+)\): \(\mathrm{Pf}(CL)=\pm\mathrm{Pf}(CL_{SS})\mathrm{Pf}(W)\), \(\|W\|\le2+4/\mu_S\);
(c) Hadamard: \(|\mathrm{Pf}\,W_{II}|\le\|W\|^{|I|/2}\), so \(|\mathrm{Pf}\,W|\le(2+4/\mu_S)^{6|F_+|}\), no inverse on \(F_+\);
(d) \(W_\beta(U)/W_\beta(1)\le e^{-(\beta/2)\|1-U\|^2}\); sufficient: \((\beta/2)\eta_*^2>6(2n+1)^4\log(2+4/\mu_S)+\) (cover entropy);
(e) still required: flag and exact-cover bookkeeping across steps, locality of \((CL_{SS})^{-1}\), the coarse coupling kept polynomial, the explicit entropy in (d).

The thresholds of T2.5 (\(\eta\le10^{-10}\)) are far below the route's per-step small-field scale; at the first step this is superseded by the all-collar \(c_1=\tfrac1{156}\) above.

## Checks

Scripts in Claude scratch (not committed). Position space vs Fourier at \(U=1\): \((6,3,3,3)\) \(0.413238633100\), \((6,6,3,3)\) \(0.328138115333\); Fourier minima \(0.27091\) \((12,6,6,6)\), \(0.25942\) \((18^4)\), \(0.25341\) \((30^4)\); global minimum of \(f\) \(0.24999999999999925\) at \(q=(\pi/3,0,0,0)\); \(\min(d-\gamma(T))\ge1.5\times10^{-5}\) over \(3\times10^6\) points; adjoint \((6,3,3,3)\) constant abelian fields \(\mu_s\in\{0.2537,0.3765,0.2855,0.4132\}\); near-identity perturbations \(|\Delta\mu_s|\le C_1\varepsilon\); gauge covariance to \(1.9\times10^{-15}\); rough Haar fields \(\mu_s=0.773\)–\(0.775\). These finite checks do not replace the proofs.
