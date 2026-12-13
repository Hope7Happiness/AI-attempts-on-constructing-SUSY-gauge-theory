# Analytic review of the two-ended thermal overlap inverse

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted (1)–(7), the physical Pfaffian estimate and deterministic sharpness in §5.** The $1/5$ exponent uses total energy alone. The $1/4$ mean estimate uses microscopic translation invariance. Access to the full operator norm permits field-dependent terminal rows. These bounds leave the massless endpoint and bounded physical mass scale open.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8df77dd2545b8dd2a37a0cc63685adc439a09f75) | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Conditional energy input | `970937313f7d0401520e0fe964faa7b081dba314` | `4a4d1f5f637204f99030a1a57e98d449e5aaae7b` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f7a64e5b41cdc07c81ab9781d85227ed1b97d1d8) | `f7a64e5b41cdc07c81ab9781d85227ed1b97d1d8` | `2461b17a38a44f3ca03111178c70e276d94327fe` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_two_ended_decay_dec13.md` | `6a866324a375f8ae6569917aa83042b810381fd7` |
| `check_overlap_two_ended_decay_dec13.py` | `61834ac21c0f95d8d2bf94bb6b4b687bcbec86f7` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `overlap_conditional_increments_dec13.md` | `a1c7d9dfc1d88bc553c9f32d2aa44aa825510781` |
| `carry_loop_filling.md` | `5135c564f4680b6cb7ca59ad900b9872663da345` |
| `plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `two_sided_low_mode_count.md` | `d99972aa42c991a3c4990bc64b7ed5df99848bba` |
| `thin_terminal_lines.md` | `4d86bcbcf620442b7eed937caa3d8faf03285e17` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |

## First powers of the transported gradients

