# Donor `Along` consumers (`Surf`, `Plan`, `Mantle`): extraction and route analogues

Issue #305, route `adjoint_overlap`, C15 rows 'one-step interface' and 'Grassmann/Fock' (consumers of `Along`). Human operator: Li Botao. Author: Claude subagent W32 (Anthropic); host re-check of (2.1)–(2.2) (\(X_K=WP_f+(1-W)(1-P_f)=\tfrac12(1+\varepsilon_W\varepsilon_b)\)), S1, S2 (a)–(f) (graph formula via \(PXP=0\)), the contour and Cauchy–Schwarz steps of S4, (P2)–(P4), (M2)–(M3) (by hand); replay of `w32_check.py` and `w32_locality.py` from [along_consumers/](along_consumers/) (identical `check_out.json`, `locality_out.json`). Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`, local hash-checked copies `c15_map/src/` (696 of the 16523 `.lean` files of `c15_map/tree.txt`). Donor tag = file stem, path `YM/CF/<dir>/<stem>.lean`:
Peaks: Elysian, Coeur, Harbor, Mantle, Pave, Pitch, Age, Pan, Shape, Lintel, Guide, Fly; Proa: Surf, Plan, Lily, Pylon, Uta, Foss, Fro, Yard, Wings; Sedge: Path, Lantern, Revel, Flake, Fleet, Forward, Craft, Plume, Aurum; Thera: Warp, Palm, Ticket; Acorn: Duo, Cedar, Altar, Foil, Lola, Maze, Engels, Reno, Clover, Shod; Spire: Thick, Folly, City; Fock: Semig, Dyad, Quant, Line, Grade; Tulip: Metro, Sill, Tag; Kennel: Dove, Balm, Porch; Paige: Bound, Region, Vacate; Vault: Standing, Horse; Drapes: Camp; Support: Grove; Laic: Dune; Reef: Bronze; Hype: Rona; Vp929/Stage: API.
Route `claude_donor_transfer/`: [at] `along_transfer.md`, [aui] `along_uniform_inverse.md`, [aal] `along_all_levels.md`, [maj] `majorana_fock_and_projector.md`, [bus] `blocked_art_uniform_safe.md`, [BASC] `blocked_art_safe_certified.md`, [BAS] `blocked_art_safe.md`, [biva] `blocked_involution_vs_art.md`, [ca] `centre_anchored_block.md`, [W25] `donor_coarse_gap_domain.md`.
Folder [along_consumers/](along_consumers/): `w32_locality.py`, `w32_check.py` (argument: route folder, hashed only), `run_guard.sh` (copy of [aal] folder), `locality_out.json`, `check_out.json`, `log_loc.txt`, `log_chk.txt`, `time_loc.txt`, `time_chk.txt`.

## 1. `Along`, producers, consumers

\[
\texttt{Along}\,u:\ (\mathrm{ticketT}\,\neg u)^*\mathrm{ticketT}\,u=1,\ \mathrm{foal},\mathrm{wh}\ \text{star proj.},\ \mathrm{pine}\,\mathrm{lake}=\mathrm{foal},\ \mathrm{lake}\,\mathrm{pine}=\mathrm{wh},\ \mathrm{foal}\,\mathrm{pine}=\mathrm{pine},\ \mathrm{pine}\,\mathrm{wh}=\mathrm{pine}\ \ [\text{Elysian:33–40}].\tag{1.1}
\]
`massive` [Elysian:44–62]: `JointB G U e` ⇒ `Along u`; `lead` from `funde_q` on `U.1` only [Elysian:54–57]; `beam` from `funde_q` on `U.2` and `whirl` [Elysian:58–60]; `lowC..rightC` `spruce_kt` [Elysian:61]; `bridge` `invertT` [Elysian:62]. `joined` [Elysian:63–68] = both `u`. `court` [Mantle:46]: `Along u` ⇒ `Clad foal wh (ticketT u) (ticketT ¬u) pine` [Path:11–18].

| call site | producer | `u` | field | clauses used | derived | route |
|---|---|---|---|---|---|---|
| [Surf:35, 39–40] | `massive … true`, `L=1`, `G=idrat` (`G.count=1` by `rfl` [Surf:40]) | true | `unionP (x.val,x.val)` | `lead` | `X x * X x = 0` | S1–S2 proved; `shop` reduced, S3 |
| [Plan:28, 33–36] | `joined` | both | `1` | all, `court` ×2 [Lily:43] | `R i G 1 = 0` | Theorem P, every `b` |
| [Mantle:57, 59] | `joined`, `funde_q` on `U.2` [Mantle:57, 60–62] | both | `unionP U` | all, `court` ×2 [Mantle:53–54] | `Peer` | Theorem M on \(D_b\) |
| [Dove:39] | `joined` → `Spack.AlongC` [Dove:31] | both | `unionP x` | — | — | [W25 (1.10), 62–67] |

`Along` as hypothesis field (no `massive`/`joined` at the site; not analysed here): `Tender.chart` [Bound:17] → `court` [Region:61], [Vacate:27, 29], [Wings:38], [City:30, 32], [Palm:50]; `.chart` [Horse:56], [Ticket:20–21], [Rona:92–95], [Porch:19]; `Spack.AlongC` → [Dune:41], [Bronze:25], [Balm:35–36]; `SpanX` [Standing:18] → `.lead`, `.beam` [Standing:21–22].

