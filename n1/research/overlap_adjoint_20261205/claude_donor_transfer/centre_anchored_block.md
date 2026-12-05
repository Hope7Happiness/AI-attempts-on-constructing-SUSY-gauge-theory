# Centre-anchored block: exact hyperoctahedral, translation and charge covariance with the exact one-step structure

Issue #305, route `adjoint_overlap`, C15 transfer row "symmetry laws" (point group). Human operator: Li Botao. Author: Claude subagent W16 (Anthropic); host re-check of \(\gamma(\tfrac1{60})\), \(c''\), the kernel margin, steps (7.1)–(7.5), the nesting shift \(a_j\) and the donor boundary condition in (L6'). Proposed for distinct non-Claude review; no gate claimed.

## 0. Setting

Route: [uv] `uv20_exact_blocking.md`, [nm] `uv20_joint_density_norm.md`, [ra] `review20_acceptance.md`, [gr] `overlap334-gap-review.md`, [mc] `measure_and_chiral.md`, [pl] `plaquette_low_mode_count.md`, [e01] `e01_symmetry_audit.md`, [os] [one_step_identity.md](one_step_identity.md), [ag] [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md), [pb] [pfaffian_block_factorization.md](pfaffian_block_factorization.md), [fb] [fine_block_gap.md](fine_block_gap.md). Donor `OpenAI-chiral-20261115@986dd35e`: [Cv] `YM/CF/Ione/Cover.lean`, [Pi] `YM/CF/Spire/Pianos.lean`, [Eg] `YM/CF/Spire/Eager.lean`, [Br] `YM/CF/Scree/Brief.lean`, [Lo] `YM/CF/Scree/Locus.lean`, [Co] `YM/CF/Vp929/Budget/Correction.lean`.

\(\Lambda=\prod_\mu\mathbb Z_{L_\mu}\), \(L_\mu=3L^c_\mu\), axis 4 temporal; gluino antiperiodic in time, periodic in space, links periodic [mc 25–26]; \((T_\mu\psi)(x)=s_\mu(x)(1_4\otimes\mathrm{Ad}\,U(x,\mu))\psi(x+\hat\mu)\) [ag 12]. \(\mathrm{Adm}=\{\|1-U_p\|\le\frac1{120}\ \forall p\}\) [ag 9]; \(e:=\max_f\|1-\mathrm{Ad}\,U_f\|\le g(\tfrac1{120})=\tfrac{\sqrt{57599}}{14400}<\tfrac1{60}\) on Adm [ag 38, 50].

