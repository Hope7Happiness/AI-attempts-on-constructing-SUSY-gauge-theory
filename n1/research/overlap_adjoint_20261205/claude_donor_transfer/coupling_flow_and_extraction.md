# Coupling flow and operator extraction: donor screening and its adjoint-Majorana transfer

Issue #305, route `adjoint_overlap`, C15 transfer rows "coupling flow" and "operator extraction". Human operator: Li Botao. Author: Claude subagent W8 (Anthropic); host re-derivation of the group factors (SU(5): \(C_{A,d}=50\), \(T_d=5,15,5\), sum 60; SU(2): \(C_{A,d}=8\), \(T_d(\mathrm{adj})=8\)). Proposed for distinct non-Claude review; no gate claimed.

## 0. Setting

Donor colour metric \(\langle X,Y\rangle=-\tfrac1{d_0}\mathrm{tr}(XY)\) [`YM/Gauge/Colors.lean`:7,71–72], plaquette price \(1-\mathrm{Re\,tr}\,u/d_0\) [`YM/Gauge/MatrixGroup.lean`:119]; \(B=2d_0/g^2\);
\[
T_d(R)=-\mathrm{tr}_RX^2=2d_0\,T(R),\qquad C_{A,d}=2d_0C_A=2d_0^2\quad[\texttt{Colors}:179\text{–}184;\ \texttt{Casimir}:140\text{–}141].
\]
Tags (donor `OpenAI-chiral-20261115@986dd35e`): [Pa] `YM/CF/Vale/Palm.lean`, [Do] `Vale/Dose.lean`, [Oa] `Vale/Oak.lean`, [In] `Vale/Inca.lean`, [Ee] `YM/CF/Cascade/Eel.lean`, [Ma] `Cascade/May.lean`, [Pe] `Cascade/Pear.lean`, [Li] `Cascade/Linen.lean`, [Ca] `YM/CF/Thera/Cal.lean`, [An] `YM/CF/Matter/Anomaly.lean`, [Ix] `Matter/Indices.lean`, [Rp] `Matter/Rep.lean`, [Ms] `Matter/Mass.lean`, [Pl] `YM/CF/Aroma/Parlour.lean`, [Cy] `Aroma/Cyclone.lean`, [Ki] `Aroma/Kits.lean`, [Ta] `Aroma/Tango.lean`, [Qu] `YM/CF/Ember/Quote.lean`, [Lt] `Ember/Light.lean`, [Dr] `Ember/Drab.lean`, [Sh] `Ember/Shelf.lean`, [Mi] `Ember/Mica.lean`, [Cn] `Ember/Can.lean`, [A] `YM/CF/Vp929/Stage/API.lean`, [Fa] `Stage/Factory.lean`, [Ag] `YM/CF/Song/Agape.lean`, [Mt] `YM/CF/Tap/Mantel.lean`, [Sk] `Tap/Sink.lean`, [Lm] `Tap/Limas.lean`, [Bz] `Tap/Breeze.lean`, [UV] `ExactRunning/Final/UV.lean`, [Go] `ExactRunning/Final/Gold.lean`, [CL] `CLAIM.md`.

## T1. Donor screening

\[
\mathrm{billX}=\tfrac{11C_{A,d}}{24\pi^2}\log L\ [\mathrm{Pa}{:}16],\qquad \mathrm{billC}=\texttt{spiceM}\log L\ [\mathrm{Pa}{:}17],\qquad \texttt{spiceM}=\tfrac{60}{12\pi^2}\ [\mathrm{Ee}{:}23],
\]
\[
\mathrm{tr}(\texttt{ting}\,u)^2=12\,\mathrm{tr}X^2=60\ [\mathrm{Li}{:}24\text{–}36;\ \mathrm{An}{:}104\text{–}106;\ \mathrm{Ca}{:}38\text{–}43],\quad
\texttt{dMatter}=1_3\otimes(\texttt{gen}\oplus\texttt{cc})\ [\mathrm{An}{:}62\text{–}63;\ \mathrm{Rp}{:}20\text{–}21,69\text{–}70],
\]
\(T_d(\mathbf{10})=15\), \(T_d(\bar{\mathbf5})=5\), \(3(15+5)=60\).