## 2. Route objects

\[
P_f=\tfrac12(1+\varepsilon_b),\ \ W=\tfrac12(1+\varepsilon_W),\ \ \varepsilon_W=Q^\dagger\varepsilon_cQ+\chi(1-P),\ \ X_K=WP_f+(1-W)(1-P_f),\ \ \delta_b=\|P_f-W\|\ \ [\text{aal §0}];\quad QQ^\dagger=1,\ Q\chi=\chi'Q,\ P=Q^\dagger Q\ \ [\text{at 126}].\tag{2.1}
\]
Dictionary [at 136]: `hood`↔\(P\), `endorse`↔\(Q^\dagger(\cdot)Q\), `lobe u`↔\(\frac12(1\pm\chi)\), `foal`↔\(P_f\), `wh`↔\(W\), `halves`↔\(X_K\); `ticketT`↔\(1\) (both \(u\)):
\[
X_KP_f=WP_f=WX_K,\ \ X_K(1-P_f)=(1-W)(1-P_f)=(1-W)X_K\ \Rightarrow\ \mathrm{halves}_u=\mathrm{lake}_u+\mathrm{lake}_{\neg u}=X_K\ (\text{both }u),
\]
\[
\mathrm{lake}=X_KP_f,\quad \mathrm{pine}=P_fX_K^{-1}W=X_K^{-1}W=P_fX_K^{-1},\quad \mathrm{pine}_\neg=(1-P_f)X_K^{-1}(1-W)=X_K^{-1}(1-W)=(1-P_f)X_K^{-1}\quad[\text{aal Cor. 3}].\tag{2.2}
\]
Domains, level \(b\in\{1\}\cup\{3^k\}\): \(D_b^{(i)}\) := [aal Thm 1 (i)]; \(D_b\) := [aal Thm 1 (i)–(iii)].
\[
D_b^{(i)}\supset\{\max_P\|1-V_P\|\le3.01\times10^{-7}\}\ (b\ge3,\ \text{certified [bus 180–183]}),\quad D_1^{(i)}=\{\eta_1\le\tfrac1{120}\},\quad D_b\supset\{\eta_b\le\eta_{**}\}\ [\text{aal Thm 2}].\tag{2.3}
\]

## 3. `Surf`: `claimE` → `climb` → `shop`

### 3.1 Extraction

| object | decoded | file:line |
|---|---|---|
| `claimE` | \(\exists c,a,y>0\ \exists d\ \forall e\in(0,c]\ \forall B,m,\ d\le\lvert\mathrm{CSide}\,m\,B\rvert\), \(G=\mathrm{idrat}\), \(\forall i\), \(X(x)=\mathrm{prime}\,j\,K\,M\,i\,G\,(\mathrm{unionP}(x,x))\), \(x:\mathrm{CapX}\,m\,B\,e\): `Plum (newX (soar m B e) (aether N Z e m B) N) (tempo G 1).home (cue false true ∘ X) a y` ∧ \(\forall x,\ X x\,X x=0\) | [Surf:33] |
| `Along` use | `massive … (canUse j L ho) true` at `L=1`; `T := C G rfl … (M i) (x.val,x.val) Y`, `Y := jointly …`; `(tag_g _ T.lead).nil` | [Surf:34–35, 39–40] |
| `prime` | `capT (foal j true (S i) G x) (foot G (K i _ x.1))`, `capT P F = (1-P)*F*P` | [Pylon:22], [Dove:44–45] |
| `foal`, `skewE`, `funde` | `foot g (skewE j M u _ x.1)`; `u ? funde : 1-funde`; `M=1 ? projector dome : projector art` | [Coeur:11], [Metro:8–9] |
| `TagG`, `tag_g`, `nil` | `P*C=0 ∧ C*P=C`; `IsStarProjection P → TagG P ((1-P)*A*P)`; `C*C=0` | [Warp:11, 19, 13] |
| Plum part (no `Along`) | `victoria` on `prism_s.1` = Save `prime` from `cup.2.1` (Save `foal`) and `flowers K H` | [Surf:34, 36, 38], [Uta:21–51], [Pylon:32–35], [Coeur:16, 19] |
| `climb` | `v' : ∀ i, F i * F i = 0` ⇒ `held` (UnitR `dg C`) [Surf:18]; `Drop.seam`, `brass_X` [Surf:19–20]; `peal` [Surf:21]; `earned_t` with `unit_negR … (held …)).exhaust` [Surf:22]; `fumeC` [Surf:23]; conclusion `Carries Z O S a h P (worth·b·exp(3 worth·2 DriftX a h (d+d) (|S|·2d) k))`, `acts (P i) (fruitF v F (x i)) = fruitF v F (y i)` | [Surf:16–26] |
| `fruitF` | `acts (exp (dg (F x))) (v x)` | [Surf:15] |
| `held`, `UnitR`, `nilX` | \(C^2=0\Rightarrow\) `UnitR (dg C)`; `exhaust : nilX A`, `stall i : Commute A (A*pen i-pen i*A)`; `A^k=0`, \(k>\lvert n\rvert\) | [Foss:14–31], [Duo:49–51, 40] |
| `dg`, `pen`, `mix`, `cue` | \(\sum A_{ij}a_i^\dagger a_j\); `pen (false,i)=put i`, `pen (true,i)=takeF i`; \(\sum K_{ij}\,\)`pen i*pen j`; block `(u,v)` | [Semig:12], [Duo:10–12, 21], [Reno:31] |
| `repel`, `unitL` | `UnitR A → exp A*pen i*exp(-A) = pen i + unitL A (pen i)` | [Cedar:82, 11] |
| `fumeC`, `earned_t` | Carries transfer under `UnitR (A x)` and `Drop`; product rule with `nilX (B x)` | [Fro:26], [Altar:10] |
| `Plum`, `Pro`, `Carries` | polymer sum of `Op (I n)`-valued pieces with `Pro` (sumline, reads, cont, `plot : OrderD draw k`), `Ledger`, `hitE`; `Carries` = polymer sum of words in `pen` with `bill = cost·h^len·r` | [Lola:39–40], [Maze:20–26, 54–58] |
| `shop` | `claimE` [55]; `endeavor` [57]; `exhale t b v 1 N` [58]; `climb` with `v' := W` (nil part of `claimE`) [60, 68]; conclusion `Carries (landX N Z S e') (tempo G 1).home S a z A (exp (C*|S|*z^2))` ∧ `acts (A x) (F (x.val false)) = F (x.val true)`, `F y = acts (exp (dg (prime … (unionP (y,y))))) (graft G P y (M i))` | [Surf:54–69] |
| `Castle`, `soar`, `graft` | fields agreeing off `S` (`Agrees`); `rel S x y := Agrees S x.val y.val`; `cartsL (switchG G).symm (changeM P x M)` | [Shod:11], [Thick:11–14], [City:15] |
| use | activity bound for the fermion transport `A` between `fruitF` at two fields agreeing off `S`; consumer of `shop`: none in local copy; path to `Certified` [API:122–141] / `Location.Request` [API:91–106]: not traced | — |

