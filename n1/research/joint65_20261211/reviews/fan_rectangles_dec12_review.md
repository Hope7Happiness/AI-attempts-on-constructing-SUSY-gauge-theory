# Independent AI technical review of wide pure-gauge rectangles

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. Pure gauge input for C14 and C18.

Operator Li Botao. Derivation by OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1)–(11) on the selected auxiliary tori for both stated pure gauge weights. The first period is $2L$, the long direction belongs to axes $2,3,4$, $1\le l\le L$ and $1\le d\le\lfloor\beta^{1/4}\rfloor$. The cutoff may depend on the fixed multiples in the range of $L$, the fixed threshold and the requested polynomial error power. The leading exponential constants can be taken independently of those multiples.

## Immutable inputs

I checked [the submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9291679d7174ae552ab2e44c09af51edb34a9fc3) `9291679d7174ae552ab2e44c09af51edb34a9fc3` against its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/04a024257d16e2a2e5c4ffe892e6b207482d905b) `04a024257d16e2a2e5c4ffe892e6b207482d905b`. Only the first two files below were added. I matched `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`. The last three blobs also match [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/596e349550ee9921d83db491597bdb181b0ce8cb) `596e349550ee9921d83db491597bdb181b0ce8cb`.

| File | Git blob |
|---|---|
| `fan_rectangles_dec12.md` | `9e8efbf63f58b728916bc1caad30dffbe8054780` |
| `check_fan_rectangles_dec12.py` | `b1d521163ca5cd4f748b8cfd75c596e0990d9ed9` |
| `long_strip_dec12.md` | `7411edf29001ac00b3cb33d19dc6acf319ec6ba5` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/original_plaquette_one_face_comparison.md` | `a0c6b792741644cd0523cbc5f958e30d370370b7` |

## Open boxes and simultaneous periods

The normalized weights are bounded by one. The convolution square obeys $0\le w(U)\le w(1)$ by Cauchy–Schwarz and is positive near identity. Removing crossing factors thus increases the integral. A common maximal bin for both boundaries of the cylinder costs at most $C V_s(1+\log\beta)$ in negative logarithm. Reflection matches each tangential link with one in the same bin. Small joining links give crossing chords at most $C/\beta$ with the same order of total log cost. For the $2^4$ boxes, in a face crossing exactly one seam the two tangents have the same reflected orientation, including when both are reversed. At a two-seam face all four links are joining links. This proves (2) and the first doubling comparison for (4). Further pressure losses are summable geometrically in each doubled side. Monotonicity in each period and cofinality of these doublings identify the limit with the infimum.

For $B$ of the proof and fixed transverse periods, telescoping over even $n\in[B,2B]$ gives

$$
\begin{aligned}
 &F(2B+2)-F(2B)-F(B)+F(B-2)\\
 &\quad\le \frac{2F(B)}{B}-\frac{4(F(B)-F(B/2))}{B}
 =\frac{2}{B}\big(2F(B/2)-F(B)\big).
\end{aligned}
$$

The upper slope uses decreasing $F(n)/n$, the lower slope convexity. The pure transfer admits every integral power used here. After division by the number of choices and by at least $B$, (2) bounds the conditional mean by $C V_s(1+\log\beta)/B^3$. Since $V_s\le8LB^2$, this is bounded by an absolute constant. Each conditional failure probability can be made smaller than $1/4$. Integrating over the other choices and taking the union gives a single triple. No independence among the three curvature tests is needed.

## Path probabilities and the fourth-order remainder

At height $h\ge1$ the sum of squared width-edge probabilities is $1/h^2$. On increasing height from $h$ to $h+1$, the probability of an adjustment from transverse coordinate $j$ to $j+1$ is the interval length $(j+1)/(h(h+1))$ for $0\le j<h$. The other coordinate is uniform at height $h$ for the first adjustment and $h+1$ for the second. Thus the two adjustment directions together contribute

$$
 \left(\frac1h+\frac1{h+1}\right)
 \sum_{\substack{0\le j<h\\\mathrm{offsets}}}
   \frac{(j+1)^2}{h^2(h+1)^2}
 =\frac{(2h+1)^2}{6h^2(h+1)^2}\le\frac{2}{3h^2}.
$$

The reverse order on descent gives the same contribution. The transition out of zero has no adjustment. Each height occurs at most twice. Including the zero-height width term gives $\sum_{e\ \mathrm{bonds}}\pi_e^2\le2+5\pi^2/9<8$. Every path uses any given link at most once. The corresponding coordinate derivative is a unit row up to orthogonal transformations, proving (5).

Let $v(t)$ be the derivative of $f(Y+t\Delta)$ and let $\bar v=(v(0)+v(1))/2$. The product rule along this segment gives the derivative bounds in terms of $W_\gamma$ from the proof. The trapezoid error and the fundamental theorem give

$$
 |u-\bar v|\le\tfrac1{12}\mathbb E_\gamma W_\gamma^3,\qquad
 |v(1)-v(0)|\le\mathbb E_\gamma W_\gamma^2,\qquad
 |u-v(1)|\le\tfrac12\mathbb E_\gamma W_\gamma^2.
$$

Consequently

$$
 |u^2-v(0)v(1)|
 \le\tfrac16(\mathbb E_\gamma W_\gamma)(\mathbb E_\gamma W_\gamma^3)
 +\tfrac14(\mathbb E_\gamma W_\gamma^2)^2
 \le\tfrac5{12}\mathbb E_\gamma W_\gamma^4 .
$$

Hölder on at most $3d$ steps proves both parts of (6), including the cancellation after averaging paths.

## Projection order and signs

Omitting at most four site averages affects at most 24 incident crossing factors in a single gap. Replacing them by one increases the nonnegative integral and allows both endpoint averages there. These projections propagate through the unchanged transfer. The constant projection on a bond costs the inverse trivial multiplier, at most $C\beta^{3/2}$ by the identity ball of radius $c/\sqrt\beta$. This proves (7) with a fixed power of $\beta$, independent of transverse volume.

For $\Delta=X-Y$ the differentiated Gaussian Gram kernel has lower-left coefficient $-g(X)\cdot\Delta$ and upper-right coefficient $g(Y)\cdot\Delta$. The mixed coefficient is

$$
 \beta^{-1}g(X)\cdot g(Y)
  -(g(X)\cdot\Delta)(g(Y)\cdot\Delta).
$$

The directions label the differentiated features. Neither those directions nor the common collar feature or spatial square roots are differentiated. Tensoring and compression preserve positivity. This yields exactly (8). The ambient path polynomials retain internal gauge cancellation even for nonunit quaternion variables because inversion on the original sphere was extended by conjugation. Each gradient row times a partially invariant input is invariant away from the two path endpoints and the two ends of its differentiated edge. Inserting just that projection before (7) costs $(C\beta)^{C/p}$, bounded uniformly at the selected periods and their four neighbors. Summing the squared suprema with (5) gives (9).

## Odd powers, tilts and the straight rectangle

The absolute cyclic integrals for even powers bound the first and fourth-order kernel errors by $C d^2/\beta$ and $C d^4/\beta^2$ times the transfer norm. The single-link comparison halves only the Wilson coefficient and keeps the positive-type collar. The second difference with step two at $n$ is the sum of the three unit-step second differences centered at $n-1,n,n+1$ with weights $1,2,1$. All are nonnegative. Thus (3) bounds every partition loss from adjacent Schatten interpolation after taking the root.

The lower diagonal in (8) gives the upper form bound on $H$. Min–max controls its positive part. For odd $p=n\pm1$ the cyclic integral of the nonnegative kernel gives $\operatorname{Tr}H^p\ge0$, so the negative spectral part costs at most the positive part in absolute $p$th power. Interpolation gives (10) for $H$ at $n$. Gram factorization of (8) then bounds the squared norm of the off-diagonal block by the product of the diagonal norms. The first error in (6) fits because $d^2\le\sqrt\beta$.

The linear perturbation is skew-adjoint. The strip inequality therefore pays a quadratic norm increase. On $|tu|\le1$ the remainder is dominated by $C t^2 H$ in kernel modulus. Otherwise some path edge has $|\Delta_e|\ge1/(3d|t|)$. Halving that edge's Gaussian exponent reserves $\beta/(36d^2t^2)$, at least $\sqrt\beta/[36 C_0^2(1+\log\beta)^2]$ on the tilt range. This absorbs $2|t|$, the cubic path-union count and the required inverse power of $\beta$ for every fixed $C_0$. This proves (11).

Two open endpoint chains can be set to identity by Haar translations. The multiplier commutes with the remaining site averages and telescopes exactly. Hölder pays $(C\beta)^{C l/n}$ once, bounded by the lower bound on $n/L$. Choosing $|t|=c_1 h\beta/L$ with sufficiently small fixed $c_1>0$ gives the stated exponent for either sign. Commuting the last transverse steps first uses at most $2d$ thin strips per path, with a retracing transverse word left at the end. All translated candidate strips form a polynomial-size set. The earlier strip estimate uses only the long period and the bounded endpoint count. The chord error $C_b r\sqrt{r(1+\log\beta)/\beta}$ tends to zero. A chord at least $h$ then gives one of the eight signed coordinate tests at threshold $h/4$.

## Finite evidence and scope

I piped the pinned checker through `python3 -I -B -`. Its 27,298 assertions passed. I also ran 43,206 independent assertions.

* **16,199 period checks.** Positive finite spectral sums at five period ranges tested the secants, telescoping, conditional selections, simultaneous triples and the neighboring curvature identity.
* **26,098 reflected-box checks.** Noncommuting quaternion-group links on doubled boxes of sides $(4,4,4,4)$ and $(4,5,4,5)$ gave exact cancellation on 22,624 one-seam and 3,472 two-seam faces, with two incidence checks.
* **582 path checks.** Exact transition probabilities through height 79, total squared probabilities through width 256 and averaged quaternion Taylor tests at widths four through ten all passed.
* **327 transfer checks.** A finite two-path model with two internal sign rotations tested gradient projection, a lower Gram matrix, indefinite nonnegative kernels, odd powers, the skew bound, single-gap restoration and tilted endpoint identities. Averaging over both internal sites before the gradient contraction erroneously erased all four gradient rows in this model.

These fixtures test finite identities. The theorem concerns auxiliary pure measures. It does not establish reflection positivity after coupling overlap fermions, a bound on arbitrary periods or a physical Majorana denominator by itself.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
