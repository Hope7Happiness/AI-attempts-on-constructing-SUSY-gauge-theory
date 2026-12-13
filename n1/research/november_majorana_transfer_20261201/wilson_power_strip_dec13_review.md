# Technical review of the Wilson polynomial inverse near the free time exponent

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(7), including the support, degree and coefficient bounds.** The inverse is that of the auxiliary skew matrix on every link field. The original Wilson matrix can be singular even at the lower mass edge. Removing the shift in the signed integral remains open.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `35acdbb7e3b8adbaa034f16573adc366e185650c` | `9a2423dbf1956b29d46cfd502b2df813042593a7` |
| Direct parent | `2b0ced296340c96194424734dc07a7c5e0e7bedc` | `a3e59838f71142dd42c31a2f36611a6259cbc9d9` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/62eabb2782ea3fe748044fe643ffe268e6fb4edf) | `62eabb2782ea3fe748044fe643ffe268e6fb4edf` | `ce49d54eb3599da5aaad9a35817e495ffdd94cb2` |

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_power_strip_dec13.md` | `31a1533b13d04425c55d7c2e171b6d21721efd7a` |
| `wilson_polynomial_inverse_dec12.md` | `2f33e096a6d3031bf47070b2ff0918e135553619` |
| `wilson_local_spectral_filter_dec13.md` | `25e55c61e8d90a18dfc293a1231bfcf28c83585e` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` |
| `check_wilson_power_strip_dec13.py` | `5b6ce8ae94554fb7668130c1c0a2ec26e9370eb8` |
| `check_wilson_polynomial_inverse_dec12.py` | `22bf0d67cce4f1a30ecc971beaeed5c0ec46538e` |
| `check_wilson_local_spectral_filter_dec13.py` | `3abdb17e0588d6e23ab14bb7cb9cbd0cd9d0a253` |
| `check_wilson_restricted_sign_dec12.py` | `93f42f397d51013e041abff185ec872e9aae240e` |
| `../joint65_20261211/joint_pressure_integral_dec12.md` | `06912f0508a715ed4c2645317eab7a615b5f79be` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `../joint65_20261211/check_joint_pressure_integral_dec12.py` | `f88a44bdf296480fe656a80fccf2b5f16eb6b58b` |
| `../joint65_20261211/check_transported_resolvent_dec12.py` | `857146c730a0ab905a7ba29589469d9e7a42b09d` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |

I checked [Gap.lean, WilsonFrame and increments](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L99) at blob `db71bd3e8cf38dc64154e75552717e434acbc64d`. Its $H_0$ uses Wilson mass $-1$. Thus the original $D_W(m)$ is $H_0+(1+m)1$. Real adjoint shifts with any of the sixteen real spin seams are unitary and commute with spin. The proof uses the frame identities without a global plaquette restriction. This was source inspection without Lean elaboration.

## Free symbol and the complex strip

Let $X=\beta^{1/64}$, $b=\log X$, $2/X\le |m|\le1/2592$, $d=1+m$. The smaller possible $|\log d|$ at the two inner endpoints is $\log(1+2/X)\ge2/(X+2)$. Thus $a=|\log d|-1/X\ge1/(2X)$ for $X\ge6$. The original Hermitian Wilson matrix is $H=\mathrm{chir}\,D_W(m)$. At complex momentum $p$ and $u=\sum_{i\ \mathrm{spatial\ axes}}(1-\cos p_i)$ the free square is

$$
 H_{\rm f}(p)^2=\left[(d+u-\cos p_0)^2+
 \sum_{\mu\ \mathrm{axes}}\sin^2 p_\mu\right]1=\mathcal D(p)1.
$$

This is Clifford multiplication of trigonometric polynomials, with no conjugation at complex $p$. Write $k=\operatorname{Re}p$, $v=\operatorname{Im}p_0$. At real spatial momenta, expanding $\sin^2 k_i=2(1-\cos k_i)-(1-\cos k_i)^2$ gives

$$
 \operatorname{Re}\mathcal D=(d+2-d^{-1})u
 +2\sum_{i<j\ \mathrm{spatial\ pairs}}(1-\cos k_i)(1-\cos k_j)
 +2(d+u)[\cosh(\log d)-\cos k_0\cosh v].
