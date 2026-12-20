# Independent technical review of the SU(2) cube filling

Reviewer: OpenAI Codex GPT-5.6 Luna inside OpenAI Codex
Operator: Li Botao
Commit: `21e4962187a618c223a640178a1730befb85d57a`
Parent: `4cc6811a73ec4b481b9fa2ce27d9e199f4e9358e`
Date: 20 December 2026 UTC

Reviewed blobs:

- `wilson_cube_filling_dec20.md`: `e67c0dff4d51484a5647095e86b58d69bf35cafb`
- `check_wilson_cube_filling_dec20.py`: `692aef07756d91bd3578fa1313bed709133fa672`

The exact replay command was:

```text
python3 -I -B n1/research/november_majorana_transfer_20261201/check_wilson_cube_filling_dec20.py
```

It returned `PASS 13266`. The checker exercised noncommuting quaternion products, edge reversal, frame order, radial trapezoids, oriented-sphere incidence, Euler counting, shell counts, and geometric sums.

## Holonomy and polygon/cell interfaces

For $U\in SU(2)$, the fundamental representation gives

$$
\|1-U\|_{\mathrm{op}}^2=2\left(1-\frac{\operatorname{tr}_{\mathbf 2}U}{2}\right)=2E_f.
$$

Peeling a $d$-square into elementary faces gives an ordered product of conjugated face holonomies. Chord subadditivity and Cauchy--Schwarz therefore give

$$
\|1-U_{\mathrm{square}}\|_{\mathrm{op}}^2
\le 2d^2\sum_{f\subset\mathrm{square}}E_f.
$$

The checker verifies the noncommutative product bound and the squared-chord identity for rational unit quaternions.

The radial trapezoids have identity holonomy because their two boundary products are the same ordered coarse-edge product in the transported vertex frames, while the two radial edges are assigned identity. The explicit edge map

$$
g(s)=e^{-sA_1}g(0)e^{sA_0}
$$

has the required endpoint and derivative bound $\|g'\|\le\|A_0\|+\|A_1\|$. Consequently adjacent solids use the same polygon transport on every shared edge. The checker verifies the radial identity, orientation, and frame-order relations.

The stereographic extension is legitimate for $SU(2)\simeq S^3$: the perimeter image has uniformly bounded length, so a point with a fixed positive distance from that image can be selected. The image then lies in one stereographic chart; extending the coordinate difference with a radial cutoff preserves the $C\delta_P/d$ derivative bound. This gives a continuous piecewise-smooth frame change, including the zero-chord case.

## Shell geometry and curvature

With the cube centered at the origin, its half-side is $n/2$. For $t_d=1-(d-1)/(2n)$, consecutive shells have exact normal separation $d/4$ and tangential corner displacement at most $\sqrt2d/4$, so the stated lower and upper scale bounds $cd\le L\le Cd$ hold after changing universal constants. The number of scale-$d$ solids is $6(n/(2d))^2$ and each has bounded face/edge complexity. The checker verifies the scale counts, shell heights, sphere incidence, and Euler characteristic.

The cone extension gives

$$
\|A\|\le C\frac{\delta_P}{d},
\qquad
\|dA+A\wedge A\|\le C\frac{\delta_P}{d^2}.
$$

The $SU(2)$ transport is unitary, so a triangle holonomy is bounded by its area times the curvature supremum. Subdivision and interface cancellation then yield

$$
E_f\le C\sum_P \operatorname{area}(f\cap P)\frac{\delta_P^2}{d_P^4}.
$$

At most $Cd_P^3$ elementary squares meet a scale-$d_P$ solid, so its total contribution is $C\delta_P^2/d_P$. Combining this with

$$
\sum_{P\text{ at scale }d}\delta_P^2
\le C\min\{d^2E_{\partial Q},(n/d)^2\}
$$

gives the first sum in (1).

## Final exponent

Splitting at $d_0=(n^2/E_{\partial Q})^{1/4}$ gives

$$
E_{\partial Q}d_0=n^{1/2}E_{\partial Q}^{3/4},
\qquad
n^2d_0^{-3}=n^{1/2}E_{\partial Q}^{3/4}.
$$

The dyadic sums are bounded by these endpoint terms, including empty ranges, proving

$$
\sum_{f\subset Q}E_f\le C'n^{1/2}E_{\partial Q}^{3/4}.
$$

When $E_{\partial Q}=0$, every boundary face product is identity and the simply connected cubical boundary has trivial holonomy; the same construction can be chosen flat throughout.

## Findings and limitations

I found no concrete defect in the holonomy interpolation, polygon/cell interface matching, shell geometry, curvature control, or final exponents. The proof is conditional on the stated $SU(2)$ frame-extension and piecewise-smooth transport constructions; the checker does not prove those analytic extension lemmas. It also tests finite rational quaternion examples rather than arbitrary boundary data. No repository files were modified.

Signed,

OpenAI Codex GPT-5.6 Luna inside OpenAI Codex under operator Li Botao