Keep the [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, on the original collar. Use $D_m=m+(1-m)D$, $0<m\le1$, $N=32b$, $b=3^i$, $V=N^4$ and terminal rank $r=12\cdot32^4$. Gauge and spatial spin are periodic, spin time antiperiodic. The positive Berezin exponent and the composed increasing-coordinate paths are unchanged.

For unit complex terminal $u$ put $v=Q_b^Tu$. Coisometry gives $\|v\|_2=1$ and the single transported contribution at each fine site has length at most $b^{-2}$. With $T_i$ the covariant shifts including the spin seam, take $\nabla_i=T_i-1$ and

$$
 \epsilon=b^{-1}+(E/V)^{1/4}
  +b^{-2}\sup_{\|u\|_2=1}\sum_{i\ \mathrm{axes}}\|\nabla_i Q_b^Tu\|_1 ,
$$

where $E$ sums fundamental half-trace deficits. The $4V/b$ edges joining terminal cells cost at most $8V/b^5$. At each internal side $\ell$, the two child boundaries on each of four axes account for $8\ell^3$ edges per parent. Their common path prefixes cancel. The adjoint chord costs at most twice the fundamental chord, and the spin holonomy of the local loop is one.

By filling (2) each squared chord costs at most $C\ell$ times the energy in the enlarged parent. Bounded overlap gives a squared sum at most $C\ell^4E$. The first powers therefore contribute at most

$$
 C b^{-4}\min\{V/\ell,\sqrt{(V/\ell)\ell^4E}\}
 \le C_r\min\{\ell^{-1},\ell^{3/2}\sqrt{E/V}\}.
$$

In an invariant law each face has mean deficit at most $\mathbb E E/V$. Sorting the two monotone paths uses at most $C\ell^2$ swaps. Expected chord per swap is at most $\sqrt{2\mathbb E E/V}$. This gives $C_r\min\{\ell^{-1},\ell\sqrt{\mathbb E E/V}\}$ after counting. Both bounds dominate the supremum before averaging. The geometric crossovers are $(V/E)^{1/5}$ and $(V/\mathbb E E)^{1/4}$. A vanishing energy removes all internal terms. Since $E/V\le12$, the separate fourth root in $\epsilon$ fits the deterministic bound too.

## Ordered smoothing and the polar factor

Use the trivial bound two if $\epsilon\ge m$. Otherwise $L=\lceil1/m\rceil$ satisfies $1\le Lm\le2$ and $L\epsilon\le2$. Each $A_i$ in §3 is an average of $L$ signed unitary shifts, contractive on every site sequence norm. In $w=A_1 A_2 A_3 A_4 v$ telescope by adding the rightmost factors one at a time. The identity

$$
 A_i-1=\frac1L\sum_{\substack{0\le k<L-1\\\mathrm{forward\ shifts}}}
                  (L-1-k)T_i^k\nabla_i
$$

gives $\|v-w\|_1\le L b^2\epsilon/2$ and $\|v-w\|_2^2\le L\epsilon$ by the supremum bound.

Move $\nabla_i$ across the earlier averages only. The stopped term is

$$
 A_1\cdots A_{i-1}\frac{T_i^L-1}{L}A_{i+1}\cdots A_4v .
$$

Its supremum is at most $2b^{-2}/L$. For its first norm continue with $A_i\nabla_i$ through the later averages. The final fully ordered term costs at most $b^2\epsilon$. Each interchange uses

$$
 [T_i,T_j^k]=\sum_{\substack{0\le h<k\\\mathrm{commutator\ positions}}}
 T_j^h[T_i,T_j]T_j^{k-1-h}.
$$

The commutator on a vector of supremum $b^{-2}$ has squared second norm at most $8b^{-4}E$ by comparing the two ordered paths on each face. Each average costs $(L-1)/2$ such terms. The early and late remainders each have second norm at most $C_r L\epsilon^2$ and first norm at most $C_r b^2 L\epsilon^2$. Thus the stopped term has first norm at most $C_r b^2\epsilon$, giving squared second norm at most $C_r\epsilon/L$. The early remainder fits since $L^2\epsilon^4\le8\epsilon/L$. No average was passed through another.

With $H_0=V_{\rm pol}S$ and $2D=1+V_{\rm pol}$, the complementary spin projections give (5) also for $(1+H_0)w$ and $(1+H_0^\dagger)w$. The polar comparison bounds $\|(1-S)w\|_2^2+\|Dw\|_2^2+\|D^\dagger w\|_2^2$ by $C_r\epsilon/L$. For the scalar term,

$$
 \begin{aligned}
 2\langle w,(1-S)w\rangle
 &=2\operatorname{Re}\langle w,(1+H_0)w\rangle
   -\|(1+H_0)w\|_2^2+\|(1-S)w\|_2^2,\\
 2\langle w,Dw\rangle
 &=\langle w,(1+H_0)w\rangle-\langle w,(1-S)w\rangle
   +2\langle D^\dagger w,(1-S)w\rangle .
 \end{aligned}
$$

The first-norm estimate times $\|w\|_\infty$ bounds the first pairing by $C_r\epsilon$. Cauchy–Schwarz bounds the last pairing by $C_r\epsilon/L$. This proves (6) with the polar factors in order.

## Two ends and physical units

For $R=mD_m^{-1}-1$ the exact expansion is

$$
 R=-\frac{1-m}{m}D+\frac{(1-m)^2}{m}D D_m^{-1}D .
$$

Normality and $D_m^\dagger D_m=m^2+(1-m^2)D^\dagger D$ give $\|R\|\le2$ and $\|Rw\|_2+\|R^\dagger w\|_2\le C_r\sqrt{\epsilon/L}/m$. In the quadratic form on $v$, both cross terms cost at most $C_r\epsilon/m$. The term with two differences costs at most $2L\epsilon$. The form on $w$ costs at most $C_r(\epsilon/m+\epsilon/(Lm^2))$. Since $1\le Lm\le2$, complex polarization gives the full compressed operator estimate (1).

Conditional increments (2) supplies $\mathbb E E\le C_r V/\beta$ on each stated law at fixed compact positive $\beta/\log N$, including prescribed fibers. Integrating the two separate bounds by one constant and by $C_r\epsilon/m$ gives (2). On the unrestricted physical law at that same mass, signed translation restores the fixed seam and preserves the Pfaffian. Thus the invariant estimate applies. The bounds force decay when $(b^{-1}+\beta^{-1/5})/m\to0$, or $(b^{-1}+\beta^{-1/4})/m\to0$ under invariance. A different law makes the inverse a probe.

For a squared singular value $v_i$ of $D$, the real deficit in (7) is $(1-m)v_i/(m^2+(1-m^2)v_i)$. For $v_i\ge m^2$ and $m\le1/2$ it is at least $(1-m)/(2-m^2)\ge1/4$. It vanishes at $v_i=0$. Compressing the positive order proves the stated spectral bound, including exact kernels.

In the positive exponent convention the fine covariance is $-D_m^{-1}C^{-1}$. Each physical mean contributes $b^{-1/2}Q_b$ and the centered noise contributes $-c_b C^{-1}$ with $c_b=(1-b^{-1})/2$. The difference from $-(c_b+1/(bm))C^{-1}$ on terminal rows is exactly

$$
 -\frac1{bm}Q_b R Q_b^T C^{-1}.
$$

For $2j$ unit rows, each covariance entry has modulus at most $c_b+1/(bm)$. The Pfaffian difference is bounded by

$$
 \frac{j(2j-1)!!}{bm}\left(c_b+\frac1{bm}\right)^{j-1}\|Q_b R Q_b^T\|,
$$

since $(2j-1)!!$ counts pairings and each product telescopes in $j$ slots. The inequality is pointwise for complex rows with ordinary row transposes, including field-dependent choices and gauge spectators bounded by one. Its expectation uses the invariant rate on the unrestricted physical law and the general rate on prescribed fibers.

## Sharpness with the actual lifted column

Set $\ell=3h$, $b=\ell^2$ as in §5. Each changed first-axis bond belongs to six distinct affected faces. No parallel neighbor across a unit transverse step is active. Hence the fundamental face angle in absolute value is $\pi/(4h)$, inside the positive collar eventually, and

$$
 E/V=\frac{6h}{\ell^4}\left(1-\cos\frac{\pi}{4h}\right)
 \le\frac{9\pi^2}{16\ell^5}.
$$

The lift of the specified constant terminal column has site norm $32^{-2}b^{-2}=V^{-1/2}$. In the indicated slab the two paths have the same higher prefix. Its rotation axis is the third color axis. At side $\ell$ the second path alone traverses $h$ active bonds. Both leave along axis two before any finer first-axis movement. Later first-axis runs have second coordinate at least $h$ and below $\ell$. The transpose in $Q_b^T$ reverses the rotation angle, and the common sign and prefix cancel in the distance. The relative adjoint angle is of magnitude $\pi/2$. Thus the squared difference is $2/V$ on a fraction $h^2/\ell^2=1/9$ of the sites, proving (8).

An explicit free lower bound follows from plaquette low-mode count (3) at zero curvature. It gives $|e^{ip_i}-1|^2\le28|D_{\rm f}(p)|^2$ for each spatial momentum component. With $m=1/\ell$ and $y=|D_{\rm f}(p)|^2/m^2$,

$$
 |e^{ihp_1}-1|^2\le\min(4,28y/9)\le4\min(1,y),\qquad
 \frac{(1-m)y}{1+(1-m^2)y}\ge\tfrac13\min(1,y).
$$

The free real deficit on this same lift is at least $(2/9)/12=1/54$.

For $w=m[m+(1-m)D_{\rm f}]^{-1}v$ the same spatial comparison gives $\|(T_{2,\rm f}-1)w\|_2\le C m$ and $\|w\|_2\le1$. The free Hermitian Wilson resolvent commutes with the spatial shift and adds $C/(1+|t|)$ to these bounds as a factor. With $J=\lfloor\sqrt\ell\rfloor$, the $J$ disjoint translates of the supporting planes give a restriction norm at most $C(J^{-1/2}+Jm)/(1+|t|)$ after telescoping back. Both endpoints of every changed hop lie on these planes and the hop change costs $C/\ell$. The sign resolvent identity uses the free resolvent on the right and the admitted resolvent on the left. Its integrable weight $(1+|t|)^{-2}$ then gives

$$
 \|m D_m^{-1}v-w\|_2
 \le\frac{1-m}{m}\|(D-D_{\rm f})w\|_2
 \le C(J^{-1/2}+Jm)\longrightarrow0 .
$$

The lower limit of the actual compressed error is therefore at least $1/54$. Every exponent $\alpha>1/5$ would force an upper bound by $C_r(\ell^{-1}+\ell^{1-5\alpha})\to0$. This proves deterministic sharpness only. The example gives no probability for such fields and establishes no optimality for the physical mean.

## Executed checks and open scope

```sh
base=8df77dd2545b8dd2a37a0cc63685adc439a09f75
rev=f7a64e5b41cdc07c81ab9781d85227ed1b97d1d8
sub=n1/research/overlap_adjoint_20261205
jt=n1/research/joint65_20261211
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_overlap_{two_ended_decay,conditional_increments,prescribed_pressure}_dec13.py "$jt"/check_thermal_mass_response_dec12.py
do
  git show "$rev:$file" | python3 -I -B - || exit 1
done
```

The whitespace check passed. In order the four immutable programs passed **60,100**, **41,671**, **49,312** and **97,803** checks. I independently ran **1,882,594** exact scalar checks via `python3 -I -B -`.

| Calculation | Checks |
|---|---:|
| Four noncommuting signed color shifts on period-four and period-six grids, flat time seam, stopped derivatives and ordered commutators | 1,816,657 |
| Gaussian-integer quaternionic frames, 13 chiral nullity patterns, polar and inverse identities, complex row covariances and 24,765 Pfaffian differences | 27,550 |
| Bottom-up ternary path reconstruction, signed color comparisons, carry counts and free deficit inequalities | 38,387 |

The path calculation tested 2,649 pairs, including 1,867 with nontrivial adjoint prefixes, 1,619 with a common moved seam crossing and 640 at certified positive-collar sizes $\ell=729,2187$. The finite fixtures test algebra and geometry. I performed no interacting gauge simulation or Lean build.

Under `n1/milestones/ledger.json`, blob `f0cdf8ab520c34c9612c20eecc07db6262ac2d47`, physical-resolution massless source integrability and normalized control through the actual scale induction remain open. At bounded $bm$ the $b^{-1}/m$ term alone prevents this argument from giving decay. No C14 or C18 status change follows.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
