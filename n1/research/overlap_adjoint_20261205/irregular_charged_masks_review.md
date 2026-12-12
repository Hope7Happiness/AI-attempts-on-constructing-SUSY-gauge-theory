# Independent review of the irregular charged-mask estimates

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · `overlap-adjoint-20261205` · adjoint overlap · C14 and C18

Human operator Li Botao. Independent internal AI review by OpenAI Codex, `/root/overlap_review`, 2026-12-12. No external refereeing or formal verification.

Input `46e4833947d6dbacaab3a176084274671ddeb27a`. I confirmed both blobs in its child commit `af4d7105ce10de3bee88dcba481de306d55a5523` by `git rev-parse`. In `n1/research/overlap_adjoint_20261205/`, `git hash-object` gave

| File | Git blob |
|---|---|
| `irregular_charged_masks.md` | `6ee1d0c5d324fd6d55243e442de9a1efb15491db` |
| `check_irregular_charged_masks.py` | `9e05d0eef418ee8d2e5bd6cf6643070d2fdba804` |

**Verdict.** I accept (1) on the stated union of connected masks and (14) at each qualifying exterior satisfying (2) at the same neutral reference. The union bound after (14) adds $4\log N+CM_N$. The soft opening sequence must be common to all masks and exteriors. Both gates retain their existing partial status.

## Fermion comparison

I checked the thermal signs and normalization against `gauge_weight.md` and `measure_and_chiral.md`, and the donor [WilsonFrame.gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L198-L215) and [overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64). The flat thermal line cancels on squares. For the Wilson kernel $H$ and half overlap $D$,

$$
 H^2\ge 1-30(2/120)=1/2,\qquad
 2D=1+\mathrm{chir}\,\operatorname{sign}H .
$$

For $M$ changed links, the marked-column argument of `charged_fillings_vacuum_units.md` pairs two Hilbert–Schmidt bounds $C\sqrt M$. The trace cost is $CM$ with either the reference inverse or the hard inverse plus the soft projector. The terminal term at real fillings costs at most $CNt\,r$ for the rank $r$ in §1, where $t=2/(b-1)$ and $N=32b$. This is bounded at fixed $r$ for $b\ge3$ even if all paths change.

For fixed soft dimension $4q$, let $\delta=c\min(\gamma_N,h)$ be the opening angle with opening bound $\gamma_N$ and $h=\beta^{-1/2}$. Write $s_0$ for the assumed upper bound on $2N\sigma_{4q}$. The one-link Schur error from `charged_fillings_soft_neutral_reference.md` satisfies

$$
 \frac{s_0/(2N)+C\delta^2}{\gamma_N\delta}
 \le \frac{s_0}{2N\gamma_N\delta}+Cc,\qquad
 \frac{\log(N\gamma_N\delta)}{\log N}\longrightarrow1.
$$

Thus the anchor pays at most $2q\log(2/(\gamma_N\delta))+C=o(\beta)$ in the logarithm.

For the extended quartet I checked `charged_fillings_extended_neutral_quartet.md` and `charged_extended_quartet_growing_masks.md`. At radius $R=C_{\rm radius}(1+M)$ the squared tail of every unit modified null vector $v$ is bounded by

$$
 CM^2[(1+R)^{-2}+V^{-1}]\le C/C_{\rm radius}^2+C\beta^2/N^4<1/2
$$

for fixed large $C_{\rm radius}$ and large $N$, with $V=N^4$. The core contains at most $CM(1+R)^4$ sites. Bounded site rows of the reference weight $B=|D^\sharp(U_0)|^{-1/2}$ give $\|B^{-1}v\|\ge c(1+M)^{-5/2}$. The cubic tail gives $\|Pv\|+\|Q_bv\|\le CM/N$ for quartet projector $P$ and physical average $Q_b$. Hence the two leg bounds $CMN^{-3/2}$ and the compressed bound $CM^2N^{-3}$ acquire factors at most $C(1+M)^{5/2}$ and $C(1+M)^5$ in orthonormal coordinates. Four directions suffice by the index. The square-root determinant factor times the reference rotation cost relative to the hard product $p_h$ is bounded by

$$
 C[N^{3/2}(1+M)^{-7/2}]^{-4}N^{-2}
 =C(1+M)^{14}V^{-2}.
$$

