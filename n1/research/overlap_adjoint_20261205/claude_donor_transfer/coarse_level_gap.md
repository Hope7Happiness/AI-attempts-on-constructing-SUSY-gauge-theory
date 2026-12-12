# Coarse-level gap for the centre-anchored block

Issue #305, route `adjoint_overlap`, C15 row 'coarse-level gaps'. Human operator: Li Botao. Author: Claude subagent W17 (Anthropic); host re-check of (1.1)–(1.2), Lemmas 1.1, 1.2, 1.5, (2.5)–(2.7), Theorem 2.2, Corollary 1.3, the \(N_x\le3h^2\) count, reruns of `rational_check.py` and `algebra_check.py`, §6.4 table against the run logs. Proposed for distinct non-Claude review; no gate claimed.

## 0. Setting

Route `n1/research/overlap_adjoint_20261205/` at worktree HEAD `31fdc193`: [cb] `claude_donor_transfer/centre_anchored_block.md`, [ag] `claude_donor_transfer/adjoint_gap_slack_locality.md`, [bc] `claude_donor_transfer/blocked_art_safe_certified.md`, [bm] `claude_donor_transfer/blocked_mass_law_and_index.md`, [dr] `claude_donor_transfer/distinct_review_first_step_gap.md`, [fb] `claude_donor_transfer/fine_block_gap.md`, [gr] `overlap334-gap-review.md`, [pl] `plaquette_low_mode_count.md`, [uv] `uv20_exact_blocking.md`. No donor file read.

