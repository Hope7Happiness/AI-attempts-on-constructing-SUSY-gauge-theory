# Majorana Fock representation and the blocked-level projector relation

Issue #305, route `adjoint_overlap`, C15 transfer rows "Grassmann/Fock" and "blocked-level projector". Human operator: Li Botao. Author: Claude subagent W1 (Anthropic); host re-derivation of Lemma 0(i). Proposed for distinct non-Claude review; no gate claimed. Corrects `c15_transfer_map.md`: the relation \(CP^TC^{-1}=1-P\) proposed there is false for this route; the correct relation is \(CP^TC^{-1}=\mathrm{chir}\,P\,\mathrm{chir}\).

## 0. Setting

`measure_and_chiral.md`: 25–29 (\(2n=12|\Lambda|\) coordinates, order site → spin → colour, \(I=\{1..2n\}\)), 33–41, 48–60 (\(C=\mathrm{spinJ}^{-1}\mathrm{chir}\), \(C^T=-C=C^{-1}\)), 64 (weight \(e^{+\frac12\lambda^TCD_m\lambda}\)), 76–96 (\(D_m\mathrm{spinJ}=\mathrm{spinJ}\bar D_m\), \(D_m^\dagger=\mathrm{chir}D_m\mathrm{chir}\), \((CD_m)^T=-CD_m\)), 101–106 (Pf), 136–142 (\(\int d\lambda\,\lambda_1\cdots\lambda_{2n}=1\), \(\mathrm{Pf}\,C=1\)), 175 (\(D_m=\tfrac{1+m}2+\tfrac{1-m}2\mathrm{chir}\,\varepsilon\), \(\varepsilon=\mathrm{polarity}(H)\)), 247–256. `sources20_temporal_forms.md` 28–63 (source words). `uv20_exact_blocking.md` 36–45.

Donor `OpenAI-chiral-20261115@986dd35e`, `YM/CF/`: `Fock/Coord.lean` 15,25,28; `Fock/CAR.lean` 32,37; `Fock/Pairs.lean` 13–16,27,42; `Fock/Laplace.lean` 34–35; `Fock/Glacier.lean` 65,69,72; `Fock/Dyad.lean` 34–35,52,85–88; `Fock/PfMinor.lean` 30,52; `Pastry/Pie.lean` 11,20–43,56–66; `Scree/Locus.lean` 31,41,44–50; `Tulip/Guard.lean` 35–36; `Tulip/Tag.lean` 49; `Tulip/Lens.lean` 54; `Tulip/Metro.lean` 8–9,15–20.