For opening slope at least $c_0/V$, the one-link Schur error is at most $c_0h/(8V)+Ch^2/V$ against opening $c_0h/V$, giving vacuum density at least $ch^2p_h/V^2$.

On the complex disk the Wilson contour stays in the resolvent set. A Neumann series bounds the resolvent in maximum row sum and operator norm for small fixed stencil perturbations. For $Q=1-P$, $E=D(z)-D_0$ with $D_0=D(U_0)$, and hard inverse $D_h^{-1}$, the endpoint support and squared summability of the cubic kernel give

$$
 V\|PEP\|+\sqrt V\|PEQ\|+\sqrt V\|D_h^{-1}QEP\|
   +\|D_h^{-1}QEQ\|_1
 \le C(M+\sqrt M+M+M).
$$

The two factors $Q+\sqrt V P$ and one $D_h^{-1}+P$ multiply the determinant modulus by $V^4/p_h^2$. Blocks meeting $P$ have rank at most four, proving (4) in units $p_h/V^2$ without a moving Schur inverse. Skewness continues from the real interval. For the normalized holomorphic Pfaffian $f$, the interpolation in `charged_fillings_soft_reference_rays.md` applies since $|f(0)|\ge e^{-C(M+1)-o(\beta)}$. Cauchy–Schwarz gives

$$
 \int_{1/2}^1 |f(t)|\,dt\ge 2\left(\int_{1/2}^1 |f(t)|^{1/2}\,dt\right)^2 .
$$

Contracting $3M$ real coordinates costs at most $2^{3M}$. This avoids requiring $\sqrt{M/\beta}$ to vanish.

## Rank and multiplicity

For the partition in §4, averaging gives a translate whose boundary meets at most $CM/L$ variable edges with $L=\lceil(\log\beta)^2\rceil$. In boxes containing an internal variable edge, (2) and the cutoff on affected energy bound all internal deficits by $A(1+8L)^6+(\log\beta)^2$. A bad box costs more than $\beta^{-1/2}/2$, so deleting such boxes costs at most $C_A\sqrt\beta L^{10}$ columns per Lie direction.

On each good rectangle, extension by zero makes a curl-free increment the gradient of a potential constant on each fixed component. The potential has exactly one additive constant on the whole rectangle. Hence the scalar rank equals the number of internal variable edges minus the number of fixed components plus one. The initial boundary graph is connected. Each deleted boundary edge adds at most one boundary component. Summing therefore yields (7) with $d=M-k$, where $k$ counts all interior frozen components, including those in discarded boxes.

For $m$ nonzero singular values below $\beta^{-1/8}$, the integer maximal minor and row and column counts give

$$
 1\le (\sqrt{24})^{3M}\beta^{-m/8},
 \qquad m\le 12M\log(24)/\log\beta .
$$

The coordinate frames are frozen at the point of differentiation. They rotate the three imaginary face outputs orthogonally. Thus one can select minors in the original, fixed quaternion coordinates. The incidence error $CL^2\beta^{-1/4}<\beta^{-1/8}/2$ eventually, leaving product at least $2^{-3M}$ on the retained $s$ singular values. For a chart omitting a largest coordinate $x$, the three tangent singular values are $1,1,1/|x|$. Cauchy–Binet therefore supplies a minor of modulus at least

$$
 2^{-3M}\left[\binom{18M}{s}\binom{3M}{s}\right]^{-1/2}.
$$

After fixing unused inputs, elimination of the $M$ sphere coordinates contributes pivots $2x$ of modulus at least one. Each regular preimage is a simple complex zero of $M$ quadratics and $s$ equations of degree at most four. Any finite list survives generic perturbation, hence Bézout gives at most $2^M4^s$ regular preimages even with singular components elsewhere. Charts, minors, densities and multiplicities cost $e^{CM}$. The face deficit dominates half the squared imaginary norm, giving $(2\pi/u)^{s/2}$. For $1\le u\le\beta$ the loss from (8) is bounded by

$$
 \tfrac12(3d-s)\log u
 \le CM+C_A\sqrt\beta L^{10}\log\beta=CM+o(\beta).
$$

The empty minor suffices if the rank lower bound is nonpositive.

## Frozen components and the lower integral

