# `shop` inputs (I1), (I2) at every level: donor decoding and route theorems

Issue #305, route `adjoint_overlap`, C15 rows 'one-step interface' and 'activity norms' (the two `shop` inputs). Human operator: Li Botao. Author: Claude subagent W35 (Anthropic); host re-check of R2 (\(\|A^2-A_0^2\|\le2\sqrt{3/2}\Delta+\Delta^2\Rightarrow1-r\ge(2-(\sqrt{3/2}+\Delta)^2)/256\)), Lemma B (row count \(12|B|\), tail weight \(e^{-(a-d)|S|}\), range \(w(L-1)\)), R3–R4, \(S\bar P_f=P_fS\) of Theorem I2 from \(\tau(P_f)=P_f\) and \(P_f^*=P_f\) (by hand); the hypothesis on \(A\) in Theorem I1 plays the role of the donor hypothesis `H : Lively K` of `claimE` [Surf:33]; replay of `w35_constants.py` from [shop_inputs/](shop_inputs/) (equal up to `elapsed_s`). Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags

Donor local copy `YM/CF/` (as used by W34): [Surf] `Proa/Surf`, [Uta] `Proa/Uta`, [Pylon] `Proa/Pylon`, [Lola] `Acorn/Lola`, [Maze] `Acorn/Maze`, [Reno] `Acorn/Reno`, [Duo] `Acorn/Duo`, [Fresh] `Acorn/Fresh`, [Grill] `Acorn/Grill`, [Brittle] `Acorn/Brittle`, [Laurel] `Acorn/Laurel`, [Shod] `Acorn/Shod`, [Clover] `Acorn/Clover`, [Sale] `Support/Sale`, [Hit] `Support/Hit`, [Toll] `Support/Toll`, [Grove] `Support/Grove`, [Tall] `Jet/Tall`, [Stokes] `Jet/Stokes`, [Vista] `Jet/Vista`, [Quasar] `Jet/Quasar`, [Thick] `Spire/Thick`, [Folly] `Spire/Folly`, [City] `Spire/City`, [Neon] `Spire/Neon`, [Grasp] `Paige/Grasp`, [Guide] `Peaks/Guide`, [Coeur] `Peaks/Coeur`, [Fly] `Peaks/Fly`, [Camp] `Drapes/Camp`, [Open] `Drapes/Open`, [Epoch] `Drapes/Epoch`, [Lens] `Tulip/Lens`, [Tag] `Tulip/Tag`, [Sill] `Tulip/Sill`, [Metro] `Tulip/Metro`, [Guard] `Tulip/Guard`, [Cloud] `Tulip/Cloud`, [Series] `Operator/Series`, [SignScalar] `Operator/SignScalar`, [Basic] `Operator/Basic`, [Switchboard] `Fock/Switchboard`, [Affine] `Fock/Affine`, [Compressed] `Fock/Compressed`, [Dyad] `Fock/Dyad`, [Line] `Fock/Line`, [Pairs] `Fock/Pairs`, [Dove] `Kennel/Dove`, [Engels] `Acorn/Engels`, [Fro] `Proa/Fro`, [Tenant] `Lattice/Tenant`, [Ties] `Mesa/Ties`, [Awash] `Drapes/Awash`; [Path] `ext/YM/Lattice/Path`.
Route `claude_donor_transfer/`: [W32] `along_consumers.md`, [W34] `along_to_step_chain.md`, [W33] `majorana_all_levels.md` (+ `majorana_all_levels/w33_check.py`), [aal] `along_all_levels.md`, [AGSL] `adjoint_gap_slack_locality.md`, [BAS] `blocked_art_safe.md`, [BASC] `blocked_art_safe_certified.md`, [bus] `blocked_art_uniform_safe.md`, [maj] `majorana_fock_and_projector.md`.
Scripts and outputs: this folder (§8).

## 1. Decoding of (I1)

(I1) [W32 111] = the `Plum` conjunct of `claimE` [Surf:33]; consumed by `climb` (hypothesis `H`) [Surf:16, 68]:
\[
\texttt{Plum}\big(\mathrm{newX}(\mathrm{soar}\,m\,B\,e)(\mathrm{aether}\,N\,Z\,e\,m\,B)\,N\big)\ (\mathrm{tempo}\,G\,1).\mathrm{home}\ \big(x\mapsto\mathrm{cue\,false\,true}(X\,x)\big)\ a\ y,\qquad X\,x=\mathrm{prime}\,j\,K\,M\,i\,G\,(\mathrm{unionP}(x,x)),
\]
\(\exists c,a,y>0,\ \exists d\ \forall e\in(0,c]\ \forall m,B\ (d\le\mathrm{CSide}\,m\,B)\) [Surf:33].