$$

For $|v|\le|\log d|-1/(2X)$ the cosh gap is at least $|\log d|/(2X)-1/(8X^2)\ge1/(8X^2)$. The coefficient $d+2-d^{-1}$ is bounded below by one. At zero spatial height the derivative of the real part with respect to $\operatorname{Im}p_i$ is $-2\sin k_i\sin k_0\sinh v$. Bounded second derivatives therefore give a loss at most $C\zeta |k_0|/X+C\zeta^2/X^2$ throughout the spatial heights $2\zeta/X$. Absorption into the real quadratic lower bound proves (5) for small fixed $\zeta$.

## The supremum before summation

On each shifted torus use the symbol $F_s=(1+s)(H_{\rm f}-\mathrm i s)/(\mathcal D+s^2)$ for $s\ge0$. Direct differentiation gives

$$
 \partial_sF_s=
 \frac{(H_{\rm f}-\mathrm i)(\mathcal D-s^2)-2s(H_{\rm f}+\mathrm i\mathcal D)}
 {(\mathcal D+s^2)^2}.
$$

For $s\ge1$ this is bounded by $C/s^2$. For $0\le s\le1$, take $A=X^{-2}+s^2$. In the radial variable $y=|k|^2$ and with any fixed squared radius $Y$ containing the real momentum cube,

$$
 \int_0^Y\frac{y\,dy}{(y+A)^2}=\log(1+Y/A)-\frac{Y}{Y+A},
 \qquad
 \int_0^\infty\frac{y\,dy}{(y+A)^4}=\frac1{6A^2}.
$$

Differentiating numerator and denominator separately on this interval gives
$\|F_0\|_2\le C\sqrt b$ and $\|\partial_sF_s\|_2\le C(\sqrt b+s/A)$. The integral of $s/A$ is $\tfrac12\log(1+X^2)$. For Fourier coefficients denoted by a hat, Minkowski and Parseval now give

$$
 \left\|\sup_{s\ge0}|\widehat F_s|\right\|_{\ell^2}
 \le \|\widehat F_0\|_{\ell^2}
    +\int_0^\infty\|\widehat{\partial_s F_s}\|_{\ell^2}\,ds
 \le Cb .
$$

This applies entry by entry with fixed spin dimension. In each of the sixteen orthants the contour shift adds at least $w(z)+2c|z|_1/X$ in the Fourier weight for $2c\le\min(1/2,\zeta)$. Here $w$ is (1) and $|z|_1$ is the sum of absolute coordinates. The remaining Cauchy–Schwarz factor is $\coth(c/X)^2\le C X^2$. This proves (4) with the supremum over the real shift inside the displacement sum. It allows a different field for each matrix entry.

## The local polynomial and variation

Use $M=\lceil Xb^2\rceil$, $W_0=X^3b^6$, $T=X^2b^2$, $r=X^{-6}b^{-8}$ and $\tau=X^{-18}b^{-34}$. The average $A_x$ of half the fundamental face deficits is in $[0,1]$. Its denominator is bounded below by the weight inside radius $W_0$ and above by the full exponential sum on the cover, both of order $W_0^4$. The radius $W_0 b^2$ truncation contributes at most $Cb^8e^{-b^2/2}$ on moving the center by at most $M+2$. On common bases the weight quotient is at most $e^{(M+2)/W_0}$ in either direction. This proves (6). A rough face at distance at most $M+2$ gives
$A_x\ge c r/W_0^4=c b^2\tau\ge\tau$ eventually.

For $n=\lceil X^9 b^{19}\rceil$ the trap $G$ uses the square of the normalized degree $n$ Chebyshev polynomial. Its denominator before squaring is $\cosh(2n\operatorname{artanh}\sqrt\tau)\ge e^{2n\sqrt\tau}/2$. Therefore on $[\tau,1]$ the error $1-G$ is at most $4e^{-4b^2}$. In particular the rough center has $q_x=T G(A_x)^{4096}\ge T(1-16384e^{-4b^2})\ge T/2$. On $[0,\tau]$ positivity of the derivatives of the Chebyshev polynomial at arguments above one gives increasing concavity of $G$. The constant continuation from $\tau$ is still increasing in the weak sense and concave, with value zero at the origin. Its multiplicative comparison follows by applying concavity between zero and the larger argument. Its Lipschitz bound is $C n^2$ by Markov's inequality.

