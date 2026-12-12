# The gauge remainder R in the donor's top-level input class: activity norms, Charged bound, forced large fields, route Retag

Issue #305, route `adjoint_overlap`, C15 rows "bare weight \(w=f*f\)" (option M1) and "initial representation". Human operator: Li Botao. Author: Claude subagent W12 (Anthropic); host re-computation of \(r''(0)\theta_0^4\), \(S_8\), \(C_*\) and both thresholds, and spot-check of [A:84–89], [Mk:137–145], [Pa:126–133]. Uses [`overlap334-gap-review.md`](../overlap334-gap-review.md) and [`donor334-four-reviews.md`](../donor334-four-reviews.md). Proposed for distinct non-Claude review; no gate claimed.

Donor `OpenAI-chiral-20261115@986dd35e`. Tags:
- [Co] `YM/CF/Vp929/Budget/Correction.lean`, [Br] `YM/CF/Scree/Brief.lean`, [Lo] `YM/CF/Scree/Locus.lean`
- [Mk] `YM/RG/Masks.lean`, [Pa] `YM/RG/PathActions.lean`
- [A] `YM/CF/Vp929/Stage/API.lean`, [Bh] `…/Stage/Branch.lean`
- [Ar] `YM/CF/Vp929/Retag/Arrival.lean`, [En] `…/Retag/Entry.lean`, [Sw] `…/Retag/Switch.lean`, [Rg] `…/Retag/Registrars.lean`, [Mi] `…/Retag/Mint.lean`, [Sz] `…/Retag/Size.lean`
- [Pr] `YM/CF/Beau/Pour.lean`, [Sg] `YM/CF/Beau/Sign.lean`, [Ap] `YM/CF/Bloom/Apse.lean`, [Ro] `YM/CF/Hype/Rome.lean`, [Fg] `YM/CF/Haro/Fig.lean`, [Cu] `YM/CF/Haro/Cubit.lean`, [Pu] `YM/CF/Pastry/Puff.lean`
- [De] `YM/Extra/WILSON_STARTUP/Design.lean`, [Ow] `…/WILSON_STARTUP/Ownership.lean`, [Cl] `…/WILSON_STARTUP/Clock.lean`, [Fa] `…/WILSON_STARTUP/Face.lean`
- [Bo] `YM/CF/Vale/Bob.lean`, [Sa] `YM/CF/Vale/Sail.lean`, [Ok] `YM/CF/Vale/Oak.lean`
- [Ru] `YM/CF/Nova/Rune.lean`, [Er] `YM/CF/Nova/Era.lean`, [Go] `YM/CF/Nova/Gore.lean`
- [MG] `YM/Gauge/MatrixGroup.lean`, [Col] `YM/Gauge/Colors.lean`, [Si] `YM/Lattice/Site.lean`, [Su] `YM/Lattice/Support.lean`, [Se] `YM/Pressure/Seeds.lean`
- [Rv] `YM/CF/Rue/River.lean`, [Pl] `YM/CF/Reef/Pole.lean`

## 0. Notation

\(U\sim e^{i\theta\sigma_3}\), \(\mathrm{chord}\,U=\|U-1\|_F/\sqrt2=2\sin\tfrac\theta2\) [MG:122], \(\mathrm{price}\,U=1-\tfrac12\mathrm{Re\,tr}\,U=\tfrac12\mathrm{chord}^2\) [MG:119,124], \(a(U)=2-\mathrm{Tr}\,U=\mathrm{chord}^2\). From [gauge_weight_analyticity.md](gauge_weight_analyticity.md): \(\log w=\log w(1)-\kappa a+R\) on \(\theta<2\theta_0\), \(\kappa=118096.318\); \(b=\beta+2\kappa\);
\[
\omega_b(U)=\frac{W_\beta(U)}{w(1)e^\beta}=\begin{cases}e^{-b\,\mathrm{price}\,U+R(U)},&\theta<2\theta_0\\0,&\theta\ge2\theta_0\end{cases},\qquad
\prod_fW_\beta(U_f)=(w(1)e^\beta)^{|\mathcal F|}\prod_f\omega_b(U_f).
\]
\(y\in[x,\tfrac43x]\); \(t=\mathrm{temp}\,y=y^{-1/2}M_y\), \(M_y=e^{(\log\log y)^2}\) [Se:25; Cl:19; Sz:32–35]; \(\tau=t/\theta_0\); \(\delta_y=\mathrm{dleaf}(y)/1000=t/(1000\sqrt{y+\mathrm{billX}})\) [Sz:41–52]; \(\sigma_y=3M_y\), \(\gamma_y=e^{-M_y/2}\) [Sz:67–71; Cl:24].

