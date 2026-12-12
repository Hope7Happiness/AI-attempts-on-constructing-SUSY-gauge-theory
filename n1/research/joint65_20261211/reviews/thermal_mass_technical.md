# Independent technical review of the thermal pressure and mass response

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C14 and C18.

Operator Li Botao. Independent internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external refereeing or formal verification.

I verified commit `03f8830384eb6d0e47555ed9737eca7ab4a9c1fe` and its sole parent, input main `b9704aa5c4f0916506e6bb999584323ffc5ae4c4`. The diff adds just the first two files below. I checked `git ls-tree` against `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `check_thermal_mass_response_dec12.py` | `ad342112592fed786a071c9de99d36b4fa8a0c87` |
| `signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `wilson_even_response_20261212.md` | `96e3f7ff648fa64aa359c17fa783981ee4423575` |
| `retained_pressure_dec12.md` | `5547882b85d6c4fdf44cdda9121efdd4f97160a6` |
| `../overlap_adjoint_20261205/quadratic_pfaffian_comparison.md` | `4d31d6c850d0f0266158edd1d5d1137137f8a91b` |
| `../overlap_adjoint_20261205/square_root_terminal_pressure.md` | `f14ea72bb8e297fcab0171e4a9d775d05e30c907` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `mixed_stop_exclusion_dec12.md` | `be3290af8f3a57e7081111d2837e7074e270caee` |

**Verdict.** I accept (1), (5), the stated vacuum and exceptional-set consequences, and the Wilson responses (6)–(7). I found no material defect. This is for $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, periodic spatial spin and antiperiodic temporal spin. Wilson uses a fixed compact mass interval $J\subset(-1,\infty)$. Overlap uses $0\le m\le1$ with its own collar. The positive integrated Wilson trace keeps the original signed integrand.

## Thermal seam and small torus

For $w_i=1-\cos k_i$ on the principal cube, $\sin^2 k_i=2w_i-w_i^2$ gives (2) and the lower bound $m^2+4(1+\min J)|k|^2/\pi^2$. For the free half overlap, the two signs of the Wilson scalar in `../overlap_adjoint_20261205/free_anchor.md` give respectively $q_0^2\ge1/2$ or $q_0^2\ge\frac12\sum_{i\ \mathrm{axes}}w_i$. Both give $q_0\ge c|k|$. The thermal grid excludes $|k|<\pi/n$. Its ball count $Cn^4s^4$ controls the first two inverse moments and the logarithm. The Wilson gradient bound $C_J/|k|$ is integrable in four dimensions. The few near-origin cells cost $C_Jn^{-4}(1+\log n)$, so the free log density has error at most $C_J/n$ against the integral.

I checked the winding argument for $n=2\lfloor\beta^{1/10}/2\rfloor$. At a wrapping edge in direction $i$ the number of swaps is

$$
 \sum_{\substack{j>i\\\mathrm{later\ axes}}}x_j
 +n\sum_{\substack{j<i\\\mathrm{earlier\ axes}}}x_j\le3n^2.
$$

The strips and rectangles use disjoint axis pairs. Within each sheet the integer levels cover each used face once modulo $n$, including a full $n$ by $n$ commutator sheet. For total face deficit $E$ on $\beta E\le A n^4$ the winding error and commutator norm are bounded by $Cn\sqrt E\le C_A n^3/\sqrt\beta\le C_A/n^2$. If the longest imaginary quaternion vector exceeds $1/n$, division of the cross-product bound by this length controls every perpendicular component by $C_A/n$. Otherwise each holonomy lies within $C/n$ of a central element. Commuting approximants thus admit common-axis roots with angles at most $\pi/n$.

The site gauge uses representatives $0,\ldots,n-1$. Across a wrap the root exponent is $-(n-1)+n+0=1$, as on interior bonds. The temporal spin sign commutes with every site rotation and remains on the wrap. Adjoint rotations have determinant one. This bounds every transformed link chord by $C_A/n$ without conditioning on a trivial temporal holonomy. For example a flat temporal holonomy $\operatorname{diag}(i,-i)$ cancels the thermal sign on two adjoint colors and permits zero modes at $m=0$. The proof uses its pointwise Pfaffian comparison only away from that window.

## Signed interpolation and the volume change

Along contraction in the small chart, $\|D_m-D_m(1)\|\le C_A'/n$. For $|m|\ge2C_A'/n$ the relative perturbation has norm at most $1/2$. Its trace norm is at most $C_J n^3$ by the free first inverse moment. Continuity from identity fixes the sign. The determinant logarithm costs at most $C_J n^3$ since the series factor including the Majorana half is $\log2$.

The gauge partition ratio contributes at most $e^{C n^4}(1+\beta)^6$, with $\log(1+\beta)/n^4\le C/n$. Choose the tail exponent $a$ above both the free log loss and the full hopping cost combined, with margin two, then choose $A$. In free units the lower bound on the normalized integral is

$$
 (1-e^{-a n^4})e^{-C_J n^3}-e^{-2n^4}.
