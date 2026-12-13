# Analytic review of the centered fourth-response criterion

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14, C15 and C18. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted conditions 1–4 as equivalent, including (1)–(4).** The equivalence holds separately for the unrestricted integral and for each fixed terminal prescription $W$ at the stated cutoff. The truth value on the full lattice remains open.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main | `160addf3f62372f35f9bef81ad3b6382faa6ed7f` | `dc9f590a7f56b5503282f32181d443908ed39dab` |
| Direct parent | `97d07cf9efe6aa11e6736de3118843f85bee7a00` | `b82db355d99db14dfe152930233389931b16514a` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/89f83c89b1a62fbab2d3323352f7df5112782307) | `89f83c89b1a62fbab2d3323352f7df5112782307` | `2667c2234e81ddf5830c156f539d736d6be3bc64` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_centered_test_dec13.md` | `a2fa9f591afbf2a462a89ec1f5bf1adb5a44d346` |
| `check_overlap_centered_test_dec13.py` | `8428a0243443d79431a058bd5da58407397338bc` |
| `overlap_majorant_test_dec13.md` | `3309da2d374cd05c7c7c9ef92bb45dedbba7e270` |
| `check_overlap_majorant_test_dec13.py` | `e839c26cda39f0f5e70bcefe4f9cd9dca365407b` |
| `overlap_hard_jets_dec13.md` | `b7e0a41127edc8aa2d41653fb5dc53826eb0e506` |
| `check_overlap_hard_jets_dec13.py` | `9f5010fb450106d9971bf95fc0a2eaab66af71cb` |
| `overlap_fractional_fibers_dec13.md` | `bd683fe679ea957933f596c60816f7427e81fba2` |
| `check_overlap_fractional_fibers_dec13.py` | `5ed72bc3a3527dbadeb74dc74c4c78bbf42c36ca` |
| `overlap_fourth_response_dec13.md` | `4f7fa838ded65a7e19e92a4ebf1567b3e84b1313` |
| `check_overlap_fourth_response_dec13.py` | `c03de5c740a59c00e2d0cba6e07fb0480571e4b1` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `check_overlap_coefficient_laws_dec13.py` | `e8940130eb5904e2a52df430dcd64de81ea8a48d` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `overlap_coarse_index_dec13.md` | `5403640295debda217cb7ebfa168356eec46a8d5` |

## The signed norm and the diagonal

Keep $N=32b$, $b=3^i\ge3$, $V=N^4$, finite $\beta$, the original thermal adjoint half overlap, positive Majorana orientation, Haar variables and full gauge density $\omega$. At fixed first coarse links and frames $y$, $p_0,p_2$ are the nonnegative constant and quadratic coefficients with hard masses $z_0,z_1$. In the second independent hard argument $h'$ use primes for the same functions. For $A=p_2p_0'-p_0p_2'$,

$$
 \begin{aligned}
 \int\omega' A\,dh'&=z_0p_2-z_1p_0=L,\\
 Lp_0'-p_0L'&=z_0 A,\\
 z_0\iint\omega\omega'|A|\,dh\,dh'
 &\le 2z_0\int\omega|L|\,dh=2z_0 T .
 \end{aligned}
$$

The first line gives the other inequality in (1). If either mass vanishes the corresponding coefficient vanishes almost everywhere in the gauge measure. Both integrals are then zero. For $z_0z_1>0$ the normalized means satisfy

$$
 \frac{z_1^2}{z_0}|h_1(f)-h_0(f)|^2
 =\frac{|\int\omega L f\,dh|^2}{z_0^3}
 \le\frac{T^2}{z_0^3}\qquad(|f|\le1).
$$

The common choice $\operatorname{sign}L$, zero where $L=0$ or outside the support, is jointly measurable by parameter integration. It saturates this inequality simultaneously, even for an infinite integral. This proves (2) for complex readings as well.

The finite derivative argument applies to the polynomial $A$ after adjoining the positive root, inverse and inverse Sylvester map **for each copy** in the same ring, with $y$ shared. The ordered words use independent invariant generators before evaluation on the diagonal. Restricting $A$ to the diagonal before differentiating would produce only zero derivatives. Stabilization and the product rule close the list through length $l$. Concatenating the two restored paths gives a bounded length in the product at fixed $y$, with the same gap $1/\sqrt2-2/5$ in both matrices. Grönwall in both directions compares the list norm with the diagonal value $K$, including zero, and controls the next derivatives.

At a maximizer of $\omega$ put $\rho=\max_h\omega$. On $U=\{\rho>0\}$ take the two balls of radius $r=c_\eta\rho^\eta$ from the hard derivative proof. For $K>0$ the rescaled Taylor polynomial of $A/K$ has coefficient norm at least $cr^l$. Its absolute integral on the unit product is a norm, and the remainder costs at most $Cr^{l+1}$. With real hard dimension $d$ per copy and small radius, (1) gives

$$
 c\rho^2 K r^{2d+l}\le T\le C\rho^2 K .
$$

This proves (3) for $\eta(2d+l)\le\epsilon$ by boundedness of $\rho$. The upper estimate also covers $K=0$. The norm $K$ is semialgebraic by the two positive-root graphs and restored quaternion words. This uses no polynomial assumption on the weight.

## A single monomial with infinite integrated loss

On any compact subset of $U$ the hard derivative estimates give $cJ_0\le z_0\le CJ_0$ for the vacuum derivative norm $J_0$. Equation (3) gives $cK\le T\le CK$. Thus (2) implies local integrability of $F_*=K^2/J_0^3$ wherever condition 3 holds, taking the prescribed zero extension. The volume test uses only the semialgebraic graph and domain, so this gives condition 1.

Conversely, failure of condition 1 gives a compact subset of $U$ with infinite integral of $F_*$. Discard $K=0$ and $J_0=0$, where the function is zero. Then $T>0$ forces $z_0 z_1>0$. On the remaining set $g_y=\omega L/K$ has $L^1$ norm at least $c$. Since $\nabla_hL=\int\omega'\nabla_h A\,dh'$, the bounds for $A$ and its first derivatives in the first argument give $|L|+|\nabla_h L|\le CK$ on the support. The flat weight and closed support inside the gap give a smooth zero extension, with a uniform first derivative bound for $g_y$. This controls the family even as $K$ tends to zero.

The uniform closure is compact by Arzelà–Ascoli and still has $L^1$ norm at least $c$ for each member. If a real member annihilated every coordinate monomial, then by real Stone–Weierstrass, using separation by the hard coordinates, it would annihilate itself. This contradicts the lower bound, since Haar measure has full support. A nonzero pairing stays bounded away from zero in a neighborhood. A finite subcover gives finitely many monomials $\mathcal P$ with

$$
 \sum_{\substack{f\in\mathcal P\\\mathrm{monomials}}}
 \frac{|\int\omega L f\,dh|^2}{z_0^3}
 \ge c\frac{K^2}{z_0^3}\ge c' F_* .
$$

Integration forces one fixed monomial to have infinite loss $I(f)$. All monomials have modulus at most one. This proves condition 2 implies 1 without choosing a different reading at each $y$.

## Gain and moving complex probes

From the volume argument under condition 1 take $q>1$ and $\lambda>0$ such that $\rho^{1/2} F_*^q$ and $G^\lambda$ are integrable, with $G=1/J_0$ on $U\cap\{J_0>0\}$ and zero elsewhere. Choose $\gamma=(q-1)\lambda/(\lambda+q)$. Then

$$
 \frac{1+\gamma/2}{q}+\frac{\gamma}{2\lambda}
 =\frac{q+1}{2q}<1,\qquad
 2(2+\gamma)-(3+2\gamma)\left(1+\frac1{6+4\gamma}\right)=\frac12 .
$$

By (3) and the lower vacuum bound this gives (4) on $z_0>0$,

$$
 z_0(T/z_0^2)^{2+\gamma}
 \le C\rho^{1/2}K^{2+\gamma}J_0^{-3-2\gamma}
 = C\rho^{1/2} F_*^{1+\gamma/2}G^{\gamma/2}.
$$

Apply Hölder with the finite measure $\rho^{1/2}dy$. Thus $T/z_0^2$ belongs to $L^{2+\gamma}(z_0\,dy)$, implying condition 3. No $2+\gamma$ moment of $z_1/z_0$ was used.

For complex mass $\zeta$ in the two sectors write $s=|\zeta|$. Use the reflected conjugate $\overline{f_{\bar\zeta}}$. The first centered numerator after division by $z_0$ is $\zeta^2\int\omega L f_\zeta\,dh/z_0^2$. Its modulus is bounded by $Cs^2 T/z_0^2$ and replacing the reading by $f_0$ costs $Cs^3 T/z_0^2$, also for the reflected factor. Write $R$ for the sum of positive-order mass ratios and $Z$ for the denominator divided by $z_0$. The fractional proof gives $R\in L^{1+\delta}(z_0\,dy)$ for some $0<\delta<1/2$. The higher numerator is bounded by $CB$ with $B$ the sum of absolute terms with mass labels $j\ge2$. Thus $B\le s^4 R$, $|Z|\ge(1+B)/2$ and

$$
 B^2/|Z|\le 2 B^{1+\delta}\le 2 s^{4+4\delta} R^{1+\delta}.
$$

Cauchy–Schwarz bounds the integrated cross terms by $Cs^{4+2\delta}$. Replacing both first readings costs $Cs^5$. With $\theta=(1+\delta)\gamma/(4+2\gamma)$ the reciprocal replacement uses

$$
 |1/Z-1|\le C(s^2R)^\theta,\qquad
 \frac{2}{2+\gamma}+\frac{\theta}{1+\delta}<1 .
$$

The resulting integrated error is at most $Cs^{4+2\theta}$ by Hölder on $(T/z_0^2)^2 R^\theta$. The $z_0=0$ strata cost at most $Cs^{4+2\delta}$ by first-positive centering. This leaves $\zeta^4 I(f_0)$ as the loss. For $0<\alpha<\min(1,2\delta,2\theta)$ the sector Cauchy bound on disks of radius $c_V|m|$ yields (5) of the volume proof. Difference quotients through order four and integration of $C|m|^{\alpha-1}$ for the fifth derivative give the asserted Hölder estimate, including across zero. The exponent is independent of the probe.

For the converse each fixed monomial is an analytic probe constant in mass. Its variance is even, and the constant and quadratic coefficients are fixed by the fractional proof. Thus four continuous derivatives force a finite fourth limit in (1) of the fourth-response proof, giving condition 2. Normalization requires positive zero-mass partition. The test is semialgebraic in $W$ and independent of finite $\beta$ because the positive domain and derivative graphs have these properties. A negative test need not detect failure of the physical first lift. No degree bound, physical truth value or uniform cutoff estimate follows.

## Executed checks

```sh
base=160addf3f62372f35f9bef81ad3b6382faa6ed7f
rev=89f83c89b1a62fbab2d3323352f7df5112782307
sub=n1/research/overlap_adjoint_20261205
git diff --check "$base" "$rev" || exit 1
for file in "$sub"/check_overlap_{centered_test,majorant_test,hard_jets,fractional_fibers,fourth_response,coefficient_laws}_dec13.py
do
  git show "$rev:$file" | python3 -I -B - || exit 1