## T1. Donor activity norms

\[
\texttt{Charged}\,p\,I\,j\,L\,h\,\delta\,F=\texttt{IncX}\,F.1\wedge\texttt{Dark}\,F.2\wedge\texttt{Ionic}\,p\,L\,F.1\wedge\texttt{mintv}(\texttt{treeΘ}\,p\,L)\,j\,I.M\,F.1\quad[\mathrm{Co}:37\text{–}42].
\]
IncX [Br:60–62]: \(\exists v\), \(\forall X\) \(\texttt{PressB}\,p\,X\,(E_X)\,h\,v_X\); \(\forall x\): \(\sum_{X.1=x}e^{\mathrm{coverNumber}_B(X.2)}v_X\le\delta\) [Mk:145]. PressB [Br:54–59]: LocalOn \(X.2\); Flour (even exterior degree in \(X.2\)) [Pu:14–15]; measurable; gaugeV; worth: \(\mathrm{pingS}(t,X.2,U)\Rightarrow\texttt{Signs}\,p\,X.1\,(A\mapsto\mathrm{crumb}_zE_X(\mathrm{increment}\,U\,A))\,c_z\) [Br:51], \(\sum_z(1+\mathrm{endL})^2h^{|z|}c_z\le v_X\) [Br:26–27]. Signs [Br:29–32]: \(\mathrm{ContDiffAt}\ \mathbb R\ p.\mathrm{order}\) at \(0\), \(\|D^jF(0)[k_1..k_j]\|\le c\) for \(j\le p.\mathrm{order}\), \(\texttt{dirBound}\,X.1\,k_i\). \(\mathrm{increment}\,U\,A(e)=\mathrm{lieExp}(A_e)U_e\) [Mk:118–119]; \(\texttt{dirBound}\,o\,A\): \(\|A_e\|\le t(1+\mathrm{sep}(e.1,o))^2\) [Mk:142–143] (\(\ell^\infty\) torus distance [Si:78–81]; operator norm of `colorMat` [Col:91,162]); pingS: chord \(<t\) on every face touching \(X.2\) [Br:36]; `Boot`: threshold \(=\mathrm{temp}\,y\le1\), \(B=\lceil(\log y)^2\rceil\), power 2, order 6 [A:84–92; Se:22].
Dark/ForceB [Br:64–75]: protect (\(F\ne0\Rightarrow\) marks \(\subseteq\) flags); costP: Signs in directions `openG` (zero on edges meeting \(\mathrm{halo}(5B,\text{marks})\)) [Br:63]; for activities local in \(\mathrm{halo}(5B)\) an order-0 sup bound [En:52,58–78].
Ionic [Pr:32–33] imposes `spark` [Sg:35–36] on hubs with \(\mathrm{coverNumber}^3<L\): \(\mathrm{crumb}_\emptyset E_X(1)=0\), \(D^2(\mathrm{crumb}_\emptyset E_X\circ\mathrm{increment}\,1)(0)[x,y]=0\) (affine \(x,y\)).
mintv [Ap:84; Ro:106–109]: \(\texttt{NullW}(\texttt{potion}\,K\,M\,(\texttt{heroP}(\texttt{StackL}\,F\,T)))\), \(\texttt{StackL}\,F\,T=\sum_{X\in T}\texttt{orbitPH}(F_X(1))\) [Fg:40], degree-(1,1) coefficients [Cu:17]; linear in \(F\), reads \(F\) at \(U=1\) only.
Holomorphy in the coupling/activity parameter only [Co:62–68; A:122–129,156–164].

Hence IncX, Dark are order-6 real jet norms in left link increments of size \(t(1+\mathrm{sep})^2\), sups over strictly small fields; Theorem 1 of [gauge_weight_analyticity.md](gauge_weight_analyticity.md) is no obstruction; \(R\in C^\infty\{\theta<2\theta_0\}\) is admissible as a regular activity wherever \(\{\mathrm{chord}<t\}\subset\{\theta<2\theta_0\}\); the governing size is the order-4 jet.

## T2. R as a regular activity

