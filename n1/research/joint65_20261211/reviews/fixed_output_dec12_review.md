# Independent AI technical review of the full fixed-depth output

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C15 with C14 and C18 interfaces.

Operator Li Botao. Derivation by OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept (1)–(11) on the stated fixed-depth, small-terminal-cap domain with the given mass, period, source and finite real jet hypotheses. The gap in (10) concerns the actual gauge-integrated quadratic. The law in (7) is the conditional lifted scalar. The two-step integral at small final curvature retains the whole intermediate complement.

## Immutable inputs

I checked [the submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/9e8bdb22ecde15541581c1f6aaa9d0ee84d4baef) `9e8bdb22ecde15541581c1f6aaa9d0ee84d4baef` against its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/6025870395922eaacd5964da241685c81f2d3447) `6025870395922eaacd5964da241685c81f2d3447`. Only the first two files below were added. I matched `git ls-tree` and `git hash-object` relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `fixed_output_dec12.md` | `d3a84202086de0aa77ba97ab5377aa9d8b6e750f` |
| `check_fixed_output_dec12.py` | `7a13f620383888059f0fbe2a219ce4b35f9add38` |
| `check_product_wick_dec12.py` | `9ed1687f36c2e6af18ddc6b32c386bb97300aebf` |
| `gauge_first_dec12.md` | `bb2a55ee8bba819a51c84b72efc9c6e51e30897c` |
| `hard_fiber_dec12.md` | `03fc274f4e174b96c306698c15b31380e65e22d1` |
| `product_wick_dec12.md` | `abc52034aa9f1a8dc47c0311f71a4a1e8cd053d2` |
| `second_inherited_lift.md` | `b199fbe45a9bffa833a9e6792d5f55a25a75681c` |
| `wilson/inputs/04_exact_blocking.md` | `e002bf79664cbee709479407f7ae9a9728935fc1` |
| `../overlap_adjoint_20261205/uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `iterate_1212/overlap_blind.md` | `9c2a36149e8823916787ea515cc88f37ede581df` |

The final four blobs match [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/de23034a2fc588a3162b9f4f00da24f0eed106bc) `de23034a2fc588a3162b9f4f00da24f0eed106bc`. I used the reviewed parent gauge result with [the hard fiber](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8bb53b9cfd3078a541faacdca5034b9fb439f563) and [product Wick](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/30a82b11f688dd8cb36cfd8ebcd6b8c31ba2a881).

## Stationary control and singular histories

In (2) the mean minimizes the transported variance. Telescoping to the root pays $4(l-1)$ per path and at most $l^4$ occurrences per edge. The kinetic form $W$ includes a half, giving $A_l=8(l-1)l^4$. In particular $A_3=1296$ and $A_9=419904$. The coisometry follows the actual nested paths inside the cell.

For Wilson, $s_l/2=1/(l-1)\ge1/A_l$ and $m\ge-1/(2A_{3b})$ give (3) throughout the fiber. At the stationary overlap field, the adjoint chord bound $e$ gives $|H_0|^2\ge1-42e$ for the polar kernel of the second lift by six anticommutator errors $4e$, six commutators $e$ and twelve ordered commutators $e$. Its norm is at most seven. Therefore

$$
 A_l(1-\sqrt{1-42e})\le42 A_l e\le\tfrac12,\qquad
 \|f\|^2\le2\|Q_l f\|^2+28 A_l\operatorname{Re}\langle f,D f\rangle .
$$

The half lift covers the first term after division by $28 A_l$. The mass interpolation $m+(1-m)D$ preserves the bound through $m=1$. In (9) the projection $Q_{3b}=QQ_b$ uses the width-$b$ stationary fine field.

The real charge-compatible projection preserves the skew form. Along the accretive segment from identity the oriented lifted Pfaffian stays real and nonzero. On supported overlap histories with only nonnegative real part, addition of $t1$ for $t>0$ gives this argument, and polynomial continuity gives nonnegativity at zero. The same limit on unnormalized Berezin coefficients preserves the linear symmetry identities. A source coefficient can survive a zero scalar. There is no division by an individual singular scalar.

## Both completions and radius order

With the sign $s$ of the gauge theorem the cross term of its (1) is $-s\lambda^TC_fQ_b^\dagger\chi_b/(\sqrt b\,c_b)$. Using $C_fQ_b^\dagger=Q_b^\dagger C_b$ and $L^TC_f=C_fL$ gives, for $T$ of (4),

$$
 \frac{s}{2c_b}\chi_b^TC_b\chi_b-\frac{s}{2}T^TC_fLT
 =\frac{s}{2}\chi_b^TC_bD'_b\chi_b,\qquad
 -\frac12\eta^TF_\omega{\cal C}F_\omega^T\eta
 =\frac{s}{2}\eta^TF_\omega G C_f^{-1}F_\omega^T\eta .
$$

The second equality uses the ordered odd left row and $\mathcal C=-sGC_f^{-1}$. The mixed term is $\eta^TF_\omega T$. The frame average acts on the full exponential. The fine oriented integral supplies $\operatorname{Pf}(CL)/\operatorname{Pf}(C)$ since $s^{6V}=1$. The overlap denominator is one on the stated even lattices. The factor $c_b^{6V_b}$ stays in $\mathcal N_*$ and the Wilson hopping conversions are unchanged.

The stationary inverse and translation have compact arrays before choosing the fine radius. Fix the retained radius, pay the row and support costs of product Wick (2)–(3), then apply the gauge theorem at the resulting integrated radius. Reducing spatial exponents and link mark radii preserves these substitution bounds. Choose $0<2\delta<a$, $\delta\le1$, at the common exponent $a$. Reduce source radii for $\|I_*\|\le\delta/32$. At the correction radius of (6),

$$
 \|I_*\|+\frac{\delta}{32(1+C_0)g^2}\|\mathcal R\|
 \le\frac{\delta}{16},\qquad
 \|\Delta_b\|\le\frac{\delta}{4}\frac{32(1+C_0)g^2}{\delta}.
$$

The last operation removes the constant coefficient in $z$ and sets $z=1$. The connected estimate includes scalar terms and compares at fixed mass and raw rows.

## Actual second quadratic and interaction

The stationary frame logarithm has no pure retained term. Removing the two retained coordinates of the correction costs the inverse squared radius and fixed matrix multiplicities. Rooting at each endpoint bounds rows and columns. Rooting at any other assigned site bounds their combined local sum. Thus $\|D_1-D'_b\|_{\rm op}\le Cg^2$ by the row and column estimate. For $f,r,q$ of (9), expansion using $Lf=Q_b^\dagger v/(\sqrt b\,c_b)$ gives its first line. The precise residual slack is

$$
 \|q\|^2+\frac{\|r\|^2}{c_b}-s_{3b}\|Q_{3b}f\|^2
 =\frac{\|Qr-c_bq\|^2}{c_b(1+c_b)}
     +\frac{\|(1-Q^\dagger Q)r\|^2}{c_b}\ge0 .
$$

Here $b s_{3b}=1/(1+c_b)$. Applying (3) to half this comparison leaves

$$
 \operatorname{Re}\langle v,(D'_b+Q^\dagger Q)v\rangle
 \ge\alpha_{3b}\|f\|^2+\frac{\|r\|^2}{2c_b}
 \ge\frac{b\alpha_{3b}}{2}\|v\|^2 .
$$

The error budget $b\alpha_{3b}/4$ proves (10). In the next completion the odd left row is $\eta^TM_1-s\sqrt3\,\chi_{3b}^TC_{3b}Q$. Its contraction gives the displayed retained term, the positive mixed factor $\sqrt3$ and the added contact $sM_1L_2^{-1}C_b^{-1}M_1^T/2$ between the two sources. The old contact survives. Product Wick (1) translates the whole interaction, including its original sources.

There is no circular choice of $h$ in (11). First obtain the matrix arrays and guarded inverse at retained radius one. Their bounds choose $h$ at any fixed next retained radius. Repeat (5) at radius at least $h$ and delete scalar and degree two from the new arrays. The old matrices and new remainder agree with the same physical coefficients on the common cap. Compatibility of auxiliary extensions away from that cap is unnecessary. Further reductions preserve the old substitution bounds. Each higher stationary endpoint term carries a source. Reducing the common original-source radii by $\xi_0$ and then $g$ gives the budget $C_hg^2+\xi_0 C_{h,*}$ before the factor four. The stationary action remains outside this smallness estimate.

## Local event and finite checks

Decreasing tag radii from $e^{c/g^2}$ to $e^{c/(2g^2)}$ earns $e^{-c/(2g^2)}$ in every positive tag degree. The gauge logarithmic difference then fits the remaining $\delta/16$. Projecting the new connected log to positive tag degree gives the ratio estimate, including repeated powers. For the scalar at $\chi_b=\eta=0$, (5) gives a nonzero body and history nonnegativity fixes its sign. Restricting to $K$ counts each surviving term at an anchor of a selected face. The log ratio is at most $C'|K|$. The integrand multiplier on the sharp event is at least $e^{c|K|/(2g^2)}$, giving (7) without a diameter or volume loss. This last inference uses nonnegative scalar weights. The exterior estimates concern smooth tags.

I piped the pinned checker through `python3 -I -B -`. All 9,254 assertions passed, including 1,024 stationary coefficients and 1,024 singular-history coefficients. I also ran independent exact rational fixtures.

* **150 matrix assertions.** Rational Householder coisometries on six, four and two charge pairs, a nonnormal charge-compatible Dirac matrix and a noncommuting first projection were tested at $b=3,9,27$ and $m=-1/(2A_{3b}),0,1/2592$. Direct and sequential Schur matrices, mixed rows, contacts and oriented scalar products agreed. Both residual identities and both numerical gap budgets passed, including a symmetric perturbation of norm $b\alpha_{3b}/4$.
* **76 singular-lift assertions.** A corank-two lift at $b=9$ had zero scalar and a nonzero saturated source pair. For both signs, the 64 even-subset comparisons on two retained and four source coordinates agreed between direct Pfaffian minors and interpolation from $t=1,\ldots,7$ in $D+t1$. Each minor has degree at most six in $t$ on twelve fine coordinates.
* **416 tag assertions.** Five overlapping two-site tests on five binary variables with nonnegative correlated weights, including zeros, gave the simultaneous event and per-tag moment bounds for all 32 subsets at tag value 32. Logarithmic re-expansion recovered all coefficients through order ten, with nonzero order ten in every nonempty case.

These finite algebraic fixtures do not establish the analytic estimates. Direct composition at width $3b$ integrates every intermediate gauge field with the original Haar and Berezin kernels. The shifted estimate (11) is used only on its intermediate cap. Rough terminal fields, normalization by the physical partition, uniformity in depth and Wilson critical tuning remain open. No positive gap on every overlap history at growing width follows.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
