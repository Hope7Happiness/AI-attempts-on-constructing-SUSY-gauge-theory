# Fine–coarse vacuum overlap: route `altar`, `lush`, `Hops` at every level

Issue #305, route `adjoint_overlap`, C15 row 'one-step interface' (`cost_c`: `altar`, `Hops`, `ship_t`). Human operator: Li Botao. Author: Claude subagent W38 (Anthropic); host re-check of Theorem F by hand (\(X=WP+(1-W)(1-P)\Rightarrow X^*X=PWP+(1-P)(1-W)(1-P)=1-(P-W)^2\), \(X\) normal, so \(\vert\det X\vert^{1/2}=\det(1-(P-W)^2)^{1/4}\)); `fco_check.py` not replayed by the host (974 s, 0.96 GB). Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`, local copy `YM/CF/` (W34 copy): [Culm] `Cour/Culm`, [Tul] `Cour/Tul`, [Thrush] `Cour/Thrush`, [Rite] `Cour/Rite`, [Basin] `Cour/Basin`, [CVista] `Cour/Vista`, [Bill] `Cour/Bill`, [Monet] `Cour/Monet`, [Siren] `Spire/Siren`, [City] `Spire/City`, [Thick] `Spire/Thick`, [Pianos] `Spire/Pianos`, [Plane] `Pec/Plane`, [Denim] `Pec/Denim`, [Fire] `Kennel/Fire`, [Dove] `Kennel/Dove`, [Warp] `Thera/Warp`, [Palm] `Thera/Palm`, [Hang] `Thera/Hang`, [Invoice] `Fock/Invoice`, [Line] `Fock/Line`, [Quant] `Fock/Quant`, [Compressed] `Fock/Compressed`, [Pairs] `Fock/Pairs`, [Call] `Peaks/Call`, [Coeur] `Peaks/Coeur`, [Mantle] `Peaks/Mantle`, [Horse] `Vault/Horse`, [Shawl] `Dial/Shawl`, [Beet] `Dial/Beet`, [Path] `Sedge/Path`, [Flake] `Sedge/Flake`, [Pyle] `Levier/Pyle`, [Tall] `Jet/Tall`, [Coin] `Broc/Coin`, [Chalk] `Scroll/Chalk`, [Sheer] `Scroll/Sheer`, [Bound] `Paige/Bound`, [Acre] `Paige/Acre`.

Route folder R = `claude_donor_transfer/`: [at x] `along_transfer.md` line x; [W36 x] `shop_to_treaty.md` line x; [W35 x] `shop_inputs.md`; [W33 x] `majorana_all_levels.md`; [W32 x] `along_consumers.md`; [aal x] `along_all_levels.md`; [aui x] `along_uniform_inverse.md`; [BASC x] `blocked_art_safe_certified.md`; [pbf x] `pfaffian_block_factorization.md`.

Files: `fine_coarse_overlap/fco_check.py` (Part B loads the builders of `R/majorana_all_levels/w33_check.py` by `ast`, function/class definitions and spin constants only), `run_guard.sh` (copy of `R/along_all_levels/run_guard.sh`), `check_out.json`, `log_fco.txt`, `time_fco.txt`.

## 1. Decoding of `cost_c`

### 1.1 Conclusion and proof steps

