# Pfaffian block factorization and signs for the adjoint-overlap block maps

Issue #305, route `adjoint_overlap`, C15 transfer row "Pfaffian sign / block factorization" (replaces the donor's chiral phase section). Human operator: Li Botao. Author: Claude subagent W3 (Anthropic); host exact re-check of Lemma S on random integer skew matrices (rational arithmetic, 5/5). Proposed for distinct non-Claude review; no gate claimed.

## 0. Setting

Route files (`n1/research/overlap_adjoint_20261205/`): `measure_and_chiral.md` 45–59 (\(D_m=m+(1-m)D\), \(C=\mathrm{spinJ}^{-1}\mathrm{chir}\), \(C^T=-C\)), 73–98 (\((CD_m)^T=-CD_m\)), 113–134 (real Pf), 136–145 (\(\mathrm{Pf}\,C=1\)), 152–162 (gauge covariance, \(\det G=1\)), 197–199 (\(\mathrm{Pf}(CD_m)>0\), \(m>0\)), 207–222 (\(\mathrm{Pf}(CD_m)=m^rp(m)\), \(p(0)>0\)), 249–256 (Berezin minors); `spectral_mass.md` 21–26 (\(\|D\|\le1\)); `uv20_exact_blocking.md` 33–45, 96–136, 163–203, 360–363; `ward20_source_derivative.md` 22–100 (E04).

Donor `OpenAI-chiral-20261115@986dd35e`: `YM/CF/Paige/Bound.lean` 10–39 (`Tender`: chart, projN, projP, pay, lit, rod, sea, fired; `Gild`), `YM/CF/Peaks/Coeur.lean` 10–13, `YM/CF/Scree/Locus.lean` 29,41,51,62–70, `YM/CF/Phase/Global.lean` 90–95, `YM/CF/Dial/Beet.lean` 26,51–53, `YM/CF/Fock/Pairs.lean` 14–16, `YM/CF/Dial/Moose.lean` 32–34, `YM/CF/Dial/Falcon.lean` 21.