$$

It is positive eventually. In the remaining window the integrated log density moves by at most $6|\Delta\log(1+m)|\le C_J/n$ to $2C_A'/n$, using the signed mass inequality. The free derivative has the same uniform order of cost. The compact interval can be enlarged first to contain zero in its interior.

The signed surface estimate compares $n,N$ at identical bare parameters, via the all-antiperiodic transfer and the three spatial seam costs. Pure gauge uses the same spectral inequality $\lambda_{\max}^n\le Z_{\rm g}(n)\le\lambda_{\max}^{n-3}Z_{\rm g}(3)$ at fixed transverse periods with no Fock factor. Both changes of volume and the free cell error cost $C_J/n\le C_J'\beta^{-1/10}$ in total. The infinite-volume density cancels at the same $\beta,m$.

## Overlap and the clipped product

For $A_1=(D_m-D_m(1))D_m(1)^{-1}$ the periodic frame and the real contour calculation give $\|A_1\|_{\rm HS}^2+|\operatorname{Tr}A_1|\le C_JV/\sqrt\beta$. The massive overlap difference has factor $1-m$. Its free right inverse preserves momentum, acts trivially on color and costs at most $q_0^{-1}$. The color trace of a changed hop is minus half its squared adjoint chord. The quadratic resolvent term uses one changed hop on each side. On Wilson the same-mass subtraction cancels the onsite change exactly.

Raising singular values of $1+A_1$ below $1/2$ to $1/2$ costs at most $4\|A_1\|_{\rm HS}^2$ directions. For the resulting matrix $Y$, the scalar inequality $|\log\max(s,1/2)-(s^2-1)/2|\le C(s-1)^2$ controls $|\log|\det Y||$. Its inverse differs from identity in Hilbert–Schmidt norm by at most $C_J\sqrt V\,\beta^{-1/4}$. At clipping height $u'$ the maximizing exterior degree is bounded by $C_JV(u')^4$ using the free count at $2u'$. The inverse product loss is at most $C_JV(u')^2\beta^{-1/4}$. Integrating the free count against inverse height costs $C_JV(u')^4$. Undoing the edit by a left contraction gives (5), including singular fields.

For overlap,

$$
 D_m^\dagger D_m=m^2 1+(1-m^2)D^\dagger D,\qquad
 s_{\min}(D_mD_m(1)^{-1})\ge m.
$$

For $m\ge\beta^{-1}$ each changed log costs at most $\log\beta$. For smaller masses positivity and the circle identity give $p(D_m)\ge p(D)$, and the free log increase is at most $CVm^2$. The massless lower estimate and (5) as $u'\downarrow0$ suffice. The pure tail is exponentially small in free units since $p(D_m)\le1$. The two pressure errors fit inside $\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$, as do the clipping costs up to $\eta^{1/4}$. This supports the stated Creutz vacuum and mixed-stop bounds, with the Wilson signed mean restricted to spatial planes.

## Connected response and scope

For $\tau=\log(1+m)$ the positive transfer coefficients yield convexity of $\log Z_m$ and $0\le\partial_\tau\log Z_m\le6V$. The negative Majorana exponent gives $\partial_m\log Z_m=-\langle\Sigma\rangle_m$ for the scalar insertion in section 5 of the note. Six skew pairs per momentum give the free derivative in (6). The first two inverse moments bound the free second $\tau$ derivative per site. With $h=\beta^{-1/20}$, the secant error is $C_J(\beta^{-1/10}/h+h)$ on the enlarged interval.

I checked the even-period state inequality against the positive transfer polynomial. The relative second insertion dominates the square of the relative first by the quadratic form (7) of `wilson_even_response_20261212.md`. Pairing adjoints in the state derivative and bounding the odd trace samples by the neighboring even samples yields its (1). Thus for the full kinetic-centered state $\rho_m=T_m^N/Z_m$,

$$
 \|\partial_\tau\rho_m\|_1^2\le\partial_\tau^2\log Z_m
 =(1+m)^2\langle\Sigma;\Sigma\rangle_m-(1+m)\langle\Sigma\rangle_m.
$$

Integrating and using (6) twice costs at most $C_J\beta^{-1/20}$ per site, uniformly in the endpoints. Cauchy–Schwarz supplies the additional $\Delta\tau$ in the squared state difference. This gives no pointwise curvature estimate at a prescribed mass.

I ran `python3 -I -B check_thermal_mass_response_dec12.py`. All 97,803 assertions passed. The paths cover sides three through seven. The symbol fixtures use temporal phases $\pm i$ and fourth roots in space. They check the derivative numerator and determinant multiplicity. The clipping fixtures use scalar singular values. These tests do not establish the interacting pressure or the limiting estimates.

C14 and C18 remain partial. The total vacuum log loss can diverge. Physical source control, Wilson critical tuning and the November complex mass budget remain open. The overlap Ward-zero claim stays at zero mass.

Signed by `/root/overlap_review`, OpenAI Codex, independent internal AI technical reviewer under Li Botao.
