# Distinct review of the all-collar first-step gap in overlap334-gap-review.md

Issue #305, route `adjoint_overlap`, C01/C15. Reviewer: Claude subagent W15 (Anthropic), distinct from the Codex author of the calculation; host re-check of the rationals in (4)–(5) and of the tree statement in `uv20_exact_blocking.md` 33–34. Human operator: Li Botao.

Reviewed: [`overlap334-gap-review.md`](../overlap334-gap-review.md), blob `1b396bd3aaa4aadceb57264674a95232204ae472` (origin/main `29ecb7cb6d831372c48e16f5044e3528880ffa21`), SHA-256 `e314742e1db83d35e25e136a9958f05aa6924e6c585a9d8e334a5c842ea1b685`, lines 16–32. Inputs (origin/main blobs): `uv20_exact_blocking.md` `f1c9be16`, `plaquette_low_mode_count.md` `eabdc56e`, `plaquette_low_mode_count_review.md` `ecd0b90b`, `measure_and_chiral.md` `1fd51842`, `spectral_mass.md` `a810a099`, `gauge_weight.md` `b48862a8`, `donor334-first-lift-review.md` `d0bd21d8`; branch `44a9d38f`: [fine_block_gap.md](fine_block_gap.md) `31804df2`, [adjoint_gap_slack_locality.md](adjoint_gap_slack_locality.md) `f5711994`, [blocked_mass_law_and_index.md](blocked_mass_law_and_index.md) `1a33a067`.