\(D=\tfrac12(1+\mathrm{chir}\,\mathrm{sgn}H)\), \(D+D^\dagger=2D^\dagger D\), \(D\) normal, \(\|D\|\le1\) [bm 9]. \(D_m=m+(1-m)D\), \(m\in[0,1]\):
\[
D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D,\qquad \mathrm{Re}D_m-D_m^\dagger D_m=m(1-m)(1-D^\dagger D)\ge0\ \ [\text{dr }57].\tag{0.1}
\]
Blocks [cb 25–31, 99]: \(Q=Q''_0(U)\), \(P=Q^\dagger Q\); \(V=\Phi'(U)\) [cb 19–21]; \(Q_1=Q''_1(V)\), \(\Pi_1=Q_1^\dagger Q_1\); \(Q_9=Q_1Q\), \(P_9=Q_9^\dagger Q_9\); \(QQ^\dagger=Q_1Q_1^\dagger=Q_9Q_9^\dagger=1\). Periods \(L_\mu\in9\mathbb Z\).
\[
D'_m=1-Q(D_m+P)^{-1}Q^\dagger\ \ [\text{bm }9\ (P)],\qquad c_2(U):=\inf_{m\in[0,1]}\lambda_{\min}(D'^\dagger_mD'_m+\Pi_1),\qquad \mu_9(U):=\lambda_{\min}(D^\dagger D+P_9).
\]
\(e:=\max_f\|1-\mathrm{Ad}\,U_f\|=g(\max_p\|1-U_p\|)\), \(g(a)=a\sqrt{4-a^2}\) [ag 36–47]; Adm: \(e\le g(\tfrac1{120})<\tfrac1{60}\) [cb 9]. \(\lambda_n:=2-2\cos\frac\pi n\); \(B(e):=1-\sqrt{1-30e}\); \(\gamma(e)\) of [cb 90–92]; \(n_A(e):=\gamma(e)^{-1/2}-1\).

Inputs:
\[
c'':=\lambda_{\min}(D^\dagger D+P)>\tfrac1{116}\ \text{on Adm [cb 123–125]};\qquad \mathrm{Re}(D_m+P)\overset{(0.1)}\ge D_m^\dagger D_m+P\ge(1-m^2)(D^\dagger D+P)+m^2\ge c''.\tag{0.2}
\]
\[
L:=\sum_\mu\big(1-\tfrac12(T_\mu+T_\mu^\dagger)\big)\le14D^\dagger D+B(e).\tag{0.3}
\]
(0.3): [pl 30–33]; \(H_0^\dagger H_0=H^2\ge1-30e\), \(H_0H_0^\dagger=\mathrm{chir}\,H^2\mathrm{chir}\ge1-30e\) [ag 44–47] \(\Rightarrow S,X\ge\sqrt{1-30e}\), \(1-\tfrac12(S+X)\le B(e)\); \(2DSD^\dagger\le14DD^\dagger=14D^\dagger D\) (\(\|S\|\le7\) [ag 58], \(D\) normal).

Route: identities (1.1)–(1.2). They are \(D_m'^{-1}=1+QD_m^{-1}Q^\dagger\) [gr 32; dr 60] when \(D_m\) is invertible, and need no inverse of \(D\) at \(m=0\). \(\hat V\) enters only through (1.2). No locality, no free comparison.

## 1. Exact lift

\(u\) on level 1, \(w:=(D_m+P)^{-1}Q^\dagger u\):
\[
(D_m+P)w=Q^\dagger u\ \overset{Q\,\cdot}{\Longrightarrow}\ QD_mw+Qw=u:\qquad D'_mu=QD_mw,\quad Qw=u-D'_mu,\quad D_mw=Q^\dagger(u-Qw)=Q^\dagger D'_mu.\tag{1.1}
\]
\[
\langle u,D'_mu\rangle=\langle(D_m+P)w,D_mw\rangle=\|D_mw\|^2+\langle w,D_mw\rangle\quad(PD_mw=D_mw)\ \overset{(0.1)}{\Longrightarrow}\ \mathrm{Re}\,D'_m\ge2D'^\dagger_mD'_m.\tag{1.2}
\]
\(m=0\): equality, \(D'+D'^\dagger=4D'^\dagger D'\) [bc 181–188].

**Lemma 1.1 (lift).** \(t\ge0\), \(0<\beta\le1\), \(D_m^\dagger D_m+tP_9\ge\beta\) \(\Rightarrow\)
\[
D'^\dagger_mD'_m+\Pi_1\ge\frac{\beta}{(\sqrt\beta+\sqrt{1+2t})^2}.
\]
Proof. \(\|u\|=1\), \(a=\|D'_mu\|\), \(b=\|Q_1u\|\), \(s=a^2+b^2\); \(s\ge1\) trivial. \(s<1\), (1.1):
\[
\|D_mw\|=a,\qquad\|Q_9w\|=\|Q_1(u-D'_mu)\|\le b+a,\qquad\|w\|\ge\|Qw\|\ge1-a\ge1-\sqrt s,
\]
\[
\beta(1-\sqrt s)^2\le a^2+t(a+b)^2\le(1+2t)a^2+2tb^2\le(1+2t)s\ \Rightarrow\ \sqrt s\ge\frac{\sqrt\beta}{\sqrt\beta+\sqrt{1+2t}}.\ \blacksquare
\]
\(m\)-uniformity: \(D_m^\dagger D_m+tP_9\overset{(0.1)}\ge(1-m^2)(D^\dagger D+tP_9)+m^2\); the hypothesis at \(m=0\) gives it for all \(m\in[0,1]\).

**Lemma 1.2 (converse, \(m=0\)).** \(\mu_9<c''\Rightarrow\lambda_{\min}(D'^\dagger D'+\Pi_1)\le\dfrac{\mu_9}{c''^2(c''-\mu_9)}\).

Proof. \((D^\dagger D+P_9)w=\mu_9w\), \(\|w\|=1\); \(\|Qw\|^2=\langle w,Pw\rangle\ge c''-\|Dw\|^2\ge c''-\mu_9\);
\[
Pw=(D+P)w-Dw\ \Rightarrow\ D'Qw=Qw-Q(D+P)^{-1}Pw=Q(D+P)^{-1}Dw;\qquad\|(D+P)^{-1}\|\overset{(0.2)}\le\tfrac1{c''};\qquad Q_1Qw=Q_9w;
\]
\[
\|D'Qw\|^2+\|Q_1Qw\|^2\le\tfrac1{c''^2}\|Dw\|^2+\|Q_9w\|^2\le\tfrac{\mu_9}{c''^2};\ \text{divide by }\|Qw\|^2.\ \blacksquare
\]

**Corollary 1.3.** \(\mathcal F\subset\mathrm{Adm}\), any periods in \(9\mathbb Z\): \(\inf_{\mathcal F}c_2>0\iff\inf_{\mathcal F}\mu_9>0\).
(\(\Leftarrow\): Lemma 1.1, \(t=1\), \(\beta=\mu_9\le1\): \(c_2\ge\mu_9/(\sqrt{\mu_9}+\sqrt3)^2\). \(\Rightarrow\): Lemma 1.2 on \(\mu_9<\frac1{232}\): \(c_2\le2\cdot116^3\mu_9\).)

**Lemma 1.4 (kernel, \(m=0\)).** \(\ker(D'^\dagger D'+\Pi_1)=Q(\ker D\cap\ker Q_9)\); \(Q\) injective on \(\ker D\).

Proof. \(\subset\): \(D'u=0=Q_1u\overset{(1.1)}\Rightarrow Dw=0\), \(Qw=u\), \(Q_9w=Q_1u=0\). \(\supset\): \(w\in\ker D\cap\ker Q_9\), \(u=Qw\Rightarrow(D+P)w=Q^\dagger u\), \(D'u=QDw=0\), \(Q_1u=Q_9w=0\). \(\ker D\cap\ker Q=0\) by (0.2). \(\blacksquare\)

**Lemma 1.5 (next inverse).**
\[
\mathrm{Re}(D'_m+\tfrac13\Pi_1)\overset{(1.2)}\ge2D'^\dagger_mD'_m+\tfrac13\Pi_1\ge\tfrac13(D'^\dagger_mD'_m+\Pi_1)\ \Rightarrow\ \|(D'_m+\tfrac13\Pi_1)^{-1}\|\le\frac3{c_2};
\]
\(\tfrac13=c_3\) [uv 186]; \(3(3D'_m+\Pi_1)^{-1}=(D'_m+\tfrac13\Pi_1)^{-1}\) is the second-step inverse, (5.1).

## 2. Fine 9-block chain

\(\Lambda^{(9)}_Y=9Y+\{0,\dots,8\}^4=C_Y+\{-4,\dots,4\}^4\), \(C_Y=9Y+4\mathbb 1=c_{3Y+\mathbb 1}\). \(x\in\Lambda_X\subset\Lambda^{(9)}_Y\): \(o=x-c_X\), \(O=X-(3Y+\mathbb 1)\), \(x-C_Y=o+3O\), \(d_0=|J(o)|\), \(d_1=|J(O)|\). Rows [cb 25–31, 99]:
\[
(Q_9\psi)(Y)=\frac1{81}\sum_{x\in\Lambda^{(9)}_Y}\big(1_4\otimes A^{(1)-1/2}_Y\tilde R_x\big)\psi(x),\qquad\tilde R_x=\bar T^{(1)}_X(V)\,A_X^{-1/2}\,\bar T_x(U),
\]
\(\bar T^{(1)}_X(V)=\frac1{d_1!}\sum_\Pi T_{P_\Pi(X)}(V)\); one coarse step \(=T\) of the straight fine 3-step path between cell centres [cb 19–21].
Centre tree: \(t(x)\) = straight path \(x\to C_Y\), axes \(1,2,3,4\) in this order; \(g(x)=T_{t(x)}(U)\); \(\tilde v=gv\); \(\nabla^t,\nabla^0\) as [cb 137].

(2.1) Internal edge \(x,x+\hat\mu\in\Lambda^{(9)}_Y\), \(h=g(x)\mathrm{Ad}\,U(x,\mu)g(x+\hat\mu)^T\) ([cb 131–136]: \(\sum_{\nu<\mu}|x_\nu-C_\nu|\) face swaps in the box of \(x,C_Y\), exact backtrack):
\[
\|h-1\|\le\sum_{\nu<\mu}|x_\nu-C_\nu|\,e\le4(\mu-1)e,\qquad\sum_\mu16(\mu-1)^2=224 .
\]
(2.2) \(\|\nabla^t\tilde v\|\ge\|\nabla^0\tilde v\|-\sqrt{224}\,e\|v\|\).

(2.3) Neumann spectrum of the 9-path \(\{2-2\cos\frac{\pi k}9\}_{k=0}^8\); \(\Pi_0\) = \(\Lambda^{(9)}\)-constants, \(p_0=\|\Pi_0\tilde v\|^2\), \(\|v\|=1\): \(\|\nabla^0\tilde v\|^2\ge\lambda_9(1-p_0)\).

**Lemma 2.1.** \(\tilde R_xg(x)^T=1+E_x\),
\[
\|E_x\|\le N(o,O)\,e+n_A(e),\qquad N(o,O)=\delta_{d_0}+9\delta_{d_1}+3\#\{(\nu,\mu):\nu\in J(o),\ \mu\in J(O),\ \nu>\mu\},\quad\delta_d=\tfrac{d(d-1)}4 .
\]
Proof. (i) \(\gamma(e)\le A_X\le1\) [cb 90–92], \(\|\bar T\|\le1\): \(\|\tilde R_x-\bar T^{(1)}_X\bar T_x\|\le\|A_X^{-1/2}-1\|\le n_A\).
(ii) \(\bar T^{(1)}_X\bar T_x=(d_0!\,d_1!)^{-1}\sum_{\pi,\Pi}T_{w(\pi,\Pi)}(U)\), \(w(\pi,\Pi)\) = \(p_\pi(x)\) followed by three unit steps \(-O_\mu\hat\mu\) for \(\mu=\Pi(1),\dots,\Pi(d_1)\): fine path \(x\to c_X\to C_Y\).
(iii) Stable sort of the step word by axis: one adjacent swap of steps on distinct axes changes \(T\) by \(\le e\) [cb 88]; the \(\mu\)-coordinate of every intermediate vertex is a prefix sum of the \(\mu\)-steps in original order, in \([x_\mu,c_{X,\mu}]\cup[c_{X,\mu},C_\mu]\subset C_\mu+[-4,4]\): all faces in \(\Lambda^{(9)}_Y\). Sorted word = \(t(x)\) with backtracks (exact): \(T=g(x)\).
(iv) Swaps \(=\mathrm{inv}\,w(\pi,\Pi)\); average over \(\pi,\Pi\): \(\delta_{d_0}\) (fine–fine), \(9\delta_{d_1}\) (\(3\times3\) unit pairs per inverted coarse axis pair), \(3\) per \(\nu\in J(o),\mu\in J(O),\nu>\mu\) (fine before coarse). \(\blacksquare\)

(2.4) Exact enumeration over \(\Lambda^{(9)}_Y\cong\{-1,0,1\}^4\times\{-1,0,1\}^4\) (`constants.py`; formula of Lemma 2.1 = average inversion count on all \(3^8\) pairs):
\[
9^{-4}\sum_xN=\tfrac{64}3,\qquad9^{-4}\sum_xN^2=\tfrac{16604}{27},\qquad\max N=48 .
\]
(2.5) \(Q_9=A^{(1)-1/2}\tilde Q_9\), rows of \(\tilde Q_9\) \(=\tilde R_x/81\), \(A^{(1)}\) invertible [cb 90] \(\Rightarrow P_9\) = projection onto \(\mathrm{Ran}\,\tilde Q_9^\dagger\). \(m_Y=9^{-4}\sum_{\Lambda^{(9)}_Y}\tilde v\), \(\omega(x)=(1+E_x)^Tm_Y=g(x)(\tilde Q_9^\dagger(81m))(x)\), \(p_9=\|P_9v\|^2\):
\[
\sqrt{1-p_9}\le\|\tilde v-\omega\|\le\|\tilde v-m\|+\Big(\sum_Y|m_Y|^2\sum_{x\in\Lambda^{(9)}_Y}\|E_x\|^2\Big)^{1/2}\le\sqrt{1-p_0}+\varepsilon_E\sqrt{p_0},
\]
\[
\Big(\sum_{x\in\Lambda^{(9)}_Y}\|E_x\|^2\Big)^{1/2}\le e\Big(\sum_xN^2\Big)^{1/2}+81\,n_A=81\,\varepsilon_E,\qquad\varepsilon_E:=\sqrt{\tfrac{16604}{27}}\,e+n_A(e),\qquad\sum_Y|m_Y|^2=9^{-4}p_0 .
\]
(2.6) \(L_4\in9\mathbb Z\): no seam sign on internal edges [cb 119]; \(T_\mu=s_\mu(1_4\otimes\mathrm{Ad}\,U)\) [cb 9]:
\[
\langle v,Lv\rangle=\tfrac12\sum_\mu\|(1-T_\mu)v\|^2\ge\tfrac12\|\nabla^t\tilde v\|^2\ge\tfrac12\big[\sqrt{\lambda_9(1-p_0)}-\sqrt{224}\,e\big]_+^2\ge\tfrac{\lambda_9}2\big[\sqrt{1-p_9}-\kappa_9e\big]_+^2,
\]
\[
\kappa_9e:=\sqrt{224/\lambda_9}\;e+\varepsilon_E\qquad(\sqrt{1-p_0}\ge\sqrt{1-p_9}-\varepsilon_E).
\]
(2.7) \([\sqrt{1-p}-b]_+^2\ge(1-b)^2-p\), \(0\le b\le1\) [gr 22; cb 146].

**Theorem 2.2.** \(\kappa_9e\le1\Rightarrow\) for all \(m\in[0,1]\)
\[
D_m^\dagger D_m+\tfrac{\lambda_9}{28}P_9\ge\beta(e):=\frac{\tfrac{\lambda_9}2(1-\kappa_9e)^2-B(e)}{14};\qquad Dv=0\Rightarrow\|P_9v\|^2\ge\Big[1-\Big(\sqrt{\tfrac{2B(e)}{\lambda_9}}+\kappa_9e\Big)^2\Big]\|v\|^2 .
\]
Proof. (2.6), (0.3), (2.7): \(14\|Dv\|^2+B(e)\ge\frac{\lambda_9}2\big((1-\kappa_9e)^2-p_9\big)\). Mass: remark after Lemma 1.1. Kernel: \(\frac{\lambda_9}2[\sqrt{1-p_9}-\kappa_9e]_+^2\le B(e)\). \(\blacksquare\)

## 3. Explicit region

\(R_2:=\{U:\|1-U_p\|\le10^{-3}\ \forall p\}\subset\mathrm{Adm}\); on \(R_2\) coarse plaquettes \(\|1-V_p\|\le9\cdot10^{-3}\) (\(3\times3\) loop, 9 face swaps).

**Theorem 3.1.** \(U\in R_2\), \(L_\mu\in9\mathbb Z\), \(m\in[0,1]\):
(a) \(D_m^\dagger D_m+\frac{\lambda_9}{28}P_9\ge10^{-3}\);
(b) \(D'^\dagger_mD'_m+\Pi_1\ge\frac1{1074}\);
(c) \(\|(D'_m+\frac13\Pi_1)^{-1}\|\le3222\);
(d) \(u\in\ker D'_0\Rightarrow\|\Pi_1u\|^2\ge0.278\|u\|^2\); spectrum of the Gram of \(\Pi_1\) on \(\ker D'_0\) in \([0.278,1]\).

Proof (exact rationals, each square root checked by squaring; `rational_check.py`).
\[
e\le g(10^{-3})\le\tfrac1{500};\qquad B(e)\le1-0.9695=0.0305\quad(0.9695^2\le0.94);
\]
\[
\tfrac{\lambda_9}2=1-\cos\tfrac\pi9\ge0.0603047\quad(\pi\ge3.14159,\ \cos x\le1-\tfrac{x^2}2+\tfrac{x^4}{24});\qquad\sqrt{\lambda_9}\ge0.3472,\ \sqrt{224}\le14.967\ \Rightarrow\ \sqrt{224/\lambda_9}\le43.108;
\]
\[
\sqrt{16604/27}\le24.8;\quad(1.00268)^2\gamma(\tfrac1{500})\ge1\Rightarrow n_A\le0.00268;\quad\varepsilon_E\le0.05228;\quad\kappa_9e\le0.13850;
\]
\[
\tfrac{\lambda_9}2(1-\kappa_9e)^2\ge0.044757\ \Rightarrow\ 14\beta\ge0.014257\ \Rightarrow\ \beta\ge0.0010184\ge10^{-3}:\ \text{(a)}.
\]
\[
t=\tfrac{\lambda_9}{28}\le\tfrac{(\pi/9)^2}{28}\le0.0043517,\quad\sqrt{1+2t}\le1.0044,\quad\sqrt{10^{-3}}\le0.03163;\quad\beta\mapsto\tfrac{\beta}{(\sqrt\beta+\sqrt{1+2t})^2}\ \text{increasing};
\]
\[
\text{Lemma 1.1: }c_2\ge\frac{10^{-3}}{(0.03163+1.0044)^2}\ge9.3165\cdot10^{-4}\ge\tfrac1{1074}:\ \text{(b)};\qquad\text{Lemma 1.5: }3\cdot1073.36\le3222:\ \text{(c)}.
\]
(d): \(u\in\ker D'_0\overset{(1.1)}\Rightarrow Dw=0\), \(Qw=u\); \(\|Q_1u\|^2=\|Q_9w\|^2\ge p_9\|w\|^2\ge p_9\|u\|^2\); \(\sqrt{2B/\lambda_9}\le0.7112\); \(p_9\ge1-(0.7112+0.13850)^2\ge0.27802\). \(\blacksquare\)

Floating point (`levelj.py`): \(\beta(e)>0\iff e<e^*_1=2.634\cdot10^{-3}\iff\max_p\|1-U_p\|<1.317\cdot10^{-3}\approx\frac1{759}\).

## 4. Where the argument breaks

(4.1) For every \(\kappa_9\ge0\): \(\beta(e)\le\frac1{14}\big[\frac{\lambda_9}2-B(e)\big]\);
\[
\tfrac{\lambda_9}2>B(e)\iff\sqrt{1-30e}>\cos\tfrac\pi9\iff e<e_0:=\tfrac1{30}\sin^2\tfrac\pi9=3.8993\cdot10^{-3}\quad(\max_p\|1-U_p\|<\eta_0,\ g(\eta_0)=e_0,\ \eta_0=1.94963\cdot10^{-3}).
\]
Theorem 2.2 is void for \(e\ge e_0\). Adm cap: \(g(\frac1{120})=1.66665\cdot10^{-2}=4.274\,e_0\).

(4.2) At \(e=g(\frac1{120})\): \(B(e)=0.292890>0.0610\ge\frac{\lambda_9}2\); \(\big(\sqrt{224/\lambda_9}+\sqrt{16604/27}\big)e=(43.095+24.798)\cdot0.0166665=1.1315>1\). Both the additive polar defect (0.3) and the gradient transfer (2.1)–(2.5) fail. First step [cb 145–150]: \(\frac{\lambda_3}2=\frac12>1-\frac1{\sqrt2}\ge B(e)\), \(\kappa e<\frac9{100}\).

(4.3) Sharpness of (2.1) and Lemma 2.1 (numerical, §6.3): aligned abelian field at the cap, tree chords\(/e=(0,3.999,7.994,11.98)\) against \((0,4,8,12)\); \(\max_x\|E_x\|/(Ne+n_A)=0.944\).

(4.4) Theorem 2.2 on all of Adm needs both (i) \(L\le14D^\dagger D+B'\) with \(B'<\frac{\lambda_9}2(1-\kappa_9e)^2\) and (ii) \(\kappa_9e<1\). [ag 44–50] gives \(B'=B(e)\), \(=0.2929\) at the cap; (2.1)–(2.5) give \(\kappa_9e\ge1.13\) at the cap. Open statement on Adm: \(\inf_{\mathrm{Adm}}\mu_9>0\), equivalent to \(\inf_{\mathrm{Adm}}c_2>0\) (Corollary 1.3).

(4.5) \(\mathrm{rank}\,P_9=12|\Lambda|/9^4\). \(\dim\ker D(U)>12|\Lambda|/9^4\Rightarrow\ker D\cap\ker Q_9\ne0\overset{\text{L. 1.4}}\Longrightarrow c_2(U)=0\). Level \(j+1\) (Lemma 5.4): \(\dim\ker D>12|\Lambda|/3^{4(j+1)}\Rightarrow\min_{2\le k\le j+1}c_k(U)=0\). Existence of such \(U\in\mathrm{Adm}\): [zero_mode_obstruction.md](zero_mode_obstruction.md): yes at \(B=27\) (six-plane constant flux, \(L_\mu\in756\mathbb Z\), \(\min(c_2,c_3)=0\)) and \(B=81\); \(B=9\) undecided.

## 5. Level \(j\)

\(b=3^j\), \(B=3^{j+1}\), \(h=\frac{B-1}2=a_{j+1}\) [cb 99]; \(s_b=\frac2{b-1}\), \(c_b=\frac{1-b^{-1}}2\), \(c_bs_b=\frac1b\), \(c_{3b}=\frac{1+c_b}3\) [uv 182–191; bm 9 (P\(_b\))]. \(Q_b=Q''_{j-1}(V_{j-1})\cdots Q''_0(U)\), \(P_b=Q_b^\dagger Q_b\); \(Q^{(j)}=Q''_j(V_j)\), \(\Pi_j=Q^{(j)\dagger}Q^{(j)}\); \(Q_B=Q^{(j)}Q_b\), \(P_B=Q_B^\dagger Q_B\). \(L_\mu\in3^{j+1}\mathbb Z\).
\[
D^{(b)}_m=1-s_bQ_b(D_m+s_bP_b)^{-1}Q_b^\dagger,\qquad c_{j+1}(U):=\inf_m\lambda_{\min}(D^{(b)\dagger}_mD^{(b)}_m+\Pi_j),\qquad D^{(3)}_m=D'_m .
\]
Existence: \(\mu_b:=\lambda_{\min}(D^\dagger D+P_b)\); \(\mathrm{Re}(D_m+s_bP_b)\overset{(0.1)}\ge s_b(D_m^\dagger D_m+P_b)\ge s_b\mu_b\) (\(s_b\le1\)).

(5.1) Composition. \(M_3:=3D'_m\), \(M_{3b}:=3-3Q^{(j)}(M_b+\Pi_j)^{-1}Q^{(j)\dagger}\). Then \(M_b=D^{(b)}_m/c_b\).
Proof. Induction on \(j\); \(m>0\): \(D_m\) invertible [dr 57]. \(QQ^\dagger=1\), \(P=Q^\dagger Q\):
\[
(1+sQD_m^{-1}Q^\dagger)(1-sQ(D_m+sP)^{-1}Q^\dagger)=1+sQD_m^{-1}\big[(D_m+sP)-D_m-sP\big](D_m+sP)^{-1}Q^\dagger=1 .
\]
\(K_b:=Q_bD_m^{-1}Q_b^\dagger\): \(M_b^{-1}=c_b(1+s_bK_b)\) (identity with \(Q_b,s_b\)); \(M_{3b}=3(1+Q^{(j)}M_b^{-1}Q^{(j)\dagger})^{-1}\) (identity with \(Q^{(j)}\), \(s=1\), \(D_m\to M_b\));
\[
M_{3b}^{-1}=\tfrac13+\tfrac{c_b}3+\tfrac{c_bs_b}3K_{3b}=c_{3b}(1+s_{3b}K_{3b}).
\]
\(m=0\): continuity (inverses exist on the regions of Theorem 5.1). \(\blacksquare\) \(M_b^\dagger M_b+\Pi_j\ge D^{(b)\dagger}_mD^{(b)}_m+\Pi_j\) (\(c_b<1\)).

(5.2) \(w:=(D_m+s_bP_b)^{-1}Q_b^\dagger u\):
\[
D^{(b)}_mu=Q_bD_mw,\quad D_mw=Q_b^\dagger D^{(b)}_mu,\quad s_bQ_bw=u-D^{(b)}_mu,\quad\mathrm{Re}\,D^{(b)}_m\ge(1+s_b)D^{(b)\dagger}_mD^{(b)}_m
\]
(as (1.1)–(1.2); \(1+s_b=\frac{b+1}{b-1}\) [bm 19]).

**Lemma 5.1.** \(D_m^\dagger D_m+tP_B\ge\beta\), \(0<\beta\le1\) \(\Rightarrow D^{(b)\dagger}_mD^{(b)}_m+\Pi_j\ge\beta/(\sqrt\beta+\sqrt{s_b^2+2t})^2\).
Proof. Lemma 1.1 with \(\|w\|\ge\|Q_bw\|\ge(1-a)/s_b\), \(\|Q_Bw\|\le(a+b)/s_b\): \(\beta(1-a)^2\le s_b^2a^2+t(a+b)^2\le(s_b^2+2t)s\). \(\blacksquare\)

**Lemma 5.2.** \(\mathrm{Re}(D^{(b)}_m+c_b\Pi_j)\ge(1+s_b)D^{(b)\dagger}_mD^{(b)}_m+c_b\Pi_j\ge c_b(D^{(b)\dagger}_mD^{(b)}_m+\Pi_j)\Rightarrow\|(M_b+\Pi_j)^{-1}\|=c_b\|(D^{(b)}_m+c_b\Pi_j)^{-1}\|\le1/c_{j+1}\).

**Lemma 5.3 (kernel, \(m=0\)).** \(\ker(D^{(b)\dagger}D^{(b)}+\Pi_j)=Q_b(\ker D\cap\ker Q_B)\).
Proof. \(\subset\): \(Dw=0\), \(u=Q_b(s_bw)\), \(Q_B(s_bw)=Q^{(j)}u=0\). \(\supset\): \(w\in\ker D\cap\ker Q_B\), \(u=Q_bw\): \((D+s_bP_b)(w/s_b)=Q_b^\dagger u\), \(D^{(b)}u=Q_bD(w/s_b)=0\), \(Q^{(j)}u=Q_Bw=0\). \(\blacksquare\)

**Lemma 5.4.** \(U\in\mathrm{Adm}\), \(\ker D\cap\ker Q_B\ne0\Rightarrow\min_{2\le k\le j+1}c_k(U)=0\).
Proof. \(k_0=\min\{k:\ker D\cap\ker Q_{3^k}\ne0\}\in[2,j+1]\) (\(k_0\ge2\) by (0.2)); \(\mu_{3^k}>0\) for \(k<k_0\) (finite dimension) \(\Rightarrow D^{(3^{k_0-1})}\) exists; \(w\in\ker D\cap\ker Q_{3^{k_0}}\), \(Q_{3^{k_0-1}}w\ne0\); Lemma 5.3 \(\Rightarrow c_{k_0}=0\). \(\dim\ker D>\mathrm{rank}\,P_B=12|\Lambda|/B^4\Rightarrow\ker D\cap\ker Q_B\ne0\). \(\blacksquare\)

(5.3) Fine \(B\)-chain. \(\Lambda^{(B)}_Y=BY+\{0,\dots,B-1\}^4=C_Y+\{-h,\dots,h\}^4\). Steps (2.1)–(2.7) with:
- chords \(\le\sum_{\nu<\mu}|x_\nu-C_\nu|e\le h(\mu-1)e\), \(\sum_\mu h^2(\mu-1)^2=14h^2\);
- Neumann gap \(\lambda_B\);
- \(\tilde R_x=\bar T^{(j)}A^{(j-1)-1/2}\bar T^{(j-1)}\cdots A^{(0)-1/2}\bar T^{(0)}_x\) (\(A^{(j)}\) dropped as in (2.5)); level-\(k\) faces are \(3^k\times3^k\) fine loops, chord \(\le9^ke\); \(A^{(k)}\ge\gamma(9^ke)\) [cb 90] for \(9^ke\le\frac13\); \(\|\tilde R_x-\bar T^{(j)}\cdots\bar T^{(0)}\|\le\prod_{k<j}\gamma(9^ke)^{-1/2}-1=:n_A^{(j)}\);
- Lemma 2.1 for the hierarchical word (level-\(k\) steps of length \(3^k\); prefix-sum containment in \(\Lambda^{(B)}_Y\)): \(\|E_x\|\le N_xe+n_A^{(j)}\), \(N_x=\sum_k9^k\delta_{d_k}+\sum_{k<l}3^{k+l}\#\{\nu\in J_k,\mu\in J_l,\nu>\mu\}\);
- \(N_x\le3h^2\): axes \(\nu>\mu\) contribute \(\le\sum_{k<l}3^{k+l}+\frac12\sum_k9^k=\frac12\big(\sum_{k=0}^j3^k\big)^2=\frac{h^2}2\); 6 pairs;
- \(\kappa_Be:=\big(\sqrt{14}\,h/\sqrt{\lambda_B}+3h^2\big)e+n_A^{(j)}\), \(\beta_B(e):=\frac1{14}\big[\frac{\lambda_B}2(1-\kappa_Be)^2-B(e)\big]\), \(t_B=\frac{\lambda_B}{28}\): \(\kappa_Be\le1\Rightarrow D_m^\dagger D_m+t_BP_B\ge\beta_B(e)\).

**Theorem 5.1.** \(j\ge1\), \(L_\mu\in3^{j+1}\mathbb Z\), \(e\le9^{-j}/100\) (\(\Leftarrow\max_p\|1-U_p\|\le9^{-j}/200\)), \(m\in[0,1]\): \(D^{(b)}_m\) exists, \(9^j\beta_B\ge0.018918\), \(c_{j+1}(U)\ge0.0019\), \(\|(M_b+\Pi_j)^{-1}\|\le527\).

Proof (`rational_check.py`). \(x:=9^je\le\frac1{100}\), \(X:=\frac\pi{2B}\le\frac\pi{18}\), \(B^2=9\cdot9^j\):
\[
9^j\tfrac{\lambda_B}2=9^j\,2\sin^2X\ge\tfrac{\pi^2}{18}(1-\tfrac{X^2}6)^2\ge0.542757;\qquad\sqrt{\lambda_B}\ge\tfrac{\pi(1-X^2/6)}B\Rightarrow\tfrac{\sqrt{14}h}{\sqrt{\lambda_B}}\le\tfrac{\sqrt{14}B^2}{2\pi(1-X^2/6)};\quad3h^2\le\tfrac34B^2;\quad B^2e=9x;
\]
\[
\gamma(y)\ge1-\tfrac83y,\ \sum_{k<j}9^k<\tfrac{9^j}8\ \Rightarrow\ \log(1+n_A^{(j)})\le z:=\frac{x/6}{1-8x/27},\ n_A^{(j)}\le z+z^2;\qquad\kappa_Be\le0.123046;
\]
\[
B(e)=\frac{30e}{1+\sqrt{1-30e}}\le\frac{15e}{1-15e}\le9^{-j}\frac{15x}{1-15x/9};\qquad9^j\beta_B\ge\tfrac1{14}\big[0.542757(1-0.123046)^2-0.152543\big]\ge0.0189189;
\]
\[
9^js_b^2=\frac4{(1-3^{-j})^2}\le9,\quad9^jt_B\le\frac{\pi^2}{252}\ \Rightarrow\ 9^j(s_b^2+2t_B)\le9.07833;\qquad c_{j+1}\overset{\text{L. 5.1}}\ge\frac{0.0189189}{(0.13755+3.0131)^2}\ge0.0019058 .
\]
Existence of \(D^{(b)}_m\): \(j=1\) (0.2); \(j\ge2\): Theorem 5.1 at \(j-1\) (\(9^{-j}/100\le9^{-(j-1)}/100\)) \(\Rightarrow\mu_b\ge\beta_b>0\) (\(t_b\le1\)). Last claim: Lemma 5.2, \(1/0.0019058\le527\). \(\blacksquare\)

Recursion \(c_{j+1}\leftarrow c_j\): not derived; Theorem 5.1 bounds \(c_{j+1}\) from the fine \(B\)-chain, \(c_j\) enters only through existence of \(D^{(b)}\). Lower bound \(0.0019\) uniform in \(j\) on \(e\le9^{-j}/100\); for fixed \(e>0\) the chain is void once \(30e\ge\sin^2\frac\pi{3^{j+1}}\) (as (4.1)); at \(e=0\) it holds for all \(j\).

Floating point (`levelj.py`; RMS of \(N\) in place of \(3h^2\), \(\beta_B(e^*_j)=0\)):

| \(j\) | \(B\) | \(e^*_j\) | \(9^je^*_j\) | \(c_{j+1}(0)\ge\) | \(c_{j+1}(e^*_j/2)\ge\) |
|---|---|---|---|---|---|
| 1 | 9 | \(2.634\cdot10^{-3}\) | 0.02370 | 0.00376 | \(1.93\cdot10^{-3}\) |
| 2 | 27 | \(2.887\cdot10^{-4}\) | 0.02338 | 0.00644 | \(3.32\cdot10^{-3}\) |
| 3 | 81 | \(3.179\cdot10^{-5}\) | 0.02318 | 0.00744 | \(3.84\cdot10^{-3}\) |
| 4 | 243 | \(3.521\cdot10^{-6}\) | 0.02310 | 0.00779 | \(4.02\cdot10^{-3}\) |

## 6. Numerical evidence (floating point; not proofs)

### 6.1 Free field, Fourier (`free_fourier.py`, `free_inf.py`)

\(D(p)=\frac12\big(1+(b+i\textstyle\sum_\mu\gamma_\mu\sin p_\mu)/\omega\big)\), \(b=3-\sum_\mu\cos p_\mu\) [fb 21]; block symbol \(\hat w(p)=e^{ip\cdot\mathbb 1}\prod_\mu\frac{1+2\cos p_\mu}3\); aliases \(p_l=\frac{P+2\pi l}3\), \(l\in\{0,1,2\}^4\); \(D'^\dagger D'(P)=\big(4+|\mathcal B(P)|^2\big)^{-1}\), \(\mathcal B_\mu=\sum_l|\hat w(p_l)|^2\sin p_{l,\mu}/(\omega_l+b_l)\); level-1 and fine-9 gaps from the 81-alias rank-one secular equation.

| fine periods | \(\lambda_{\min}(D^\dagger D+P)\) | \(c_2(1)\) | \(\mu_9(1)\) |
|---|---|---|---|
| (3,3,3,6) | 0.41323863310 | | |
| (9,9,9,9) | 0.25 | 0.0322580645 | 0.0301536896 |
| (9,9,9,18) | 0.269150949 | 0.0679407267 | 0.0603880382 |
| \(18^4\) | 0.2594167 | 0.0410336350 | 0.0381727477 |
| (18,18,18,36), \(36^4\) | 0.2523734 (\(36^4\)) | 0.0344506595 | 0.0321636910 |
| \(54^4\) | | 0.0332324231 | 0.0310474555 |
| inf over continuous momenta | \(\frac14\) at \(P=(\pi,0,0,0)\) | 0.032258064516129 (\(=\frac1{31}\) to \(10^{-16}\); not derived) | \(0.0301536896=\sin^2\frac\pi{18}=\frac{\lambda_9}4\) |

Free field against the bounds: Theorem 2.2 at \(e=0\): \(\beta(0)=\frac{\lambda_9}{28}=0.00431\); Lemma 1.1 at \(t=1\), \(\beta=\frac{\lambda_9}4\): \(c_2\ge0.0083\); numerical \(c_2=\frac1{31}\).

### 6.2 Constant abelian fields \(U_\mu=e^{i\alpha_\mu\sigma_3}\) (`free_fourier.gaps_twisted`)

Charge sectors \(q\in\{0,\pm2\}\), \(p\to p+q\alpha\).
- (9,9,9,18), \(\alpha=(0,0,0,\frac\pi{36})\): \(q=\pm2\) momenta contain \(p=0\), \(\ker D\ne0\); sector values \((\lambda_{\min}(D^\dagger D+P),c_2,\mu_9)=(0.25,\,0.0322581,\,0.0301537)\).
- (9,9,9,9), \(\alpha=(0,0,0,\frac\pi{18})\): \(\ker D\ne0\); \(q=\pm2\): \((0.32509,\,0.142857,\,0.116978)\).
- Four random \(\alpha\) on (9,9,9,18) (seed 7): \(\min_qc_2\in\{0.0634,0.0494,0.0679,0.0440\}\), \(\min_q\mu_9\in\{0.0588,0.0459,0.0604,0.0409\}\).

### 6.3 Tree chords and \(E_x\) on one 9-cell (`chord_check.py`)

| field (\(\eta=\max_p\|1-U_p\|\)) | chords\(/e\) by axis (bound 0,4,8,12) | rms\(\|E_x\|/e\) (bound 26.15) | \(\max\|E_x\|/e\) | \(\max_x\|E_x\|/(Ne+n_A)\) |
|---|---|---|---|---|
| random, \(\eta=0.00718\) | (0, 1.673, 1.899, 1.974) | 0.595 | 1.524 | 0.215 |
| smooth, \(\eta=0.00825\) | (0, 2.137, 2.169, 2.658) | 1.687 | 5.241 | 0.382 |
| aligned abelian, \(F_{\mu\nu}=2\arcsin\frac1{240}\) (\(\mu<\nu\)), \(\eta=0.00833\) | (0, 3.999, 7.994, 11.98) | 8.784 | 46.18 | 0.944 |

### 6.4 Matrix-free, fine periods (9,9,9,9) (`lat9.py`, `run_fields.py`)

Sparse \(H\); Chebyshev sign on \([a,49]\), \(a=\min(1-30e,\,0.97\lambda_{\min}(H^2))\), \(|\mathrm{sgn}^2v-v|/|v|\le8.4\cdot10^{-14}\); `eigsh` (tol \(10^{-7}\)) for \(\mu_3=\lambda_{\min}(D^\dagger D+P)\), \(\mu_9\), \(\beta_{\rm num}=\lambda_{\min}(D^\dagger D+\frac{\lambda_9}{28}P_9)\); \(c_{2,\rm num}=\lambda_{\min}(D'^\dagger D'+\Pi_1)\) at \(m=0\) by `eigsh` on level 1 with GMRES (rtol \(10^{-11}\)) for \(D+P\). Validation (`test_small.py`): (3,3,3,6), \(U=1\), dense \(=\) matrix-free \(=0.4132386331\); \(\|QQ^\dagger-1\|\sim10^{-15}\). Fields: `random` = gauge-rotated \(e^{t\xi}\), \(\xi\) Gaussian; `abelhol` = gauge-rotated \(e^{i\alpha_\mu\sigma_3}e^{t\xi}\), random constant \(\alpha\); `smooth` = gauge-rotated six lowest Fourier modes; \(t\) tuned to \(\eta\).

| field (seed 11) | \(\eta\) | \(e\) | \(\lambda_{\min}(H^2)\) (tol \(10^{-3}\)) | coarse \(\eta\) | \(\mu_3\) | \(\mu_9\) | \(\beta_{\rm num}\) | \(c_{2,\rm num}\) | \(\|D'u\|\) | \(\|(D'+D'^\dagger-4D'^\dagger D')u\|\) | peak RSS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| free | 0 | 0 | 1 | 0 | 0.25000000 | 0.03015369 | 0.03015369 | 0.03225806 | 0.4651 | \(3.4\cdot10^{-12}\) | 385 MB |
| random | \(1.0\cdot10^{-3}\) | \(2.0\cdot10^{-3}\) | 0.999997 | \(1.34\cdot10^{-3}\) | 0.24999862 | 0.03015252 | 0.03015252 | 0.03225694 | 0.4657 | \(3.5\cdot10^{-12}\) | 473 MB |
| random | \(8.25\cdot10^{-3}\) | \(1.650\cdot10^{-2}\) | 0.999639 | \(1.10\cdot10^{-2}\) | 0.24999085 | 0.03014442 | 0.03014440 | 0.03224931 | 0.4657 | \(4.4\cdot10^{-12}\) | 480 MB |
| smooth | \(8.25\cdot10^{-3}\) | \(1.650\cdot10^{-2}\) | 0.999055 | \(5.12\cdot10^{-2}\) | 0.25001824 | 0.03015162 | 0.03015162 | 0.03226109 | 0.4678 | \(4.9\cdot10^{-12}\) | 518 MB |
| abelhol | \(8.25\cdot10^{-3}\) | \(1.650\cdot10^{-2}\) | 0.999932 | \(9.61\cdot10^{-3}\) | 0.25000212 | 0.03015392 | 0.00990610 | 0.03225843 | 0.4658 | \(3.5\cdot10^{-12}\) | 502 MB |

\(c_{2,\rm num}\) at \(m=0\). Random field at \(\eta=10^{-3}\) (in \(R_2\)): \(\beta_{\rm num}=0.0302\ge10^{-3}\) (Theorem 3.1(a)), \(c_{2,\rm num}=0.0323\ge\frac1{1074}\) (Theorem 3.1(b)). Fields at \(\eta=8.25\cdot10^{-3}\) lie outside every proven region.

### 6.5 Random matrices (`algebra_check.py`)

(1.1): \(8\cdot10^{-15}\); (1.2): no violation, \(m=0\) equality \(1.7\cdot10^{-15}\); Lemma 1.1: no violation, \(\min c_2/\text{bound}=1.004\) (\(t=\frac{\lambda_9}{28}\)), \(1.87\) (\(t=1\)); Lemma 1.2: no violation; (5.1): \(b=9\) \(5\cdot10^{-15}\), \(b=27\) \(8\cdot10^{-14}\); Lemma 5.1 (\(b=9\)): no violation.

Scripts (Claude scratch, not committed): `/private/tmp/claude-501/s/778581959142/scratchpad/w17/{free_fourier.py, free_inf.py, lat9.py, test_small.py, test_time.py, run_fields.py, constants.py, levelj.py, algebra_check.py, rational_check.py, chord_check.py}`.
