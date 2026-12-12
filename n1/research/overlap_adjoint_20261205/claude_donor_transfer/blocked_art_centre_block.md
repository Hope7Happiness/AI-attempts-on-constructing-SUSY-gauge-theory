# Blocked `art` for the centre-anchored block \(Q''_b\)

Issue #305, route `adjoint_overlap`, C15 row `painter` (centre-anchored block). Human operator: Li Botao. Author: Claude subagent W22 (Anthropic); host re-check of Lemma 1.1, the lasso step of Lemma 1.2, (3.2)–(3.4) and (3.8), the \(\gamma(e)\) coefficients \(108\), \(222\) in Lemma 5.1, and a rerun of `w22_exact.py`. Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, notation

`claude_donor_transfer/`: [BAS] `blocked_art_safe.md`, [BASC] `blocked_art_safe_certified.md`, [ca] `centre_anchored_block.md`, [cc] `centre_block_c05_c06_transfer.md`, [mf] `majorana_fock_and_projector.md`, [ag] `adjoint_gap_slack_locality.md`. Route: [uv] `uv20_exact_blocking.md`, [Rv] `overlap334-gap-review.md`. Donor `OpenAI-chiral-20261115@986dd35e`, `YM/CF/Tulip/`: [Gd] `Guard.lean`, [Tg] `Tag.lean`, [Ln] `Lens.lean`.