\[
\texttt{Along}.\mathrm{lead}\Rightarrow\mathrm{foal}^2=\mathrm{foal}=\mathrm{foal}^*\overset{\texttt{tag\_g}}\Rightarrow\mathrm{TagG}(\mathrm{foal},\mathrm{prime})\overset{\texttt{nil}}\Rightarrow\mathrm{prime}^2=0\overset{\texttt{held}}\Rightarrow\mathrm{UnitR}(\mathrm{dg\,prime})\overset{\texttt{fumeC},\,\texttt{earned\_t}}\Longrightarrow\texttt{climb}\Rightarrow\texttt{shop}.\tag{3.1}
\]
`shop` constant, `exhale (a,v,t,K,u) := (t,b,v,1,N)` [Surf:58], \(w\) [Surf:44], returned \(p+w\) [Surf:45]:
\[
C=\mathrm{worth}\,N+v\,\mathrm{Fume}(N,t,2b,1)^2+6\,\mathrm{worth}\,N\,\mathrm{DriftX}(t,1,2b,2b,N),\quad t=\min(a,l),
\]
\[
\mathrm{Fume}\,k\,a\,K\,h=\mathrm{worth}\,k^2(e^a+K)h\ [\text{Fro:25}],\quad \mathrm{DriftX}\,a\,h\,v\,c\,k=\mathrm{worth}\,k^2h^2(e^a+v)^2c\ [\text{Engels:12}],\quad \mathrm{worth}\,k=2^k\|\mathrm{mul}_{\mathbb R}\mathbb C\|\ [\text{Maze:27}];\tag{3.2}
\]
\((a,b)\) from `claimE` [Surf:55], \((l,v)\) from `endeavor` [Surf:57].

### 3.2 Route

**Theorem S1.** \(b\in\{1\}\cup\{3^k\}\), \(V\in D_b^{(i)}\), \(A\in\mathrm{Op}(I)\) (\(I\): fine one-particle index set at level \(b\)), \(X:=(1-P_f)AP_f\):
\[
P_fX=0,\quad XP_f=X,\quad X^2=0 .
\]
\[
b\ge3:\ \rho_b(e)\le\tfrac12\Rightarrow\|\mathrm{art}_b^2-1\|\le\tfrac12\ [\text{bus 178}],\ \mathrm{art}_b^*=\mathrm{art}_b;\ \ b=1:\ \eta_1\le\tfrac1{120}\ [\text{aui 11}]\ \Rightarrow\ \varepsilon_b^*=\varepsilon_b,\ \varepsilon_b^2=1\ [\text{aal Thm 1}]\Rightarrow P_f^2=P_f=P_f^*;
\]
\[
P_fX=P_f(1-P_f)AP_f=0,\quad XP_f=(1-P_f)AP_f^2=X,\quad X^2=(XP_f)X=X(P_fX)=0\quad(\texttt{tag\_g},\ \texttt{nil}).
\]
Hypothesis used: (i) only; coarse field, (ii), (iii) not used (donor: `lead` from `U.1` only [Elysian:54–57]).