| object | definition | file:line |
|---|---|---|
| `Plum X O L a K` | \(\exists F:\mathrm{Seal}\to D\to\mathrm{Op}(I\,n),\ C:\mathrm{Seal}\to\mathrm{Toll}\): \(\forall S,i,j\) `Pro X S (F S · i j) (C S i j)` ∧ \((C\,S\,i\,j\ne0\Rightarrow O\,i.2\in S\wedge O\,j.2\in S)\); `Ledger a C K`; \(\forall z\) `hitE a (ledgerV ∘ C) z ≤ K`; \(L\,x=\sum_SF\,S\,x\) | [Lola:39–40] |
| `Pro X S F c` | \(0\le c\); \(c\ne0\Rightarrow\) `Grove X.frame S`; \(F\) continuous; \(\|F x\|\le c\); `X.moves S x y` \(\Rightarrow F x=F y\); `OrderD X.draw X.k F c` | [Maze:20–26] |
| `Master`, `newX` | (frame, moves, grow, draw, k); `newX L Q k = ⟨L.frame, L.rel, L.expands, Q, k⟩` | [Maze:13–18]; [Reno:10] |
| `CapX`, `soar` | \(\{x:\mathrm{Skin}\,m\,B\mid\mathrm{Guard}\,x\,e\}\); frame `terr`, `rel S x y := Agrees S x.val y.val`, dress = gauge | [Thick:10–15] |
| `Agrees X U V` | \(U=V\) on links with both endpoints in \(X\) | [Path:190] |
| `terr`, span | `separation` = sup over coordinates of torus distance (\(d_\infty\)) | [Tenant:15]; [Ties:53] |
| `Grove B S` | singletons; `insert x S` with \(y\in S\), span \(x\,y\le1\) | [Grove:17–19] |
| `aether n K e m B` | test \(p\): \(\forall x\in V\) `TransK n (fun y => (p y).val) x K` | [Thick:16] |
| `TransK n U x K` | \(\forall\) link \(i\): `Allows n (t ↦ SU.fund (U t i)) x K`; matrix norm `Matrix.Norms.L2Operator` | [Quasar:6–7, 10] |
| `OrderD Q n F w` | \(\forall E\) fin.-dim., \(V\) open, \(p\) with `Q.test`: \(\forall x\in V\) `Allows n (F ∘ p) x w` | [Tall:13] |
| `Allows n f x C` | `ContDiffAt ℝ n f x` ∧ \(\|D^kf(x)\|\le C\ (k\le n)\) | [Stokes:18–20] |
| `rent`, `saleM`, `Ledger` | \(e^{a|S|}\); \(\sum_S\mathrm{rent}\,a\,S\,w\,S\,i\,j\); \(0\le K\), rows, cols \(\le K\) | [Sale:15, 26–30] |
| `hit0`, `hitE`, `ledgerV` | \(\{S\ni z\}\); \(\sum_{S\ni z}e^{a|S|}W\,S\); \(\sum_{i,j}w\,i\,j\) | [Hit:14–16] |
| `cue u v A` | block \((u,v)\) of \(\mathrm{Op}(\mathrm{Bool}\times n)\) | [Reno:31] |
| `home` | `node ((switchG G i).1.1)` | [Guide:57–60] |
| `prime`, `capT` | `capT (foal j true (S i) G x) (foot G (K i _ x.1))`; \(\mathrm{capT}\,P\,F=(1-P)FP\) | [Pylon:22]; [Dove:44–45] |
| `foal`, `skewE`, `funde` | `foot g (skewE j M u _ x.1)`; \(u\mapsto\) `funde` / `1-funde`; `funde` = `projector (dome)` (\(M=1\)), `projector (art)` | [Coeur:11]; [Metro:8–9] |
| `art`, `reserveP` | `reserveP + pale reserveP − 1` | [Guard:35–36] |
| `slack`, `polarity`, `projector` | \(1-A^2/256\); \((A/16)\sum_kc_k\,\mathrm{slack}(A)^k\); \(\frac12(1+\mathrm{polarity})\); \(0\le c_k\le1\) | [Series:18–26]; [SignScalar:27] |

Donor proof of (I1):

| step | content | file:line |
|---|---|---|
| `claimE` | `prism_s` (Save `prime`) → `victoria` (Plum); `massive … true` + `tag_g` → \(X^2=0\) | [Surf:34–40] |
| `prism_s` | \(Z=((1-X)\cdot\mathrm{flowers}\,K\,H)\cdot X\), \(X\) = transport of `cup` (Save `foal`) | [Pylon:32–35] |
| `cup` | Save `foal` ⇐ `flowers _ (skew_s j hg u)` | [Coeur:16–19] |
| `flowers`, `floret` | `Lively f` ⇒ `Crown (badge (legal G e)) (temper G e) …` of `foot G ∘ f` | [Fly:16–41] |
| `skew_s`, `funde_s` | `Lively funde` ⇐ `dome_cap`, `painter` | [Metro:10–14] |
| `royal` | `Lively f`, \(\|\mathrm{slack}\,f(x)\|\le r<1\) on `Openc` ⇒ `Lively (projector ∘ f)` (`rotor`, `Crown.tsK`, \(|c_k|\le1\)) | [Cloud:51–65] |
| `rotor` | geometric shelf \(M b^n\) of \(f^n\): `grouping`, `Crown.natural`, `drift_name`, `craft` | [Sill:72–82] |
| `Crown.natural` | \(A^n=T^n+(A^n-T^n)\), \(T=\) `lop` (\(|S|<v\)); `delta` (far), `choir` (near, Capacity \(C\), \(V=C(nv+v+1)^4\), `blockCost`) | [Epoch:80–148] |
| `victoria` | `Crown (badge _) (temper G d) …` ⇒ Plum at rate \(b/2\), constant \(C'\max(c,\mathrm{quartzK}\,b\,c)\), \(C'=\max(1,\mathrm{composeCost}\,N\,M\,a)\), \(M=(1+2^N/d)^N\) | [Uta:21–51] |
| `allows_looks` | holomorphic, \(|f|\le K\) on ball\((x,r)\) ⇒ `Allows k` with \(K(1+2^k/r)^k\) | [Vista:67–75] |
| `profile_X` | `TransK N` ⇒ `Allows N (profile ∘ f)` | [Uta:13–20] |
| `Allows.comp`, `.bilinear` | \(\mathrm{composeCost}\,n\,K\,C=n!\,K(1+C)^n\); \(2^nMCK\) | [Stokes:104–105, 127–128] |
| `Crown`, `Suite`, `Ticket`, `Expo` | gauge covariant (`Inter`), \(|\cdot|\le w\), variation \(\le w\,\mathrm{eval}\), `License` | [Camp:12–17, 37–39]; [Sale:22–24]; [Toll:51, 56–61] |
| `Solo`, `Lively`, `Openc` | Crown on \(\{x:\exists U,\ \mathrm{Guard}\,U\,\delta,\ \|x-\mathrm{profile}\,U\|<\delta\}\) | [Tag:29]; [Sill:10–12]; [Lens:34] |
| `badge`, `Looks` | holomorphy along holomorphic curves | [Open:13–20] |
| `funde_q` | star projection at real `Guard` fields | [Metro:15–20] |