[Culm:45]: \(\exists c>0\ \forall P,e\le c\ \forall\alpha,\beta\ \exists r',C,m\ \forall G,I,J,K,M\) (`Lac`, `ClearP`, `K.toll`, `Cry K`):
\[
\big(\forall y\in\mathrm{Rent0}\,G\,e:\ \texttt{Hops}\,G\,j\,o\,K\,M\,y\big)\ \wedge\ \forall\sigma\ \exists Y:\ \texttt{Tally}\,Y\,(\mathrm{shipA}\,G\,P\,M\,K.\mathrm{den}\,J\,I)\,\sigma\,A'\,r'\,C\,n\ \wedge\ \texttt{tyke}\,G\,Y .
\]

| step | file:line | content | side |
|---|---|---|---|
| `Hops` | [Tul:16] | \(\|\mathrm{coatG}\,L\,o\,j\,G\,M\,W.\mathrm{den}\,x\|<1\wedge\|\mathrm{leftN}\,L\,j\,o\,G\,M\,x\,(W.\mathrm{den}\,x.1)\|<1\wedge\mathrm{IsUnit}(\mathrm{cloth}\,j\,M\,G\,(\mathrm{unionP}\,x))\) | fermion; cloth: ticket |
| proof of `Hops` | [Culm:52–55], `desire_c` [Culm:40] | coatG \(=\) `nuke`, leftN \(=\) `nukeR`; \(\|\mathrm{nuke}\|<1\) from `Cour.helix` [Bill:43]; \(\|\mathrm{nukeR}\|\le\frac12\) from `Levier.soarR` [Pyle:17]; IsUnit cloth from `Spack.tape` [Dove:32] | fermion |
| `shipA` | [Rite:31] | \(\mathrm{pigment}\,I\,x.1+\mathrm{lush}\,G\,P\,M\,U\,x-\mathrm{pigment}\,K\,x.2\) | lush: fermion; pigment: gauge |
| `lush` | [Plane:11] | \(-\mathrm{altar}\,G\,P\,x\,M-\mathrm{invoice}(\mathrm{coatG}\,L\,ho\,j\,G\,M\,U\,x)\) | fermion |
| `altar` | [Siren:12] | \(\mathrm{flakeL}\,P\,G\,U\,M+\mathrm{candle}\,m\,B\,(P.\mathrm{cost}\,m\,(\mathrm{upMale}\,L\,o\,M))\,U.2-\mathrm{candle}\,A\,B\,(P.\mathrm{cost}\,A\,M)\,U.1\) | fermion |
| `charter` | [City:23] | \(e^{\mathrm{altar}}=(\mathrm{sect0}\,G\cdot\mathrm{chargeA}\,(\mathrm{Thread}\,j)\,G\,M\,(\mathrm{unionP}\,x))^{-1}\,\mathrm{skyGlow}(\mathrm{seedG}\,G\,P\,x.2\,(\mathrm{upMale}\,L\,o\,M))(\mathrm{ticketT}\,(\mathrm{Thread}\,j)\,\mathrm{true}\,M\,G\,(\mathrm{unionP}\,x))(\mathrm{graft}\,G\,P\,x.1\,M)\) | fermion |
| `skyGlow` | [Path:85] | \(\mathrm{skyGlow}\,q\,W\,p=\langle q,\mathrm{quant}\,W\,p\rangle\) | — |
| `graft`, `seedG` | [City:15–16] | fine vector `carts(changeM P x M)`; coarse vector `hoist (patchQ G) (reefS G true) (changeM P x M)` ([Flake:33], `reefS` [Mantle:32]) | fermion |
| candles | [City:11–12], `graft_v`, `seedG_v` [City:17–18] | \(\|e^{\pm\mathrm{candle}}\|=1\); graft, seedG \(=e^{-\mathrm{candle}}\cdot\) unit `Sea` vectors | phase |
| `sect0`, `chargeA` | [Shawl:68–69], [Beet:51] | \(\mathrm{sect0}=\mathrm{pf}(\mathrm{squareD}\,G\,\mathrm{false}\ldots)(\mathrm{reefS}\,G\,\mathrm{true})\) (reef Pfaffian, `betaH` [Shawl:65]); \(\mathrm{chargeA}=\mathrm{skyGlow}(\mathrm{oceanA})(\mathrm{ticketT})(\mathrm{oceanA})\) | fermion normalization |
| `coatG` | [Denim:27], [Fire:15,19], [Palm:12], [Warp:22], [Dove:44–45] | \(\mathrm{gate}(\mathrm{crux})=\mathrm{desire}(\mathrm{crux})=\mathrm{pine}\cdot(\mathrm{wh}\cdot\mathrm{ticketT})\cdot(1-\mathrm{foal})\,\mathrm{foot}\,C\,\mathrm{foal}\) | fermion |
| `leftN` | [Fire:21] | \(\mathrm{bentT}(\mathrm{pine}\,\mathrm{false})(\mathrm{wh}\,\mathrm{false})(\mathrm{ticketT}\,\mathrm{false})(-\mathrm{crux}^*)\) | fermion |
| `invoice`, `factor` | [Invoice:39–41], [Invoice:66] | \(\mathrm{invoice}\,A=\int_0^1\mathrm{tr}((1+xA)^{-1}A)dx\); \(\|A\|<1\Rightarrow e^{\mathrm{invoice}\,A}=\det(1+A)\) | — |
| `cloth`, `Thread` | [Call:15–17], [Horse:12], `ticketT` [Coeur:10] | \(\mathrm{ticketT}\,u=(\mathrm{cloth})^{-1}\mathrm{lobe}\,u+\mathrm{cloth}(\mathrm{icec}\,x)^*(1-\mathrm{lobe}\,u)\) | ticket |
| `sea` | [Bound:23] | \(\Gamma(\mathrm{lake})\,\mathrm{filled}(\mathrm{foal})=e^{\mathrm{tr}\,\mathrm{cExp}}\,\mathrm{filled}(\mathrm{wh})\) | fermion |
| Screens | [Culm:48–49, 57–62] | \(\mathrm{altar}\): `coffer` [Thick:26]; \(\mathrm{invoice}(\mathrm{coatG})\): `Cour.helix` [Bill:43]; pigments: `mythU` [Culm:31]; Tally \(=\) hp \(+(-\)hr\(-\)hhJ\()-\) hu [Culm:62–63] | fermion / gauge |
| `Tally` | [Basin:23–25] | \(\exists N\): \(\forall i\) `Flash (dressL G e) (LineE n G K e) n i (T i) (N i)`, \(\forall i\) `hitE a N i ≤ C`; \(\Phi v=\sum_iT\,i\,\langle v,h\rangle\) | — |
| `Flash` | [Tall:15–16], `Peak` [Coin:17–23] | pos, travel (Grove), cont, sumline, reads, gauge (\(F(\mathrm{dress}\,g\,x)=F\,x\)), plot (`OrderD`) | — |
| `tyke`, `cityP` | [CVista:28–30, 40] | Tally \(\wedge\ \Phi(\mathrm{male}\,e\,G\,j\,x)=\mathrm{payZ}\,j\,(\Phi\,x)\Rightarrow\) Tally of `patina`; \(\mathrm{payZ}\,a=\mathrm{cSignX}(\mathrm{wageZ}\,a)\) [Pianos:45] | — |
| `ship_t` | [Thrush:17–19], used [Culm:64] | \(\mathrm{shipA}(\mathrm{stanza}\,G\,t\,(\mathrm{xtra}\,b)\,V)=\mathrm{cSignX}(b\oplus\mathrm{detX}\,t.s)(\mathrm{shipA}\,V)\) from `portPartH` (pigments) and `coast` | lush: fermion; pigment: gauge |
| `coast` | [Tul:17–18] | \(\mathrm{lush}(\mathrm{stanza})=\mathrm{cSignX}(b\oplus\mathrm{detX}\,t.s)(\mathrm{lush}\,V)\wedge\mathrm{era}(\mathrm{stanza})=\mathrm{yank}\,b\,t\,(\mathrm{spinU}\,b\,t.s)(\mathrm{era}\,V)\); `cSignX p x = if p then star x else x` [Chalk:16]; `stanza` [Sheer:32] | fermion |

### 1.2 Gauge side (not treated here)

`pigment`/`Pride` Screens: `mythU` [Culm:31] (route analogue `lumpP` [Monet:31]); `Lac`, `ClearP`, `WordK`, `portPartH` [Thrush:19]; `Aim.toll`, `demand` [Culm:51] (source \(A=K.\mathrm{den}\)); chart, large field, `Budget` [W36 §3.3 table]; `Spack` `Tax` packaging of decay [Dove:24–30]; `flakeL` average over `Cue` [Acre:50–51].

### 1.3 Route dictionary

[W32 33]: foal \(\leftrightarrow P_f\), wh \(\leftrightarrow W\), hood \(\leftrightarrow P\), lobe \(u\leftrightarrow\frac12(1\pm\chi)\), halves \(\leftrightarrow X_K\), ticketT \(\leftrightarrow1\) (both \(u\)). Hence Thread \(j\) = cloth \(\leftrightarrow1\), \(\mathrm{chargeA}\leftrightarrow\langle J,J\rangle=1\); graft \(\leftrightarrow J_f:=J(P_f)\); seedG \(\leftrightarrow\Gamma_{Q^*}(J_c)\wedge J(R)\) (Theorem O (O1)); sect0 \(\leftrightarrow\) the Pfaffian \(\mathrm{pf}\,M_r\) inside \(J(R)\) ((F5)); candles \(\leftrightarrow0\) (\(J\) anchored, [W36 (V3), 138]).

## 2. Route setting

(2.1) Level \(b\in\{1\}\cup\{3^k:k\ge1\}\); \(\Lambda,\Lambda',V,V'=\Phi_3'(V),Q=Q''(V),P=Q^*Q,\varepsilon_b,\varepsilon_c=\mathrm{sgn}\,\mathrm{art}_{3b}(V'),\varepsilon_W=Q^*\varepsilon_cQ+\chi(1-P),P_f,W,X_K,\delta_b\) as [aal 11–21]; \(V\in D_b\): \(\eta_b\le\eta_{**}\) (row (J): \(\eta'\le\eta_b\)) [aal Thm 2, 35–45], hence (i)–(iii) of [aal Thm 1, 25–31]; \(B_b\): bound on \(\|X_K^{-1}\|\), \(B_1=7.0810\), \(B_b=23.636\) (\(b\ge3\), float row (J)) [aal 39, 45]; \(R:=\frac12(1+\chi)(1-P)\), \(\Pi_c=\frac12(1+\varepsilon_c)\).

(2.2) \(S=\mathrm{spinJ}\otimes1_3\) site-wise, \(S'\) on \(\mathcal H_{\Lambda'}\): real, \(S^T=S^{-1}=-S\); \(Cv:=S\bar v\):
\[
C^2v=S\overline{S\bar v}=S^2v=-v,\qquad \langle a,Cb\rangle=\textstyle\sum\bar a_iS_{ij}\bar b_j=-\langle b,Ca\rangle,\qquad \langle Ca,Cb\rangle=a^TS^TS\bar b=\langle b,a\rangle ;
\]
\(\tau(X)=SX^TS^{-1}\); \(P\) star projection: \(\tau(P)=P\iff S\bar P=PS\iff CP=PC\).

(2.3) Inputs. [W33 (R2)–(R3), 30–37]: \(\tau(P_f)=P_f\), \(\tau'(\Pi_c)=\Pi_c\), \(\tau(W)=W\). [W33 Lemma 8 (a),(c), 146–148]: \(\bar Q=Q\), \(S'Q=QS\), \(\chi'Q=Q\chi\), \(QQ^*=1\), \(\tau(R)=R\). [aal Thm 1, 25–31; Cor. 3, 47; (2.4), 81]: \(\delta_b<1\), \(X_K=WP_f+(1-W)(1-P_f)=\frac12(1+\varepsilon_W\varepsilon_b)\) normal, \(X_K^{-1}=1+iH\), \(H=H^*\), \(\mathrm{lake}=X_KP_f=WX_K\), \(\mathrm{pine}=P_fX_K^{-1}W=X_K^{-1}W=P_fX_K^{-1}\), \(\mathrm{pine}\,\mathrm{lake}=P_f\), \(\mathrm{lake}\,\mathrm{pine}=W\), \(\|X_K^{-1}\|\le B_b\). [W36 Thm V, 112–153]: \(J(P):=\mathrm{filled}(P,S)=c\,\Omega_P\), \(|c|=1\), \(=\) `anchored P S` [Compressed:75].

(2.4) Fock: \(a^\dagger(v)=\sum_iv_ia_i^\dagger\), \(\Omega_u:=a^\dagger(u_1)\cdots a^\dagger(u_r)|0\rangle\); \(\Gamma(T)=\mathrm{quant}\,T\) [Quant:12–15], \(\Gamma(T)\Omega_u=\Omega_{Tu}\); \(\langle\Omega_w,\Omega_u\rangle=\det[\langle w_i,u_j\rangle]\); \(\Psi_S=\mathrm{pairWave}\,S=e^{\frac12\sum S_{ij}a_i^\dagger a_j^\dagger}|0\rangle\) [Pairs:13–16]; \(\mathrm{filled}(P,C)=\mathrm{lineOp}\,P\,(\mathrm{pairWave}\,C)\) [Compressed:59], \(\mathrm{lineOp}\,P=\mathrm{quant}\,P\cdot\mathrm{selector}(\mathrm{tr}\,P)\) [Line:19]; \(u\) ONB of \(\mathrm{Ran}\,P\): \(\mathrm{lineOp}\,P\,\psi=\langle\Omega_u,\psi\rangle\Omega_u\) [W36 (V2), 123].

## 3. Theorem F (Fock overlaps of anchored vectors)

**Theorem F.** \(S\) as (2.2); \(P,W\) star projections on \(\mathbb C^I\).
(F1) \(u\) ONB of \(\mathrm{Ran}\,P\), \(r=\mathrm{rank}\,P\), \((M_u)_{ab}:=\langle u_a,Cu_b\rangle\): \(\langle\Omega_u,\Psi_S\rangle=\mathrm{pf}\,M_u\), \(\mathrm{filled}(P,S)=\mathrm{pf}(M_u)\,\Omega_u\).
(F2) \(\tau(P)=P\): \(r=2m\); ONB \((u_1..u_m,Cu_1..Cu_m)\) of \(\mathrm{Ran}\,P\) exists; for it \(M_u=\begin{pmatrix}0&-1_m\\1_m&0\end{pmatrix}\), \(J(P)=(-1)^{m(m+1)/2}\Omega_u\).
(F3) \(\tau(P)=P\), \(\tau(W)=W\), \(\mathrm{rank}\,P=\mathrm{rank}\,W\): \(\langle J(W),J(P)\rangle=\det_{\mathrm{Ran}P}(PWP)^{1/2}\ge0\). If \(\|P-W\|<1\), \(X:=WP+(1-W)(1-P)\):
\[
\langle J(W),J(P)\rangle=\det(1-(P-W)^2)^{1/4}=(\det X)^{1/2}>0 .
\]
(F4) \(WTP=WP\): \(\langle J(W),\Gamma(T)J(P)\rangle=\langle J(W),J(P)\rangle\); \(\Gamma(WP)J(P)=\langle J(W),J(P)\rangle J(W)\).
(F5) \(W=W_1+W_2\), \(W_1W_2=0\), \(\tau(W_i)=W_i\); \(u^{(i)}\) ONB of \(\mathrm{Ran}\,W_i\): \(M_{(u^{(1)},u^{(2)})}=M_{u^{(1)}}\oplus M_{u^{(2)}}\), \(J(W)=J(W_1)\wedge J(W_2)\), where \(\big(\sum_t\psi_t|t\rangle\big)\wedge\phi:=\sum_t\psi_t\,a^\dagger(e_{t_1})\cdots a^\dagger(e_{t_k})\phi\).

Proof. (F1)
\[
[a(v),a_i^\dagger a_j^\dagger]=\bar v_ia_j^\dagger-\bar v_ja_i^\dagger\Rightarrow a(v)\Psi_S=\tfrac12\textstyle\sum_{ij}S_{ij}(\bar v_ia_j^\dagger-\bar v_ja_i^\dagger)\Psi_S=a^\dagger(S^T\bar v)\Psi_S=-a^\dagger(Cv)\Psi_S ;
\]
\[
a(u_r)\cdots a(u_2)a^\dagger(y)=\textstyle\sum_{k=2}^r(-1)^k\langle u_k,y\rangle\,a(u_r)\cdots\widehat{a(u_k)}\cdots a(u_2)+(-1)^{r-1}a^\dagger(y)a(u_r)\cdots a(u_2),\quad\langle0|a^\dagger=0 ;
\]
\[
f(u_1..u_r):=\langle0|a(u_r)\cdots a(u_1)\Psi_S\rangle=-\textstyle\sum_{k=2}^r(-1)^k\langle u_k,Cu_1\rangle f(u_2..\hat u_k..u_r)=\sum_{k=2}^r(-1)^k(M_u)_{1k}f(\ldots),\quad f(\emptyset)=1 ,
\]
the first-row expansion of \(\mathrm{pf}\); \(\langle\Omega_u,\Psi_S\rangle=f(u)=\mathrm{pf}\,M_u\); (2.4) \(\Rightarrow\mathrm{filled}(P,S)=\mathrm{pf}(M_u)\Omega_u\).
(F2) \(CP=PC\Rightarrow C\,\mathrm{Ran}P=\mathrm{Ran}P\); \(\langle v,Cv\rangle=0\); \(V\subset\mathrm{Ran}P\) \(C\)-invariant, \(y\in\mathrm{Ran}P\ominus V\): \(\langle Cy,v\rangle=\langle C^{-1}v,y\rangle=0\) \(\Rightarrow\) pairs \((u_k,Cu_k)\) by induction, \(r=2m\).
\[
\langle u_a,Cu_b\rangle=0,\quad \langle u_a,C(Cu_b)\rangle=-\delta_{ab},\quad \langle Cu_a,Cu_b\rangle=\delta_{ab},\quad \langle Cu_a,C(Cu_b)\rangle=-\langle Cu_a,u_b\rangle=0 ;
\]
\(\begin{pmatrix}0&-1\\1&0\end{pmatrix}=D\begin{pmatrix}0&1\\-1&0\end{pmatrix}D^T\), \(D=\mathrm{diag}(-1_m,1_m)\): \(\mathrm{pf}=(-1)^m(-1)^{m(m-1)/2}=(-1)^{m(m+1)/2}\).
(F3) Adapted \(w\) (for \(W\)), \(u\) (for \(P\)); \(c_m:=(-1)^{m(m+1)/2}\in\mathbb R\): \(\langle J(W),J(P)\rangle=c_m^2\det G=\det G\), \(G_{ij}=\langle w_i,u_j\rangle\),
\[
G=\begin{pmatrix}A&B\\-\bar B&\bar A\end{pmatrix},\ A_{ij}=\langle w_i,u_j\rangle,\ B_{ij}=\langle w_i,Cu_j\rangle\quad(\langle Cw_i,u_j\rangle=-\overline{\langle w_i,Cu_j\rangle},\ \langle Cw_i,Cu_j\rangle=\overline{\langle w_i,u_j\rangle}) ;
\]
\(J_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\): \(J_0^{-1}GJ_0=\bar G\); \(Ky:=J_0\bar y\): antiunitary, \(K^2=-1\), \(KG=GK\), \(\langle Ka,Kb\rangle=\langle b,a\rangle\).
\(p(z)=\det(z-G)\): \(\overline{p(\bar z)}=\det(z-J_0^{-1}GJ_0)=p(z)\) \(\Rightarrow\) non-real roots in conjugate pairs of equal multiplicity; \(\lambda\in\mathbb R\): \(E_\lambda=\ker(G-\lambda)^{2m}\) \(K\)-invariant, \(\langle x,Kx\rangle=0\) on \(E_\lambda\), pairing as (F2) \(\Rightarrow\dim E_\lambda\) even \(\Rightarrow\det G\ge0\).
\(|\det G|^2=\det(G^*G)\), \((G^*G)_{ij}=\langle u_i,Wu_j\rangle\Rightarrow\det G=\det_{\mathrm{Ran}P}(PWP)^{1/2}\).
\(D:=P-W\), \(D^2=P+W-PW-WP\), \(PD^2=P-PWP=D^2P\), same for \(W\);
\[
P(1-D^2)P=PWP,\qquad(1-P)(1-D^2)(1-P)=(1-P)(1-W)(1-P) ;
\]
\(E_s:=\ker(D^2-s^2)\), \(0<s^2<1\): \(v\in E_s\cap\mathrm{Ran}P\Rightarrow\|(1-P)Wv\|^2=\langle v,(PWP-(PWP)^2)v\rangle=s^2(1-s^2)\|v\|^2\), \((1-P)Wv\in E_s\cap\mathrm{Ran}(1-P)\); same for \(PW(1-P)\) \(\Rightarrow\dim(E_s\cap\mathrm{Ran}P)=\dim(E_s\cap\mathrm{Ran}(1-P))=:d_s\); \(s^2=1\) absent (\(\|D\|<1\));
\[
\det\nolimits_{\mathrm{Ran}P}(PWP)=\textstyle\prod_s(1-s^2)^{d_s}=\det\nolimits_{\mathrm{Ran}(1-P)}((1-P)(1-W)(1-P))=\det(1-D^2)^{1/2} .
\]
\(X^*X=PWP+(1-P)(1-W)(1-P)=1-D^2\). \(Y:=\varepsilon_W\varepsilon_P\) unitary, \(X=\frac12(1+Y)\), \(\varepsilon_PY\varepsilon_P=Y^*\Rightarrow\varepsilon_P\ker(Y-\lambda)=\ker(Y-\bar\lambda)\); \(-1\notin\mathrm{spec}\,Y\) (\(X^*X\ge1-\|D\|^2>0\)):
\[
\det X=\textstyle\prod_{\mathrm{Im}\lambda>0}\big|\tfrac{1+\lambda}2\big|^{2\dim\ker(Y-\lambda)}>0,\qquad \det X=|\det X|=\det(1-D^2)^{1/2} .
\]
(F4) \(\langle\Omega_w,\Gamma(T)\Omega_u\rangle=\det[\langle w_i,WTPu_j\rangle]=\det[\langle w_i,WPu_j\rangle]=\det G\). \(\Gamma(WP)\Omega_u=\Omega_{Wu}\), \(Wu_j=\sum_iG_{ij}w_i\Rightarrow\Omega_{Wu}=\det G\,\Omega_w\Rightarrow\Gamma(WP)J(P)=c_m\det G\,\Omega_w=\det G\,J(W)\).
(F5) \(\langle u^{(1)}_a,Cu^{(2)}_b\rangle=\langle u^{(1)}_a,W_1CW_2u^{(2)}_b\rangle=\langle u^{(1)}_a,W_1W_2Cu^{(2)}_b\rangle=0\); \(\mathrm{pf}(M_1\oplus M_2)=\mathrm{pf}M_1\,\mathrm{pf}M_2\); (F1). ∎

Donor modulus formula `prismK` [Hang:51]: \(|\mathrm{skyGlow}\,y\,T\,x|^2=\det(AA^*+1-B)\), \(A=BTP\); (F3) adds the phase: \(\arg\langle J(W),J(P)\rangle=0\) for \(\tau\)-invariant \(P,W\). Kramers structure as in [pbf Lemma H, 53].

## 4. Theorem O (route `altar` at every level)

**Theorem O.** \(b\in\{1\}\cup\{3^k:k\ge1\}\), \(V\in D_b\) (2.1); \(J_f:=J(P_f)\), \(J_c:=J'(\Pi_c)=\mathrm{filled}(\Pi_c,S')\), \(J(R)=\mathrm{filled}(R,S)\), \(J_W:=J(W)\); \(\Gamma_{Q^*}\): \(a'^\dagger(v)\mapsto a^\dagger(Q^*v)\) (route `hoist` [Flake:33], patchQ \(\mapsto Q^*\)).
(O1) \(J_W=\Gamma_{Q^*}(J_c)\wedge J(R)\).
(O2) \(\langle\Gamma_{Q^*}(J_c)\wedge J(R),J_f\rangle=(\det X_K)^{1/2}=\det(1-(P_f-W)^2)^{1/4}=\det(1+H^2)^{-1/4}\in[B_b^{-6|\Lambda|},1]\).
(O3) \(\Gamma(\mathrm{lake})J_f=e^{\mathrm{altar}_b}J_W\) (route `sea` [Bound:23], \(\mathrm{tr}\,\mathrm{cExp}\mapsto\mathrm{altar}_b\)); \(WTP_f=WP_f\Rightarrow\langle J_W,\Gamma(T)J_f\rangle=e^{\mathrm{altar}_b}\) (\(T\in\{1,X_K,\mathrm{lake}\}\)).
(O4) \(\mathrm{altar}_b:=\log\langle J_W,J_f\rangle=\frac12\mathrm{Tr}\,\mathrm{Log}\,X_K=\frac14\mathrm{Tr}\log(1-(P_f-W)^2)=-\frac14\mathrm{Tr}\log(1+H^2)\in[-6|\Lambda|\log B_b,0]\), real.
(O5) \(T_t\) unitary (antiunitary) on \(\mathcal H_\Lambda\) with \(P_f(tV)=T_tP_f(V)T_t^{-1}\), \(W(tV)=T_tW(V)T_t^{-1}\): \(\mathrm{altar}_b(tV)=\mathrm{altar}_b(V)\).

Proof. (O1) \(W=Q^*\Pi_cQ+R\) ([aal 16]): \(\frac12(1+Q^*\varepsilon_cQ+\chi(1-P))=\frac12(P+Q^*(2\Pi_c-1)Q)+\frac12(1+\chi)(1-P)\); \(Q^*\Pi_cQ\cdot R=Q^*\Pi_cQ(1-P)\frac12(1+\chi)=0\) (\(QP=Q\), \([\chi,P]=0\)); \(\tau(Q^*\Pi_cQ)=Q^*\tau'(\Pi_c)Q\) [W33 Lemma 8(b), 147], \(\tau(R)=R\). \(Q\) real, \(S'Q=QS\Rightarrow SQ^T=Q^TS'\Rightarrow CQ^*=Q^*C'\); \(w^c\) ONB of \(\mathrm{Ran}\,\Pi_c\Rightarrow Q^*w^c\) ONB of \(\mathrm{Ran}\,Q^*\Pi_cQ\) (\(QQ^*=1\)),
\[
M_{Q^*w^c}=(Q^*w^c)^*S\,\overline{Q^*w^c}=w^{c*}QSQ^T\bar w^c=w^{c*}S'QQ^T\bar w^c=M'_{w^c}\Rightarrow J(Q^*\Pi_cQ)=\mathrm{pf}(M'_{w^c})\,\Omega_{Q^*w^c}=\Gamma_{Q^*}(J_c) ;
\]
(F5). (O2) (O1), (F3) with \(\|P_f-W\|=\delta_b<1\) (rank equal: \(WP_f|_{\mathrm{Ran}P_f}\) injective, \(P_fW|_{\mathrm{Ran}W}\) injective), \(X_K^*X_K=(1+H^2)^{-1}\); lower bound: (L2). (O3) \(\mathrm{lake}=WP_f\) (Cor. 3), \(W\,\mathrm{lake}\,P_f=WP_f\), \(WX_KP_f=WP_f\); (F4). (O4) (L1). (O5) \(\mathrm{altar}_b=\frac14\mathrm{Tr}\,g(P_f-W)\), \(g(t)=\log(1-t^2)\); \(T_tg(D)T_t^{-1}=g(T_tDT_t^{-1})\); antiunitary: \(\mathrm{Tr}(T_tYT_t^{-1})=\overline{\mathrm{Tr}\,Y}\), \(\mathrm{altar}_b\in\mathbb R\). ∎

Donor normalization: \(\mathrm{altar}_b\) real \(\Rightarrow\) `cSignX` acts trivially on it [Chalk:16]; no candle phases, \(\mathrm{sect0}\cdot\mathrm{chargeA}\mapsto1\) (1.3). (Cov) for \(P_f\) (gauge, translations) [W36 153]; for \(W\) (\(Q''(V^h)=\mathrm{Ad}\,h(c_X)\,Q''(V)\,\mathrm{Ad}\,h^{-1}\), translations by \(3\mathbb Z^4\)) not re-checked (O-2).

## 5. Theorem S (sourced overlap, route `lush`, `Hops`)

**Theorem S.** (2.1)–(2.3) at level \(b\); \(A\in\mathrm{Op}(I)\), \(X:=(1-P_f)AP_f\) (\(X^2=0\) [W32 S1, 82–84]); \(\mathrm{coatG}_b:=\mathrm{pine}\,X=P_fX_K^{-1}(1-P_f)AP_f\), \(\mathrm{leftN}_b:=-(1-P_f)X_K^{-1}P_fA^*(1-P_f)\).
(S1) \(\langle J_W,e^{d\Gamma(X)}J_f\rangle=\langle J_W,\Gamma(1+X)J_f\rangle=e^{\mathrm{altar}_b}\det(1+\mathrm{coatG}_b)\).
(S2) \(\langle J(1-W),\Gamma(1-X^*)J(1-P_f)\rangle=e^{\mathrm{altar}_b}\det(1+\mathrm{leftN}_b)\).
(S3) \(\|\mathrm{coatG}_b\|,\|\mathrm{leftN}_b\|\le\|X_K^{-1}\|\,\|A\|\le B_b\|A\|\); \(\|A\|<B_b^{-1}\Rightarrow\) route `Hops` (cloth \(\mapsto1\), IsUnit).
(S4) \(\|\mathrm{coatG}_b\|<1\): \(\mathrm{lush}_b:=-\mathrm{altar}_b-\mathrm{invoice}(\mathrm{coatG}_b)\) satisfies \(e^{-\mathrm{lush}_b}=\langle J_W,e^{d\Gamma(X)}J_f\rangle\).
(S5) Donor match: with \(A=\mathrm{foot}\,C\), ticketT \(\mapsto1\): \(\mathrm{coatG}=\mathrm{pine}\cdot W\cdot(1-P_f)AP_f=\mathrm{coatG}_b\) [Denim:27; Fire:15,19; Palm:12; Warp:22; Dove:44–45]; \(\mathrm{leftN}=\mathrm{pine}_\neg\cdot(1-W)\cdot(-P_fA^*(1-P_f))=\mathrm{leftN}_b\) [Fire:21]; \(\mathrm{pine}\,u=\mathrm{foal}\,u\,(\mathrm{halves}\,u)^{-1}\mathrm{wh}\,u\), \(\mathrm{foal}\,\neg u=1-\mathrm{foal}\,u\), \(\mathrm{wh}\,\neg u=1-\mathrm{wh}\,u\), \(\mathrm{halves}\mapsto X_K\) [at (1.9), 47; 101] \(\Rightarrow\mathrm{pine}_\neg=(1-P_f)X_K^{-1}(1-W)\).

Proof. (S1) \(X^2=0\Rightarrow e^X=1+X\), \(\Gamma(e^X)=e^{d\Gamma(X)}\). Adapted \(w,u\) (F3), \(G\) invertible (\(\det G>0\)); \(G=w^*(WP_f)u\), \((WP_f|_{\mathrm{Ran}P_f})^{-1}=\mathrm{pine}|_{\mathrm{Ran}W}\) (\(\mathrm{pine}\,\mathrm{lake}=P_f\), \(\mathrm{lake}\,\mathrm{pine}=W\)) \(\Rightarrow G^{-1}=u^*\,\mathrm{pine}\,w\);
\[
\langle\Omega_w,\Omega_{(1+X)u}\rangle=\det(G+w^*Xu)=\det G\,\det(1+u^*\,\mathrm{pine}\,W\,X\,u)=\det G\,\det\nolimits_{\mathrm{Ran}P_f}(1+P_f\,\mathrm{pine}\,X\,P_f)=\det G\,\det(1+\mathrm{pine}\,X) ,
\]
last step: \(P_f\,\mathrm{pine}=\mathrm{pine}\), \(XP_f=X\Rightarrow\mathrm{pine}\,X=P_f\,\mathrm{pine}\,X\,P_f\); \(\det G=e^{\mathrm{altar}_b}\) (O2).
(S2) \(\tau(1-P_f)=1-P_f\), \(\tau(1-W)=1-W\), \(\|(1-P_f)-(1-W)\|=\delta_b\); \(X_K\) symmetric under \((P_f,W)\mapsto(1-P_f,1-W)\) \(\Rightarrow\) (F3): \(\langle J(1-W),J(1-P_f)\rangle=e^{\mathrm{altar}_b}\); \(X_K(1-P_f)=(1-W)X_K\Rightarrow\mathrm{pine}_\neg=(1-P_f)X_K^{-1}(1-W)=(1-P_f)X_K^{-1}\); \(-X^*=(1-(1-P_f))(-A^*)(1-P_f)\); (S1) for \((1-P_f,1-W,-A^*)\): \(\det(1+\mathrm{pine}_\neg(-X^*))=\det(1-(1-P_f)X_K^{-1}P_fA^*(1-P_f))\).
(S3) \(\|\mathrm{pine}\|=\|P_fX_K^{-1}\|\le\|X_K^{-1}\|\), \(\|(1-P_f)AP_f\|\le\|A\|\). (S4) [Invoice:66]. (S5) \(\mathrm{crux}=(1-P_f)(\mathrm{foot}\,C)P_f\) [Fire:15], \(\mathrm{capT}\,P\,F=(1-P)FP\) [Dove:44–45], \(\mathrm{bentT}\,K\,B\,W\,C=K(BW)C\) [Warp:22], \(\mathrm{pine}\,W=\mathrm{pine}\), \(\mathrm{pine}_\neg(1-W)=\mathrm{pine}_\neg\). ∎

(S6) Symmetry: \(T_t\) as (O5) with \(A(tV)=T_tA(V)T_t^{-1}\): \(\mathrm{coatG}_b(tV)=T_t\mathrm{coatG}_b(V)T_t^{-1}\Rightarrow\mathrm{invoice}(\mathrm{coatG}_b(tV))=\mathrm{invoice}(\mathrm{coatG}_b(V))\) (unitary), \(=\overline{\mathrm{invoice}(\mathrm{coatG}_b(V))}\) (antiunitary); \(\mathrm{lush}_b(tV)=\mathrm{cSignX}(p_t)(\mathrm{lush}_b(V))\), \(p_t=\) [\(T_t\) antiunitary]. Route `coast` [Tul:17–18] requires \(p_t=b\oplus\mathrm{detX}\,t.s\) for the route implementation of `stanza` (open, §9).

## 6. Theorem D (decay of \(X_K^{-1}\), pine, lake at every level)

\(\varphi(x)=\min(d_c(X(x),Y_0),n)\), \(\rho=e^{\kappa\varphi}\), \(A^\rho=\rho A\rho^{-1}\) [aui (5.1), 148]; \(c=\frac{1+\sqrt3}{2\sqrt2}\), \(d_\Gamma=2^{-1/2}\) [W32 115].
\[
\sigma_1(\kappa)=\frac{2\beta_\kappa}\pi\frac{\arccos(-\beta_\kappa/a)}{\sqrt{a^2-\beta_\kappa^2}},\ \beta_\kappa=4(e^\kappa-1)<a,\ a=0.707109\ [\text{aui (5.2)}; \text{W32 138}];\qquad \sigma_L(\kappa)=\frac{2c\,N_L(\kappa)}{d_\Gamma(d_\Gamma-N_L(\kappa))}\ (L\ge3) ;
\]
\(N_L(\kappa)=\sum_z\|E_L(z)\|(e^{\kappa|z|_1}-1)\) [W32 120]; \(N_3(\kappa)\le\kappa\cdot0.171681/\log1.01\) (\(\kappa\le\log1.01\); convexity, \(N_3(0)=0\), [BASC 148], [W35 R2]); \(N_L(\kappa)\le\sqrt{32}M(\coth^4(\eta-\kappa)-2\coth^4(\eta-\frac\kappa2)+\coth^4\eta)^{1/2}\), \(\eta=0.3\), \(M=2.4\) (\(L=3^k\ge9\)) [W32 129–132];
\[
\Delta_W(\kappa):=\sigma_{3b}(\kappa),\qquad \Delta_X(\kappa):=\tfrac12\big[(1+\sigma_b(\kappa))\Delta_W(\kappa)+\sigma_b(\kappa)\big] .
\]

**Theorem D.** \(V\in D_b\), \(b\ne\infty\) as [aal Thm 2, 35–45]; \(\beta_\kappa<a\), \(N_b(\kappa),N_{3b}(\kappa)<d_\Gamma\), \(B_b\Delta_X(\kappa)<1\), \(A_\kappa=B_b/(1-B_b\Delta_X(\kappa))\):
\[
\|X_K^{-1}(x,y)\|\le A_\kappa e^{-\kappa d_c(X,Y)},\quad \|\mathrm{pine}(x,y)\|\le(1+\tfrac{\sigma_b}2)(1+\tfrac{\Delta_W}2)A_\kappa e^{-\kappa d_c(X,Y)},\quad \|\mathrm{lake}(x,y)\|\le(1+\Delta_X)(1+\tfrac{\sigma_b}2)e^{-\kappa d_c(X,Y)} .
\]

Proof. \(\varphi\) block-constant, \(|\varphi(x)-\varphi(x\pm\hat\mu)|\le1\), \(\varphi_c\) (on \(\Lambda'\)) \(1\)-Lipschitz \(\Rightarrow P^\rho=P\), \(\chi^\rho=\chi\), \((Q^*KQ)^\rho=Q^*\rho_cK\rho_c^{-1}Q\) [aui (5.1)].
\(b\ge3\): \(P_f=(2\pi i)^{-1}\oint_\Gamma(\lambda-\mathrm{art}_b)^{-1}d\lambda\), \(\|\mathrm{art}_b^\rho-\mathrm{art}_b\|\le N_b(\kappa)\), \(\|(\lambda-\mathrm{art}_b^\rho)^{-1}\|\le(d_\Gamma-N_b)^{-1}\) [W32 117–123]:
\[
P_f^\rho-P_f=(2\pi i)^{-1}\textstyle\oint_\Gamma(\lambda-\mathrm{art}_b^\rho)^{-1}(\mathrm{art}_b^\rho-\mathrm{art}_b)(\lambda-\mathrm{art}_b)^{-1}d\lambda\Rightarrow\|\varepsilon_b^\rho-\varepsilon_b\|\le2\cdot\frac{2\pi c}{2\pi}\frac{N_b}{d_\Gamma(d_\Gamma-N_b)}=\sigma_b(\kappa) ;
\]
\(b=1\): \(\|S^\rho-S\|\le\sigma_1(\kappa)\) [aui (5.2), 149].
\(\varepsilon_W^\rho-\varepsilon_W=Q^*(\varepsilon_c^{\rho_c}-\varepsilon_c)Q\); \(\varepsilon_c=\mathrm{sgn}\,\mathrm{art}_{3b}(V')\), \(\|\mathrm{art}_{3b}(V')^2-1\|\le\frac12\) (hypothesis (ii)) \(\Rightarrow\) same contour on \(\Lambda'\): \(\|\varepsilon_W^\rho-\varepsilon_W\|\le\sigma_{3b}(\kappa)\).
\[
X_K^\rho-X_K=\tfrac12\big[(\varepsilon_W^\rho-\varepsilon_W)\varepsilon_b^\rho+\varepsilon_W(\varepsilon_b^\rho-\varepsilon_b)\big]\Rightarrow\|X_K^\rho-X_K\|\le\Delta_X(\kappa) ;
\]
\(X_K^\rho=X_K(1+X_K^{-1}(X_K^\rho-X_K))\Rightarrow\|(X_K^{-1})^\rho\|\le A_\kappa\); \(y\in\Lambda_{Y_0}\): \(X_K^{-1}(x,y)=e^{-\kappa d_c(X,Y_0)}(X_K^{-1})^\rho(x,y)\); \(\mathrm{pine}^\rho=P_f^\rho(X_K^\rho)^{-1}W^\rho\), \(\mathrm{lake}^\rho=X_K^\rho P_f^\rho\), \(\|P_f^\rho\|\le1+\frac{\sigma_b}2\), \(\|W^\rho\|\le1+\frac{\Delta_W}2\), \(\|X_K^\rho\|\le1+\Delta_X\) [aui (5.5)–(5.6)]. ∎

Constants (`fco_check.py` Part C, `mpmath` 60 digits; \(\kappa_b\): \(B_b\Delta_X(\kappa_b)\le\frac12\), rounded down; others rounded up):

| \(b\) | \(B_b\) | \(\kappa_b\) (coarse \(\ell^1\)) | \(\sigma_b\) | \(\Delta_W\) | \(\Delta_X\) | \(A_{\kappa_b}\) | pine | lake |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.0810 | \(1.851\times10^{-3}\) | 0.010552 | 0.12924 | 0.070573 | 14.155 | 15.149 | 1.0763 |
| 3 | 23.636 | \(9.28\times10^{-6}\) | \(6.1878\times10^{-4}\) | 0.041662 | 0.021153 | 47.270 | 48.269 | 1.0215 |
| \(3^k\ge9\) | 23.636 | \(4.698\times10^{-6}\) | 0.020933 | 0.020933 | 0.021153 | 47.268 | 48.262 | 1.0319 |

## 7. Theorem L (log of the overlap: density, decay)

**Theorem L.** (2.1)–(2.3) at level \(b\); \(f:=1-X_K\), \(\mathcal L:=\frac12\mathrm{Log}\,X_K\) (principal).
(L1) \(\mathrm{altar}_b=\mathrm{Tr}\,\mathcal L\), \(\mathcal L=-\frac12\int_0^1f(1-tf)^{-1}dt\), \(\|f\|=\delta_b\), \(\frac12(\mathcal L+\mathcal L^*)=\frac14\log(1-(P_f-W)^2)=-\frac14\log(1+H^2)\).
(L2) \(\mathrm{altar}_b=\sum_{x\in\Lambda}a_x\), \(a_x:=\mathrm{Re}\,\mathrm{tr}_x\mathcal L(x,x)=\frac14\mathrm{tr}_x[\log(1-(P_f-W)^2)](x,x)\); \(-6\log\|X_K^{-1}\|\le a_x\le0\); \(\sum_x\mathrm{Im}\,\mathrm{tr}_x\mathcal L(x,x)=0\).
(L3) \(\rho\) invertible, \(\Delta:=\|X_K^\rho-X_K\|<(1-\delta_b^2)^{1/2}\):
\[
\|\mathcal L^\rho\|\le\ell(\delta_b,\Delta):=\frac12\int_0^1\frac{\delta_b+\Delta}{(1-t(2-t)\delta_b^2)^{1/2}-t\Delta}\,dt,\qquad \ell(\delta,0)=\tfrac12\,\mathrm{artanh}\,\delta ;
\]
\(\ell\) increasing in \(\delta\), \(\Delta\).
(L4) \(\kappa_b\) of §6, \(\delta_{\max}=(1-B_b^{-2})^{1/2}\), \(\ell_b:=\ell(\delta_{\max},\Delta_X(\kappa_b))\):
\[
\|\mathcal L(x,y)\|\le\ell_b\,e^{-\kappa_bd_c(X,Y)},\qquad |\mathrm{tr}_x\mathcal L(x,x)|\le12\,\ell(\delta_{\max},0)=6\,\mathrm{artanh}\,\delta_{\max}\le6\log(2B_b) .
\]

Proof. (L1) \(\mathrm{spec}\,X_K=\{\frac12(1+e^{i\theta})\}\), \(|\theta|<\pi\) (F3), \(\frac12(1+e^{i\theta})=\cos\frac\theta2e^{i\theta/2}\), \(\mathrm{Log}=\log\cos\frac\theta2+\frac{i\theta}2\); pairing \(\theta\leftrightarrow-\theta\) (F3) \(\Rightarrow\mathrm{Tr}\,\mathrm{Log}\,X_K=\log\det X_K\in\mathbb R\); (O2) \(\Rightarrow\mathrm{altar}_b=\frac12\log\det X_K\).
\(z\in\mathrm{spec}\,f=\{\frac12(1-e^{i\theta})\}\): \(|z|^2=\sin^2\frac\theta2\), \(\mathrm{Re}\,z=|z|^2\), \(|1-tz|^2=1-t(2-t)|z|^2\ge1-t(2-t)\delta_b^2>0\); \(\frac d{dt}\mathrm{Log}(1-tz)=-z(1-tz)^{-1}\Rightarrow\mathrm{Log}(1-z)=-\int_0^1z(1-tz)^{-1}dt\); \(f\) normal.
\(X_K^*X_K=1-(P_f-W)^2\) has eigenvalues \(\cos^2\frac\theta2\) \(\Rightarrow\max\sin^2\frac\theta2=\delta_b^2=\|f\|^2\). \(X_K\) normal: \(\mathcal L+\mathcal L^*=\frac12\mathrm{Log}(X_K^*X_K)\); \(X_K^*X_K=((1-iH)(1+iH))^{-1}=(1+H^2)^{-1}\).
(L2) \(\mathrm{Tr}=\sum_x\mathrm{tr}_x(\cdot)(x,x)\); \(\frac12(\mathcal L+\mathcal L^*)\) Hermitian, spectrum in \([\frac14\log(1-\delta_b^2),0]\), \(1-\delta_b^2=\sigma_{\min}(X_K)^2=\|X_K^{-1}\|^{-2}\); diagonal entries in the same interval, 12 per site:
\[
a_x\ge12\cdot\tfrac14\log(1-\delta_b^2)=-6\log\|X_K^{-1}\|\ge-6\log B_b .
\]
(L3) \(\mathcal L^\rho=-\frac12\int_0^1f^\rho(1-tf^\rho)^{-1}dt\), \(\|f^\rho\|\le\delta_b+\Delta\), \(m_t:=(1-t(2-t)\delta_b^2)^{1/2}\), \(\|(1-tf)^{-1}\|\le m_t^{-1}\) (\(f\) normal), \(1-tf^\rho=(1-tf)(1-t(1-tf)^{-1}(f^\rho-f))\), \(\|f^\rho-f\|=\Delta\); \(m_t-t\Delta\) decreasing, \(m_1-\Delta>0\) \(\Rightarrow\|(1-tf^\rho)^{-1}\|\le(m_t-t\Delta)^{-1}\). \(\Delta=0\): \(m_t^2=1-\delta^2+\delta^2(1-t)^2\), \(\int_0^1\frac{\delta\,ds}{\sqrt{1-\delta^2+\delta^2s^2}}=\mathrm{asinh}\frac\delta{\sqrt{1-\delta^2}}=\mathrm{artanh}\,\delta\).
(L4) \(\Delta_X(\kappa_b)\le\frac1{2B_b}<B_b^{-1}\le(1-\delta_b^2)^{1/2}\); (L3) with \(\delta_b\le\delta_{\max}\), monotonicity; entries as in Theorem D. \(|\mathrm{tr}_x\mathcal L(x,x)|\le12\|\mathcal L\|\); \(\mathrm{artanh}\,\delta_{\max}=\log(B_b(1+\delta_{\max}))\). ∎

| \(b\) | \(\delta_{\max}\) | \(\ell_b\) (decay prefactor) | \(\ell(\delta_{\max},0)\ge\|\mathcal L\|\) | \(12\ell(\delta_{\max},0)\) | \(6\log B_b\ge-a_x\) | \(B_b^{-1}\) (`Hops`: \(\|A\|<\)) |
|---|---|---|---|---|---|---|
| 1 | 0.98998 | 1.9004 | 1.3228 | 15.874 | 11.745 | 0.14122 |
| 3 | 0.99911 | 2.5241 | 1.9278 | 23.133 | 18.977 | 0.042308 |
| \(3^k\ge9\) | 0.99911 | 2.5241 | 1.9278 | 23.133 | 18.977 | 0.042308 |

## 8. Theorem P (Tally form, conditional)

Hypotheses at level \(b\) (Definition E, \(N_\rho\) [W35 (3.2)–(3.3), 93–101]):
(H1) \(f=1-X_K\) extends holomorphically to \(N_\rho\) with \(\|f\|_{a,\rho}\le\kappa_f\) (\(\kappa_f\ge1\)), pieces covariant: \(f_S(x^g)=\mathcal G\,f_S(x)\,\mathcal G^{-1}\), \(\mathcal G=\oplus_y g_y\);
(H2) \(\sup_{N_\rho}\|f(x)\|\le r<1\);
(H3) \(\|A\|_{a_A,\rho}\le K_A\), \(a_A\ge d\), covariant; \(\sup_{N_\rho}\|\mathrm{coatG}_b(x)\|\le r_c<1\).

**Theorem P.** (H1)–(H3); \((w,L,d)\), \(\Sigma\) of [W35 Lemma B, 148–157] for \(f\); \(K_{P,b}\) of [W35 R3, 159–164]; \(\Sigma_c\) of Lemma B for \(\mathrm{coatG}_b\) with \(\|\mathrm{coatG}_b\|_{d,\rho}\le K_{P,b}^3K_A\Sigma\):
(P1) \(\|X_K^{-1}\|_{d,\rho}\le\Sigma\) (\(X_K^{-1}=\sum_{n\ge0}f^n\)).
(P2) \(\mathrm{altar}_b(x)=-\frac12\sum_{n\ge1}n^{-1}\mathrm{Tr}\,f(x)^n\) on \(N_\rho\); pieces \(T_S:=-\frac12\sum_nn^{-1}\mathrm{Tr}\,(f^n)_S\circ\mathrm{profile}\): Screen at rate \(\frac d2\), constant \(6\,C'_N\,e^{-d/2}h(\frac d2)\,\Sigma\).
(P3) \(\mathrm{invoice}(\mathrm{coatG}_b)=\sum_{n\ge1}(-1)^{n+1}n^{-1}\mathrm{Tr}\,\mathrm{coatG}_b^n\): Screen at rate \(\frac{d'}2\), constant \(12\,C'_N\,e^{-d'/2}h(\frac{d'}2)\,\Sigma_c\).
(P4) \(\mathrm{lush}_b=-\mathrm{altar}_b-\mathrm{invoice}(\mathrm{coatG}_b)\): Screen at rate \(\min(d,d')/2\), constants added (`plus`, `minus` as [Culm:62]).

Proof. (P1) Lemma B, (A4). (P2) \(x=\mathrm{profile}_V\): \(\|f\|=\delta_b<1\), \(\frac12\mathrm{Log}(1-f)=-\frac12\sum f^n/n\) = (L1); both sides holomorphic on \(N_\rho\) (H2). Trace version of [W35 Lemma C, 171–183]: \(\mathrm{Tr}\,F_S\) depends on links in \(S\) (E1, `reads`); \(|\mathrm{Tr}\,F_S|\le\sum_{\mathrm{home}\,i\in S}C_S(i,i)\) (E2, `sumline`, Grove `travel`); \(\mathrm{Tr}(\mathcal GF_S\mathcal G^{-1})=\mathrm{Tr}\,F_S\) (`gauge`); jets: Cauchy on \(B(\mathrm{profile}_V,\rho)\subset N_\rho\), \(C'_N\) [W35 Lemma C];
\[
\sum_{S\ni z}e^{\frac d2|S|}\sum_{\mathrm{home}\,i\in S}C'_NC_S(i,i)\le C'_N\sum_ie^{-\frac d2(d_\infty(z,\mathrm{home}\,i)+1)}\sum_Se^{d|S|}C_S(i,i)\le12\,C'_Ne^{-d/2}h(\tfrac d2)\,\|F\|_{d,\rho} ,
\]
\(F=-\frac12\sum_nf^n/n\), \(\|F\|_{d,\rho}\le\frac12\Sigma\). (P3) \(\|\mathrm{coatG}_b\|_{d,\rho}\le\|P_f\|\|X_K^{-1}\|\|1-P_f\|\|A\|\|P_f\|\) (A3), Lemma B with \(r_c\), same trace bound. (P4) Screens add. ∎

Status: (H1), (H2), (H3) not established at any level (§9 (O-1)); constants of Theorem P not evaluated.

## 9. What is proved, what is open

Proved at every \(b\in\{1\}\cup\{3^k\}\), \(V\in D_b\) (inputs (2.3); \(B_b\) float [aal 44, 386]): Theorem F (no hypothesis beyond (2.2)); Theorem O; Theorem S; Theorem D (\(b\ne\infty\) as [aal Thm 2]); Theorem L. Constants: §6, §7 tables.

Open:
- (O-1) (H1)–(H3) of Theorem P: polymer expansion of \(\varepsilon_W(x)\) on \(N_\rho\) (\(Q''(x)\) with \(A_X(x)^{-1/2}\) holomorphic; \(\mathrm{art}_{3b}(V'(x))\) on \(N_{\rho'}\), \(\rho'=(1+\rho)^3-1\) [BASC 136]; coarse R1–R3 [W35 159–164] at level \(3b\); lift by \(Q^*(\cdot)Q\), fine support \(\le81|S'|\)); \(\rho\) with \(\sup_{N_\rho}\|f(x)-f(\mathrm{profile}_V)\|<1-\delta_b\) (\(1-\delta_{\max}=1.0022\times10^{-2}\) at \(b=1\), \(8.953\times10^{-4}\) at \(b\ge3\)); constants of Theorem P.
- (O-2) Route `coast`/`ship_t`: (S6) gives \(\mathrm{lush}_b(tV)=\mathrm{cSignX}(p_t)\mathrm{lush}_b(V)\); identification of \(p_t\) with \(b\oplus\mathrm{detX}\,t.s\) for the route `stanza` (`xtra`, `spinU`, `yank`, the `era` clause of [Tul:18]) not decoded; (Cov) for the point group not re-checked [W36 3].
- (O-3) Gauge side §1.2.
- (O-4) Status float: \(B_b\) [aal (O1), 386]; \(\kappa_b,\ell_b\) inherit; \(b=\infty\) not covered by Theorem D (the \(N_L\) bound of [W32 129–132] is stated for \(L=3^k\ge9\)).
- (O-5) Donor `Spack` `Tax` fields [Dove:25–30] (decay packaging of ticketT, foal, wh, pine): route decay is Theorem D, S4; the `Tax` form is not decoded.

C14-type input: none. \(A\) is a request input (`Aim`, `demand` [Culm:51]; [W36 237]); if \(A\) carries the physical source sector, its bound is C14-type.

## 10. Checks (`fco_check.py`, float64; Part C `mpmath`)

Run: `./run_guard.sh fco python3 -I fine_coarse_overlap/fco_check.py <R> check_out.json` (`/usr/bin/time -l` inside; kill at 1900 MB); exit 0; 974 s; peak RSS 1 005 928 448 B; guard not triggered; nonfinite entries 0. Output `check_out.json`, `log_fco.txt`, `time_fco.txt`.

Part A (Fock space, \(n\in\{8,12\}\), \(m\in\{1,\dots,4\}\), 2 trials; toy hoist \(n=12\), 3 trials):
- Pfaffian (4×4 formula, \(\mathrm{pf}^2=\det\)): \(5.4\times10^{-15}\). F1: \(1.2\times10^{-15}\). V (\(\tau P=P\)): \(||\mathrm{pf}\,M_u|-1|\le6.7\times10^{-16}\). F2: \(6.7\times10^{-16}\).
- F3: \(|\mathrm{Im}|\le4.2\times10^{-17}\), \(\min\mathrm{Re}=0.0218\); three determinant forms \(\le4.6\times10^{-16}\); \(\det G\ge0\): \(5.9\times10^{-17}\).
- F6: phase \(4.5\times10^{-16}\); normality \(6.5\times10^{-16}\); \(H=H^*\) \(9.7\times10^{-15}\). F4, F4b, lake/pine: \(\le3.8\times10^{-14}\).
- S1, S2, S4: \(\le5.2\times10^{-16}\); S3 \(-0.469\ (\le0)\); prismK (relative) \(1.5\times10^{-14}\).
- L1: \(\le1.2\times10^{-14}\), \(\min(a_c+2\log\|X^{-1}\|)=0.446\); L3 \(-0.037\ (\le0)\).
- Controls (non-\(\tau\)): C1 \(\min||\mathrm{pf}|-1|=0.236\); C2 \(\max|\arg\langle J_W,J_P\rangle|=2.54\); C3 (\(WTP\ne WP\)) \(\min=1.46\); C4 \(\min=3.2\times10^{-3}\).
- Toy hoist: \(\|SQ^T-Q^TS'\|=\|\chi'Q-Q\chi\|=\|\tau(R)-R\|=0\); \(\|QR\|\), \(\|\mathrm{filled}(W,S)-\mathrm{hoist}\|\), overlap: \(\le3.7\times10^{-16}\).

Part B (\(\Lambda=(3,3,3,6)\to(1,1,1,2)\), \(b\in\{1,3,9,\infty\}\); near1 \(\eta=0.0180\); haar \(\eta=1.99\), control outside \(D_b\)); all ranks 972, rank \(R=960\):

| field, \(b\) | \(\delta_b\) | \(\mathrm{altar}_b\) | \(\|X_K^{-1}\|\) |
|---|---|---|---|
| near1, 1 | 0.7685 | −39.826 | 1.5629 |
| near1, 3 | 0.8687 | −69.188 | 2.0190 |
| near1, 9 | 0.9036 | −94.883 | 2.3341 |
| near1, ∞ | 0.9180 | −111.418 | 2.5219 |
| haar, 1 | 0.5590 | −29.557 | 1.2060 |
| haar, 3 | 0.7084 | −55.878 | 1.4168 |
| haar, 9 | 0.7686 | −75.222 | 1.5632 |
| haar, ∞ | 0.8066 | −89.202 | 1.6916 |

Maxima over the 8 cases: \(|\mathrm{phase}\det X_K-1|\) \(3.8\times10^{-15}\); \(|\log\det X_K-2\,\mathrm{altar}|\) \(5.4\times10^{-13}\); normality \(7.6\times10^{-15}\); \(|\|X_K^{-1}\|-(1-\delta^2)^{-1/2}|\) \(1.6\times10^{-14}\); \(\|H-H^*\|/\|H\|\) \(2.1\times10^{-14}\); lake/pine \(1.3\times10^{-14}\); \(|\sum_xa_x-\mathrm{altar}|\) \(2.8\times10^{-14}\); \(|\mathrm{Tr}\,\mathcal L-\mathrm{altar}|\) \(6.0\times10^{-14}\); \(|\mathrm{Re\,tr}_x\mathcal L(x,x)-a_x|\) \(2.6\times10^{-15}\); S1 \(9.3\times10^{-13}\); S2 \(4.5\times10^{-13}\); V \(2.6\times10^{-13}\); O phase \(4.1\times10^{-14}\); O \(|\log|\langle J_W,J_f\rangle|-\mathrm{altar}|\) \(6.3\times10^{-13}\); hoist off-diagonal \(1.4\times10^{-15}\), pf factorization \(6.7\times10^{-15}\), relative overlap \(4.4\times10^{-13}\); \(\|SQ^T-Q^TS'\|=\|\tau(R)-R\|=0\), \(\|QR\|\le1.8\times10^{-15}\).
Inequalities: \(\min(a_x+6\log\|X_K^{-1}\|)=0.925\ (\ge0)\); \(\max(\|\mathcal L\|-\ell(\delta,0))=-4.7\times10^{-3}\ (\le0)\); L3 \(\max\mathrm{diff}=-0.014\ (\le0)\) over the 19 admissible \((\kappa,\Delta)\) with \(\kappa\in\{0.05,0.2,1.0\}\) (\(\kappa=1.0\) not admissible for near1 all \(b\), haar \(b=\infty\)).

Part C (`mpmath`): constants of §6, §7 tables; \(B_b\Delta_X\le\frac12\) asserted (0.49973, 0.49997, 0.49995); \(N_{cs}(3\times10^{-4})=0.343838\) [W32].
