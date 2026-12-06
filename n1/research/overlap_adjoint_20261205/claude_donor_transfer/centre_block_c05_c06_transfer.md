# C05 and C06 for the centre-anchored block \(Q''\)

Issue #305, route `adjoint_overlap`, C15 row 'symmetry laws' (C05/C06 for Q''). Human operator: Li Botao. Author: Claude subagent W21 (Anthropic); host re-check of (1.1), (2.3), (3.1), (3.4), Lemma 4.1, the \(h(r)\) count in Proposition 4.2, and a rerun of `w21_check.py`. Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, notation

[uv] `uv20_exact_blocking.md`; [ra] `review20_acceptance.md` (the [ra] of [ca 7]; [ra 261–264] is the C05 paragraph "row weight `1/9` gives `QQ^dagger=1`"); [rj] `review20_acceptance.json` (`atomic_review` C05, C06, `acceptance`); [ca] `claude_donor_transfer/centre_anchored_block.md`; [os] `claude_donor_transfer/one_step_identity.md`; [nm] `uv20_joint_density_norm.md`; [mc] `measure_and_chiral.md`; [ga] `claude_donor_transfer/gauge_weight_analyticity.md`.

Accepted proofs: C05 = [uv §1–2], review [ra 257–285]; C06 = [uv §3–4], review [ra 287–322]; clauses [rj C05, C06].

