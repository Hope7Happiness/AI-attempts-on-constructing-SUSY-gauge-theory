# `shop` → `Treaty`: `grams`, `auric`, `ample_strict`, reference vector, route theorems

Issue #305, route `adjoint_overlap`, C15 row 'one-step interface' (`shop` → `grams` → `auric` → `ample_strict` → `Treaty`). Human operator: Li Botao. Author: Claude subagent W36 (Anthropic); host re-check of Theorem V (\(S\) real, \(S^2=-1\Rightarrow v\mapsto S\bar v\) antiunitary with square \(-1\) commuting with \(P\), so \(\mathrm{rank}\,P\) even; restricted form unitary, \(|\mathrm{pf}|=1\)) and of the proved `ample_strict` fields (by hand); (Cov) for gauge and translations: \(\Theta_z\) [BAS Def. 2.3] is an average of link transports along a translation-invariant path family, so \(\mathrm{art}_b(V^h)=g\,\mathrm{art}_b(V)g^*\), \(\mathrm{art}_b(\sigma_TV)=T\,\mathrm{art}_b(V)T^*\), and \(P_f\) follows by the contour of [along_consumers.md] S4; point-group covariance of the path average not re-checked; replay of `w36_check.py` from [shop_to_treaty/](shop_to_treaty/) (equal up to `elapsed_s`). Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags

Donor local copy `YM/CF/` (W34 copy): [Surf] `Proa/Surf`, [Gets] `Hive/Gets`, [Good] `Hive/Good`, [Hen] `Hive/Hen`, [Lino] `Hive/Lino`, [Roil] `Hive/Roil`, [Punt] `Hive/Punt`, [Onto] `Hive/Onto`, [Culm] `Cour/Culm`, [Niche] `Moire/Niche`, [Zork] `Atala/Zork`, [Spruce] `Stake/Spruce`, [Shepherd] `Stake/Shepherd`, [Fair] `Stake/Fair`, [Vows] `Stake/Vows`, [Gate] `Stake/Gate`, [Rye] `Scion/Rye`, [Poet] `Hest/Poet`, [Vera] `Hest/Vera`, [Foy] `Hest/Foy`, [Warm] `Laic/Warm`, [Thrush] `Cour/Thrush`, [Rite] `Cour/Rite`, [Tul] `Cour/Tul`, [Basin] `Cour/Basin`, [CVista] `Cour/Vista`, [Route] `Cour/Route`, [Plane] `Pec/Plane`, [Fizz] `Pec/Fizz`, [Ora] `Pec/Ora`, [Bice] `Reef/Bice`, [Bronze] `Reef/Bronze`, [Siren] `Spire/Siren`, [City] `Spire/City`, [Elys] `Spire/Elys`, [Folly] `Spire/Folly`, [Dais] `Spire/Dais`, [Palla] `Brace/Palla`, [Cheek] `Dial/Cheek`, [Shawl] `Dial/Shawl`, [Global] `Phase/Global`, [Line] `Fock/Line`, [Quant] `Fock/Quant`, [Compressed] `Fock/Compressed`, [InjectC] `Fock/InjectC`, [Pairs] `Fock/Pairs`, [Laplace] `Fock/Laplace`, [PfMinor] `Fock/PfMinor`, [Grade] `Fock/Grade`, [Ket] `Fock/Ket`, [OBasic] `Operator/Basic`, [Spectral] `Operator/Spectral`, [Hope] `Laic/Hope`, [Inch] `Laic/Inch`, [Moss] `Font/Moss`, [May] `Cascade/May`, [Sally] `Hom/Sally`, [Maze] `Acorn/Maze`, [Clover] `Acorn/Clover`, [Economy] `Vp929/Ledger/Economy`, [Treaty] `Vp929/Stage/Treaty`, [API] `Vp929/Stage/API`, [Trough] `Vp929/Grant/Trough`, [River] `Vp929/Grant/River`, [Statue] `Py/Statue`, [Tides] `Py/Tides`, [Royal] `Pig/Royal`.

Route folder R: [W35 x] `shop_inputs.md` line x; [W33 x] `majorana_all_levels.md`; [maj x] `majorana_fock_and_projector.md`.

## 1. Decoding

### 1.1 Chain links