Lattice origin: \(\texttt{cash}(F)=-\tfrac12\log\det F\), \(F=JJ^*+(1-\texttt{flatV})\) [Cy:32; Ki:29]; second-order response at \(\texttt{port}\,N=(\pi/N)\hat e_0\) [Cy:33–34; Pl:10; Mi:11]; `infrared` [Pl:11–12]:
\[
\Big|\frac{\texttt{room}\,J(\texttt{port}N)}{|\mathrm{Site}(\texttt{More}N)|(\pi/N)^2}-\frac{\mathrm{tr}T^2}{12\pi^2}\log N\Big|\le F
\]
(`polar_h` [Qu:9–10], `sunS` [Lt:73], `pyrite` [Sh:20]); `math_p` [Pe:23–44], `Aurora.hint` [Ee:39–40], `localG`/`plateau` [Ma:34–60]: \(|\sum_{i<k}\mathrm{shift}_i-k\,\texttt{spiceM}\log L|\le C\) [Do:15].

Flow: \(|q_i-(q_{i+1}+\mathrm{charge}_{v-1-i}+\mathrm{shift}_i)|\le1\) [Do:14], \(\mathrm{net}=\mathrm{billX}-\mathrm{billC}\) [Do:16; Pa:18]; clearance \(\tfrac34\mathrm{billX}\le\mathrm{net}-d\le\mathrm{net}+d\le\tfrac54\mathrm{billX}\) [Do:29–33].

\[
\boxed{\texttt{spiceM}=\frac{\sum_RT_d(R)}{12\pi^2},\qquad \frac{\mathrm{billC}}{\mathrm{billX}}=\frac{\tfrac23\sum_RT(R)}{\tfrac{11}3C_A}}\qquad(\text{sum over left-handed Weyl content}).
\]
SU(5): \(\tfrac{55}3\cdot\tfrac{12}{55}=4\), \(\tfrac{55}3-4=\tfrac{43}3\) [UV:25–32; CL:24].

## T2. SU(2), one adjoint Majorana

\(-\log\mathrm{Pf}(CD_m)=-\tfrac12\log\det D_m\) = one Weyl fermion in the adjoint. Cartan check (\(U\in e^{\mathbb RX}\), charges \(e\in\{2,0,-2\}\)): \(\log\mathrm{Pf}=\tfrac12\log\det D^{(0)}+\log\det D^{(2)}\), weight \(\tfrac12\sum_ee^2=\tfrac12(4+0+4)=4=\tfrac12T_d(\mathrm{adj})\).
\[
C_{A,d}=8,\quad T_d(\mathrm{adj})=\mathrm{tr}\,\texttt{ting}^2_{\rm adj}=8,\qquad
\texttt{spiceM}_{\rm adj}=\tfrac{2}{3\pi^2},\quad \texttt{slopeConstant}_{SU(2)}=\tfrac{11}{3\pi^2},\quad \mathrm{net}=\tfrac3{\pi^2}\ (\times\log L),
\]
\[
\mathrm{billC}/\mathrm{billX}=\tfrac2{11},\qquad C_k(G)\to\tfrac{22}3,\quad C_k(G-\Delta B)\to\tfrac43,\quad C_k(\Delta B)\to6=b_0 .
\]
Clearance: \(\tfrac2{3\pi^2}<\tfrac14\cdot\tfrac{11}{3\pi^2}\iff8<11\); \(\mathrm{net}/\mathrm{billX}=\tfrac9{11}\), margins \(\tfrac3{44}\), \(\tfrac{19}{44}\) (SU(5): \(\tfrac7{220}\)). Replacements: `hut_k` → casimir 8; `hue_v`/`tingV` → \(\mathrm{tr}\,\texttt{ting}^2_{\rm adj}=8\); `asym` → \(\tfrac{11-2}{3\pi^2}>0\).

## T3. What must be computed for \(\mathrm{Pf}(CD_m)\)

\[
\Pi_N(m;U)=\sum_{w\in\{\cos,\sin\}}\partial_s^2\big[-\log\mathrm{Pf}(CD_m(U^{s,w}))\big]_{s=0},\qquad U^{s,w}_{x,\hat1}=U_{x,\hat1}e^{s\,w(p_Nx_0)X},\ p_N=2\pi/N,
\]
required: \(\big|\Pi_N(0;\cdot)/(N^4p_N^2)-\tfrac8{12\pi^2}\log N\big|\le F\) for \(N\ge G\), uniformly over the `Foot` class [Ta:13–20] with the locality bounds [Pl:11], plus `full` \(|H(v)|\le bNV\) [Ee:41]. Reduction: \(\Pi^{\rm Maj,adj}_N=\tfrac12\sum_ee^2\,\Pi^{D,1}_N=4\,\Pi^{D,1}_N\); `sunS` transfers with \(T=\texttt{ting}_{\rm adj}\); `pyrite`/`campU` must be redone for the exact-sign overlap in place of `fuel j M` [Cn:11].

