# Analyticity of the route's gauge factor and compatibility with the donor's small-field step

Issue #305, route `adjoint_overlap`, C15 transfer row "bare weight \(w=f*f\)"; answers the caution in `CONTINUE.md` 110–114. Human operator: Li Botao. Author: Claude subagent W6 (Anthropic); host re-check of the proof of Theorem 1. Proposed for distinct non-Claude review; no gate claimed.

## Setting

[gauge_weight.md](../gauge_weight.md) §§1–2: \(f(U)=\exp[-1/(1-240^2(2-\mathrm{Tr}U))]\) on \(240^2(2-\mathrm{Tr}U)<1\), \(w(U)=\int f(V)f(U^{-1}V)\,dV\), \(W_\beta=e^{(\beta/2)\mathrm{Tr}U}w\).

\(\lambda=1/115200\), \(c_0=\cos\theta_0=1-\lambda\), \(\theta_0=2\arcsin(1/480)=4.1666697\times10^{-3}\); \(U\sim e^{i\theta\sigma_3}\); \(f=F(\theta)=e^{-\lambda/(\cos\theta-c_0)}1[\theta<\theta_0]\); \(\psi(\alpha)=\sin\alpha\,F(\alpha)\) odd, \(2\pi\)-periodic;
\[
\hat f_n=\tfrac1\pi\int_{-\pi}^{\pi}\psi(\alpha)\sin n\alpha\,d\alpha,\qquad
W(\theta):=w(e^{i\theta\sigma_3})=\sum_{n\ge1}a_n\frac{\sin n\theta}{\sin\theta},\qquad a_n=\hat f_n^2/n\ge0 .
\]
\(w(U)>0\iff\theta(U)<2\theta_0\); \(w\equiv0\) on \(\theta\ge2\theta_0\); \(2\sin\theta_0=\tfrac1{120}\sqrt{1-480^{-2}}<\tfrac1{120}\).

## Q1

**Theorem 1.** \(w\) is not real-analytic at \(U=1\); the Taylor series of \(W\) and of \(\log W\) at \(\theta=0\) have radius 0.

Proof. \(g(\theta)=\sin\theta\,W(\theta)=\sum_na_n\sin n\theta\), \(g^{(2m+1)}(0)=(-1)^m\sum_na_nn^{2m+1}\). Radius \(>0\) gives \(|g^{(k)}(0)|\le C\,k!\,\rho^{-k}\); for \(0<s<\rho\), by Tonelli (\(a_n\ge0\)),
\[
\sum_na_n\sinh ns=\sum_m\frac{s^{2m+1}}{(2m+1)!}\sum_na_nn^{2m+1}\le C\sum_m(s/\rho)^{2m+1}<\infty
\Rightarrow\sum_na_ne^{ns}<\infty,
\]
so \(g\) is holomorphic on \(|\mathrm{Im}z|<s\), hence real-analytic on \(\mathbb R\); \(g\equiv0\) on \([2\theta_0,\pi]\) forces \(g\equiv0\), contradicting \(W(0)=\int f^2>0\). \(\log W\) analytic would give \(W=\exp\log W\) analytic. ∎