**Lemma 2.1.** \(W(\theta)=\sum_na_n\frac{\sin n\theta}{\sin\theta}=\sum_na_nU_{n-1}(\cos\theta)=:\tilde W(a)\), \(\cos\theta=1-\tfrac a2\). With \(U_m^{(k)}=2^kk!\,C^{(k+1)}_{m-k}\), \(|C^{(\lambda)}_m(c)|\le C^{(\lambda)}_m(1)\) (\(\lambda>0\), \(|c|\le1\)), \(C^{(k+1)}_m(1)=(2k+2)_m/m!\):
\[
\tilde W^{(k)}(0)=(-1)^k\frac{k!}{(2k+1)!}\sum_n\hat f_n^2\prod_{i=1}^k(n^2-i^2),\qquad\sup_{0\le a\le4}|\tilde W^{(k)}(a)|=|\tilde W^{(k)}(0)|,
\]
\[
R(U)=r(a(U)),\quad r(a)=\log\tilde W(a)-\log\tilde W(0)+\kappa a\in C^\infty[0,4\sin^2\theta_0),\quad r(0)=r'(0)=0,\quad\kappa=\tfrac{\mu_1-1}6,
\]
\(\sum_n\hat f_n^2n^{2j}=\tilde W(0)\mu_j\), \(\nu_k=|\tilde W^{(k)}(0)|/\tilde W(0)\):

| \(k\) | \(\mu_k\theta_0^{2k}\) | \(\nu_k\theta_0^{2k}\) | \(r^{(k)}(0)\theta_0^{2k}\) |
|---|---|---|---|
| 1 | 12.3017 | 2.05029 | 0 |
| 2 | 543.337 | 9.05560 | 4.85193 |
| 3 | \(1.74338\cdot10^5\) | 207.545 | \(-169.083\) |
| 4 | \(2.69564\cdot10^8\) | \(1.78283\cdot10^4\) | \(1.62310\cdot10^4\) |
| 5 | \(1.26310\cdot10^{12}\) | \(3.79720\cdot10^6\) | \(-3.61432\cdot10^6\) |
| 6 | \(1.40549\cdot10^{16}\) | \(1.62510\cdot10^9\) | \(1.57801\cdot10^9\) |
| 7 | \(3.18342\cdot10^{20}\) | \(1.22694\cdot10^{12}\) | \(-1.20349\cdot10^{12}\) |

\(\lim_{z\to0}R(z\theta_0)/z^4=r''(0)\theta_0^4/2=2.42596\in[2.42318,2.42875]\) ([`donor334-four-reviews.md`](../donor334-four-reviews.md)).

**Lemma 2.2.** \(a\le a_0\): \(\tilde W(a)\ge\tilde W(0)(1-\kappa a_0)\); \(L_m=\sum_{k=1}^m(k-1)!\,B_{m,k}(\nu_1,\nu_2,\dots)(1-\kappa a_0)^{-k}\); \(\rho_m:=\sup_{[0,a_0]}|r^{(m)}|\le|r^{(m)}(0)|+a_0L_{m+1}\) (\(m\ge2\)), \(\rho_1\le a_0\rho_2\), \(\rho_0\le\tfrac12a_0^2\rho_2\).

**Lemma 2.3 (one plaquette).** Edges \((f.1,\mu),(f.1+\hat\mu,\nu),(f.1+\hat\nu,\mu),(f.1,\nu)\) [Fa:16–18]; \(\ell(A)=a(U_f(\mathrm{increment}\,V\,A))\), \(S(k)=\sum_{e\in f}\|k_e\|\):
\[
|D\ell(0)[k]|\le2\,\mathrm{chord}(U_f)S(k)<2tS(k),\qquad |D^m\ell(0)[k_1..k_m]|\le2\prod_iS(k_i)\ (m\ge2),
\]
(first order: \(\mathrm{Tr}(K_eW_e)=\mathrm{Tr}(K_e(W_e-1))\), \(K_e\) traceless; higher: majorant \(\prod_e\exp(\sum_is_i\|k_{i,e}\|)\)). Faà di Bruno:
\[
|D^j(r\circ\ell)(0)[k_1..k_j]|\le S_c^{\,j}\sum_{m=1}^j\rho_mB_{j,m}(2t,2,2,\dots),\qquad S_c=\sum_{e\in f}t(1+\mathrm{sep}(e.1,c))^2\in\{10t,13t,16t\}
\]
for \(c\) the corner \(f.1\), an adjacent corner, the opposite corner. \(j=4\): \(S_c^4[2\rho_1+(12+16t)\rho_2+48t^2\rho_3+16t^4\rho_4]=12r''(0)S_c^4(1+O(t))\); for \(t\le10^{-12}\) the maximum over \(j\le6\) is at \(j=4\).

