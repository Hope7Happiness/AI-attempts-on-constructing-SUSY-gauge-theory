# Unrefined adjoint admissibility, Safe margin, complex slack and projector locality

Issue #305, route `adjoint_overlap`, C15 transfer rows "admissibility ⇒ Safe, complex slack" and "projector locality". Human operator: Li Botao. Author: Claude subagent W2 (Anthropic); host re-check of Lemma 1.3 (500 random SU(2) elements, deviation \(4.7\times10^{-15}\)) and of \(e_{\rm adj},\varepsilon_1,\rho_{\max}\). Proposed for distinct non-Claude review; no gate claimed.

Donor `yang-mills-group/OpenAI-chiral-20261115@986dd35e`. Tags: [Gp] `YM/CF/Operator/Gap.lean`, [Bs] `Operator/Basic.lean`, [Se] `Operator/Series.lean`, [Sc] `Operator/SignScalar.lean`, [Fr] `Lattice/Frame.lean`, [Lc] `Lattice/Local.lean`, [Ov] `Lattice/Overlap.lean`, [Rf] `Cubes/Refine.lean`, [Tr] `Cubes/Transport.lean`, [Cl] `Tulip/Cloud.lean`, [Me] `Tulip/Metro.lean`, [Vw] `Tulip/View.lean`, [Ln] `Tulip/Lens.lean`, [Tg] `Tulip/Tag.lean`, [Sl] `Tulip/Sill.lean`, [Sw] `Tulip/Switch.lean`, [Dw] `Tulip/Dew.lean`, [Gd] `Tulip/Guard.lean`.

## Setting

\(\Lambda=\prod_{\mu=0}^3\mathbb Z_{L_\mu}\), \(L_\mu\ge2\), \(L_0\) even; gauge lattice = fermion lattice. \(\mathrm{Adm}=\{U:\|1-U_p\|_{\rm op}\le1/120\ \forall p\}\) [gauge_weight.md:24–77].

\[
(T_\mu\psi)(x)=s_\mu(x)(1_4\otimes\mathrm{Ad}\,U(x,\mu))\psi(x+\hat\mu),\quad
K_\mu=P^-_\mu T_\mu+P^+_\mu T_\mu^*,\quad P^\pm_\mu=\tfrac12(1\pm\gamma_\mu),
\]
\[
H_0=-1+\sum_\mu(\mathrm{lap}_\mu+\gamma_\mu\mathrm{diff}_\mu)=3-\sum_\mu K_\mu,\qquad H=\mathrm{chir}\,H_0\quad[\mathrm{Gp}:39\text{–}48].
\]

Donor: `gap` \(\forall i<j\ \|[T_i,T_j]\|\le e\Rightarrow H^2\ge1-30e\) [Gp:198–200]; `Safe` \(A=A^*,\|A\|\le16,A^2\ge\tfrac12\) [Se:72–75]; \(\mathrm{slack}A=1-A^2/256\), \(\mathrm{polarity}A=(A/16)\sum_kc_k\mathrm{slack}(A)^k\), \(c_{n+1}=c_n\frac{2n+1}{2n+2}\), \(\sum c_nt^n=(1-t)^{-1/2}\) [Se:18–26; Sc:14,51,60].

Complex links: \((T_\mu(x)\psi)(y)=s_\mu(y)x((y,\mu),1)\psi(y+\hat\mu)\), \((B_\mu(x)\psi)(y)=s_\mu(y-\hat\mu)x((y-\hat\mu,\mu),0)\psi(y-\hat\mu)\), \(H(x)=\mathrm{chir}(3-\sum_\mu(P^-_\mu T_\mu(x)+P^+_\mu B_\mu(x)))\), \(\mathrm{profile}_U(\ell,1)=\mathrm{Ad}\,U_\ell\), \(\mathrm{profile}_U(\ell,0)=\mathrm{Ad}\,U_\ell^{-1}\);
\[
N_\rho=\{x:\exists U\in\mathrm{Adm},\ \|x-\mathrm{profile}_U\|_\infty<\rho\}.
\]

## T1. Exact adjoint commutator bound