\(V_0=U\), \(V_{k+1}=\Phi'_k(V_k)\), \(b=3^j\), \(a_j=\frac{3^j-1}2\);
\[
w_x:=A_X^{-1/2}\bar T_x,\qquad Q''_X=\tfrac19\,[\,w_x\,]_{x\in\Lambda_X}\ \ [\mathrm{ca}\ 27\text{–}32],\qquad Q''_b:=Q''_{j-1}(V_{j-1})\cdots Q''_0(V_0).
\]
\(C_k=C_4\otimes1_{\rm site}\otimes1_{\rm colour}\) on \(\Lambda_k\) [mc 29–31, 49, 57–58], \(C=C_0\), \(C'=C_{k+1}\); \(Q''=1_4\otimes q''\), \(q''\) real [ca 50, 67].

Block properties occurring in [uv §1–4]:
(P1) disjoint cell supports; (P2) dependence only on links internal to cells; (P3) spin-trivial; (P4) real; (P5) \(QQ^\dagger=1\); (P6) \(QC^{-1}Q^T=C^{-1}\), \(QC^{-1}=C^{-1}Q\); (P7) \(Q\,\mathrm{chir}=\mathrm{chir}\,Q\); (P8) every row block \(=\frac19\times\) one orthogonal transport; (P9) entries polynomial in \(\mathrm{Ad}\,U\); (P10) defined, bounded, continuous at every \(U\in SU(2)^{\rm links}\); (P11) \(Q_b\) = product of successive blocks on the nested links; (P12) cells avoid the fine temporal seam; (G1) gauge step = ordered product of three links on pairwise disjoint lines, unit-Jacobian chart; (G2) nesting of gauge steps.

## 1. Block properties of \(Q''\)

(1.1) P5:
\[
(Q''Q''^\dagger)_{XY}=\delta_{XY}\,\frac1{81}\sum_{x\in\Lambda_X}A_X^{-1/2}\bar T_x\bar T_x^TA_X^{-1/2}=\delta_{XY}\,A_X^{-1/2}A_XA_X^{-1/2}=\delta_{XY}\,1 .
\]
(1.2) P3, P4, P5 \(\Rightarrow\) P6, P7:
\[
Q''C^{-1}Q''^T=C_4^{-1}\otimes q''q''^T=C_4^{-1}\otimes q''q''^\dagger=C'^{-1},\qquad Q''C^{-1}=C'^{-1}Q'',\qquad Q''\,\mathrm{chir}=\mathrm{chir}\,Q''.
\]
(1.3) P8: \(w_{c_X}=A_X^{-1/2}\); \(w_x\in O(3)\ \forall x\iff A_X=1\) and \(\bar T_x\in O(3)\ \forall x\iff T_{p_\pi(x)}\) independent of \(\pi\) for every \(x\in\Lambda_X\) (strict convexity of \(|\cdot|\)); otherwise P8 fails; only \(\frac1{81}\sum_{x\in\Lambda_X}w_xw_x^T=1\).

(1.4) P10. \(\frac19\le A_X(U)\le1\) for every \(U\) [ca 90, 95] (\(\#\{d(x)\le1\}=9\), \(\bar T_x\in SO(3)\) there);
\[
A^{-1/2}=\frac2\pi\int_0^\infty(A+t^2)^{-1}dt\quad(A>0)\ \Rightarrow\ U\mapsto Q''(U)\ \text{real-analytic on}\ SU(2)^{\rm links};\qquad\|Q''(U)\|=1\ \Rightarrow\ |Q''_{ab}(U)|\le1 .
\]
Same at every level: \(A^{(k)}_X(V_k)\ge\frac19\) for every \(V_k\); for \(k\ge1\) no admissibility of \(V_k\) is given, only \(\frac19\) is available.

(1.5) P11. \(x\) determines \(X_1\ni x\), \(X_{k+1}\ni X_k\) (cell partitions [ca 11]); with \(X_j=Y\):
\[
(Q''_b)_{Y,x}=\mathbb 1\big[x\in bY+\{0,\dots,b-1\}^4\big]\;9^{-j}\;w^{(j-1)}_{X_{j-1}}\cdots w^{(1)}_{X_1}\,w^{(0)}_{x},\qquad w^{(k)}_Z=A^{(k)}_{X_{k+1}}(V_k)^{-1/2}\,\bar T^{(k)}_Z(V_k),
\]
one chain per fine site, non-orthogonal factor (1.3);
\[
Q''_{3b}=Q''_j(V_j)\,Q''_b:\quad Q''_{3b}Q''^\dagger_{3b}=Q''_j(Q''_bQ''^\dagger_b)Q''^\dagger_j=1,\quad Q''_{3b}C_0^{-1}Q''^T_{3b}=Q''_jC_j^{-1}Q''^T_j=C_{j+1}^{-1},\quad Q''_{3b}\,\mathrm{chir}=\mathrm{chir}\,Q''_{3b}.
\]

(1.6) P2, P12 at level \(j\). Level-\(k\) link \((Z,\mu)\) = ordered product of the \(3^k\) fine links on the line from \(3^kZ+a_k\mathbb 1\) [ca 104]. \(Z,Z+\hat\mu\in3W+\{0,1,2\}^4\Rightarrow Z_\mu\in\{3W_\mu,3W_\mu+1\}\); fine coordinates on the line:
\[
\mu:\ [\,3^{k+1}W_\mu+a_k,\ 3^{k+1}W_\mu+2\cdot3^k+a_k\,],\qquad \nu\ne\mu:\ 3^kZ_\nu+a_k\in[\,3^{k+1}W_\nu+a_k,\ 3^{k+1}W_\nu+2\cdot3^k+a_k\,],
\]
\(0\le a_k\le3^k-1\ \Rightarrow\ \subset[\,3^{k+1}W,\ 3^{k+1}W+3^{k+1}-1\,]\). \(Q''_b\) depends only on fine links internal to \(bY+\{0,\dots,b-1\}^4\); \(b\mid L_4\) [uv 27–28] \(\Rightarrow\) no fine seam link enters \(Q''_b\) (\(j=1\): [ca 119]).

## 2. C05

| step | [uv] / [ra] | property used | uv20 \(Q\) | \(Q''\) |
|---|---|---|---|---|
| C05.0 scope: no fine inverse, no fine-block gap | ra 46–47 | none | yes | yes: only \(A_X^{-1/2}\) (\(3\times3\) per cell, \(\|A_X^{-1/2}\|\le3\) every \(U\)); no \(D_m^{-1}\), no \((D_m+Q''^\dagger Q'')^{-1}\); [ca 123–155] not used |
| C05.1 \(3^j\mid L_\mu\), final temporal period even | uv 27–31 | cell partition | yes | yes, same cells [ca 11] |
| C05.2 block | uv 33–38; ra 261 | P1, P3, P4, P8 | yes | P1, P3, P4 [ca 50, 79]; P8 no (1.3) |
| C05.3 \(QQ^\dagger=81(\frac19)^2=1\) | uv 39–41; ra 261–262 | P8 | yes | replaced: (1.1) |
| C05.4 \(Q^\dagger=Q^T\), \(QC^{-1}Q^T=C^{-1}\), chir | uv 39–48; ra 261–262 | P3, P4, P5 | yes | (1.2) |
| C05.5 physical dilation | uv 49–60; ra 262–264 | P5; scalar factors | yes | (2.1) |
| C05.6 seam, winding coarse hop | uv 61–64 | P12 | yes | [ca 119], (1.6) |
| C05.7 ordered product, last link solved, unit Jacobian, distinct solved edges, 320 free | uv 66–77; ra 266–269 | G1 | yes | yes [ca 71–77]; (2.2) |
| C05.8 "reference fibers factor by cells" | uv 78–79 | line inside one base-point cell | yes | no; (2.3); not used in uv 81–337 |
| C05.9 original weight inside fibre, no coarse cap | uv 81–92; ra 269–270 | none | yes | yes |
| C05.10 \(\int d\chi\,K=3^{-6V_c}\mathrm{Pf}(3C)=1\), covariance \(-\frac13C^{-1}\), sign | uv 96–126; ra 272–279 | none (coarse \(\mathrm{Pf}\,C=1\)) | yes | yes |
| C05.11 coefficientwise equality, Fubini, coarse links outside naive admissibility | uv 128–144; ra 281–285 | P10 | yes (P9 \(\Rightarrow\) P10) | (2.4) |
| C05.12 non-Gaussian coarse density retained | uv 146–149 | none | yes | yes |

(2.1) \(\lambda=a^{3/2}\lambda_{\rm ph}\), \(\chi=(3a)^{3/2}\chi_{\rm ph}\), \(\chi_{\rm ph}(X)=\frac1{81}\sum_{x\in\Lambda_X}w_x\lambda_{{\rm ph},x}\):
\[
\chi=\frac{3^{3/2}}{81}\sum_{x\in\Lambda_X}w_x\lambda_x=\frac1{9\sqrt3}\sum_{x\in\Lambda_X}w_x\lambda_x=\frac{Q''\lambda}{\sqrt3},\qquad\frac1{81}\sum_xw_xw_x^T=1 .
\]
Scalar factors \(3^{-1/2}\), \(3^{3/2}/81\), \(\frac32\), \(3^{-6V_c}\) unchanged; \(\mathrm{Ad}(U_{3X\leftarrow x})\) [uv 54–57] \(\to w_x\). \(e_X=0\): Lemma 3 [ca 86] \(\Rightarrow\bar T_x=T_{p_\pi(x)}\in SO(3)\), \(A_X=1\), \(w_x\) = Ad transport \(x\to c_X\).

(2.2) Line \(\ell(X,\mu)\): \(U_1U_2U_3=V\). Middle chart [ca 71]: \(U_2=U_1^{-1}VU_3^{-1}\). Last chart [uv 70; ra 266–267]: \(U_3=(U_1U_2)^{-1}V\). At fixed \(U_1\), \(U_3\mapsto U_1^{-1}VU_3^{-1}\) preserves Haar:
\[
\int dU_1dU_3\,f(U_1,U_1^{-1}VU_3^{-1},U_3)=\int dU_1dU_2\,f(U_1,U_2,(U_1U_2)^{-1}V).
\]
Same \(\nu'_V\) in both charts; solved edges distinct (lines disjoint [ca 73]); 4 solved links based in each cell, \(324-4=320\) free, either chart. Middle chart: \(Q''\) a function of free coordinates [ca 79]. Last chart: \(Q''_{X+\hat\mu}\) depends on the solved link \((c_X+2\hat\mu,\mu)\), internal to \(\Lambda_{X+\hat\mu}\).

(2.3) \(U_1=U_{(c_X,\mu)}\), \(U_2=U_{(c_X+\hat\mu,\mu)}\) based in \(\Lambda_X\); \(U_3=U_{(c_X+2\hat\mu,\mu)}\) based in \(\Lambda_{X+\hat\mu}\) [ca 19–23]. \(\int\bar U_{ij}U_{kl}\,dU=\frac12\delta_{ik}\delta_{jl}\):
\[
E_{\nu'_V}[\mathrm{tr}(U_1U_2)\,\mathrm{tr}\,U_3]=E[\mathrm{tr}(VU_3^{-1})\,\mathrm{tr}\,U_3]=\sum_{i,j,k}V_{ij}E[\bar U_{3,ij}U_{3,kk}]=\tfrac12\mathrm{tr}\,V,\qquad E[\mathrm{tr}(U_1U_2)]\,E[\mathrm{tr}\,U_3]=0 .
\]
\(\mathrm{tr}\,V\ne0\Rightarrow\nu'_V\) is not a product over base-point cells. \(\nu'_V=\bigotimes_{(X,\mu)}\nu_{\ell(X,\mu),V}\otimes\mathrm{Haar}(\text{other links})\); marginal on cell-internal links = product Haar for every \(V\) (all internal links free in the middle chart). uv20: \(\ell(X,\mu)\) based in \(\Lambda_X\) [uv 66–67; os 15] \(\Rightarrow\) cell factorization. In [uv §1–4] the factorization occurs only at [uv 78–79].

(2.4) Coefficient of every Grassmann monomial of \(K''\prod_pW_\beta(U_p)\,e^{\frac12\lambda^TCD_m\lambda}O\) = polynomial in the entries of \(3^{-1/2}Q''(U)\), \(D_m(U)\), \(F_i(U)\), times \(\prod_pW_\beta(U_p)\). (1.4): \(Q''\) bounded continuous at every \(U\) of every fibre over every coarse \(V\) (no coarse cap [uv 81–82]); \(D_m\), \(F_i\), \(W_\beta\) bounded Borel [uv 88–92; nm 153–160, 174–186; os 25] \(\Rightarrow\) bounded Borel coefficients on a compact probability space \(\Rightarrow\) Fubini for \(\int dV\int\nu'_V\) and coefficientwise equality [uv 138–144]. Uses \(A_X\ge\frac19\), not \(A_X\ge\gamma(e)\).

## 3. C06

| step | [uv] / [ra] | property used | uv20 | \(Q''\) |
|---|---|---|---|---|
| C06.1 repeated gauge composition, nested = direct fibre over final ordered products | uv 153–161; ra 291–292; os 31 | G1, G2 | yes | (3.1), (3.2) |
| C06.2 \(Q_b\) = product of successive averages on ordered link products, hierarchical paths | uv 163–167; ra 291–293 | P11 | yes | yes, (1.5) |
| C06.3 "coefficient \(9^{-j}=b^{-2}\) and exactly one such path" | uv 167–169 | P8 iterated | yes | no; (1.5) |
| C06.4 \(Q_bQ_b^\dagger=1\), \(Q_bC^{-1}Q_b^T=C^{-1}\), chir; two consecutive blocks | uv 170–180 | P5, P6, P7 per level | yes | (1.5) |
| C06.5 \(c_{3b}=\frac13+\frac{c_b}3\), \(K_b\), \(c_b^{6V_b}\mathrm{Pf}(C/c_b)=1\), mean \(b^{-1/2}Q_b\lambda\) | uv 182–209; ra 293–299 | P6 per level; kernels at fixed \(U\) | yes | (3.3) |
| C06.6 contacts \(\langle\zeta_i\zeta_j^T\rangle\) | uv 211–225; ra 301–303 | P4, P5, P6, product | yes | (3.4) |
| C06.7 source polynomial, plus contact sign | uv 227–243; ra 301–305 | C06.6 | yes | yes |
| C06.8 microscopic axial identity | uv 247–276 | none | yes | yes |
| C06.9 current, \(c_bC^{-1}\partial_{\chi_b}K_b=\zeta_bK_b\), retained \(Q_b\mathrm{chir}D\lambda\) term | uv 278–305; ra 307–317 | P7 for \(Q_b\) | yes | (3.5) |
| C06.10 \(\partial_{\lambda_i}K_b=-(b^{-1/2}Q_b)_{ai}\partial_{\chi_{b,a}}K_b\), Berezin IBP | uv 307–321; ra 319–322 | \(K_b\) a function of \(\zeta_b\) at fixed \(U\) | yes | yes |
| C06.11 last integration, finite changes with original Jacobian | uv 323–331 | none | yes | yes |
| C06.12 intermediate-scale sources | uv 333–337 | C06.6 | yes | yes |
| C06.13 level-\(j\) support, seam | uv 27–31, 61–64 | P2, P12 at level \(j\) | yes | (1.6) |
| C06.14 Fubini at level \(j\) | uv 141, 157–158 | P10 at every level | yes | (1.4) |

(3.1)
\[
(\Phi_k\tau^*_{3a}U)_{(X,\mu)}=\prod_{i=0}^2U_{(3X+3a+i\hat\mu,\mu)}=(\tau^*_a\Phi_kU)_{(X,\mu)},\qquad\Phi'_k=\Phi_k\tau^*_{\mathbb 1}\ \ [\mathrm{ca}\ 21],
\]
\[
\Phi'_j\,\Phi_{j-1}\cdots\Phi_0\,\tau^*_{a_j\mathbb 1}=\Phi_j\tau^*_{\mathbb 1}\Phi_{j-1}\cdots\Phi_0\tau^*_{a_j\mathbb 1}=\Phi_j\cdots\Phi_0\,\tau^*_{(3^j+a_j)\mathbb 1},\qquad a_{j+1}=a_j+3^j,\ a_0=0\ \Rightarrow\ a_j=\tfrac{3^j-1}2,
\]
\[
(\Phi'_{j-1}\cdots\Phi'_0U)_{(Y,\mu)}=\prod_{i=0}^{b-1}U_{(bY+a_j\mathbb 1+i\hat\mu,\ \mu)},\qquad bY+a_j\mathbb 1=bY+\tfrac{b-1}2\mathbb 1 .
\]

(3.2) Charts (2.2) at each level compose to \(\Theta'^{(b)}(u_0,\dots,u_{j-1},V_j)\); unit Jacobian per level [ca 73] \(\Rightarrow\Theta'^{(b)}_*(\otimes_kdu_k\otimes dV_j)=dU\); \(\nu'^{(b)}_V:=\Theta'^{(b)}(\cdot,V)_*\otimes_kdu_k\) = iterated fibre for every \(V\). Continuous \(F,f\):
\[
\int dV\,f(V)\int\nu'^{(b)}_VF=\int dU\,F\,f(\Phi_b\tau^*_{a_j\mathbb 1}U)=\int dU\,F\circ(\tau^*_{a_j\mathbb 1})^{-1}\,f(\Phi_bU)=\int dV\,f(V)\int\nu^{(b)}_V\,F\circ(\tau^*_{a_j\mathbb 1})^{-1},
\]
inner integrals continuous in \(V\) \(\Rightarrow\nu'^{(b)}_V=((\tau^*_{a_j\mathbb 1})^{-1})_*\nu^{(b)}_V\) for every \(V\) [ca 102].

(3.3) Fixed \(U\). \(V_k\) constant on \(\mathrm{supp}\,\nu'^{(3^k)}_{V_k}\Rightarrow K''_k(V_k)\) moves inside the fibre integral; (3.2):
\[
\rho_j(V_j)=\int\nu'^{(b)}_{V_j}(dU)\int d\lambda\,K''_b(\chi_j,\lambda;U)\,\rho_0(U,\lambda),\qquad K''_b=\int\prod_{k=1}^{j-1}d\chi_k\,\prod_{k=0}^{j-1}K''_k .
\]
\(\zeta_k=\chi_k-3^{-k/2}Q''_{3^k}\lambda\), \(\chi_{k+1}=3^{-1/2}Q''_k\chi_k+\xi_k\), \(\langle\xi_k\xi_k^T\rangle=-\frac13C_{k+1}^{-1}\), \(\xi_k\) independent:
\[
\zeta_{k+1}=3^{-1/2}Q''_k\zeta_k+\xi_k,\qquad\langle\zeta_{k+1}\zeta_{k+1}^T\rangle=\tfrac13Q''_k\big(-c_{3^k}C_k^{-1}\big)Q''^T_k-\tfrac13C_{k+1}^{-1}\overset{(1.2)}=-\Big(\tfrac13+\tfrac{c_{3^k}}3\Big)C_{k+1}^{-1};
\]
mean \(3^{-1/2}Q''_k\,3^{-k/2}Q''_{3^k}\lambda=3^{-(k+1)/2}Q''_{3^{k+1}}\lambda\); \(c_b^{6V_b}\mathrm{Pf}(C/c_b)=1\) independent of \(Q\).

(3.4) \(Q''_{(i\to j)}:=Q''_{j-1}(V_{j-1})\cdots Q''_i(V_i)\); \(Q''_{3^j}=Q''_{(i\to j)}Q''_{3^i}\), (1.5) \(\Rightarrow Q''_{(i\to j)}=Q''_{3^j}Q''^\dagger_{3^i}\). \(i\le j\):
\[
\zeta_j=3^{-(j-i)/2}Q''_{(i\to j)}\zeta_i+(\text{independent}),\qquad\langle\zeta_i\zeta_j^T\rangle=-c_{3^i}3^{-(j-i)/2}C_i^{-1}Q''^T_{(i\to j)}\overset{\rm P4}=-c_{3^i}3^{-(j-i)/2}C_i^{-1}Q''_{3^i}Q''^\dagger_{3^j}.
\]
\(i>j\), \(C^{-T}=-C^{-1}\), \(Q''C_j^{-1}=C_i^{-1}Q''\) (1.2):
\[
\langle\zeta_i\zeta_j^T\rangle=-\langle\zeta_j\zeta_i^T\rangle^T=-c_{3^j}3^{-(i-j)/2}Q''_{(j\to i)}C_j^{-1}=-c_{3^j}3^{-(i-j)/2}C_i^{-1}Q''_{3^i}Q''^\dagger_{3^j}
\]
= [uv 215–219] with \(Q\to Q''\).

(3.5) (1.5) \(Q''_b\mathrm{chir}=\mathrm{chir}\,Q''_b\):
\[
b^{-1/2}Q''_b\,\mathrm{chir}(1-D)\lambda=\mathrm{chir}\,\chi_b-\mathrm{chir}\,\zeta_b-b^{-1/2}Q''_b\,\mathrm{chir}D\lambda,\qquad\zeta_bK''_b=c_bC^{-1}\partial_{\chi_b}K''_b
\]
\(\Rightarrow\) [uv 290–300] with \(Q_b\to Q''_b\). \(K''_b\) depends on \(\lambda\) only through \(\zeta_b\); \(Q''_b(U)\) constant in \((\chi,\lambda)\) \(\Rightarrow\) [uv 307–321] with \(Q_b\to Q''_b\).

## 4. (F4)

(4.1) Occurrences. (F4) stated [os 21]; \(\texttt{fire}_U\) enters [os 23–30] through Fubini in T1(i), (ii) (bounded Borel in \(U\)) and T1(iii) (continuity in \(U\)); donor `fed`, `inZ` \(\leftrightarrow\) T1(iii) [os 46]. "Polynomial" in [uv 128, 141, 208, 228, 241, 334, 337] = Grassmann polynomial; no step of [uv 14–337] uses polynomial dependence on \(\mathrm{Ad}\,U\). The uv20 fibre integrand is already non-polynomial in \(\mathrm{Ad}\,U\): \(W_\beta\) not real-analytic at \(U_p=1\) [ga 18], \(D_m\) functional calculus with weighted zero extension [uv 88–92].

(4.2) Replacement.

R1. \(\|Q''_b(U)\|=1\ \forall U\Rightarrow|(Q''_b)_{ab}|\le1\); Grassmann coefficients of \(K''_b\) bounded uniformly in \(U\) by constants depending only on \(V_b\).

R2. (1.4) at every level \(\Rightarrow U\mapsto\texttt{fire}'_U\) real-analytic on \(SU(2)^{\rm links}\). R1, R2, [ca 71] (\(V\mapsto\int\nu'_VF\) continuous) \(\Rightarrow\) T1(i)–(iii) for \((\Phi',\nu',Q'')\).

R3 (quantitative; not used in C05/C06).

Lemma 4.1. \(A\) real symmetric, \(A\ge\gamma>0\), \(H\in M_3(\mathbb C)\), \(\|H\|<\gamma\):
\[
(A+H)^{-1/2}:=\frac2\pi\int_0^\infty(A+H+t^2)^{-1}dt,\qquad\|(A+H+t^2)^{-1}\|\le\sum_{n\ge0}\frac{\|H\|^n}{(\gamma+t^2)^{n+1}}=\frac1{\gamma+t^2-\|H\|},
\]
\[
\|(A+H)^{-1/2}\|\le\frac2\pi\int_0^\infty\frac{dt}{\gamma-\|H\|+t^2}=(\gamma-\|H\|)^{-1/2},\qquad
\|(A+H)^{-1/2}-A^{-1/2}\|\le\frac2\pi\int_0^\infty\frac{\|H\|\,dt}{(\gamma+t^2)(\gamma+t^2-\|H\|)}=(\gamma-\|H\|)^{-1/2}-\gamma^{-1/2};
\]
holomorphic in \(H\); \(\mathrm{spec}(A+H)\subset\{\mathrm{Re}\,z\ge\gamma-\|H\|\}\) and \(\frac2\pi\int_0^\infty\frac{dt}{z+t^2}=z^{-1/2}\) (principal) \(\Rightarrow\) principal inverse square root; \(H=0\): spectral \(A^{-1/2}\).

Proposition 4.2. Fix \(U\), cell \(\Lambda_X\), \(\lambda_{\min}(A_X(U))\ge\gamma\). Complex skew \(Z_\ell\), \(\|Z_\ell\|\le r\), for \(\ell\) internal to \(\Lambda_X\); \(M_\ell=\mathrm{Ad}\,U_\ell\,e^{Z_\ell}\), \(M_\ell^T=e^{-Z_\ell}\mathrm{Ad}\,U_\ell^T\); \(T_p(Z)\), \(\bar T_x(Z)\) as in [ca 13, 27]; \(A_X(Z)=\frac1{81}\sum_x\bar T_x(Z)\bar T_x(Z)^T\). Real slice \(Z_\ell=\mathrm{ad}\,w_\ell\): \(M_\ell=\mathrm{Ad}(U_\ell e^{w_\ell})\), \(\|Z_\ell\|\) = rotation angle.
\[
\|T_p(Z)-T_p\|\le(1+e^r-1)^{|p|}-1=e^{|p|r}-1\ \Rightarrow\ \|\bar T_x(Z)-\bar T_x\|\le e^{d(x)r}-1,\quad\|\bar T_x(Z)\|\le e^{d(x)r},
\]
\[
\|A_X(Z)-A_X\|\le\frac1{81}\sum_{x\in\Lambda_X}(e^{d(x)r}-1)(e^{d(x)r}+1)=h(r):=\frac{8(e^{2r}-1)+24(e^{4r}-1)+32(e^{6r}-1)+16(e^{8r}-1)}{81}.
\]
\(h(r)<\gamma\) \(\Rightarrow\) (Lemma 4.1) \(Q''_X(Z)=\frac19[A_X(Z)^{-1/2}\bar T_x(Z)]_x\) holomorphic on the polydisc, equal to \(Q''_X(Ue^{w})\) on the real slice,
\[
\|Q''_{X,x}(Z)\|\le\tfrac19(\gamma-h(r))^{-1/2}e^{d(x)r};\qquad
\Big\|\partial^\alpha_s\,Q''_{X,x}\big(U_\ell e^{s_\ell w_\ell}\big)\big|_{s=0}\Big\|\le\alpha!\,r^{-|\alpha|}\,\tfrac19(\gamma-h(r))^{-1/2}e^{4r}\quad(\|\mathrm{ad}\,w_\ell\|=1).
\]

| case | \(\gamma\) | \(r\) | \(h(r)\) | \((\gamma-h)^{-1/2}\) | \(\frac19(\gamma-h)^{-1/2}e^{4r}\) | \(r_*\): \(h(r_*)=\gamma\) |
|---|---|---|---|---|---|---|
| \(U\in\mathrm{Adm}\), level 0 [ca 92] | \(\frac{46477}{48600}\) | \(\frac1{16}\) | 0.405198 | 1.3470 | 0.1922 | 0.12108 |
| every \(U\), every level [ca 90] | \(\frac19\) | \(\frac1{64}\) | 0.087374 | 6.4907 | 0.7677 | 0.01963 |

Level \(k\ge1\): fine increment \(U_\ell\to U_\ell e^{w}\) inside a level-\(k\) link \(V=PU_\ell R\) gives \(V\to V\,e^{R^{-1}wR}\), equal rotation angle; second row applies in fine-link variables.

(4.3) Supplied by (P9), not by R1–R3: finite \(SO(3)\)-harmonic content in each link (uv20 rows multilinear in the \(\mathrm{Ad}\,U_\ell\) of one path); exact rational evaluation. Neither occurs in [uv 14–337], [os 15–34], [nm]. Holomorphy in the donor coupling [ga 57–62]: \(Q\), \(Q''\) independent of \(\beta\), \(m\).

## 5. Re-check of [ca 161–181]

| row | [ca] | re-check |
|---|---|---|
| \(\int d\chi K=1\), (F2), \(Z_{j+1}=Z_j\) | 163 | confirmed (C05.10) |
| Haar fibres, solved crossing link, 320 free per cell | 164 | confirmed (2.2); [ra 266] last-link chart gives the same \(\nu'_V\); [uv 78–79] cell factorization fails, line factorization (2.3) |
| \(Q\) real, \(Q^\dagger=Q^T\) | 165 | confirmed |
| \(QQ^\dagger=1\) | 166 | confirmed (1.1) |
| literal row weight \(\frac19\), one path | 167 | "no" confirmed (1.3); replacements (1.1), (1.5) |
| \(QC^{-1}Q^T=C^{-1}\), chir, \(C'Q=QC\), spinJ | 168 | confirmed (1.2), \(C\) site/colour-independent [mc 29–31, 49] |
| physical mean, \(3^{3/2}/81\) | 169 | scalar factors confirmed; \(\mathrm{Ad}(U_{3X\leftarrow x})\to w_x\) (2.1) |
| \(Q_b\) = product of successive blocks | 170 | confirmed (1.5), (3.1); [uv 167–169] literal fails |
| \(K_b\), \(c_b\), contacts, Ward law | 171 | confirmed (3.3)–(3.5) |
| stationary reference, conditional covariance, radius 2 | 172 | confirmed: uses only (1.1), (1.2), \(\|Q''^\dagger\|=1\): \(-\frac13C^{-1}-\frac13Q''(\frac12C^{-1})Q''^T=-\frac12C^{-1}\) [nm 85–92]; \(\frac12-\frac16Q''^\dagger Q''\) eigenvalues \(\{\frac13,\frac12\}\) [nm 105–108]; level \(b\) [nm 126–131] via (1.5); row loss \(b^{-1/2}\) [nm 215–216] |
| gauge (K3), (L1) | 173 | confirmed: \(\bar T_x(U^h)=\mathrm{Ad}\,h(c_X)\bar T_x\mathrm{Ad}\,h(x)^T\Rightarrow A_X(U^h)^{-1/2}=\mathrm{Ad}\,h(c_X)A_X^{-1/2}\mathrm{Ad}\,h(c_X)^T\); level \(j\): \(\hat h(Y)=h(bY+a_j\mathbb 1)\) by (3.1) |
| centre, charge | 174 | confirmed: \(\mathrm{Ad}(zU)=\mathrm{Ad}\,U\); \(\bar U=\varepsilon U\varepsilon^{-1}\) is the constant gauge \(h=\varepsilon\) |
| real structure (L2) | 175 | confirmed (P4) |
| cell support, internal links, independent of solved links | 176 | confirmed (1.6); independence in the middle chart only (2.2) |
| seam | 177 | confirmed, every level (1.6) |
| (F4) | 178 | "no" confirmed; §4 |
| translations (L4) | 179 | confirmed: \(R=1\), \(a=3Y\) case of [ca 47–49], sign constant on cells [ca 41–43] |
| point group (L5) | 180 | outside C05/C06; not re-checked |
| all-collar gap, kernel margin | 181 | outside C05/C06; not re-checked |

## 6. Checks

`w21_check.py` (float64 except part A; `/usr/bin/time -l python3 -I`; 3.1 s; max RSS 644 MB; log `run.log`).
- A (exact): \(\gamma(\frac1{60})=\frac{46477}{48600}\); \(\#\{d=0,\dots,4\}=(1,8,24,32,16)\); \(h(\frac1{16})=0.405198\), \(h(\frac1{64})=0.087374\); \(r_*=0.12108\) (Adm), \(0.01963\) (\(\frac19\)).
- B (Lemma 4.1, 300 samples, \(\gamma\in\{\frac19,\frac{46477}{48600},0.3\}\), \(\|H\|/\gamma\in[0.05,0.95]\)): quadrature vs principal \(2.1\times10^{-14}\) relative; \(\|(A+H)^{-1/2}\|-(\gamma-\|H\|)^{-1/2}\le-8.1\times10^{-3}\); difference bound slack \(\le-1.5\times10^{-3}\).
- C (Prop. 4.2, one cell, 6 Haar fields with \(r=\frac1{64}\), 6 near-flat fields \(e_X\in[0.0088,0.0128]\) with \(r=\frac1{16}\), all internal links perturbed with \(\|Z_\ell\|=r\)): \(\|A_X(Z)-A_X\|\le0.0020\le h(r)\); \(\|A_X(Z)^{-1/2}\|\le1.896\) against per-field \((\lambda_{\min}(A_X)-h(r))^{-1/2}\in[2.143,2.292]\) (Haar), \(\le1.0005\) against \(1.2966\) (near-flat); quadrature vs principal \(\le9.2\times10^{-15}\).
- F (line fibre, \(4\times10^5\) samples): \(E[\mathrm{tr}(U_1U_2)\mathrm{tr}U_3]\): last chart \(-0.2234\pm0.0013\), middle chart \(-0.2245\pm0.0013\), exact \(\frac12\mathrm{tr}V=-0.2254\); \(E[\mathrm{tr}(U_1U_2X)\mathrm{tr}(U_3Y)]\): \(-0.4263\), \(-0.4283\) (\(\pm0.0013\)), exact \(\frac12\mathrm{tr}(XVY)=-0.4269\); product of marginals 0.
- G (\(j=3\), \(L=(54,27,27,27)\), direction 1, Haar): \(\Phi'_2\Phi'_1\Phi'_0U=\Phi_2\Phi_1\Phi_0\tau^*_{13\mathbb 1}U\) exactly; level-3 link vs straight 27-line from \(27Y+13\mathbb 1\) (second line wraps) \(4.7\times10^{-16}\).
- D (\(L=9^4\), \(Q''_9=Q''_1(\Phi'_0U)Q''_0(U)\); Haar; near-flat \(e=0.0138\)): \(\min\lambda(A^{(0)})=0.2417,\ 1.0000\); \(\min\lambda(A^{(1)})=0.2887,\ 1.0000\); \(\|Q''_9Q''^T_9-1\|\le2.6\times10^{-15}\); \(\max_x\|9^4B_xB_x^T-1\|\), \(B_x=(Q''_9)_{Y,x}\): \(11.17\) (Haar), \(8.7\times10^{-5}\) (near-flat), uv20 \(\le8.4\times10^{-15}\); \(\langle\zeta_2\zeta_2^T\rangle+\frac49\), \(\langle\zeta_1\zeta_2^T\rangle\), \(\langle\zeta_2\zeta_1^T\rangle\) vs (3.3), (3.4) (spin factor \(C_4^{-1}\) stripped) \(\le2.3\times10^{-16}\); all links crossing 9-cell boundaries resampled: \(\|\Delta Q''_9\|=0\); one internal link resampled: \(0.75\), \(0.48\).

Claude scratch, not committed. These finite checks do not replace the proofs.