\(b=3^j\), \(a_j=\frac{b-1}2\). \(Q_b\): uv20 block [uv 33–38, 163–172]. \(Q''_b=Q''_{j-1}(V_{j-1})\cdots Q''_0(U)\), rows \(\frac19A_X^{-1/2}\bar T_x\) [ca 27–32; cc 13]. \(\Phi_b\): uv20 gauge map [uv 66]; \(\Phi'_b=\Phi'_{j-1}\cdots\Phi'_0\) [ca 99–104]; \((\tau^*_aU)_{(x,\mu)}=U_{(x+a,\mu)}\) [ca 21]. \(n_d=\#\{x\in\Lambda_X:d(x)=d\}=1,8,24,32,16\), \(\delta_d=\frac{d(d-1)}4\) [ca 11, 86]. \(\mathrm{art}_b(V)=\sum_zE_b(z)\otimes\Theta_z(V)\) [BAS 33–38; BASC 15].

## 1. Free block, coarse links, dependence of \(\mathrm{art}_b\)

**Lemma 1.1.** For every \(j\): \(Q''_b(1)=Q_b(1)\) as matrices,
\[
Q''_b(1)_{Y,x}=Q_b(1)_{Y,x}=b^{-2}\,\mathbb 1\big[x\in bY+\{0,\dots,b-1\}^4\big]\,1_4\otimes1_3 .
\]
\[
U=1\Rightarrow T_p=1\ \forall p\Rightarrow\bar T_x=1,\ A_X=\tfrac1{81}\textstyle\sum_{\Lambda_X}1=1\Rightarrow Q''(1)_{X,x}=\tfrac19\mathbb 1[x\in\Lambda_X];
\]
\[
[\mathrm{uv}\ 33\text{–}38]:\ Q(1)_{X,x}=\tfrac19\mathrm{Ad}(U_{3X\leftarrow x})|_{U=1}=\tfrac19\mathbb 1[x\in\Lambda_X],\qquad\Lambda_X=3X+\{0,1,2\}^4\ \text{for both [ca 11]};
\]
\[
\Phi'(1)=\Phi(1)=1\Rightarrow V_k=1\ \forall k\Rightarrow Q''_k(V_k)=Q_k(1)\Rightarrow Q''_b(1)=Q_{j-1}(1)\cdots Q_0(1)=Q_b(1).\ ∎
\]
Plane wave \(\psi(x)=e^{ip\cdot x}\):
\[
(Q_b(1)\psi)(Y)=b^2e^{ip\cdot bY}\,e^{ia_jp\cdot\mathbb 1}\prod_\mu\frac{\sin(bp_\mu/2)}{b\sin(p_\mu/2)}\quad(b=3:\ 9\,e^{ip\cdot3Y}e^{ip\cdot\mathbb 1}\textstyle\prod_\mu\frac{1+2\cos p_\mu}3);
\]
normalized plane waves: symbol \(e^{ia_jp\cdot\mathbb 1}\prod_\mu\frac{\sin(bp_\mu/2)}{b\sin(p_\mu/2)}\); \(e^{ia_jp\cdot\mathbb 1}\) = reference point \(bY\) vs \(bY+a_j\mathbb 1\) of the coarse site, the same matrix for both blocks; [BAS 24] \(w_l=|\cdot|^2\). The free blocks agree exactly, not up to translation.

**Lemma 1.2.** \(\Phi'_b=\Phi_b\circ\tau^*_{a_j\mathbb 1}\) [cc 110–118]; for every \(U\) and every coarse plaquette \(P\):
\[
\|1-\Phi'_b(U)_P\|\le b^2\max_p\|1-U_p\| .
\]
\(V_P=V(Y,\mu)V(Y+\hat\mu,\nu)V(Y+\hat\nu,\mu)^{-1}V(Y,\nu)^{-1}=\mathrm{hol}(\partial S)\), \(S=y_0+\{s\hat\mu+t\hat\nu:0\le s,t\le b\}\), \(y_0=bY+a_j\mathbb 1\) [cc 118] (lift to \(\mathbb Z^4\)). Rectangle \(R=[0,m]\times[0,n]\) at \(y_0\), \(n\ge2\), \(R_1=[0,m]\times[0,n-1]\), \(R_2=[0,m]\times[n-1,n]\), \(\sigma=\nu^{n-1}\):
\[
\partial R_1\cdot\sigma\,\partial R_2\,\sigma^{-1}=\mu^m\nu^{n-1}\mu^{-m}\nu^{-(n-1)}\nu^{n-1}\mu^m\nu\mu^{-m}\nu^{-1}\nu^{-(n-1)}\simeq\mu^m\nu^n\mu^{-m}\nu^{-n}=\partial R
\]
(backtracks cancel in \(\mathrm{hol}\)); same split in \(\mu\); induction:
\[
\mathrm{hol}(\partial S)=\prod_{k=1}^{b^2}g_kU_{p_k}g_k^{-1},\qquad\|1-gh\|\le\|1-g\|+\|g(1-h)\|=\|1-g\|+\|1-h\|,\quad\|1-gUg^{-1}\|=\|1-U\|.\ ∎
\]
Equivalently \(\max_P\|1-\Phi'_b(U)_P\|=\max_P\|1-\Phi_b(\tau^*_{a_j\mathbb 1}U)_P\|\) and \(\max_p\|1-(\tau^*U)_p\|=\max_p\|1-U_p\|\): [BAS 11] for \(\Phi_b\) transfers.

**Lemma 1.3.** \(\mathrm{art}_b\) depends on the block only through \(Q_b(1)\), on the field only through \(V\):
\[
\mathrm{art}_b(V)=\sum_zE_b(z)\otimes\Theta_z(V),\quad\Theta_z=\tfrac1{24}\textstyle\sum_oT'^{z_{o1}}_{o1}\cdots T'^{z_{o4}}_{o4},\quad T'_\mu=T'_\mu(V)\ \ [\mathrm{BAS}\ 9,35\text{–}36];
\]
\[
E_b=\mathcal F^{-1}\varepsilon_b,\quad\varepsilon_b=\varepsilon_b[w_l]\ [\mathrm{BAS}\ 23\text{–}31];\quad b=3:\ \varepsilon_3=\mathrm{chir}(4D'(1)-1),\ D'(1)=1-Q(1)(D(1)+Q(1)^\dagger Q(1))^{-1}Q(1)^\dagger\ [\mathrm{BASC}\ 181,192].
\]
Lemma 1.1 \(\Rightarrow E''_b=E_b\), \(\mathrm{art}''_b(V)=\mathrm{art}_b(V)\ \forall V\). For the centre block \(V=\Phi'_b(U)\):
\[
d\,\mathrm{art}_b(\Phi'_b(U))=\sum_zE_b(z)\otimes d\Theta_z(V)\big[d\Phi'_b(U)\,dU\big];
\]
\(\bar T_x\), \(A_X^{-1/2}\) do not occur.

**Lemma 1.4 (gauge anchor).** \(\hat h(Y)=h(bY+a_j\mathbb 1)\): \(\Phi'_b(U^h)=\Phi'_b(U)^{\hat h}\), \(Q''_b(U^h)=\hat HQ''_b(U)H^T\) [ca 48–50; cc 211]; \(\mathrm{art}_b(V^g)=G\,\mathrm{art}_b(V)G^{-1}\) [BAS 36]:
\[
\mathrm{art}_b(\Phi'_b(U^h))=\hat H\,\mathrm{art}_b(\Phi'_b(U))\hat H^{-1},
\]
same \(\hat H\) as the blocked field. \(b=3\), \(U=1^h\): \(\mathrm{art}_3(\Phi'_3(1^h))=\hat H\varepsilon_3\hat H^{-1}=\varepsilon''(1^h)\) (§3, (3.7)). Mixed pair \((Q'',\Phi)\): anchors \(h(c_X)\ne h(3X)\).

## 2. Transfer of [BAS] and [BASC]

Properties: L1.1 = Lemma 1.1, L1.2 = Lemma 1.2, L1.3 = Lemma 1.3; P3, P4, P5 of [cc 18].

| [BAS] | line | used | uv20 \(Q_b\) | \(Q''_b\) |
|---|---|---|---|---|
| setting: box average, \(b^{-2}\), tree transport, \(Q_bQ_b^\dagger=1\) | 9 | downstream only \(Q_b(1)\) | yes | P8 fails off \(U=1\) [cc 30]; \(Q''_b(1)=Q_b(1)\) (L1.1); P5 [cc 38–45] |
| \(V\) = ordered products of \(b\) fine links; \(\|1-V_P\|\le b^2\max_p\|1-U_p\|\) | 9–11 | straight \(b\)-lines | yes | \(V=\Phi'_b(U)\); L1.2: verbatim |
| \(e(V)=g(\max_P\|1-V_P\|)\) | 11 | [ag 30–34] on coarse lattice, coarse signs | yes | verbatim (coarse lattice, coarse signs identical) |
| T1 donor objects | 16–19 | none | yes | verbatim |
| \(t_l,w_l,v_b,\varepsilon_b,E_b\) | 23–28 | \(Q_b(1)\) | yes | identical (L1.1) |
| Lemma 2.2 (Woodbury, \(\varepsilon_b^2=1\), \(b=1\), analyticity) | 31 | \(Q_b(1)\), \(L_0(p)\) | yes | identical |
| Def. 2.3, \(m_0,m_1,M_2,K_b\) | 33–38 | \(E_b\); coarse \(V\) | yes | identical (L1.3) |
| Lemmas 2.4, 2.5 | 40 | coarse unitaries | yes | verbatim |
| T2(a) \(e(V)=0\Rightarrow\mathrm{art}_b^2=1\); \(\mathrm{projector}(\mathrm{art}_b(1))=\Pi_b\) | 42 | \(Q_b(1)\) | yes | verbatim; anchor Lemma 1.4 |
| T2(b), (c) | 42 | \(\forall V\) | yes | verbatim |
| T2(d) numerical moments; fine \(1/6275\); factor 52.3; \(b\ge9\) remark | 44–54 | \(E_b\); [BAS 11] | yes | verbatim (uncertified as in [BAS 3]); L1.2 |
| \(R=Q_bP_HQ_b^T\) not Safe at \(U=1\), \(\min_p(2Q_3P_HQ_3^T-1)^2=0.0448\) | 56 | \(Q_b(1)\) | yes | verbatim (L1.1) |
| T2(e) slack \(\Delta(\rho)\) | 58 | \(E_b\); coarse profile | yes | verbatim |
| T3 \(\tau(\varepsilon_b)=\varepsilon_b\), \(\Theta_z^T=\Theta_{-z}\), funde decay, \(\kappa_*\), field dependence | 62 | \(E_b\); \(\mathrm{Ad}\,V\) real | yes | verbatim |
| Checks | 66 | \(U=1\); coarse \(V\) | yes | verbatim |

| [BASC] | line | used | uv20 \(Q_b\) | \(Q''_b\) |
|---|---|---|---|---|
| setting \(w_l,v,\varepsilon,E,X_o,e\) | 7–20 | \(U=1\) symbol; coarse \(V\) | yes | identical |
| Lemma 1.1 \(\mathrm{art}_3^2-1=\langle X_o^2-1\rangle-\langle(X_o-\mathrm{art}_3)^2\rangle\) | 24–29 | none | yes | verbatim |
| Lemma 1.2 \(\|X_o-\mathrm{art}_3\|\le\frac12M_2e\) | 32–34 | coarse \(V\) | yes | verbatim |
| Lemma 1.3 \(\langle\|X_o^2-1\|\rangle\le K_1e\) | 37–46 | \(\varepsilon^2=1\); coarse \(V\) | yes | verbatim |
| Theorem 1.4 \(\|\mathrm{art}_3^2-1\|\le K_1e+\frac14M_2^2e^2\) | 48–52 | \(\forall V\) | yes | verbatim |
| T2(a)–(g) certified \(m_0,m_1,M_2,K_1\), \(M=100\), boxes | 56–110 | \(\varepsilon\) (\(U=1\)) | yes | identical numbers, no recomputation (L1.3) |
| Theorem 3.1 coarse \(\max_P\|1-V_P\|\le\frac1{327}\Rightarrow\) Safe | 114–118 | \(\forall V\) | yes | verbatim |
| fine \(\frac1{2943}\Rightarrow\|1-V_P\|\le\frac9{2943}=\frac1{327}\) | 118 | [BAS 11] | yes | L1.2 |
| Safe\(_\nu\) | 120–125 | \(\forall V\) | yes | verbatim |
| all of Adm: \(\|1-V_P\|\le\frac3{40}\), \(\frac14M_2^2e^2=1.8305>\frac12\) | 128–132 | [BAS 11] | open | open, same factor (L1.2) |
| T4 slack, \(\rho=0.011\) | 136–152 | \(E\); coarse profile | yes | verbatim |
| T5 \(\kappa=0.02\), \((1+\sqrt3)e^{-0.02d_1}\), field dependence \(9.56\times10^{10}e^{-0.01r}\) | 156–177 | \(E\); coarse \(d_1\) | yes | verbatim; fine links of coarse link \((Y,\mu)\): \((bY+a_j\mathbb 1+i\hat\mu,\mu)\), \(0\le i<b\) (uv20: \(a_j\to0\)) |
| T6 | 181–193 | P5, chir, \(D+P\) invertible, GW | yes | §3 |
| Approaches (A)–(C) | 197 | — | — | same |

**Theorem 2.1 (Safe region, centre block).** \(V=\Phi'_3(U)\).
\[
\max_P\|1-V_P\|\le\tfrac1{327}\Rightarrow e\le g(\tfrac1{327})\le6.11621\times10^{-3},\quad\|\mathrm{art}_3(V)^2-1\|\le81.1088\,e+81.4684\,e^2\le0.499126<\tfrac12,
\]
\(\mathrm{Safe}(\mathrm{art}_3(V))\), \(\|\mathrm{art}_3(V)\|\le\sqrt{3/2}\). Fine:
\[
\max_p\|1-U_p\|\le\tfrac1{2943}\overset{\rm L1.2}\Rightarrow\max_P\|1-V_P\|\le\tfrac9{2943}=\tfrac1{327}.
\]
Fine Adm: \(\max_P\|1-V_P\|\le\frac9{120}=\frac3{40}=\frac{981}{40}\cdot\frac1{327}\) (factor \(24.525\)); open.
Constants: [BASC 92–102] reused, exact transfer (L1.1, L1.3); no new interval computation.

**Corollary 2.2.** \(K_1=\frac12\sum_{z_1,z_2}\|E(z_1)E(z_2)\|\sum_{\mu\ne\nu}|z_{1\nu}||z_{2\mu}|\), \(M_2=\sum_z\|E(z)\|\sigma_2(|z|)\) are functionals of \(E\) [BASC 18–19]; the field enters [BASC 32–46] only through
\[
\|\Theta^{o'}_z-\Theta^o_z\|\le e\,\mathrm{inv}_{o,o'}(z),\qquad\|T^{z_1}_oT^{z_2}_o-T^{z_1+z_2}_o\|\le e\,\mathrm{cross}_o(z_1,z_2),\qquad e=e(V).
\]
Neither depends on how \(Q_b\) varies with the links. \(Q''\)-version: \(K_1\le81.1088\), \(\frac14M_2^2\le81.4684\).

## 3. T6 for \(Q''\) [BASC 181–193]

\(P''=Q''^\dagger Q''\), \(G=(D+P'')^{-1}\), \(D''=1-Q''GQ''^\dagger\), \(D=\) massless overlap, fine Adm.

(3.1) \(D+D^*=2D^*D\Rightarrow\mathrm{Re}(D+P'')=D^*D+P''\ge c''>\frac1{116}\) [ca 125–126, 154] \(\Rightarrow\) \(G\) exists, \(\|G\|<116\).

(3.2) \(Q''Q''^\dagger=1\) [cc 22–25] \(\Rightarrow P''^2=P''\), \((1-P'')Q''^\dagger=0\).

(3.3) \(DG=1-P''G\Rightarrow(1-P'')DGQ''^\dagger=(1-P'')Q''^\dagger-(1-P'')P''GQ''^\dagger=0\).

(3.4) \(1=Q''G^*(D+P'')^*(D+P'')GQ''^\dagger\), \(Q''GQ''^\dagger=Q''G^*(D+P'')^*GQ''^\dagger\), \(Q''G^*Q''^\dagger=Q''G^*(D+P'')GQ''^\dagger\):
\[
D''+D''^*-4D''^*D''=-2+3Q''(G+G^*)Q''^\dagger-4Q''G^*P''GQ''^\dagger
=Q''G^*\big[-2(D+P'')^*(D+P'')+3(D+P''+(D+P'')^*)-4P''\big]GQ''^\dagger
\]
\[
\overset{(3.2)}=Q''G^*\big[(D+D^*-2D^*D)+2(1-P'')D+2D^*(1-P'')\big]GQ''^\dagger\overset{(3.3)}=Q''G^*(D+D^*-2D^*D)GQ''^\dagger=0 .
\]

(3.5) \(Q''\mathrm{chir}=\mathrm{chir}\,Q''\) [cc 26–29], \(\mathrm{chir}\,D\,\mathrm{chir}=D^*\): \(\mathrm{chir}\,D''\mathrm{chir}=1-Q''(D^*+P'')^{-1}Q''^\dagger=D''^*\).

(3.6) \(\varepsilon'':=\mathrm{chir}(4D''-1)\): \(\varepsilon''^*=(4D''^*-1)\mathrm{chir}=\mathrm{chir}(4D''-1)=\varepsilon''\); \(\varepsilon''^2=(4D''^*-1)(4D''-1)=1-4(D''+D''^*-4D''^*D'')=1\); \(\mathrm{Safe}(\varepsilon''(U))\) on fine Adm.

(3.7) L1.1 \(\Rightarrow D''(1)=D'(1)\), \(\varepsilon''(1)=\varepsilon_3\).

(3.8) \(0<m\le1\), \(D''_m:=1-Q''(D_m+P'')^{-1}Q''^\dagger\): \((1+Q''D_m^{-1}Q''^\dagger)D''_m=1+Q''D_m^{-1}\big[(D_m+P'')-D_m-P''\big](D_m+P'')^{-1}Q''^\dagger=1\); \(\mathrm{Re}D_m^{-1}\ge1\) [Rv 32] \(\Rightarrow\mathrm{Re}(1+Q''D_m^{-1}Q''^\dagger)\ge1+Q''Q''^\dagger=2\Rightarrow\|D''_m\|\le\frac12\); \(\mathrm{Re}(D_m+P'')\ge m+\frac{1-m}{116}\) [ca 126] \(\Rightarrow D''_m\to D''\) (\(m\to0\)), \(\|D''\|\le\frac12\).

(3.9) Complex fine profiles: identity theorem as [BASC 192], with \(Q''(x)\) holomorphic (Lemma 5.2); \(D(x)+P''(x)\) invertibility and polarity convergence: no radius (as for uv20).

| T6 step | property | uv20 | \(Q''\) |
|---|---|---|---|
| \(G\) exists | \(\mathrm{Re}(D+Q^*Q)\ge\) const | \(\frac1{156}\) [Rv 24–26] | \(\frac1{116}\) [ca 125–126] |
| (3.2)–(3.4) | \(QQ^*=1\), \(D+D^*=2D^*D\) | yes | yes |
| (3.5) | \(Q\,\mathrm{chir}=\mathrm{chir}\,Q\) | yes | yes |
| (3.7) \(\varepsilon'(1)=\varepsilon_3\) | \(Q(1)\) | yes | L1.1 |
| (3.8) \(\|D'\|\le\frac12\) | \(QQ^*=1\) | yes | yes |
| (3.9) fine-link holomorphy | \(Q(x)\) | polynomial | Lemma 5.2 domain |
| no bound \(\|\mathrm{art}_3(V)-\varepsilon'(U)\|\) | — | open | open |

## 4. [mf 60] T2.5 for \(R=Q''_bXQ''^T_b\)

\(\tau_b(Y)=\mathrm{spinJ}_bY^T\mathrm{spinJ}_b^{-1}\) [mf 11], \(\mathrm{spinJ}_b=\mathrm{spinJ}_4\otimes1\); \(x\) in the domain of Lemma 5.2.

(4.1) \(Q''_b(x)=1_4\otimes q''_b(x)\) [cc 15, 38–45] \(\Rightarrow\mathrm{spinJ}_bQ''_b(x)=Q''_b(x)\mathrm{spinJ}\), \(Q''_b(x)^T\mathrm{spinJ}_b^{-1}=\mathrm{spinJ}^{-1}Q''_b(x)^T\).

(4.2) \(\tau_b(Q''_bXQ''^T_b)=\mathrm{spinJ}_bQ''_bX^TQ''^T_b\mathrm{spinJ}_b^{-1}=Q''_b\,\tau(X)\,Q''^T_b\); \(\tau X=X\Rightarrow\tau_b(R(x))=R(x)\).

(4.3) \(\|\mathrm{ice}\,x-\mathrm{profile}_U\|=\|x-\mathrm{profile}_U\|\) [Ln 54–55, 66] \(\Rightarrow R(\mathrm{ice}\,x)\) defined, \(\tau_b(R(\mathrm{ice}\,x))=R(\mathrm{ice}\,x)\); \(\mathrm{pale}\,R(x)=R(\mathrm{ice}\,x)^\dagger\) [Tg 49], \(\tau(Y^\dagger)=\tau(Y)^\dagger\) [mf 13] \(\Rightarrow\tau_b(\mathrm{art})=\mathrm{art}\).

(4.4) \(\mathrm{projector}=\frac12(1+\mathrm{polarity})\), polarity a real power series in \(\mathrm{art}\) [ag 19] \(\Rightarrow\tau_b(\Pi)=\Pi\); Lemma 0(i) [mf 13] \(\Rightarrow C\Pi^TC^{-1}=\mathrm{chir}\,\Pi\,\mathrm{chir}\).

(4.5) Real slice, \(X=X^\dagger\): \(Q''^T_b=Q''^\dagger_b\) (P4) \(\Rightarrow R=R^\dagger\), \(\mathrm{art}=2R-1\).

(4.6) T2.4(a)–(d) with \(P=\Pi\), \(N=C\,\mathrm{chir}\): needs \(\mathrm{art}\) Hermitian and Safe. \(X=P_H\): L1.1 \(\Rightarrow\min_p(2Q''_3(1)P_HQ''_3(1)^T-1)^2=0.0448<\frac12\) (numerical, [BAS 56]): not Safe, as for uv20.

| T2.5 step | property | uv20 | \(Q''_b\) |
|---|---|---|---|
| (4.1)–(4.2) τ-relation | P3 | yes | yes |
| (4.3) \(R(x),R(\mathrm{ice}\,x)\) defined | \(Q_b(x)\) | polynomial, every \(x\) | Lemma 5.2 ball, ice-invariant |
| (4.4) | none | yes | yes |
| (4.5) Hermitian | P4 | yes | yes |
| (4.6) \(Q_bP_HQ_b^T\) not Safe at \(U=1\) | \(Q_b(1)\) | yes | L1.1 |

## 5. Where \(A_X^{-1/2}\) enters

| object | depends on \(Q''_b(U)\), \(U\ne1\) | \(A_X^{-1/2}\) input |
|---|---|---|
| \(\mathrm{art}_b(\Phi'_b(U))\), \(K_1\), \(M_2\), Safe, slack, locality | no (L1.3) | none |
| \(\varepsilon''(U)\) (§3) | yes | P5 only; existence \(A_X\ge\frac19\) [ca 90] |
| \(R(x)\) (§4) | yes | Lemma 5.2 |
| \(\|\mathrm{art}_3(\Phi'_3(U))-\varepsilon''(U)\|\) | yes | open; block-specific term Lemma 5.1 |

**Lemma 5.1.** \(t(x)=p_{\pi_\uparrow}(x)\) [ca 131], \(g_t(x)=T_{t(x)}\), \(Q_t(U)_{X,x}=\frac19g_t(x)\mathbb 1[x\in\Lambda_X]\). Then \(Q_tQ_t^T=1\), \(Q_t(U^h)=\hat HQ_t(U)H^T\) (\(\hat h(X)=h(c_X)\)), \(Q_t(1)=Q(1)\), and on fine Adm
\[
\|1-A_X\|\le1-\gamma(e_X)=\tfrac83e_X-\tfrac{222}{81}e_X^2,\qquad
\|Q''(U)-Q_t(U)\|\le1-\gamma(e)^{1/2}+\tfrac{\sqrt{222}}9e<0.0497 .
\]
\[
E_x:=\bar T_xg_t(x)^T-1,\ \|E_x\|\le\delta_{d(x)}e_X\ [\mathrm{ca}\ 86,139];\quad Q'_X-Q_{t,X}=\tfrac19[E_xg_t(x)]_x\Rightarrow\|Q'_X-Q_{t,X}\|^2\le\tfrac1{81}\textstyle\sum_dn_d\delta_d^2e_X^2=\tfrac{222}{81}e_X^2;
\]
\[
Q''_X-Q'_X=(A_X^{-1/2}-1)Q'_X,\quad\|(A^{-1/2}-1)Q'_X\|^2=\|(A^{-1/2}-1)A(A^{-1/2}-1)\|=\|(1-A^{1/2})^2\|\Rightarrow\|Q''_X-Q'_X\|\le1-\gamma(e_X)^{1/2};
\]
\[
\gamma(e)=1-\tfrac{2\sum_dn_d\delta_d}{81}e+\tfrac{\sum_dn_d\delta_d^2}{81}e^2=1-\tfrac83e+\tfrac{222}{81}e^2,\qquad\gamma(e)\le A_X\le1\ [\mathrm{ca}\ 90\text{–}95];
\]
cells disjoint; \(e\mapsto1-\gamma(e)^{1/2}+\frac{\sqrt{222}}9e\) increasing on \([0,\frac13]\), \(e\le g(\frac1{120})<\frac1{60}\): \(1-\sqrt{46477/48600}+\sqrt{222}/540<0.022086+0.027592<0.0497\) (exact rational bounds). Tree gauge \(\mathrm{Ad}\,h(x)=g_t(x)\), \(h(c_X)=1\): \(\|Q''(U^h)-Q(1)\|<0.0497\); uv20 in its corner-tree gauge: \(Q(U^h)=Q(1)\). Not used by any statement of [BAS], [BASC].

**Lemma 5.2 (holomorphy domain of \(Q''_b\) in donor profiles).** \(U\in\) fine Adm; complex profile \(x\) [ag 21], \(\|x(\ell,s)-\mathrm{profile}_U(\ell,s)\|<\rho\). \(T_p(x)\): step \(-\hat\mu\) uses \(x(\ell,1)\), step \(+\hat\mu\) uses \(x(\ell,0)\); \(A_X(x)=\frac1{81}\sum_x\bar T_x(x)\bar T_x(x)^T\); \(Q''(x)=\frac19[A_X(x)^{-1/2}\bar T_x(x)]_x\) (principal, [cc 165–173]).
\[
\|T_p(x)-T_p\|\le(1+\rho)^{|p|}-1\ [\mathrm{BASC}\ 136\text{–}138]\Rightarrow\|\bar T_x(x)-\bar T_x\|\le(1+\rho)^{d(x)}-1,\ \|\bar T_x(x)\|\le(1+\rho)^{d(x)};
\]
\[
\|A_X(x)-A_X\|\le\tfrac1{81}\textstyle\sum_x\big((1+\rho)^{d}-1\big)\big((1+\rho)^{d}+1\big)=\tilde h(\rho):=\tfrac1{81}\sum_dn_d\big((1+\rho)^{2d}-1\big)=h(\log(1+\rho))\ [\mathrm{cc}\ 180].
\]
\(\tilde h(\rho)<\gamma(e)\Rightarrow\) Lemma 4.1 [cc 165–173]: \(Q''(x)\) holomorphic, spin-trivial; \(A_X(x)^T=A_X(x)\Rightarrow(A_X(x)^{-1/2})^T=A_X(x)^{-1/2}\Rightarrow Q''(x)Q''(x)^T=A^{-1/2}AA^{-1/2}=1\).
\[
\gamma(e)\ge\tfrac{46477}{48600}:\quad\tilde h(\tfrac{12871}{100000})<\tfrac{46477}{48600}<\tilde h(\tfrac{1609}{12500})\ \ (\rho_*=e^{r_*}-1,\ r_*=0.12108\ [\mathrm{cc}\ 190]);
\]
\(b=3^j\): level-\(k\) links \(\|V_k(x)-V_k\|\le(1+\rho)^{3^k}-1\), \(A^{(k)}\ge\frac19\) [cc 32–36]; sufficient \(\tilde h(\rho)<\gamma(e)\), \(\tilde h((1+\rho)^{3^k}-1)<\frac19\) (\(1\le k\le j-1\)); \(\tilde h(\rho)<\frac19\iff\rho<\rho_*(\tfrac19)\in(\frac{991}{50000},\frac{1983}{100000})\); \(b=9\): \(\rho\le\frac{41}{6250}\) suffices. uv20: \(Q_b(x)\) polynomial in \(x\).

## 6. Open

| item | obstruction | block |
|---|---|---|
| Safe of \(\mathrm{art}_3\) on all fine Adm (factor \(24.525\)) | \(\frac14M_2^2e^2=1.8305>\frac12\) at \(e=g(\frac3{40})\); Lemma 1.2 and \(K_1\) of [BASC] must be replaced [BASC 128–132]; no sup-norm symbol bound [BASC 197 (A)] | both, identical |
| \(\|\mathrm{art}_3(\Phi'_3(U))-\varepsilon''(U)\|\) | \(\varepsilon''\) depends on all fine links through \(D(U)\), \((D+P'')^{-1}\); \(\mathrm{art}_3\) on coarse transports of a fixed kernel; no estimate links them; block-specific term Lemma 5.1 | both; \(Q''\) adds Lemma 5.1 |
| T6 route change: complex radius, locality of \(D''\) | invertibility of \(D(x)+P''(x)\) and polarity convergence off the real slice not derived; Combes–Thomas for \(G\) not derived | both; \(Q''\) adds \(\rho<\rho_*\) (Lemma 5.2) |
| \(b\ge9\) | [BAS 44–54] moments numerical; fine Adm gives \(\|1-V_P\|\le\frac{81}{120}\), no coarse small-field control | both, identical |

## 7. Checks

`w22_check.py` (float64; route conventions of `verify_overlap.py` via W16 `centre_block_check.py`; \(L=(3,3,3,6)\), dense dimension 1944; `/usr/bin/time -l python3 -I`; 23.9 s; max RSS 663 MB):
- \(\max|Q''(1)-Q(1)|=1.2\times10^{-16}\), \(\max|Q''(1)-\text{box}|=1.2\times10^{-16}\); \(\max|\varepsilon''(1)-\varepsilon'_{\rm uv20}(1)|=2.2\times10^{-15}\); \(\varepsilon''(1)\) vs [BAS 23–28] symbol at \(P=(0,0,0,\frac\pi2),(0,0,0,\frac{3\pi}2)\), each colour: \(4.8\times10^{-15}\).
- T6, fields \(U=1\), two admitted (fundamental chord 0.00825, \(e=0.0165\)), one Haar: \(\|Q''Q''^T-1\|\le2.7\times10^{-15}\); \(\lambda_{\min}(D^*D+P'')=0.41324,0.41324,0.39063,0.77599\); \(\|D''+D''^*-4D''^*D''\|\le2.5\times10^{-15}\); \(\|\mathrm{chir}D''\mathrm{chir}-D''^*\|\le3.8\times10^{-16}\); \(\|\varepsilon''-\varepsilon''^*\|\le1.5\times10^{-15}\); \(\|\varepsilon''^2-1\|\le9.8\times10^{-15}\); \(\|D''\|=0.2774,0.4801,0.4788,0.49999\); \(\lambda_{\min}(A_X)=1.0000,0.99999,0.99999,0.2972\).
- T2.5 (admitted field 1, \(X=P_H\)): \(\|\tau(P_H)-P_H\|=8.2\times10^{-15}\), \(\|\tau_b(R)-R\|=1.8\times10^{-15}\), \(\|R-R^\dagger\|=2.9\times10^{-16}\); \(\mathrm{art}=2R-1\): \(\min\lambda^2=0.2672<\frac12\); \(\|\tau_b(\Pi)-\Pi\|=3.5\times10^{-15}\), \(\|C\Pi^TC^{-1}-\mathrm{chir}\Pi\mathrm{chir}\|=3.5\times10^{-15}\), \(\|C\Pi^TC^{-1}-(1-\Pi)\|=0.894\). Complex skew \(Z_\ell\), \(\|Z_\ell\|=\frac1{16}\) on every link, \(M_\ell=\mathrm{Ad}\,U_\ell e^{Z_\ell}\): \(\min\mathrm{Re}\,\lambda(A_X(Z))=0.99922\), \(\|Q''(Z)Q''(Z)^T-1\|=1.4\times10^{-15}\), \(\|\tau_b(R(Z))-R(Z)\|=1.9\times10^{-15}\), \(\|Q''(Z)-Q''\|=0.0553\).

`w22_plaq.py` (quaternion links; 0.6 s; max RSS 62 MB): \(\max_P\|1-\Phi'_b(U)_P\|/\max_p\|1-U_p\|\):

| \(L\) | \(b\) | \(a_j\) | field | ratio | \(b^2\) |
|---|---|---|---|---|---|
| \(9^4\) | 3 | 1 | near-flat abelian background, \(0.99/120\) | 1.443 | 9 |
| \(9^4\) | 3 | 1 | near-flat, \(1/2943\) | 1.608 | 9 |
| \(9^4\) | 3 | 1 | near-flat non-abelian, \(0.99/120\) | 1.362 | 9 |
| \(9^4\) | 3 | 1 | constant flux \(2\pi/81\), plane 12 | 8.821 | 9 |
| \((9,9,9,18)\) | 9 | 4 | the three near-flat fields | 2.079, 1.287, 1.100 | 81 |
| \((18,18,9,9)\) | 9 | 4 | constant flux \(2\pi/324\), plane 12 | 72.93 | 81 |

\(\Phi'_1\Phi'_0U\) vs line product from \(9Y+4\mathbb 1\): \(\le4.4\times10^{-16}\).

`w22_exact.py` (Fractions; max RSS 18 MB): \(\gamma(\frac1{60})=\frac{46477}{48600}\); \(\gamma(e)=1-\frac83e+\frac{222}{81}e^2\); \(\sum n_d\delta_d=108\), \(\sum n_d\delta_d^2=222\); Lemma 5.1 constant \(<0.0497\); \(\rho_*\) brackets of Lemma 5.2; \(b=9\): \(\frac{41}{6250}\); \(g(\frac1{327})\le6.11621\times10^{-3}\), \(81.1088g+81.4684g^2\le0.4991253\); \(\frac{3/40}{1/327}=\frac{981}{40}\); [ca 150–152] \(c''\) arithmetic.

Receipt `w22_receipt.json` (source and script SHA-256, outputs, peak RSS). Claude scratch, not committed. These finite checks do not replace the proofs.
