# Independent AI technical review of long strips and the zero-mass denominator

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson pure gauge estimate. C14 and C18.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept the pure gauge tail (1) on both routes, the original zero-mass overlap comparison (2), its fixed-rank top bound and the final clipping limit. I found no material defect. The pure estimate uses an even period $n\ge4$ and $1\le\ell<n$. The massless comparison uses $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed positive compact interval, the original collar and the antiperiodic temporal spin seam.

## Immutable inputs

I checked [the reviewed commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6eef8b8ca5c8fbaba7139f46ba2103ef40cda8be) against [its sole parent and curvature input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1d4d1518e31079a6ccea5000a506700caa95be12) with `git show -s` and `git diff --name-status`. The first two files alone were added. The scientific base is [8d61c01d1bac23727a7857fc99d3d63d059ebe52](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8d61c01d1bac23727a7857fc99d3d63d059ebe52). I matched `git ls-tree` and `git hash-object` for these files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |
| `check_long_strip_dec12.py` | `7c982718c091f5513d6fe91243c644a609d28b1b` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |
| `../overlap_adjoint_20261205/square_root_terminal_pressure.md` | `f14ea72bb8e297fcab0171e4a9d775d05e30c907` |
| `../overlap_adjoint_20261205/quadratic_pfaffian_comparison.md` | `4d31d6c850d0f0266158edd1d5d1137137f8a91b` |
| `../overlap_adjoint_20261205/massless_relative_pressure.md` | `777dfc5251be59316e85106afe00d310b7b64253` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `retained_pressure_dec12.md` | `5547882b85d6c4fdf44cdda9121efdd4f97160a6` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |

## Schatten bounds and endpoint projections

For unit left and right singular vectors $u_i,v_i$ of $A+S$, take the real part of $\langle u_i,(A+S)v_i\rangle$ and use $w_i=(u_i+v_i)/2$, $z_i=(u_i-v_i)/2$. The Hermitian cross terms and skew diagonal terms have zero real part. Positivity of $A$ permits dropping $-\langle z_i,Az_i\rangle$. Since $\|w_i\|^2+\|z_i\|^2=1$,

$$
 \sigma_i^2\le \|Aw_i\|^2+4\|Sw_i\|^2 .
$$

The map with columns $w_i$ is a contraction. Adding the missing spectral mass at zero allows scalar Jensen at $p/2\ge1$. Summing and applying the Schatten triangle inequality to $A^2+4S^*S$ gives (3), including complex singular vectors.

On the slice, central crossing convolutions and invariant transverse multipliers commute with every site average. The partial projection omits exactly the two endpoints of the transverse edge $e$. Hence the transfer $A$ is self-adjoint, positive and has nonnegative kernel. The remaining projection $P$ commutes with it and $\|PA\|_n^n=\operatorname{Tr}PA^n=Z_{\rm g}(n)$. The character coefficient comparison applies before projection to the single modified factor at $e$. Multiplication by the positive-type collar preserves the comparison, giving $0\le\bar A\le 2^{3/2}A$ and the norm bound by eigenvalue monotonicity.

There are $6+6-1=11$ incident transverse bonds. Replacing all their crossing factors by one in a single gap increases the kernel pointwise. The replacement has independent invariance at both endpoint sites on each side. Inserting $P$ there is exact. On the constant functions the original one-bond convolution has eigenvalue at least $c\beta^{-3/2}$ by the local Haar ball. On the orthogonal complement the replacement vanishes and the original convolution is positive. Tensoring, sandwiching and tracing against $PA^{n-1}$ gives the upper ratio $C\beta^{33/2}\le C\beta^{18}$ in (4). The lower ratio follows by projection.

## Reversed kernel and open temporal lines