Free overlap (Daleckii–Krein with the divided differences of sign): \(c_N=\Gamma''/(2\pi^2N^2)\), prediction \(c_N=\tfrac1{6\pi^2}\log N+\mathrm{const}\), \(\tfrac1{6\pi^2}=0.0168869\).

| \(N\) | \(c_N\), all antiperiodic | \(c_N\), route BC |
|---|---|---|
| 8 | −0.0057524 | −0.0034132 |
| 16 | 0.0021216 | 0.0073500 |
| 32 | 0.0128723 | 0.0187643 |
| 64 | 0.0243572 | 0.0303935 |
| 128 | 0.0360105 | — |

Slopes per \(\log2\): Richardson \(0.016894\) (all antiperiodic), \(0.016881\) (route BC). Majorana adjoint: \(4\times0.01689=0.06756\) against \(8/12\pi^2=0.067547\). Mass \(m=0.05\) cuts off the logarithm at \(m_{\rm phys}\gtrsim p_N\); with the blocked law \(m'=2m/(1+m)\), \(C_k(G-\Delta B)\to\tfrac43\) requires windows with \(m_k/p_k\to0\).

## T4. Operator extraction

Donor: \(\texttt{waveTest}\,q=\texttt{projectorMind}(\texttt{spaX}((16q)^{-1}\sum_{\eta\in\{\pm\}^4}\mathrm{sgn}\,\eta_0\,\texttt{potion}(q\eta))\,0)\) [A:39–48; Lm:16,56–59; Sk:11]; `SpaceM` = \(\{z:[\texttt{matter}\,x,z]=0,\ z^*=z,\ \texttt{cc}\,z=z\}\) [Ag:18–22; Mt:45–48], \(\dim_{\mathbb R}=12\) for SU(5); wave fixed point [Fa:112–113]; no mass coordinate (`no_mass` [Ms:44–45], \(\mathbb Z_5\) charges).

Route, per step:
1. `posted` from `gaugeTest` [A:43–44,117];
2. \(z\): adjoint irreducible, \(z^*=z\Rightarrow\texttt{SpaceM}_{\rm route}=\mathbb R1_3\), \(\dim=1\);
3. mass coordinate \(m'\) exists (real representation); massTest \(\Pi_{\rm same}[M-\kappa ZC']=0\); with \(\nu\in4\mathbb Z\): \(m_{\rm out}=Z_mm_{\rm in}\), no additive term ([blocked_mass_law_and_index.md](blocked_mass_law_and_index.md)); the \(\mathbb Z_4\) symmetry replaces `charge_protect` [Ms:42]; a second coordinate \(m_5\) appears only if \(Q\) is not reflection-covariant about block centres.

Frequency: the donor's single \(q\) [A:33–37] relies on the doubled lattice. On the route (periodic gauge, antiperiodic temporal fermion) no single \(q\) exists. Replacement:
\[
q_t\in\tfrac\pi{s_t}(2\mathbb N+1),\quad q_s\in\tfrac{2\pi}s\mathbb N\cup\{0\},\quad q_g\in\tfrac{2\pi}s\mathbb N,\quad q_\bullet\le e^{-L},
\]
\[
\texttt{waveTest}_{\rm route}=\mathrm{proj}\Big(\texttt{spaX}\big((16q_t)^{-1}\textstyle\sum_\eta\mathrm{sgn}\,\eta_0\,\texttt{potion}(q_t\eta_0,q_s\eta_1,q_s\eta_2,q_s\eta_3)\big)\,0\Big)=z+O(q_t^2+q_s^2),
\]
with \(\texttt{Canonical}_{\rm route}(q_g,q_t,q_s)\).

## Checks

Scripts `t12.py`, `vp.py`, `vp2.py`, `vp3.py`, `dbg.py`, `fd.py`, `mixed.py` (Claude scratch, not committed). Exact (sympy): casimirs 50, 8; \(T_d=5,15,5\), total 60; \(\mathrm{tr}\,\texttt{ting}^2_{\rm adj}=8\); SU(5) \(275/12\pi^2,\ 5/\pi^2\), \(4\), \(43/3\); SU(2) \(11/3\pi^2,\ 2/3\pi^2,\ 3/\pi^2\), \(4/3\), \(6\). Analytic \(H_1,H_2,\varepsilon',\varepsilon''\) vs finite differences \(6\times10^{-8}\); \(\Gamma''\) at \(N=4\): analytic \(-2.7191752\), real-space \(-2.71927\). These finite checks do not replace the route proofs of `pyrite`/`campU`, `full` and the `Foot`-class uniformity.