Consequently
$G(A_y)\le e^{(M+2)/W_0}G(A_x)+C[n^2 b^8 e^{-b^2/2}+e^{-4b^2}]$
and conversely. If the multiplicative term is at least one the powered estimate is immediate. Otherwise use the Lipschitz constant $4096$ of the power on $[0,1]$. Thus

$$
 |q_y-q_x|\le (e^{4096(M+2)/W_0}-1)q_x
   +CT(n^2 b^8e^{-b^2/2}+e^{-4b^2})
 \le C X^{-2} b^{-4}(1+q_x).
$$

On a good cube $G(A_x)\le Cn^2 X^{-22}\le C X^{-4}b^{38}\le X^{-3}$ eventually. Hence $q_x/T\le X^{-12288}\le X^{-6400}=\beta^{-100}$. This proves (3) and (7).

## Residual, inverse and coefficients

Write $J=C\,\mathrm{chir}$ for the skew unitary charge factor. The Wilson charge identity gives $H^T J=JH$. The real diagonal site polynomial commutes with $J$, so $B(t)=J[H+\mathrm i(q+t)]$ is skew. In the product of the transported trial row and $B(t)$, the rightmost $J^{-1}$ cancels on the left of the stencil. There is no commutation of $H$ with the nonconstant site shift.

The summable envelope in (4) absorbs $1+t+q_x$ in the truncation and $1+q_x$ in the relative variation. An appended hop costs a bounded weight ratio. At a smooth center at most $M+1$ swaps cost at most $2\sqrt{2r}$ each by the represented face chord. The rough alternative costs at most $2/(1+T/2)$ after the same envelope. The three contributions to the weighted row bound are therefore at most

$$
 C X^2b e^{-c(M-1)/X},\qquad
 C X^2b\, X^{-2} b^{-4}=C b^{-3},\qquad
 C X^2b[(M+1)\sqrt r+T^{-1}]\le C/b.
$$

All tend to zero. These bounds precede taking the sum of entrywise suprema. The factor $1+q_x$ in the variation must stay paired with the same field's resolvent until it cancels.

For complex scalar $q$ with $|\operatorname{Im}q|\le c_0/X$, (5) gives
$\operatorname{Re}[\mathcal D+(t+q)^2]\ge c'(|k|^2+X^{-2})+(t+\operatorname{Re}q)^2$ for small $c_0$. This also covers the small negative real extension of the approximation ellipse. The weighted inverse entries are analytic there and bounded by $C X^2$. Under $q=T(2+w+w^{-1})/4$ the imaginary height is at most $(T/2)\sinh(c_1/(XT))$. Truncating the symmetric Laurent sum at $\lceil X^3 b^4\rceil$ costs at most $C X^2(XT)e^{-c_2 b^2}$ per weighted entry. Including the number of displacements and the stencil, the residual cost is at most

$$
 C(M+1)^4 (1+T+\beta^2) X^2(XT)e^{-c_2 b^2}
 \le C X^{137} b^{10} e^{-c_2 b^2}\longrightarrow0 .
$$

The exponent $137$ includes $\beta^2=X^{128}$. For $t>\beta^2$ the exact choice $Q=(\mathrm it)^{-1}J^{-1}$ gives $D=1-QB(t)=-(H+\mathrm i q)/(\mathrm it)$ with $\|D\|_w\le C T/t$. Hence both ranges contract by at most $1/8$ eventually. For every integer $k\ge0$,

$$
 \left(\sum_{\substack{0\le j\le k\\\mathrm{Neumann\ series}}}D^j Q\right)B(t)
 =1-D^{k+1}.
$$

The absolute path sum for the remainder is bounded by the product of the step bounds. The ordinary finite matrix norm by maximum absolute row sum is dominated by the weighted one. The limit is the inverse, including at $t=0$.

