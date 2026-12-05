# Full source-density price and massless vacuum lower bound

Issue #305, route `adjoint_overlap`, C15 transfer row "sources". Human operator: Li Botao. Author: Claude subagent W13 (Anthropic); host re-check of Lemma E's product identity, Lemma A(c), Lemma D(D3) (resolvent derivation) and the constants of Corollary 2.1. Proposed for distinct non-Claude review; no gate claimed.

## Setting

Route (`n1/research/overlap_adjoint_20261205/`): `measure_and_chiral.md` 45–59 (\(D_m=m+(1-m)\,\mathrm{overlap}\), \(C=\mathrm{spinJ}^{-1}\mathrm{chir}\), \(C^\dagger C=1\)), 152–162 (gauge invariance of Pf), 197–199 (\(\mathrm{Pf}(CD_m)>0\) for \(m>0\), \(\ge0\) at \(m=0\)); `spectral_mass.md` 21–24 (\(D\) normal, \(|2z-1|=1\)), 186–208 (\(0<Z_0\le Z_{m_1}\le Z_{m_2}\)); `gauge_weight.md` 22–45, 33, 74–76; `quantitative_normalization.md` 36–37, 224–262; `free_anchor.md` 24–91 (\(H(p)^2\ge1\), \(\mathrm{overlap}^\dagger\mathrm{overlap}=d(p)1_4\ge\tfrac14\sin^2p_4\)); `raw_full_density.md` 22–175, 250–335; `physical_source_pfaffian_bound.md` 5–24; [one_step_identity.md](one_step_identity.md) §0, §1; [majorana_fock_and_projector.md](majorana_fock_and_projector.md) T1; [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) 13, 16, 38–40, 56; [pfaffian_block_factorization.md](pfaffian_block_factorization.md); [fine_block_gap.md](fine_block_gap.md) T1.6.

\(\Lambda=\mathbb Z_{N_0}\times\mathbb Z_{L_1}\times\mathbb Z_{L_2}\times\mathbb Z_{L_3}\), \(N_0\in2\mathbb N\), \(s=\sin\tfrac\pi{N_0}\ge\tfrac2{N_0}\); fermions antiperiodic in \(x_0\); \(4|\Lambda|\) links, \(6|\Lambda|\) plaquettes, \(12|\Lambda|\) generators.
\[
Z_m=\int\prod_edU_e\prod_pW_\beta(U_p)\,\mathrm{Pf}(CD_m(U)),\qquad\bar Z_m=W_\beta(1)^{-6|\Lambda|}Z_m,\qquad W_\beta(1)=e^\beta w(1).
\]
\(B(r)=\mathrm{Haar}\{\|1-U\|\le r\}\); \(R=\|\nabla f\|^2/\|f\|^2\) (unit-\(S^3\) metric); \(\theta_U\in[0,\pi]\), \(\|1-U\|=2\sin(\theta_U/2)\). Norms: \(\|\sum_Sc_S\xi_S\|^2=\sum_S|c_S|^2\) on \(\mathcal E\) and \(\mathcal E\hat\otimes\Lambda(\lambda)\); \(\|c\|_h^2=\sum_Jh^{2|J|}|c_J|^2\); \(N_1(O)=\sum_S|O_S|\).

## Donor extraction

Donor `OpenAI-chiral-20261115@986dd35e`: [Lo] `YM/CF/Scree/Locus.lean`, [EL] `YM/CF/Vp929/EveryLevel.lean`, [Mk] `YM/SU5/FiniteGaugeData/LocalLimit/Transfer/Marked.lean`, [Dv] `…/Transfer/Divide.lean`, [Br] `…/Transfer/Bridge.lean`, [Pr] `…/Transfer/Prices.lean`, [Vo] `YM/SU5/FiniteGaugeData/LocalLimit/Voyage.lean`.

(E1) `Phys n = Wave (Single n)` [Lo:31], `Wave n = Ket (Finset n)` [`YM/CF/Fock/Coord.lean`:13], `Ket n = EuclideanSpace ℂ n` [`YM/CF/Operator/Basic.lean`:20]: \(\|\psi\|^2=\sum_S|\psi(S)|^2\); \(h\) only in activity norms (`tariff` [`YM/CF/Scree/Brief.lean`:27], power 2 [`YM/CF/Vp929/Stage/API.lean`:88]), absent from `Priced`.