Hypotheses on `foal`/`funde` used: (h1) `Lively funde` = holomorphic polymer expansion on `Openc` (sup, Lipschitz, gauge covariance); (h2) \(\|\mathrm{slack}\,\mathrm{art}\|\le r<1\) on `Openc`; (h3) star projection at real fields; coefficient \(K\): `Lively`, \(K(1)=0\) (hypothesis of `claimE`). Pointwise decay/locality of `funde` is not used. In `Plum`: (h1) without gauge covariance and Lipschitz part suffices (`reads` from piece support, Lemma C).

## 2. Decoding of (I2)

(I2) [W32 111] = output of `endeavor` [Folly:14] used at [Surf:57]: \(\exists l,v>0\ \forall S\) Grove, \(z\ge1\ \exists A\): `Carries (landX n c S e) home S l z A (exp (v |S| z²))` ∧ \(\mathrm{acts}(A x)(\mathrm{graft}(x\,\mathrm{false}))=\mathrm{graft}(x\,\mathrm{true})\).

| object / step | content | file:line |
|---|---|---|
| `Carries` | words in `pen` on Capot \((S,w,F,c)\), `ryde` (Pro, \(R\subseteq S\), even length, sites in \(S\)), \(\sum\mathrm{bill}\le L\), `bill = cost a R S·h^len·c` | [Maze:50–58] |
| `landX`, `Castle` | `newX (farmX S e) (dealX n K S e) n`; pairs \(x:\mathrm{Bool}\to\mathrm{Skin}\), Guard, `Agrees Sᶜ` | [Clover:42]; [Shod:10–11] |
| `graft` | `cartsL (switchG G).symm (changeM P x M)` \(=e^{-\mathrm{candle}}\cdot\) `adjust` | [City:15–17] |
| `endeavor` | `compareX` (transport of `neat`) × `cycle` (Wallet of `candle`) | [Folly:15–47] |
| `compareX` | `boil_x`, `burst`, `played`, `gather_v`, `up_arm`, `budget_delta`, `save_x` | [Laurel:26–40] |
| `burst` | `Funds` from `exc_shop`, `savings`, `vw`, `lx`, `Repair.ahead` | [Brittle:14–38] |
| `Funds X O P C A θ a K L M` | scope `Plum (quantX P C) a K`; extra `Plum (stackX 0 0 C) a L`; bonus `Wallet X a M θ`; parcel: star projection, \(C^T=-C\), `IsUnit (stage P C)`; score `filled P C = exp θ • A` | [Fresh:17–22] |
| `budget_delta` | `Funds` ⇒ `Carries Z O S a h A (treasure a h K L M |S| Z.k)` ∧ \(\mathrm{acts}(A x)(F(f x))=F(g x)\) | [Fresh:24–29] |
| `Wallet` | scalar: Pro pieces, `hitE ≤ K` | [Fresh:10–11] |
| `stage`, `reserve`, `driftB`, `weldB` | \(PC\bar P+(1-P)C(1-\bar P)\); \(\mathrm{stage}^{-1}P\); \(-\mathrm{reserve}\,C(1-\bar P)\); \((1-P)(C-C\,\mathrm{reserve}\,C)(1-\bar P)\); \(\mathrm{cc}\,A=\bar A\) | [Switchboard:12–13]; [Affine:14, 34, 36]; [Basic:40] |
| `quantX`, `stackX`, `excite`, `filled` | `stackX (reserve) (driftB) (weldB)`; \(\frac12\)-blocks; `inning takeF put …`; `acts (lineOp P) (pairWave C)` | [Duo:29–30]; [Dyad:53]; [Compressed:59] |
| `unitR` | star projection, \(C^T=-C\), `IsUnit (stage P C)` ⇒ `UnitR (excite P C)` | [Duo:79] |
| `Repair` | \(a,d,K,n\); `IndexB` of `ingot`, `coatL` (= reserve [Grill:16]), `fluffy`, `wheat`, `proto`; `ahead`: \(e^{\mathrm{Re\,tr\,ingot}/4}=\|\mathrm{filled}\,P\,C\|\), `IsUnit (stage P C)`, star projection | [Grill:11–37] |
| `Grasp`, `Pearl` | hypotheses of `shop`/`endeavor` (fields `CoinG`, `Guide`, `Room`, `enoughV`; `billK`, `truckV`) | [Grasp:11–30]; [Neon:11–21] |
| `treasure` | \(W e^{W\,d\,2M}\cdot W e^{6W\,\mathrm{DriftX}(a,h,2K,2dL,k)}e^{6W\,\mathrm{DriftX}(a,h,2K,2dK,k)}\), \(W=\mathrm{worth}\,k\) | [Fresh:24–27] |
| `DriftX`, `Fume`, `worth` | \(W^2h^2(e^a+v)^2c\); \(W^2(e^a+K)h\); \(2^k\|\mathrm{mul}_{\mathbb R}\mathbb C\|\) | [Engels:12]; [Fro:25]; [Maze:27] |

(I2) ⇐ `Funds` + `budget_delta` (Fock algebra over \(\mathrm{FC}(I)\), no further input) when the reference vector is \(F=\mathrm{filled}(P,C)e^{-\theta}\); donor `graft` adds the `candle` factor (`cycle` [Thick:18]) and the `tune` phase (`phaseLift` [Brittle:38]).