done
```

Whitespace passed. The six immutable programs passed **75,520**, **43,229**, **59,637**, **35,534**, **54,573** and **50,423** assertions respectively. The submitted centered program counts $3\cdot 4^6\cdot 5+7\cdot8\cdot20\cdot4+24\cdot25\cdot8\cdot2=75,520$. Its equal-law line checks the scalar masses separately. I also directly tested the case $p_2=3p_0$ for the atomic laws.

Independent runs gave **259,000** two-copy, sign and complex-phase checks on two through eight atoms, **23,000** exact Gaussian-integer checks of the moving reflected square completion near both real rays in a six-mark model with first label zero through six, and **32,000** rational gain checks.

I also ran **4,432** exact Haar polynomial and loss checks. In this auxiliary example $x$ is the real coordinate of a Haar unit quaternion and $U_n$ the Chebyshev polynomial of the second kind. For $1\le n\le32$ the even moments $\int x^{2j}dh=\binom{2j}{j}/((j+1)4^j)$ and vanishing odd moments gave

$$
 \int U_n^2\,dh=1,\qquad
 \int x^j U_n(x)\,dh=
 \begin{cases}0&0\le j<n,\\ 2^{-n}&j=n.\end{cases}
$$

For $0<y<1$, integer powers $1\le a\le15$, $0\le b\le7$ in this example, unit weight, $p_0=y^a/4$, $p_2=(1+y^b U_n(x)/(n+1))/4$, the normalized difference at $x^n$ is $y^b2^{-n}/(n+1)$. Consequently the exact loss density is

$$
 \frac{z_1^2}{z_0}|h_1(x^n)-h_0(x^n)|^2
 =\frac{y^{2b-a}}{4^{n+1}(n+1)^2}.
$$

This tests the threshold $2b-a=-1$ and cancellation of lower powers of $x$. The example does not evaluate the interacting gauge integral.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
