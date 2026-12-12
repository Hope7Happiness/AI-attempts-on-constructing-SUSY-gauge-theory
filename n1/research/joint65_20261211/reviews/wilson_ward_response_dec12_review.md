# Independent AI technical review of the Wilson Ward response and pressure

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) and [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) · Wilson–Majorana · C14 and C18 at the B08 interface.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(4). The common zero-free radius and all relative derivatives in (1) concern additive mass at the selected centers. The uniform pressure estimate (4) holds at every real mass in the window and uses derivatives in $\tau=\log(1+m)$. The interval argument supplies no guarantee at any specified Ward zero.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6fd6e9e48c733565ba16530e9774ee13136c2b85) `6fd6e9e48c733565ba16530e9774ee13136c2b85` adds only the first two files to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/54de4b3413ed556ff37aa0e4e7877aa68f2236f1) `54de4b3413ed556ff37aa0e4e7877aa68f2236f1`. The third file is the corrected relative proof at that parent. The fourth agrees with the [zero-count submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/f05a0c1712f3832a3db5bf1ce0579825eac6911a) `f05a0c1712f3832a3db5bf1ce0579825eac6911a`. The remaining files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/3e219cd4244fdb40c252ff0aa2697d4fa638cf06) `3e219cd4244fdb40c252ff0aa2697d4fa638cf06`. I compared `git ls-tree`, each specified revision and `git hash-object` on the files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `wilson_ward_response_dec12.md` | `23fa2f9c68f09924072175fad3be96b027509e95` |
| `check_wilson_ward_response_dec12.py` | `9d882032e3706bc0dff5685354c8f23f876ccb98` |
| `wilson_ward_relative_dec12.md` | `471ae69af8c7103c2615ce8fb776175bc32868a7` |
| `wilson_ward_zero_count_dec12.md` | `989b89e4a3f325ea80894641fa856504b4780cf9` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../team_20261124/c14/canonical_source_metric_20261125/continuation/physical_ward_compiler/inputs/pr75_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `wilson_sheet_mass_disk_dec12.md` | `57ac94649b166c73ce2be4c51da5bffcf5a27361` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |

## Simultaneous real centers

With $h=\alpha w/(32s)$ the earlier covering excludes real length at most $4hs=\alpha w/8$ even after enlargement. Since $w\le2s$, the ratio bounds in the corrected proof give the first inequality of (1), absorbing the fixed $\log16$ in the constant. At a surviving center, ordered distances $d_j\ge j\alpha w/(96n)$ give

$$
 \sum_{j\ \mathrm{listed\ zeros}}d_j^{-2}
 \le 2(96n/(\alpha w))^2\le C(M/(\alpha w))^2 .
$$

For the empty list this sum is zero. An estimate on the signed reciprocal sum for each individual list is needed to control the linear term.

For a point $u_j+i v_j$ the imaginary part of its reciprocal contribution is $v_j/((x-u_j)^2+v_j^2)$, with absolute integral $\pi$ when $v_j\ne0$. The real part at $v_j\ne0$ is the limit of the stated convolution with the probability density of width $|v_j|$. Indeed the inverse transforms on the positive and negative half-lines combine as

$$
 \frac12\left(\frac1{b-ix}+\frac1{b+ix}\right)=\frac b{x^2+b^2},
 \qquad
 \frac i2\left(\frac1{a+ix}-\frac1{a-ix}\right)=\frac x{x^2+a^2}.
$$

The probability density has the additional factor $1/\pi$. The multipliers are $e^{-b|\xi|}$ and $-i\pi\operatorname{sgn}(\xi)e^{-a|\xi|}$, so the widths add. At $a>0$ the second multiplier is integrable and convolving against the finite measure commutes with the inverse transform. Its supremum norm is at most $\pi$, the required $L^2$ operator bound.

For the maximal violating dyadic intervals the parent bound gives $\mu(J)\le2\lambda |J|$. Every atom lies in such an interval since shrinking half-open intervals containing it violate the bound. The remaining continuous density is bounded by $\lambda$ outside their union. The replacement $g$ has $\|g\|_1=n'$ and $\|g\|_2^2\le2\lambda n'$. Thus the good part exceeds $\lambda$ on length at most $2\pi^2 n'/\lambda$.

For a removed difference on $J$ the mass is zero, the variation is at most $2\mu(J)$, and every point is within $|J|/2$ of the midpoint $y_J$. Outside $3J$ the intervening kernel arguments have absolute value at least $2|x-y_J|/3$. Since $|K_a'(y)|\le1/y^2$, the bound after midpoint subtraction is

$$
 \frac{9\mu(J)|J|}{4|x-y_J|^2}.
$$

Its integral there is at most $3\mu(J)$. The tripled intervals have total length at most $3n'/\lambda$. Summing and applying Markov proves the asserted uniform weak bound. At strict superlevel points off the real poles the approximants eventually exceed the level, so Fatou applies. Combining with the imaginary part and summing the four exceptional lengths uses total mass $n\le CM$. Choosing the level a sufficiently large fixed multiple of $M/(\alpha w)$ leaves the claimed measure of centers. This proves (3) without a degree logarithm.