**Theorem S2.** \(\mathcal F=\ell^2(2^I)\), \(a_i,a_i^\dagger\) [maj 11]; \(X^2=0\), \(\hat A:=d\Gamma(X)=\sum_{ij}X_{ij}a_i^\dagger a_j\):
\[
\text{(a)}\ [\hat A,a_k^\dagger]=a^\dagger(Xe_k),\ \ [\hat A,a_k]=-\textstyle\sum_jX_{kj}a_j;\qquad \text{(b)}\ [\hat A,[\hat A,a_k^\dagger]]=a^\dagger(X^2e_k)=0,\ \ [\hat A,[\hat A,a_k]]=\textstyle\sum_l(X^2)_{kl}a_l=0;
\]
\[
\text{(c)}\ \hat A|\emptyset\rangle=0,\ \hat A^ma_k^\dagger=a_k^\dagger\hat A^m+m\,a^\dagger(Xe_k)\hat A^{m-1}\ \overset{\text{induction on }|s|}\Longrightarrow\ \hat A^m|s\rangle=0\ (m>|s|)\Rightarrow\hat A^m=0\ (m>|I|);
\]
\[
\text{(d)}\ e^{\hat A}Be^{-\hat A}=B+[\hat A,B]:\ e^{\hat A}a_k^\dagger e^{-\hat A}=a^\dagger((1+X)e_k),\ \ e^{\hat A}a_ke^{-\hat A}=\textstyle\sum_j(1-X)_{kj}a_j;\qquad \text{(e)}\ \hat A=\mathrm{mix}(\mathrm{cue\,false\,true}\,X);
\]
\[
\text{(f)}\ e^{\hat A}=\Gamma(1+X);\ \ \Omega_P=a^\dagger(u_1)\cdots a^\dagger(u_r)|\emptyset\rangle\ (u_k\ \text{ONB of Ran}\,P):\ e^{\hat A}\Omega_P=a^\dagger((1+X)u_1)\cdots a^\dagger((1+X)u_r)|\emptyset\rangle,\ \ \|e^{\hat A}\Omega_P\|^2=\det_{\mathrm{Ran}P}(1+X^*X)\ge1 .
\]
(b) = `stall` [Duo:51], (c) = `exhaust` [Duo:50] = `held` [Foss:14–31]; (d) = `repel` [Cedar:82]; (e) = `brass_X` [Foss:33]; (f) = `tallied` [Aurum:46], \(\langle u_k,Xu_l\rangle=\langle u_k,PXu_l\rangle=0\).

**Theorem S3 (reduction of `shop`).** Level \(b\), fields in \(D_b^{(i)}\), \(X(V)=(1-P_f(V))A(V)P_f(V)\): `claimE` nil conjunct and `climb` hypothesis `v'` ⇐ S1; `held`, `brass_X`, `repel` ⇐ S2. Remaining inputs of `shop` (not from `Along`):
\[
\text{(I1)}\ \texttt{Plum}\,(\mathrm{newX}(\mathrm{soar})(\mathrm{aether}\,N\,Z\,e)\,N)\,\mathrm{home}\,(\mathrm{cue\,false\,true}\circ X)\,a\,y;\qquad \text{(I2)}\ \texttt{Carries}\ \text{for}\ A_0,\ \mathrm{acts}(A_0x)(J(x\,\mathrm{false}))=J(x\,\mathrm{true})\ (\texttt{endeavor}\ [\text{Folly:14}]),
\]
\(J\) = route fine reference Fock vector (`graft` [City:15] ↔ \(\Omega_P\), \(\Psi^P_A\) [maj T2.4(d)]). Given (I1), (I2) at level \(b\): `shop` conclusion with \(C\) of (3.2) (`climb`, `exhale`: Fock algebra over \(\mathrm{FC}(I)\) and real inequalities, no further input).