Remarks: (i) the input is \(a_n\ge0\) (positive type); decay alone would not decide. (ii) \(f\in G^2\) gives \(|\hat f_n|\le C'e^{-c\sqrt n}\); \(w\in G^2\setminus G^1\) at \(1\). (iii) The proof applies to every nonzero continuous central positive-type function vanishing on an open \(\theta\)-interval, hence to every compactly supported weight of this kind and every constant in place of 240.

## Q2

\[
\frac{d}{d\theta}[\sin\theta\,W]=\frac1\pi A(\theta),\qquad A(\theta)=\int_{\mathbb R}\psi_0(\alpha)\psi_0(\alpha+\theta)\,d\alpha,\quad\psi_0=\psi1_{[-\theta_0,\theta_0]} .
\]

**Lemma 2.** \(A\) is real-analytic on \((0,2\theta_0)\): with \(\zeta=2\theta_0-\theta\), \(A=\zeta\int_0^1\Psi(-\theta_0+u\zeta)\Psi(\theta_0-(1-u)\zeta)\,du\), \(\Psi(z)=\sin z\,e^{-\lambda/(\cos z-c_0)}\), and \(\cos(\theta_0-\varepsilon)-c_0=\varepsilon k(\varepsilon)\), \(k(0)=\sin\theta_0>0\), so \(|e^{-\lambda/h}|\le1\) on a complex neighbourhood; Morera–Fubini.

**Theorem 3.** (a) \(w\) is real-analytic exactly on \(\{0<\theta<2\theta_0\}\cup\{\theta>2\theta_0\}\), not analytic at \(1\) and on \(\{\theta=2\theta_0\}\). (b) \(\log w\) is real-analytic exactly on \(0<\theta<2\theta_0\); no \(\theta_1>0\) makes \(\log w\) analytic on \(\{\theta\le\theta_1\}\). (c) Germ:
\[
\log w(U)=\log w(1)-\kappa(2-\mathrm{Tr}U)+R(U),\qquad
\kappa=\frac{\|\psi_0'\|^2/\|\psi_0\|^2-1}{6}=1.18096\times10^5,\qquad R=O(\theta^4),
\]
\[
W_\beta=w(1)\,e^\beta\exp\big[-(\beta/2+\kappa)(2-\mathrm{Tr}U)+R\big].
\]
Correction (review [`donor334-four-reviews.md`](../donor334-four-reviews.md), [`donor334-full-gauge-proof.md`](../donor334-full-gauge-proof.md), Codex): with \(z=\theta/\theta_0\), \(A=\theta_0^2\kappa\in[2.05007,2.05051]\), \(B\in[4.52458,4.53103]\),
\[
\lim_{z\to0}\frac{R(z\theta_0)}{z^4}=B-\frac{A^2}2-\frac{A\theta_0^2}{12}\in[2.42318,2.42875],\qquad |R(z\theta_0)|\le\tfrac{13}5z^4\ (0<z\le\tfrac1{10}),\qquad -1.02\times10^{-4}<R<0.189\ (0<z\le1).
\]
The earlier coefficient \(2.4\) is false.
The factor \(w\) contributes an effective Wilson coupling \(2\kappa\approx2.36\times10^5\), large compared with \(\beta_N=4\log N/K_0\) at every practical \(N\).

## Q3. Donor's small-field step

Donor `OpenAI-chiral-20261115@986dd35e`:

- bare weight \(\mathrm{primal}=1_{\mathrm{Calm}(x)}e^{-\beta\,\mathrm{basicP}_q}\) [`YM/CF/Nova/Rune.lean:10`], \(\mathrm{Calm}=\{u:\mathrm{flags}\,x\,u=\emptyset\}\) [`YM/CF/Nova/Era.lean:43-49`], Calm ⇒ \(\|U_p-1\|\le Cx\) [`Era.lean:18-28`], basicP continuous only [`YM/CF/Vale/Bob.lean:13-14`; `Era.lean:38-42`];
- holomorphy: "Holo on configurations, not asking for holomorphy in the gauge argument" [`YM/CF/Vp929/Budget/Correction.lean:62-68`]; `Certified.analytic` in \((b(z),F(z))\) [`YM/CF/Vp929/Stage/API.lean:122-129`]; `Retag` HoloCorr in \(b\) on the aperture \(x/3\le\mathrm{Re}\,b,\ |b|\le3x\) [API:155-164]; b-holomorphy only in `Pre/Subwindow.lean:88`, `Stage/Branch.lean:67`, `Stage/Banker.lean:104`, `Stage/Walk.lean:63`; `Technique` fields contain no complexified link [`Match/Page.lean:35-55`].

(A) In the cited code the step uses holomorphy in the coupling \(b\) and along complex lines in activity space, pointwise in the configuration; it does not use analyticity of the bare action in the links. `IncX`, `Dark`: real link derivatives of order \(\le p.\mathrm{order}\) with weighted incidence sums (`Signs` [`YM/CF/Scree/Brief.lean`:29–32], [Brief:51–75]); `Flour`: even exterior support [`YM/CF/Pastry/Puff.lean`:14–15]. Theorem 1 is no obstruction; open: the derivative budgets of \(R\) up to order \(p.\mathrm{order}\) on \(\mathrm{Calm}(x)\).

Absorbing \(w\):
- holomorphy in \(b\): \(\kappa,R\) are \(b\)-independent; satisfied;
- \(R\) is bounded only inside the support: on \(\mathrm{Calm}(x)\subset\{\theta(U_p)\le\theta_*<2\theta_0\}\), \(\sup|R|<0.189\) (\(\theta_*=\theta_0\)), \(\le\tfrac{13}5(\theta_*/\theta_0)^4\) (\(\theta_*\le0.1\theta_0\));
- support mismatch: \(W_\beta>0\) on \(\prod_p\{\theta(U_p)<2\theta_0\}\supsetneq\mathrm{Calm}(x)\); the donor's bare specialization has no large-field complement.

| option | change | cost |
|---|---|---|
| M1 | keep the regulator; split \(\prod W_\beta=1_{\mathrm{Calm}(x)}\prod W_\beta+1_{\mathrm{Calm}(x)^c}\prod W_\beta\) | two new estimates: \(R\) inside the Charged budget at scale \(d(y)/1000\); a large-field polymer bound from \(0\le w\le w(1)\) and \(e^{-(\beta/2)(2-\mathrm{Tr}U_p)}\) (needs \(\beta x^2\gg1\)); credited gates untouched |
| M2 | multiply the regulator by \(1_{\mathrm{Calm}(x)}\) | \(1[\theta\le r]\) is not positive type: breaks gauge_weight §§2–4 and the gates resting on them |
| M3 | replace 240 by \(k\) | Theorem 1 and the support mismatch persist; receipts pinned to 240 regenerate |
| M4 | a step needing link-analyticity | no compactly supported positive-type weight qualifies; would drop the hard cap and every gate built on it |

M1 is the minimal compatible modification.

## Checks

Scripts `check.py`, `coef.py`, `kappa.py` (Claude scratch, not committed). \(W(0)=\int f^2dU=3.5218587\times10^{-10}\); 1-D reduction vs direct Haar integral to 10 digits at \(\theta/\theta_0=0.3,1,1.5\); Parseval \(\sum_{n\le10^5}\hat f_n^2/W(0)-1=-4\times10^{-13}\); \(A<0\) on \((\theta_0,2\theta_0)\), \(A=0\) beyond; \(-\log|\hat f_n|/\sqrt n\) decreasing towards the saddle value \(0.0645\); \(\kappa\) by finite differences \(1.1776\times10^5\) at \(0.05\theta_0\); \(R/(\theta/\theta_0)^4=2.36,\dots,0.19\) at \(0.05,\dots,1\) (finite differences, superseded by the certified enclosure above). These finite checks do not replace the proofs.
