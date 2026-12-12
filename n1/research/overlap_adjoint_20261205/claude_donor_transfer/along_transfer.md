# Donor `Along`/`massive` and the route fine–coarse intertwiner

Issue #305, route `adjoint_overlap`, C15 row 'coarse-level gaps' (donor `Along`/`massive`). Human operator: Li Botao. Author: Claude subagent W27 (Anthropic); host re-check of (3.3) (P-terms and the \((1-P)DG_sQ^\dagger\) cancellation), (3.6)–(3.7) (kernel map, chirality, \(\mathrm{tr}\,\varepsilon=2(n_--n_+)\), \(\mathrm{tr}\,\varepsilon_W\)), (3.9)–(3.10) (by hand), (3.11), (4.1), (4.2) unitarity of \(\mathcal U\); donor lines [El:33–44], [Hb:40–42, 65–68], [Co:9–13], [Tk:11, 29]; independent random-matrix check `host_thA.py`, `host_thA2.py` (kernels of one and of both chiralities, \(s\in\{0.3,0.5,0.6,1,1.5,2\}\), (3.13), (4.1); all residuals \(\le1.5\times10^{-14}\)); replay of `w27_thresholds.py` from [along_transfer/](along_transfer/) (identical output). Proposed for distinct non-Claude review; no gate claimed.