**Theorem S4 (input to (I1): decay and field locality of \(P_f\)).** \(\delta=\frac12\): \(s_\pm=\sqrt{1\pm\delta}\), \(\Gamma=\{|\lambda-c|=c\}\), \(c=\frac{s_-+s_+}2=\frac{1+\sqrt3}{2\sqrt2}\), \(d_\Gamma=s_-=2^{-1/2}\), \(2c/d_\Gamma=1+\sqrt3\) [BASC T5].
\[
\|\mathrm{art}_b^2-1\|\le\tfrac12\Rightarrow\mathrm{spec}\subset\{s_-\le|\lambda|\le s_+\},\ \ \mathrm{dist}(\Gamma,\mathrm{spec})\ge d_\Gamma,\ \ P_f=(2\pi i)^{-1}\textstyle\oint_\Gamma(\lambda-\mathrm{art}_b)^{-1}d\lambda;
\]
\[
\Theta_z\ [\text{BAS Def. 2.3}]:\ \text{average of unitary products, kernel on }(w,w+z);\ f\ 1\text{-Lipschitz in }d_1\Rightarrow\|e^{\kappa f}\Theta_ze^{-\kappa f}-\Theta_z\|\le e^{\kappa|z|_1}-1\Rightarrow\|\mathrm{art}_b^{(\kappa)}-\mathrm{art}_b\|\le N_b(\kappa):=\textstyle\sum_z\|E_b(z)\|(e^{\kappa|z|_1}-1);
\]
\[
\|(\lambda-\mathrm{art}_b^{(\kappa)})^{-1}\|\le(d_\Gamma-N_b(\kappa))^{-1},\ f=d_1(\cdot,y')\ \Rightarrow\ \|P_f(y,y')\|\le\frac{c}{d_\Gamma-N_b(\kappa)}e^{-\kappa d_1(y,y')};
\]
\[
U,V\in D_b^{(i)},\ U=V\ \text{on}\ B(y,r):\ \|(P_f^U-P_f^V)(y,y')\|\le\frac{2c\,S(\kappa/2)\tilde N_b(\kappa/2)}{d_\Gamma(d_\Gamma-N_b(\kappa))}e^{-\kappa r/2},\ \ S(a)=\coth^4\tfrac a2,\ \tilde N_b(a)=\textstyle\sum_z\|E_b(z)\|e^{a|z|_1}\ [\text{BASC 167–176}];
\]
\[
b=3^k\ge9:\ \textstyle\sum_z\|E_b(z)\|^2e^{2\eta|z|_1}\le32M^2,\ \eta=0.3,\ M=2.4\ [\text{bus Lemma P, T7}];\ \sum_{z\in\mathbb Z^4}e^{-2a|z|_1}=\coth^4a,\ \text{Cauchy–Schwarz}:
\]
\[
N_b(\kappa)\le\sqrt{32}M\big(\coth^4(\eta-\kappa)-2\coth^4(\eta-\tfrac\kappa2)+\coth^4\eta\big)^{1/2},\qquad \tilde N_b(a)\le\sqrt{32}M\coth^2(\eta-a).
\]
Constants (`w32_locality.py`, `mpmath.iv` 60 digits):

| level | domain | \(\|P_f(y,y')\|\le\) | field locality \(\le\) | source |
|---|---|---|---|---|
| \(b=1\) | \(\eta_1\le\frac1{120}\) | \(1.17992\,e^{-0.05d_1}\); \(1.52022\,e^{-0.1d_1}\) | — | \(P_f^\rho=\frac12(1+S^\rho)\), \(\|S^\rho-S\|\le\sigma(\kappa)\), \(\beta_\kappa=4(e^\kappa-1)<a\), \(a\ge0.707109\) [biva Lemma 6 (ii)], [aui (5.2)] |
| \(b=3\) | \(D_3^{(i)}\) | \((1+\sqrt3)\,e^{-0.02d_1}\) | \(9.56\times10^{10}e^{-0.01r}\) | [BASC T5] (\(N(0.02)\le0.350773\)) |
| \(b=3^k\ge9\) | \(D_b^{(i)}\) | \(2.65899\,e^{-3\times10^{-4}d_1}\) | \(3.8063\times10^{19}e^{-1.5\times10^{-4}r}\) | \(N_b(3\times10^{-4})\le0.343838<d_\Gamma/2=0.353553\); \(\kappa_*=3.0846\times10^{-4}\) (\(N_b=d_\Gamma/2\)); \(\tilde N_b(1.5\times10^{-4})\le160.132\) |

Status of (I1) at level \(b\): S4 = decay/locality input; `OrderD` jets of order \(N\) in the draw `aether` [Thick:16] and the `Ledger`/`hitE` packaging (`victoria` [Uta:21–51], `Crown` [Camp:39]): not derived. (I2): not derived. Majorana identification of \(J\) with \(\Omega_{P_f}\): \(\tau(P_f)=P_f\) needed [maj T2.4(c)]; \(b=1\) [maj T2.1]; \(b\ge3\) not verified [maj T2.5].

## 4. `Plan`: `tremendous`

### 4.1 Extraction

| object | decoded | file:line |
|---|---|---|
| `tremendous` | \(\exists C>0\ \forall L\) odd, `K` Lively, `K i n 1 = 0`, `S`: \(\exists a,e>0\ \exists k\), `Score L (liftD L t j K S v D) true false a (C*followV D L) m k e` | [Plan:17] |
| `liftD` | `grapple D (S i) G x * treeF L ho j K S v (grass j S v) i G x` | [Plan:12] |
| `treeF`, `Fresco`, `sees`, `coldY`, `grass`, `sprig` | `star (Fresco … v v A i G (icec x)) * hood G`; `sprig w (wh true) * (sees v * A)`; `v ? star(1+prism(icec x))*coldY false : (1-prism x)*coldY true`; `ticketT v`; `sprig v (foal true)`; `b ? Q : 1-Q` | [Lily:11–15], [Yard:17] |
| `optical` | `grapple D * (pine u * hood G)` | [Pave:45] |
| `R` | `liftD − optical`, `Save L true false` (`vitalC`, `grapple_f`, `pine_funds`, `hood_tag`) | [Plan:22–27], [Lily:29], [Lintel:32], [Shape:24] |
| `Along` use | `joined` → `C'` at `x = unionP 1 = 1` [Plan:32], `JointB G 1 c'` [Plan:33–35], `mab … hv` [Plan:36] | [Plan:28, 31–36] |
| `mab` | `(∀ u, Along … u (S k) G 1)` ⇒ `treeF … (grass v) k G 1 = pine v (S k) G 1 * hood G`; `pris_z` (`prime 1 = 0` from `K i n 1 = 0` [Pylon:26]); `court` ×2, `foil_neg`, `wh_neg`; `Clad.sprint` (v=false), `Clad.cave` (v=true) | [Lily:38–46], [Pylon:30], [Path:35, 47] |
| `hz`, `weighted` | `R i G 1 = 0`; `Tax` + vanishing at `1` ⇒ `Score` with rate `followV D L` | [Plan:31–37], [Age:11] |
| `Scale`, `Scroll`, sum | `Score (optical) (C*followV D L)`; `Score R + Score W = Score liftD` | [Pave:53], [Plan:19, 40–43] |
| `followV`, `Score` | \(\sqrt L/L^{\lvert D\rvert+2}\); `Street` bound on `badge (legal G e)` | [Pitch:10], [Age:10] |
| use | `Score` of `liftD` with rate \(C\sqrt L/L^{\lvert D\rvert+2}\); consumer of `tremendous`: none in local copy; path to `Certified`/`Location.Request`: not traced | — |

\[
\forall u\ \texttt{Along}(u,G,1)\overset{\texttt{court}}\Rightarrow\mathrm{Clad}_u,\mathrm{Clad}_{\neg u}\overset{\texttt{cave},\,\texttt{sprint}}\Longrightarrow\mathrm{treeF}(1)=\mathrm{pine}_v(1)\,\mathrm{hood}\Rightarrow R(1)=0\overset{\texttt{weighted}}\Rightarrow\mathrm{Score}(R,\mathrm{followV})\overset{+\texttt{Scale}}\Rightarrow\mathrm{Score}(\mathrm{liftD},C\,\mathrm{followV}).\tag{4.1}
\]

### 4.2 Route

**Theorem P.** Every \(b\in\{1,3,9,\dots\}\cup\{\infty\}\), \(V=1\) (\(V'=\Phi'_3(1)=1\)), every \(A\) with \(A(1)=0\):
\[
\text{(P1)}\ \varepsilon_b(1)=\mathrm{art}_b(1),\ \varepsilon_c(1)=\mathrm{art}_{3b}(1),\ c^2=1\ [\text{aal (2.3)}]\ (b=1:\ 1\in\mathrm{Adm}\ [\text{aui 11}])\Rightarrow P_f(1),W(1)\ \text{star proj.};\ \ X_K(1)\ \text{invertible [aal Lemma F]}\Rightarrow(2.2)\ \text{at }V=1;
\]
\[
\text{(P2)}\ \mathrm{Clad}(P_f,W,1,1,\mathrm{pine}):\ 1\cdot1=1,\ \ \mathrm{pine}\,W\,P_f=P_fX_K^{-1}X_KP_f=P_f,\ \ WP_f\,\mathrm{pine}=WX_KX_K^{-1}W=W,\ \ P_f\,\mathrm{pine}=\mathrm{pine},\ \ \mathrm{pine}\,W=\mathrm{pine};
\]
\[
\mathrm{Clad}(1-P_f,1-W,1,1,\mathrm{pine}_\neg):\ \text{same chain with }(1-W)(1-P_f)=X_K(1-P_f)=(1-W)X_K;
\]
\[
\text{(P3)}\ \mathrm{prime}(1)=(1-P_f)A(1)P_f=0\Rightarrow\mathrm{prism}(1)=\mathrm{laneP}(W,1,\mathrm{pine})=(1-W)\,\mathrm{pine}=:L_1\quad(\texttt{pris\_z});
\]
\[
\text{(P4)}\ \texttt{cave}:\ W(1+L_1^*)\,1\,P_f=\mathrm{pine}^*,\qquad \texttt{sprint}:\ (1-W)(1-L_1)\,1\,(1-P_f)=\mathrm{pine}_\neg^*\quad(\mathrm{Op}(n)\ \text{algebra, any finite }n);
\]
\[
\Rightarrow\ \mathrm{treeF}_v(1)=\mathrm{pine}_v(1)\,P\ (v=\mathrm{true},\mathrm{false})\ \Rightarrow\ R(1)=\mathrm{grapple}(1)\big(\mathrm{treeF}_v(1)-\mathrm{pine}_v(1)P\big)=0 .
\]
Route `Score` of `liftD`: reduced to `Save`/`Tax` of \(R\) at level \(b\) (not from `Along`; same class as (I1)).

## 5. `Mantle`: `flagged`

### 5.1 Extraction

| object | decoded | file:line |
|---|---|---|
| `flagged` | \(\exists e>0\ \exists k\ \forall G\) (`G.count=L`, \(k\le N\)) \(\forall M,U\), `JointB G U e` ⇒ `Peer G j L ho T u M (unionP U)` | [Mantle:56–62] |
| `Along` use | `joined` [57]; `funde_q` on `U.2` ⇒ `IsStarProjection (skewE j (upMale L ho M) u N x.2)` [57, 60–62] | [Mantle:57–62] |
| `reaches` | `court u`, `court ¬u` (`foil_neg`, `wh_neg`) → `lantern _ _ (reefS_deck ..) hp (pierce ..)` | [Mantle:51–54] |
| `Peer` | `∀ p q, Sea foal p → Sea (skewE coarse) q → Projects (patchQ G) (reefS G u) p q wh foal (ticketT u) (ticketT ¬u) (pine u) (pine ¬u)` | [Mantle:48–50] |
| `Projects` | `skyGlow (hoist f s q) W p ≠ 0` ∧ `∀ l, pailL f s (acts (quant W) (acts (rollC (cry Q) l) p)) = skyGlow (hoist f s q) W p • acts (exp (dg (summit f (laneP B W K)))) (((claps l).map (invest (fun i => clair f i K Y) q (chordP Q B W V K Y))).sum)` | [Lantern:12–14] |
| `lantern` | `⟨shines … (stageUp …), perch …⟩` | [Lantern:16–17], [Path:91], [Fleet:46], [Forward:31] |
| `patchQ`, `lows`, `hood`, `reefS`, `Deck` | `rideG`; `univ.map f`; `cutM (lows f)`; `{i ∉ lows f, lobe u i i = 1}`; `Disjoint (lows f) s` | [Mantle:18, 30, 32, 34], [Revel:29, 56] |
| `pierce`, `addS`, `desk` | `wh = addS f (reefS u) (skewE …)`; `cutM s + desk f B`; `B` on `lows f` | [Mantle:45], [Revel:59, 40] |
| `Sea`, `quant`, `skyGlow` | `lineOp P p = p ∧ ‖p‖ = 1` (Slater of Ran `P`); \(\Gamma(A)\); \(\langle q,\Gamma(W)p\rangle\) | [Line:79], [Quant:15], [Path:85] |
| `hoist`, `pailL`, `summit` | coarse→fine Fock embedding; `hoist*`; `A.submatrix f f` | [Flake:29–33, 80], [Revel:77] |
| `cry`, `rollC` | `i.1 ? hideF Q i.2 : seekF Q i.2`, `hideF P = prong takeF (cc P)`, `seekF P = prong put (1-P)`; word product | [Craft:26–27], [Dyad:85–86], [Plume:33] |
| use | exact Fock fine→coarse identity with external word `l`; consumer of `flagged`/`Peer`: none in local copy; path to `Certified`/`Location.Request`: not traced | [Lantern:2] |

\[
\texttt{joined}\Rightarrow\forall u\ \texttt{Along};\ \ \texttt{funde\_q}(U.2)\Rightarrow\mathrm{skewE}_{\rm coarse}\ \text{star proj.};\ \ \texttt{court}\times2,\ \texttt{pierce},\ \texttt{reefS\_deck}\overset{\texttt{lantern}}\Longrightarrow\mathrm{Peer}.\tag{5.1}
\]

### 5.2 Route

**Theorem M.** Level \(b\), \(V\in D_b\), \(V'=\Phi'_3(V)\), \(u\in\{\mathrm{true},\mathrm{false}\}\), \(\Pi_c^u=\frac12(1\pm\varepsilon_c)\), \(W_u=Q^\dagger\Pi_c^uQ+\frac12(1\pm\chi)(1-P)\), \(P_f^u\in\{P_f,1-P_f\}\).
\[
\text{(M1)}\ QQ^\dagger=1,\ Q\chi=\chi'Q\ [\text{at 126}],\ Q\ \text{block-local [ca D2]}\Rightarrow P\chi=\chi P,\ P\ \text{block-diagonal},\ \mathrm{tr}_X(\chi P)=\mathrm{tr}_X\chi'=0;
\]
\[
\text{(M2)}\ f:m\hookrightarrow n,\ s_u\subset n\setminus f(m),\ \text{per block }|f(m)|=\dim_X\mathrm{coarse},\ |s_u|=\dim_X\mathrm{Ran}\tfrac12(1\pm\chi)(1-P);\ U\ \text{unitary, block-diagonal}:\ Ue_{f(k)}=Q^\dagger e_k,\ \{Ue_i\}_{i\in s_u}\ \text{ONB of Ran}\tfrac12(1\pm\chi)(1-P);
\]
\[
\text{(M3)}\ U^*PU=\mathrm{cutM}(f(m)),\quad U^*\chi U=\mathrm{lobe\,true}-\mathrm{lobe\,false},\quad U^*W_uU=\mathrm{cutM}(s_u)+\mathrm{desk}\,f\,(\Pi_c^u),\quad \mathrm{Deck}\,f\,s_u;
\]
\[
\langle Ue_{f(k)},W_uUe_{f(l)}\rangle=\langle e_k,QQ^\dagger\Pi_c^uQQ^\dagger e_l\rangle=(\Pi_c^u)_{kl},\quad Q^\dagger\Pi_c^uQ(1-P)=0,\quad \tfrac12(1\pm\chi)(1-P)Ue_i=Ue_i\ (i\in s_u),\ =0\ (i\notin s_u);
\]
\[
\text{(M4)}\ \tilde P_f=U^*P_f^uU,\ \tilde W=U^*W_uU:\ \mathrm{Clad}(\tilde P_f,\tilde W,1,1,U^*\mathrm{pine}_uU),\ \mathrm{Clad}(1-\tilde P_f,1-\tilde W,1,1,U^*\mathrm{pine}_{\neg u}U)\ (\text{P2, conjugation invariant});\ \Pi_c^u\ \text{star proj. ((ii))};
\]
\[
\text{(M5)}\ \texttt{lantern}\Rightarrow\forall p\in\mathrm{Sea}(\tilde P_f),\ q\in\mathrm{Sea}(\Pi_c^u):\ \mathrm{Projects}\,f\,s_u\,p\,q\,\tilde W\,\tilde P_f\,1\,1\,(U^*\mathrm{pine}_uU)\,(U^*\mathrm{pine}_{\neg u}U);
\]
\[
\text{(M6)}\ \Gamma(U)a^\dagger(\varphi)\Gamma(U)^*=a^\dagger(U\varphi)\Rightarrow\Gamma(U)\Gamma(A)\Gamma(U)^*=\Gamma(UAU^*),\ \Gamma(U)d\Gamma(A)\Gamma(U)^*=d\Gamma(UAU^*),\ \mathrm{Sea}(\tilde P)p\Leftrightarrow\mathrm{Sea}(P)(\Gamma(U)p);
\]
route form: \(p\mapsto\Gamma(U)p\) (Slater of \(\mathrm{Ran}\,P_f^u\)), \(\mathrm{hoist}\mapsto\Gamma(U)\circ\mathrm{hoist}\) (Slater of \(\mathrm{Ran}\,W_u\), `stageUp`), letters `cry` \(\tilde P_f\) \(i\) \(\mapsto\) `seekF`/`hideF` of \(P_f^u\) at \(Ue_i\); words in standard letters by multilinearity.
\[
\text{(M7)}\ \mathrm{ticket}=1:\ \Gamma(1)=1,\ \ \mathrm{skyGlow}(\mathrm{hoist}\,q,1,p)=\langle\mathrm{hoist}\,q,p\rangle,\ \ \mathrm{summit}\,f\,(\mathrm{laneP}(\tilde W,1,\tilde{\mathrm{pine}}))=f^*\big((1-\tilde W)\tilde{\mathrm{pine}}\big)f .
\]
Caveats: (M-a) donor `JointB G U e`: independent coarse field `U.2`, `follow` bound [Guide:24–27]; Theorem M: \(V'=\Phi'_3(V)\) only [aal O5]. (M-b) \(U\) block-diagonal, not site-diagonal: fine-site locality of transported words not addressed. (M-c) Majorana draws (\(N=C\,\mathrm{chir}\)) need \(\tau(P_f)=P_f\), \(\tau(\Pi_c)=\Pi_c\) [maj T2.4(c)]: \(b=1\) [maj T2.1]; \(b\ge3\) not verified [maj T2.5].

## 6. `Dove`

[Dove:39]: `joined` → `Spack.AlongC` [Dove:31] (`Spack` [Dove:24–32]) in `peach` [Dove:34–43]; route: [W25 (1.10), 62–67] (`Along` ⇒ `pine : Ran wh → Ran foal` bijective, `rank foal = rank wh`).

## 7. Undecoded, open

Undecoded donor objects (definition not in local copy, or located and not unpacked): `jointly` [Surf:39] (role from type: `Guard` ⇒ `JointB G (x,x) c`), `idrat` [Surf:33] (`count = 1` by `rfl` [Surf:40]), `Skin` [Thick:10], `Agrees` [Thick:14], `Jet.TransK` [Thick:16], `OrderD` [Maze:26], `Grove` [Grove:17], `Crown`/`Suite` [Camp:39], `Solo` [Tag:29], `endeavor` [Folly:14] (internals), `victoria` [Uta:21–51] (internals), `prong` [Dyad:85–86], `claps` [Plume:26], `invest` [Plume:38], `clair` [Forward:14], `chordP` [Craft:55], `perch` [Forward:31] (internals).

- (O1) (I1) at level \(b\): `OrderD` jets of order \(N\) and `Ledger`/`hitE` packaging of `cue false true ∘ X` from S4.
- (O2) (I2) base transport of the route reference vector.
- (O3) \(\tau(P_f)=P_f\), \(\tau(\Pi_c)=\Pi_c\) at \(b\ge3\).
- (O4) donor `JointB` with independent coarse field [aal O5].
- (O5) consumers of `shop`, `tremendous`, `flagged`, `Peer`: none in the local 696-file subset; repo-wide search needed; path to `Certified` [API:122–141] / `Location.Request` [API:91–106] not traced.
- (O6) `Along` hypothesis-field sites of §1 (`Tender.chart`, `Spack.AlongC`, `SpanX`) not analysed.

## 8. Checks

| script | check | max deviation |
|---|---|---|
| `w32_check.py` (A), \(n=12\), \(\delta=0.594\) | (2.2), Clad fields ×2, `cave`, `sprint` (Theorem P) | \(1.1\times10^{-15}\) |
| `w32_check.py` (B), \(\lvert I\rvert=6\) | S1; S2 (a)–(f) incl. \(\hat A^{\lvert I\rvert+1}\), \(\hat A^{\mathrm{rank}P+1}\), \(e^{\hat A}=\Gamma(1+X)\), graph formula (\(\det=204.70\)) | \(5.7\times10^{-14}\) |
| `w32_check.py` (C), 2 blocks × 2 sites × 4 spins | (M1)–(M3), both \(u\); \(U\) block-diagonal (off-block \(0\)), `Deck` | \(6.7\times10^{-16}\) |
| `w32_locality.py` | S4 constants (interval) | — |

Peak RSS (`/usr/bin/time -l`, `run_guard.sh`, threads 1): `w32_locality.py` 24.9 MB, `w32_check.py` 37.7 MB. `w32_check.py`: spurious numpy 2.2.6/Accelerate matmul RuntimeWarnings in `time_chk.txt`; all arrays finite (asserted).