## 3. Route setting

(3.1) Level \(b\in\{1\}\cup\{3^k\}\), \(\Lambda\) the level-\(b\) lattice [aal 11]; \(I=\Lambda\times\{1..4\}\times\{1..3\}\), \(\mathrm{home}(y,\alpha,a)=y\), 12 indices per site [W33 40]; \(d_\infty\) torus distance; Grove = connected for \(d_\infty\le1\) (= [Tenant:15], [Grove:17–19]); \(|\{y:d_\infty(z,y)\le R\}|\le(2R+1)^4\).

(3.2) Complex links \(x(\ell,u)\in M_3(\mathbb C)\), \(u\in\{0,1\}\), \(\|x\|_\infty=\max_{\ell,u}\|x(\ell,u)\|_{\rm op}\); \(\mathrm{profile}_V(\ell,1)=\mathrm{Ad}\,V_\ell\), \(\mathrm{profile}_V(\ell,0)=\mathrm{Ad}\,V_\ell^{-1}\) [AGSL 21]; \(D_b=D_b^{(i)}\): \(\rho_b(e)\le\frac12\) (\(b\ge3\)), \(\eta_1\le\frac1{120}\) (\(b=1\)) [aal 27];
\[
N_\rho=\{x:\exists V\in D_b,\ \|x-\mathrm{profile}_V\|_\infty<\rho\}\ [\text{AGSL 23}],\qquad x\in N_\rho\Rightarrow\|x(\ell,u)\|\le1+\rho\ [\text{BASC 136}],\quad \mathrm{ice}(N_\rho)=N_\rho\ [\text{Lens:54–56}].
\]

(3.3) **Definition E.** \(F:N_\rho\to\mathrm{Op}(I)\), \(\|F\|_{a,\rho}\le K\) iff \(F=\sum_{S\subset\Lambda}F_S\) with
(E1) \(F_S\) holomorphic on \(N_\rho\), depending only on \(x(\ell,\cdot)\), \(\ell\) with both endpoints in \(S\);
(E2) \(|F_S(x)_{ij}|\le C_S(i,j)\) on \(N_\rho\); \(C_S(i,j)\ne0\Rightarrow S\) Grove, \(\mathrm{home}\,i,\mathrm{home}\,j\in S\);
(E3) \(\max_i\sum_j\sum_Se^{a|S|}C_S(i,j)\le K\), same for columns.
(Donor: `Crown (badge _)` [Camp:39] without `Inter` and `variation`.)

(3.4)
\[
h(c):=\sum_{y\in\mathbb Z^4}e^{-c|y|_\infty}=(1-x)\sum_{r\ge0}(2r+1)^4x^r=\frac{1+76x+230x^2+76x^3+x^4}{(1-x)^4},\quad x=e^{-c};
\]
\((1-x)^5\sum_r(2r+1)^4x^r\): 5th difference of a quartic vanishes for \(r\ge5\); coefficients \(1,\ 3^4-5,\ 5^4-5\cdot3^4+10,\ 7^4-5\cdot5^4+10\cdot3^4-10,\ 9^4-5\cdot7^4+10\cdot5^4-10\cdot3^4+5=1,76,230,76,1\). Torus: \(\sum_{y\in\Lambda}e^{-c\,d_\infty(z,y)}\le h(c)\) (summation by parts, ball counts). \(1-e^{-c}\ge c-\frac{c^2}2\Rightarrow h(c)\le384/(c-c^2/2)^4\).

(3.5) S4 [W32 115–142] does not give (E3): pieces on \(d_\infty\)-balls of radius \(R\) have \(|S|=(2R+1)^4\), \(\sum_R e^{a(2R+1)^4}e^{-\kappa R}=\infty\) for every \(a>0\). Route analogue of `rotor` used instead (Lemma B).

## 4. Route theorems for (I1)

**Lemma A.** (A1) \(\|F+G\|\le\|F\|+\|G\|\), \(\|\lambda F\|=|\lambda|\|F\|\), \(a'\le a,\rho'\le\rho\Rightarrow\|F\|_{a',\rho'}\le\|F\|_{a,\rho}\).
(A2) \(\|1\|_{a,\rho}=e^a\) (pieces \(1_{\{y\}}\)); \(T=\bigoplus_yT_y\), \(T_y\) monomial with unimodular entries: \(\|TF\|,\|FT\|\le\|F\|\) (rows/columns permuted inside sites).
(A3) \(\|FG\|\le\|F\|\|G\|\): \((FG)_U=\sum_{S\cup T=U}F_SG_T\), \(C^{FG}_U(i,j)=\sum_{S\cup T=U}\sum_kC_S(i,k)C_T(k,j)\); \(\ne0\Rightarrow\exists k:\mathrm{home}\,k\in S\cap T\Rightarrow U\) Grove;
\[
\sum_j\sum_Ue^{a|U|}C^{FG}_U(i,j)\le\sum_k\Big[\sum_Se^{a|S|}C_S(i,k)\Big]\Big[\sum_j\sum_Te^{a|T|}C_T(k,j)\Big]\le K_FK_G\qquad(e^{a|S\cup T|}\le e^{a|S|}e^{a|T|}).
\]
(A4) \(\sum_n\|F_n\|<\infty\Rightarrow\|\sum_nF_n\|\le\sum_n\|F_n\|\) (\(C_{n,S}(i,j)\le e^{-a|S|}\|F_n\|\): uniform convergence, holomorphic limit; donor `tsK` [Epoch:11]).
(A5) \(\sup_{N_\rho}\|F(x)\|\le\|F\|_{0,\rho}\) (Schur; donor `schur` [Toll:18]).

