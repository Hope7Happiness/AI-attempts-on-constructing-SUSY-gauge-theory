# Majorana real structure at every block level: \(\tau\)-invariance of \(\mathrm{art}_b\), \(P_f\), \(\varepsilon_c\), \(\Pi_c\), \(\varepsilon_W\), \(W\)

Issue #305, route `adjoint_overlap`, C15 rows 'Grassmann/Fock' and 'blocked-level projector' (Majorana real structure at every level). Human operator: Li Botao. Author: Claude subagent W33 (Anthropic); host re-check of Lemma 2 (\(\alpha\) even, \(\beta\) odd \(\Rightarrow\tau_s(c_L(p))=c_L(-p)\)), Lemma 3, Lemma 4, the anti-automorphism step \(\tau(XY)=\tau(Y)\tau(X)\) through the tensor product and the Riesz contour (Lemmas 5–6), Lemma 8 (\(Q''\) real and spin-trivial) (by hand); replay of `w33_check.py` from [majorana_all_levels/](majorana_all_levels/) (all values equal up to timings; peak RSS 848 MB). [BAS T3] states the operator identity; Lemma 2 records that the symbol is not pointwise invariant. Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags, notation

Route `claude_donor_transfer/`: [maj] `majorana_fock_and_projector.md`, [aal] `along_all_levels.md`, [W31] `along_levels_uniform.md`, [W32] `along_consumers.md`, [BAS] `blocked_art_safe.md`, [BASC] `blocked_art_safe_certified.md`, [bus] `blocked_art_uniform_safe.md`, [biva] `blocked_involution_vs_art.md`, [ca] `centre_anchored_block.md`; parent folder: [mc] `measure_and_chiral.md`. Donor `OpenAI-chiral-20261115@986dd35e`, local copy `c15_map/src/` [W32 7]: [Cf] `YM/CF/Lattice/Cliff.lean`, [Gap] `YM/CF/Operator/Gap.lean`.
Scripts, outputs (Claude scratch `w33/`, float checks §8, not used in §1–§7): `w33_check.py` (`python3 -B w33_check.py ROUTE_DIR`, `ROUTE_DIR` = route folder, read only), `run_guard.sh` (copy of [aal] folder), `check_out.json`, `log_chk.txt`, `time_chk.txt`.