\(\mathbb 1=(1,1,1,1)\); cells \(\Lambda_X=3X+\{0,1,2\}^4=c_X+\{-1,0,1\}^4\), \(c_X=3X+\mathbb 1\) [uv 33]. For \(x\in\Lambda_X\): \(o=x-c_X\), \(J(x)=\{\mu:o_\mu\ne0\}\), \(d(x)=|J(x)|\); \(\#\{x:d=0,1,2,3,4\}=1,8,24,32,16\).

Path \(p=(y_0,\dots,y_n)\): \(T_p=A_n\cdots A_1\), \(A_k=\mathrm{Ad}\,U(y_k,\mu)\) if \(y_{k-1}=y_k+\hat\mu\), \(A_k=\mathrm{Ad}\,U(y_{k-1},\mu)^T\) if \(y_k=y_{k-1}+\hat\mu\); \(T_p:\) fibre at \(y_0\to\) fibre at \(y_n\); \(T_p(U^h)=\mathrm{Ad}\,h(y_n)\,T_p(U)\,\mathrm{Ad}\,h(y_0)^T\), \(U^h_{(x,\mu)}=h(x)U_{(x,\mu)}h(x+\hat\mu)^{-1}\).

For a bijection \(\pi:\{1,\dots,d\}\to J(x)\): \(p_\pi(x)\) = path from \(x\) with steps \(-o_{\pi(1)}\widehat{\pi(1)},\dots,-o_{\pi(d)}\widehat{\pi(d)}\). The \(d!\) paths \(p_\pi(x)\) are all shortest paths \(x\to c_X\); each lies in the box spanned by \(x,c_X\), \(\subset\Lambda_X\).

## 1. The block

**D1 (gauge).** \(\ell(X,\mu)=\big((c_X,\mu),(c_X+\hat\mu,\mu),(c_X+2\hat\mu,\mu)\big)\);
\[
\Phi'(U)_{(X,\mu)}=U_{(c_X,\mu)}U_{(c_X+\hat\mu,\mu)}U_{(c_X+2\hat\mu,\mu)}=\Phi(\tau^*_{\mathbb 1}U)_{(X,\mu)},\qquad(\tau^*_aU)_{(x,\mu)}=U_{(x+a,\mu)},
\]
\(\Phi\) the uv20 step [os 15]. Solved link \(s(X,\mu)=(c_X+\hat\mu,\mu)\): the unique link of \(\ell(X,\mu)\) from \(\Lambda_X\) to \(\Lambda_{X+\hat\mu}\) (the uv20 solved link \((3X+2\hat\mu,\mu)\) [uv 66–71] is likewise the crossing link of its line).

**D2 (fermion).**
\[
\bar T_x=\frac1{d(x)!}\sum_\pi T_{p_\pi(x)},\qquad
(Q'\psi)(X)=\frac19\sum_{x\in\Lambda_X}(1_4\otimes\bar T_x)\psi(x),
\]
\[
A_X=\frac1{81}\sum_{x\in\Lambda_X}\bar T_x\bar T_x^T\quad(Q'Q'^\dagger=\oplus_X1_4\otimes A_X),\qquad
(Q''\psi)(X)=\frac19\sum_{x\in\Lambda_X}(1_4\otimes A_X^{-1/2}\bar T_x)\psi(x)=\big((Q'Q'^\dagger)^{-1/2}Q'\psi\big)(X).
\]

**D3 (group).** \(\mathfrak A=\{g(x)=Rx+a:\ R\in B_4,\ a\in\mathbb Z^4,\ a\equiv\mathbb 1-R\mathbb 1\ (\mathrm{mod}\ 3),\ L_{\rho(\mu)}=L_\mu\}\), \(\rho\) the axis permutation of \(R\); \(\hat g(X)=RX+b\), \(b=(a-\mathbb 1+R\mathbb 1)/3\). Then \(g(c_X)=c_{\hat gX}\), \(g(\Lambda_X)=\Lambda_{\hat gX}\), \(g\mapsto\hat g\) is a bijection onto the coarse maps \(X\mapsto RX+b\). Reflections \(x_\mu\mapsto3c+2-x_\mu\): \(c=2X_0\) fixes \(c_{X_0}\); \(c=2X_0+1\) fixes the face between \(\Lambda_{X_0},\Lambda_{X_0+\hat\mu}\).
Links: \((\sigma_gU)_{(g(x),\nu)}=U_{(x,\mu)}\) if \(R\hat\mu=\hat\nu\); \((\sigma_gU)_{(g(x)-\hat\nu,\nu)}=U_{(x,\mu)}^{-1}\) if \(R\hat\mu=-\hat\nu\); hence \(T_{g\circ p}(\sigma_gU)=T_p(U)\). Same for \(\hat\sigma_{\hat g}\) on coarse links.
Fermions (\(R\hat e_4=\pm\hat e_4\)): \((M_g\psi)(g(x))=\varsigma_g(x)(S_R\otimes1_3)\psi(x)\), \(\varsigma_g(x)=(-1)^{\lfloor(Rx+a)_4/L_4\rfloor}\) for \(0\le x_4<L_4\); \(\hat M_{\hat g}\) with \(\hat\varsigma_{\hat g}(X)=(-1)^{\lfloor(RX+b)_4/L^c_4\rfloor}\) and the same \(S_R\). Charge conjugation: \(\bar U=\varepsilon U\varepsilon^{-1}\), \(\varepsilon=i\sigma_2\) [os 54 (K6)].

## 2. Exact covariance

**Lemma 1 (cell signs).** \(\varsigma_g(x)=\hat\varsigma_{\hat g}(X)\) for \(x\in\Lambda_X\).
\[
(Rx+a)_4=3Y+s,\quad Y=(RX+b)_4,\quad s=1\pm o_4\in\{0,1,2\}\ \Rightarrow\ \Big\lfloor\frac{3Y+s}{3L^c_4}\Big\rfloor=\Big\lfloor\frac{Y}{L^c_4}\Big\rfloor.
\]
Temporal reflection \(x_4\mapsto3c+2-x_4\), \(0\le c<L^c_4\): \(\varsigma=-1\iff x_4\ge3c+3\iff X_4\ge c+1\iff\hat\varsigma=-1\); \(c=L^c_4-1\): no signs. ∎

**Theorem 1.** For every \(g\in\mathfrak A\), gauge transformation \(h\), centre cochain \(z\) and every \(U\) (no admissibility):
(a) \(\Phi'(\sigma_gU)=\hat\sigma_{\hat g}\Phi'(U)\); \(\Phi'(U^h)=\Phi'(U)^{\hat h}\), \(\hat h(X)=h(c_X)\); \(\Phi'(zU)=(\Phi'_*z)\Phi'(U)\); \(\Phi'(\bar U)=\varepsilon\Phi'(U)\varepsilon^{-1}\).
(b) \(\bar T_{g(x)}(\sigma_gU)=\bar T_x(U)\); \(A_{\hat gX}(\sigma_gU)=A_X(U)\); \(Q''(\sigma_gU)M_g=\hat M_{\hat g}Q''(U)\).
(c) \(Q''(U^h)=\hat HQ''(U)H^T\), \(H=\oplus_x1_4\otimes\mathrm{Ad}\,h(x)\), \(\hat H=\oplus_X1_4\otimes\mathrm{Ad}\,h(c_X)\); \(Q''(zU)=Q''(U)\); \(\overline{Q''}=Q''\); \(Q''\,\mathrm{spinJ}=\mathrm{spinJ}\,Q''\), \(Q''\mathrm{chir}=\mathrm{chir}\,Q''\), \(Q''C=C'Q''\).

Proof. (a) \(g(c_X+k\hat\mu)=c_{\hat gX}+kR\hat\mu\), \(k=0,\dots,3\): \(g\) maps \(\ell(X,\mu)\) onto \(\ell(\hat gX,\nu)\) (\(R\hat\mu=\hat\nu\)) or onto \(\ell(\hat gX-\hat\nu,\nu)\) reversed (\(R\hat\mu=-\hat\nu\));
\[
\Phi'(\sigma_gU)_{(\hat gX-\hat\nu,\nu)}=\prod_{k=0}^2U^{-1}_{(c_X+(2-k)\hat\mu,\mu)}=\Phi'(U)_{(X,\mu)}^{-1}=(\hat\sigma_{\hat g}\Phi'(U))_{(\hat gX-\hat\nu,\nu)}.
\]
Gauge: interior \(h\) cancel. Centre: \(z\) central. Charge: constant \(h=\varepsilon\).
(b) \(g\) is an \(\ell^1\)-isometry: \(g\circ p_\pi(x)=p_{\rho\circ\pi}(g(x))\), \(\pi\mapsto\rho\circ\pi\) bijective;
\[
\bar T_{g(x)}(\sigma_gU)=\frac1{d!}\sum_\pi T_{g\circ p_\pi(x)}(\sigma_gU)=\frac1{d!}\sum_\pi T_{p_\pi(x)}(U)=\bar T_x(U),
\]
\[
(Q'(\sigma_gU)M_g\psi)(\hat gX)=\frac19\sum_{x\in\Lambda_X}(1\otimes\bar T_x(U))\varsigma_g(x)(S_R\otimes1)\psi(x)\overset{\rm L1}=\hat\varsigma_{\hat g}(X)(S_R\otimes1)(Q'(U)\psi)(X)=(\hat M_{\hat g}Q'(U)\psi)(\hat gX),
\]
\[
Q'Q'^\dagger(\sigma_gU)=\hat M(Q'Q'^\dagger)(U)\hat M^\dagger\ \Rightarrow\ Q''(\sigma_gU)M=\hat M(Q'Q'^\dagger)^{-1/2}(U)\hat M^\dagger\hat MQ'(U)=\hat MQ''(U).
\]
(c) \(\bar T_x(U^h)=\mathrm{Ad}\,h(c_X)\bar T_x\mathrm{Ad}\,h(x)^T\Rightarrow Q'(U^h)=\hat HQ'H^T\), \(A_X(U^h)=\mathrm{Ad}\,h(c_X)A_X\mathrm{Ad}\,h(c_X)^T\Rightarrow Q''(U^h)=\hat HQ''H^T\). \(\mathrm{Ad}(zU)=\mathrm{Ad}\,U\). \(\mathrm{Ad}\,U\in SO(3)\Rightarrow\bar T_x,A_X,A_X^{-1/2}\) real. Spin-trivial \(\Rightarrow\) commutes with spinJ, chir, \(C=-\mathrm{spinJ}\,\mathrm{chir}\) [mc 49]. ∎

## 3. Gauge fibres

**Theorem 2 (G1').** \(\Theta'(u,V)\): \(U_{s(X,\mu)}=U_{(c_X,\mu)}^{-1}V_{(X,\mu)}U_{(c_X+2\hat\mu,\mu)}^{-1}\), all other links \(=u\) (320 free links per cell). Then \(\Theta'_*(du\otimes dV)=dU\); \(\nu'_V:=\Theta'(\cdot,V)_*du\); \(\int dU\,F=\int dV\int\nu'_VF\); \(\nu'_V(\Phi'^{-1}V)=1\); \(V\mapsto\int\nu'_VF\) continuous for continuous \(F\); \(\nu'_V=((\tau^*_{\mathbb 1})^{-1})_*\nu_V\) with \(\nu_V\) of [os 17]; for every \(V\): \(\nu'_{\hat\sigma_{\hat g}V}=(\sigma_g)_*\nu'_V\), \(\nu'_{V^{\hat h}}=(\cdot^h)_*\nu'_V\), \(\nu'_{(\Phi'_*z)V}=z_*\nu'_V\).

Proof. \((y,\mu)\in\ell(X,\mu)\iff y_\nu=3X_\nu+1\ (\nu\ne\mu)\), \(y_\mu\in3X_\mu+\{1,2,3\}\): lines pairwise disjoint. Per line \((U_1,U_2,U_3)\mapsto(U_1,U_1U_2U_3,U_3)\); at fixed \(U_1,U_3\), \(U_2\mapsto U_1U_2U_3\) preserves Haar \(\Rightarrow\) unit Jacobian; product over lines \(\times\) identity. For continuous \(F,f\):
\[
\int dV f(V)\int\nu'_VF=\int dU\,F\,f\circ\Phi'=\int dU\,F\circ(\tau^*_{\mathbb 1})^{-1}\,f\circ\Phi=\int dV f(V)\int\nu_V\,F\circ(\tau^*_{\mathbb 1})^{-1};
\]
both inner integrals continuous in \(V\Rightarrow\) equal for every \(V\). \(\sigma_g,\cdot^h,z\cdot\) preserve \(dU\) and intertwine \(\Phi'\) (Thm 1a); \(\hat\sigma_{\hat g},\cdot^{\hat h},(\Phi'_*z)\cdot\) preserve \(dV\); same computation. ∎

\(\sigma_g\) maps \(\{s(X,\mu)\}\) onto itself (crossing links to crossing links), so \(\Theta'\) itself is covariant; \(Q''\) depends only on links internal to cells, hence only on \(u\).

## 4. Path differences and invertibility

**Lemma 3.** \(e_X=\max\{\|1-\mathrm{Ad}\,U_f\|: f\ \text{face of}\ \Lambda_X\}\le e\). For \(x\in\Lambda_X\), orderings \(\pi,\pi'\):
\[
\|T_{p_\pi(x)}-T_{p_{\pi'}(x)}\|\le\mathrm{inv}(\pi^{-1}\pi')\,e_X,\qquad
\|\bar T_x-T_{p_{\pi_0}(x)}\|\le\frac1{d!}\sum_{\pi\in S_d}\mathrm{inv}(\pi)\,e_X=\delta_{d(x)}e_X,\quad\delta_d=\frac{d(d-1)}4 .
\]
Proof. Adjacent transposition: \(p=q\,(\hat\mu,\hat\nu)\,r\), \(p'=q\,(\hat\nu,\hat\mu)\,r\): \(\|T_p-T_{p'}\|=\|T_r(B-B')T_q\|=\|BB'^{-1}-1\|=\|1-\mathrm{Ad}\,U_f^{\pm1}\|\) (conjugated, orthogonal invariance); \(\mathrm{inv}(\pi^{-1}\pi')\) transpositions, all intermediate paths shortest in the box; \(\sum_{S_d}\mathrm{inv}=d!\,d(d-1)/4\). ∎

**Theorem 4.** For every \(U\): \(\tfrac19\le A_X(U)\le1\). On Adm:
\[
A_X\ge\gamma(e)=\tfrac1{81}\big[9+24(1-\tfrac e2)^2+32(1-\tfrac{3e}2)^2+16(1-3e)^2\big]\ge\gamma(\tfrac1{60})=\tfrac{46477}{48600}>0.956 .
\]
Hence \(Q''\) is real-analytic in \((\mathrm{Ad}\,U_\ell)\) on all of \(SU(2)^{\rm links}\), \(Q''Q''^\dagger=1\), \(\|A_X^{-1/2}\|\le3\) everywhere, \(<1.023\) on Adm, \(\|Q''-Q'\|=1-\lambda_{\min}(A)^{1/2}\le1-\gamma(e)^{1/2}\).
Proof. \(\|\bar T_x\|\le1\) (average of orthogonal) \(\Rightarrow A\le1\). \(d(x)\le1\Rightarrow\bar T_x\in SO(3)\Rightarrow A_X\ge\frac9{81}\). Lemma 3: \(\sigma_{\min}(\bar T_x)\ge1-\delta_de\Rightarrow\bar T_x\bar T_x^T\ge(1-\delta_de)^2\); multiplicities \(1,8,24,32,16\). \(t\mapsto t^{-1/2}\) analytic on \([\frac19,1]\). Polar factor: \(Q'=(Q'Q'^\dagger)^{1/2}Q''\), \(\|Q'-Q''\|=\|(Q'Q'^\dagger)^{1/2}-1\|\). ∎

## 5. T1 and symmetry laws for the new block

**Theorem 5.** Replace \((\Phi_j,\nu_V,Q_j)\) by \((\Phi'_j,\nu'_V,Q''_j)\) in [os 15–34]: \(K'_j=3^{-6V_{j+1}}e^{\frac32(\chi-3^{-1/2}Q''_j\lambda)^TC(\chi-3^{-1/2}Q''_j\lambda)}\), \(\mathsf S'_j\psi(V)=\int\nu'_V(dU)\,\texttt{fire}'_U\psi(U)\). Then (F1)–(F3) and T1(i)–(vii) hold; (F4) holds with entries real-analytic (not polynomial) in \(\mathrm{Ad}\,U_e\). Nesting, \(b=3^j\), \(a_j=(3^j-1)/2\):
\[
\Phi'_{j-1}\circ\cdots\circ\Phi'_0=\Phi_{j-1}\circ\cdots\circ\Phi_0\circ\tau^*_{a_j\mathbb 1},\qquad
\nu'^{(b)}_V=((\tau^*_{a_j\mathbb 1})^{-1})_*\nu^{(b)}_V,
\]
level-\(j\) link = ordered product of the \(b\) fine links on the straight line from \(bY+a_j\mathbb 1\) (centre of \(bY+\{0,\dots,b-1\}^4\));
\[
Q''_b=Q''_{j-1}(V_{j-1})\cdots Q''_0(U):\quad Q''_bQ''^\dagger_b=1,\quad Q''_bC^{-1}Q''^T_b=C^{-1},\quad Q''_b\,\mathrm{chir}=\mathrm{chir}\,Q''_b,
\]
supported in \(b\)-cells; \(K_b\), \(c_{3b}=\frac13+\frac{c_b}3\), \(c_b=\frac{1-b^{-1}}2\), the contact formula and the source exponential [uv 182–236] unchanged.
Proof. \(\int d\chi\,K'=3^{-6V_c}\mathrm{Pf}(3C)=1\) is \(Q\)-independent [uv 108–112] \(\Rightarrow\) (F1)–(F3), T1(ii); G1 \(\to\) Thm 2 \(\Rightarrow\) T1(i), (iii). \(\Phi_k\circ\tau^*_{3a}=\tau^*_a\circ\Phi_k\Rightarrow\Phi'_1\Phi'_0=\Phi_1\tau^*_{\mathbb 1}\Phi_0\tau^*_{\mathbb 1}=\Phi_1\Phi_0\tau^*_{4\mathbb 1}\); induction \(a_{j+1}=a_j+3^j\); nested fibres = uv20 nested fibres [uv 153–161] conjugated by the Haar-preserving \(\tau^*_{a_j\mathbb 1}\). Products of coisometries are coisometries; \(Q''_bC^{-1}Q''^T_b=(Q''_bQ''^T_b)\otimes C_4^{-1}\) (real, spin-trivial). The recurrence and contacts use only \(QC^{-1}Q^T=C^{-1}\) and \(Q_{3^j}Q^\dagger_{3^i}=\) later mean matrix [uv 176–180, 204–207, 221–224]. (vi): \(\tau\)-reality of the blocked operator needs \(Q\) real, spin-trivial, \(C'Q=QC\). (vii): Lemma S [pb 11, 22] needs \(Q\) real, spin-trivial, \(C'Q=QC\), \(\mathrm{spinJ}'Q=Q\,\mathrm{spinJ}\), \(\Pi=Q^\dagger Q\) a projection, \(\det L_m\ne0\) (\(m>0\): \(\mathrm{Re}L_m\ge\min(m,1)\); \(m=0\) on Adm: Thm 7). ∎

**Corollary 6.** For every \(g\in\mathfrak A\) with \(R\hat e_4=\pm\hat e_4\), at every level \(j\): \(\Phi'_j\sigma_g=\hat\sigma_{\hat g}\Phi'_j\), \(\nu'_{\hat\sigma_{\hat g}V}=(\sigma_g)_*\nu'_V\), \(Q''_j(\sigma_gU)M_g=\hat M_{\hat g}Q''_j(U)\) (Thm 1, 2), and \(M_g\in\mathfrak G_C(j)\iff\hat M_{\hat g}\in\mathfrak G_C(j+1)\iff S_R^TC_4S_R=C_4\). Lemma C [os 58] \(\Rightarrow\)
\[
\mathrm{den}'_j(\hat\sigma^{(j)}V)=\Gamma_j(M^{(j)})\,\mathrm{den}'_j(V)\quad\forall j,\ \text{whenever}\ \mathrm{den}'_0\ \text{is covariant}.
\]
\(C_4\)-preserving lifts: reflection of axis \(\mu\): \(i\,\mathrm{chir}\,\gamma_\mu\) [e01 20]; transposition of axes \(\mu,\nu\): \(i(\gamma_\mu-\gamma_\nu)\mathrm{chir}/\sqrt2\) (the [Eg 21–26] lift times \(i\); without \(i\): \(S^TC_4S=-C_4\)). (L1)–(L4) of [os 60–63] hold for \(\mathrm{den}'_j\); (L5) becomes: covariance under \(\mathcal P_{\rm th}=\{g\in\mathfrak A:R\hat e_4=\pm\hat e_4\}\), point group \((\mathbb Z_2)^4\rtimes S_3\) of order 96 for \(L_1=L_2=L_3\) [e01 20], temporal reflections included with the signs of Lemma 1.

Residual (L6'). Theorem 1 holds for all of \(\mathfrak A\) (time–space transpositions included) as maps \(\Lambda(L,\mathrm{BC})\to\Lambda(gL,g\,\mathrm{BC})\). [mc 25–26] fixes antiperiodic time and periodic space, so a time–space transposition is not a symmetry of the measure; \(\mathrm{den}'_j\) on the route's thermal lattice is covariant under \(\mathcal P_{\rm th}\times\) translations \(\times\) charge conjugation, not under all of \(B_4\), for any block. The donor face clauses with `Utrue` [Co 37–42; Cv 49; Br 62, 75] range over all of `Sweep` [Pi 9–21; Eg 39]. Donor regulator: seam sign on the positive hops at \(x_i=\mathrm{cut}_i\) for every axis \(i\) [`YM/CF/Lattice/Frame.lean`:26–27, 37], one side \(N\) [`Frame.lean`:16, 23]: antiperiodic in all four axes. Open: either a route regulator with equal periods and antiperiodic BC in all four axes, or a donor predicate restricted to \(\mathcal P_{\rm th}\).

**Theorem 8 (seam).** \(L_4\in3\mathbb Z\Rightarrow\) cells avoid the fine seam; every \(p_\pi(x)\) has \(s_\mu=1\) [uv 61–64 unchanged]. Winding coarse temporal line, \(X_4=L^c_4-1\): \(\ell(X,4)\) = links at \(t=L_4-2,L_4-1,0\); its middle (solved, crossing) link is the unique fine seam link on it. Temporal reflections: Lemma 1, \(S=i\,\mathrm{chir}\,\gamma_4\); \(c<L^c_4-1\): \(\varsigma=-1\) on cells \(X_4\ge c+1\); coarse sign identical. ∎

## 6. All-collar fine-block gap for \(Q''\)

**Theorem 7.** On Adm, \(\kappa=\sqrt{14}+\sqrt{222}/9\):
\[
D^\dagger D+Q''^\dagger Q''\ge c''\,1,\quad c''=\frac{(1-\kappa e)^2/2-1+1/\sqrt2}{14}>\frac1{116};\qquad
\mathrm{Re}(D_m+Q''^\dagger Q'')\ge m+\frac{1-m}{116}\ (0\le m\le1);
\]
\[
v\in\ker D\ \Rightarrow\ \|Q''v\|^2\ge1-(\sqrt{2-\sqrt2}+\kappa e)^2>\tfrac14 .
\]
Proof. (7.1) Centre tree \(t(x)=p_{\pi_\uparrow}(x)\) (axes \(1,2,3,4\) in this order), \(g_t(x)=T_{t(x)}\), \(g_t(c_X)=1\); internal edge \(x,x+\hat\mu\in\Lambda_X\), \(o_\mu(x)\in\{-1,0\}\), \(h_{(x,\mu)}=g_t(x)\mathrm{Ad}\,U(x,\mu)g_t(x+\hat\mu)^T\):
\[
o_\mu=0:\ (-\hat\mu)(\nu<\mu)(\nu>\mu)\to(\nu<\mu)(-\hat\mu)(\nu>\mu)=t(x+\hat\mu);\quad
o_\mu=-1:\ (-\hat\mu)(\nu<\mu)(+\hat\mu)(\nu>\mu)\to(\nu<\mu)(-\hat\mu)(+\hat\mu)(\nu>\mu)=t(x+\hat\mu);
\]
\(\le\sum_{\nu<\mu}|o_\nu|\le\mu-1\) transpositions (faces of \(\Lambda_X\), as in Lemma 3), backtrack exact \(\Rightarrow\|h_{(x,\mu)}-1\|\le(\mu-1)e\).
(7.2) \(\tilde v=g_tv\); \(\|\nabla_{\rm cov}v\|_{\rm int}=\|\nabla^t\tilde v\|\), \(\|(\nabla^t-\nabla^0)\tilde v\|^2\le\sum_\mu(\mu-1)^2e^2\|\tilde v\|^2=14e^2\|v\|^2\).
(7.3) \(\Pi_0\) = cell constants, Neumann spectrum \(\{0,1,3\}^{\oplus4}\) [fb 27]: \(\|\nabla^0\tilde v\|^2\ge1-p_0\), \(p_0=\|\Pi_0\tilde v\|^2\), \(\|v\|=1\).
(7.4) \(\bar T_xg_t(x)^T=1+E_x\), \(\|E_x\|\le\delta_{d(x)}e\) (Lemma 3, \(\pi_0=\pi_\uparrow\)); \(\Pi''=Q''^\dagger Q''\) = orthogonal projection onto \(\mathrm{Ran}\,Q'^\dagger\); \(m_X=\frac1{81}\sum_{\Lambda_X}\tilde v\), \(w(x)=(1+E_x)^Tm_X=(g_tQ'^\dagger(9m))(x)\in g_t\mathrm{Ran}\,Q'^\dagger\);
\[
\sqrt{1-p''}=\|(1-\Pi'')v\|\le\|\tilde v-w\|\le\|\tilde v-m\|+\Big(\sum_X\sum_{x\in\Lambda_X}\delta_{d(x)}^2e^2|m_X|^2\Big)^{1/2}=\sqrt{1-p_0}+\frac{\sqrt{222}}9e\sqrt{p_0},
\]
\(\sum_{\Lambda_X}\delta_d^2=24\cdot\frac14+32\cdot\frac94+16\cdot9=222\), \(\sum_X|m_X|^2=p_0/81\).
(7.5) \(\langle v,Lv\rangle=\frac12\sum_\mu\|(1-T_\mu)v\|^2\ge\frac12\|\nabla_{\rm cov}v\|^2_{\rm int}\ge\frac12[\sqrt{1-p_0}-\sqrt{14}e]_+^2\ge\frac12[\sqrt{1-p''}-\kappa e]_+^2\).
(7.6) [pl 33], \(H^2\ge\frac12\) on Adm [ag 50], [gr 18–22]: \(\langle v,Lv\rangle\le14\|Dv\|^2+1-\frac1{\sqrt2}\).
(7.7) \([\sqrt{1-p}-b]_+^2\ge(1-b)^2-p\) (\(0\le b\le1\)) [gr 22]:
\[
\|Dv\|^2+p''\ge\frac{(1-\kappa e)^2/2-1+1/\sqrt2}{14}+\frac{27}{28}p''\ge c''.
\]
(7.8) \(\sqrt{14}<3.7417\), \(\sqrt{222}<14.9\Rightarrow\kappa e<\kappa/60<\frac9{100}\); \(\frac1{\sqrt2}>\frac{70}{99}\):
\[
c''>\frac1{14}\Big(\frac{8281}{20000}+\frac{70}{99}-1\Big)=\frac{239819}{27720000}=\frac1{116}+\frac{24751}{803880000}.
\]
(7.9) \(\mathrm{Re}D_m=m+(1-m)D^\dagger D\) [pb 24] \(\Rightarrow\mathrm{Re}(D_m+\Pi'')\ge m+(1-m)(D^\dagger D+\Pi'')\).
(7.10) \(Dv=0\): \(\frac12[\sqrt{1-p''}-\kappa e]_+^2\le1-\frac1{\sqrt2}\Rightarrow\sqrt{1-p''}\le\sqrt{2-\sqrt2}+\kappa e<\frac{383}{500}+\frac9{100}\Rightarrow p''>1-(\frac{428}{500})^2=\frac{4176}{15625}>\frac14\). ∎

uv20 corner tree [gr 16–30]: chords \((6,4,2,0)e\), \(\sqrt{56}=7.483\), \(D^\dagger D+Q^\dagger Q>\frac1{156}\), kernel margin \(>\frac15\). Centre block: \(\kappa=5.397\), \(c''>\frac1{116}\), kernel margin \(>\frac14\); zero-mode Gram eigenvalues in \((\frac14,1]\), slopes \(2/\gamma_k\in[2,8)\).

## 7. Credited-gate ingredients

| ingredient | used at | uv20 \(Q\) | \(Q''\) |
|---|---|---|---|
| \(\int d\chi\,K=1\), (F2), \(Z_{j+1}=Z_j\) | uv 105–112; os 21, 29 | yes | yes (\(Q\)-independent) |
| Haar fibres, solved crossing link, 320 free links per cell | uv 66–79; ra 266–270 | yes | yes (Thm 2); fibres factor by lines, not by cells (third link of \(\ell(X,\mu)\) based in \(\Lambda_{X+\hat\mu}\)): [centre_block_c05_c06_transfer.md](centre_block_c05_c06_transfer.md) (2.3) |
| \(Q\) real, \(Q^\dagger=Q^T\) | uv 37–38; nm 96–99 | yes | yes |
| \(QQ^\dagger=1\) | uv 39–41, 176–180; nm 104–110; pb 22 | yes (weight \(1/9\), one transport per site) | yes (polar, Thm 4) |
| literal "row weight 1/9", "exactly one such path" | ra 261–264; uv 167–168 | yes | no: rows \(\frac19A_X^{-1/2}\bar T_x\), \(\frac1{81}\sum_xA_X^{-1/2}\bar T_x\bar T_x^TA_X^{-1/2}=1\) |
| \(QC^{-1}Q^T=C^{-1}\), chir, \(C'Q=QC\), spinJ | uv 42–44; pb 11 | yes | yes |
| physical mean \(Q\lambda/\sqrt3\), \(3^{3/2}/81\) | uv 50–60 | yes | yes |
| \(Q_b\) = product of successive blocks, not straight paths | uv 163–180; ra 291–292 | yes | yes (Thm 5) |
| \(K_b\), \(c_b\), contacts, transported Ward law | uv 182–337 | yes | yes |
| stationary reference, conditional covariance, radius 2 | nm 85–116; ra 342–346 | yes | yes |
| gauge covariance (K3), (L1) | os 54, 60 | \(\hat h(X)=h(3X)\) | \(\hat h(X)=h(c_X)\) |
| centre (K4), (L3); charge (K6) | os 54, 62 | yes | yes |
| real structure (L2) | os 61 | yes | yes |
| cell support, internal links only, independent of solved links | uv 37–38, 78 | yes | yes |
| seam | uv 61–64 | yes | yes (Thm 8) |
| (F4) polynomial in \(\mathrm{Ad}\,U\) | os 21 | yes | no: real-analytic; C05/C06 use only boundedness and continuity, from \(A_X\ge\frac19\) ([centre_block_c05_c06_transfer.md](centre_block_c05_c06_transfer.md) §4) |
| translations (L4) | os 63 | yes | yes |
| point group (L5) | os 64 | fails | exact for \(\mathfrak A\) (block), \(\mathcal P_{\rm th}\) (density) |
| all-collar gap; kernel margin | gr 16–30 | \(>\frac1{156}\); \(>\frac15\) | \(>\frac1{116}\); \(>\frac14\) |

## 8. Mixture alternative

\(\mathsf S^{\rm mix}_j=\frac1{384}\sum_{R\in B_4}\hat\sigma_R^{-1}\mathsf S_j\sigma_R\) (cell-centred lifts; 16 root corners \(\times\) 24 tree orders): exact covariance by group averaging; \(\kappa^{\rm mix}(U,dV)=\frac1{384}\sum_R\delta_{\Phi_RU}\); fermion kernel \(\frac1{384}\sum_RK_R\) (Gaussian mixture); after \(j\) steps \(384^{-j}\sum_{R_0,\dots,R_{j-1}}\mathsf S_{R_{j-1}}\cdots\mathsf S_{R_0}\): no single \(\Phi_b\), \(\nu^{(b)}_V\), \(Q_b\), \(K_b\); C05, C06, C10, gap \(\frac1{156}\) per term; \(\mathrm{den}_1\) a mixture over \(R\) of \(\nu^R_V\)-mixtures of pair states; donor analogue \(\texttt{integrated}\) [Lo 62–65]. Recommended: the centre-anchored block \((\Phi',\nu',Q'')\).

## 9. Checks

`centre_block_check.py` (float64; route conventions of `verify_overlap.py`; dense dimension 1944):
- block level, \(L=(6,3,3,6)\), periodic signs, one admitted field (fundamental chord 0.00825) and one Haar field, \(g\in\{\)swap(1,4), swap(2,3), refl\(_1\), refl\(_4\}\) cell-centred: centre block \(\|Q''(\sigma U)M-\hat MQ''(U)\|\le1.2\times10^{-15}\), \(\|\Phi'(\sigma U)-\hat\sigma\Phi'(U)\|\le3.0\times10^{-16}\); uv20 (same cells, same lift): swaps \(0.007\)–\(0.008\) (admitted), \(1.11\)–\(1.38\) (Haar); reflections \(\|\Delta Q\|=1.53\)–\(2.00\), \(\|\Delta\Phi\|=1.74\)–\(1.91\).
- \(\min\lambda(A_X)\) over 5 Haar fields: 0.2533 (bound \(\frac19\)).
- thermal \(L=(3,3,3,6)\): \(U=1\): \(\lambda_{\min}(D^\dagger D+\Pi)=0.413238633100\) for both blocks (= [fb 65], \((6,3,3,3)\)).
- 4 admitted fields (fundamental 0.00825, \(e=0.01650\)): \(\|Q''Q''^T-1\|\le1.8\times10^{-15}\); \(\lambda_{\min}(A_X)\ge0.99998\) (\(\gamma(e)=0.95675\)); \(\lambda_{\min}(D^\dagger D+\Pi'')=0.38082,0.41324,0.41225,0.41324\) (uv20: \(0.38079,0.41324,0.41226,0.41324\)); \(c''(e)=0.00872\).
- on 2 of them, \(g\in\{\)swap(1,2), refl\(_1\), refl\(_4\) about \(c=0\) (seam signs) and \(c=1\), coarse time translation (signed)\(\}\): \(\|D(\sigma U)-MD(U)M^\dagger\|\le9.7\times10^{-15}\); centre block \(\|\Delta Q\|\le1.2\times10^{-15}\), \(\|\Delta\Phi\|\le3.6\times10^{-16}\), \(|\Delta\lambda_{\min}|\le3.1\times10^{-15}\); uv20: swap \(0.0057,0.0075\), reflections \(\|\Delta Q\|=1.68\)–\(2.00\), \(\|\Delta\Phi\|=1.56\)–\(1.94\), translation 0.
- \(S^TC_4S=C_4\) for \(i\,\mathrm{chir}\,\gamma_\mu\); \(S^TC_4S=-C_4\) (residual \(4.4\times10^{-16}\)) for \((\gamma_1-\gamma_2)\mathrm{chir}/\sqrt2\). Gauge covariance \(1.1\times10^{-15}\); centre blindness 0.

`gap_chain_check.py` (one cell \(3^4\), 12 fields \(h\,e^{t\xi}h^{-1}\), \(t\in[5\cdot10^{-4},1]\), \(e_X\in[0.0068,2.0]\)): tree-frame chords\(/e\) by direction \(\le(0,1.000,1.275,1.360)\) vs \((0,1,2,3)\); \(\|\bar T_xg_t^T-1\|/e\le(0.500,0.821,1.025)\) for \(d=2,3,4\) vs \((0.5,1.5,3)\); \(\|E\|/e\le0.435\) vs \(\sqrt{222}/9=1.656\); \(\min(\|\nabla_{\rm cov}v\|_{\rm int}+\kappa e-\sqrt{1-p''})\ge+0.036\) over 640 test vectors per field; \(\lambda_{\min}(A_X)\ge0.2808\).

`kernel_and_nesting_check.py`: flat \(U(x,4)=h(x)e^{i\frac\pi{12}\sigma_3}h(x+\hat4)^{-1}\) on \((3,3,3,6)\): \(\dim\ker D=8\), zero-mode Gram eigenvalues 1.000000 (both blocks), \(\lambda_{\min}(D^\dagger D+\Pi'')=0.250000\); \(9^4\) Haar: \(\Phi'\Phi'(U)=\Phi\Phi(\tau^*_{4\mathbb 1}U)\) exactly, level-2 link vs straight 9-line from \((4,4,4,4)\): \(3.3\times10^{-16}\).

Claude scratch, not committed. These finite checks do not replace the proofs.
