# Donor coarse-level gap: operator, field domain, mass, zero modes

Issue #305, route `adjoint_overlap`, C15 row 'coarse-level gaps' (donor domain). Human operator: Li Botao. Author: Claude subagent W25 (Anthropic); host re-check against the pinned blobs (GitHub contents API) of [Me:8], [Gd:35–36], [Vw:27–28], [Pi:56–62], [Hk:44–45], [Gp:3–10], [Fi:9–14], and of the chords (5.4). Proposed for distinct non-Claude review; no gate claimed.

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`, read only by `gh api repos/.../contents/<path>?ref=986dd35e…`; `git hash-object` of every cited local copy equals the blob SHA of the pinned tree (58 files, 0 mismatches). Quoted Lean text of every citation: `/private/tmp/claude-501/s/778581959142/scratchpad/w25/cites.txt` (scratch, not committed). Fetched: `YM/RG/*`, `YM/CF/{Aroma,Brace,Cascade,Cubes,Dial,Drapes,Fir,Fock,Jet,Kennel,Laic,Lattice,Mint,Nacre,Paige,Pastry,Peaks,Pec,Phase,Proa,Rush,Scree,Skye,Spire,Tap,Thera,Tulip,Vale,Vault,Vp929}/*`, `YM/CF/Operator/{Gap,Series}` (748 of 16 523 `.lean`); absence statements below refer to this set.

Tags, `YM/CF/` unless noted: [Lo] Scree/Locus, [Br] Scree/Brief, [Mk] `YM/RG/Masks`, [Bk] `YM/RG/Block`, [Ch] Dial/Cheek, [Me] Tulip/Metro, [Cl] Tulip/Cloud, [Gd] Tulip/Guard, [Ky] Tulip/Key, [Vt] Tulip/Volt, [Vw] Tulip/View, [Ln] Tulip/Lens, [Tg] Tulip/Tag, [Gr] Fir/Graph, [Nv] Fir/Navel, [Mf] Fir/Muff, [Sd] Fir/Side, [Co] Peaks/Coeur, [Cc] Peaks/Call, [Gu] Peaks/Guide, [El] Peaks/Elysian, [Ma] Cascade/May, [Qz] Brace/Quartz, [Fi] Brace/Fish, [Wa] Brace/Ways, [Gs] Paige/Grasp, [Rf] Cubes/Refine, [Fr] Lattice/Frame, [Jt] Lattice/Joint, [Ov] Lattice/Overlap, [Gp] Operator/Gap, [Se] Operator/Series, [Pi] Skye/Pine, [Sn] Skye/Snap, [Ca] Skye/Can, [Hk] Skye/Hark, [Kn] Skye/Knit, [Sp] Vale/Spur, [Mu] Vp929/Canon/Musc, [Dv] Kennel/Dove, [Gl] Phase/Global, [Bd] Phase/Bridges, [Cp] Fock/Compressed, [Li] Fock/Line, [Pa] Fock/Pairs, [Tw] Vp929/Fixed/Tower, [Pv] Vp929/Analysis/Pivot, [Bs] Vp929/Ladder/Base, [Cr] Vp929/Budget/Correction, [Ex] Vp929/Ladder/Exponent, [De] Vp929/Fixed/Delivery, [St] Mint/Stop, [Hz] Laic/Horizons, [Es] Spire/Elys, [Fz] Pec/Fizz. Route, `claude_donor_transfer/`: [cl] `coarse_level_gap.md`, [zm] `zero_mode_obstruction.md`, [BAS] `blocked_art_safe.md`.

## 0. Levels

- `StepData c f`, "One coarse graining step, fine to coarse", \(f=c\cdot L\) [Bk:16–20]. Step [Lo:61–67]: coarse `mid m B`, fine `mid C B`, \(G:\mathrm{Ratio}(\mathrm{mid}\,m\,B)(\mathrm{mid}\,C\,B)\), \(T:\mathrm{StepData}(\mathrm{More}(\mathrm{mid}\,m\,B))(\mathrm{More}(\mathrm{mid}\,C\,B))\);
\[
\texttt{RelayZ.out}:\ \mathrm{denZ}\,R\,P\,A\,V=\int_W|\mathcal F|^{-1}\textstyle\sum_F\mathrm{carrier}\,F\,V\,W\ d\,\mathrm{city}.
\]
- Fermion lattice \(N\); gauge grid \(\mathrm{More}\,N=N\cdot2\); \(\mathrm{links}\,U\,(x,i)=U(\mathrm{node}\,x,i)\,U(\mathrm{node}\,x+\hat i,i)\) [Rf:14–16, 23]. `Pane n = Config group (More n)` [Ca:11]; `Orbit n = Pane n × Ids n` [Sn:8]; `Loom n = Orbit n → Pane n` [Lo:32].
- `Male = {M : Side // Odd M}` [Vw:8]; `firstM = ⟨1⟩`, starting level [Qz:2, 11]; `upMale L M = ⟨L·M⟩` [Co:9]; `Valued.path`: \(|\mathrm{More}(\mathrm{CSide}\,A\,B)|=|\mathrm{More}(\mathrm{CSide}\,m\,B)|\cdot L\), `I.M = upMale L ho J.M`, \(I\) at `CSide m B` (coarse), \(J\) at `CSide A B` (fine) [Ma:26–27]. Level \(k\): \(M_k=L^k\).

## 1. Operator at a coarse level

\[
\mathrm{denZ}\,R\,P\,A\,V=e^{\mathrm{betaL}\,A\,V}\,\mathrm{acts}\big(\mathrm{tank}(P_J(AV))(\mathrm{board}\,V)\big)\big(\mathrm{relV}\,P\,J\,(AV)\big),\qquad P_J(AV):=\mathrm{spar}\,j\,J.M\,(A\,V),\ J=R.J\quad\text{[Lo:45]}\tag{1.1}
\]
`tank A x = (nursery A h).cook x` for `IsStarProjection A` [Lo:46].
\[
\mathrm{betaL}\,L\,W=H_0(W.1)-\mathrm{pigment}\,J.I\,(L\,W)\ \text{[Lo:37]},\qquad \mathrm{pigment}\,W\,x=\mathrm{lexn}(\mathrm{zinger}\,W)\,x\in\mathbb C\ \text{[Fz:34]}.\tag{1.2}
\]
\[
\mathrm{relV}\,P\,M\,V=\mathrm{acts}\big(\exp\mathrm{dg}(\mathrm{capT}(\mathrm{spar}\,j\,M.M\,V)(M.P.\mathrm{den}\,V))\big)(\mathrm{changeM}\,P\,V\,M.M)\ \text{[Lo:41]},\quad \mathrm{capT}\,P\,F=(1-P)FP\ \text{[Dv:44–45]},\tag{1.3}
\]
\(\mathrm{changeM}=e^{-\mathrm{candle}}\,\mathrm{chant}\,m\,B\,j\,M\) [Es:12]; \(\mathrm{coneP}\,j\,M\,U\,x=\mathrm{filled}(\mathrm{spar}\,j\,M\,U)(\mathrm{postC}\,x)\) [Ch:39].
\[
\mathrm{spar}\,j\,M\,U=\mathrm{funde}\,j\,M\,N(\mathrm{profile}\,U),\quad U:\mathrm{Bkg}(\mathrm{More}\,N)\ \text{[Ch:38], [Ln:21], [Tg:9–11]}.\tag{1.4}
\]
\[
\mathrm{funde}\,j\,M\,N\,x=\begin{cases}\mathrm{projector}(\mathrm{dome}\,N\,x),&M=1\\ \mathrm{projector}(\mathrm{art}\,N\,j\,M\,x),&M\ne1\end{cases}\quad\text{[Me:8]}.\tag{1.5}
\]
\(M=1\):
\[
\mathrm{dome}\,N\,x=\gamma_5\Big(-1+\sum_i\mathrm{lawInc}_i\,x\Big),\quad \mathrm{lawInc}_i=1-\tfrac12(T_i+\tilde T_i)+\gamma_i\tfrac12(T_i-\tilde T_i),\ \tilde T_i=\mathrm{pale}(\mathrm{trackM}\,i)\ \text{[Cl:9–10]},\tag{1.6}
\]
\(\mathrm{dome}\,N(\mathrm{profile}\,U)=\mathrm{love}\,N\big((\mathrm{frame}\ \mathrm{matter}\ (\mathrm{links}\,U)\ (\mathrm{anticut}\,N)).H\big)\) [Cl:20].

\(M\ne1\):
\[
\mathrm{art}\,N\,j\,M\,x=R_M(x)+\mathrm{pale}(R_M)(x)-1,\quad R_M=\mathrm{reserveP}\,N\,j\,M=\mathrm{dialW}\,N\,(\mathrm{tub}(\mathrm{bar}\,j\,M))\ \text{[Gd:35–36]},\tag{1.7}
\]
\[
\mathrm{dialW}\,N\,f\,x=|\mathrm{Order}|^{-1}\sum_o\sum_{b,a}\sum_n\mathrm{slider}\,N\,z_n\,o\,b\,a\,(f(z_n)_{ba})\,x\ \text{[Ky:26–27]},
\]
\[
\mathrm{slider}\,z\,o\,b\,a\,c\,x=\sum_i\mathrm{panel}(i,b)(i+z,a)\big((\mathrm{wind}\,i\,z\cdot c)\,\mathrm{track}\,x\,(\mathrm{node}\,i)\,(\mathrm{leap}\,z\,o)\big)\ \text{[Vt:11]}.
\]
\[
\mathrm{bar}\,j\,N\,p=\tfrac12+(\mathrm{shell}-\tfrac12)\gamma_5+\gamma_5\,\mathrm{zen}(\mathrm{skin})\ \text{[Gr:3, 12]},\quad \mathrm{mixL}=N^{-1}\sum_l\mathrm{muff}\,j\,N(p_l)^2\,\mathrm{bGraph}(p_l)\ \text{[Nv:9, 13–15]},\tag{1.8}
\]
\(\mathrm{muff}\,j\,N\,p=(\prod_i\mathrm{plank}\,N\,p_i)^j\), \(\mathrm{muff}\,j\,(LM)\,p=\mathrm{muff}\,j\,L\,(Mp)\,\mathrm{muff}\,j\,M\,p\) [Mf:9, 16]; \(\mathrm{bar}\,j\,1\,(\mathrm{tmap}\,p)=\mathrm{projector}(\mathrm{BZ.atom}\,p).H\) [Sd:13].

Coarse side of a step: \(\mathrm{spar}\,j\,(\mathrm{upMale}\,L\,M)\) at the coarse field [Hz:20, 24];
\[
\mathrm{wh}\,u\,M\,G\,x=\mathrm{lobe}\,G\,u\,(1-\mathrm{hood}\,G)+\mathrm{endorse}\,G\,(\mathrm{skewE}\,j\,(\mathrm{upMale}\,L\,M)\,u\,N\,x.2),\quad \mathrm{foal}\,u\,M\,G\,x=\mathrm{foot}\,g\,(\mathrm{skewE}\,j\,M\,u\,\_\,x.1)\ \text{[Co:11–12]}.\tag{1.9}
\]
Fine–coarse relation:
\[
\texttt{Along}:\ \mathrm{pine}\,\mathrm{lake}=\mathrm{foal},\ \mathrm{lake}\,\mathrm{pine}=\mathrm{wh},\ \mathrm{foal}\,\mathrm{pine}=\mathrm{pine},\ \mathrm{pine}\,\mathrm{wh}=\mathrm{pine},\ \mathrm{foal},\mathrm{wh}\ \text{star projections [El:33–40]};\tag{1.10}
\]
`massive`: \(\mathrm{JointB}\,G\,U\,e\Rightarrow\texttt{Along}\), all \(M\) [El:44]; `Spack.tape`: \(x\in\mathrm{legal}\,G\,d\Rightarrow\mathrm{IsUnit}(\mathrm{cloth}\,j\,M\,G\,x)\) [Dv:31–32], \(\mathrm{cloth}=S\,T\,S+P'\,T\,P'\), \(T=\mathrm{mosaic}\,G\,(\mathrm{tub}(\mathrm{brix}\,j\,L))\,x\) [Cc:15–17].
From (1.10): \(y\in\mathrm{ran\,foal}\Rightarrow y=\mathrm{foal}\,y=\mathrm{pine}\,\mathrm{lake}\,y=\mathrm{pine}(\mathrm{wh}\,\mathrm{lake}\,y)\); \(\mathrm{lake}\,\mathrm{pine}|_{\mathrm{ran\,wh}}=1\) \(\Rightarrow\) \(\mathrm{pine}:\mathrm{ran\,wh}\to\mathrm{ran\,foal}\) bijective, \(\mathrm{rank\,foal}=\mathrm{rank\,wh}\) (derived here).

**Answer 1.** Level \(k\ge1\): the Safe operator is \(\mathcal A_k(AV):=\mathrm{art}\,N_k\,j\,L^k\,(\mathrm{profile}(AV))\), (1.5), (1.7): coarse links \(AV\) of the current level dressing the free \(L^k\)-blocked symbol \(\mathrm{bar}\,j\,L^k\), (1.8). Not (a): Wilson kernel only at \(M=1\), (1.5)–(1.6), [Qz:15]. Not (b): no Schur complement or effective operator of the fine overlap in (1.1)–(1.9); fine operator enters only through (1.10).

## 2. Field domain

\[
\mathrm{Safe}\,A:\ A=A^\dagger,\ \|A\|\le16,\ \tfrac12\le A^2\ \text{[Se:72–75]};\quad \mathrm{Safe}\,A\Rightarrow\mathrm{IsStarProjection}(\mathrm{projector}\,A)\ \text{[Se:158]}.\tag{2.1}
\]
\[
\mathrm{Guard}\,U\,e=\mathrm{PlaqBound}\,\mathrm{firstF}\,U\,e\wedge\mathrm{PlaqBound}\,\mathrm{matter}\,U\,e\ \text{[Rf:62]},\quad \mathrm{PlaqBound}\,R\,U\,\varepsilon:\ \forall x,\,i\ne j:\ \|R(U_{x,ij})-1\|\le\varepsilon\ \text{[Fr:90]}.\tag{2.2}
\]
\[
M=1:\ \mathrm{Guard}\,U\,e,\ 256e\le\tfrac1{60}\Rightarrow\mathrm{Safe}(\mathrm{dome}\,N(\mathrm{profile}\,U))\ \text{[Cl:24–25]},\tag{2.3}
\]
via \(\mathrm{Guard}(\mathrm{links}\,U)(256e)\) [Rf:46–47, 65], \(\mathrm{PlaqBound}\,R\,U\,\tfrac1{60}\Rightarrow\mathrm{Safe}(\mathrm{frame}).H\) [Fr:120], \((1-30e)\le H^2\) [Gp:198–200].
\[
M\ne1:\ \exists e>0,v\ \forall M,N,\ v\le N:\ \mathrm{Guard}\,U\,e\Rightarrow\mathrm{Safe}(\mathrm{art}\,N\,j\,M(\mathrm{profile}\,U))\ \text{[Vw:27–28]};\ e\ \text{not explicit}.\tag{2.4}
\]
`Sparkle N e M j`: continuity, covariance, \(\mathrm{IsStarProjection}(\mathrm{spar}\,j\,M\,U)\) on \(\{\mathrm{Guard}\,U\,e\}\) [Fi:10–13]; `drift_l`: \(\exists e>0,n\ \forall N\ge n\ \forall M\) [Fi:14]; `Grasp.broadness` [Gs:39]. (2.5)

In the step:
\[
\mathrm{flags}_{P.\mathrm{thr}}(y.1)=\emptyset,\ \mathrm{Guard}(A\,y)\,d\Rightarrow\mathrm{denZ}\,X\,U\,A\,y=e^{\mathrm{betaL}}\mathrm{acts}(\mathrm{tank}(\mathrm{spar}\,K.j\,I.M\,(A\,y))\cdots)(\mathrm{changeM}\,U\,(A\,y)\,I.M),\tag{2.6}
\]
projection from `(U.broadness _ g I.M).projection _ e` [Mu:41–42].

`Roof n u d r P` [Pi:56–62]:
\[
\texttt{paid}:\ \forall x,\ \mathrm{Guard}(P\,x)\,d;\qquad \texttt{lamp}:\ \mathrm{Disjoint}(\mathrm{flags}_u V)(\mathrm{win}\,r\,i)\Rightarrow P(V,t)\,i=V\,i;\tag{2.7}
\]
`roofs` [Pi:63]; \(P=\mathrm{sun}\,F\,u\,k\): links with \(\mathrm{soup}(\mathrm{flags}_u)\ne\emptyset\) replaced by `mend` [Sn:10–13]. `Robes`: `rack N g : Loom (mid (N*M) B)`, `roof : Roof _ k roomX n (rack N H)`, `roomX < e`, `tick` [Sp:18–32]; `berth : Roof _ D.k e D.n (D.rack N g)` [Sp:58]; each level Loom of a `Cape` is `J.rack` [Ex:40–41], [De:42, 49–53]. (2.8)

Transfer pair:
\[
\mathrm{carrier}\ni\mathrm{fire}\,G\,R'.J.M\,\big(\mathrm{unionP}(\mathrm{seine}\,G\,F\,q\,d\,(A'W)(AV),\,AV)\big)\ \text{[Lo:62–63]},\quad \texttt{eligible}:\ \mathrm{JointB}\,G\,(\mathrm{seine}(A'W)(AV),AV)\,e\ \text{[Lo:76]},\tag{2.9}
\]
\(\mathrm{JointB}\,G\,U\,e\): \(\mathrm{Guard}\,U.1\,e\) (fine), \(\mathrm{Guard}\,U.2\,e\) (coarse), \(\|U.2(x)-\mathrm{travel}\,U.1\,(\mathrm{embed}\,x.1)(\mathrm{pathL}\,G\,x.2)\|\le e\) [Gu:20, 24–27];
\(\mathrm{seine}=\mathrm{gauge}(\mathrm{foldAt}\,W)^{-1}\mathrm{portU}\), \(\mathrm{portU}\,i=\mathrm{knit}\,q\,d\,(\mathrm{gauge}(\mathrm{foldAt}\,W)\,W\,i)(\mathrm{replica}\,V\,i)\) [Hk:34–35]; \(\mathrm{knit}\,q\,d\,x\,y=\exp(\mathrm{patched}\,q\,d\,(xy^{-1}))\,y\) [Kn:29], \(=x\) if \(x=e^{a}y,\ \|a\|\le d\) [Kn:35];
`smock`: \(\mathrm{Guard}\,V\,u\Rightarrow\mathrm{JointB}\,G\,(\mathrm{seine}\,W\,V,\,V)\,e\ \ \forall W\), \(u=e/128\) [Hk:44–45]; `tick`: \(\forall u,v\): \(\mathrm{JointB}\,H\,(\mathrm{seine}\,u\,(\mathrm{rack}\,v),\mathrm{rack}\,v)\,\mathrm{roomX}\) [Sp:32].

Large fields:
\[
\mathrm{board}\,V=e^{\mathrm{exponentL}\,F+\mathrm{exponentL}\,\mathrm{slip}}\,\mathrm{fueled}\,K\,V\ \text{[Lo:36]},\quad \mathrm{fueled}=\sum_{\text{disjoint covers of }\mathrm{flags}(V)}\prod\mathrm{clamp},\ \ \mathrm{flags}=\emptyset\Rightarrow\mathrm{fueled}=1\ \text{[Lo:11–15]};\tag{2.10}
\]
`ForceB.protect`: \(F\,x\ne0\Rightarrow X.2\subseteq\mathrm{flags}_{p.\mathrm{thr}}\,x.1\) [Br:69]; `Dark`: \(\exists v\): ForceB, \(\sum_{i\ni x}p.\mathrm{mass}(v_i)\le\delta\) [Br:73–75]; \(\mathrm{flags}\,t\,U=\{x:\exists p\ni x,\ t<\mathrm{chord}(U_p)\}\) [Mk:35–37].

Coarsest level: hypothesis \(p_0\) of `interval_choice`: \(\exists u>0\ \forall X,S:\ \mathrm{RoomAt}\,J\,N_0\,x\,X\,S\Rightarrow u\le\|\mathrm{compensated}\,U\,X\,S\|\) [Tw:83–85]; `RoomAt.skin : SkinT X S d` [Bs:37–44]; `SkinT` from `Roof` [St:13–15]; `base_point` [Bs:60]; \(\mathrm{compensated}=e^{-X.v}\,\mathrm{partitionZ}\) [Cr:90]; `paid_points` [Pv:73–78]: scalar complex analysis. Identifier `Tape.lower`: not found in the fetched set. (2.11)

**Answer 2.** Domain: \(\mathrm{Guard}(AV,e)\) on the coarse grid \(\mathrm{More}(N_k)\), \(e\) independent of \(M=L^k\) [Fi:14], [Gs:39]; holds for every \(V\) by (2.7)–(2.8). Fine admissibility of the fine field: not required at coarse levels; the fine member of the transfer pair is `seine`, with JointB from \(\mathrm{Guard}(AV,e/128)\), (2.9). Flags [Mk]: only through `lamp` (\(AV=V\) off \(\mathrm{soup}(\mathrm{flags})\)) and \(K\), (2.10). Outside: fermion objects still at the repaired \(AV\); large-field weight in \(K\) with `Dark`. A fine-Adm-uniform coarse requirement: none found.

Coarse plaquette bound:
\[
\|R((AV)_p)-1\|\le e,\ R\in\{\mathrm{firstF},\mathrm{matter}\},\ p\subset\mathrm{More}(N_k);\quad \|\mathrm{matter}(\mathrm{links}(AV))_p-1\|\le256e\ \text{[Rf:47, 65]};
\]
\(M=1\): \(e\le\tfrac1{15360}\) [Cl:24]; \(M=L^k\ge3\): \(e\) of [Vw:28], [Fi:14], not explicit; transfer: \(\mathrm{Guard}(AV,e/128)\Rightarrow\mathrm{JointB}(e)\) [Hk:45].

## 3. Mass

- dome: Wilson mass \(-1\) fixed [Cl:10]; "Negative-mass Hermitian Wilson matrix" [Gp:4]; "Nothing here is an inverse estimate for the massless Weyl propagator" [Gp:9–10].
- art: no mass parameter [Gd:35–36]; `mass j N p` [Nv:13] = denominator of the free symbol `bar`.
- Conditions used at coarse levels: (2.3)–(2.5), (1.10). No \((D+m)^{-1}\), no mass parameter, no \(m\to0\) limit in (1.1)–(2.11).
- \(v\in\mathbb C\), "regulator chiral phase" [Lo:29], \(H_0=v-\mathrm{inChannels}\) [Lo:35]: scalar.

**Answer 3.** No fermion mass; neither fixed \(m>0\) nor \(m\to0\) uniformity; the gaps are kernel margins \(A^2\ge\tfrac12\), (2.1).

## 4. Zero modes

\[
\mathrm{filled}\,P\,C=\mathrm{lineOp}\,P\,(\mathrm{pairWave}\,C)\ \text{[Cp:59]},\quad \mathrm{lineOp}\,P=\mathrm{quant}\,P\cdot\sum_k\mathrm{chooseK}(|n|,k,\mathrm{tr}\,P)\,\mathrm{selector}_k,\ \mathrm{chooseK}\,N\,k\,j=\delta_{jk}\ (j\le N)\ \text{[Li:12–13, 19]},\tag{4.1}
\]
\(\mathrm{pairWave}\,C=\sum_k(k!)^{-1}\big(\tfrac12\sum_{ij}C_{ij}\,\mathrm{put}_i\mathrm{put}_j\big)^k|0\rangle\) [Pa:13–16] \(\Rightarrow\) \(\mathrm{filled}\,P\,C=\mathrm{quant}(P)\,\Pi_{\mathrm{tr}P}\,\mathrm{pairWave}\,C\): particle number \(=\mathrm{rank}\,P\), no fixed rank.

\(M=1\): `lifting`, "Uniform in volume, any index sector, simultaneous gauge transformations": on \(\mathrm{Joint}\,N\,\delta=\{\mathrm{PlaqBound}\,\mathrm{matter}\,U\,\tfrac1{60},\ \|v_x\|=1,\ \mathrm{Slow}\,U\,v\,\delta\}\): \(\mathrm{Sea}(\mathrm{occP}\,s\,U)(\mathrm{sectionJ}\,s\,U\,v)\), \(\mathrm{filled}(\mathrm{occP}\,s\,U)(\mathrm{Cfield}\,v)\ne0\) [Jt:23–25, 30–33, 37–38, 44]; `overlap_action`: "including at Dirac zeros or exceptional index. No inverse of `plus * P`." [Ov:52–55]. (4.2)

All \(M\): `Cane.rhythm`: \(\mathrm{Guard}\,U\,e,\ \mathrm{Slow}\,U(\mathrm{hook}\,x)p,\ \mathrm{Slow}\,U(\mathrm{hook}\,y)p\Rightarrow e^{F\,U\,x\,y}\,\mathrm{coneP}\,x=\mathrm{coneP}\,y\wedge\mathrm{coneP}\,x\ne0\) [Wa:13–15]; `Grasp.couture`: `Cane` at every \(M\) [Gs:62]; slow \(x\) for every admissible \(U\): `starK` [Wa:36], `ZeroF` [Bd:13], `cue_from` [Bd:21]; `Phase.orbit`: continuous section on \(\{U\mid\mathrm{Guard}\,U\,e\}\), \(\mathrm{IsStarProjection}(\mathrm{lens})\), `Sea` [Gl:90–95], `chain_unit` [Gl:26], "Uses an auxiliary unit field but needs no new fermion species" [Gl:10]; \(\mathrm{spar}\,j\,\mathrm{firstM}\,U=\) Phase `lens` [Qz:15], `chant = sound` [Qz:47]. (4.3)

(2.3)–(2.4) carry no sector hypothesis. Rank matching fine/coarse: (1.10) \(\Rightarrow\) \(\mathrm{rank\,foal}=\mathrm{rank\,wh}\), required only on JointB [El:44]. Search of the fetched set for `index`, `zero mode`, `instanton`, `winding`, `exceptional`: relevant hits only (4.2); no separate index treatment at \(M\ne1\). (4.4)

**Answer 4.** No coarse-level index/zero-mode case split; index enters through \(\mathrm{rank}\,P\) in (4.1) at every level, stated explicitly for \(M=1\) in (4.2); nonvanishing asserted on the whole Guard domain (4.3). Coarse plaquette bound: Answer 2.

## 5. Route

Route [cl:180–182, 222]: \(b=3^j\), \(B=3^{j+1}\),
\[
D^{(b)}_m=1-s_bQ_b(D_m+s_bP_b)^{-1}Q_b^\dagger,\qquad c_{j+1}=\inf_{m\in[0,1]}\lambda_{\min}\big(D^{(b)\dagger}_mD^{(b)}_m+\Pi_j\big):\ \text{type (b), chain from fine }U.\tag{5.1}
\]
Donor counterparts: Safe of \(\mathcal A_k(AV)\) on \(\mathrm{Guard}(AV)\), (2.4); `Along`/`tape` on JointB, (1.10); one step, adjacent levels. No donor counterpart of \(c_{j+1}\) or of \(\inf_m\).

Donor-type domain in route variables, \(V^{(k)}\) = ordered products of fine links [BAS:9] (JointB `follow` term \(=0\)):
\[
\mathcal D_j(\eta_f,\eta_c):=\{U:\ \max_p\|1-U_p\|\le\eta_f,\ \max_P\|1-V^{(k)}_P\|\le\eta_c,\ 1\le k\le j\},\quad \eta_f\le\tfrac1{120},\ \eta_c\ \text{independent of }j.\tag{5.2}
\]
Route result [cl:217, 222]: \(e\le9^{-j}/100\Rightarrow c_{j+1}\ge0.0019\); level-\(k\) face chord \(\le9^ke\le9^{k-j}/100\le\tfrac1{100}\) (\(k\le j\)). Hence
\[
\{e\le9^{-j}/100\}\subset\{\text{level-}k\text{ chord}\le\tfrac1{100},\ k\le j\};\tag{5.3}
\]
stated in the fine variable \(e\) with \(j\)-dependent cap; \(\mathcal D_j(\tfrac1{120},\eta_c)\) admits fine plaquettes up to the Adm cap. Proper subset; not the donor-type domain.

Obstruction family [zm:56, 84, 161, 217]: \(F_{\mu\nu}=2\pi\sigma_{\mu\nu}/784\), \(|\sigma_{\mu\nu}|=1\);
\[
\|1-V^{(k)}_P\|=2|\sin(9^k\pi/784)|:\quad k=0:\ 8.014\cdot10^{-3};\ k=1:\ 0.07211;\ k=2:\ 0.6378;\ k=3:\ 0.4372.\tag{5.4}
\]
\(\Rightarrow U_6\notin\mathcal D_j(\cdot,\eta_c)\) for \(j\ge2\), \(\eta_c<0.6378\).

Open:
- (O1) \(\inf c_{j+1}>0\) on \(\mathcal D_j(\tfrac1{120},\eta_c)\), \(\eta_c\) \(j\)-independent, coarse variables, including \(\inf_m\) (route-side requirement).
- (O2) Lemma 5.4 dimension obstruction [cl:211–212] inside \(\mathcal D_j(\tfrac1{120},\eta_c)\): not settled.
- (O3) Donor evaluates every fermion object at the repaired \(AV\) (2.7) and transfers via `seine` (2.9); a route density at the unrepaired field needs the gap off \(\mathcal D_j\) unless an analogous repair / large-field split is adopted. Not decided here.
- (O4) Absence statements (Answers 2, 4) relative to the fetched set.