## Complex increments and derivatives

When $n>0$, $|z|/d_1\le96cn/M\le1/2$ for small fixed $c$. The factorization disks contain $|m|\le4s$ and $r=c\alpha w/M\le2cs/M$. Hence no additional zero outside the lists can enter these disks of increments. Each logarithm starts at zero. For $|\zeta|\le1/2$, the Taylor remainder satisfies $|\log(1+\zeta)-\zeta|\le |\zeta|^2$. Equations (2) and (3) therefore bound the product log change by $C(c+c^2)$. The regular term costs at most $C|z|M/s\le 2Cc$ by (8) of the zero proof. With the empty list only this term remains.

The powers of $Z_{\rm g}L_s$ cancel separately in all four functions, including the fourth polynomial divided by $\widehat\delta^2$. Choosing $c$ to make the combined log change smaller than $\log(3/2)$ yields the half-unit relative error by the exponential series. Applying Cauchy to $Y(m+z)/Y(m)-1$ gives $k!/(2r^k)$ for every $k\ge1$. For the full interval $w=2s$ one has $r=2c\alpha/(Vs^3)=2c\alpha\beta^{3/10}/V$ at the smallest scale.

## Pressure at every real mass

I checked the signed pressure source and its original convexity input. The spatial Wilson form is nonnegative. On a fixed hole sector the eigenvalue of the middle canonical density is a product of $e^\tau+w_j$ with $w_j\ge0$. Its polynomial operator coefficients are positive. The mass-independent pairing congruence, kinetic factors and Gauss compression preserve positivity. For the positive transfer, Schatten duality takes the supremum over positive dual elements. Each resulting positive scalar pairing is a sum of nonnegative multiples of $e^{j\tau}$, with convex log. The supremum proves convexity of the log norm and hence of $p(\tau)$ at every period under consideration. This step requires no coefficientwise positivity of a trace of noncommuting products.

The real free singular value on each wave satisfies the quadratic bound in (2) of the thermal source uniformly on a fixed compact interval about zero. The normalized first and second inverse moments are bounded by four-dimensional shell counting. The two logarithmic mass derivatives of the free log Pfaffian use one or two free inverses with bounded factors of $1+m$. This gives $|f''|\le CV$. The temporal shift and the shell argument apply to odd and even periods. For $|m|\le2s$ the low-band log change costs at most

$$
 C_K Vs^4\sum_{\substack{j\ge0\\\mathrm{dyadic\ shells}}}
       (1+j)2^{-4j}
 = C_K Vs^4\frac{256}{225}.
$$

The upper bound on the normalized vacuum from the zero proof thus gives the real pressure upper bound on this larger interval.

With $h=s/128$ use the original tripled cover before any further enlargement. Its additive length is at most $2hs$. The Jacobian $1/(1+m)\le2$ gives logarithmic length at most $s^2/32$. For $d=s^2$ the candidate interval for $y$ has length $d/2$. It therefore contains a good point. For $|m|\le3s/2$ both $y$ and $u=x-2d$ remain in $|m|\le2s$ for small fixed $s_0$. The secant coefficient satisfies

$$
 \frac13\le\frac{x-y}{y-u}\le1,\qquad
 \left|f(x)-f(y)-\frac{x-y}{y-u}\big(f(y)-f(u)\big)\right|
 \le\frac12\sup|f''|\,(x-y)(x-u)\le CVd^2 .
$$

Convexity bounds $p(x)$ from below using the lower estimate at $y$ and the upper estimate at $u$. The pure log cancels from the secant difference. This gives a lower error at most $CVs^4(1+\log(1/s))$ throughout $|m|\le3s/2$. The two secants of length $s^2\sqrt{1+\log(1/s)}$ at $|m|\le s$ stay in that region after decreasing $s_0$. The bound on the pressure error divided by this length and the curvature error times this length both give $CVs^2\sqrt{1+\log(1/s)}$. This proves (4) independently of the Ward zero locations. The separate resolvent comparison (13) retains its own period and mass hypotheses.

## Checks executed

All **5,424** submitted assertions passed. My independent exact calculations passed **17,615** assertions.

* **4,840** checked Fourier inversion, convolution by residues including coincident poles, complex reciprocals, maximal dyadic selection, density replacement, variation and midpoint cancellation.
* **959** checked mixed real and nonreal zero products, signed first and second variations, common-factor cancellation, complex ratio changes, power-series coefficients and the actual differentiated quotient.
* **2,281** checked noncommuting positive transfer coefficients, including a negative scalar trace coefficient, log convexity for odd and even powers, geometric extrapolation, the real free quadratic and curvature bounds.
* **9,535** checked the two nested secant intervals, one-sided pressure errors for both signs of curvature, slope bounds, dyadic shell budgets and radius powers.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