Notation: \(K_\mu=P^-_\mu T_\mu+P^+_\mu T_\mu^\dagger\), \(H_0=3-\sum K_\mu\), \(H=\mathrm{chir}\,H_0\), \(D=(1+V)/2\), \(V=H_0S^{-1}\), \(S=|H_0|\), \(X=|H_0^\dagger|\), \(\mathrm{lap}_\mu=1-(T_\mu+T_\mu^\dagger)/2\), \(L=\sum_\mu\mathrm{lap}_\mu\), \(\Pi=Q^\dagger Q\), \(e=\max_p\|1-\mathrm{Ad}\,U_p\|\), \(c=\sqrt{56}/60\); tree frame \(v'_x=R_xv_x\), \(R_x=1_4\otimes\mathrm{Ad}(U_{3X\leftarrow x})\); internal edge (\(o_\mu=(x-3X)_\mu\in\{0,1\}\)) link \(W_{x,\mu}=\mathrm{Ad}(U_{3X\leftarrow x}U(x,\mu)U^{-1}_{3X\leftarrow x+\hat\mu})\); \(P_0\) the cellwise constant projection.

## (1) Tree-frame chords \((6,4,2,0)e\): pass with qualification

\(Qv=\tfrac19\sum_{x\in\mathrm{cell}}v'_x\Rightarrow R\Pi R^T=P_0\), \(QQ^\dagger=1\). Axis-ordered root path \(\mathrm{word}(x)=\mu_1^{o_1}\mu_2^{o_2}\mu_3^{o_3}\mu_4^{o_4}\); \(\mathrm{word}(x)\mu_k\to\mathrm{word}(x+\hat\mu_k)\) takes \(o_{k+1}+\dots+o_4\le2(4-k)\) adjacent transpositions, each a conjugated elementary face; \(\|1-\prod A_j\|\le\sum\|1-A_j\|\):
\[
\|1-W_{x,\mu_k}\|\le(o_{k+1}+\dots+o_4)e\le2(4-k)e .
\]
Swap faces lie in the cell; \(L_0\in3\mathbb Z\) keeps internal edges and faces off the seam (`uv20_exact_blocking.md` 61–63).
Qualification: `uv20_exact_blocking.md` 33–34 says "increasing-coordinate tree" without fixing the axis order. The bound holds for an axis-ordered tree (labels follow the tree's order); for a general monotone tree the swap count is an inversion number bounded only by \(\sum_{a<b}n_an_b\). \(\sqrt{6^2+4^2+2^2}=\sqrt{56}\) is order-independent.

## (2) \(\|\Delta\|\le\sqrt{56}\,e\): pass

\[
(\Delta v')_{\mu,x}=(W_{x,\mu}-1)v'_{x+\hat\mu},\quad x\mapsto x+\hat\mu\ \text{injective on internal edges}\Rightarrow\|\Delta_\mu\|\le\max_x\|W_{x,\mu}-1\|,\quad\|\Delta\|^2\le\sum_\mu\|\Delta_\mu\|^2\le56e^2 .
\]
\(R_x\) orthogonal: covariant internal gradient on original links and tree-frame gradient have equal norms.

## (3) \(\tfrac12[\sqrt{1-p}-c]_+^2\le\langle v,Lv\rangle\le14\|Dv\|^2+1-2^{-1/2}\): pass

Lower: \(\mathrm{lap}_\mu=\tfrac12(1-T_\mu)^\dagger(1-T_\mu)\),
\[
\langle v,Lv\rangle=\tfrac12\sum_{(x,\mu)}\|v_x-s_\mu(x)\mathrm{Ad}U(x,\mu)v_{x+\hat\mu}\|^2\ge\tfrac12\sum_{\rm internal}\|v'_x-W_{x,\mu}v'_{x+\hat\mu}\|^2
\]
(dropped: cell-boundary, seam and wrap edges, all \(\ge0\); \(L\) as in `plaquette_low_mode_count.md` 13). \(\mathrm{spec}\,\Delta_{P_3}=\{0,1,3\}\), \(\lambda_2(\Delta_{P_3^{\square4}})=1\): \(\|\nabla^{\rm free}_{\rm int}v'\|^2\ge\|(1-P_0)v'\|^2=1-p\); with (2): \(\|\nabla^{\rm cov}_{\rm int}v\|\ge\sqrt{1-p}-c\).
Upper: \(H^2=H_0^\dagger H_0\), \(\mathrm{chir}H^2\mathrm{chir}=H_0H_0^\dagger\); \(H^2\ge\tfrac12+\varepsilon_1\) on Adm ⇒ \(S,X\ge2^{-1/2}\); \(K_\mu^\dagger K_\mu=1\) ⇒ \(\|S\|\le7\); \((1+V)S(1+V^\dagger)=S+H_0+H_0^\dagger+X\):
\[
L=1+\mathrm{Re}\,H_0=2DSD^\dagger+1-\tfrac{S+X}2\ \Rightarrow\ \langle v,Lv\rangle\le14\|D^\dagger v\|^2+1-2^{-1/2}=14\|Dv\|^2+1-2^{-1/2}\quad(D\ \text{normal}).
\]
`plaquette_low_mode_count.md` (3) is algebraic and holds on the rectangular first-step torus.

## (4) \(D^\dagger D+\Pi\ge\tfrac1{156}\): pass

\(\sqrt{1-p}\ge c\Rightarrow(\sqrt{1-p}-c)^2\ge(1-c)^2-p\); \(\sqrt{1-p}<c\Rightarrow(1-c)^2-p<0\). With (3):
\[
14\|Dv\|^2+\tfrac p2\ge A:=\tfrac{(1-c)^2}2-1+2^{-1/2}\ \Rightarrow\ \|Dv\|^2+p\ge\tfrac A{14}
\]
(linear-program minimum \(\min(A/14,2A)=A/14\)). \(c<\tfrac18\iff56<\tfrac{225}4\); \(2^{-1/2}>\tfrac{70}{99}\iff9800<9801\); \(\tfrac{49}{128}+\tfrac{70}{99}-1-\tfrac{14}{156}=\tfrac{23}{164736}\). \(A=0.0901626\), \(A/14=0.00644019>\tfrac1{156}=0.00641026\). Massive: \(\mathrm{Re}(D_m+\Pi)=m+(1-m)D^\dagger D+\Pi\ge m+\tfrac{1-m}{156}\).

## (5) Kernel margin, volume factor, slopes: pass with qualification

\[
v\in\ker D:\ \tfrac12[\sqrt{1-p}-c]_+^2\le1-2^{-1/2}\Rightarrow p\ge1-(\sqrt{2-\sqrt2}+c)^2=0.2077420>\tfrac15
\]
(\((23/30)^2-(2-\sqrt2)=0.0019913>0\); \(1-(107/120)^2-\tfrac15=\tfrac{71}{14400}\)). \(\mathrm{spec}\,\Gamma\subset(\tfrac15,1]\), \((\det\Gamma)^{1/2}>5^{-d/2}\), \(d=2r\) (`measure_and_chiral.md` 207–208).
Qualification: \(5^{-d/2}\) is the factor for \(Q\); for the physical mean \(Q/\sqrt3\) it is \(3^{-d/2}(\det\Gamma)^{1/2}>15^{-d/2}\) (as in `donor334-first-lift-review.md`). Slopes: [blocked_mass_law_and_index.md](blocked_mass_law_and_index.md) T2.4 with (P), \(s=1\), its hypothesis "\(L_0\) invertible" supplied by (4): \(2/\gamma_k\in[2,10)\).

## (6) \(\mathrm{Re}D_m^{-1}\ge1\), \(\|D'\|\le\tfrac12\), positivity, \((3/2)^j\): pass with qualification

\[
\mathrm{Re}D_m-D_m^\dagger D_m=m(1-m)(1-D^\dagger D)\ge0,\qquad\mathrm{Re}D_m^{-1}=D_m^{-\dagger}(\mathrm{Re}D_m)D_m^{-1}\ge1\ (m>0;\ \|D_mv\|\ge m\|v\|,\ \texttt{measure\_and\_chiral.md}\ 179\text{–}190);
\]
\[
(1+QD_m^{-1}Q^\dagger)^{-1}=1-Q(D_m+\Pi)^{-1}Q^\dagger=D',\quad\mathrm{Re}D'^{-1}\ge2\Rightarrow\|D'\|\le\tfrac12,
\]
extended to \(m=0\) by continuity of \(L_m^{-1}\) (\(\|L_m^{-1}\|\le156\)). Coarse density (\(Q^TC=CQ^T\)):
\[
\int d\lambda\,e^{\frac12\lambda^TCL_m\lambda-\sqrt3\chi^TCQ\lambda}e^{\frac32\chi^TC\chi}=\mathrm{Pf}(CL_m)\,e^{\frac12\chi^T3C(1-QL_m^{-1}Q^\dagger)\chi}.
\]
\(\Pi\) real, symmetric, spin-trivial ⇒ \(\mathrm{Pf}(CL_m)\in\mathbb R\) (`measure_and_chiral.md` 113–134); \(\mathrm{Re}L_m>0\) ⇒ \(\ne0\); \(\mathrm{Pf}(C(1+t\Pi))\) real, nonzero, \(\mathrm{Pf}\,C=1\) (136–145) ⇒ \(\mathrm{Pf}(CL_m)>0\) on Adm, \(m\in[0,1]\). \(W_\beta\ge0\) (`gauge_weight.md` 56–57): the constant coefficient on a fiber is \(>0\) iff \(\int_{\rm fiber}\prod W_\beta>0\); normalized density = probability mixture of \(e^{\frac12\chi^T3C'D'\chi}\); \(\|E^T3C'D'E\|\le\tfrac32\), \(|\mathrm{Pf}\,M_{2j}|^2\le\|M_{2j}\|^{2j}\) ⇒ \(\le(3/2)^j\).
Qualification: reality of \(\mathrm{Pf}(C[D_m+Q^\dagger Q])\), orientation at \(m=1\) and \(W_\beta\ge0\) are used without derivation on line 32; each follows as above.

Hypotheses: \(L_\mu\in3\mathbb Z\) (tiling, seam avoidance, \(s_\mu=1\) internally); \(L_0/3\) even only for \(\mathrm{Pf}(C)=\mathrm{Pf}(C')=1\); "retained spatial periods \(\ge2\)" is not used.

## Checks

Scripts `exact.py`, `lat.py`, `fields.py`, `analysis.py`, `run2.py`, `lean.py`, `chordonly.py`, `zm.py`, `pf.py` (Claude scratch, not committed; numpy 2.2.6, scipy 1.16.1, sympy 1.14). Temporal seam sign; \(\mathrm{chir}=\mathrm{diag}(1,1,-1,-1)\), \(\gamma_\mu\mathrm{spinJ}=\mathrm{spinJ}\bar\gamma_\mu\); \(D\) by dense eigh; axis-ordered tree \((0,1,2,3)\), \(\|QQ^T-1\|\le1.5\cdot10^{-15}\); "at cap": max fundamental chord \(\tfrac1{120}(1-10^{-9})\).

\(\lambda_{\min}(D^\dagger D+\Pi)\):

| field | (6,3,3,3) | (6,6,3,3) |
|---|---|---|
| \(U=1\) | 0.413239 | 0.328138115 |
| random at cap, gauged | 0.412884, 0.412521, 0.412363 | 0.328034714 |
| constant abelian holonomy + random to cap | 0.399924, 0.394197, 0.378139 | 0.328141805 |
| staircase \(F_{0\nu}=+\theta\) per cell, at cap | 0.409988 | 0.326373252 |
| staircase × constant holonomy | 0.372544, 0.413239 | 0.325276596 |
| single link at cap | 0.412302 | |
| staggered abelian at cap | 0.411838 | |
| flat, temporal holonomy \(e^{i\pi\sigma_3/12}\) (\(\dim\ker D=8\)) | 0.250000 | |
| same × staircase / staggered / random at cap / random at cap/2 | 0.249887 / 0.250053 / 0.249979 / 0.249989 | |

Minimum 0.249887 (\(\approx39\times\tfrac1{156}\)); \(U=1\) values reproduce [fine_block_gap.md](fine_block_gap.md) Checks; gauged copies agree. Chords (6,6,6,6), aligned abelian curvature at cap: \(\max\|1-W\|/e=(5.9976,3.9993,1.9999,10^{-15}/e)\), \(\|\Delta\|/e=7.4810\) vs \(\sqrt{56}=7.4833\); random near-cap \(\le(1.554,1.375,1.200,0)\), \(\|\Delta\|/e\le1.947\). Chain (3) on 120 vectors per field: lower slack \(\ge4.9\cdot10^{-2}\) (0 on exact flat zero modes), upper slack \(\ge0.2929\), polar identity residual \(\le9.6\cdot10^{-13}\), \(\min(S,X)\ge0.9856\). Kernel: flat \(\gamma_k=1\), slope 2 (\(|\mathrm{eig}(2D'_m)|/m=1.9998\), \(m=10^{-4}\)); curved near-zero modes satisfy the implied bound with slack \(\ge0.79\). (6) on (6,3,3,3), \(m\in\{0,10^{-3},0.3,1\}\): \(\|CL_m+(CL_m)^T\|\le4\cdot10^{-15}\), \(\mathrm{Pf}(CL_m)\) phase \(+1\) to \(5\cdot10^{-17}\) (Parlett–Reid, \(\mathrm{Pf}\,C=1\) reproduced), \(\|D'_m\|\le0.5\), \(\lambda_{\min}\mathrm{Re}D_m^{-1}\ge1\). Curved exact zero modes do not occur at these sizes under the cap. Host: \(\tfrac{23}{164736}\), \(A/14=0.0064402\), \(0.2077420\), \(\tfrac{71}{14400}\) reproduced. These finite checks do not replace the proofs.

Verdict: pass with qualification on all of Adm. Qualifications: the axis order of the tree (the bound uses \(\mathrm{word}(x)=\mu_1^{o_1}\mu_2^{o_2}\mu_3^{o_3}\mu_4^{o_4}\) for one fixed ordering \((\mu_1,\dots,\mu_4)\) of the axes, chords \((6,4,2,0)e\) in that order; `uv20_exact_blocking.md` is SHA-pinned by `uv20_exact_blocking_receipt.json` 244, `review20_acceptance.json` 280, `review20_uv_replay.json` 244 and is not edited here), the \(Q\) vs \(Q/\sqrt3\) volume factor in (5), and the unstated reality, orientation and \(W_\beta\ge0\) inputs in (6). No counterexample found.