## 0. Sources, tags

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e0c0c930b90b0cd5886fb066ff7126be0`; local copies blob-hash checked by W25 [dcg]. Tags, `YM/CF/`: as W25 [Me] Tulip/Metro, [Tg] Tulip/Tag, [Gr] Fir/Graph, [Co] Peaks/Coeur, [Cc] Peaks/Call, [Gu] Peaks/Guide, [El] Peaks/Elysian, [Se] Operator/Series, [Dv] Kennel/Dove; new: [Hb] Peaks/Harbor, [Sh] Peaks/Shape, [Pl] Peaks/Pall, [Fy] Peaks/Fly, [Op] Peaks/Opening, [Pn] Peaks/Pan, [Or] Peaks/Orange, [Pr] Fir/Prong, [Ed] Fir/Elder, [Mt] Fir/Mountain, [Ec] Fir/Esc, [Cu] Fir/Cue, [Cf] Lattice/Cliff, [Lp] Rush/Loop, [Ar] Rush/Arch, [Kl] Rush/Knoll, [Vh] Vault/Horse, [Pc] Kennel/Porch, [Te] Kennel/Terre, [Ba] Kennel/Balm, [Pe] Pec/Plane, [Du] Laic/Dune, [Pm] Thera/Palm, [Wp] Thera/Warp, [Tk] Thera/Ticket.
Route, `claude_donor_transfer/`: [ca] `centre_anchored_block.md`, [acb] `blocked_art_centre_block.md`, [biva] `blocked_involution_vs_art.md`, [cl] `coarse_level_gap.md`, [dcg] `donor_coarse_gap_domain.md`.
Scripts and outputs, [along_transfer/](along_transfer/): `w27_lattice.py`, `w27_table.py`, `w27_free.py`, `w27_free_sym.py`, `w27_synth.py`, `w27_thresholds.py`, `w27_receipt.py`; outputs `lattice_out_all.json`, `lattice_table.json`, `free_out_13.json`, `free_sym_out.json`, `synth_out.json`, `thresholds_out.json`; logs `log_*.txt`; `receipt.json` (sha256, peak RSS; hashes the scratch versions, the committed scripts differ only in the W24 directory line, which points to [blocked_involution_vs_art/](blocked_involution_vs_art/)); host check `host_thA.py`, `host_thA2.py`, `host_thA*_out.txt`. `w27_lattice.py` needs `ekernel_N48_R24.npz` from `w24_ekernel.py 48 24`.

## 1. Donor

### 1.1 Spaces

\[
\mathrm{Single}\,N=(\mathrm{Site}\,N\times\mathrm{SpinIdx})\times\mathrm{Slot}\ \text{[Tg:9]},\quad \mathrm{St}\,L=\mathrm{Site}\,L\times\mathrm{SpinIdx}\ \text{[Mt:10]},\quad \mathrm{Iota}\,G=(\mathrm{Site}\,N\times\mathrm{St}\,G.\mathrm{count})\times\mathrm{Slot}\ \text{[Gu:57]},
\]
\(G:\mathrm{Ratio}\,N\,P\) (\(N\) coarse, \(P\) fine, \(L=G.\mathrm{count}\)); \(\mathrm{switchG}:\mathrm{Iota}\,G\simeq\mathrm{Single}\,P\), \(=\mathrm{blast}\times\mathrm{id}\) [Gu:58], \(\mathrm{blast}\) via \(\mathrm{isle}:\mathrm{Site}\,N\times\mathrm{Site}\,L\simeq\mathrm{Site}\,P\) [Lp:22], [Ar:49]. \(\mathrm{Coil}\,N\,P=\mathrm{Chin}\,P\times\mathrm{Chin}\,N\) (\(x.1\) fine, \(x.2\) coarse) [Gu:21]; \(\mathrm{unionP}\,U=(\mathrm{profile}\,U.1,\mathrm{profile}\,U.2)\) [Gu:23]. Norm on \(\mathrm{Op}(\mathrm{Iota}\,G)\): L2 operator norm [El:6]. One-particle operators.

### 1.2 Definitions

\[
\mathrm{foot}\,G\,A=A.\mathrm{submatrix}\,\mathrm{switchG}\,\mathrm{switchG}\ \text{[Fy:9]}.\tag{1.1}
\]
\[
R:=\mathrm{rideG}:((x,a),k)\mapsto((x,0,a),k)\ \text{[Pl:9]},\quad \mathrm{en}\,i:\Leftrightarrow\text{block offset }r=0\ \text{[Pl:13]},\quad \mathrm{endorse}\,G\,T\,(i,j)=[\mathrm{en}\,i\wedge\mathrm{en}\,j]\,T(\mathrm{modest}\,i,\mathrm{modest}\,j)\ \text{[Pl:19–20]}\ \Rightarrow\ \mathrm{endorse}\,T=RTR^\dagger.\tag{1.2}
\]
\[
\mathrm{hood}\,G=\mathrm{endorse}\,G\,1=RR^\dagger\ \text{[Sh:11]}=\mathrm{plates}\,N(\mathrm{peb}\,L)\otimes1\ \text{[Sh:12]},\quad \mathrm{peb}=\mathrm{spike}\,1\ \text{[Mt:13–14]}.\tag{1.3}
\]
\[
\mathrm{lobe}\,G\,u=\mathrm{plates}\,N(\mathrm{sA}\,u\,L)\otimes1\ \text{[Sh:10]},\ \mathrm{sA}\,u\,L=\mathrm{stack}(\mathrm{angle}\,u)\ \text{[Ed:9–10]},\ \mathrm{angle}\,u=\mathrm{Aop}\,|\,1-\mathrm{Aop}\ \text{[Pr:10]},\ \mathrm{Aop}=\tfrac12(1+\mathrm{grading})\ \text{[Gr:13]},\ \mathrm{grading}=\mathrm{diag}(1,1,-1,-1)\ \text{[Cf:32]}\ \Rightarrow\ \mathrm{lobe}\,G\,u=\tfrac12(1\pm\gamma_5)\ \text{on every fine site}.\tag{1.4}
\]
\[
\mathrm{skewE}\,j\,M\,u\,N\,x=\mathrm{funde}\,j\,M\,N\,x\,|\,1-\mathrm{funde}\,j\,M\,N\,x\ \text{[Me:9]},\quad \mathrm{funde}=\begin{cases}\mathrm{projector}(\mathrm{dome}\,N\,x)&M=1\\\mathrm{projector}(\mathrm{art}\,N\,j\,M\,x)&M\ne1\end{cases}\ \text{[Me:8]},\quad \mathrm{projector}\,A=\tfrac12\big(1+\tfrac1{16}A\,\mathrm{rsEval}\,A\big)\ \text{[Se:24–26]}.\tag{1.5}
\]
\[
\mathrm{foal}\,j\,u\,M\,G\,x=\mathrm{foot}\,G\,(\mathrm{skewE}\,j\,M\,u\,P\,x.1)\ \text{[Co:11]}.\tag{1.6}
\]
\[
\mathrm{wh}\,j\,L\,u\,M\,G\,x=\mathrm{lobe}\,G\,u\,(1-\mathrm{hood}\,G)+\mathrm{endorse}\,G\,(\mathrm{skewE}\,j\,(L\cdot M)\,u\,N\,x.2)\ \text{[Co:9, 12]}.\tag{1.7}
\]
\[
\mathrm{ticketT}\,T\,u\,M\,G\,x=(T\,M\,G\,x)^{-1}\mathrm{lobe}\,G\,u+(T\,M\,G\,(\mathrm{icec}\,x))^*(1-\mathrm{lobe}\,G\,u)\ \text{[Co:10]}.\tag{1.8}
\]
\[
\mathrm{lake}=\mathrm{wh}\cdot\mathrm{ticketT}\cdot\mathrm{foal}\ \text{[Co:13]},\quad \mathrm{halves}\,u=\mathrm{lake}\,u+\mathrm{lake}\,\neg u\ \text{[Hb:40]},\quad \mathrm{pine}\,u=\mathrm{foal}\,u\cdot(\mathrm{halves}\,u)^{-1}\cdot\mathrm{wh}\,u\ \text{[Hb:42]}.\tag{1.9}
\]
\[
\mathrm{cloth}\,j\,M\,G\,x=STS+P'TP',\ T=\mathrm{mosaic}\,G\,\mathrm{true}\,\mathrm{false}\,(\mathrm{tub}(\mathrm{brix}\,j\,L))\,x,\ S=\mathrm{lobe}\,G\,\mathrm{true},\ P'=\mathrm{lobe}\,G\,\mathrm{false}\ \text{[Cc:15–17]};\quad \mathrm{Thread}\,j=\mathrm{cloth}\,j\ \text{[Vh:12]}.\tag{1.10}
\]
\(\mathrm{brix}=\mathrm{trident}\cdot\mathrm{stackW}\) [Cu:22], \(\mathrm{stackW}=\mathrm{sprig}+\mathrm{returned}(\mathrm{trident})(1-\mathrm{peb})\) [Ec:49], sprig, trident [Ec:10–12]; mosaic [Or:20–21], \(\mathrm{mosaic}\,G\,u\,v\,f\,1=\mathrm{cart}\,N\,f\otimes1\) [Or:49]; \(\mathrm{dip}\,u=\mathrm{mosaic}\,G\,\mathrm{true}\,\mathrm{false}\,(\mathrm{tub}(\mathrm{boards}\,u\,j\,L\,M))\,x\) [Co:14].
\[
\mathrm{Use}\,j\,L\,T:\ \mathrm{Save}\,L\,\mathrm{true}\,\mathrm{false}\,T,\ \ [\mathrm{lobe}\,G\,\mathrm{true},T\,M\,G\,x]=0,\ \ T\,M\,G\,1=\mathrm{cart}(\mathrm{tub}(\mathrm{brix}\,j\,L))\otimes1\ \text{[Cc:10–13]};\quad \mathrm{Use}\,j\,L\,(\mathrm{cloth}\,j)\ \text{[Cc:23]}.\tag{1.11}
\]

### 1.3 `Along`

\[
\texttt{Along}\,j\,L\,ho\,T\,u\,M\,G\,x:\quad (\mathrm{ticketT}\,\neg u)^*\,\mathrm{ticketT}\,u=1,\ \ \mathrm{foal},\ \mathrm{wh}\ \text{star projections},\ \ \mathrm{pine}\,\mathrm{lake}=\mathrm{foal},\ \ \mathrm{lake}\,\mathrm{pine}=\mathrm{wh},\ \ \mathrm{foal}\,\mathrm{pine}=\mathrm{pine},\ \ \mathrm{pine}\,\mathrm{wh}=\mathrm{pine}\quad\text{[El:33–40]}.\tag{1.12}
\]

### 1.4 `massive`

\[
\texttt{massive}\,u:\ \exists e>0\ \exists w\ \forall N\,P\,(G:\mathrm{Ratio}\,N\,P),\ G.\mathrm{count}=L\to w\le N\to\forall M\,(U:\mathrm{Nom}\,N\,P),\ \mathrm{JointB}\,G\,U\,e\to\texttt{Along}\,j\,L\,ho\,T\,u\,M\,G\,(\mathrm{unionP}\,U)\quad\text{[El:44]},\tag{1.13}
\]
hypotheses \(\mathrm{Odd}\,L\), \(\mathrm{Even}\,j\), \(1\le j\), \(\mathrm{Use}\,j\,L\,T\) [El:8, 43].
\[
\mathrm{JointB}\,G\,U\,e:\ \mathrm{Guard}\,U.1\,e,\ \mathrm{Guard}\,U.2\,e,\ \|\mathrm{brand}(U.2\,x)-\mathrm{brand}(\mathrm{travel}\,U.1\,(\mathrm{embed}\,x.1)(\mathrm{pathL}\,G\,x.2))\|\le e\ \text{[Gu:24–27]},\quad \mathrm{pathL}=\mathrm{straight}\,i\,L\ \text{[Gu:12]};
\]
\[
\mathrm{legal}\,G\,e=\{x:\exists U,\ \mathrm{JointB}\,G\,U\,e\wedge\|x-\mathrm{unionP}\,U\|<e\}\ \text{[Gu:29]}.
\]
Proof [El:45–62]:
\[
\texttt{righted}\ \text{[Op:34–45]}:\ \mathrm{Save}\,A,\ \mathrm{Save}\,B,\ A(1)B(1)=1;\ Y:=1-AB,\ Y(1)=0\ \text{[Op:35, 38]}\overset{\texttt{curve}\ \text{[Pn:40]}}\Longrightarrow\|Y(x)\|\le\tfrac12\ \text{on legal}\,G\,m\ \text{[Op:39–40]}\overset{\texttt{driveway},\ \texttt{series}\ \text{[Op:14, 27–33]}}\Longrightarrow(1-Y)^{-1}=\textstyle\sum_nY^n,\ A\cdot B(1-Y)^{-1}=1\ \text{[Op:43–44]}.\tag{1.14}
\]
\[
\texttt{useK}\ \text{[Cc:65–76]}:\ A=T,\ B=\mathrm{mosaic}(\mathrm{tub}\,\mathrm{eix}),\ \mathrm{eix}=\mathrm{brix}^{-1}\ \text{[Cc:51, 66]},\ T(1)B(1)=1\ \text{[Cc:75–76]}\ \Rightarrow\ \exists a>0:\ x\in\mathrm{legal}\,G\,a\Rightarrow\mathrm{IsUnit}(T\,M\,G\,x).\tag{1.15}
\]
\[
\texttt{seller}\ \text{[Hb:45–59]}:\ A=\mathrm{halves},\ B=\mathrm{dip}\,u+\mathrm{dip}\,\neg u\ \text{[Hb:47]};\ \texttt{illumine}\ \text{[Co:51–59]}\ (\texttt{sock}\ \text{[Kl:55]}):\ \mathrm{lake}(1)\mathrm{dip}(1)=\mathrm{wh}(1),\ \mathrm{dip}(1)\mathrm{lake}(1)=\mathrm{foal}(1),\ \mathrm{foal}(1)\mathrm{dip}(1)=\mathrm{dip}(1),\ \mathrm{dip}(1)\mathrm{wh}(1)=\mathrm{dip}(1)
\]
\[
\Rightarrow\ \mathrm{halves}(1)\,(\mathrm{dip}\,u+\mathrm{dip}\,\neg u)(1)=\mathrm{wh}\,u(1)+\mathrm{wh}\,\neg u(1)=1\ \text{[Hb:57–59]}\ \Rightarrow\ \exists b>0:\ x\in\mathrm{legal}\,G\,b\Rightarrow\mathrm{IsUnit}(\mathrm{halves}).\tag{1.16}
\]
\[
\texttt{funde\_q}\ \text{[Me:15–20]}:\ d=\min(e_{\rm painter},\tfrac1{60\cdot256});\ \mathrm{Guard}\,U\,d,\ N\ge v\Rightarrow\mathrm{IsStarProjection}(\mathrm{funde}\,j\,i\,N\,(\mathrm{profile}\,U))\ \forall i.\tag{1.17}
\]
\[
e=\min(b,\min(a,d))\ \text{[El:48]};\ \mathrm{JointB}\,G\,U\,e\overset{\texttt{ambient}\ \text{[El:42]}}\Rightarrow\mathrm{unionP}\,U\in\mathrm{legal}\,G\,a\cap\mathrm{legal}\,G\,b\ \text{[El:51–52]};\ \mathrm{foal}:\ (1.17)\ \text{on }U.1,\ \text{level }M\ \text{[El:54–57]};\ \mathrm{wh}:\ (1.17)\ \text{on }U.2,\ \text{level }L\cdot M,\ \texttt{whirl}\ \text{[Hb:22]}\ \text{[El:58–60]};
\]
\[
\texttt{spruce\_kt}\ \text{[Hb:60–78]}\Rightarrow\text{lowC, baseC, leftC, rightC [El:61]};\quad \texttt{invertT}\ \text{[El:11–32]},\ \mathrm{icec}(\mathrm{unionP}\,U)=\mathrm{unionP}\,U\ \text{[Fy:44]}\Rightarrow\text{bridge [El:62]}.\tag{1.18}
\]
\(a,b\): existential, from `curve` (continuity of the Save/Crown class at \(x=1\) [Pn:11–15, 40]); \(d\): existential \(e_{\rm painter}\) [Me:16]; none explicit; uniform in \(M\) and \(N\ge w\). Estimates: operator norm on \(\mathrm{Op}(\mathrm{Iota}\,G)\), Neumann series, field variable \(x\in\mathrm{legal}\,G\,e\). Crown [Pn:12]: not unpacked here.

### 1.5 Exactness of `Along`

\(K:=\mathrm{halves}\,u\), \(W_u:=\mathrm{ticketT}\,u\); \(\mathrm{wh}\,\neg u=1-\mathrm{wh}\,u\), \(\mathrm{foal}\,\neg u=1-\mathrm{foal}\,u\) [Hb:14–16]:
\[
K=\mathrm{wh}\,W_u\,\mathrm{foal}+(1-\mathrm{wh})\,W_{\neg u}\,(1-\mathrm{foal});\quad \mathrm{wh}\,\mathrm{lake}\,\neg u=0,\ \mathrm{lake}\,\neg u\ \mathrm{foal}=0\ \text{[Hb:65–66]}\ \Rightarrow\ \mathrm{wh}\,K=\mathrm{lake}\,u=K\,\mathrm{foal}\ \text{[Hb:67–68]},
\]
\[
K\ \text{invertible}\Rightarrow K\,\mathrm{foal}\,K^{-1}=\mathrm{wh},\ \ \mathrm{pine}=\mathrm{foal}\,K^{-1}\mathrm{wh}=K^{-1}\mathrm{wh}=\mathrm{foal}\,K^{-1},\ \ \mathrm{pine}\,\mathrm{lake}=K^{-1}\mathrm{wh}\,K\,\mathrm{foal}=\mathrm{foal},\ \ \mathrm{lake}\,\mathrm{pine}=K\,\mathrm{foal}\,K^{-1}\mathrm{wh}=\mathrm{wh}.\tag{1.19}
\]
`Along` = exact algebra given \(\mathrm{IsUnit}\,K\), \(\mathrm{IsUnit}\,T\), star projections; estimates: (1.15)–(1.17) only. \(W_u=W_{\neg u}=1\): \(K=\mathrm{wh}\,\mathrm{foal}+(1-\mathrm{wh})(1-\mathrm{foal})\) (Kato).

### 1.6 `IsUnit(cloth)`

\(K=T\,M\,G\,x\), \(P=\mathrm{lobe}\,u\), \(Q=1-P\), \(PK=KP\) (orients), \(\mathrm{icec}\,x=x\) [El:11–26]:
\[
W=K^{-1}P+K^*Q,\ V=K^{-1}Q+K^*P\ \text{[El:25–26]};\quad V^*W=PK\,K^{-1}P+QK^{-1*}K^*Q=P+Q=1\ \text{[El:29]}\ \Rightarrow\ (\mathrm{ticketT}\,u)^{-1}=(\mathrm{ticketT}\,\neg u)^*.\tag{1.20}
\]
Uses: `Spack.tape`: \(x\in\mathrm{legal}\,G\,d\Rightarrow\mathrm{IsUnit}(\mathrm{cloth}\,j\,M\,G\,x)\) [Dv:32] \(\to\) hypothesis `hz` of `duelX` [Pc:15] \(\to\) `unitedX` [Pc:27] (hypothesis `J` [Tk:11]) \(\to\) only in `titles … J`: \(f(\mathrm{ticketT}\,i)=\mathrm{ticketT}'(r\oplus i)\), lattice-symmetry covariance of ticketT [Tk:29]; `duelX` with `H.tape.tape` at [Te:55], [Pe:29]. `Spack.AlongC` (JointB \(G\,x\,d\Rightarrow\) Along, all \(u\)) [Dv:31], used at [Ba:35], [Du:41]. Objects built on Along + ticketT:
\[
\mathrm{desire}=\mathrm{bentT}(\mathrm{pine},\mathrm{wh},\mathrm{ticketT},C)=\mathrm{pine}\,(\mathrm{wh}\,\mathrm{ticketT})\,C\ \text{[Pm:12], [Wp:22]},\quad \mathrm{creep}=(1+\mathrm{bentT})^{-1}K\ \text{[Wp:23]},\quad \mathrm{fruit}=\mathrm{summit}(\mathrm{patchQ})(\mathrm{traitP}(\mathrm{wh},\mathrm{pine},\mathrm{ticketT},C))\ \text{[Pm:14], [Wp:24]};
\]
`Dusk`: \(\|\mathrm{desire}\|<1\Rightarrow\mathrm{IsUnit}(1+\mathrm{bentT}(\cdots))\) [Dv:47–50]. Statement of `titles`: not fetched.

## 2. Route objects

Adm \(=\{\|1-U_p\|\le\frac1{120}\ \forall p\}\) [ca 9]; \(\eta=\max_p\|1-U_p\|\), \(e=g(\eta)\) [biva 53].
\[
D=\tfrac12(1+\chi\varepsilon),\ \ \varepsilon=\varepsilon^*=\varepsilon^{-1},\ \ \chi D\chi=D^*,\ \ D+D^*=2D^*D;\qquad Q=Q''(U),\ QQ^\dagger=1,\ Q\chi=\chi'Q\ \text{[acb 127, 140]},\ P=Q^\dagger Q.
\]
Schur step, \(s>0\), \(M_s=D+sP\), \(G_s=M_s^{-1}\):
\[
D'_s=1-sQG_sQ^\dagger,\quad D_c:=(1+s)D'_s,\quad \varepsilon':=\chi'(2D_c-1);\qquad s=1:\ D'_1=D'',\ D_c=2D'',\ \varepsilon'=\varepsilon''\ \text{[acb 121–142]};\quad s=s_b=\tfrac2{b-1},\ Q=Q_b:\ D'_{s_b}=D^{(b)}\ \text{[cl 180–182]}.\tag{2.1}
\]
Route foal/wh, \(u=\pm\):
\[
P_f^\pm:=\tfrac12(1\pm\varepsilon),\qquad W^\pm:=Q^\dagger\tfrac12(1\pm\varepsilon')Q+\tfrac12(1\pm\chi)(1-P)=\tfrac12(1\pm\varepsilon_W),\qquad \varepsilon_W:=Q^\dagger\varepsilon'Q+\chi(1-P).\tag{2.2}
\]
Dictionary: \(\mathrm{hood}\leftrightarrow P\); \(\mathrm{endorse}(\cdot)\leftrightarrow Q^\dagger(\cdot)Q\); \(\mathrm{lobe}\,u\leftrightarrow\frac12(1\pm\chi)\); \(\mathrm{foal}\leftrightarrow P_f^\pm\); \(\mathrm{wh}\leftrightarrow W^\pm\); \(\mathrm{halves}\leftrightarrow X_0\) (3.11).
Route JointB: coarse field \(V=\Phi'_3(U)\) = straight 3-path products, follow term \(=0\); \(\max_P\|1-V_P\|\le9\eta\) [acb 32–34]:
\[
\mathrm{JointB}_{\rm route}(\eta):=\{U:\ \max_p\|1-U_p\|\le\eta\}\ \subset\ \{\text{fine Guard }\eta,\ \text{coarse Guard }9\eta,\ \text{follow}=0\}.\tag{2.3}
\]

## 3. Theorem A (exact)

**Theorem A.** \(D\) as in §2, \(Q\) coisometry with \(Q\chi=\chi'Q\), \(s>0\), \(\ker D\cap\ker Q=0\). Then (3.1)–(3.12). On Adm the hypothesis holds for \(Q=Q''\), every \(s>0\) (3.1).

\[
\mathrm{Re}\langle v,M_sv\rangle=\|Dv\|^2+s\|Qv\|^2\ \Rightarrow\ \big[M_s\ \text{invertible}\iff\ker D\cap\ker Q=0\big];\quad \text{Adm}:\ D^*D+P\ge c''>\tfrac1{116}\ \text{[ca 123–125, 152]},\ \|Qv\|^2>\tfrac{4176}{15625}\|v\|^2\ (v\in\ker D)\ \text{[ca 155]}.\tag{3.1}
\]
\[
D\varepsilon=\tfrac12(\varepsilon+\chi)=\chi D;\quad \varepsilon\ker D\subset\ker D,\ \ \varepsilon|_{\ker D}=-\chi|_{\ker D}.\tag{3.2}
\]
(1+s)-GW:
\[
D'_s+D'^*_s-(2+2s)D'^*_sD'_s=-2s+s(1+2s)Q(G_s+G_s^*)Q^\dagger-2s^2(1+s)QG_s^*PG_sQ^\dagger
\]
\[
\overset{1=QG_s^*M_s^*M_sG_sQ^\dagger,\ QG_sQ^\dagger=QG_s^*M_s^*G_sQ^\dagger,\ QG_s^*Q^\dagger=QG_s^*M_sG_sQ^\dagger}{=}QG_s^*\big[-2sM_s^*M_s+s(1+2s)(M_s+M_s^*)-2s^2(1+s)P\big]G_sQ^\dagger
\]
\[
=QG_s^*\big[s(D+D^*-2D^*D)+2s^2\big((1-P)D+D^*(1-P)\big)\big]G_sQ^\dagger=0,\tag{3.3}
\]
\(P\)-terms: \(-2s^3+2s^2(1+2s)-2s^2(1+s)=0\); \((1-P)DG_sQ^\dagger=(1-P)Q^\dagger-s(1-P)PG_sQ^\dagger=0\). \(s=1\): T6 [acb 131–138]; \(m>0\) inequality form: [cl 199].
\[
\Rightarrow D_c+D_c^*=2D_c^*D_c,\ \ \chi'D_c\chi'=D_c^*,\ \ \varepsilon'^*=\varepsilon',\ \ \varepsilon'^2=1,\ \ D_c\varepsilon'=\chi'D_c,\ \ D_c\ \text{normal},\ \ \|D'_s\|\le\tfrac1{1+s}.\tag{3.4}
\]
\[
\mathfrak D:=Q^\dagger D_cQ+1-P=1+sP-s(1+s)PG_sP\ \overset{s=1}=\ 1+P-2PGP;\quad \mathfrak D\varepsilon_W=Q^\dagger D_c\varepsilon'Q+\chi(1-P)=Q^\dagger\chi'D_cQ+\chi(1-P)=\chi\mathfrak D;\quad \varepsilon_W^*=\varepsilon_W,\ \varepsilon_W^2=P+(1-P)=1,\tag{3.5}
\]
cross terms \(=0\) by \(Q(1-P)=0\), \(Q\chi=\chi'Q\); \(\mathfrak D\) normal, \(\|\mathfrak D\|\le1\), \(\ker\mathfrak D=\ker\mathfrak D^*=Q^\dagger\ker D_c\).
Kernel:
\[
v\in\ker D:\ M_sv=sPv\Rightarrow v=sG_sPv\Rightarrow D'_sQv=Qv-Q(sG_sPv)=0;\qquad w\in\ker D'_s,\ v:=sG_sQ^\dagger w:\ Qv=w,\ Dv=sQ^\dagger w-sPv=0;
\]
\[
\Rightarrow\ \ker D_c=Q\ker D,\ \ Q|_{\ker D}\ \text{injective (3.1)},\ \ \chi\ker D\subset\ker D\ \Rightarrow\ n_\pm(D_c)=n_\pm(D).\tag{3.6}
\]
Index: \(D,D_c\) normal, spectrum on \(|\lambda-\frac12|=\frac12\); \(\lambda\notin\{0,1\}\): \(\chi v\) in the \(\bar\lambda\)-eigenspace, \(\langle v,\chi v\rangle=0\); \(\mathrm{tr}\,\chi=\mathrm{tr}\,\chi'=0\):
\[
\mathrm{tr}\,\varepsilon=\mathrm{tr}\,\chi(2D-1)=-(n_+-n_-)+(m_+-m_-)=2(n_--n_+)\overset{(3.6)}=\mathrm{tr}\,\varepsilon',\quad \mathrm{tr}\,\varepsilon_W=\mathrm{tr}\,\varepsilon'+\mathrm{tr}\,\chi-\mathrm{tr}\,\chi'=\mathrm{tr}\,\varepsilon\ \Rightarrow\ \mathrm{rank}\,P_f^\pm=\mathrm{rank}\,W^\pm\tag{3.7}
\]
(\(m_\pm\): \(\lambda=1\) eigenspace).
Intertwiner, \(\Pi_f,\Pi_c\) projectors on \(\ker D,\ker D_c\):
\[
X_0:=\mathfrak D^*D+Q^\dagger\Pi_cQ\Pi_f;\qquad X_0\varepsilon=\mathfrak D^*\chi D-Q^\dagger\Pi_cQ\chi\Pi_f=\varepsilon_W\mathfrak D^*D-Q^\dagger\chi'\Pi_cQ\Pi_f=\varepsilon_W\mathfrak D^*D+Q^\dagger\varepsilon'\Pi_cQ\Pi_f=\varepsilon_WX_0.\tag{3.8}
\]
\(\psi=\psi_0+\psi_1\), \(\psi_0=\Pi_f\psi\); \(Q^\dagger\Pi_cQ\psi_0=P\psi_0\in P\ker D=Q^\dagger\ker D_c=\ker\mathfrak D^*\perp\mathrm{Ran}\,\mathfrak D^*\):
\[
\|X_0\psi\|^2=\|\mathfrak D^*D\psi_1\|^2+\|Q\psi_0\|^2=\|D_c^*QD\psi_1\|^2+\|(1-P)D\psi_1\|^2+\|Q\psi_0\|^2\ \Rightarrow\ \|X_0\|\le1.\tag{3.9}
\]
\(\varphi:=D\psi_1\perp\ker D\), \(\|\varphi\|\ge s_f\|\psi_1\|\); \(a:=\Pi_cQ\varphi\), \(b:=(1-\Pi_c)Q\varphi\); \(s_f,s_c\le1\) smallest nonzero singular values of \(D,D_c\); \(\kappa_0:=\min_{0\ne v\in\ker D}\|Qv\|/\|v\|\) (\(:=1\) if \(\ker D=0\)):
\[
\|\mathfrak D^*\varphi\|^2\ge s_c^2\|b\|^2+\|(1-P)\varphi\|^2\ge s_c^2(\|\varphi\|^2-\|a\|^2);\quad \|a\|=\sup_{w\in P\ker D,\|w\|=1}|\langle(1-\Pi_f)w,\varphi\rangle|\le(1-\kappa_0^2)^{1/2}\|\varphi\|,
\]
\[
\text{since }w=\tfrac{Pv}{\|Pv\|},\ v\in\ker D:\ \|\Pi_fw\|\ge\tfrac{\langle v,Pv\rangle}{\|v\|\|Pv\|}=\tfrac{\|Qv\|}{\|v\|}\ge\kappa_0;\qquad \Rightarrow\ \ \sigma_{\min}(X_0)\ge\kappa_0\,s_f\,s_c>0,\quad \kappa_0^2\ge\max\big(c'',\tfrac{4176}{15625}\big)\ \text{on Adm}.\tag{3.10}
\]
Route `Along`, \(u=\pm\), \(P:=P_f^u\), \(W:=W^u\), \(X_0P=WX_0\) (3.8):
\[
\mathrm{lake}:=WX_0P=X_0P,\ \ \mathrm{halves}:=\mathrm{lake}^++\mathrm{lake}^-=X_0,\ \ \mathrm{pine}:=PX_0^{-1}W=X_0^{-1}W=PX_0^{-1};
\]
\[
\mathrm{pine}\,\mathrm{lake}=PX_0^{-1}X_0P=P,\ \ \mathrm{lake}\,\mathrm{pine}=X_0PX_0^{-1}W=W,\ \ P\,\mathrm{pine}=\mathrm{pine},\ \ \mathrm{pine}\,W=\mathrm{pine};\quad \|\mathrm{lake}\|\le1,\ \ \|\mathrm{pine}\|\le(\kappa_0s_fs_c)^{-1}.\tag{3.11}
\]
Unitary ticket (bridge): \(\varepsilon X_0^*=X_0^*\varepsilon_W\Rightarrow[X_0^*X_0,\varepsilon]=0\);
\[
U_0:=X_0(X_0^*X_0)^{-1/2}:\ U_0^*U_0=1,\ \ U_0\varepsilon=\varepsilon_WU_0;\quad \mathrm{lake}=WU_0P,\ \mathrm{pine}=PU_0^*W,\ \|\mathrm{pine}\|\le1;\ \ \text{locality of }U_0\ \text{controlled by }\sigma_{\min}(X_0)\ \text{(open)}.\tag{3.12}
\]
Levels. \(D\) invertible: \((D'_s)^{-1}=1+sQD^{-1}Q^\dagger\) ([acb 146] at \(s=1\)) \(\Rightarrow D_c^{-1}=(1-t)+tQD^{-1}Q^\dagger\), \(t=\frac s{1+s}\). Steps \((Q,s)\), \((Q_1,s_1)\):
\[
D_{cc}^{-1}=(1-t_1)+t_1Q_1\big[(1-t)+tQD^{-1}Q^\dagger\big]Q_1^\dagger=(1-tt_1)+tt_1(Q_1Q)D^{-1}(Q_1Q)^\dagger\ \Rightarrow\ D_{cc}=\text{one step }(Q_1Q,\ t_{01}=tt_1);\tag{3.13}
\]
singular \(D\): \(D\to D+\mu\), \(\mu\to0\), on the open set where the three resolvents exist. Route: \(t_b=\frac{s_b}{1+s_b}=\frac2{b+1}\) [cl 180]; \((1+s_{3b})D^{(3b)}=\) one step \((Q^{(j)},\,t=\frac{t_{3b}}{t_b}=\frac{b+1}{3b+1})\) on \((1+s_b)D^{(b)}\) (= [cl 191–193] in GW normalization). Hence (3.2)–(3.12) at every level \(b=3^j\) with \((Q_b,s_b)\) under \(\ker D\cap\ker Q_b=0\) (\(\iff\) each step's hypothesis, by (3.6)); \(b=3\): Adm suffices (3.1); \(b\ge9\): fails if \(\dim\ker D>\mathrm{rank}\,P_b\) [cl 211–212], not settled on Adm.

## 4. Theorem B (art step)

\(\Delta:=\varepsilon''-\mathrm{art}_3(\Phi'_3U)\), \(\|\Delta\|\le F(e)\) [biva 29–46]; constants of \(F\): float64, margin \(\times1.01\) [biva 44].
\[
F<1:\ \mathrm{spec}\,\mathrm{art}_3\subset\pm[1-F,1+F]\ \text{[biva 62–64]};\ \varepsilon_{\rm art}:=\mathrm{sgn}\,\mathrm{art}_3,\ \Pi_{\rm art}=\tfrac12(1+\varepsilon_{\rm art}),\ \Pi''=\tfrac12(1+\varepsilon'');
\]
\[
X:=(1-\Pi'')\Pi_{\rm art}:\ X(\mathrm{art}_3+1)=(1-\Pi'')(\mathrm{art}_3-\varepsilon'')\Pi_{\rm art}=-(1-\Pi'')\Delta\Pi_{\rm art},\ \ (\mathrm{art}_3+1)|_{\mathrm{Ran}\Pi_{\rm art}}\ge2-\|\Delta\|\ \Rightarrow\ \|X\|\le\tfrac{\|\Delta\|}{2-\|\Delta\|};
\]
\[
Y:=\Pi''(1-\Pi_{\rm art}):\ Y(1-\mathrm{art}_3)=\Pi''\Delta(1-\Pi_{\rm art})\ \Rightarrow\ \|Y\|\le\tfrac{\|\Delta\|}{2-\|\Delta\|};\qquad \delta_c:=\|\Pi_{\rm art}-\Pi''\|=\max(\|X\|,\|Y\|)\le\frac{\|\Delta\|}{2-\|\Delta\|}\le\frac F{2-F}\ \Big(\le\frac F{2\sqrt{1-F}}\ \text{[biva 68]}\Big).\tag{4.1}
\]
\(\delta_c<1\): Kato/Sz.-Nagy,
\[
Y_c=\Pi_{\rm art}\Pi''+(1-\Pi_{\rm art})(1-\Pi''),\ \ Y_c^*Y_c=Y_cY_c^*=1-(\Pi''-\Pi_{\rm art})^2,\ \ U_c:=Y_c\big(1-(\Pi''-\Pi_{\rm art})^2\big)^{-1/2},\ \ U_c\varepsilon''U_c^*=\varepsilon_{\rm art};
\]
\[
\mathcal U:=Q^\dagger U_cQ+1-P\ \text{unitary},\quad \mathcal U\varepsilon_W\mathcal U^*=Q^\dagger\varepsilon_{\rm art}Q+\chi(1-P)=:\varepsilon_W^{\rm art};\quad X:=\mathcal UX_0:\ X\varepsilon=\varepsilon_W^{\rm art}X,\ \sigma(X)=\sigma(X_0).\tag{4.2}
\]
\(\Rightarrow\) (3.11)–(3.12) with \(W^\pm_{\rm art}=\frac12(1\pm\varepsilon_W^{\rm art})\), same norms; \(\mathrm{tr}\,\varepsilon_{\rm art}=\mathrm{tr}\,\varepsilon''=\mathrm{tr}\,\varepsilon\).
Thresholds (`w27_thresholds.py`, W24 `w24_assemble.py`):

| | \(e\) | \(\eta\) | \(F\) | \(F/(2-F)\) |
|---|---|---|---|---|
| \(F=1\) | \(7.13968\times10^{-5}\) | \(3.56984\times10^{-5}=1/28012.4\) | 1 | 1 |
| \(F=2(\sqrt2-1)\) | \(5.98045\times10^{-5}\) | \(1/33442.2\) | 0.82843 | 0.70711 |
| \(F=\frac23\) | \(4.86365\times10^{-5}\) | \(1/41121.3\) | 0.66667 | 0.5 |
| \(F=\frac12\) | \(3.68795\times10^{-5}\) | \(1/54230.6\) | 0.5 | 0.33333 |
| | \(2\times10^{-5}\) | \(10^{-5}\) | 0.26698 | 0.15405 |

\(\eta\le1/28013\Rightarrow F<1\Rightarrow\) Theorem B. Certified: §3 (exact algebra; Adm hypothesis via rational \(c''\), (3.1)). Float: \(F\), hence the Theorem B threshold.

## 5. Kato intertwiner (ticket \(=1\))

\[
X_K:=WP_f+(1-W)(1-P_f)=\tfrac12(1+\varepsilon_W\varepsilon),\quad X_K^*X_K=1-(P_f-W)^2,\quad \sigma_{\min}(X_K)=(1-\delta^2)^{1/2},\quad \delta:=\|P_f-W\|=\tfrac12\|\varepsilon-\varepsilon_W\|;\tag{5.1}
\]
\(\delta<1\Rightarrow\) (1.19) with \(K=X_K\): \(\mathrm{lake}=X_KP_f\), \(\mathrm{pine}=P_fX_K^{-1}W\), \(\|\mathrm{pine}\|\le(1-\delta^2)^{-1/2}\); unitary ticket \(X_K(1-(P_f-W)^2)^{-1/2}\).
Free field \(U=1\), infinite volume, coarse momentum \(k\), \(b=3\) (81 aliases \(\times\) 4 spins; `w27_free.py`), numerical:
\[
\sup_k\delta(k)=0.885283\ \text{at}\ k=(0.33554,0.33554,0.33554,\pi)\ \Rightarrow\ \sigma_{\min}(X_K)\ge0.46505;\qquad \delta(0)=\tfrac12,\ \ \delta(\pi,0,0,0)=\tfrac{\sqrt3}2,\ \ \delta(\pi,\pi,\pi,\pi)=\tfrac12;\tag{5.2}
\]
grid on \(0\le k_1\le\dots\le k_4\le\pi\), step \(\pi/12\) (1820 points; \(\delta\) invariant under permutations and sign changes of \(k\): \(\max_g|\delta(gk)-\delta(k)|\le2.9\times10^{-15}\), 384 \(g\), 3 random \(k\), `w27_free_sym.py`) + Nelder–Mead from the 5 largest grid points (4 of 5 to 0.8852826).
\[
k=(0,0,0,k_4),\ k_4\in\{0.4,0.2,0.1,0.05,0.025\}:\ s_f\simeq\tfrac{k_4}6,\ s_c\simeq\tfrac{k_4}3,\ \sigma_{\min}(X_0)\simeq s_fs_c\simeq\tfrac{k_4^2}{18};\quad k_4=0.025:\ 3.4724\times10^{-5}\ \text{vs}\ s_fs_c=3.4722\times10^{-5};\ \delta=0.50364.\tag{5.3}
\]
\(\delta(U)<1\) for non-gauge \(U\in\mathrm{Adm}\): not derived (§7).

## 6. Checks

Lattice \(L=(3,3,3,6)\) (fine dim 1944, coarse dim 24), \(s=1\), `w27_lattice.py` \(\to\) `lattice_out_all.json`, `w27_table.py` \(\to\) `lattice_table.json`. Fields: W24 `field()` (hol: with holonomy), \(1^h\) random gauge transform of \(1\), W16 flat field (\(U(x,4)=he^{i\pi\sigma_3/12}h^{-1}\)), abelian flux \((1,1)\) in planes 12, 34, Haar. Adm (\(\eta\le\frac1{120}\)): rows 1–7; flat_kernel+pert \(\eta=0.008506\), flux, Haar outside. res. (3.11) of flat_kernel+pert: rounding \(\times\|\mathrm{pine}\|\). flux: \(\|\Delta\|>1\), \(\delta_c=1\), §4 step undefined.

| field | \(\eta\) | \(c''\) | \(\ker D\to\ker D_c\) \((n_+/n_-)\) | \(\mathrm{tr}\,\varepsilon,\mathrm{tr}\,\varepsilon''\) | \(\kappa_0\) | \(s_f\) | \(s_c\) | \(\sigma_{\min}(X_0)\) | \(\kappa_0s_fs_c\) | \(\|\mathrm{pine}\|\) | res. (3.2)–(3.8) | res. (3.11) | \(\delta\) | \(\sigma_{\min}(X_K)\) | \(\|\Delta\|\) | \(\delta_c\) | \(\frac{\|\Delta\|}{2-\|\Delta\|}\) | res. §4 | \(\mathrm{tr}\,W,\mathrm{tr}\,W_{\rm art}\) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U=1 | 0 | 0.4132 | 0/0 → 0/0 | 0, 0 | — | 0.2588 | 0.5547 | 0.1521 | 0.1436 | 6.575 | 2.3e-14 | 2.2e-14 | 0.7681 | 0.6403 | 7.64e-10 | 3.18e-10 | 3.82e-10 | 2.2e-14 | 972, 972 |
| U=1^h | 9.79e-16 | 0.4132 | 0/0 → 0/0 | 0, 0 | — | 0.2588 | 0.5547 | 0.1521 | 0.1436 | 6.575 | 1.8e-14 | 2.3e-14 | 0.7681 | 0.6403 | 7.64e-10 | 3.18e-10 | 3.82e-10 | 2.5e-14 | 972, 972 |
| hol_eta=1e-5 | 1.00e-05 | 0.4132 | 0/0 → 0/0 | 0, 0 | — | 0.2588 | 0.5547 | 0.1521 | 0.1436 | 6.575 | 2.1e-14 | 2.2e-14 | 0.7698 | 0.6383 | 6.08e-06 | 2.12e-06 | 3.04e-06 | 2.4e-14 | 972, 972 |
| hol_eta=1e-3 | 1.00e-03 | 0.3859 | 0/0 → 0/0 | 0, 0 | — | 0.2588 | 0.5547 | 0.1521 | 0.1436 | 6.575 | 2.1e-14 | 2.5e-14 | 0.8005 | 0.5993 | 0.001173 | 4.85e-04 | 5.87e-04 | 2.2e-14 | 972, 972 |
| near1_eta=8.25e-3 | 0.00825 | 0.413 | 0/0 → 0/0 | 0, 0 | — | 0.2585 | 0.5541 | 0.1518 | 0.1432 | 6.589 | 2.2e-14 | 2.3e-14 | 0.7683 | 0.6401 | 0.01021 | 0.003889 | 0.005131 | 2.5e-14 | 972, 972 |
| hol_eta=8.25e-3 | 0.00825 | 0.3855 | 0/0 → 0/0 | 0, 0 | — | 0.2588 | 0.5547 | 0.1521 | 0.1436 | 6.574 | 2.1e-14 | 2.8e-14 | 0.8042 | 0.5944 | 0.005495 | 0.001977 | 0.002755 | 2.9e-14 | 972, 972 |
| flat_kernel(W16) | 9.11e-16 | 0.25 | 4/4 → 4/4 | 0, 0 | 1 | 0.2588 | 0.5547 | 0.1521 | 0.1436 | 6.575 | 2.2e-14 | 5.4e-14 | 0.866 | 0.5 | 5.63e-08 | 3.18e-10 | 2.81e-08 | 3.6e-14 | 972, 972 |
| flat_kernel+pert(t=1e-3) | 0.008506 | 0.25 | 0/0 → 0/0 | 0, 0 | — | 1.07e-04 | 2.13e-04 | 2.27e-08 | 2.27e-08 | 4.40e+07 | 2.3e-14 | 1.5e-07 | 0.8661 | 0.4999 | 0.01022 | 0.003578 | 0.005138 | 1.6e-07 | 972, 972 |
| flux(1,1) | 1.992 | 0.1056 | 0/2 → 0/2 | 4, 4 | 0.5458 | 0.2588 | 0.5547 | 0.1521 | 0.07836 | 6.575 | 2.5e-14 | 2.3e-14 | 0.9249 | 0.3802 | 1.97 | 1 | — | undef. | 974, — |
| flux(1,1)+pert(t=0.05) | 1.994 | 0.1105 | 0/2 → 0/2 | 4, 4 | 0.5532 | 0.265 | 0.5688 | 0.1599 | 0.08337 | 6.255 | 1.9e-14 | 2.5e-14 | 0.9205 | 0.3908 | 1.974 | 1 | — | undef. | 974, — |
| Haar | 1.998 | 0.7791 | 0/0 → 0/0 | 0, 0 | — | 0.8809 | 0.9994 | 0.8809 | 0.8804 | 1.135 | 2.2e-14 | 1.2e-14 | 0.473 | 0.8811 | 1.393 | 0.5173 | — | 1.2e-14 | 972, 972 |

Synthetic (`w27_synth.py`): random \(\varepsilon\) with \(\mathrm{tr}\,\varepsilon=2\nu\), \(\chi=\mathrm{diag}(\pm1)\), random chirally even coisometry \(Q\):

| \(n,n_c,\nu,s\) | \(\dim\ker D,\ker D_c\) (\(n_+/n_-\)) | \(\mathrm{tr}\,\varepsilon,\mathrm{tr}\,\varepsilon'\) | max res. (3.3)–(3.8), (3.11) | (3.3) with \(4\) for \(2+2s\) | \(\|D'_s\|\), \(\frac1{1+s}\) | \(\kappa_0\) | \(\sigma_{\min}(X_0)\) | \(\kappa_0s_fs_c\) | (3.12) res., \(\|\mathrm{pine}\|\) |
|---|---|---|---|---|---|---|---|---|---|
| 48,12,0,1 | 0,0 | 0, 0 | 1.8e-12 | 1.4e-15 | 0.499384, 0.5 | — | 6.000e-4 | 3.855e-4 | 4.7e-10, 1.000000 |
| 48,12,2,1 | 2,2 (0/2, 0/2) | 4, 4 | 2.7e-14 | 3.7e-15 | 0.5, 0.5 | 0.3718 | 0.05921 | 0.01488 | 4.8e-14, 1.000000 |
| 48,12,−3,1 | 3,3 (3/0, 3/0) | −6, −6 | 1.0e-13 | 6.2e-15 | 0.5, 0.5 | 0.3289 | 0.06519 | 0.01996 | 5.1e-14, 1.000000 |
| 48,12,2,1/3 | 2,2 (0/2, 0/2) | 4, 4 | 1.6e-14 | 0.75 | 0.75, 0.75 | 0.3594 | 0.1031 | 0.03602 | 2.5e-14, 1.000000 |
| 48,12,1,5/2 | 1,1 (0/1, 0/1) | 2, 2 | 4.6e-14 | 0.245 | 0.285714, 0.285714 | 0.5708 | 0.05634 | 0.01935 | 3.6e-14, 1.000000 |
| 96,24,4,7/10 | 4,4 (0/4, 0/4) | 8, 8 | 4.8e-14 | 0.208 | 0.588235, 0.588235 | 0.3654 | 0.05118 | 0.01585 | 4.0e-14, 1.000000 |

(3.13), \(1+\frac1{s_{01}}=(1+\frac1s)(1+\frac1{s_1})\):

| \(n,n_1,n_2,\nu\) | \((s,s_1)\) | \(s_{01}\) | \(\|\text{two steps}-\text{one step}\|\) | \(\dim\ker D,\ \dim\ker D_{cc}\) |
|---|---|---|---|---|
| 96,24,8,0 | (1, 1) | 1/3 | 1.2e-14 | 0, 0 |
| 96,24,8,2 | (1, 1) | 1/3 | 1.2e-14 | 2, 2 |
| 96,24,8,−1 | (1/2, 2) | 2/7 | 6.2e-15 | 1, 1 |
| 96,24,8,2 | (1, 2/3) | 1/4 \(=s_9\) | 8.6e-15 | 2, 2 |

Free (`w27_free.py`, `free_out_13.json`): \(\|\varepsilon''-\varepsilon_{\rm form}\|\le8\times10^{-15}\) (W24 closed form), \(\|D_c+D_c^*-2D_c^*D_c\|\le8\times10^{-15}\), \(\|X_0\varepsilon-\varepsilon_WX_0\|\le4\times10^{-15}\), \(|\sigma_{\min}(X_K)-(1-\delta^2)^{1/2}|\le4\times10^{-15}\) at the 8 detail points.

## 7. Open

- (O1) Volume-uniform conditioning/locality of the route pine: (3.10)–(3.12) controlled by \(\kappa_0s_fs_c\); donor pine \(\in\) Save [Hb:45]. \(X_K\) (5.1): \(\delta(U)<1\) uniformly on Adm for non-gauge \(U\) (flat nontrivial holonomy, near-zero modes) not derived; needs an operator-norm, gauge-covariant bound on \(\|P_f(U)-W(U)\|\); W24 Schur-norm bounds do not give it.
- (O2) Donor JointB with independent coarse field \(U.2\) (follow \(\le e\)): route coarse field is \(\Phi'_3(U)\) (2.3); not done.
- (O3) Theorem B at \(b\ge9\): needs [biva] Theorem 1 for \(\mathrm{art}_b\) vs \(\chi'(2(1+s_b)D^{(b)}-1)\); not done.
- (O4) \(F\) constants float [biva 44]; \(\sup_k\delta=0.885283\) float (grid + local search).
- (O5) `titles` [Tk:29] statement not fetched; Crown [Pn:12] not unpacked.
- (O6) \(\sigma_{\min}(X_0)\ge s_f\min(s_c,\kappa_0)\): holds in every run, not proved; proved: (3.10).