\(\Lambda\): finite torus (time antiperiodic [mc 25–26]) or \(\mathbb Z^4\); \(\mathcal H_\Lambda=\ell^2(\Lambda)\otimes\mathbb C^4\otimes\mathbb C^3\), order site → spin → colour [mc 29–31]; \(X^T\), \(\bar X\): transpose, entrywise conjugate in the product basis.
\[
S_\Lambda=1\otimes\mathrm{spinJ}\otimes1,\quad \chi_\Lambda=1\otimes\mathrm{chir}\otimes1,\quad C_\Lambda=S_\Lambda^{-1}\chi_\Lambda\ [\text{mc 33–38, 49}],\qquad \tau_\Lambda(X)=S_\Lambda X^TS_\Lambda^{-1}\ [\text{maj 11}],\qquad \tau_s(A)=\mathrm{spinJ}\,A^T\mathrm{spinJ}^{-1}\ (A\in M_4(\mathbb C)).
\]
\(\Gamma_0=\mathrm{chir}\), \(\Gamma_\mu=i\,\mathrm{chir}\,\gamma_\mu\) [W31 10], \(\slashed v=\sum_\mu v_\mu\gamma_\mu\), \(\gamma_\mu\) = donor `gammaOp` [Cf:14–30].
Levels \(b\in\{1\}\cup\{3^k:k\ge1\}\cup\{\infty\}\), \(3\cdot\infty=\infty\); [aal 11–16], [W32 214]:
\[
\mathrm{art}_L(V)=\sum_{z\in\mathbb Z^4}E_L(z)\otimes\theta_z(V),\quad \Theta_z=1_4\otimes\theta_z=\tfrac1{24}\sum_{o\in S_4}T_{o1}^{z_{o1}}\cdots T_{o4}^{z_{o4}}\ [\text{BAS Def. 2.3; biva 76}],
\]
\[
\varepsilon_b=\mathrm{sgn}\,\mathrm{art}_b(V)\ (b\ge3),\ \ \varepsilon_1=\mathrm{sgn}\,H,\ \ \varepsilon_c=\mathrm{sgn}\,\mathrm{art}_{3b}(V')\ \text{on}\ \Lambda',\ \ V'=\Phi'_3(V),\ \ Q=Q''(V),\ \ P=Q^*Q,
\]
\[
\varepsilon_W=Q^*\varepsilon_cQ+\chi_\Lambda(1-P),\quad P_f=\tfrac12(1+\varepsilon_b),\quad W=\tfrac12(1+\varepsilon_W),\quad \Pi_c^\pm=\tfrac12(1\pm\varepsilon_c),\quad W_\pm=Q^*\Pi_c^\pm Q+\tfrac12(1\pm\chi_\Lambda)(1-P).
\]

## 1. Results

**Theorem R.** \(b\in\{1\}\cup\{3^k:k\ge1\}\cup\{\infty\}\); \(\Lambda\) the level-\(b\) lattice of [aal 11] (\(L_\mu=3L^c_\mu\)) or \(\mathbb Z^4\), \(\Lambda'\) the coarse lattice; every SU(2) field \(V\).
(R1) \(\tau_\Lambda(\mathrm{art}_b(V))=\mathrm{art}_b(V)\) (\(b\ge3\)), \(\tau_\Lambda(H(V))=H(V)\) (\(b=1\)), \(\tau_{\Lambda'}(\mathrm{art}_{3b}(V'))=\mathrm{art}_{3b}(V')\) (every \(b\)).
(R2) Hypothesis (i) of [aal Thm 1, 27]:
\[
\tau_\Lambda(\varepsilon_b)=\varepsilon_b,\qquad \tau_\Lambda(P_f)=P_f,\qquad \tau_\Lambda(1-P_f)=1-P_f .
\]
(R3) Hypothesis (ii) of [aal Thm 1, 27]:
\[
\tau_{\Lambda'}(\varepsilon_c)=\varepsilon_c,\quad \tau_{\Lambda'}(\Pi_c^\pm)=\Pi_c^\pm,\quad \tau_\Lambda(\varepsilon_W)=\varepsilon_W,\quad \tau_\Lambda(W)=W,\quad \tau_\Lambda(W_\pm)=W_\pm .
\]
(R4) (R2)–(R3) hold for every \(V\) with \(\eta_b\le\eta_T\) [W31 Thm T, 21–29] and every \(V\) with \(\eta_b\le\eta_{**}\) [aal Thm 2, 44] (both imply (i)–(iii)).

**Corollary M.** \(\Lambda\) finite, \(b\) and hypotheses as in (R2)–(R3), \(I_\Lambda\) the \(12|\Lambda|\) coordinates of \(\mathcal H_\Lambda\) [mc 27–28], \(N_\Lambda=C_\Lambda\chi_\Lambda=S_\Lambda^{-1}\).
(M1) \(P\in\{P_f,1-P_f,W,1-W,W_+,W_-\}\) on \(\mathcal H_\Lambda\), \(P\in\{\Pi_c^+,\Pi_c^-\}\) on \(\mathcal H_{\Lambda'}\): star projections and
\[
N^*\bar PN=\tau(P)=P,\qquad C\,P^TC^{-1}=\chi P\chi ;
\]
[maj T2.4(b)–(d), 51–57] hold at level \(b\) with this \(P\) and \(N=C\chi\): CAR of \(\hat\theta_i=a^\dagger((1-P)e_i)+a(P\bar Ne_i)\), \(\Omega_P\) annihilated by \(\hat\theta_i^*\), \(U_P\) unitary, \(\int d\lambda\,P(\lambda)e^{\frac12\lambda^TA\lambda}=\langle\Omega^P_{\rm ref}|\rho_\theta(P(\cdot))|\Psi^P_A\rangle\), \(\mathrm{Pf}A=\langle\Omega^P_{\rm ref}|\Psi^P_A\rangle\).
(M2) [W32 (M-c), 240] and [W32 (O3), 252]: \(\tau(P_f)=P_f\), \(\tau(\Pi_c)=\Pi_c\) at every \(b\); frame change of [W32 (M2)–(M6), 219–236] imposes no further condition.
(M3) [W32 S3, 109–113, 142]: the input \(\tau(P_f)=P_f\) of the identification of \(J\) with \(\Omega_{P_f}\) ([maj T2.4(d)] at level \(b\)) holds at every \(b\); (I1), (I2) unchanged.

## 2. \(\tau\)

(2.1) [maj Lemma 0(ii), 13]; \(S_\Lambda\) real, unitary, \(S_\Lambda^T=S_\Lambda^{-1}=-S_\Lambda\) [Cf:56, 58, 60]:
\[
\tau(XY)=S\,Y^TX^TS^{-1}=S\,Y^TS^{-1}S\,X^TS^{-1}=\tau(Y)\tau(X),\quad \tau(1)=1,\quad \tau(\tau(X))=X,\quad \tau(X^*)=\tau(X)^*,\quad \|\tau(X)\|=\|X\|;
\]
\[
X\ \text{invertible}\Rightarrow\tau(X)\tau(X^{-1})=\tau(X^{-1}X)=1=\tau(X^{-1})\tau(X)\Rightarrow\tau(X^{-1})=\tau(X)^{-1}.
\]
(2.2) \(\mathcal J=S_\Lambda\mathcal K\) (\(\mathcal K\) entrywise conjugation), antiunitary: \(\mathcal JX^*\mathcal J^{-1}=S\,\overline{X^*}S^{-1}=\tau(X)\); \(X=X^*\Rightarrow\tau(X)=\mathcal JX\mathcal J^{-1}\); star projection \(P\): \(\tau(P)=P\iff[\mathcal J,P]=0\).
(2.3) \(X_{(x,s,a),(y,t,b)}=A_{st}B_{(x,a),(y,b)}\) (\(X=A\otimes B\)): \((A\otimes B)^T=A^T\otimes B^T\), \(\tau_\Lambda(A\otimes B)=\tau_s(A)\otimes B^T\).

## 3. Spin factor and free kernel

**Lemma 1.** \(\tau_s\) linear anti-automorphism of \(M_4(\mathbb C)\);
\[
\tau_s(\gamma_\mu)=\gamma_\mu,\qquad \tau_s(\mathrm{chir})=\mathrm{chir},\qquad \tau_s(\Gamma_0)=\Gamma_0,\qquad \tau_s(\Gamma_\mu)=-\Gamma_\mu .
\]
\[
\gamma_\mu^*=\gamma_\mu\ [\text{Cf:37}]\Rightarrow\gamma_\mu^T=\bar\gamma_\mu;\quad \gamma_\mu\mathrm{spinJ}=\mathrm{spinJ}\,\bar\gamma_\mu\ [\text{Cf:64}]\Rightarrow\tau_s(\gamma_\mu)=\mathrm{spinJ}\,\bar\gamma_\mu\mathrm{spinJ}^{-1}=\gamma_\mu ;
\]
\[
\mathrm{chir}=\overline{\mathrm{chir}}=\mathrm{chir}^T\ [\text{Cf:32}],\ \ \mathrm{chir}\,\mathrm{spinJ}=\mathrm{spinJ}\,\overline{\mathrm{chir}}\ [\text{Cf:66}]\Rightarrow\tau_s(\mathrm{chir})=\mathrm{chir};\qquad \tau_s(i\,\mathrm{chir}\,\gamma_\mu)=i\,\tau_s(\gamma_\mu)\tau_s(\mathrm{chir})=i\gamma_\mu\mathrm{chir}=-i\,\mathrm{chir}\,\gamma_\mu\ [\text{Cf:54}].\ ∎
\]

**Lemma 2.** \(L\in\{3^k:k\ge1\}\cup\{\infty\}\), \(p\in\mathbb R^4\):
\[
\tau_s(c_L(p))=c_L(-p).
\]
(a) \(p\notin2\pi\mathbb Z^4\): \(v_L(p)\in\mathbb R^4\), \(v_L(-p)=-v_L(p)\).
\(L=3^k\): \(v_L=\theta_L\sum_{n\in\{-h..h\}^4}w(t_n)g(t_n)\), \(t_n=\frac{p+2\pi n}L\), \(w(t)=\prod_\mu\beta_L(t_\mu)^2\), \(\beta_L(t)=L^{-1}\sum_{|m|\le h}e^{imt}\), \(g=\frac s{\omega+k}\), \(s=\sin t\), \(k=\sum_\mu(1-\cos t_\mu)-1\), \(\omega=(k^2+s\cdot s)^{1/2}\) [aal (2.1), 55; bus 56–58];
\[
t_n\in2\pi\mathbb Z^4\iff p+2\pi n\in2\pi L\mathbb Z^4\Rightarrow p\in2\pi\mathbb Z^4;\qquad t\in\mathbb R^4,\ \omega+k=0\Rightarrow s=0,\ k\le0\Rightarrow t_\mu\in\pi\mathbb Z,\ \textstyle\sum_\mu(1-\cos t_\mu)\le1\Rightarrow t\in2\pi\mathbb Z^4 ;
\]
\(p\notin2\pi\mathbb Z^4\Rightarrow\omega+k>0\) at every \(t_n\), \(g(t_n)\in\mathbb R^4\), \(\beta_L\) real on \(\mathbb R\) (\(h\)-symmetric sum) \(\Rightarrow v_L(p)\in\mathbb R^4\);
\[
\beta_L(-t)=\beta_L(t),\quad s(-t)=-s(t),\quad k(-t)=k(t),\quad \omega(-t)=\omega(t)\ \Rightarrow\ w(-t)=w(t),\ g(-t)=-g(t);\qquad t_n(-p)=-t_{-n}(p),
\]
\[
v_L(-p)=\theta_L\sum_nw(-t_{-n}(p))\,g(-t_{-n}(p))=-\theta_L\sum_nw(t_{-n}(p))\,g(t_{-n}(p))=-v_L(p)\qquad(n\mapsto-n\ \text{bijective on}\ \{-h..h\}^4).
\]
\(L=\infty\): \(v_\infty(p)=4\sum_{n\in\mathbb Z^4}\prod_\mu\mathrm{sinc}^2\frac{q_\mu}2\,\frac q{|q|^2}\), \(q=p+2\pi n\) [W31 (2.11), 71; bus 226]; \(q\ne0\), terms real; \(q(-p,-n)=-q(p,n)\), \(\mathrm{sinc}\) even \(\Rightarrow v_\infty(-p)=-v_\infty(p)\).
(b) \(p\notin2\pi\mathbb Z^4\): \(c_L(p)=\mathrm{chir}\,\frac{(1+i\slashed v_L)^2}{1+v_L^2}\) [aal (2.1), 57; W31 (2.11), 73]; Lemma 1, \(v_L\) real, \(\mathrm{chir}\,\slashed v=-\slashed v\,\mathrm{chir}\) [Cf:54]:
\[
\tau_s(c_L(p))=\frac{\tau_s(1+i\slashed v_L)^2\,\tau_s(\mathrm{chir})}{1+v_L^2}=\frac{(1+i\slashed v_L)^2\mathrm{chir}}{1+v_L^2}=\mathrm{chir}\,\frac{(1-i\slashed v_L(p))^2}{1+v_L(p)^2}\overset{(a)}=\mathrm{chir}\,\frac{(1+i\slashed v_L(-p))^2}{1+v_L(-p)^2}=c_L(-p).
\]
(c) \(p\in2\pi\mathbb Z^4\): \(c_L(p)=-\mathrm{chir}\) [aal (2.6), 86; W31 U(a), 15], \(\tau_s(-\mathrm{chir})=-\mathrm{chir}=c_L(-p)\). ∎
Components: \(c_L=\alpha\Gamma_0+\beta\cdot\Gamma\), \(\alpha=\frac{1-v^2}{1+v^2}\) even, \(\beta=\frac{2v}{1+v^2}\) odd [W31 (2.11); BASC 60]; \(\tau_s(c_L(p))=\alpha\Gamma_0-\beta\cdot\Gamma\): \(\tau_s(c_L(p))\ne c_L(p)\) for \(v_L(p)\ne0\) (no pointwise invariance of the symbol).

**Lemma 3.** \(E_L(z)=\int_{[-\pi,\pi]^4}c_L(p)e^{-ipz}\frac{d^4p}{(2\pi)^4}\) [aal (2.1), 57], \(\|c_L(p)\|=1\) (\(c_L^2=1\), \(c_L^*=c_L\) [aal 57]), \(z\in\mathbb Z^4\):
\[
\tau_s(E_L(z))=\int\tau_s(c_L(p))e^{-ipz}\frac{d^4p}{(2\pi)^4}\overset{\rm L2}=\int c_L(-p)e^{-ipz}\frac{d^4p}{(2\pi)^4}\overset{p\to-p}=\int c_L(p)e^{ipz}\frac{d^4p}{(2\pi)^4}=E_L(-z).\ ∎
\]

## 4. Lattice factor, \(\mathrm{art}_L\), sign

**Lemma 4.** \(V\) any SU(2) field on \(\Lambda\), \(s_\mu(x)\in\{\pm1\}\), \((T_\mu\psi)(x)=s_\mu(x)(1_4\otimes\mathrm{Ad}\,V(x,\mu))\psi(x+\hat\mu)\) [biva 11; BAS 9], \(\mathrm{Ad}\,V\in SO(3)\) real [ca 67; mc 152]:
\[
\Theta_z\ \text{real},\qquad \Theta_z^T=\Theta_{-z}\quad(z\in\mathbb Z^4).
\]
\[
(T_\mu^T\varphi)(y)=s_\mu(y-\hat\mu)(1_4\otimes\mathrm{Ad}\,V(y-\hat\mu,\mu)^T)\varphi(y-\hat\mu)=(T_\mu^{-1}\varphi)(y)\quad(s_\mu^2=1,\ \mathrm{Ad}\,V^T\mathrm{Ad}\,V=1);
\]
\[
(T_{o1}^{z_{o1}}\cdots T_{o4}^{z_{o4}})^T=T_{o4}^{-z_{o4}}\cdots T_{o1}^{-z_{o1}},\quad o\mapsto(o4,o3,o2,o1)\ \text{bijective on}\ S_4\ \Rightarrow\ \Theta_z^T=\Theta_{-z}
\]
(as [biva L2.2(a), 88–90] with \(*\to T\)). ∎ Only \(R_\ell^TR_\ell=1\) (\(R_\ell=\mathrm{Ad}\,V_\ell\)) and \(s_\mu^2=1\) enter: \(T_\mu^T=T_\mu^{-1}\iff R_\ell^TR_\ell=1\ \forall\ell\).

**Lemma 5.** \(L\in\{3^k:k\ge1\}\cup\{\infty\}\), every \(\Lambda\), every SU(2) field \(V\):
\[
\tau_\Lambda(\mathrm{art}_L(V))=\mathrm{art}_L(V).
\]
\(\sum_z\|E_L(z)\|=m_0(L)<\infty\) ([BAS Lemma 2.2(c), 31]; [W31 U(e), 19]), \(\|\theta_z\|\le1\) [biva L2.1, 85] \(\Rightarrow\) norm convergence; (2.1) \(\tau\) linear isometric; (2.3), Lemma 3, Lemma 4:
\[
\tau_\Lambda(\mathrm{art}_L(V))=\sum_z\tau_s(E_L(z))\otimes\theta_z(V)^T=\sum_zE_L(-z)\otimes\theta_{-z}(V)=\mathrm{art}_L(V).\ ∎
\]

**Lemma 6.** \(A=A^*\) invertible, \(\tau_\Lambda(A)=A\Rightarrow\tau_\Lambda(\mathrm{sgn}\,A)=\mathrm{sgn}\,A\), \(\tau_\Lambda(\tfrac12(1\pm\mathrm{sgn}\,A))=\tfrac12(1\pm\mathrm{sgn}\,A)\).
\(\Gamma_+\subset\{\mathrm{Re}\,\lambda>0\}\) a circle around \(\mathrm{spec}\,A\cap(0,\infty)\) (\(0\notin\mathrm{spec}\,A\)):
\[
\tfrac12(1+\mathrm{sgn}\,A)=\frac1{2\pi i}\oint_{\Gamma_+}(\lambda-A)^{-1}d\lambda,\qquad \tau((\lambda-A)^{-1})\overset{(2.1)}=(\lambda-\tau(A))^{-1}=(\lambda-A)^{-1};
\]
\(\tau\) linear, isometric, integral = norm limit of Riemann sums \(\Rightarrow\tau(\frac12(1+\mathrm{sgn}\,A))=\frac12(1+\mathrm{sgn}\,A)\); \(\tau(1)=1\). ∎

**Lemma 7 (\(b=1\)).** \(H=\mathrm{chir}\,H_0\), \(H_0=-1+\sum_\mu(\mathrm{lap}_\mu+\gamma_\mu\mathrm{diff}_\mu)\), \(\mathrm{lap}_\mu=1-\frac12(T_\mu+T_\mu^*)\), \(\mathrm{diff}_\mu=\frac12(T_\mu-T_\mu^*)\) [Gap 39–48; biva 11]; every SU(2) field:
\[
\tau_\Lambda(H)=H .
\]
\(T_\mu^*=T_\mu^T\) (Lemma 4), \(\mathrm{lap}_\mu=1_4\otimes l_\mu\), \(l_\mu^T=l_\mu\); \(\gamma_\mu\mathrm{diff}_\mu=\gamma_\mu\otimes d_\mu\), \(d_\mu^T=-d_\mu\); (2.3), Lemma 1:
\[
\tau(H_0)=-1+\sum_\mu(\mathrm{lap}_\mu-\gamma_\mu\mathrm{diff}_\mu)=\chi H_0\chi\ \ (\chi\gamma_\mu\chi=-\gamma_\mu),\qquad \tau(H)=\tau(H_0)\tau(\chi)=\chi H_0\chi\chi=H.\ ∎
\]
(= [maj T2.1, 35] for the route \(H\).)

## 5. Block

**Lemma 8.** \(Q=Q''(V):\mathcal H_\Lambda\to\mathcal H_{\Lambda'}\), \((Q\psi)(X)=\frac19\sum_{x\in\Lambda_X}(1_4\otimes A_X^{-1/2}\bar T_x)\psi(x)\) [ca D2, 27–32], every SU(2) field \(V\).
(a) \(\bar Q=Q\), \(S_{\Lambda'}Q=QS_\Lambda\), \(\chi_{\Lambda'}Q=Q\chi_\Lambda\), \(QQ^*=1\) [ca Thm 1(c), 50, 67; Thm 4, 90–94].
(b) \(Y\in B(\mathcal H_{\Lambda'})\): \(\tau_\Lambda(Q^*YQ)=Q^*\tau_{\Lambda'}(Y)Q\).
(c) \(\tau_\Lambda(P)=P\), \([\chi_\Lambda,P]=0\), \(\tau_\Lambda(\chi_\Lambda(1-P))=\chi_\Lambda(1-P)\), \(\tau_\Lambda(\frac12(1\pm\chi_\Lambda)(1-P))=\frac12(1\pm\chi_\Lambda)(1-P)\).
(a): \(\bar T_x\) averages of products of \(\mathrm{Ad}\,V\in SO(3)\), \(A_X=\frac1{81}\sum\bar T_x\bar T_x^T\) real, \(A_X\ge\frac19\) \(\Rightarrow A_X^{-1/2}\) real; spin factor \(1_4\).
(b): \(Q\) real \(\Rightarrow Q^*=Q^T\), \((Q^T)^T=Q\); transpose of \(S_{\Lambda'}Q=QS_\Lambda\), \(S^T=S^{-1}\): \(Q^TS_{\Lambda'}^{-1}=S_\Lambda^{-1}Q^T\Rightarrow S_\Lambda Q^T=Q^TS_{\Lambda'}\); \(QS_\Lambda^{-1}=S_{\Lambda'}^{-1}Q\):
\[
\tau_\Lambda(Q^TYQ)=S_\Lambda Q^TY^TQS_\Lambda^{-1}=Q^TS_{\Lambda'}Y^TS_{\Lambda'}^{-1}Q=Q^*\tau_{\Lambda'}(Y)Q .
\]
(c): (b) with \(Y=1\); \(\chi_\Lambda Q^*=(Q\chi_\Lambda)^*=(\chi_{\Lambda'}Q)^*=Q^*\chi_{\Lambda'}\Rightarrow\chi_\Lambda P=Q^*\chi_{\Lambda'}Q=P\chi_\Lambda\) [aal (2.2), 63]; \(\tau(\chi)=\chi\) (Lemma 1, (2.3)); \(\tau(\chi(1-P))=\tau(1-P)\tau(\chi)=(1-P)\chi=\chi(1-P)\); same for \(\frac12(1\pm\chi)(1-P)\). ∎

## 6. Proofs

**Theorem R.** (R1): Lemma 5 at \((L,\Lambda,V)=(b,\Lambda,V)\), \(b\ge3\); Lemma 7, \(b=1\); Lemma 5 at \((3b,\Lambda',V')\): \(V'(X,\mu)=V(c_X,\mu)V(c_X+\hat\mu,\mu)V(c_X+2\hat\mu,\mu)\in SU(2)\) [ca D1, 19–21], coarse signs \(s'_\mu(X)=\prod_{k=0}^2s_\mu(c_X+k\hat\mu)\in\{\pm1\}\) [biva L2.2(e), 100; ca Thm 8, 119].
(R2): (i), \(b\ge3\): \(\mathrm{art}_b^*=\mathrm{art}_b\) [aal (3.2), 116], \(\|\mathrm{art}_b^2-1\|\le\frac12\) [aal Thm 1, 29] \(\Rightarrow\) invertible; \(b=1\): \(H^*=H\), \(H^2\ge1-30e\), \(e\le g(\frac1{120})<\frac1{60}\) [biva 14; ca 9] \(\Rightarrow\) invertible; (R1), Lemma 6 \(\Rightarrow\tau(\varepsilon_b)=\varepsilon_b\), \(\tau(P_f)=P_f\), \(\tau(1-P_f)=1-\tau(P_f)=1-P_f\).
(R3): (ii): \(\mathrm{art}_{3b}(V')\) self-adjoint, \(\|\mathrm{art}_{3b}^2-1\|\le\frac12\) [aal Thm 1, 29]; (R1), Lemma 6 on \(\Lambda'\) \(\Rightarrow\tau(\varepsilon_c)=\varepsilon_c\), \(\tau(\Pi_c^\pm)=\Pi_c^\pm\); Lemma 8(b)–(c):
\[
\tau_\Lambda(\varepsilon_W)=Q^*\tau_{\Lambda'}(\varepsilon_c)Q+\chi_\Lambda(1-P)=\varepsilon_W,\qquad \tau_\Lambda(W_\pm)=Q^*\tau_{\Lambda'}(\Pi_c^\pm)Q+\tfrac12(1\pm\chi_\Lambda)(1-P)=W_\pm,\qquad \tau(W)=\tfrac12(1+\tau(\varepsilon_W))=W .
\]
(R4): [W31 25], [aal 44]. ∎

**Corollary M.** (M1): \(P_f,W\) star projections [aal Thm 1, 29]; \(\Pi_c^\pm\) star projections ((ii)); \(W_\pm\): \((Q^*\Pi Q)^2=Q^*\Pi QQ^*\Pi Q=Q^*\Pi Q\), \(\frac12(1\pm\chi)(1-P)\) star projection (\([\chi,P]=0\)), \(Q^*\Pi Q\cdot\frac12(1\pm\chi)(1-P)=\frac12Q^*\Pi Q(1-P)(1\pm\chi)=0\) (\(Q(1-P)=Q-QQ^*Q=0\)) \(\Rightarrow\) sum of orthogonal star projections [W32 (M3), 222]. \(N=S^{-1}\), \(N^*=S\) (\(S\) real unitary), \(P=P^*\Rightarrow\bar P=P^T\):
\[
N^*\bar PN=S\,P^TS^{-1}=\tau(P)\overset{\rm R2,R3}=P\ \ [\text{maj T2.4(c), 52}];\qquad C\,P^TC^{-1}=\chi\,\tau(P)\,\chi=\chi P\chi\ \ [\text{maj Lemma 0(i), 13; T2.1, 37}];
\]
[maj T2.4(b), 51]: CAR \(\iff N^*\bar PN=P\); [maj T2.4(d), 53–57] under (b). The statements of [maj T2.4] are for a finite index set \(I\) and a star projection \(P\) on \(\mathbb C^I\) with \(N=C\,\mathrm{chir}\); level \(b\): \(I=I_\Lambda\) or \(I_{\Lambda'}\), \(C=C_\Lambda\) or \(C_{\Lambda'}\).
(M2): (R2), (R3). Frames [W32 (M6), 234–236]: letters at \(Ue_i\), \(\hat\theta(\varphi):=\sum_j\varphi_j\hat\theta_j\); \(\{\hat\theta_j,\hat\theta_k\}=0\), \(\{\hat\theta_j,\hat\theta_k^*\}=\delta_{jk}\) \(\Rightarrow\)
\[
\{\hat\theta(\varphi),\hat\theta(\psi)\}=0,\qquad \{\hat\theta(\varphi),\hat\theta(\psi)^*\}=\textstyle\sum_j\varphi_j\bar\psi_j=\langle\psi,\varphi\rangle ;
\]
\(U\) unitary \(\Rightarrow\{\hat\theta(Ue_i)\}\) CAR, no condition on \(U\).
(M3): (M1) with \(P=P_f\). ∎

## 7. Scope

- [Cf:32, 37, 54, 56, 58, 60, 64, 66]: local copy `c15_map/src/YM/CF/Lattice/Cliff.lean` (hash-checked [W32 7]); route scripts use the same \(\gamma_\mu\), \(\mathrm{chir}\) (§8, A1).
- Real colour basis, \(\mathrm{Ad}\,V\in SO(3)\) [mc 152; ca 67].
- \(m_0(L)<\infty\) ([BAS Lemma 2.2(c)]; [W31 U(e)]): used only for norm convergence in Lemma 5; on finite \(\Lambda\) and \(\mathbb Z^4\).
- (R1) needs no hypothesis on \(V\); (R2), (R3) need only \(\mathrm{art}_b(V)\), \(\mathrm{art}_{3b}(V')\) invertible (Lemma 6) and self-adjoint (star projections); (i), (ii) of [aal Thm 1] supply both.
- Complexified links (`ice`/`pale` clause of [maj T2.5, 60]; slack [BAS T2(e), 58]): Lemma 4 needs \(R_\ell^TR_\ell=1\); holds for \(R_\ell=\mathrm{Ad}\,g_\ell\), \(g_\ell\in SL(2,\mathbb C)\) (\(\mathrm{tr}(\mathrm{Ad}g\,X\,\mathrm{Ad}g\,Y)=\mathrm{tr}(XY)\), Pauli basis), not for general complex \(R_\ell\); not used in (R1)–(R4).

## 8. Checks

`w33_check.py` (float64; not part of §1–§7). \(\Lambda=(3,3,3,6)\) (dim 1944, time antiperiodic), \(\Lambda'=(1,1,1,2)\) (dim 24); fields `near1` (\(\eta=0.0180\), \(\eta'=0.0090\); outside (i)–(iii), Lemma 6 needs only invertibility), `haar` (\(\eta=1.99\)); \(E_L\): DFT of \(c_L\) on the symmetric odd grid \(p_j=\frac{2\pi j}N\), \(|j_\mu|\le\frac{N-1}2\) (\(L=3\): \(N=19\), \(|z|_1\le6\); \(L=9\): \(13,6\); \(L=27\): \(5,2\); \(L=\infty\): \(11,5\), \(|n|_\infty\le6\)); \(\|\cdot\|_F\) on dim 1944, operator norm on dim \(\le64\); \(\tau=\tau_\Lambda\) or \(\tau_{\Lambda'}\).

| item | check | max over items |
|---|---|---|
| A1 | donor \(\gamma_\mu\), chir [Cf:14–32] = route `w24_common.GAMMA`, `CHIR`; \(\tau_s(\gamma_\mu)-\gamma_\mu\), \(\tau_s(\mathrm{chir})-\mathrm{chir}\), \(\mathrm{spinJ}^2+1\), \(C+\mathrm{spinJ}\,\mathrm{chir}\), \(C\,\mathrm{chir}-\mathrm{spinJ}^{-1}\) | 0 |
| A2 | 12 random \(p\) (seed 20261205), \(L=3,9,27,\infty\) (\(|n|_\infty\le13\)): \(v_L\) vs `w30_sym.v_direct` | \(3.6\times10^{-14}\) |
| A2 | \(|v_L(p)+v_L(-p)|\); \(\|\tau_s(c_L(p))-c_L(-p)\|\); \(\|c_L^2-1\|\) | \(2.2\times10^{-14}\); \(1.8\times10^{-14}\); \(5.4\times10^{-16}\) |
| A2 | \(\|\tau_s(c_L(p))-c_L(p)\|\) (Lemma 2, no pointwise invariance) | \(\min=1.96\) |
| A3 | control: \(\gamma'_\mu=U\gamma_\mu U^*\), \(U\) random unitary: \(\|\tau_s(c'(p))-c'(-p)\|\) | 1.84 |
| K | \(\|\tau_s(E_L(z))-E_L(-z)\|\), all kept \(z\), four \(L\) | \(7.6\times10^{-17}\) |
| B1 | \(\Theta_z^T-\Theta_{-z}\) (blocks, \(|z|_1\le6\)); coarse signs \(=\prod\) fine signs | \(1.3\times10^{-15}\); true |
| B2 | \(Q\): \(\|QQ^*-1\|\); \(\|S'Q-QS\|_F\), \(\|\chi'Q-Q\chi\|_F\), \(\|\tau(P)-P\|_F\), \(\|[\chi,P]\|_F\); \(\|\tau(Q^*YQ)-Q^*\tau'(Y)Q\|_F\) (\(Y\) random); \(\max|\mathrm{Im\,Ad}\,V|\) | \(2.0\times10^{-15}\); 0; \(4.7\times10^{-15}\); \(5.6\times10^{-17}\) |
| B3 | \(b\in\{1,3,9,\infty\}\) (coarse \(L=3,9,27,\infty\)), both fields: \(\|\tau(A_f)-A_f\|_F/\|A_f\|_F\) (\(A_f=H\), \(\mathrm{art}_b\)); \(\|\tau(A_c)-A_c\|/\|A_c\|\) | \(3.1\times10^{-16}\); \(1.3\times10^{-15}\) |
| B3 | \(\|\tau(\varepsilon_b)-\varepsilon_b\|_F\); \(\|\tau(\varepsilon_c)-\varepsilon_c\|\); \(\|\tau(\varepsilon_W)-\varepsilon_W\|_F\); \(\|\varepsilon_W^2-1\|_F\) | \(3.4\times10^{-13}\); \(4.4\times10^{-15}\); \(1.1\times10^{-14}\); \(7.4\times10^{-14}\) |
| B4 | \(P\in\{P_f,1-P_f,W,W_+,W_-\}\): \(\|\tau(P)-P\|_F\), \(\|(1-P)+N^*\bar PN-1\|_F\), \(\|CP^TC^{-1}-\chi P\chi\|_F\); \(\|P^2-P\|_F,\|P-P^*\|_F\) | \(1.7\times10^{-13}\); \(9.6\times10^{-14}\) |
| B4 | \(P=\Pi_c^\pm\): same | \(2.2\times10^{-15}\); \(1.9\times10^{-15}\) |
| B5 | spectra `near1`: \(\min|\mathrm{eig}|\) fine (\(H\), \(\mathrm{art}_{3,9,\infty}\)) / coarse; \(\|\mathrm{art}^2-1\|\) fine / coarse | 0.932 / 0.928; 0.131 / 0.139 |
| B5 | spectra `haar`: \(\min|\mathrm{eig}|\) fine / coarse; \(\|\mathrm{art}^2-1\|\) fine / coarse (outside (i), (ii); B3–B4 unchanged) | 0.071 / 0.494; 1.15 / 0.76 |
| C1 | control: one ordering \(o=(1,2,3,4)\) in \(\Theta_z\), \(L=3\): \(\|\tau(\mathrm{art})-\mathrm{art}\|_F/\|\mathrm{art}\|_F\) | \(3.7\times10^{-3}\) (`near1`), 0.443 (`haar`) |
| C2 | control: fundamental colour (\(2\times2\) complex links), \(L=3\): same | \(3.9\times10^{-3}\) (`near1`), 0.951 (`haar`) |

Run under `run_guard.sh` (`/usr/bin/time -l`, kill above 1900 MB), BLAS/OMP threads 1, one process: 257 s, peak RSS 754 MB. `time_chk.txt`: 30 numpy 2.2.6/Accelerate matmul RuntimeWarnings (lines 427–433, products with \(Q\), \(P\)); all reported values finite.