**Lemma 2.4 (hub sum).** \(\tilde R=R\cdot1[\mathrm{chord}<1/240]\), \(E_R(c,\mathrm{touched}\,f)=\tfrac14\tilde R(U_f)\cdot1\) (\(c\in\mathrm{touched}\,f\)); \(\mathrm{coverNumber}_B(\mathrm{touched}\,f)=1\) [Su:49–69]; each site is corner \(f.1\) of 6 faces, adjacent corner of 12, opposite corner of 6:
\[
\sum_{X.1=x}e\,v_X=\tfrac e4[6v(10)+12v(13)+6v(16)]\le C_*\tau^4,\qquad C_*=\tfrac e4\cdot12r''(0)\theta_0^4(6\cdot10^4+12\cdot13^4+6\cdot16^4)(1+10^{-6})=3.1493\cdot10^7 .
\]

**Lemma 2.5.** Ionic: \(E_R(X)(1)=0\); \(D^2(R\circ U_f\circ\mathrm{increment}\,1)(0)=r''(0)D\ell\otimes D\ell+r'(0)D^2\ell=0\) (\(D\ell(0)=0\) at \(U=1\), \(r'(0)=0\)). mintv: \(\texttt{StackL}\,E_R\,T=0\), \(\texttt{NullW}(\texttt{potion}(\texttt{heroP}\,0))\) [Ap:79–83]. PressB fields: local, degree 0, measurable, gauge invariant (`paintR` an algebra homomorphism [En:71]). IncX.face: symmetric anchoring, \(R(U^{-1})=R(\bar U)=R(U)\), `echo` is link conjugation [Pl:8]. On \(\mathrm{Calm}(t)\cap\mathrm{FleetS}(t)\): \(\log\prod_f\omega_b=-b\,\mathrm{energy}+\sum_fR(U_f)\); donor \(H_0=-b\,\mathrm{basicP}\) [Lo:35; Bo:21–25; Ok:25], \(\mathrm{basicP}=\mathrm{energy}-\mathrm{bulk}\sum\mathrm{residual}\) [Bo:13–14], \(\mathrm{bulk}=1-\mathrm{direct}\) [De:23]; hence `K.top.clip.direct = 1` is required (otherwise \(b\,\mathrm{bulk}\sum\mathrm{residual}=O(M_y^4/y)\gg\delta_y\)). \(E_R\) is \(b\)-independent: `holoCorr_const` [Co:71].