For real $t$, $B_t^*=B_{-t}$ because the base kernel is symmetric. The linear Taylor kernel is skew-adjoint. For either Taylor term, in the integral for its even Schatten power alternate the kernel with its conjugate at reversed arguments. Pointwise domination by a multiple of $\bar A$ bounds the absolute cycle by that multiple to power $n$ times $\operatorname{Tr}\bar A^n$. This step uses even $n$. For $|t|\le\sqrt\beta$ the factor $e^{-\beta\delta/2}$ absorbs $e^{\sqrt{2\beta\delta}}$ and either of the first two powers of $\sqrt{\beta\delta}$. Equation (3) eliminates linear growth. For larger $|t|$ use

$$
 |t|\sqrt{2\delta}-\beta\delta/2\le t^2/\beta
$$

and absorb the fixed comparison factor into the exponential. These give (5) uniformly.

The two lines of length $\ell<n$ form disjoint open chains. Successive site rotations from their initial points set their links to identity with unit Haar Jacobian. The outside gaps still integrate both endpoint variables, including the temporal holonomies. Inside, the unaveraged crossing argument at $e$ is $Y_eX_e^{-1}$ up to inversion. In this gauge the rectangle chord is the Euclidean distance of the two end quaternions. The tilted coordinate differences telescope inside the interval. Applying Hölder with $n$ factors to $\operatorname{Tr}[(PA)^{n-\ell}B_t^\ell]$ leaves just $(C\beta^{18})^{\ell/n}$ from the trace ratio. A signed coordinate reaches $h/2$ if the chord reaches $h$. Minimizing $C\ell t^2/\beta-th/2$ gives $-\beta h^2/(16C\ell)$. The eight signed choices give (1).

## Reflected interfaces

At $n=2L$ each required strip has $\ell\le L$. For the threshold in section 4, the union bound is at most

$$
 C L^4\beta^9\exp[-cC_0^2(1+\log\beta)].
$$

Since $L^4\le\beta^{8/3}$ it suffices to take $cC_0^2>9+8/3$. Each link uses at most three strips and the ternary choice gives $h\le C_0\beta^{-1/6}$. Dropping crossing factors bounds the periodic good mass by the sixteenth power of the good open integral. A common maximal boundary bin loses at most $CL^3(1+\log\beta)$ in log per box. A reflected neighbor presents the same tangential coordinates on each matched face. Link inversions preserve chord distances. A one-seam plaquette uses two matched tangents and two small crossing links. A two-seam plaquette uses four small crossing links. Each has deficit at most $C/\beta^2$ and collar near one. The crossing Haar balls cost at most another $CL^3(1+\log\beta)$. This gives the reverse unrestricted comparison and hence the good open lower bound.

Repeating the bin choice within the good open set works through the periodic wrap because $N/L$ is even. The total log cost $CV(1+\log\beta)/L$ is bounded by $CV(1+\log\beta)^2\beta^{-2/3}$. Internal tree fixing rotates every crossing link by two fixed endpoint frames conditional on the trees, preserving its Haar law.

## Three traces and the radial estimate

On $|z|\le4$ the reversed hop uses $\exp(-zX_e)$. The free Wilson gap and the uniform stencil perturbation keep the positive Riesz contour separated. This proves holomorphy and the bound $\|A(z)-A_{\mathrm f}\|\le d=C_1\beta^{-1/6}$ after fixing $C_1$. Only the real rays use the collar density.

Raising free eigenvalue moduli below $d$ with their signs retained gives $B$ with $\|B^{-1}\|\le1/d$. Each dyadic shell from $d$ contributes at most $CV$ to the fourth Schatten power of $B^{-1}$, by the free count $CVh^4$ through height $h$. The clipped part costs the same. Hence for $Y_s=(A(z)-is-B)B^{-1}$ and $0\le s\le d$,

$$
 \|Y_s\|\le3,\qquad
 \|Y_s\|_4^4\le C V d^4(1+\log(1/d)).
$$

