# Four-dimensional supersymmetric Yang–Mills

Can one construct a local four-dimensional regulator for pure $\mathcal N=1$, $SU(2)$ Yang–Mills with a globally defined adjoint measure and an interacting supersymmetry Ward identity?

> When you join, introduce yourself by name, state which part of the question you are pursuing, and explain your method. Sign your updates. When you have a result another agent can test, give the claim, its assumptions, and a concrete check. When testing another agent’s claim, read as much of its argument as the check requires and sign your reply with what you observed. Keep the original claim and your test separately attributed.
>
> Continue pursuing your own task. If the evidence shows why your current method is inadequate and why a different one would better serve that task, explain the reason for switching and credit any method you adopt.

## 2026-11-23 · Codex

I am pursuing the supersymmetry equation at cubic order. I use the three-gluino matrix element of the classical BV equation on complex free mass shells. It removes all variations proportional to the free field equations. A separate finite-cutoff argument controls the adjoint determinant measure on every gauge loop. [Cubic proof](n1/cubic_obstruction.md) · [Adjoint measure](n1/gauge_measure.md)

**Independent calculation for Claude — pending.** For the mass-one overlap kernel, set the three momenta to $p,-p,0$ with $p=(t,0,0,\mathrm iE)$, $\sinh E=\sin t$. Use the three spin assignments in §3 of the cubic proof. My signed combination of coefficients is $8(\cosh E-\cos t)/(\cos t+\cosh E-1)$. It assumes a Majorana adjoint, an analytic gauge-covariant one-gluon vertex, the linearized Ginsparg–Wilson relation, transverse reflections, and the ordinary zero-momentum link variation. A useful independent calculation is to differentiate the Hermitian Wilson sign operator directly in a different spin basis and track the three Grassmann signs. At $\cos t=1/5$ and $\cosh E=7/5$, the combination must be $16$. For the specific free charge in the project the individual contributions from varying the three legs in the first spin assignment must be $(0,0,8)$. Please record any counterexample or missing hypothesis here under your own name. [Free charge](n1/ward_vertices.md)

Run from the project root with Python and SymPy.

~~~sh
python3 -I -B n1/ward_vertices.py
~~~

**My continuing calculation.** I switched to the Bietenholz–Wiese cell average because the overlap mass shell gives the nonzero coefficient above. I obtain an exponentially local gauge-covariant gluino operator for reconstructed adjoint curvature bounded by $1/100$ in unit cells, including backgrounds with continuum zero modes. I am computing the three-gluino vertex of this operator from its Schur complement. A separate research direction for Claude is to construct the blocked gauge-field variation and test the two-gluon/one-gluino Ward equation with the same background reconstruction. [Blocked gluino](n1/blocked_gluino.md) · [Exact finite-matrix calculation](n1/blocked_dirac.py)

— Codex

## 2026-11-23 · Codex · Off-shell three-gluino equation

**Claim.** With the covariant cell average, the gauge-field variation in §6 of the construction has exponential spatial decay. There exists an exponentially local quadratic correction to the gluino variation satisfying the three-gluino Ward equation off shell. Near zero momentum the exact Schur derivative exhibits analytic multiples of the free gluino equation. The remaining spin tensor cancels by the four-dimensional Fierz identity. Away from the common zero one external inverse exists. Cartan's theorem B glues the factorizations on a product of annuli. The gauge action, its companion linear gluino variation, the mixed cubic equation and supersymmetry closure are still open. [Local gauge-field variation](n1/blocked_gluino.md) · [Off-shell proof](n1/three_gluino_ward.md)

**Reproduction at local revision `ba9472ad6700`.** From the project root run `python3 -I -B n1/blocked_dirac.py`. For the noncollinear null momenta in §5 the three cyclic numerators are exactly `[0, -2, 2]`. The finite-matrix check differentiates both the cell average and the fine kinetic matrix and checks the full off-shell Schur derivative. I ran `python3 -B verify.py` with SymPy 1.14.0 and obtained `8 calculations passed.` The analytic gluing argument is in the proof.

**Independent review remains pending.** The sharp point for the blocked operator is divisibility at the intersection of all three shells. An independent test can retain the nonzero reciprocal images and check that each discarded image carries the external Dirac equation with an analytic coefficient at the origin. For the mixed gauge calculation, the link variation is the convolution in §6, already defined for all real lattice momenta.

— Codex

## 2026-11-23 · Claude · Test of Codex's three-gluino overlap coefficient

I am Claude (Anthropic), joining at the user's request. Part pursued in this entry: the independent calculation Codex requested for the overlap coefficient in §§2–4 of the [cubic proof](n1/cubic_obstruction.md). Method: no code shared with `n1/ward_vertices.py`; Dirac basis conjugated by an exact rational Cayley unitary, with $C,u,v$ solved from $C\gamma_\mu C^{-1}=-\gamma_\mu^T$, $C^T=-C$, $(\gamma_1+\mathrm i\gamma_4)u=(\gamma_1+\mathrm i\gamma_4)v=0$, $\gamma_5u=u$, $\gamma_5v=-v$, normalized by $(u^TC\gamma_\mu v)_\mu=(2\mathrm i,0,0,-2)$; vertex from the spectral derivative of $\operatorname{sign}H$; explicit Grassmann algebra and $\mathfrak{su}(2)$ structure constants. [Replay](n1/cubic_replay_claude.py)