(E2) [Lo:35,37,45,47,50]: \(\mathrm{denZ}(V)=e^{\mathrm{betaL}}\mathrm{acts}(\mathrm{tank}(\cdot)(\mathrm{board}\,V))(\mathrm{relV}\cdots)\), \(\mathrm{partitionZ}=\int\langle\mathrm{mateK},\mathrm{denZ}\rangle\,d\,\mathrm{city}\).

(E3) `Priced` [EL:97–101; EL:68]: lower \(e^{-w\,\mathrm{sites}}\le\|\mathrm{compensated}\|\); permits Envelope(denZ); valid \(\mathrm{partitionZ}\ne0\); rate \(\|\mathrm{ratioField}\,i\|\le e^{v\,\mathrm{sites}}\), \(\mathrm{ratioField}\,i=\mathrm{partitionZ}^{-1}\mathrm{denZ}\,i\). `produced` [EL:104–109]: lower\((w)\) ∧ permits ∧ \(\|\mathrm{field}\,i\|\le e^{v'\mathrm{sites}}\) ∧ \(v'+w\le v\) ⇒ `Priced w v`; \(\mathrm{ratioField}=\mathrm{compensated}^{-1}\mathrm{field}\) [EL:107]; \(\|\mathrm{compensated}\|\) unfolds to \(e^{-\mathrm{Re}X.v}|\mathrm{partitionZ}|\) [EL:83; Pr:75] (definition sites not fetched; inferred from use).

(E4) Consumption. `strip_difference` [Dv:77–90]: \(\|\mathrm{ratioField}_Q\,i-\mathrm{ratioField}_{Q'}\,i\|\le(1+e^{bn_K})\varepsilon e^{cn_K}\) from lower, permits, rate. `Gap` [Br:118–124]: priceA, priceH, compare_density \(\le\) outage, ratio_transfer \(\le\) divisionBill; \(\mathrm{divisionBill}=(1+e^{(\mathrm{expense}_i+|\mathrm{serviceCost}_i|)\mathrm{sites}_i})\,\mathrm{outage}\,e^{\mathrm{thermalCost}_i\mathrm{sites}_i}\) [Br:95–96], \(\mathrm{outage}=\mathrm{horizontalPrice}_i\cdot\mathrm{decay}\,n\,(\log2)\cdot e^{(\mathrm{volumePrice}_i+1)\mathrm{game}\,m}\) [Br:66–67]; `shrinks` [Br:99–110]. `Gap.mark_bound` [Br:144–153] with `read` [Mk:47–48], `ratio` [Mk:55], [Mk:72–74], `upper` [Mk:116]. Level-0 input: `stationed`, `paired` take \(e^{-\tau\,\mathrm{sites}(\mathrm{cell}\,m\,B\,R.L\,0)}\le\|\mathrm{compensated}\cdots\|\) [Br:85,138]; `cap_price` [Pr:104–114]; `mono_sites` [Pr:61]: level 0 is the coarsest. `thaw` [Vo:148–154] from `mark_bound`, `shrinks`, `heatGap` [Vo:140–144], `each_level` [Vo:132–134]; `Tape.lower` [Vo:73]; one \(\tau\) for all periods [Vo:90–93].

Route row: \(\|\mathrm{den}/Z\|\le e^{v|\Lambda|}\) ↔ rate/produced; \(|Z|\ge e^{-w|\Lambda|}\) ↔ lower; \(\mathrm{sites}\mapsto|\Lambda|\), \(e^{-X.v}\mapsto W_\beta(1)^{-6|\Lambda|}\).

## T1. Source-density norm

**Theorem 1.** \(m\in[0,1]\), \(A=CD_m(U)\), \(\sigma_1..\sigma_{6|\Lambda|}\) its singular values (one per degenerate pair), \(\phi=\tfrac{1+\sqrt5}2\), \(m_h=\tfrac{m+h^2}{1+h^2}\):
\[
(1.1)\quad\Big\|\int d\lambda\,e^{\frac12\lambda^TA\lambda+\eta^T\lambda}\Big\|=\|\Psi_A\|=\prod_j(1+\sigma_j^2)^{1/2}\le2^{3|\Lambda|};
\]
\[
(1.2)\quad\Big\|\int d\lambda\,e^{\frac12\lambda^TA\lambda+\eta^T\lambda}\Big\|_h=\prod_j(h^4+\sigma_j^2)^{1/2}\le\min\big((1+h^4)^{3|\Lambda|},\,(1+h^2)^{6|\Lambda|}\mathrm{Pf}(CD_{m_h}(U))\big);
\]
\[
(1.3)\quad\|\mathrm{den}_0(U)\|\le\prod_pW_\beta(U_p)\,\|\hat\rho_0(O(U))\|\,\|\Psi_A\|,\quad\|\hat\rho_0(O)\|\le N_1(O),\quad\|\hat\rho_0(e^{\eta^T\lambda})\|\le\phi^{12|\Lambda|};
\]
\[
(1.4)\quad\sup_{0\le m\le1}\sup_U\frac{\|\mathrm{den}_0(U)\|}{Z_m}\le e^{v|\Lambda|},\qquad v=w+3\log2+|\Lambda|^{-1}\log\sup_U\|\hat\rho_0(O(U))\|
\]
(\(O=1\): \(v=w+3\log2\); \(O=e^{\eta^T\lambda}\): \(+12\log\phi\); (1.2): \(v=w+3\log(1+h^4)\));
(1.5) compensated \(:=W_\beta(1)^{-6|\Lambda|}Z_0\ge e^{-w|\Lambda|}\), field \(:=W_\beta(1)^{-6|\Lambda|}\mathrm{den}_0\), \(\|\mathrm{field}(U)\|\le e^{(v-w)|\Lambda|}\), \(\mathrm{den}_0\) Borel bounded: the hypotheses of `produced` [EL:104] with \(\mathrm{sites}=|\Lambda|\).

Proof.
\[
[\eta_J]\int d\lambda\,e^{\frac12\lambda^TA\lambda+\eta^T\lambda}=\pm\mathrm{Pf}(A_{J^cJ^c}),\qquad\sum_St^{|S|/2}|\mathrm{Pf}A_{SS}|^2=\|\Psi_{\sqrt tA}\|^2=\prod_j(1+t\sigma_j^2)
\]
(`raw_full_density.md` 22–95, 165–175; [majorana_fock_and_projector.md](majorana_fock_and_projector.md) T1); \(t=1\): (1.1); \(t=h^{-4}\), \(|J|=12|\Lambda|-|S|\): \(\sum_Jh^{2|J|}|\mathrm{Pf}A_{J^cJ^c}|^2=\prod_j(h^4+\sigma_j^2)\); \(\sigma_j\le\|D_m\|\le m+(1-m)\|D\|\le1\). \(\mathrm{Re}D_m\ge0\):
\[
\prod_j(h^4+\sigma_j^2)=\det(h^4+D_m^\dagger D_m)^{1/2}\le|\det(h^2+D_m)|=\mathrm{Pf}(C(h^2+D_m))^2=(1+h^2)^{12|\Lambda|}\mathrm{Pf}(CD_{m_h})^2
\]
(full-rank \(P=1\) case of `physical_source_pfaffian_bound.md` 19–24). (1.3): \(\hat\rho_0(\xi_S)\) is a product of \(|S|\) norm-one creators; \(\hat\rho_0(1+\eta_i\lambda_i)=1+a^\dagger_{\eta_i}a^\dagger_{\lambda_i}\) has blocks \(\begin{pmatrix}1&0\\\pm1&1\end{pmatrix}\) of norm \(\phi\). (1.4): \(\prod_pW_\beta\le W_\beta(1)^{6|\Lambda|}\) (Lemma A(a)), \(Z_m\ge Z_0\) (`spectral_mass.md` 208), Theorem 2. ∎

## Lemmas

**Lemma A.** (a) \(0\le W_\beta(U)\le W_\beta(1)\). (b) \(W_\beta(U)/W_\beta(1)\ge e^{-(\beta/2)\|1-U\|^2}(1-\theta_U^2R/6)\). (c) \(R\le R_{\rm an}=8\cdot1920^2e^{-4/3}=7.7738\times10^6\). (d) \(w(1)\ge e^{-8/3}B(1/480)\), \(\log w(1)\ge-22.739\).
Proof. \(w(U)=\langle f,\lambda_Uf\rangle\), \((\lambda_Uf)(V)=f(U^{-1}V)\). (a) \(w(U)\le\|f\|^2\), \(e^{(\beta/2)\mathrm{Tr}U}=e^\beta e^{-(\beta/2)\|1-U\|^2}\). (b) \(w(1)-w(U)=\tfrac12\|f-\lambda_Uf\|^2\), \(\|f-\lambda_Uf\|\le\theta_U\|\tilde Xf\|\), \(\|\tilde Xf\|^2=\tfrac13\|\nabla f\|^2\) (\(f\) central, Ad transitive on the unit sphere). (c) \(y=240\|1-U\|\): \(|\partial_\theta f|=240\cos\tfrac\theta2\frac{2y}{(1-y^2)^2}e^{-1/(1-y^2)}\le240\sup_{t\ge1}2t^2e^{-t}=1920e^{-2}\); \(\|\nabla f\|^2\le1920^2e^{-4}B(\tfrac1{240})\), \(\|f\|^2\ge e^{-8/3}B(\tfrac1{480})\), \(B(\tfrac1{240})\le8B(\tfrac1{480})\). ∎

**Lemma B.** \(B(r)=\frac2\pi\int_0^ru^2\sqrt{1-u^2/4}\,du\), \(B(2r)\le8B(r)\), \(B(r)\ge\frac{2r^3}{3\pi}\sqrt{1-r^2/4}\) (\(0<r\le1\); \(u=2\sin(\theta/2)\)). ∎

**Lemma C (comb gauge).** \(T=\{(x,0):x_0\le N_0-2\}\cup\{(x,1):x_0=0,x_1\le L_1-2\}\cup\{(x,2):x_0=x_1=0,x_2\le L_2-2\}\cup\{(x,3):x_0=x_1=x_2=0,x_3\le L_3-2\}\), \(|T|=|\Lambda|-1\); \(g_T(U)\): \(g_0=1\), \((U^{g_T})_e=1\) on \(T\). \(U\mapsto((U^{g_T})_e)_{e\notin T}\) pushes \(\mathrm{Haar}^{\otimes4|\Lambda|}\) to \(\mathrm{Haar}^{\otimes(3|\Lambda|+1)}\); \(\prod_pW_\beta\,\mathrm{Pf}(CD_m)\) gauge invariant; \(S_\delta=\{U:\|1-(U^{g_T})_e\|\le\delta\ \forall e\notin T\}\), \(\mathrm{Haar}(S_\delta)=B(\delta)^{3|\Lambda|+1}\). ∎

**Lemma D (small fields).** \(V_e=1\) on \(T\), \(\|1-V_e\|\le\delta\) off \(T\), \(8\delta<1\), \(\varepsilon_H=\|H_V-H_1\|\), \(\varepsilon_D=\|D_0(V)-D_0(1)\|\):
(D1) \(\|1-V_p\|\le4\delta\), \(\theta_{V_p}\le4\delta/\sqrt{1-4\delta^2}\);
(D2) \(\|T^V_\mu-T^1_\mu\|=g(\max_e\|1-V_e\|)\), \(\|K_\mu(V)-K_\mu(1)\|\le g(\delta)\) (Lemma 2.1 of [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md)), \(\varepsilon_H\le4g(\delta)\le8\delta\);
(D3) \(A^2\ge a^2\), \(B^2\ge b^2\): \(\mathrm{sgn}A-\mathrm{sgn}B=\frac1\pi\int(A+it)^{-1}(B-A)(B+it)^{-1}dt\),
\[
|\langle u,(\mathrm{sgn}A-\mathrm{sgn}B)v\rangle|\le\|A-B\|\langle u,|A|^{-1}u\rangle^{1/2}\langle v,|B|^{-1}v\rangle^{1/2}\le\frac{\|A-B\|}{\sqrt{ab}};
\]
with \(H_1^2\ge1\), \(\sigma_{\min}(H_V)\ge1-\varepsilon_H\): \(\varepsilon_D\le\varepsilon_H/(2\sqrt{1-\varepsilon_H})\le4\delta/\sqrt{1-8\delta}\);
(D4) \(\sigma_j(D_0(1))\ge s/2\) (`free_anchor.md` 90–91), Weyl: \(2\varepsilon_D<s\Rightarrow\mathrm{Pf}(CD_0(V))=\prod_{j=1}^{12|\Lambda|}\sigma_j(D_0(V))^{1/2}\ge(1-2\varepsilon_D/s)^{6|\Lambda|}\mathrm{Pf}(CD_0(1))\). ∎

**Lemma E (free field).** \(\mathrm{Pf}(CD_0(1))=\prod_pd(p)^3\ge2^{-9|\Lambda|+6|\Lambda|/N_0}\).
Proof. \(d=\tfrac12(1+b/\omega)\), \(b=-1+2\sum t_\mu\), \(t_\mu=\sin^2(p_\mu/2)\), \(\omega\ge1\): \(b\ge0\Rightarrow d\ge\tfrac12\ge\tfrac{t_4}2\); \(b<0\Rightarrow d\ge\tfrac{1+b}2=\sum t_\mu\ge t_4\);
\[
\prod_{n=0}^{N_0-1}\sin^2\frac{(2n+1)\pi}{2N_0}=2^{2-2N_0},\qquad\prod_pd^3\ge2^{-3|\Lambda|}(2^{2-2N_0})^{3|\Lambda|/N_0}. \ ∎
\]

## T2. Massless vacuum lower bound

**Theorem 2.** \(N_0\in2\mathbb N\), \(L_i\) arbitrary, \(\beta\ge0\), \(0<8\delta<1\), \(\tau_b=\frac{8\delta^2R_{\rm an}}{3(1-4\delta^2)}<1\), \(\tau_f=\frac{8\delta}{s\sqrt{1-8\delta}}<1\); for every \(m\in[0,1]\):
\[
\bar Z_m\ge\bar Z_0\ge B(\delta)^{3|\Lambda|+1}\big[e^{-8\beta\delta^2}(1-\tau_b)(1-\tau_f)\big]^{6|\Lambda|}2^{-9|\Lambda|+6|\Lambda|/N_0}=e^{-w(\delta)|\Lambda|},
\]
\[
w(\delta)=\Big(3+\tfrac1{|\Lambda|}\Big)\log\tfrac1{B(\delta)}+48\beta\delta^2+6\log\tfrac1{1-\tau_b}+6\log\tfrac1{1-\tau_f}+\Big(9-\tfrac6{N_0}\Big)\log2 .
\]
Proof. Integrand \(\ge0\); restrict to \(S_\delta\), pass to \(V=U^{g_T}\) (Lemma C); plaquette factor by Lemma A(b), (D1), A(c); Pfaffian factor by (D3)–(D4); Lemma E; \(\bar Z_m\ge\bar Z_0\) (`spectral_mass.md` 208). ∎

**Corollary 2.1.** \(|\Lambda|\ge16\), \(\delta_1=\min(s/16,10^{-4})\): \(w(\delta_1)\le\tfrac{147}{16}\max(\log10^4,\log8N_0)+48\cdot10^{-8}\beta+16.55\) (\(\tfrac{49}{16}\log\tfrac{3\pi}2=4.74747\), \(6\log\tfrac1{1-\tau_b}\le1.39387\), \(6\log\tfrac1{1-\tau_f}\le4.16129\), \(9\log2=6.23832\); sum \(16.5410\)).
**Corollary 2.2.** \(\delta_2=\min(s/16,10^{-4},(4\sqrt\beta)^{-1})\): \(w(\delta_2)\le\tfrac{147}{16}\max(\log10^4,\log8N_0,\tfrac12\log16\beta)+19.55\).
**Corollary 2.3.** Cap \(c\in(0,1/120]\) (\(240\to2/c\)): \(R_{\rm an}(c)=8(16/c)^2e^{-4/3}\), \(\delta_c=\min(s/16,0.012c)\), \(w(\delta_c)\le\tfrac{147}{16}\max(\log\tfrac1{0.012c},\log8N_0)+48\beta\delta_c^2+16.55\).
**Corollary 2.4.** \(Z_0=e^{6\beta|\Lambda|}w(1)^{6|\Lambda|}\bar Z_0\ge\exp\{-|\Lambda|[w-6\beta+136.44]\}\).

## T3. \(N_0\)-uniformity: what fails

**Theorem 3.** \(\alpha=\pi/(2N_0)\), \((V_\alpha)_{x,0}=e^{i\alpha\sigma_3}\), \((V_\alpha)_{x,k}=1\):
(3.1) \((V_\alpha)_p=1\) for all \(p\); \(\|1-(V_\alpha)_e\|\le2\sin\tfrac\pi{4N_0}\); \(\dim\ker D_0(V_\alpha)\ge8\); \(\mathrm{Pf}(CD_0(V_\alpha))=0\) (gauge \(g_x=e^{i\alpha x_0\sigma_3}\) leaves \(i\sigma_3\) on the last temporal links; \(\mathrm{Ad}(i\sigma_3)=\mathrm{diag}(-1,-1,1)\) cancels the seam sign for \(a=1,2\); \(d(0)=0\));
(3.2) \(V_\alpha^{g_T}\) has \(i\sigma_3\) on \((x,0)\), \(x_0=N_0-1\): \(V_\alpha\notin S_\delta\) for \(\delta<\sqrt2\);
(3.3) step (P), \(s=1\): \(\mathrm{Pf}(CL_0(V_\alpha))>0\), \(\mathrm{Pf}(C'D'_0(V_\alpha))=0\), \(\ker D'_0=Q\ker D_0\);
(3.4) \(\sigma_{\min}(D_0(1))\le\sin\tfrac\pi{2N_0}\); the \(N_0\)-dependence of \(w(\delta_1)\) comes only from \(\tau_f<1\) and \(-\tfrac6{N_0}\log2\);
(3.5) either (M1) \(\mathrm{Pf}(CD_0)\ge e^{-c|\Lambda|}\) on \(S_{\delta_*}\) or (M2) \(\mathbb E_{\nu_{\delta_*}}\log\mathrm{Pf}(CD_0)\ge-c|\Lambda|\) (\(\delta_*,c\) independent of \(N_0,L_i\)) gives an \(N_0\)-uniform \(w\) (Jensen). Whether \(\inf_{S_\delta}\mathrm{Pf}(CD_0)>0\) uniformly in \(N_0\) is not decided here. ∎

Block: \(D'^{-1}_m=1+sQD_m^{-1}Q^\dagger\); at \(U=1\), \(\sigma_{\min}(D'_0)=0.27735\) (\(N_0=6\)), \(0.13309\) (\(N_0=12\)) against fine \(0.25882\), \(0.13053\): one step keeps the small singular values at the fine scale \(\approx\pi/(2N_0)\).

## Transfer table

| donor | route | status |
|---|---|---|
| `Phys` \(\ell^2\) [Lo:31; Coord:13; Basic:20] | coefficient norm; \(\|\cdot\|_h\) in (1.2) | verbatim |
| `Priced.rate`, `produced` [EL:101,104] | T1: \(v'=3\log2+|\Lambda|^{-1}\log\sup\|\hat\rho_0(O)\|\), all \(m\in[0,1]\), all \(U\) | proved |
| `Priced.lower`, compensated [EL:98,83] | T2: \(\bar Z_0\ge e^{-w|\Lambda|}\), \(w\) uniform in \(L_i\), \(\tfrac{147}{16}\log N_0\) for \(N_0>1250\) | proved; not \(N_0\)-uniform |
| `Priced.valid`, `permits` [EL:99–100] | \(Z_m\ge Z_0>0\); \(\mathrm{den}_0\) Borel bounded | proved |
| `Tape.lower` at the coarsest level, one \(\tau\) [Vo:73,90–93]; `level_secured` [Pr:70–81] | only the bare (finest) level, fine sites | not supplied; T3; donor mechanism below |
| `thaw`, `mark_bound`, `shrinks` [Vo:148–154; Br:144–153,99–110] | `Priced` at every level, divisionBill \(\to0\) | not addressed |

## Donor mechanism for `Tape.lower`

[Vo:95–109] `enroll`: `lower` from `nominated` \(=\) `DActual` [Ledger:104–105]. [`YM/CF/Vp929/Fixed/Tower.lean`:32–45] `DActual.earn`: \(\exists E\ge0\), \(\forall i\), \(\forall^{\!f}t\): \(e^{-E\,\mathrm{sites}(\mathrm{cell}(A_i)\,0)}\le\|\mathrm{compensated}\|\). [Tower:81–98] `interval_choice`, inputs: \(p_0\): \(\exists u>0\ \forall X_b,S\) with `RoomAt` at the coarsest cell, \(u\le\|\mathrm{compensated}\,U\,X_b\,S\|\) [Tower:81]; \(f_{ik}=(Z\,i\,(n\,k)).f\) holomorphic on \(B(0,1)\), \(\|f_{ik}\|\le e^{\mathrm{stopEarn}\,v_i}\), \(\exists|y|\le\tfrac18\): \(e^{-av_i}\le\|f_{ik}(y)\|\) (`uniform_slit`) [Tower:90–95], \(v_i=\mathrm{sites}(\mathrm{cell}(A_i)\,0)\). [`YM/CF/Vp929/Analysis/Pivot.lean`:73–110] `paid_points`: \(\int_{(0,1/8]}\mathrm{loss}\le4\big((M-a)v_i/\log\tfrac32+1\big)\) [`Analysis/LogSlit.lean`:99, 141] \(\Rightarrow\) for a.e. \(\tau\in(0,\tfrac18]\), \(\exists C\), \(\exists^{\!f}i\ \forall^{\!f}n\): \(e^{Cv_i}/2\le\|f_{i\varphi(n)}(\tau)\|\). [Tower:62–79] `bought`: coupling \(x+\tau R_x(x)\). [`YM/CF/Vp929/Fixed/AETail.lean`:43–60] `from_service`: a.e. \(x\) in a tail; [`YM/CF/Vp929/RATE.lean`:59–72] `denominator`: one \(x\).
Route: \(\beta\mapsto Z_m(\beta)\) entire (`gauge_weight.md` 22–45; \(\mathrm{Pf}\) \(\beta\)-independent); needed: holomorphy of the coarsest compensated density in a coupling disc with bound \(e^{Mv}\), and \(p_0\) on the route's coarsest controlled class. T2 (fine sites, bare level) does not supply \(p_0\).

## Checks

Scripts `free_fourier.py`, `position_checks.py`, `bump_haar.py`, `fock_checks.py`, `block_check.py` (Claude scratch, not committed; peak 1.86 GB). Fourier \(U=1\): \(\log\mathrm{Pf}(CD_0(1))/|\Lambda|=-0.3404\) (2,2), \(-0.2929\) to \(-0.2930\) ((16,16),(48,48),(128,16)), \(-0.3140\) (1024,4), against \(-(9-6/N_0)\log2\); \(\log\|\Psi\|/|\Lambda|\approx1.9466\le3\log2\). Dense (4,2),(8,2),(6,3) (dims 384, 768, 1944): free values equal Fourier (\(-0.445475,-0.503412,-0.328405\)); \(V_\alpha\): 8 singular values \(<10^{-10}\); comb small fields \(\delta\in\{0.02s,0.05s,0.1s\}\) satisfy (D1)–(D3), \(\Delta\log\mathrm{Pf}/|\Lambda|\in[3\cdot10^{-5},3.4\cdot10^{-3}]\) against bounds \([-4.5,-0.54]\); gauge invariance \(10^{-13}\); \(\mathrm{Pf}(CD_m)\) nondecreasing on 11 points. `bump_haar.py`: \(B(10^{-4})/(2r^3/3\pi)=1.00000000\), \(B(\tfrac1{240})/B(\tfrac1{480})=7.99999\); \(w(1)=3.521859\cdot10^{-10}\); \(R=7.085779\cdot10^5=240^2\cdot12.3017\le R_{\rm an}\); \(w(U)/w(1)\ge1-\theta^2R/6\) on \(\|1-U\|\in[10^{-5},1/480]\); \(w(\delta_1)\) at \(\beta=0\): 94.925, 96.764, 98.809, 106.813, 135.876 for \(N_0=2,16,1024,4096,10^5\) (Corollary 2.1: 101.17, 101.17, 101.17, 107.93, 137.28); at \(\beta=2.36\cdot10^5\) the increase is \(\le0.114\); existing route exponent (`quantitative_normalization.md` 224–262, normalization \(\bar Z_0\)) 148.14, 172.60, 189.24 at \(N_0=2,1024,4096\). `fock_checks.py` (\(n=8\)): Fock identities to \(3.3\cdot10^{-16}\); \(\|\hat\rho(e^{\eta^T\lambda})\|=\phi^n\) (\(n\le4\)). `block_check.py` ((6,3),(12,3); coarse spatial period 1, outside the \(\ge2\) requirement): \(\mu_s(1)=0.413239,0.292736\); \(V_\alpha\): \(\dim\ker D_0=\dim\ker D'_0=8\), \(\mu_s=0.25\). Host: \(\prod_n\sin^2\frac{(2n+1)\pi}{2N_0}=2^{2-2N_0}\) for \(N_0\in\{2,4,6,10,64\}\); constants of Corollary 2.1; \(240\cdot8e^{-2}=1920e^{-2}\). These finite checks do not replace the proofs.