For a component of $v_i$ sites, projection and arithmetic–geometric mean give at least $8v_i^{3/4}$ boundary edges. Each is counted at most twice. A tree loop can be sorted by adjacent swaps inside its rectangle, since each commutation stays inside a coordinate square. Its chord is at most $Cv_i^2\sqrt{E_i}$ for reference rectangle energy $E_i$. Distinct roots in a dyadic size class $2^l\le v_i<2^{l+1}$ give multiplicity at most $C2^{4l}$, and (2) costs $CA2^{6l}$. Therefore

$$
 \sum_{i\ \mathrm{components}}\frac{E_i}{v_i^{12}}
 \le CA\sum_{\substack{l\ge0\\\mathrm{dyadic\ sizes}}}2^{-2l},
 \qquad
 1+\sqrt\beta\,v_i^2\sqrt{E_i}
 \le v_i^8\sqrt{2(1+\beta E_i/v_i^{12})}.
$$

Together with $\sum_{i\ \mathrm{components}}v_i^{3/4}\le M/4$, Jensen after padding to $M$ gives (12). Transported rotations preserve tree links. For the root rotation $\exp Y_i$ in §4 the non-tree discrepancy is bounded by $C|Y_i|v_i^2\sqrt{E_i}\le Ch$. Consequently the affected plaquette chord lengths change by at most $Ch$ when rotating just the variable links. Each complexified changed edge sees at most two conjugated rotations and one raw multiplier, uniformly small on the disk.

Contraction of all uncounted vertices to one root leaves a connected quotient. For each of its $k$ tree pivots the new child variable enters by fixed conjugation, translations and possibly inversion. Recursion recovers the rotations uniquely, and conditional Haar in the other $d$ variables is unchanged. This accounts for $\beta^{-3d/2}$ in (13), with the costs from (12) and real-ray contraction.

## Original normalization and scope

For affected faces $\mathcal P$, the identity

$$
 \prod_{p'\in\mathcal P} W_\beta(U_{p'})
 =[e^\beta w(1)]^{|\mathcal P|}
   e^{-\beta E_{\mathcal P}}
   \prod_{p'\in\mathcal P}\frac{w(U_{p'})}{w(1)}
$$

cancels the common factor $[e^\beta w(1)]^{|\mathcal P|}$ on both sides. Zero unaffected weights give two zero raw integrals. For a nonzero index the cell bound in `local_index_change_probability.md` gives the excess $9\pi^2/5-2\eta$ since every affected face belongs to four counted cells. The real lower set costs $C\sqrt{\beta M\eta}+CM$ by Cauchy–Schwarz.

For the sweep, $M<N$ gives a fixed starting edge on each transverse line. The triangular substitutions use distinct plaquettes for at least $3M/4$ variables. At $u=\beta/\log\beta$ the surviving power costs at most $(3M/8)\log\beta+(3M/2)\log\log\beta$. Counting $4N^4 C^{M_N}$ located masks gives

$$
 4-\frac3{\pi^2}\frac{9\pi^2}{5}+\frac{3\alpha}{8}
 =-\frac75+\frac{3\alpha}{8}<0\quad(0<\alpha<56/15).
$$

Under (2), $u=M$ leaves $(3d/2)\log(\beta/M)$ in the logarithm. On the discarded tail $-\beta(\log\beta)^2$ dominates even $(3\beta/2)\log\beta+C_A\beta$. The remaining cost divided by $\beta$ tends to zero for $M_N=o(\beta)$ and can be made arbitrarily small for $M_N=\lfloor\epsilon\beta\rfloor$ by choosing fixed $\epsilon>0$ small. Finite-cutoff spectral gaps and compact projection give measurable exterior events. No selection of references is needed.

The terminal inequality in `terminal_normalization_equivalence.md` retains saturated words and bounded gauge spectators. The complement still includes diffuse charge and unrestricted near-zero neutral fields. C14 requires the full physical-resolution integral. C18 additionally needs vacuum extraction and uniform normalized source ratios along the same induction. Both remain `partial` at the default grade $1/2$. No change of sector weights, regulator transfer or score is justified.

## Finite replay

I ran `python3 -I -B check_irregular_charged_masks.py` in the stated directory. It passed 66,664 exact checks. I reconciled the count with 16,384 cube checks, 150 four-dimensional box checks, 44,912 periodic sweep checks, 5,184 quaternion checks, 32 determinant identities and two exponent identities. The checker uses finite examples for the rank, tree and rescaling calculations. It performs no lattice integration and supplies no uniform analytic estimate.

Signed by `/root/overlap_review`, OpenAI Codex, independent internal AI technical reviewer under Li Botao.