**Theorem T2.** direct \(=1\), Boot \(y\,p'\), \(y\ge y_2:=1.434\cdot10^{49}\) ⇒ \(\texttt{IncX}\,\texttt{Utrue}\,E_R\,p'\,h\,\delta_y\), \(\texttt{Ionic}\,p'\,L\,E_R\), \(\texttt{mintv}(\cdot)\,E_R\).
Proof: \(C_*\tau^4\le t/(1000\sqrt{y+\mathrm{billX}})\iff y\ge1000C_*\theta_0^{-4}M_y^3(1+\mathrm{billX}/y)^{1/2}=1.0449\cdot10^{20}e^{3(\log\log y)^2}(1+\cdots)\); holds at \(y_2\) and above (\(\tfrac d{d\log y}\log(M_y^3/y)=\tfrac{6\log\log y}{\log y}-1<0\)). At \(y_2\): \(t=1.362\cdot10^{-15}\), \(\tau=3.27\cdot10^{-13}\). ∎

## T3. Large-field complement as forced activities

direct \(=1\), \(\mathrm{ell}=0\), panel \(=0\), cubic \(=\) loop \(=0\) [De:26,81,140–144; Ok:25]:
\[
\mathrm{inCh}(c,p',b,U)=b\sum_f\mathrm{cl}_t(\mathrm{chord}_f),\qquad \mathrm{cl}_t(s)=\begin{cases}s^2/2,&s\le t\\\mathrm{linear}\cdot ts,&s>t\end{cases}\ [\mathrm{Pa}:205\text{–}230],\qquad 0<\mathrm{linear}<\tfrac{\mathrm{direct}}{16}\ [\mathrm{Pa}:126\text{–}133].
\]
\(\phi_f(b)=\omega_b(U_f)e^{b\,\mathrm{cl}_t(\mathrm{chord}_f)}=\tfrac{w(U_f)}{w(1)}e^{2\kappa\,\mathrm{price}_f}e^{-b(\mathrm{price}_f-\mathrm{cl}_t)}\); \(0\le w\le w(1)\):
\[
\mathrm{chord}_f<t:\ \phi_f=e^{R(U_f)},\ |\phi_f|\le e^{\kappa t^2};\qquad \mathrm{chord}_f>t:\ \mathrm{price}-\mathrm{cl}_t\ge\tfrac7{16}s^2,\ |\phi_f|\le e^{-t^2(\frac7{16}\mathrm{Re}\,b-\kappa)} .
\]
\(F=\mathrm{flags}(t,U)\) [Mk:35–37], \(D\in\mathrm{parts}(\mathrm{widen}\,p')(F)\), pad \(\mathrm{halo}(4B)\) [Mi:39], \(P_D=\{f:\mathrm{touched}\,f\cap D\ne\emptyset\}\) disjoint; \(\texttt{minted}_R(z,U,D)=1[D\subseteq\mathrm{flags}(t,U)]\prod_{f\in P_D}\phi_f(z)\); \(\texttt{entry}_R\) = `entry` [En:37] with this `minted`.

**Lemma 3.1.** \(\mathrm{Re}\,z\ge x/3\ge y/4\): \(|\texttt{minted}_R|\le\exp(24|D|\kappa t^2-\tfrac{|D|}4t^2(\tfrac7{16}\mathrm{Re}\,z-\kappa))\le e^{-|D|[\frac7{256}M_y^2-24.25\kappa t^2]}\le e^{-\sigma_y|D|}\) when \(\tfrac7{256}M_y^2-3M_y-24.25\kappa t^2\ge0\Leftarrow M_y\ge111\Leftarrow y\ge6.4\cdot10^3\) (\(\#\{f\in P_D:\mathrm{chord}_f>t\}\ge|D|/4\), \(|P_D|\le24|D|\), \(t^2\mathrm{Re}\,z\ge M_y^2/4\)). ∎

**Lemma 3.2.** `TagRoom` \(p'\,\sigma_y\,\gamma_y\) [Mi:31–33]: \((8B+1)^4e^{2\cdot9^4-\sigma_y}\le\gamma_y\), \((2B+1)^4\gamma_y\le1\); `hit`, `Ac.forest`, `earns`, `earns_entry` [Mi:35–75] give \(\texttt{Dark}\,\texttt{Utrue}\,\texttt{entry}_R\,p'\,w\,(e^{\gamma_y}-1)\), \(e^{\gamma_y}-1\le\delta_y\) [Sz:53–66]; `shape`, `shape_turn` [En:58–99] verbatim. `bids` \(\iff4\log(8B+1)+13122\le\tfrac52M_y\Leftarrow y\ge1.289\cdot10^8\).

**Theorem T3.** \(y\ge1.289\cdot10^8\), \(t<2\sin\theta_0\), \(z\in\mathrm{aperture}(x)\): \(\texttt{Dark}\,\texttt{entry}_R(z)\le\delta_y\), and
\[
\prod_f\omega_b(U_f)=e^{-b\sum_f\mathrm{cl}_t}e^{\sum_{f\notin\cup P_D}R_f}\prod_D\texttt{minted}_R(b,U,D). \ ∎
\]

## T4. Route Retag

\(\Psi_m(U)=\texttt{pairWave}(CD_m(U))\) ([majorana_fock_and_projector.md](majorana_fock_and_projector.md) T1), \(\Psi_m:=0\) off Adm; \(\mathrm{denZ}_R\) = `denZ` [Lo:45] with \(\mathrm{relV}\mapsto\Psi_m\) [Lo:41]; \(\mathrm{den}_{\rm route}(b)(v)=\prod_f\omega_b(U_f)\cdot(\Psi\text{-factor})\); the entire nonvanishing constant \((w(1)e^\beta)^{|\mathcal F|}\) divided out.

**Theorem T4 (RetagR).** direct \(=1\), \(x\ge x_*\), \(x\le y\le\tfrac43x\), Boot \(y\,p'\), the unchanged donor hypotheses (\(p'.\mathrm{threshold}\le J.k\), IsleB, Roof, \(J.h\le\), \(60<\), \(N_0\,\mathrm{radiusB}\,y\le\)), Decent \(c\,p'\); \(T_R(z)=((E_R,\texttt{entry}_R(z,\mathrm{re})),(0,\texttt{entry}_R(z,\mathrm{im})))\):
1. \(\forall b\in\mathrm{aperture}(x)\): \(\mathrm{Both}(\texttt{Charged}\,p'\,\texttt{vanilla}\,K.j\,L\,h\,\delta_y)(T_Rb)\) (T2, T3, \(|A(\zeta)|\le|\zeta|\));
2. \(b:Z\to\mathrm{aperture}(x)\) holomorphic ⇒ \(\mathrm{HoloCorr}\,Z\,(T_R\circ b)\) (`top_holo` [Ar:36–50] with \(G(z)=(\#\mathrm{patch})^{-1}\prod_{P_D}\phi_f(z)\));
3. \(b\) real: \((T_Rb).2=0\) (`top_real` [Ar:33–35]) and for \(v\in\mathrm{FleetS}(t)\) [Rv:12]:
\[
\mathrm{den}_{\rm route}(b)(v)=\mathrm{denZ}_R\big(\texttt{construct}\,p'\,(V.L.\mathrm{path}\,0)\,K.\mathrm{top.clip}\,\texttt{vanilla}\,b\,(T_Rb).1\,0\big)(v),
\]
from pigment \(=0\), \(v=0\), \(\mathrm{tank}(A,c1)=c1\) [Lo:44–46; Sw:57], \(\mathrm{exponentL}(E_R)=\sum_{f:\mathrm{touched}f\cap F=\emptyset}R(U_f)\) [Lo:9–10], `registry` [Rg:77] (generic in `minted`) \(\texttt{fueled}=\prod_D\texttt{minted}_R\), and T3; on \(\mathrm{Calm}(t)\cap\mathrm{FleetS}(t)\), `fuel_one` [Lo:15–19]. ∎

| item | donor | route |
|---|---|---|
| binders | `Location.Boot x p`, `p.threshold ≤ J.k`, `IsleB`, `FleetS` conjunct | removed (no launch threshold) |
| left side | `denZ (Vale.launch V.L b p _)` [Sa:36–61] | \(\mathrm{den}_{\rm route}(b)\) |
| regular field of `T` | `topTag` regular 0 [Ar:32] | \(E_R\) (T2) |
| `Unmasked` [En:35] | \(D\subseteq\mathrm{flags}_b\wedge\mathrm{Healthy}_pD\) | \(D\subseteq\mathrm{flags}(t,U)\) |
| `minted` [En:36] | \(A(e^{-z\,\mathrm{tagEnergy}})\) | \(A(\prod_{P_D}\phi_f(z))\) |
| `minted_price`, `liability_pay` [En:47–51; Sz:67–87] | gain/liabilities | Lemma 3.1 |
| `toll_fuel`, `switch_launch` [Sw:30–60] | threshold switch | T4(3) |
| `relV`, `mateK` [Lo:41,47] | `changeM`, `mateK` | \(\Psi_m\), \(\Omega_{\rm ref}\) |
| `K.top.clip` | \(\mathrm{direct}\le1\) [Ar:52; Bo:21; Ow:23] | \(\mathrm{direct}=1\) |
| `aperture`, HoloCorr/real, `registry`, `sum_chart`, `unclamp`, `shape`, `shape_turn`, `TagRoom`, `earns`, `earns_entry`, `tiny`, `leaf_room`, `Decent` | — | unchanged |

`Bon.cap`/`film` [Bh:66–67] hold with `start := T_R` at \(x=y=X_k\) (\(\mathrm{enters}(X_k)\subset\mathrm{aperture}(X_k)\) [A:54,155]). [Go:11–19] is `Tab`, used by `tab_z` [Ru:20] for `primal` [Ru:10] on `Calm` [Er:43]; its phase-normalization role is replaced by \(\mathrm{Pf}(CD_m)>0\) ([pfaffian_block_factorization.md](pfaffian_block_factorization.md)).

## R. The route coupling \(x_0\ge2.36\cdot10^5\)

(R.1) \(\mathrm{temp}(x)\ge2\sin\theta_0=8.33332\cdot10^{-3}\iff x\le y_c=1.244\cdot10^{15}\): \(\mathrm{Adm}\subset\mathrm{Calm}(\mathrm{temp}\,x)\), \(1_{\mathrm{Calm}^c}\prod_fW_\beta\equiv0\) (\(\mathrm{chord}_f>2\sin\theta_0\Rightarrow w(U_f)=0\)); T3 is trivial there.

(R.2) Obstructions:
(i) `threshold_le` [A:92] with Boot: \(\mathrm{temp}\,y\le1\iff y\ge8.97\cdot10^5\); at \(x_0=2.36\cdot10^5\), \(\mathrm{temp}=1.152\): no Boot.
(ii) \(8.97\cdot10^5\le y\le y_c\): \(\mathrm{pingS}(t)\cap\mathrm{Adm}\) contains \(V\) with \(\theta(U_f)\to2\theta_0\), \(R(U_f)\to-\infty\); on \(\mathrm{Adm}\cap\mathrm{FleetS}\), \(\texttt{fueled}=1\) forces \(\sum_X\mathrm{crumb}_\emptyset E_X=\sum_fR(U_f)\), while Signs at \(j=0\) gives \(|E_X|\le v_X\): contradiction (also with \(\Psi:=1_{\rm Adm}\Psi_m\)).
(iii) **Lemma R.3 (necessity, scalar regular placement).** \(V=1\), \(k\) on one link \(e\), \(\|k_e\|=t\), \(k_X=(1+\mathrm{sep}(e.1,X.1))^2k\) admissible; six plaquettes contain \(e\), \(a(s)=2-2\cos(st)\):
\[
72\,r''(0)t^4=D^4\Big(\sum_fR(U_f)\Big)(1)[k^4]\le\sum_X(1+d_X)^{-8}v_X\le\frac{S_8}e\,\delta_y,\qquad S_8=1+\sum_{d\ge1}\frac{(2d+1)^4-(2d-1)^4}{(1+d)^8}=1.44397,
\]
\[
\Rightarrow\ y\ge2.1819\cdot10^{15}M_y^3\ \Rightarrow\ y\ge6.21\cdot10^{42}.
\]
(iv) TagRoom bids: \(y\ge1.289\cdot10^8\).
(v) Fine-block gap: no constraint at the first step ([`overlap334-gap-review.md`](../overlap334-gap-review.md), \(\ge1/156\)).

Binding constraint: the order-4 jet of \(R\). \(B_{\rm ref}\ge6.21\cdot10^{42}\) is necessary for any scalar regular placement of \(R\); \(1.434\cdot10^{49}\) is sufficient (T2). `art` Safe on Adm is not examined here.

## Threshold

\[
x_*=\max\{1.434\cdot10^{49},\ x_D\},
\]
implying T3 (\(\ge6.4\cdot10^3\)), TagRoom (\(\ge1.289\cdot10^8\)), `threshold_le` (\(\ge8.97\cdot10^5\)), support (\(\ge1.244\cdot10^{15}\)), `Rue.arrests` (\(y\ge5.5\cdot10^3\)); \(x_D\): `Decent.cut` [Ow:25] \(2\le\mathrm{temp}(y)e^{(\lceil(\log y)^2\rceil-2)/c.\mathrm{relaxation}}\) (at \(y_2\) iff \(c.\mathrm{relaxation}\le367\)) and IsleB (Haar a.e.).

## Checks

Scripts `moments.py`, `moments2.py`, `bounds.py`, `xstar.py`, `final.py` (Claude scratch, not committed). \(\tilde W(0)=3.52185866\cdot10^{-10}\), \(\kappa=118096.318\); \(\mu_k\) from two quadrature splits agree to 15 digits; \(\tilde W'(0)/\tilde W(0)+\kappa=-1.5\cdot10^{-36}\); \(C_*\) constant to 8 digits on \(y\in[10^{45},10^{300}]\). Host: \(r''(0)\theta_0^4=4.85191\) from the review's \(A,B\) midpoints; \(S_8=1.4439696\); coefficients \(2.18185\cdot10^{15}\), \(1.04486\cdot10^{20}\); thresholds \(6.208\cdot10^{42}\), \(1.43396\cdot10^{49}\). Not traced: the definition site of `mintv` (identified through [Ap:84]); `market` on zero atoms; `Push.BetaTransport.kinetic` equal to the \(b\)-coefficient of `inCh` in `cfield` [Co:94–96]. These finite checks do not replace the proofs.