**R1 (expansion of \(\mathrm{art}_b\)).** \(\|\mathrm{art}_b\|_{a,\rho}\le K_b(a,\rho)\):
\[
b=1:\ H(x)=\mathrm{chir}\Big(3-\sum_\mu(P^-_\mu T_\mu(x)+P^+_\mu B_\mu(x))\Big)\ [\text{AGSL 21}],\quad K_1(a,\rho)=6e^a+48(1+\rho)e^{2a};
\]
pieces \(\{y\}\): \(3\,\mathrm{chir}\otimes1\); \(\{y,y\pm\hat\mu\}\): \(\mathrm{chir}P^\mp_\mu s\otimes x(\ell,u)\); \(C(i,j)=|A_{\alpha\beta}|\,c_{ab}\), \(\sum_\beta|A_{\alpha\beta}|\le2\|A\|\) (\(A\in\{\mathrm{chir},\mathrm{chir}P^\pm_\mu\}\), \(\|A\|=1\)), \(\sum_b c_{ab}\le3(1+\rho)\) (hops), \(3\) (on site): rows \(\le3\cdot2e^a+8\cdot2\cdot3(1+\rho)e^{2a}\).
\[
b\ge3:\ \mathrm{art}_b(x)=\mathrm{reserveP}(x)+\mathrm{reserveP}(\mathrm{ice}\,x)^*-1,\ \widehat{\mathrm{bar}}(z)=\tfrac12(\delta_{z0}+E_b(z))\ [\text{Guard:36; BASC 140}]\Rightarrow\mathrm{art}_b(x)=\tfrac12\sum_z\big[E_b(z)\otimes\Theta_z(x)+(E_b(z)\otimes\Theta_z(\mathrm{ice}\,x))^*\big],
\]
\(\Theta_z=\frac1{24}\sum_o\) axis-ordered path products [BAS 34], \(x\mapsto(\Theta_z(\mathrm{ice}\,x))^*\) polynomial in the entries of \(x\); piece \((o,w,z)\) on path sites, \(|S|\le|z|_1+1\), block \(\frac1{48}E_b(z)\otimes\prod x\), \(\|\prod x\|\le(1+\rho)^{|z|_1}\); rows per piece \(\le\frac1{48}\cdot2\|E_b(z)\|\cdot3(1+\rho)^{|z|_1}\), \(\times24\) orderings, \(\times2\) terms:
\[
K_b(a,\rho)=6e^a\tilde N_b\big(a+\log(1+\rho)\big),\quad \tilde N_b(c)=\sum_z\|E_b(z)\|e^{c|z|_1};\quad \tilde N_3(0.01)\le7.725372\ [\text{BASC 174}];\quad \tilde N_b(c)\le\sqrt{32}M\coth^2(\eta-c),\ \eta=0.3,\ M=2.4\ (b\ge9)\ [\text{W32 133}].
\]

**R2 (slack on \(N_\rho\)).** \(\sup_{N_\rho}\|\mathrm{slack}\,\mathrm{art}_b(x)\|\le r_b(\rho)\):
\[
b=1:\ r_1=1-\frac{49+\mu-(7+4\rho)^2}{256},\ \mu\ge\tfrac12\ [\text{AGSL 67–71}];
\]
\[
b\ge3:\ \|\mathrm{art}_b(V)^2-1\|\le\rho_b(e)\le\tfrac12\ [\text{aal 27, 116–119}],\ \|\mathrm{art}_b(x)-\mathrm{art}_b(V)\|\le\Delta_b(\rho)=N_b(\log(1+\rho))\ [\text{BASC 136–146}],\ \mathrm{slack}(A+D)=\mathrm{slack}A-\tfrac{AD+DA+D^2}{256},
\]
\[
\|\mathrm{slack}\,\mathrm{art}_b(V)\|\le1-\tfrac1{512},\ \|\mathrm{art}_b(V)\|\le\sqrt{3/2}\Rightarrow\|\mathrm{slack}\,\mathrm{art}_b(x)\|\le1-\tfrac{1/2-2\sqrt{3/2}\Delta_b-\Delta_b^2}{256}=1-\frac{2-(\sqrt{3/2}+\Delta_b)^2}{256}=:r_b;
\]
\(b=3\): \(N_3\) convex, \(N_3(0)=0\Rightarrow\Delta_3(\rho)\le\frac{\log(1+\rho)}{\log1.01}\,0.171681\) [BASC 148]; \(b\ge9\): \(N_b(\kappa)\le\sqrt{32}M(\coth^4(\eta-\kappa)-2\coth^4(\eta-\frac\kappa2)+\coth^4\eta)^{1/2}\) [W32 133] (reproduces \(N_b(3\times10^{-4})\le0.343838\), \(\tilde N_b(1.5\times10^{-4})\le160.132\)).