**Lemma 1.1.** \((A\psi)(y)=M_y\psi(\pi y)\), \(\pi\) bijective \(\Rightarrow\|A\|=\max_y\|M_y\|\).

**Lemma 1.2.** \(\mu\ne\nu\): \(\|[T_\mu,T_\nu]\|=\max_x\|\mathrm{Ad}\,U_{p(x;\mu\nu)}-1\|\).
\[
([T_\mu,T_\nu]\psi)(x)=s_\mu(x)s_\nu(x)\big(\mathrm{Ad}(ab(cd)^{-1})-1\big)\mathrm{Ad}(cd)\,\psi(x+\hat\mu+\hat\nu),
\]
\(a=U(x,\mu),b=U(x+\hat\mu,\nu),c=U(x,\nu),d=U(x+\hat\nu,\mu)\), using \(s_\nu(x+\hat\mu)=s_\nu(x)\), \(s_\mu(x+\hat\nu)=s_\mu(x)\) [Fr:111–112]; Lemma 1.1.

**Lemma 1.3.** \(V\in SU(2)\), \(\mathrm{spec}V=\{e^{\pm i\theta}\}\), \(a=\|1-V\|\):
\[
a=2\sin\tfrac\theta2,\qquad\|1-\mathrm{Ad}V\|=|1-e^{2i\theta}|=2\sin\theta=a\sqrt{4-a^2}=:g(a),
\]
\(g'>0\) on \([0,\sqrt2)\), \(g(a)<2a\) for \(a>0\), \(g(0)=0\).

**Lemma 1.4.** \(\theta(V)=\arccos(\tfrac12\mathrm{Tr}V)\), \(\theta_0=2\arcsin\tfrac1{480}\): \(w(U)>0\iff\theta(U)<2\theta_0\). Hence \(\mathrm{supp}\prod_pW_\beta\subset\mathrm{Adm}^\sharp=\{\theta(U_p)\le2\theta_0\}\), on which \(\|1-U_p\|\le a_*=2\sin\theta_0=\tfrac{\sqrt{230399}}{57600}\).

**Theorem T1.**
\[
e_{\rm adj}(U)=\max_{\mu<\nu}\|[T_\mu,T_\nu]\|=g\big(\max_p\|1-U_p\|\big),\qquad H(U)^2\ge\big(1-30\,g(\max_p\|1-U_p\|)\big)1.
\]
On Adm (supremum; fieldwise \(\le\)):
\[
e_{\rm adj}\le g(\tfrac1{120})=\frac{\sqrt{57599}}{14400},\qquad H^2\ge\tfrac12+\varepsilon_1,\quad\varepsilon_1=\frac1{480(240+\sqrt{57599})}=4.3402966\times10^{-6}.
\]
On \(\mathrm{Adm}^\sharp\): \(e^\sharp=g(a_*)\), \(H^2\ge\tfrac12+\varepsilon_2\), \(\varepsilon_2=5.4253390\times10^{-6}\). Both suprema are attained by a single nontrivial link \(e^{i\alpha\sigma_3}\).

## T2. Safe, complex slack, strictness

**Lemma 2.1.** \(Q_\pm\) orthogonal projectors, \(Q_++Q_-=1\), commuting with \(X,Y\): \(\|Q_-X+Q_+Y\|\le\max(\|X\|,\|Y\|)\).

**Corollary 2.2.** \(\|K_\mu\|\le1\), \(\|H\|\le3+4=7\) (donor: 13 [Gp:217]).

**Lemma 2.3.** \(\|H(x)-H(y)\|\le4\|x-y\|_\infty\); the constant 4 is attained in the limit.

**T2(a).** \(U\in\mathrm{Adm}\Rightarrow\) Safe with \(\|H\|\le7\), \(H^2\ge\tfrac12+\varepsilon_1\);
\[
\sigma(\mathrm{slack}H)\subset\big[\tfrac{207}{256},\ \tfrac{511}{512}-\tfrac{\varepsilon_1}{256}\big].
\]

**T2(b).** \(\mu=\tfrac12+\varepsilon_1\), \(x\in N_\rho\):
\[
\|\mathrm{slack}H(x)\|\le r(\rho)=1-\frac{49+\mu-(7+4\rho)^2}{256},\qquad r(\rho)<1\iff\rho<\rho_{\max}=\frac{\sqrt{49+\mu}-7}{4}=0.0089060,
\]
from \(\mathrm{slack}H(x)=\mathrm{slack}H(U)-(H\Delta+\Delta H+\Delta^2)/256\), \(\|\Delta\|<4\rho\). Instance \(\rho=1/128\): \(r\le1-\tfrac{63}{262144}-\tfrac{\varepsilon_1}{256}\). In the route's marked-locality coordinates \(x(\ell,1)=\mathrm{Ad}U_\ell e^{Z_\ell}\): \(|z_{\ell,a}|\le\tfrac1{387}\Rightarrow x\in N_{1/128}\); sufficient coordinate radius from this norm comparison \(\log(1+\rho_{\max})/3=0.0029555\) (route value \(1/6144\) [marked_locality.md:28–64] is valid and 15.9 times smaller). Bracket for the true volume-uniform radius: \(\rho_{\max}\le\rho_{\rm true}\le\sqrt2/8\): profiles \((1+z)1\) in every direction at \(U=1\), \(z=(-1+i)/8\), spatial-zero lowest temporal momentum, \(L_0\to\infty\): \(H^2\to(1+4z)^2=\tfrac i2\), \(|1-\tfrac i{512}|>1\) (review [`overlap334-gap-review.md`](../overlap334-gap-review.md), Codex; the earlier \(0.17669\) is unsupported).

**T2(c).** Downstream donor uses of Safe go through `rho` \(=511/512<1\) [Se:81–165; Ov:55–63; Fr:120; Lc:122–147; Dw:41; Cl:24–43; Me:19; Vw:20–39]; the only strict ingredient is \(r<1\) on the complex neighbourhood [Cl:29–42]. The route has the strict margin \(\varepsilon_1\) in any case. For \(\mathrm{Safe}_\nu\) (\(\|A\|\le M\), \(A^2\ge\nu\)): \(\rho_\nu=1-\nu/256\), tail \(\tfrac{8M}{\nu}\rho_\nu^k\), complex radius \((\sqrt{M^2+\nu}-M)/4\), assuming \(M\le16\) (or \(M^2+\nu\le512\) for a two-sided bound).

## T3. Locality of \(P=\mathrm{projector}(H)\)

**Lemma 3.1.** Range \(R(H(x))\le1\), \(R(\mathrm{slack}H(x))\le2\), \(R(\mathrm{approxP}(H(x),k))\le2k-1\); \(\mathrm{approxP}_k(y,y')\) depends only on links with both endpoints in \(B(y,2k-1)\) (donor `approximateLocal`: \(1+2k\) [Lc:112–120]).

**Lemma 3.2.** \(U\in\mathrm{Adm}\): \(\|P-\mathrm{approxP}(H,k)\|\le\tfrac12\rho_\mu^k\), \(\rho_\mu=1-\mu/256\), from
\[
|f_k(\lambda)|=\Big|\frac\lambda{32}\sum_{n\ge k}c_ns_\lambda^n\Big|\le\frac{|\lambda|}{32}s_\lambda^k(1-s_\lambda)^{-1/2}=\tfrac12s_\lambda^k
\]
(donor `cost_approx`: \(256\,\texttt{rho}^k\) [Lc:122–130]).

**Lemma 3.3.** \(x\in N_\rho\), \(\rho<\rho_{\max}\): \(\|P(x)-\mathrm{approxP}(H(x),k)\|\le\frac{7+4\rho}{32\sqrt{1-r}}r^k=:C_\rho r^k\).

**Theorem T3.** \(d=d(y,y')\), \(k=\lfloor d/2\rfloor\).

(a) \(U\in\mathrm{Adm}\): \(\|P(y,y')\|\le\tfrac12\rho_\mu^{\lfloor d/2\rfloor}\) (\(d\ge1\)), \(\|P(y,y')\|\le e^{-d/1023}\) for all \(d\); same for \(D(y,y')\), \(y\ne y'\).

(b) \(U,V\in\mathrm{Adm}\) equal on \(B(y,2k-1)\): \(\|P_U(y,y')-P_V(y,y')\|\le\rho_\mu^k\) (donor `locality`: \(512\,\texttt{rho}^k\)).

(c) \(x\in N_\rho\): \(\|P(x)(y,y')\|\le(\tfrac12+C_\rho r^{-1/2})e^{-d/\ell_\rho}\), \(\ell_\rho=2/\log(1/r)\); at \(\rho=1/128\): \(\|P(x)(y,y')\|\le15\,e^{-d/8322}\); agreement on \(B(y,2k-1)\) gives difference \(\le2C_\rho r^k\).

## T4. Refinement and \(256e\le1/60\) uses replaced

| donor statement | use | replacement on \(\Lambda\), adjoint, Adm |
|---|---|---|
| `More`, `assembly`, `node`, `links`, `deep` [Rf:13–45] | gauge lattice = 2 × fermion lattice | \(\Lambda\) only; fermion link = \(U_\ell\) |
| `absorb` [Rf:46–55], \(256=4\cdot8^2\) | PlaqBound \(e\) ⇒ \(256e\) on the fermion lattice | none: Lemma 1.2 equality |
| `Guard` [Rf:62], `Guard.children` [Rf:65], `Guard.descend` [Rf:70–77] | one cap in fund and matter | fund cap \(1/120\), Ad cap \(g(1/120)\); identities |
| `Broad` [Cl:24–25] | \(256e\le1/60\) ⇒ Safe | T2(a), no smallness parameter |
| `lawInc`, `dome`, `trackM`, `dome_bill` [Cl:9–18; Sw:9–11] | two fine complex links per hop | one link per hop; \(\|H(x)\|<7+4\rho\), Lipschitz 4 |
| `calm` [Cl:26–42] | \(\exists r<1,e\le(1/60)/256\) | \(\rho<\rho_{\max}\), \(r(\rho)\); \(\rho=1/128\), \(r=1-63/262144\) |
| `Openc` [Ln:34] | radius = Guard cap | \(N_\rho\): base all of Adm, radius independent |
| `funde_q` [Me:15–20] | \(d=\min(e,(1/60)/256)\) | Adm ⇒ star projection \(P(U)\) [Se:158] |
| `painter` [Vw:27–39] | non-explicit \(e\) | [blocked_art_safe.md](blocked_art_safe.md): Safe for \(e(V)\le1/(2K_b)\) (\(b=3\): fine plaquettes \(\le1/6275\), \(K_3\) numerical); [blocked_art_safe_certified.md](blocked_art_safe_certified.md): Safe for \(\max_P\|1-V_P\|\le1/327\) (fine \(1/2943\)), certified \(K_1\le81.1088\), \(\tfrac14M_2^2\le81.4684\); all of Adm open (factor 24.5); exact alternative \(\varepsilon'(U)\) (T6) |
| `gap`, `bounded`, `band`, `cost_approx`, `locality` [Gp; Fr:92–124; Lc:122–147] | PlaqBound \(1/60\) | \(e=g(1/120)\); \(\|H\|\le7\); tail \(\tfrac12\rho_\mu^k\); dependence \(\rho_\mu^k\); range \(2k-1\) |

## Checks

Scripts `check_t1t3.py`, `ub.py` (Claude scratch, not committed). Lemma 1.3 on 2000 random SU(2): deviation \(4\times10^{-12}\). Adjoint \(H\) (dimensions 192, 384) on \(L=(2,2,2,2)\), \((4,2,2,2)\), generic and flat-holonomy fields with \(\max\|1-U_p\|=0.008325\): \(\max\|[T_\mu,T_\nu]\|=g(a)=0.016649856\) to 9 digits; \(\|H\|=6.08,6.35,6.74\le7\); \(\min\sigma(H^2)\ge0.9956\ge1-30e\). Real tail ratio \(\le1\); complex tail ratio \(\le0.041\) for \(k\le200\); \(\|\mathrm{slack}H(x)\|\le0.99631<r\). These finite checks do not replace the proofs.