Conventions: \(\mathcal F=\ell^2(2^I)\), \(a_i^\dagger|s\rangle=(-1)^{\#\{k\in s:k<i\}}|s\cup i\rangle\) (\(i\notin s\)); \(a^\dagger_{s_1}\cdots a^\dagger_{s_k}|\emptyset\rangle=|s\rangle\) for \(s_1<\dots<s_k\); \(\Omega_{\rm top}=|I\rangle\). Self-dual CAR on \(K=V\oplus V\): \(B(f\oplus g)=a^\dagger(f)+\sum g_ka_k\), \(\Gamma(f\oplus g)=\bar g\oplus\bar f\), \(\{B(k),B(k')\}=\langle\Gamma k,k'\rangle\). \(X^c=C^{-1}X^TC=CX^TC^{-1}\), \(\tau(X)=\mathrm{spinJ}\,X^T\mathrm{spinJ}^{-1}\).

**Lemma 0.** (i) \(C^{-1}=\mathrm{chir}\,\mathrm{spinJ}\), \(X^c=\mathrm{chir}\,\tau(X)\,\mathrm{chir}\); (ii) \(c,\tau\) are involutive linear anti-automorphisms, \(\tau(X^\dagger)=\tau(X)^\dagger\), \(\tau\) commutes with real power series; (iii) \(\tau(\mathrm{chir})=\mathrm{chir}\).

## 1. Theorem T1 (Fock form of the Berezin integral)

\(A^T=-A\), \(\rho:\mathcal G\to\mathrm{End}\,\mathcal F\), \(\rho(\lambda_i)=a_i^\dagger\), \(\Psi_A=\exp(\tfrac12\sum A_{ij}a_i^\dagger a_j^\dagger)|\emptyset\rangle=\texttt{pairWave}\,A\).

(a) \(\int d\lambda\,X\,e^{\frac12\lambda^TA\lambda}=\langle\Omega_{\rm top}|\rho(X)|\Psi_A\rangle\) for all \(X\in\mathcal G\).

(b) \(\int d\lambda\,P(U,\lambda)\,e^{\frac12\lambda^TCD_m(U)\lambda}=\langle\Omega_{\rm top}|\hat P(U)|\Psi_m(U)\rangle\), \(\hat P=\sum_aB_a\,a^\dagger(f_{a1}^T)\cdots a^\dagger(f_{ad_a}^T)\), \(\Psi_m(U)=\Psi_{CD_m(U)}\).

(c) \(\langle s|\Psi_A\rangle=\mathrm{Pf}(A_{ss})\); \(\mathrm{Pf}(CD_m(U))=\langle\Omega_{\rm top}|\Psi_m(U)\rangle\); \(\langle\Omega_{\rm top}|\Psi_1\rangle=\mathrm{Pf}\,C=1\).

(d) \(\rho\) is injective; \(E_0=1\oplus0\) is a basis projection (\(\Gamma E_0\Gamma=1-E_0\)) and \(\rho(\lambda_i)=B(E_0(e_i\oplus0))\).

(e) \(G\) real orthogonal: \(\Gamma(G)\Psi_A=\Psi_{GAG^T}\), \(\langle\Omega_{\rm top}|\Gamma(G)=\det G\,\langle\Omega_{\rm top}|\).

Proof: \(\rho\) exists by the universal property of \(\Lambda(V)\) (\(a^\dagger(x)^2=0\)); \(\iota(X)=\rho(X)|\emptyset\rangle\) maps \(\lambda_s\mapsto|s\rangle\) bijectively; \(\int d\lambda\,\lambda_s=\delta_{sI}=\langle\Omega_{\rm top}|\iota(\lambda_s)\rangle\); \(\rho(e^Y)=\exp(\rho(Y))\) since \(Y^{n+1}=0\); \(\langle s|\Psi_A\rangle=(2^kk!)^{-1}\sum_{\pi\in S_{2k}}\mathrm{sgn}\,\pi\prod_rA_{s_{\pi(2r-1)}s_{\pi(2r)}}=\mathrm{Pf}(A_{ss})\). Minor corollary: \(\int d\lambda\,\lambda_{i_1}\cdots\lambda_{i_{2k}}e^{\frac12\lambda^TA\lambda}=\mathrm{sgn}(i,j)\,\mathrm{Pf}(A_{JJ})\), which is `measure_and_chiral.md` 247–256.

Hand checks: \(N=2\): \(\Psi_A=|\emptyset\rangle+a|12\rangle\), \(\int=a\); \(N=4\): \((\tfrac12\lambda^TA\lambda)^2/2=(A_{12}A_{34}-A_{13}A_{24}+A_{14}A_{23})\lambda_1\lambda_2\lambda_3\lambda_4\); route spin block \(\langle1234|\texttt{pairWave}\,C\rangle=-1\).

## 2. Theorem T2 (projector relation)

**T2.1.** For every admitted \(U\): \(\tau(\varepsilon)=\varepsilon\), from \(\mathrm{chir}\,\varepsilon=2D_0-1\) and \(D_0\mathrm{spinJ}=\mathrm{spinJ}\bar D_0\). Hence for \(P\in\{P_H=(1+\varepsilon)/2,\ 1-P_H,\ P_\pm=(1\pm\mathrm{chir})/2,\ \hat P_\pm=(1\pm\hat\gamma_5)/2\}\), \(\hat\gamma_5=\mathrm{chir}(1-2D_0)=-\varepsilon\):
\[
\tau(P)=P\iff CP^TC^{-1}=\mathrm{chir}\,P\,\mathrm{chir};\qquad CP_\pm^TC^{-1}=P_\pm,\quad CP_H^TC^{-1}=\mathrm{chir}\,P_H\,\mathrm{chir}.
\]
\(CP_H^TC^{-1}=1-P_H\iff P_+\varepsilon P_+=0=P_-\varepsilon P_-\), false at \(U=1\): with \(H(p)=\mathrm{chir}(b+is\cdot\gamma)\), \(b=-1+\sum_\mu(1-\cos p_\mu)\), \(P_+\varepsilon(p)P_+=b(b^2+s^2)^{-1/2}P_+\), and \(b(p^*)\ge\tfrac12\) at \(p^*=(\pi/L_0,2\pi\lfloor L_1/2\rfloor/L_1,0,0)\).

**T2.2.** \(\varepsilon'\) a Hermitian involution, \(P'=(1+\varepsilon')/2\), \(D'_m=\tfrac{1+m}2+\tfrac{1-m}2\mathrm{chir}\,\varepsilon'\), \(m\ne1\):
\[
(CD'_m)^T=-CD'_m\iff\tau(P')=P'\iff CP'^TC^{-1}=\mathrm{chir}\,P'\,\mathrm{chir};
\]
then \(\int d\lambda\,e^{\frac12\lambda^TCD'_m\lambda}=\mathrm{Pf}(CD'_m)\), \(\mathrm{Pf}^2=\det D'_m\), and \(\bar\psi D'_m\psi=\tfrac12\lambda^{(1)T}CD'_m\lambda^{(1)}+\tfrac12\lambda^{(2)T}CD'_m\lambda^{(2)}\) for \(\psi=(\lambda^{(1)}+i\lambda^{(2)})/\sqrt2\), \(\bar\psi=(\lambda^{(1)T}-i\lambda^{(2)T})C/\sqrt2\).

**T2.3.** If \(P^2=P\), \(CP^TC^{-1}=1-P\), \([D,P]=0\), \(CD\) skew, then \(\mathrm{ran}P,\ker P\) are \(C\)-isotropic of dimension \(n\) and \(\mathrm{Pf}(CD)=(-1)^{n(n-1)/2}\det X/\det S\), \(X=s_L^TCDs_{L'}\), \(S=[s_L\ s_{L'}]\) (ordered bases of \(\mathrm{ran}P,\ker P\)): the relation \(1-P\) is the Dirac-type determinant reduction. The route's projectors satisfy \(CP_\pm^TC^{-1}=P_\pm\) instead.

**T2.4 (Majorana draw).** \(\hat\theta_i=a^\dagger((1-P)e_i)+a(P\bar Ne_i)\) (`seekF`, `hideF` [Dyad:85–86; Pie:21]):
(a) \(P\) a star projection \(\Rightarrow\) pairwise anticommutation. The converse is false (review [`donor334-four-reviews.md`](../donor334-four-reviews.md), [`donor334-fock-review.md`](../donor334-fock-review.md), Codex): anticommutator matrix \(=(1-P)^TV+V^T(1-P)\), \(V=\bar PN\); \(E=\begin{pmatrix}1&1\\0&0\end{pmatrix}\), \(P=\mathrm{diag}(E,1-E)\), \(N=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix}\): \(P^2=P\ne P^T\), matrix \(=0\). (b)–(d) assume \(P=P^\dagger=P^2\) [Pie:21–32];
(b) CAR \(\iff N^\dagger\bar PN=P\) (adjoint anticommutators \((1-P)+N^\dagger\bar PN\));
(c) with \(N=C\,\mathrm{chir}=\mathrm{spinJ}^{-1}\): \(N^\dagger\bar PN=\tau(P)\), so CAR \(\iff\tau(P)=P\);
(d) under (b): \(\Omega_P=a^\dagger(u_1)\cdots a^\dagger(u_r)|\emptyset\rangle\) (\(u_k\) an orthonormal basis of \(\mathrm{ran}P\)) is annihilated by \(\hat\theta_i^*\), \(U_P|s\rangle=\hat\theta_{s_1}\cdots\hat\theta_{s_k}\Omega_P\) is unitary, \(\Omega^P_{\rm ref}:=U_P|I\rangle\), and
\[
\int d\lambda\,P(U,\lambda)e^{\frac12\lambda^TA\lambda}=\langle\Omega^P_{\rm ref}|\rho_\theta(P(U,\cdot))|\Psi^P_A\rangle,\quad
\Psi^P_A=\exp\big(\texttt{inning}(\texttt{hideF}\,P,\texttt{seekF}\,P,NAN^T,NA,A)\big)\Omega_P,\quad \mathrm{Pf}A=\langle\Omega^P_{\rm ref}|\Psi^P_A\rangle;
\]
(e) with \(CP^TC^{-1}=1-P\) and \(N=C\), \(\hat\theta(x)=0\) for \(x\in\mathrm{ran}P\) and the top degree vanishes: (d) fails.

**T2.5 (blocked level).** `art = reserveP + pale reserveP − 1` [Guard:36]; for \(\tau\)-real \(R\) (e.g. \(R=Q_bXQ_b^T\), \(\tau X=X\); note: the τ-relation holds for this example but \(R=Q_bP_HQ_b^T\) is not Safe even at \(U=1\), see [blocked_art_safe.md](blocked_art_safe.md)): \(\tau(\mathrm{art})=\mathrm{art}\), \(\Pi=\texttt{projector}\,\mathrm{art}\) satisfies \(\tau(\Pi)=\Pi\), \(C\Pi^TC^{-1}=\mathrm{chir}\,\Pi\,\mathrm{chir}\); where `art` is Hermitian and Safe, T2.4(a)–(d) hold with \(P=\Pi\) or \(1-\Pi\), \(N=C\,\mathrm{chir}\). \(\mathrm{pale}\,R(x)=R(\mathrm{ice}\,x)^\dagger\) [Tag:49]: \(\tau\)-reality is required of both \(R(x)\) and \(R(\mathrm{ice}\,x)\) (automatic on an ice-fixed profile). Hermiticity and Safe of the admitted physical `art` are open.

## 3. Transfer table

| component | donor | status |
|---|---|---|
| CAR, order sign | Fock/Coord 15,25,28; Fock/CAR 32,37 | verbatim on \(I\) with the route order |
| pair state, Pfaffian minor, \(\mathrm{pf}^2\) | Fock/Pairs 13–16; Glacier 65; Laplace 34–35; PfMinor 52 | verbatim; \(\Psi_m=\texttt{pairWave}(CD_m(U))\) |
| congruence, covariance | PfMinor 30; Pairs 27,42 | verbatim, \(S=G\) |
| sea re-expansion | Glacier 69,72 | verbatim for skew \(CD_m\); `IsUnit (stage P K)` not supplied |
| hideF, seekF, inning; drawT, rind | Dyad 52,85–88; Pie 21–32 | verbatim; single Majorana family needs \(N=C\,\mathrm{chir}\) and T2.4(b)(c) |
| quilt, hang, stitchP; thread, closeV | Pie 33–66 | verbatim; new identity \(j_N(\tfrac12\lambda^TA\lambda)=\texttt{hang}(NAN^T,NA,A)\) |
| Phys, denZ, partitionZ | Locus 31,45,47,50 | change: `mateK` → \(\Omega^P_{\rm ref}\); `relV` → \(\Psi^P_m\); no division |
| relV, changeM | Locus 41 | replaced by real \(\mathrm{Pf}(CD_m)>0\) for \(m>0\) (\(\ge0\), possibly \(0\), at \(m=0\)) and fixed orientation |
| art, reserveP, pale, ice; funde, skewE | Guard 35–36; Tag 49; Lens 54; Metro 8–9 | form verbatim for \(\tau\)-real \(R\); relation \(C\Pi^TC^{-1}=\mathrm{chir}\,\Pi\,\mathrm{chir}\) |
| funde_q | Metro 15–20 | adjoint constants needed (see `adjoint_gap_slack_locality.md`, open: Safe for `art`) |

## 4. Checks

Scripts `check_t1.py`, `check_t2.py`, `check_hang.py`, `check_hand.py`, `check_art.py` (Claude scratch, not committed). Exact: CAR for \(N=2,4\); all 5 and 65 ordered words, all minors \(\langle s|\Psi\rangle=\mathrm{Pf}(A_{ss})\); quaternionic projector: \(\tau(\Pi)=\Pi\), \(CD_m\) skew for symbolic \(m\), \(C\Pi^TC^{-1}=\mathrm{chir}\,\Pi\,\mathrm{chir}\) true and \(=1-\Pi\) false, \(\det D_m-\mathrm{Pf}^2=0\); draw identity (d) on all 65 words; failures with \(N=1\) and with \(\tau\)-violating \(P\) (37/65 words). Host (sympy, exact): both review counterexamples to the converse of T2.4(a) verified. Float (12-dim spin ⊗ adjoint colour): \(|\tau\Pi-\Pi|=3.6\times10^{-16}\), \(|C\Pi^TC^{-1}-(1-\Pi)|=0.663\). Free field: \(b(p^*)\ge\tfrac12\) for \(L_0\in\{2,4,6,8\}\), \(L_1\in\{2,3,4,5\}\).