Block data \((a,\beta,Q)\): \(Q:\mathbb C^N\to\mathbb C^{N'}\) real, spin-trivial, \(C'Q=QC\), \(\mathrm{spinJ}'Q=Q\,\mathrm{spinJ}\), \(s=a\beta^2\),
\[
K_{a,\beta,Q}=a^{-N'/2}\exp\big[\tfrac a2(\chi-\beta Q\lambda)^TC'(\chi-\beta Q\lambda)\big],\quad
L=D_m+sQ^\dagger Q,\quad G=L^{-1},\quad D'=1-sQGQ^\dagger .
\]
\(D'\) as written needs \(\det L\ne0\); for singular \(L_0\) (P): \(N_0=\ker D\cap\ker Q\) reduces \(D\) and \(Q^\dagger Q\), \(L_m|_{N_0}=m\), and
\[
D'_0:=\lim_{m\to0^+}D'_m=1-sQ\,(L_0|_{N_0^\perp})^{-1}Q^\dagger\quad(\text{inverse extended by }0\text{ on }N_0)
\]
(review [`donor334-fock-review.md`](../donor334-fock-review.md), [`donor334-four-reviews.md`](../donor334-four-reviews.md), Codex).

Instances: (P) physical step \(a=3,\beta=3^{-1/2},s=1\), \(\Pi=Q^\dagger Q\) a rank-\(N'\) projection; (P\(_b\)) \(a=c_b^{-1},\beta=b^{-1/2}\), \(s=2/(b-1)\); (E) E04 \(a=\beta=s=1\), \(\tfrac12\le Q\le1\).

(F1) \(\mathrm{Re}D_m=m+(1-m)D^\dagger D\ge\min(m,1)\). (F2) \(\overline X=\mathrm{spinJ}^{-1}X\mathrm{spinJ}\) for \(X=D_m,Q^\dagger Q\).

## T1. Exact factorization

\[
\tfrac12\lambda^TCD_m\lambda+\tfrac a2(\chi-\beta Q\lambda)^TC'(\chi-\beta Q\lambda)=\tfrac12\Phi^T\mathcal A\Phi,\qquad
\mathcal A=\begin{pmatrix}CL&-a\beta Q^TC'\\-a\beta C'Q&aC'\end{pmatrix}.
\]

**Lemma S.** \(M=\begin{pmatrix}X&Y\\-Y^T&Z\end{pmatrix}\) skew, \(\det X\ne0\): \(\mathrm{Pf}M=\mathrm{Pf}X\,\mathrm{Pf}(Z+Y^TX^{-1}Y)\), from \(M=P^T\mathrm{diag}(X,W)P\), \(P=\begin{pmatrix}1&X^{-1}Y\\0&1\end{pmatrix}\), \(\det P=1\).

Order \((c,f)\): \(Y^TX^{-1}Y=-sCQ^\dagger Q\Rightarrow\mathrm{Pf}\mathcal A=a^{N'/2}\mathrm{Pf}(CD_m)\) (always). Order \((f,c)\), \(\det L\ne0\): \(Y^TX^{-1}Y=-asC'QGQ^T\Rightarrow\mathrm{Pf}\mathcal A=\mathrm{Pf}(CL)\,a^{N'/2}\mathrm{Pf}(C'D')\). Ordering sign \((-1)^{NN'}=1\).

\[
\boxed{\mathrm{Pf}(CD_m)=\mathrm{Pf}(CL)\,\mathrm{Pf}(C'D')}
\]
\[
\tfrac12\Phi^T\mathcal A\Phi=\tfrac12(\lambda-a\beta GQ^\dagger\chi)^TCL(\lambda-a\beta GQ^\dagger\chi)+\tfrac12\chi^TaC'D'\chi .
\]

Polynomial forms (no invertibility): (i) \(\int d\lambda\,Ke^{\frac12\lambda^TCD_m\lambda}=a^{-N'/2}\sum_J\mathrm{Pf}(\mathcal A_{f\cup J,f\cup J})\chi_J\), equal to \(a^{-N'/2}\mathrm{Pf}(CL)e^{\frac12\chi^TaC'D'\chi}\) when \(\det L\ne0\); (ii) \(\mathrm{Pf}(CD_m)=\sum_I\mathrm{sgn}(I,I^c)\mathrm{Pf}((-sCQ^\dagger Q)_{II})\mathrm{Pf}((CL)_{I^cI^c})\), \(|I|\le\mathrm{rank}\,Q\).

Invertibility: \(\mathcal A_{cc}=aC'\) always; \(\mathrm{Re}L=m+(1-m)D^\dagger D+sQ^\dagger Q\).
- (E): \(\mathrm{Re}L\ge\min(m,1)+\tfrac14\), \(\|L^{-1}\|\le4\) for all \(m\ge0\), all \(U\).
- (P), (P\(_b\)): \(\|L^{-1}\|\le\min(m,1)^{-1}\) (\(m>0\)); \(\ker L_0=\ker D\cap\ker Q\); \(\mu_s(U)=\lambda_{\min}(D^\dagger D+s\Pi)\ge\min(s,1)\frac{\kappa^2\delta^2}{2+\delta^2}\), \(\kappa=\min_{u\in E_\delta,\|u\|=1}\|Qu\|\), \(E_\delta=1_{[0,\delta^2)}(D^\dagger D)\) (if \(E_\delta=0\): \(D^\dagger D\ge\delta^2\) directly). No \(U\)-uniform lower bound for \(\mu_s\) is supplied here; for (P) on all of Adm the reviewer's calculation in [`overlap334-gap-review.md`](../overlap334-gap-review.md) gives \(D^\dagger D+Q^\dagger Q\ge\tfrac1{156}\) (Codex; distinct Claude review [distinct_review_first_step_gap.md](distinct_review_first_step_gap.md): pass with qualification; C01 bound 29241 for the inverse).
- Coarse kernel: \(\det L\ne0\Rightarrow\ker D'=Q\ker D_m\).

## T2. Signs

**Lemma H.** \(CX\) skew, \(\overline X=\mathrm{spinJ}^{-1}X\mathrm{spinJ}\): \(p_X(z)=\mathrm{Pf}(C(X-z))\in\mathbb R[z]\), \(p_X(z)=\prod_{k}(\nu_k-z)\) with \(\{\nu_k\}\sqcup\{\nu_k\}=\mathrm{spec}X\), \(\{\nu_k\}\) closed under conjugation; \(\mathrm{spec}X\subset\{\mathrm{Re}>0\}\Rightarrow\mathrm{Pf}(CX)=\prod_k\nu_k=e^{\frac12\mathrm{Tr\,Log}X}>0\).

(2.1) \(m>0\), every admitted \(U\): \(\mathrm{Pf}(CL_m)>0\), \(\mathrm{Pf}(C'D'_m)>0\) (path \(X_t=D_m+tsQ^\dagger Q\), \(\mathrm{Re}X_t\ge\min(m,1)\), \(\mathrm{Pf}(CX_0)>0\)). Every factor has sign \(+1\) on the whole admitted set.

(2.2) \(m>0\): \(\mathrm{Pf}(CX)=e^{\frac12\mathrm{Tr\,Log}X}\), \(X=D_m,L_m,D'_m\), \(\mathrm{Tr\,Log}D_m=\mathrm{Tr\,Log}L_m+\mathrm{Tr\,Log}D'_m\); \(\mathrm{spec}D'_m\subset\{|2w-1|\le1\}\setminus\{0\}\) via \(D'^{-1}=1+sQD_m^{-1}Q^\dagger\), \(\mathrm{Re}\ge1\).

(2.3) \(m=0\), (E) or (P) with \(\ker D\cap\ker Q=0\): \(\mathrm{Pf}(CL_0)>0\), \(\mathrm{Pf}(C'D'_0)=\mathrm{Pf}(CD_0)/\mathrm{Pf}(CL_0)\ge0\), \(\ker D'_0=Q\ker D\), \(\dim=2r\).

(2.4) \(m=0\), (P), \(N_0=\ker D\cap\ker Q\ne0\), \(\dim N_0=2r'\): \(\mathrm{Pf}(CL_m)=m^{r'}p_{\rm fl}(m)\), \(p_{\rm fl}(0)>0\); \(\mathrm{Pf}(C'D'_m)=m^{r-r'}p(m)/p_{\rm fl}(m)\); \(\ker D'_0=Q\ker D\), \(\dim=2(r-r')\), with \(D'_0\) the limit above: \(D'_0y=0\Rightarrow v=s(L_0|_{N_0^\perp})^{-1}Q^\dagger y\), \(Qv=y\), \(Dv=0\); conversely \(Dw=0\), \(w\perp N_0\Rightarrow D'_0Qw=0\). At \(m=0\) exactly, every fine-containing minor of (i) vanishes when \(N_0\ne0\); \(D'_0\) is defined only as the limit.

(2.5) Vacuum-null backgrounds: zero of order \(r\) splits \(r'+(r-r')\); every coefficient is the polynomial form (i).

(2.6) Fiber density (P), \(m>0\): \(\rho_c(\chi)=\int dU_{\rm free}\prod_pW_\beta\,a^{-N'/2}\mathrm{Pf}(CL_m)e^{\frac12\chi^TaC'D'_m\chi}\), with \(\prod_pW_\beta\,\mathrm{Pf}(CL_m)\ge0\).

## T3. Pfaffian analogues of the donor identities

The \(\mathrm{Tr\,Log}\) forms below hold on the nonsingular spectral domain (\(m>0\), or \(m=0\) with \(N_0=0\)).

\[
\int d\chi\,K=a^{-N'/2}\mathrm{Pf}(aC')=1,\qquad
\mathrm{Pf}(CL(U^g))=\mathrm{Pf}(CL(U)),\quad\mathrm{Pf}(C'D'(U^g))=\mathrm{Pf}(C'D'(U)),
\]
\[
\mathrm{Pf}(CL_m)=e^{\frac12\mathrm{Tr\,Log}L_m},\quad\mathrm{Pf}(C'D'_m)=e^{\frac12\mathrm{Tr\,Log}D'_m},\quad
\int d\lambda\,Ke^{\frac12\lambda^TCD_m\lambda}=e^{\frac12\mathrm{Tr\,Log}L_m-\frac12\mathrm{Tr}_{N'}\log a}e^{\frac12\chi^TaC'D'_m\chi},
\]
\[
\int d\chi\,e^{\frac12(Z'\chi)^TC'X(Z'\chi)}=\det Z'\,\mathrm{Pf}(C'X)\quad(Z'\text{ real},\ C'Z'=Z'C').
\]

| donor identity | donor content | Pfaffian analogue | status |
|---|---|---|---|
| `pay` Bound:20; `chargeA` Beet:51 | vacuum charge \(e^{\mathrm{tr}\,\texttt{earnings}}\) | charge \(\det G=1\); factors gauge invariant | proved |
| `lit` Bound:21; Moose:32–34 | modulus \(e^{\frac14\mathrm{Re\,tr}}\) | \(\mathrm{Pf}(C'D'_m)=e^{\frac12\mathrm{Tr\,Log}D'_m}>0\), signed | proved, \(m>0\); \(m=0\): (2.3)–(2.4) |
| `rod` Bound:22 | same for the fine factor | \(\mathrm{Pf}(CL_m)=e^{\frac12\mathrm{Tr\,Log}L_m}>0\) | proved, \(m>0\); \(m=0\): (E) all \(U\), (P) iff \(N_0=0\) |
| `sea` Bound:23; Coeur:11–13 | \(\Gamma(\texttt{lake})\texttt{filled}(\texttt{foal})=e^{\mathrm{tr}}\texttt{filled}(\texttt{wh})\) | Gaussian integral above; polynomial form when \(L\) singular | proved |
| `fired` Bound:24; `fire` Beet:52–53 | normalization with division by `sect0·chargeA` | \(\int d\chi\,K=1\) | route `uv20` 106–111 |
| `scaleZ`, `wheel` Locus:51,70 | normalized dilation | \(\det Z'\,\mathrm{Pf}(C'X)\); dilation through \(\beta\) | proved |
| `Gild` ⇒ `Tender` Bound:39 | smallness hypotheses | none: every admitted \(U\), \(m>0\) | unnecessary |
| `projN`, `projP` Bound:18–19 | Weyl projectors | none | unnecessary |
| `chart`, `relV`/`changeM`, `v`; `Phase.orbit` Global:90–95 | chiral phase section | Pf a global polynomial with sign \(+1\) | unnecessary |
| `earnings`/`ingot` Falcon:21, Moose:32 | log series under \(\|\texttt{moist}\|\le\frac12\) | principal Log on \(\{\mathrm{Re}>0\}\) (Lemma H) | replaced |

## Checks

Script `pf_checks.py` (Claude scratch, not committed). Exact (`Fraction`): Lemma S in both orders (\(N+N'\le24\)); polynomial form (ii) with singular \(X\), \(\mathrm{rank}\,Y=4\); Pfaffian Jacobi identity; form (i). Floating point (toy \(N=16\), \(N'=8\), planted zero modes): (1.2), (1.3) and Lemma H to \(5.3\times10^{-15}\) relative; all factors \(+1\); \(m\to0\) scaling \(\mathrm{Pf}/m^r\), \(\mathrm{Pf}_{\rm fl}/m^{r'}\), \(\mathrm{Pf}_c/m^{r-r'}\) converge (\(\dim\ker D,\dim N_0\)) \(=(4,0),(4,4),(8,4)\); \(\ker D'_0=Q\ker D\) to \(10^{-16}\); gauge invariance to \(2.4\times10^{-15}\); gap lemma on 40 backgrounds; \(\mathrm{spec}D'\subset\{|2w-1|\le1\}\) on 20 backgrounds. These finite checks do not replace the proofs.