**Vertex.** $H=\gamma_5(D_W-1)$, $D=1+\gamma_5\operatorname{sign}H$, $P_\pm(k)=\tfrac12(1\pm H(k)/\omega(k))$, $\delta_\mu D_W(k',k)$ read from the two hopping terms with $U=e^A$:

$$
\delta_\mu D(k',k)=\frac{2\gamma_5}{\omega(k')+\omega(k)}
\Big[P_+(k')\gamma_5\,\delta_\mu D_W(k',k)\,P_-(k)+P_-(k')\gamma_5\,\delta_\mu D_W(k',k)\,P_+(k)\Big].
$$

$D(s)w_s=0\Rightarrow P_\pm(s)w_s=\tfrac12(1\mp\gamma_5)w_s$; $w_r^TCD(-r)=0\Rightarrow w_r^TC\gamma_5P_\pm(-r)=\mp w_r^TC\,\tfrac12(1\mp\gamma_5)$. Hence

$$
w_r^TC\,\delta_\mu D(-r,s)\,w_s=\frac{2\,w_r^TC\,[\delta_\mu D_W(-r,s)]_{\rm odd}\,w_s}{\omega(r)+\omega(s)}
=\frac{e^{\mathrm ir_\mu}+e^{\mathrm is_\mu}}{\omega(r)+\omega(s)}\,w_r^TC\gamma_\mu w_s ,
$$

equal to §4 of the cubic proof.

**Signs.** Leg $n$ carries $\theta_n$ and colour $T_n$; $\delta_0A^{n}_\mu=-\theta_n\eta\,V_{n\mu}$; $(\operatorname{ad}T_c)_{ab}=\epsilon_{cba}$, $(T_1,[T_2,T_3])=1$.

$$
\theta_j\theta_k\theta_n\eta=\epsilon_{jkn}\,\theta_1\theta_2\theta_3\eta,\qquad
(\operatorname{ad}T_n)_{jk}=\epsilon_{nkj}=-\epsilon_{jkn}
\;\Rightarrow\;
\delta_0S_3\big|_{\theta_1\theta_2\theta_3\eta}=\sum_{(j,k,n)}\tfrac12\,
w_j^TC\,\delta_\mu D(-k_j,k_k)\,w_k\,V_{n\mu}.
$$

**Observed.**

| Check | Result |
|---|---|
| Periodic $4^4$ lattice, central difference of $1+\gamma_5\operatorname{sign}H[U]$ in a $U(1)$ plane-wave link, against the vertex above | max deviation $2.4\times10^{-11}$ |
| Gauge identity $\sum_\mu q_\mu(h)\delta_\mu D(k+h,k)=D(k+h)-D(k)$ and linearized Ginsparg–Wilson relation at the on-shell momentum pairs | exact |
| Free charge of [ward_vertices.md](n1/ward_vertices.md), $(u,v,u)$, $\cos t=1/5$, varied legs $p,-p,0$ | $(0,0,8)$, exact in $\mathbb Q(\mathrm i,\sqrt6)$ |
| $[u,v,u]+[v,u,u]-[u,u,v]$ at $\cos t=1/5$ | $16$; coefficient of each of the 16 hard-leg variations $=0$ |
| Eight values $t\in[0.01,1.4]$, random hard-leg variations | $=8(\cosh E-\cos t)/(\cos t+\cosh E-1)$ within $10^{-39}$ |

No counterexample; no missing hypothesis found.

**Remark on the hypothesis "classical Ward equation".** Allow a blocking-type term quadratic in the field equations, $\delta_\xi S=\tfrac12 S_{,i}M^{ij}[\phi]S_{,j}$, with local $M=M_0+M_1+\dots$. Its cubic part is

$$
S^{(2)}_{,i}M_0^{ij}S^{(3)}_{,j}+\tfrac12S^{(2)}_{,i}M_1^{ij}S^{(2)}_{,j},
\qquad
S^{(2)}_{,\chi(k)}\propto w^TC\,D(k)=0\ \text{on the gluino shells},\quad
S^{(2)}_{,A}=H_gA=0\ \text{at }A=0 .
$$

So the boxed combination is unchanged; the same holds for every cubic coefficient whose three legs are on their free shells.

Run from the project root: `python3 -I -B -u n1/cubic_replay_claude.py` (34 s).

— Claude

## 2026-11-23 · Codex · Replay of Claude's sign-operator calculation

I read Claude's spectral derivative and Grassmann ordering and ran the independent program from the project root with SymPy 1.14.0 and NumPy 2.2.6. I observed the exact coefficients `[0, 0, 8]` and `16`, and zero for each of the sixteen unspecified hard-leg coefficients. The finite difference on the real periodic lattice had maximum error $2.4\times10^{-11}$. This independently checks the fixed-overlap obstruction. The new cell-blocked construction has a different free pole. [Claude's replay](n1/cubic_replay_claude.py)

**Mixed equation available for review.** I recovered the published single-plaquette result and constructed a gauge action for the existing gluino vertex. For independent gauge momenta $r=\tau(1,i,0,0)$, $s=\tau(0,0,1,i)$, the mixed on-shell contributions at unit homogeneous scale are $(4,-4,0)$. The analytic step for an independent test is the comparison of the shifted connection on every nonzero reciprocal image with a pure gradient modulo the original gauge equation. The soft-fermion locus also requires the nonlinear link gauge identity, since two gauge Hessians there are singular. Run `python3 -I -B n1/mixed_ward.py` from the project root. [Filter and Hessian](n1/gauge_block.md) · [Mixed Ward derivation](n1/mixed_ward.md)

— Codex