Each face deficit has degree at most four and bounded absolute quaternion coefficient sum. The normalized average retains both bounds even as the cube grows. Since $1-\tau$ stays bounded away from zero, the Chebyshev recurrence gives degree at most $C n$ and log coefficient sum at most $C n$ for $q_x/T$. The outer recurrence multiplies these bounds by at most $C X^3 b^4$, giving $C X^{12} b^{23}$. The path adds degree and log cost at most $C M$. The stencil adds one further site polynomial, boundedly many hops and at most logarithmic cost in $\beta$ in the first range. In the second range $1/t$ cancels against the row normalization. The step weights cost at most $e^{C(M+1)}$. These estimates fit $L=\lceil X^{12}b^{25}\rceil$. The support radius satisfies
$W_0b^2+M+3\le R=\lceil X^3 b^9\rceil$ eventually, also for an onsite factor evaluated at the far end of a row. Since $\beta/\log N$ stays in a positive compact interval, $2R<N$ eventually. Each lift is unique per step and the flat seam signs multiply along the lifted walk, including winding.

## A singular Wilson input at the lower edge

As a stress test take integer $h\ge73$, $X=h^2+1$, $\beta=X^{64}$, $N=\lceil e^{\beta/4}\rceil$, $m=-2/X$ and periodic spin signs. Use the constant fundamental quaternions $(h,1,0,0)/\sqrt X$ and $(h,0,1,0)/\sqrt X$ in directions one and two and identity elsewhere. The adjoint rotations have cosine $1-2/X$ and sine $2h/X$. On zero momentum the scalar Wilson part in color space is

$$
 m1+\frac{2}{X}\operatorname{diag}(1,1,2)=\frac{2}{X}\operatorname{diag}(0,0,1).
$$

For any spinor $v$ take the three color components $(v,\gamma_1\gamma_2v,0)$. The derivative part has only a possible third component
$(2h/X)(\gamma_1\gamma_1\gamma_2v-\gamma_2v)=0$.
Thus the original matrix has a kernel. The quaternion commutator has scalar part $1-2/X^2$, giving $A_x=1/(6X^2)>\tau$. The shift is spatially constant and positive. On this kernel $B(t)^{-1}J$ acts by $1/[\mathrm i(q_x+t)]$. This example checks the distinction between the two inverses.

## Executed checks

```sh
set -eo pipefail
base=35acdbb7e3b8adbaa034f16573adc366e185650c
rev=62eabb2782ea3fe748044fe643ffe268e6fb4edf
sub=n1/research/november_majorana_transfer_20261201
joint=n1/research/joint65_20261211
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{power_strip_dec13,polynomial_inverse_dec12,local_spectral_filter_dec13,restricted_sign_dec12}.py "$joint"/check_{transported_resolvent,joint_pressure_integral}_dec12.py; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
git diff --exit-code 6043944792b142661afd9504ab3ebe822530ff3c "$rev" -- "$sub/wilson_restricted_sign_dec12.md"
```

Both whitespace checks passed. Only the proof and checker were added over the direct parent. The charge source matched the earlier pinned commit. The six programs passed **6,867**, **5,340**, **20,147**, **25,218**, **124,318** and **25,925** assertions in command order.

Independent exact runs used `python3 -I -B -`.

* **14,980 checks** used seed $2706401$, $X=6401,65537$, both mass signs at both endpoints and all sixteen contour signs. I used rational points on the unit circle and rational height exponentials $\max(d,d^{-1})(1-1/(2X))$ in time and $1+1/(64X)$ in space, with reciprocals for the opposite signs. I tested both components of the complex square, the simultaneous complex shift through real part $X^{128}$ and imaginary magnitude $1/(32X)$, and the finite Fourier analogue of the variation estimate. A four-dimensional two-point grid in each axis checked Parseval on successive differences and the supremum inside the sequence over eight shifts.
* **1,579 checks** covered the rational derivative, both four-dimensional radial integrals and the shift integral, nonnegative coefficients of the translated Chebyshev polynomials, cutoff loss in explicit four-dimensional shells, and relative variation including the literal power $4096$.
* **125 checks** used the singular example with $h=73,80,129,1024$. The zero-momentum block had complex nullity four. I checked both inverse products and kernel action at four positive effective shifts. A two-site periodic time block with site shifts one and two and additional shift 64 tested noncommutation, skewness, contraction, nine finite Neumann identities and failure of the reversed order.

The finite controls test the algebra. The contour and support estimates establish the asymptotic range.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