**Lemma B (regrouping; route `rotor`/`Crown.natural`).** \(\|f\|_{a,\rho}\le\kappa\), \(\kappa\ge1\), \(a>0\), \(\sup_{N_\rho}\|f(x)\|\le r<1\); integers \(L\ge2\), \(w\ge1\); \(R=w(L-1)\), \(|B|=(2R+1)^4\), \(d\in(0,a/2]\), \(u=r+\kappa e^{-a(L+1)}<1\). Then
\[
1\le n\le w:\quad\|f^n\|_{d,\rho}\le12|B|e^{d|B|}u^n+n\kappa^ne^{-(a-d)(L+1)};\qquad q:=\text{(value at }n=w),\quad Q:=12|B|e^{d|B|}+w\kappa^we^{-(a-d)(L+1)};
\]
\[
\|f^{mw}\|_{d,\rho}\le q^m\ (m\ge1),\quad \|f^{mw+s}\|_{d,\rho}\le q^mQ\ (1\le s<w),\quad q<1\Rightarrow\sum_{n\ge0}\|f^n\|_{d,\rho}\le\Sigma:=e^d+\frac{q+(w-1)Q}{1-q}.
\]
Proof. \(f_<=\sum_{|S|\le L}F_S\), \(f_\ge=\sum_{|S|>L}F_S\): \(\|f_\ge\|_{d}\le e^{-(a-d)(L+1)}\kappa\), \(\|f_\ge\|_0\le e^{-a(L+1)}\kappa\overset{\rm A5}\Rightarrow\sup\|f_<(x)\|\le u\).
\(f^n-f_<^n=\sum_{k=0}^{n-1}f^kf_\ge f_<^{n-1-k}\overset{\rm A3}\Rightarrow\|\cdot\|_d\le n\kappa^ne^{-(a-d)(L+1)}\).
\(f_<\): \(C_S(i,j)\ne0\Rightarrow d_\infty(\mathrm{home}\,i,\mathrm{home}\,j)\le|S|-1\le L-1\), \(F_S\) depends on links in \(B(\mathrm{home}\,i,L-1)\Rightarrow G_s:=1_{\{s\}}f_<^n\) depends on links in \(B_s=B(s,R)\), \((G_s)_{ij}\ne0\Rightarrow\mathrm{home}\,j\in B_s\), \(|(G_s)_{ij}|\le\|f_<(x)^n\|\le u^n\); pieces with equal \(B_s\) summed (disjoint rows); rows \(\le e^{d|B|}12|B|u^n\), columns: \(\#\{s:\mathrm{home}\,j\in B_s\}\le|B|\). \(f^{mw+s}=(f^w)^mf^s\) (A3). ∎

**R3 (expansion of \(P_f\)).** \(P_f(x):=\frac12\big(1+\frac{\mathrm{art}_b(x)}{16}\sum_kc_k\,\mathrm{slack}(\mathrm{art}_b(x))^k\big)\), \(x\in N_{\rho_b}\):
\[
\|P_f\|_{d_b,\rho_b},\ \|1-P_f\|_{d_b,\rho_b}\le K_{P,b}:=\tfrac12\big(e^{d_b}+K_b(a_b,\rho_b)\Sigma_b/16\big);
\]
\(f=\mathrm{slack}\,\mathrm{art}_b\): \(\|f\|_{a_b,\rho_b}\le e^{a_b}+K_b^2/256=:\kappa_b\) (A1–A3, R1); \(\sup\|f\|\le r_b\) (R2); Lemma B with \((w_b,L_b,d_b=|B_b|^{-1})\) of §6; \(0\le c_k\le1\) [SignScalar:27] + (A4).
\(x=\mathrm{profile}_V\), \(V\in D_b\): \(\mathrm{art}_b(V)=\mathrm{art}_b(V)^*\), \(\mathrm{spec}\,\mathrm{art}_b(V)^2\subset[\frac12,\frac32]\) (\(b\ge3\)), Safe (\(b=1\), [AGSL 62]) \(\Rightarrow\|\mathrm{slack}\|<1\), \(\sum c_kt^k=(1-t)^{-1/2}\) [AGSL 19] \(\Rightarrow\frac{\mathrm{art}}{16}(\mathrm{art}^2/256)^{-1/2}=\mathrm{sgn}\,\mathrm{art}_b\Rightarrow P_f=\frac12(1+\varepsilon_b)\) [aal 13–16].

**R4.** \(A\) with \(\|A\|_{a_A,\rho_b}\le K_A\), \(a_A\ge d_b\); \(X=(1-P_f)AP_f\):
\[
\|X\|_{d_b,\rho_b}\le K_{P,b}^2K_A\quad(\text{A3}),\qquad X^2=0\ [\text{W32 S1, 82}].
\]

**Lemma C (route `victoria`).** \(\|F\|_{d,\rho}\le K\) on \(N_\rho\); route Master: frame \(d_\infty\)-adjacency, moves \(S\,V\,W:\iff V_\ell=W_\ell\ \forall\ell\subset S\) (= `Agrees` [Path:190]), draw: \(p:E\to D_b\), \(\forall x\in V\) \(\|D^kp_\ell(x)\|_{\rm op}\le Z\) (\(k\le N\), fundamental rep; = `TransK` [Quasar:10]), \(k=N\). For \(N\in\mathbb N\), \(Z\ge1\), \(n_r\) = row indices per site of the target:
\[
\texttt{Plum}\big(\ \cdot\ ,\mathrm{home},\ V\mapsto\Phi(F(\mathrm{profile}_V)),\ \tfrac d2,\ C'_NK\max(1,n_re^{-d/2}h(\tfrac d2))\big),\qquad C'_N=N!\,(1+2^N/\rho)^N(1+2^NZ^2)^N,
\]
\(\Phi=\mathrm{cue\,false\,true}\) (\(n_r=12\)); \(\Phi(F_1,F_2)=\mathrm{stackX}(F_1,0,F_2)\) with \(\|F_1\|,\|F_2\|\le2K\) (\(n_r=24\), [Duo:29]).
Proof. Pieces \(\Phi(F_S\circ\mathrm{profile})\), constants \(C'_N C_S\) (as [Uta:42–43]).
`travel`, index locality: (E2). `reads`: (E1). `cont`: composition. `sumline`: \(C_S\le C'_NC_S\).
`plot`: \(\mathrm{Ad}\,U^{\pm1}=\Pi_0L(U^{\pm1},U^{\mp1})\), \(L(A,B)X=AXB\), \(\|L\|\le1\), \(\|D^jU^\dagger\|=\|D^jU\|\le Z\Rightarrow\) `Allows N (profile ∘ p) x (2^N Z^2)` [Stokes:127–128]; \(F_S\) entry holomorphic, \(\le C_S\) on \(B(\mathrm{profile}_V,\rho)\subset N_\rho\Rightarrow\) `Allows N` with \(C_S(1+2^N/\rho)^N\) [Vista:67–68]; `composeCost` [Stokes:104–105].
`Ledger` at \(d/2\): \(\le C'_NK\) (rent monotone; \(\Phi\) keeps rows/columns).
`hitE` at \(d/2\): Grove \(S\ni z,\mathrm{home}\,i\Rightarrow|S|\ge d_\infty(z,\mathrm{home}\,i)+1\);
\[
\sum_{S\ni z}e^{\frac d2|S|}\sum_{i,j}C'_NC_S(i,j)\le C'_N\sum_ie^{-\frac d2(d_\infty(z,\mathrm{home}\,i)+1)}\sum_S\sum_je^{d|S|}C_S(i,j)\le C'_N\,n_r\,e^{-d/2}h(\tfrac d2)\,K .\ ∎
\]

**Theorem I1 (route (I1) at level \(b\)).** \(\mathrm{newX}(\mathrm{soar}_b)(\mathrm{aether}_b\,N\,Z)\,N\) = Master of Lemma C; \(b\in\{1\}\cup\{3^k:k\ge1\}\), every \(\Lambda\) of [aal 11], \(V\in D_b\), \(N\in\mathbb N\), \(Z\ge1\), \(A\) as in R4, \(X=(1-P_f)AP_f\):
\[
\texttt{Plum}\big(\mathrm{newX}(\mathrm{soar}_b)(\mathrm{aether}_b\,N\,Z)\,N,\ \mathrm{home},\ \mathrm{cue\,false\,true}\circ X,\ \tfrac{d_b}2,\ y_b\big)\ \wedge\ X^2=0,\qquad y_b=C'_N(\rho_b,Z)\,K_A\,K_{P,b}^2\cdot12e^{-d_b/2}h(\tfrac{d_b}2);
\]
R1–R4, Lemma C. Constants uniform in \(\Lambda\) and \(V\in D_b\); \(\rho_b,a_b,d_b,K_{P,b}\) in §6.

## 5. Route theorem for (I2)

**Theorem I2.** \(S:=\mathrm{spinJ}\otimes1_3\) site-wise, \(\mathrm{spinJ}=\begin{pmatrix}0&1&0&0\\-1&0&0&0\\0&0&0&1\\0&0&-1&0\end{pmatrix}\) [w33_check.py:37]; \(S=N_\Lambda^*\), \(N_\Lambda=S_\Lambda^{-1}\) [W33 40]. \(V\in D_b\):
\[
\text{(a)}\ S\ \text{real},\ S^T=-S=S^{-1};\qquad \tau(P_f)=P_f\ [\text{W33 159}],\ P_f^*=P_f\Rightarrow N^*\bar P_fN=P_f\ [\text{W33 168}]\Rightarrow S\bar P_f=P_fS;
\]
\[
\text{(b)}\ \mathrm{stage}(P_f,S)=P_fS\bar P_f+(1-P_f)S(1-\bar P_f)=P_f^2S+(1-P_f)^2S=S;\quad \mathrm{reserve}=S^{-1}P_f=-SP_f;
\]
\[
S^{-1}P_fS=\bar P_f\Rightarrow\mathrm{driftB}=-\bar P_f(1-\bar P_f)=0,\quad \mathrm{weldB}=(1-P_f)(S-P_fS)(1-\bar P_f)=(1-P_f)S;\quad \mathrm{quantX}(P_f,S)=\mathrm{stackX}(-SP_f,0,(1-P_f)S);
\]
(c) `Funds` [Fresh:17–22] with \((P,C,A,\theta)=(P_f,S,J,0)\), \(J:=\mathrm{filled}(P_f,S)\) [Compressed:59], rate \(d_b/2\):
scope: \(\|SP_f\|,\|(1-P_f)S\|\le K_{P,b}\) (A2, R3), Lemma C (\(n_r=24\)): \(K_q=C'_N\cdot\frac12K_{P,b}\max(1,24e^{-d_b/2}h(\frac{d_b}2))\);
extra: \(\frac12S\) on single sites, constant: rows \(\frac12e^{d_b/2}\), hitE \(\frac12\cdot12\,e^{d_b/2}\): \(K_e=6e^{d_b/2}\);
bonus: \(\theta=0\), empty Wallet, \(M=0\); parcel: (a), (b); score: definition of \(J\).
(d) \(\mathrm{landX}_b\,N\,Z\,S\): pairs \(x:\mathrm{Bool}\to D_b\), \(x\,\mathrm{false}=x\,\mathrm{true}\) on links in \(S^c\), draw: both components in \(\mathrm{aether}_b\,N\,Z\) ([Clover:10–15, 42]; [Shod:10–11]). `budget_delta` [Fresh:28–29], \(S\) Grove nonempty, \(z\ge1\): \(\exists A_0\),
\[
\texttt{Carries}(\mathrm{landX}_b\,N\,Z\,S,\mathrm{home},S,\tfrac{d_b}2,z,A_0,e^{v_b|S|z^2}),\qquad \mathrm{acts}(A_0x)\big(J(x\,\mathrm{false})\big)=J(x\,\mathrm{true}),
\]
\[
\mathrm{treasure}(t,z,K_q,K_e,0,|S|,N)=W^2\exp\big(12W^3z^2(e^t+2K_q)^2(K_e+K_q)|S|\big)\le e^{v_b|S|z^2},\quad v_b=2\log W+12W^3(e^{t}+2K_q)^2(K_e+K_q),\ t=\tfrac{d_b}2,\ W=\mathrm{worth}\,N .
\]
(e) With (d) in the `endeavor` slot [Surf:57] and Theorem I1 in the `claimE` slot [Surf:55], `climb`/`exhale` [W32 S3, 109–113]: route `shop` at level \(b\) with \(J\) in place of `graft`, rate \(t=\frac{d_b}2\),
\[
C=W+v_b\big(W^2(e^t+2y_b)\big)^2+6W\cdot W^2(e^t+2y_b)^2\,2y_b\qquad[\text{W32 (3.2), 72–77}].
\]
(I2) used: R3, (a)–(b); no `Repair`, `Grasp`, `Pearl`, `candle`.

## 6. Constants (`w35_constants.py`, `mpmath.iv` 80 digits; upper bounds rounded up, \(1-r\) and \(d\) rounded down)

| \(b\) | \(\rho_b\) | \(a_b\) | \(\Delta_b\) | \(1-r_b\ge\) | \(K_b(a_b,\rho_b)\le\) | \(\kappa_b\le\) | \(w_b\) | \(L_b\) | \(R_b=w_b(L_b-1)\) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | \(2^{-10}\) | 1.0 | \(4\rho\) | \(1.73944\times10^{-3}\) | 371.331 | 541.338 | 59539 | 375129 | 22334745992 |
| 3 | 0.002 | 0.008 | 0.0344732 | \(1.61863\times10^{-3}\) | 46.7246 | 9.53609 | 74481 | 21017787 | 1565425719066 |
| \(3^k\ge9\) | \(5\times10^{-5}\) | 0.15 | 0.0572341 | \(1.39269\times10^{-3}\) | 4272.34 | 71301.2 | 83403 | 6219648 | 518737218741 |

| \(b\) | \(\log_{10}d_b^{-1}=\log_{10}|B_b|\le\) | \(q_b\le\) | \(\log_{10}Q_b\le\) | \(\log_{10}\Sigma_b\le\) | \(\log_{10}K_{P,b}\le\) | \(\log_{10}\big(y_b/(C'_NK_A)\big)\le\) | \(\log_{10}(K_q/C'_N)\le\) |
|---|---|---|---|---|---|---|---|
| 1 | 42.6001 | 0.124968 | 44.1136 | 48.9463 | 50.0110 | 275.290 | 225.279 |
| 3 | 49.9827 | 0.124824 | 51.4962 | 56.4261 | 56.5905 | 317.980 | 261.389 |
| \(3^k\ge9\) | 48.0640 | 0.124961 | 49.5774 | 54.5566 | 56.6821 | 310.488 | 253.806 |

Choice rule: \(L_0=\min\{L:\kappa e^{-a(L+1)}\le\frac{1-r}2\}\), \(L(w)=\max(L_0,\lceil\log(8w\kappa^w)/(0.999a)\rceil-1)\), \(w_b\) minimal with \(12e|B|u^w\le\frac18\); \(a_b\) best of a scan (\(b=1\): \(0.1\)–\(3\); \(b\ge9\): \(0.02\)–\(0.25\)); \(b=3\): \(a_3+\log(1+\rho_3)\le0.01\). Far term \(w\kappa^we^{-(a-d)(L+1)}\le10^{-73}\) at every level. Asserted in the script (intervals): \(u<1\), \(q\le\frac14\), \(d\le a/1000\). \(C'_N=N!(1+2^N/\rho_b)^N(1+2^NZ^2)^N\); \(K_e\le6.0000001\); \(v_b\le2\log W+216W^3K_q^3\) (\(K_q\ge7e^{d_b/2}\)).

## 7. What remains

| item | status |
|---|---|
| route coefficient \(A\) of `prime` (donor `K`, `Lively`, \(K(1)=0\) [Surf:33]) with \(\|A\|_{a_A,\rho_b}<\infty\) | hypothesis of Theorem I1; not derived |
| \(J=\mathrm{filled}(P_f,S)\) vs route reference vector (`graft` \(=e^{-\mathrm{candle}}\) `adjust` [City:17]; \(\Omega_{P_f}\), \(\Psi^{P}_A\) [maj T2.4(d), 53–56]) | not decided; `lineOp` [Line:19] (`quant`, `chooseK`, `selector`) not unpacked; \(J\ne0\) not verified |
| downstream acceptance of route `shop` (rate \(d_b/2\), \(J\)) in `Treaty` ([W34] chain) | not checked |
| \(b=\infty\) | not covered |
| gauge covariance and Lipschitz part of the donor `Crown` | not provided (not used by `Plum`, `Funds`) |
| size of constants (\(d_b\sim10^{-43}\)–\(10^{-50}\), \(\log_{10}y_b\sim275\)–\(318\)) | explicit, not optimized |

Undecoded (used as donor black boxes or not needed): `Capacity`, `quota`, `tall` [Hit:17–53; Tag:18]; `Cash`, `PairX`, `Drop`, `earned_t`, `fumeC`, `peal` internals; `exc_shop`, `savings`, `vw`, `lx`, `boil_x`, `played`, `gather_v`, `up_arm`, `save_x`; `IndexB`, `ingot`, `proto` = `squareD` [Grill:11]; `tune`, `neat`, `candle`, `changeM`, `cartsL`; `Grasp`, `Pearl` fields; `Towards`, `clips` [Awash].

## 8. Files

`w35_constants.py` (argument: route folder; string checks of the cited inputs in [AGSL], [BASC], [W32], [bus]; R1–R2, Lemma B, R3, Lemma C constants; closed form (3.4) against direct sums), `constants_out.json`, `log_const.txt`, `time_const.txt`, `run_guard.sh` (copy of [aal] `along_all_levels/run_guard.sh`). Run: `./run_guard.sh const python3 w35_constants.py ROUTE constants_out.json`; 0.06 s, peak RSS 23.5 MB (`time_const.txt`).