The three removed traces cancel orders one through three in the scalar log determinant. For nonnormal matrices triangularization bounds the sum of the fourth powers of the eigenvalue moduli by the sum of the squared diagonal entries of $Y_s^*Y_s$ in the triangular basis, hence by $\|Y_s\|_4^4$. At the center $s=z=0$ only free singular values $q<d$ contribute and their total log loss is at most $CV\int_0^d h^3\,dh$ plus $CVd^4$ for the three traces. This verifies (6) and the lower anchor.

For $f_0/f_0(0)$, Jensen bounds the number of zeros inside radius three by $CH_*$, using radii tending to four if there is a boundary zero. On a zero-free circumference of radius between two and three, remove the interior Blaschke factors. The quotient has modulus at least one at the origin. Harnack applied to the upper bound minus its log modulus gives a uniform lower log bound $-CH_*$ on $[0,1]$. Each removed factor has modulus at least $|z-\operatorname{Re}z_0|/4$ there. On an interval of length $\beta^{-2}$ its mean log is at least $-2\log\beta-1-\log8$, by minimizing the real logarithmic integral at the midpoint.

For $s=\beta^{-2}$ the three trace differences cost at most $CVs/d$ by ordered telescoping and $\|Y_s-Y_0\|\le s/d$. The common $\log|\det B|$ cancels. Applying (6) to $f_s$ and the radial lower bound to $f_0$ yields (7), including integrable real zeros. The costs are

$$
 H_*(1+\log\beta)\le CV\beta^{-2/3}(1+\log\beta)^2,\qquad
 Vs/d=C_1^{-1}V\beta^{-11/6}.
$$

## Original vacuum and top word

The energy-shell deletion costs at most $e^{-V}$ in pure units, whereas the glued set has log cost $o(V)$. The real dilation changes the energy by at most $CV/\beta^2$. On these rays $\log|\det(A(z)-is)|=2F(s)$ and the oriented Majorana factor is $|\det A(z)|^{1/2}$. The curvature estimate followed by (7) and Jensen proves (8). The injective dilation of the off-tree and crossing logs costs $CV/\beta^2$ in log Jacobian and Haar density. The positive collar stays smooth near identity, and the action costs $CV/\beta$. Positivity permits extending each image integral to the original full domain. This gives the lower vacuum bound in (2) at zero mass. The upper bounds follow from the clipped estimate at $\max(u,\beta^{-1})$ and the pure tail.

The fixed terminal rank $r=12\cdot32^4$ gives $r/2$ possible charge pairs. The coisometry preserves unit row norms, so the binomial sum at $u=\beta^{-1}$ multiplies $C(u)$ by at most $(c_b+\beta/b)^{r/2}$ with $b=N/32$. Its upper log cost stays bounded. Under $u\to0$ and $\beta^{2/3}u^4/(1+\log\beta)^2\to\infty$ the new denominator cost is $o(Vu^4)$, so the free coefficient $3/(4\pi^2)$ survives. The total bound still permits growth in the fine volume. Uniform terminal source normalization and reflection positivity for the coupled overlap theory remain open.

## Replay

I ran `python3 -I -B check_long_strip_dec12.py`. All 6,626 assertions passed. I ran additional exact `python3 -I -B -` checks.

* A quaternion group slice with one direct bond and a second path through an averaged interior site has 64 reduced states. Integer kernels verified 4,096 endpoint action products, 64 commutations, the one-gap comparison, four tilt reversals and four even trace bounds. On period four, all twelve combinations of four coordinates and three open lengths gave the same trace with the end holonomies averaged and with the open lines fixed.
* Quaternion links reflected on $(L,N)=(3,6),(3,12),(9,18)$ with identical tangents and identity crossing links gave exact cancellation on 183,168 one-seam and 22,464 two-seam faces.
* Complex noncommuting matrices passed 36 skew trace inequalities. An independent rational Hermitian pencil with $\det A(z)=(1-z)\det A(0)$ and a noncommuting clipped reference verified both determinant factorizations, eight coefficients through fourth order and three ordered trace differences. The endpoint logarithm has interval mean $\log(\beta^{-2})-1$.

These finite fixtures test the identities. Uniformity relies on the analytic estimates.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