| link | file:line | hypotheses beyond the `shop` output | output |
|---|---|---|---|
| `shop` | [Surf:54–69] | `Pricing`, `Stamped`, `Even j`, \(1\le j\), \(K:\) `WG ι`, `Lively K`, \(K\,i\,n\,1=0\), \(M:\iota\to\) `Male`, \(N\), \(Z\ge1\), `Repair r` | \(\exists e>0,d\ \forall P\) (`Grasp`, \(0<e'\le e\), `Pearl`, baseline \(\le r.d\)) \(\exists a,C>0\ \forall m\) (\(\max(d,\mathrm{roundZ})\le\) size), \(G=\) `idrat`, \(\forall S\) Grove, \(i\), \(z\ge1\ \exists A\): `Carries(landX N Z S e', home, S, a, z, A, e^{C|S|z^2})` \(\wedge\ \mathrm{acts}(A\,x)F_i(x\,\mathrm{false})=F_i(x\,\mathrm{true})\), \(F_i(y)=e^{d\Gamma(\mathrm{prime}\,j\,K\,M\,i\,G\,(\mathrm{unionP}(y,y)))}\,\mathrm{graft}\,G\,P\,y\,(M\,i)\) |
| `grams` | [Gets:27–33] | \(0\le a,\ 0\le b',\ 0<d,\ 0<v\) (toll parameters); \(K\ge1\) (→ `shop` \(Z\)); \(s\) (→ `shop` \(N\)); `Repair` | \(\exists e>0,k\ \forall P\ \exists\alpha,C>0\ \forall m,\ W:\) `Aim`, \(M\): \(k,\mathrm{roundZ}\le\) size, `W.toll d v a b'` ⇒ \(\forall S\) Grove, \(z\ge1\ \exists F\): `CookC(landX s K S c, home_n, S, α, z, F, e^{C|S|z^2})` \(\wedge\ \mathrm{acts}(F\,x)(\mathrm{nest}\,P\,W\,M\,(x\,\mathrm{false}))=\mathrm{nest}\,P\,W\,M\,(x\,\mathrm{true})\) |
| `auric` | [Zork:22–27] | \(n\), \(z\ge1\); toll parameters \(0<a,0<u,0\le K,0\le I\) | \(\exists e>0,\ K_0\ge z,\ Q\ \forall P\ \exists\alpha,C>0\ \forall m,\ A:\) `Aim` (`A.toll a u K I`), \(U\), \(\forall V\ge1\ \exists Y:\forall S,\) `Lend`: `Vista P U A Y n K₀ (|Play|·V) C α` \(\wedge\ \forall S\,x\,s\): `ShiftD n z K₀ b S x s` |
| `ample_strict` | [Spruce:30–49] (= `ample_w` [Shepherd:100] + \(1<Q.\)fine) | `Grace V`, `Repair O`, \(3\le k\), \(p:\) `CutZ A K.j n` | \(\exists e>0\ \forall B,d,U,W\) (\(d\le e\), baseline \(\le O.d\)) \(\exists Q:\) `Isle`, \(1<Q.\mathrm{fine}\ \wedge\ \exists m\ \forall G\) (count \(=R.L\), \(m\le\) size), \(M,L_0\) (`InterestX`): \(\exists D:\) `Sheep V U W G M L₀ k n A`, `Sheet.isle D = Q` |

### 1.2 Internal steps

| step | file:line | input used | uses the reference vector |
|---|---|---|---|
| `alum` | [Culm:29] | `Moire.terrace` [Niche:45], `bloom_zero` [Niche:47] | no |
| `arcB`, `QuotaH` | [Culm:28], [Culm:23] | family \(i\mapsto\) `bloom (i.1 n)` | no |
| `demand` | [Culm:26] | `Function.update`; zero Aim `xx0` [Culm:25] | no |
| `oakLift` | [Good:48] | Carries on `Iota G` → CookC on `Single`, \(G=\) `idrat N` [Gets:30] | no |
| `nest_r` | [Gets:19–23] | `relabelExp` [Good:19], \(C^2=0\) from `spar` star projection [Gets:21] | definitional |
| `pulley` | [Roil:16–27] | `Spire.tutor` [Dais:29]; gauge frame \(w\mapsto PwT\), \(\|Q\|\le1\), `.linear Q hx` [Roil:22–26] | no |
| `shining` | [Lino:25] | choice | no |
| `rootWide` | [Fair:13] | gauge chart | no |
| `cost_c` | [Culm:45–64] | `alum`, `ship_t` [Thrush:17], `Hops` [Tul:16], `coast` [Tul:17] | yes: `shipA` ∋ `lush` ∋ `altar` |
| `bound_δ` | [Poet:20–37] | `questA` = prism − `cropL` [Poet:18], `hP` [Vera:17], `prism_h` [Vera:32] | no (`Budget` [Vera:19] = era − `partM` [Warm:16]) |
| `gates` | [Vows:25] | `CutZ` [Vows:21] (`granted` [Vows:22]) | no |
| `cropsI` | [Rye:34] (\(D:=Q_1\)) | `Tints`, `Dyes` [Rye:30–33], `hoopI` \(=\exp(\mathrm{pigment}\,J(x\,\mathrm f)-\mathrm{pigment}\,J(x\,\mathrm t))\) [Rye:31] | no |

\[
\mathrm{nest}\,P\,I\,M\,x=\mathrm{acts}\big(e^{d\Gamma(\mathrm{capT}(\mathrm{spar}\,j\,M\,x)(I.\mathrm{den}\,x))}\big)\,\mathrm{changeM}\,P\,x\,M\ [\text{Hen:23}],\quad
\mathrm{cartsL}(\mathrm{switchG}\,G)^{-1}\mathrm{nest}=e^{d\Gamma(\mathrm{prime}\cdots)}\,\mathrm{graft}\ [\text{Gets:20}].
\]
\[
\texttt{ShiftD}\,n\,v\,d\,e\,S\,X\,s:\ \texttt{(dealX n v S e).test}\,F\Rightarrow\texttt{(dealX n d (actS s S) e).test}\,(\texttt{moveD}\,s\,X\circ F),\quad \texttt{moveD}=\texttt{pullT}\,s\circ\texttt{pullF}(\texttt{frameP}\,X)\ [\text{Roil:31–32}].
\]
\[
\texttt{Vista}\,P\,M\,X\,U\,k\,K\,z\,t\,a:\ \forall R\ \text{Grove}:\ \mathrm{fits}(\mathrm{landX}\,k\,K\,R\,e)\ \wedge\ \textstyle\sum_i\mathrm{hireC}\,a\,z\,R\le e^{t|R|z^2}\ \wedge\ \mathrm{acts}(\sum_i\mathrm{vowC})\,\mathrm{nest}(y\,\mathrm f)=\mathrm{nest}(y\,\mathrm t)\ [\text{Lino:23–24}].
\]
`Aim` \(=(x:\) `Toy 1`, \(y:\) `Toy 2`\()\) [Hope:9–11], `Toy m n = Emit m n (TaxX m SU.group)` [Moss:10], toll \(=\) `CardK`\(\times2\) [Hope:12; Inch:10], \(\mathrm{den}=\mathrm{colorX}\,x+\mathrm{colorX}\,y\) [Hope:13]. `Play = Beta×Beta` [Onto:16].

### 1.3 `Sheep` fields [Shepherd:34–81] ← sources in `ample_strict` [Spruce:31–49]

| fields | source |
|---|---|
| `oddP` | `R.odd_side` (\(G.\)count \(=R.L\)) |
| `v`, `seek` | \(0\) |
| `a`, `born`, `quota` (`Fleck` [Route:42]) | `rootWide` [Fair:13] |
| `fine`, `era` | \(K'=\max(k_2,2)\), \(k_2\) from `rootWide` [Spruce:32] |
| `r0`, `ramp`, `r1`, `mare` | `gates` |
| `X`, `Y`, `call` (`GuideB` [Gate:20–26]) | `gates` |
| `fame`, `joinB` (`Ind`, `Haze` [Foy:21–25]), `song`, `oath`, `saga`, `jade` | `bound_δ` |
| `s`, `height`, `hs`, `hh`, `ink` (`Msca` [Basin:20]), `lake` (`Tally` of `shipA` [Rite:31]), `led` (`tyke` [CVista:28]), `apex` (`Hops`) | `cost_c` |
| `castX`, `coast` | `demand` [Spruce:45] |
| `top` \(=2\), `q` \(=K_0\), `qpay`, `yaw`, `light` (`ShiftD k 2 K₀`) | `auric k 2` [Spruce:36] |
| `tone` \(=\alpha\), `lot` \(=C\), `tempo`, `mint`, `paint` (`Vista`) | `auric` [Spruce:38, 47–49] |
| `band`, `hill`, `glow`, `core`, `dyes`, `dark` (`Dyes q …`) | `cropsI (D:=K₀)` [Spruce:39] |

`Isle` [Shepherd:83–97] \(=\langle a,s,\mathrm{pay},\mathrm{song},\mathrm{oath},q,r_0,r_1,\mathrm{fine},\mathrm{top},\mathrm{band},\mathrm{hill},\mathrm{tone},\mathrm{lot}\rangle=\langle T,c_2,T',a_1,f,Q_1,a,u,K',2,R',b,\alpha',t_1\rangle\) [Spruce:40].

### 1.4 `Treaty` [Treaty:34–51] at [Economy:115]

`pivotalLedger` [Economy:76]: `ample_strict V T (k+2) p _ hA'` [Economy:94], \(k+2=6+2=8\); \(\langle I,g',m,R\rangle\) [Economy:102].

| field | value | source | through this chain |
|---|---|---|---|
| `I` | \(I\) | `ample_strict` [Economy:102] | `q`, `top`, `tone`, `lot` ← `auric`; rest §3.3 |
| `pilot`, `wide` | `F_`, `hV` | `flyingVolume` [Economy:109] | no |
| `Z`, `E`, `size` | \(Z',E_1,n'\) | `totemVolume` [Trough:71] at [Economy:113] (\(I,R,g'\)) | via \(I\) |
| `D`, `X`, `κ`, `jp` | `D_`, κ, κ0, `Jp` | [Economy:104–106] | no |
| `fine` | \(g':1<I.\mathrm{fine}\) | `ample_strict` | \(K'\) ← `rootWide` |
| `budget` | `riverUpgrade` [River:61] | \(I\), \(H_1\) ← `totemVolume` | via \(I\) |
| `room`, `localPrice`, `high` | `jk`, `L'`, `tv` | [Economy:105, 112] | no |
| `cost` | `hA'.1` \((0<A)\) | `CutZ` [Vows:21] | no |
| `pos` | `O'.g8` \((0<I.r_0)\) | `model_b` [Statue:73] [Economy:110] | \(r_0\) ← `gates` |

`Pitching.vista` [Treaty:91] \(=\) `Vista U M P bags (6+2) q (|Play|·t) lot tone`, `id : Sheet.isle SheepR = D.I` [Treaty:92]. Further consumers of `paint`/`light`: [Tides:74], [Royal:152].

## 2. Reference vector

### 2.1 Donor

\[
\mathrm{graft}\,G\,P\,x\,M=\mathrm{cartsL}(\mathrm{switchG}\,G)^{-1}\mathrm{changeM}\,P\,x\,M\ [\text{City:15}],\qquad
\mathrm{changeM}=e^{-\mathrm{candle}}\cdot\mathrm{chant},\ \mathrm{Re}\,\mathrm{candle}=0\ [\text{Elys:11–12}],
\]
\[
\mathrm{chant}=\mathrm{rootsD}(\cdot,\mathrm{starfish}\cdots)\ [\text{Palla:13}],\quad \mathrm{rootsD}=\mathrm{sized}\big(e^{-\mathrm{song}}\cdot\mathrm{coneP}\big)\ [\text{Palla:12}],\quad \mathrm{coneP}=\mathrm{filled}(\mathrm{spar}\,j\,M\,U)(\mathrm{postC}\,x)\ [\text{Cheek:39}],
\]
\(\mathrm{sized}\,v=\|v\|^{-1}v\) [Global:21]; `Sea (spar) chant` [Palla:20], `Sea (spar) changeM` [City:20].

### 2.2 Requirements on the vector

| consumer | requirement | file:line |
|---|---|---|
| `shop` (I2 slot `endeavor` [Folly:14]) | Carries transport of the vector | [Surf:57, 66–68] |
| `grams` | none (`nest_r` definitional; `alum`, `demand`, `oakLift` vector-free) | [Gets:28–33] |
| `auric` | none (`pulley`, `shining` vector-free) | [Zork:23–27] |
| `ample_strict` | none beyond `auric` (`paint := Vista`, `light := ShiftD`) | [Spruce:47–49] |
| `cost_c` → `lake` | \(e^{\mathrm{altar}}=(\mathrm{sect0}\cdot\mathrm{chargeA})^{-1}\,\mathrm{skyGlow}(\mathrm{seedG}\ \text{coarse},\mathrm{ticketT})(\mathrm{graft}\ \text{fine})\); \(\mathrm{altar}=\mathrm{flakeL}+\mathrm{candle}_c-\mathrm{candle}_f\) | [City:23], [Siren:12], [Plane:11] |
| beyond `ample_strict` (`baseS` [Lino:43] → `roll_u` [Punt:25]) | Sea [City:20]; gauge covariance `honey_x` [Hen:26] → `salt_g` [Hen:34]; sweep covariance `change_g` [Elys:23] → `birds` [Hen:28] | as listed |

### 2.3 Theorem V

\(S\) real, \(S^T=-S=S^{-1}\); \(P\) star projection; \(S\bar P=PS\); \(J:=\mathrm{filled}(P,S)\) [Compressed:59]. Then

(V1) `Nonsing P S` [InjectC:17]. (V2) \(J=c\,\Omega\), \(\Omega=\mathrm{wedge}\,U\,s\), \(|c|=1\), \(|s|=\mathrm{rank}\,P\) even. (V3) \(\|J\|=1\), `Sea P J`, `anchored P S` \(=J\) [Compressed:75]. (V4) \(U\) unitary, \(USU^T=S\) ⇒ \(S\,\overline{UPU^*}=UPU^*S\), \(J(UPU^*)=\Gamma(U)J(P)\), \(\Gamma=\) `quantU`.

Proof.
\[
\text{(V1)}\ \ \mathrm{cc}\,P=\bar P\ [\text{OBasic:40}]:\ \bar Px=x,\ PSx=0\Rightarrow Sx=S\bar Px=PSx=0\Rightarrow x=0 .
\]
\[
\text{(V2)}\ \ P=UD_sU^*\ [\text{Grade:61}; \text{Spectral:12}]\Rightarrow \mathrm{acts}(\mathrm{lineOp}\,P)\psi=\langle\Omega,\psi\rangle\Omega\ [\text{Line:67–72}]\Rightarrow J=c\,\Omega,
\]
\[
c=\langle \mathrm{quant}\,U\,e_s,\mathrm{pairWave}\,S\rangle=\langle e_s,\mathrm{quant}(U^*)\mathrm{pairWave}\,S\rangle\ [\text{Ket:25; Quant:16,111}]=\langle e_s,\mathrm{pairWave}(S')\rangle\ [\text{Pairs:42}]=\mathrm{pf}(S',s)\ [\text{Laplace:34}],
\]
\[
S'=U^*S\bar U,\quad S'^T=U^*S^T\bar U=-S',\quad S'S'^*=1;
\]
\[
S\bar P=PS\iff S\bar UD_sU^T=UD_sU^*S\iff S'D_s=D_sS'\Rightarrow S'=S'_{ss}\oplus S'_{s^cs^c},\ S'_{ss}\ \text{unitary};
\]
\[
c^2=\mathrm{quant}\,S'\,s\,s=\det S'_{ss}\ [\text{PfMinor:52}]\Rightarrow|c|=1;\qquad |s|\ \text{odd}\Rightarrow\det S'_{ss}=\det(S'^T_{ss})=-\det S'_{ss}=0,\ \text{contradiction}.
\]
\[
\text{(V3)}\ \ \|J\|=|c|\,\|\Omega\|=1\ [\text{Line:80}];\ \ \mathrm{acts}(\mathrm{lineOp}\,P)J=c\langle\Omega,\Omega\rangle\Omega=J;\ \ \mathrm{anchored}=\|J\|^{-1}J=J .
\]
\[
\text{(V4)}\ \ USU^T=S\Rightarrow S\bar U=US\Rightarrow S\,\overline{UPU^*}=S\bar U\bar PU^T=US\bar PU^T=UPSU^T=UPU^*S;\quad
\mathrm{congrC}\,U\,S=S\ [\text{InjectC:29}]\Rightarrow J(UPU^*)=\Gamma(U)J(P)\ [\text{Compressed:60}].\ \blacksquare
\]

Route instances: \(S=\mathrm{spinJ}\otimes1_3\), \(S\bar P_f=P_fS\) [W35 193–200], so (V1)–(V3) hold at every level \(b\) and every \(V\in D_b\). (V4):

| \(U\) | \(USU^T=S\) |
|---|---|
| gauge \(g=1_4\otimes\mathrm{Ad}\,h\), \(\mathrm{Ad}\,h\in SO(3)\) | \(\mathrm{spinJ}\otimes\mathrm{Ad}h\,\mathrm{Ad}h^T=S\) |
| translations, antiperiodic signs \(\pm1\) | site permutation / diagonal \(\pm1\) commute with \(S\) |
| spinor lifts \(R\in\{(1+\gamma_\mu\gamma_\nu)/\sqrt2,\ \gamma_\mu\chi\}\) | \(\tau_s(X)=\mathrm{spinJ}X^T\mathrm{spinJ}^{-1}\) anti-automorphism, \(\tau_s(\gamma_\mu)=\gamma_\mu\), \(\tau_s(\chi)=\chi\) [W33 63–65] \(\Rightarrow\tau_s(\gamma_\mu\gamma_\nu)=\gamma_\nu\gamma_\mu\), \(\tau_s(\gamma_\mu\chi)=\chi\gamma_\mu\) \(\Rightarrow\tau_s(R)=R^{-1}\Rightarrow R\,\mathrm{spinJ}\,R^T=\mathrm{spinJ}\); lift \(e^{i\varphi}R\): \(\Gamma(e^{i\varphi}R)=e^{i\varphi\,\mathrm{rank}P}\Gamma(R)\) on \(J\) |

Input (Cov), not re-derived here: \(P_f(V^h)=g_hP_f(V)g_h^*\), \(P_f(\sigma_TV)=TP_f(V)T^*\). Then \(J(V^h)=\Gamma(g_h)J(V)\) (route `honey_x`, no phase), \(J(\sigma_TV)=\Gamma(T)J(V)\) (route `change_g`).

### 2.4 Answer

\[
\text{donor vector}=\text{relabel}\big(e^{-\mathrm{candle}}\,\mathrm{sized}(e^{-\mathrm{song}}\mathrm{filled}(\mathrm{spar},\mathrm{postC}))\big);\qquad \text{route}:\ J=\mathrm{filled}(P_f,S)=\mathrm{anchored}(P_f,S)=c\,\Omega_{P_f},\ |c|=1 .
\]

| requirement | \(J\) | \(\Omega_{P_f}\) [maj 53–56] |
|---|---|---|
| (I2) | [W35 I2(d)], \(\theta=0\), no Wallet, no `candle` | \(\Omega_{P_f}=\bar c\,J\); (I2) needs a Wallet for \(\arg c\) unless the basis phase is fixed to \(\arg c\) |
| Sea, unit norm | (V3) | yes |
| gauge, symmetry covariance | (V4) exact | up to \(\det\) of basis change |
| `grams`, `auric`, `ample_strict` | nothing further (§2.2) | nothing further |
| fine–coarse overlap (`altar`) | not addressed (§3.3) | not addressed |

Route reference vector: \(J\). Any \(e^{-\theta}J\), \(\theta\) field-dependent: `Funds` needs a Wallet for \(\theta\) [W35 87, 203–206].

## 3. Route theorems

Setting: \(b\in\{1\}\cup\{3^k:k\ge1\}\), \(\Lambda\) as in [W35 185], \(V\in D_b\), \(N\in\mathbb N\), \(Z\ge1\), \(K_A>0\), \(a_A\ge d_b\);
\[
\mathcal A_b(K_A)=\{A:\|A\|_{a_A,\rho_b}\le K_A\}\ [\text{W35 166}],\quad X_A=(1-P_f)AP_f,\quad \mathrm{nest}_b^A(V):=e^{d\Gamma(X_A(V))}J(V),
\]
\[
y_b=C'_N(\rho_b,Z)K_AK_{P,b}^2\,12e^{-d_b/2}h(\tfrac{d_b}2),\ \ C'_N=N!(1+2^N/\rho_b)^N(1+2^NZ^2)^N,\ \ t=\tfrac{d_b}2,\ \ W=\mathrm{worth}\,N=2^N,
\]
\[
C_b=W+v_bW^4(e^t+2y_b)^2+12W^3(e^t+2y_b)^2y_b,\quad v_b=2\log W+12W^3(e^t+2K_q)^2(K_e+K_q)\ [\text{W35 207–217}].
\]
\(C_b(K_A)\le\max(1,K_A)^3C_b(1)\) (\(y_b\propto K_A\), \(v_b\) independent of \(A\)).

### 3.1 Theorem G (route `grams`)

\(\forall A\in\mathcal A_b(K_A)\), \(S\) Grove nonempty, \(z\ge1\ \exists F\):
\[
\texttt{Carries}(\mathrm{landX}_b\,N\,Z\,S,\mathrm{home},S,\tfrac{d_b}2,z,F,e^{C_b|S|z^2})\ \wedge\ \forall x:\ \mathrm{acts}(F\,x)\,\mathrm{nest}_b^A(x\,\mathrm{false})=\mathrm{nest}_b^A(x\,\mathrm{true}).
\]
\(C_b\) depends on \((b,N,Z,K_A)\) only.

Proof.
\[
[\text{W35 I2(e)}]:\ \text{route `shop' transports } F_A(y)=e^{d\Gamma(X_A(y))}J(y)\ \text{at rate } \tfrac{d_b}2,\ \text{constant } C_b;
\]
\[
\texttt{alum}\mapsto A\in\mathcal A_b(K_A)\ (\text{hypothesis of [W35 I1]});\quad \texttt{demand}\mapsto \text{index set }\mathcal A_b(K_A);\quad \texttt{oakLift},\ G=\texttt{idrat}\mapsto \texttt{CookC}=\texttt{Carries};\quad \texttt{nest\_r}\mapsto \mathrm{nest}_b^A=F_A .\ \blacksquare
\]

Missing for the donor-exact form: route `Aim` (degree-1, 2 colour tensors, \(\mathrm{den}=\mathrm{colorX}\,x+\mathrm{colorX}\,y\) [Hope:9–13]) with \(A=\mathrm{den}\) and toll \(\Rightarrow\|A\|_{a_A,\rho_b}\le K_A\) (donor: `Moire.terrace` [Niche:45]); \(A\mapsto X_A\) covariant under (Cov) for `salt_g`. Input of the request (`sound : InterestX` [API:95]); not a C14 source bound. \(A=0\) (`xx0` [Culm:25]): \(\mathrm{nest}_b^0=J\). \(b=\infty\) not covered.

### 3.2 Theorem A (route `auric`)

Lemma Sh. (Sym): route sweeps and gauge frames act on links by permutations composed with \(U\mapsto g_1Ug_2\) (\(g_i\in SU(2)\)), \(U\mapsto U^{-1}\), \(U\mapsto\bar U\), \(U\mapsto\pm U\). Then \(\forall S,X,s\): \(\texttt{ShiftD}_b\,N\,z\,z\,S\,X\,s\).
\[
SU(2):\ U^{-1}=U^*;\quad Q\in\{U\mapsto g_1Ug_2,\ U\mapsto U^*,\ U\mapsto\bar U,\ U\mapsto\pm U\}\ \mathbb R\text{-linear},\ \|QU\|=\|U\|\Rightarrow\|Q\|\le1;
\]
\[
\texttt{TransK}\,N\,x\,y\,z\Rightarrow\texttt{TransK}\,N\,(Q\circ x)\,y\,(1\cdot z)\ (\texttt{.linear}\ [\text{Roil:26}]);\ \text{permutations reindex links}\Rightarrow K_0=z.\ \blacksquare
\]

Theorem A. \(z\ge1\), \(K_0:=z\). \(\forall A\in\mathcal A_b(K_A)\), \(V'\ge1\ \exists Y:\forall S\), `Lend`\(_b\,S\):
\[
\texttt{Vista}_b(A,Y,N,K_0,|\mathrm{Play}|V',C_b(N,K_0,K_A),\tfrac{d_b}2)\ \wedge\ \forall S,X,s:\ \texttt{ShiftD}_b\,N\,z\,K_0\,S\,X\,s .
\]
Proof. Theorem G at \((N,Z,z)=(n,K_0,|\mathrm{Play}|V')\), \(|\mathrm{Play}|\ge1\) [Zork:26]; `shining` [Lino:25]; Lemma Sh. \(\blacksquare\)

### 3.3 Route `ample_strict` (partial)

`auric k 2` [Spruce:36], \(k=8\) [Economy:94]:
\[
q=K_0=2,\ \mathrm{top}=2,\ 1<\mathrm{top}\le q,\ \mathrm{light}=\texttt{ShiftD}_b\,8\,2\,2,\ \mathrm{tone}=\tfrac{d_b}2>0,\ \mathrm{lot}=C_b(8,2,K_A)>0,\ \mathrm{paint}(u)=\text{Theorem A}(V'=u).
\]
Also proved: `oddP` (blocking factor \(3\) odd), `v` \(=\) `seek` \(=0\), `castX`, `coast` (`demand`, given route `Aim`).

Missing:

| fields | donor source | route input needed | class |
|---|---|---|---|
| `a`, `born`, `quota`, `fine`, `era` | `rootWide` [Fair:13], `Fleck` [Route:42] | chart bounds for the route gauge blocking | gauge |
| `r0`, `ramp`, `r1`, `mare`, `X`, `Y`, `call` | `gates` [Vows:25], `CutZ` [Vows:21], `GuideB` [Gate:20] | tremendous-branch Save/Score | large-field |
| `fame`, `joinB`, `song`, `oath`, `saga`, `jade` | `bound_δ` [Poet:20], `prism_h` [Vera:32] | `Ind` expansion of `Budget` [Vera:19] difference; covariance of `Budget` under `stanza` | gauge Dress expansion |
| `s`, `height`, `ink`, `lake`, `led`, `apex` | `cost_c` [Culm:45], `ship_t` [Thrush:17], `Hops` [Tul:16] | `Tally` of `shipA` \(=\mathrm{pigment}\,I-\mathrm{pigment}\,K+\mathrm{lush}\), \(\mathrm{lush}=-\mathrm{altar}-\mathrm{invoice}(\mathrm{coatG})\); route \(\mathrm{altar}\): \(\log\langle J_{\rm coarse},T\,J_{\rm fine}\rangle\) with bound; \(\|\mathrm{coatG}\|<1\), \(\|\mathrm{leftN}\|<1\), `IsUnit cloth` | fine–coarse vector overlap + gauge Prides |
| `band`, `hill`, `glow`, `core`, `dyes`, `dark` | `cropsI` [Rye:34] | `Tints`/`Dyes` of `pigment` of the route `Pride` | gauge Pride |

C14-type input: none in this chain. `Interest`/`InterestX` (`M`, `L₀`) are universally quantified request inputs [Spruce:30; API:95]; if the route `Aim`/`Pride` is to carry the physical source sector, its toll/`Lac` bound is C14-type (branch stopped).

## 4. Constants (`w36_check.py` Part C; \(N=8\), \(Z=K_0=2\), \(W=2^8\), \(K_A=1\); inputs \(\log_{10}\) bounds of `shop_inputs/constants_out.json`; \(t_b\) from the upper end of \(d_b\))

| \(b\) | \(\rho_b\) | \(\log_{10}t_b\) | \(\log_{10}C'_8\) | \(\log_{10}y_b\) | \(\log_{10}K_q\) | \(\log_{10}v_b\) | \(\log_{10}C_b\) |
|---|---|---|---|---|---|---|---|
| 1 | \(2^{-10}\) | −42.901 | 72.040 | 347.329 | 297.318 | 900.861 | 1605.755 |
| 3 | 0.002 | −50.284 | 69.549 | 387.528 | 330.938 | 1001.719 | 1787.010 |
| \(3^k\ge9\) | \(5\times10^{-5}\) | −48.365 | 82.365 | 392.853 | 336.171 | 1017.418 | 1813.359 |

`Isle` route entries: \(q=\mathrm{top}=2\), \(\mathrm{tone}=t_b\), \(\mathrm{lot}=C_b\le\max(1,K_A)^3\times\) table.

## 5. Checks (`w36_check.py` Parts A, B; float64)

| check | max deviation |
|---|---|
| \(n=12\), \(S=\mathrm{spinJ}\otimes1_3\), \(\tau(P)=P\) (ranks 6, 6, 6, 8): \(|\tau(P)-P|\), \(|S\bar P-PS|\) | \(8.0\times10^{-16}\) |
| \(\big||c|-1\big|\), \(\big|\|J\|-1\big|\) | \(1.1\times10^{-15}\), \(2.0\times10^{-15}\) |
| \(|S'S'^*-1|\), \(\big||c|^2-|\det S'_{ss}|\big|\), Sea | \(1.7\times10^{-15}\), \(4.4\times10^{-16}\), \(3.3\times10^{-16}\) |
| gauge \(g=1_4\otimes O\): \(|J(gPg^*)-\Gamma(g)J(P)|\) | \(5.0\times10^{-16}\) |
| control, generic \(P\): \(|c|\) | 0.0746, 0.0135, 0 (rank 7), 0.339 |
| \(n=8\): site swap, sign, \((1+\gamma_0\gamma_1)/\sqrt2\)+swap, \((1+\gamma_2\gamma_3)/\sqrt2\), \(\gamma_3\chi\)+swap, \(\gamma_0\chi\): \(|TST^T-S|\), \(\big||c|-1\big|\), \(|J(TPT^*)-\Gamma(T)J(P)|\) | \(2.2\times10^{-16}\), \(1.8\times10^{-15}\), \(1.1\times10^{-15}\) |
| Part B: \(|R\,\mathrm{spinJ}\,R^T-\mathrm{spinJ}|\), \(|RR^*-1|\) | \(2.2\times10^{-16}\) |

## 6. Files

`w36_check.py` (usage `python3 -I w36_check.py ROUTE_DIR [out.json]`; threads 1; seed 20261205), `run_guard.sh` (copy of `R/along_all_levels/run_guard.sh`), `check_out.json`, `log_chk.txt`, `time_chk.txt`. Peak RSS 42.4 MB (42418176 B), 1.27 s.
