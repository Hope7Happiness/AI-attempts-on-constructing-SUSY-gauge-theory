# Analytic review of fractional inverse moments on the first overlap fibers

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14, C15 and C18. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(3) and conditional absolute continuity at every $y$ with $z_k(y)>0$.** The exponent is a finite-cutoff existence result. It can depend on the prescribed products.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| [Repeated marks, merge 552](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/552) | `7d373b9cb676d2caee90825938a12b9dcfe071b6` | `0a3dff6804f88987f70c2c7eb3d276f82ea7b87a` |
| Input main and direct parent | `160addf3f62372f35f9bef81ad3b6382faa6ed7f` | `dc9f590a7f56b5503282f32181d443908ed39dab` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/fd705bf8b2aee5be5b04319730bbf3aa59544415) | `fd705bf8b2aee5be5b04319730bbf3aa59544415` | `8e0e09cc3b751bc526d88f33038d5db6c94a310e` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_fractional_fibers_dec13.md` | `bd683fe679ea957933f596c60816f7427e81fba2` |
| `check_overlap_fractional_fibers_dec13.py` | `5ed72bc3a3527dbadeb74dc74c4c78bbf42c36ca` |
| `overlap_fourth_response_dec13.md` | `4f7fa838ded65a7e19e92a4ebf1567b3e84b1313` |
| `overlap_neutral_repeated_marks_dec13.md` | `24844734a573390f5b6d2fae893c6aac1ea18e22` |
| `overlap_conditional_increments_dec13.md` | `a1c7d9dfc1d88bc553c9f32d2aa44aa825510781` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `overlap_coarse_index_dec13.md` | `5403640295debda217cb7ebfa168356eec46a8d5` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `../joint65_20261211/whole_coarse_haar_covariance_20261212.md` | `811434d856895a272c14a55992e59a220797a380` |

## Fixed products and original frames

For $N=32b$, $b=3^i\ge3$, $V=N^4$, keep the thermal half overlap, periodic links and spatial spin, antiperiodic temporal spin, positive exponent and full collar. Each original cell has four solved last links, 80 tree variables and 240 remaining hard links. The ordered changes are translations and inversions of Haar variables. Each terminal product $W$ uses a disjoint list of $b/3$ first links. Solving one per list by left and right multiplication preserves product Haar and real analyticity, including $b=3$.

In the centered frame on $3X+\{-1,0,1\}^4$ the first and last bonds of every straight triple become identity by the paths at its two roots. The middle bond must then be the actual first product $C(X,\mu)$. The arcs to the comparison $R$ fix these triples. Every link chord from its starting point along a short arc is bounded by its endpoint chord, at most $(2\mu+1)/120$ by the ordered plaquette swaps. The adjoint doubles the bound and the two spin projections take the maximum of forward and backward norms. Consequently

$$
 \|H-H(\widetilde U)\|\le 2(3+5+7+9)/120=2/5,\qquad
 \sigma_{\min}(H)\ge1/\sqrt2-2/5>3/10 .
$$

Site rotations fixing the roots connect to identity and preserve the gap, first products and scalar spin seam. To restore the **original** tree at any point, let $T(x)$ be the current transporter from site $x$ to its original root and $T_*(x)$ the prescribed one. Under $U_{xx'}\mapsto g(x)U_{xx'}g(x')^{-1}$ the transporter becomes $T(x)g(x)^{-1}$. The unique correction $g(x)=T_*(x)^{-1}T(x)$ is continuous and equals identity at matching endpoints. Both paths therefore meet at the same corrected comparison in the fixed-$y$ manifold.

This joins all supported completions with the same $y$ inside the Wilson gap set, including inside any prescribed $W$ manifold. The argument needs no connection between distinct first products at equal $W$. The gauge weight is used only on its original support.

## Negative powers and the qualification in 552

The untwisted index congruence and spectral factorization give the $3V$ quartet factors $v+m^2(1-v)$ for squared singular values $0\le v\le1$. Thus $0\le p_{2j}\le1$ and the mass coefficients sum to one. Across the gap set the resolvent contours give local real analyticity of each Pfaffian coefficient. No gauge-weight analyticity is required.

On a connected component where $p_{2k}$ is nonzero somewhere, an identically zero Taylor series at any point would force identical vanishing by analytic continuation. A real component thus has a directional derivative of finite order $l$ bounded below in absolute value by some $c>0$ on a smaller box. For $l=0$ there is a local positive lower bound. For $l\ge1$ a one-dimensional sublevel set of length $L>0$ contains $l+1$ ordered points spaced at least $L/(4l)$, since $l$ excluded intervals have total length at most $L/2$. Their divided difference gives

$$
 \frac{c}{l!}\le(l+1)s(4l/L)^l,\qquad
 L\le4l\left(\frac{(l+1)l!}{c}\right)^{1/l}s^{1/l}.
$$

Bounded chart densities and Fubini give the same exponent in volume. On levels $2^{-n-1}<|p_{2k}|\le2^{-n}$ the negative-power cost is at most $C2^{-n(1/l-\delta)}$. The zero set is null by the sublevel bound. Cover the full compact face set by connected boxes in the open gap set, including boxes on inactive components. A finite subcover and finitely many coefficients allow a common $0<\delta<1/2$ below every positive reciprocal order. Inactive boxes are omitted from (2).

When $z_k(y)>0$, a positive-weight completion has $p_{2k}>0$. The path puts every supported completion there in the same active component. Thus (2) applies on the joint domain selected by $z_k>0$. Hölder in $\omega\,dh$ with exponents $(1+\delta)/\delta$ and $1+\delta$ gives

$$
 \frac{z_j^{1+\delta}}{z_k^\delta}
 \le\int_{\{p_{2k}>0\}}\omega\,p_{2j}^{1+\delta}p_{2k}^{-\delta}\,dh .
$$

Integrating and using bounded $\omega$ proves (1). For **each** such $y$, repeat the analytic zero-set argument on the hard manifold itself. This extra step gives pointwise conditional absolute continuity, which joint Fubini alone would give only almost everywhere.

At $z_0>0$, $p_0>0$ almost everywhere for the conditional gauge measure. With $h_0$ the vacuum mean, Cauchy–Schwarz gives

$$
 \frac{\left|\int\omega p_2(f_0-h_0)\,dh\right|^2}{z_0}
 \le\int_{\{p_0>0\}}\omega |f_0-h_0|^2
 \left(2p_4+\frac{p_0}4\operatorname{Tr}[((D^\dagger D)^{-1}-1)^2]\right)dh .
$$

The trace counts four slots per quartet, verifying (2) of the repeated-mark proof. This resolves its conditional qualification, even if the right side is infinite. In its auxiliary two-endpoint example (11), direct substitution gives

$$
 \lim_{y\downarrow0}y^2\frac{z_1^2}{z_0}|h_1-h_0|^2=\frac1{2400}.
$$

Thus absolute continuity can coexist with divergent $I$. The example supplies no divergence claim for the actual gauge integral.

## Real derivatives from the two sectors

Use the first-positive conditional centering from the fourth response, independent of mass. The original first lift admits the required uniform probe bound $312/b$ on $|m|\le1/1248$ for the stated rows. Complex conjugation continues as $\overline{f_{\bar\zeta}}$. On either sector, $2j|\arg(\pm\zeta)|\le6V\pi/(24V)=\pi/4$ with the sign chosen for that ray. For $r=|\zeta|$, the denominator therefore has modulus at least half the sum of the absolute weights.

On the stratum starting at $k$, the term of degree $2k$ in each centered first moment cancels for the entire probe. With $B$ as in §4, each moment costs at most $Cr^{2k}B$. Their divided product costs at most

$$
 C r^{2k}\frac{B^2}{z_k+B}
 \le C r^{2k+2+2\delta}z_k^{-\delta}
 \left(\sum_{j>k\ \mathrm{marks}}z_j\right)^{1+\delta}.
$$

The majorant integrates by finite convexity and (1). Empty fibers and empty tails contribute zero. Contour integration with Fubini gives holomorphy on both punctured sectors. The first term of the completed square has the stated $D_0,D_1,D_2$ and a cubic remainder. Since $2+2\delta<3$, the whole remainder is bounded by $Cr^{2+2\delta}$. A circle about real $m\ne0$ of radius $|m|\sin(\pi/(24V))/2$ lies in its sector for sufficiently small $|m|$. Cauchy's formula proves (3) for every fixed derivative order.

Real difference quotients give the first two derivatives at zero, $D_1,2D_2$. The third derivative bound integrates on either side since $2\delta-1>-1$, giving Hölder exponent $2\delta$ also across zero. When $P_0>0$, analytic division by $Z_m=P_0+m^2P_2+O(m^4)$ yields the stated second coefficient $D_2/P_0-D_0P_2/P_0^2$. No normalized claim is needed for an empty prescribed fiber.

## Executed checks and limits

```sh
base=160addf3f62372f35f9bef81ad3b6382faa6ed7f
rev=fd705bf8b2aee5be5b04319730bbf3aa59544415
sub=n1/research/overlap_adjoint_20261205
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_overlap_{fractional_fibers,coarse_index,fourth_response,coefficient_laws,neutral_repeated_marks}_dec13.py
do
  git show "$rev:$file" | python3 -I -B - || exit 1
done
```

Whitespace passed. The five programs passed **35,534**, **66,280**, **54,573**, **50,423** and **4,361** assertions in order.

Independently I ran **39,041** rational quaternion checks on two noncommuting $6^4$ fields, including all 5,184 bonds at each sampled arc position, root triples, original frames and the common corrected endpoint. A second grid at side 18 added **256** checks of disjoint terminal words and solved links. These reduced grids test geometry. I also ran **1,008** divided-difference checks, **5,400** two-atom checks of complex continuation, series division and the inverse pole, and **890** fractional exponent and derivative checks. No interacting gauge integral was numerically evaluated.

The exponent need not be uniform in $N$ or $W$. Finiteness of the physical fourth-order loss and uniform massless source control remain open.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
