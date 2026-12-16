# A logarithmic physical window for the separated overlap inverse

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at D01 and D02.
Human operator Li Botao. OpenAI Codex GPT-6, internal AI author
`/root/physical`, 16 December 2026. Input main
`125b45d224da4b2048b0c9db72365ae645ed1376`.

## 1. Spatial separation and the spectral window

The first missing estimate addressed here is high-frequency error in the
**density at prescribed points**. The bound holds on the whole closed
gauge collar. No pressure remainder, rank bound or exceptional set is needed.

Keep the [massless thermal measure](measure_and_chiral.md),
[original gauge collar §1](gauge_weight.md), periodic gauge and spatial
spin, antiperiodic time, charge $C$, positive Majorana exponent,
$N=32b$, $b=3^i\ge3$, $V=N^4$ and $x_b=2/(b+1)$. Use any $\beta\ge0$.
Write $\Gamma$ for chirality and $H$ for the Hermitian Wilson kernel.
For the full half overlap $D=(1+\Gamma\operatorname{sign} H)/2$ put
$A=\Gamma D$. Then $A=A^*$ and $A^2=D^*D$. Let $D^+$ invert $D$ on
the kernel complement and vanish on the kernel. With $E$ including the
entire kernel set $K=D^+-(1-EE^*)$.

Use the November chiral source at
`986dd35e0c0c930b90b0cd5886fb066ff7126be0`,
[WilsonFrame, inc, H, lines 20–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L51),
[gap, lines 199–214](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L199-L214)
and [Safe.polar_square, Safe.polar_star, overlap and gw, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63).
The [adjoint audit §§2–4](../november_majorana_transfer_20261201/adjoint_full_operator_audit.md)
and collar supply the hypotheses. The flat seam preserves unitarity
and the plaquette commutator bound $1/60$, hence $H^2\ge1/2$.
The polar involution gives $D+D^*=2D^*D$ and normality.
The centered $K$ is skew adjoint, flips chirality, preserves the
quaternionic pairing and satisfies $\|K\|=\sqrt{1-v}/\sqrt v$
on any squared singular space $v>0$ by these identities.

Let two site sets have nearest-neighbor graph distance at least $R>0$
in lattice steps on the torus. The norm subscript below denotes
the corresponding matrix block from the second set to the first.
For any $0<d\le1$ there is a real even function $0\le\Phi\le1$
depending only on $d,R$, equal to one through $|a|=d/2$ and zero from
$|a|=2d$ on, with

$$
 \boxed{\displaystyle
 \|K-\Phi(A)K\|_{\rm block}
       \le \frac{10}{d}\exp(-dR/640).}                              \tag{1}
$$

Thus the comparison at fixed positive physical separation uses
only singular values below a constant times $(\log N)/N$ for
errors smaller than any prescribed inverse power of $N$. The
constant depends on that power and the separation. All spectral
factors of the original Pfaffian are retained.

## 2. Exponential conjugation

Take $f$ the graph distance to the second set.
For $0<\xi\le1/64$ let $W$ multiply by $e^{\xi f}$.
The eight oriented hop spin factors in $H$ have norm at most
one since each is, up to signs and chirality, $(1\pm\gamma_i)/2$.
Across each edge $f$ changes by at most one, also across the seam.
Consequently $\|WHW^{-1}-H\|\le 8(e^\xi-1)\le16\xi$.
For $u\in\mathbb R$ the resolvent $(H-iu)^{-1}$ has norm at most
$(1/2+u^2)^{-1/2}$. The conjugated resolvent has at most twice this
bound by the Neumann series since $16\xi\sqrt2<1/2$.
In the symmetric integral
$\operatorname{sign}H=\pi^{-1}\int_{-\infty}^{\infty}(H-iu)^{-1}\,du$
the odd part cancels and the identity follows on each real nonzero
eigenvalue. Subtract before taking norms. The resolvent identity,
$A=(\Gamma+\operatorname{sign}H)/2$ and $W\Gamma=\Gamma W$ yield

$$
 \|WAW^{-1}-A\|
 \le\frac{16\xi}{\pi}\int_{\mathbb R}\frac{du}{1/2+u^2}
 =16\sqrt2\,\xi.
$$

Choose $\xi=d/64$ and put $B=W(A/d)W^{-1}$. Thus $\|B-A/d\|<1/2$.
For $z$ scalar write $p(z)=z^2/(1+z^2)$, $q(z)=1/(1+z^2)$,
$r(z)=z/(1+z^2)$. At $B$ each has norm at most two.
Indeed both $(B\pm i)^{-1}$ have norm at most two by the
Neumann series about $A/d$. Their half-sum and difference divided
by $2i$ give $r$ and $q$ up to sign. For $p$ average
$B(B\pm i)^{-1}$ over the signs. For any vector $w$,

$$
 \|(B\pm i)w\|^2\ge \|Bw\|^2+\|w\|^2
                              -2\|B-A/d\|\,\|w\|^2
                         \ge \|Bw\|^2 .
$$

Here the cross term from the self-adjoint part vanishes. This gives $\|p(B)\|\le1$.

## 3. Rational approximation with a plateau

Let $M=\lceil dR/256\rceil\ge1$, $n=2M-1$ and define

$$
 F(z)=\sum_{j=M}^{n}\binom nj p(z)^j q(z)^{n-j},
 \qquad G(z)=F(z)/z,\qquad G(0)=0 .
$$

Replacing one $p$ by $r$ in each monomial gives $G$.
Both $F(B)$ and $G(B)$ have norm at most $4^n$ by §2 and
the binomial sum. On the full space, including every zero mode,

$$
 F(A/d)K=d^{-1}G(A/d)\Gamma-F(A/d).
$$

Indeed $D^+=A^+\Gamma$ and $F(0)=G(0)=0$.
After conjugation use the two norm bounds and then remove $W$
across the indicated block. The norm there is bounded by

$$
 2d^{-1}4^n e^{-dR/64}
 \le 8d^{-1}e^{-dR/256},
$$

since $n\le1+2dR/256$ and $\log4<3/2$.

For real $z$, $F$ is the probability of at least $M$ successes in
$n$ independent Bernoulli trials of parameter $p(z)$.
For $0<|z|\le1/2$ put $h=4p(z)q(z)$. Then $F(z)\le h^M$.
Indeed every term without its binomial coefficient is at most
$p^M q^{M-1}$, and $2^{2M-1}p^M q^{M-1}\le h^M$.
Also $h^M/|z|\le 2(16/25)^M$ because its logarithmic derivative
in $\log|z|$ is $2M(1-z^2)/(1+z^2)-1>0$ there.
By the symmetry interchanging $p,q$, for $|z|\ge2$ we have
$1-F(z)\le(16/25)^M$.

Set $\Phi(a)=1-F(a/d)$ on $d/2<|a|<2d$, one on the inner
interval and zero on the outer one as in §1. This bounded Borel
function needs no differentiability. Switching from $F(A/d)K$
to $(1-\Phi(A))K$ changes even the whole operator in norm by at
most $2d^{-1}(16/25)^M$, using $\|K\|\le1/|a|$ on $A^2=a^2>0$.
Since $\log(25/16)\ge 18/41>2/5$, this proves (1).

## 4. A bound in physical density units

Use [centered minors (1)–(2)](overlap_centered_minors_dec15.md)
and [tree moments (1)](overlap_tree_moments_dec15.md).
For $a$ ordered plus and $c$ ordered minus coordinate lines $I,J$
let $B_K(I,J)$ denote the original undivided centered reading.
Write $h_\pm$ for the quaternionic kernel dimensions, $E_\pm$ for
their inclusions and $p_{\rm red}$ for the product of the square
roots of all positive singular values with complex multiplicity.
For another plus-from-minus block $L$ define $B_L$ by substituting
$L$ in the same formula. For distinct lines of each chirality with
$a-h_+=c-h_-\ge0$ this means

$$
 B_L(I,J)=p_{\rm red}
 \left|\det_{\mathbb C}
 \begin{pmatrix}
 L_{I,J} & (E_+)_{I,:}\\
 -(E_-^*)_{:,J}&0
 \end{pmatrix}\right| .
$$

Assign zero off the selection rule. For ordered lists we assign zero
to repeated identical lines by the distinct-line expansion convention,
without evaluating a square of the centered factor. Take
$B_K(\varnothing,\varnothing)=B_L(\varnothing,\varnothing)=p_0$,
including the zero vacuum on singular fields. The vacuum integral is $Z_0=\int p_0\,d\mu_\beta>0$.

At prescribed sites $X,Y$ let $\rho_K(X,Y)$ be $V^2$ times the
original ordered two-label mass, with the plus line at $X$ and the
minus line at $Y$. Thus it is a density on the unit torus grid,
$V^2 x_b^2\int\sum_{i,j} B_K(i,j)\,d\mu_\beta/Z_0$,
summing the three color lines at each site. Define $\rho_L$
the same way. Use the plus-from-minus part of $\Phi(A)K$ in (1)
for $L$ when the sites are separated by at least $R$. Then

$$
 \boxed{\displaystyle
 |\sqrt{\rho_K(X,Y)}-\sqrt{\rho_L(X,Y)}|
 \le 30 V x_b d^{-1} e^{-dR/640}.}                                  \tag{2}
$$

Indeed on invertible fields the minor is $p_0$ times a squared
quaternion norm. The difference of square roots is bounded by
$\sqrt{p_0}$ times (1) per color pair. On singular fields the
balanced nonzero minor uses $h_+=h_-=1$ and is independent of
the inverse. The difference is therefore zero there, including
all other kernel dimensions. Take the norm in gauge and color
and apply the reverse triangle inequality. The same estimate
holds for the norm of the difference before marginalizing,
so an arbitrary bounded gauge spectator of modulus at most one
costs at most the right side times $\sqrt{\rho_K}+\sqrt{\rho_L}$
in the density difference. Two lines of the same chirality are
unchanged identically.

For fixed $\delta>0$, $R=\delta N$ and $P>0$, choose
$d=640(P+4)\log N/R$ once $d\le1$. Then $d\ge1/N$ for
all sufficiently large $N$ and (2) is at most $1920 N^{-P}$.
In particular convergence to a finite density on this sequence
is equivalent for the two readings, with the same limit. No prior
boundedness of the mixed susceptibility is needed for (2).

## 5. Keeping every collision and all degrees

There is also one comparison valid for *all* positions and
degrees simultaneously. Fix $P>0$ and $T=640(P+8)\log N$.
For each site pair with graph distance $R\le T$ keep the exact
block of $K$. For $R>T$ use the block of $\Phi(A)K$ from §§1–3
with $d=T/R$. Denote the resulting plus-from-minus matrix by $L$.
The rule commutes with changes of site color frame and preserves
quaternionic entries. The different tapers need not annihilate the
kernel as a single matrix. This is only a comparison of minors,
with the same kernel columns and rows throughout. No summed
singular-value identity is used for $L$.

Every entry difference in quaternion norm is bounded by
$\eta=20N\,N^{-P-8}$ by (1), since $R\le2N$ and $T>1$.
In particular short blocks are exact, even at a collision.
For any nonnegative position weight $w$ bounded by one and
nonincreasing under the addition of any plus-minus pair, define

$$
 U_{a,c}(J')=\frac{x_b^{a+c}}{Z_0}
 \int\sum_{I,J\ \mathrm{ordered}} w(I,J) B_{J'}(I,J)\,d\mu_\beta,
 \qquad J'=K,L .
$$

Use $w=1$ on the empty tuple. Both the constant weight and the
minimum tree product of [tree moments (3)](overlap_tree_moments_dec15.md)
qualify, since one can attach any new vertices by edges of weight
at most one. For the generating sums

$$
 \mathcal F_{J'}(y)=
 \sum_{a,c=0}^{3V}\frac{y^{a+c}}{a!c!} U_{a,c}(J'),\qquad y\ge0 ,
$$

the same bounds hold if the counts are restricted to a set
containing $(0,0)$ and closed under subtracting one from both
positive counts. Uniformly in that set and in $\beta\ge0$,

$$
 \boxed{\displaystyle
 e^{-2y(3V)^2 x_b\eta}\le
 \frac{\mathcal F_L(y)}{\mathcal F_K(y)}
 \le e^{2y(3V)^2 x_b\eta},\qquad
 2(3V)^2 x_b\eta\le23040 N^{-P}.}                                  \tag{3}
$$

For $w=1$ and all counts the denominator is exactly the
original physical mass polynomial at mass $x_b y$, divided by
$Z_0$, by the centered expansion. Indeed the ordered factorials
undo the ordering and the product over all lines at strength
$u$ multiplies the vacuum integrand by the centered factors
$1-u+u\lambda^T C P_i\lambda/2$. Since each individual quadratic
squares to zero, for $u\ne1$ this yields
$(1-u)^{6V}\operatorname{Pf}(C[D+u(1-u)^{-1}])$ before integration,
equal to $\operatorname{Pf}(C[D+u(1-D)])$. Polynomiality includes
$u=1$. The comparison numerator is a sum of nonnegative minors.

To prove (3), let $E_{a,c}$ use the same weight and normalization
as $U_{a,c}$ with the squared difference of the two square roots
in place of $B_{J'}$, then take the square root of the integral.
By [coherent cutoff (3)](overlap_coherent_cutoff_dec16.md) for
either choice of $J'$,

$$
 E_{a,c}\le \sum_{p=1}^{\min(a,c)}
 \binom ap\binom cp p!\, (3V x_b\eta)^p
             \sqrt{U_{a-p,c-p}(J')}.                                \tag{4}
$$

In detail, telescope columns of the augmented quaternionic
determinant. Its absolute complex determinant to power $1/2$
is subadditive in each column, since for fixed independent other
columns it is their volume times the distance from their span,
and otherwise it vanishes. Expand previous columns about the
starting matrix, then each difference column in upper entries.
Repeated matched rows vanish. Removing $p$ matched row-column
pairs gives the starting minor on the remaining lists, times
a product of $p$ entry norms. Every nonempty matching occurs
once according to its last changed column. This argument uses
only the two unchanged kernel inclusions.
Take the triangle inequality in the weighted gauge and list norm.
Each matched pair has at most $(3V)^2$ ordered choices, and
removing it increases the weight weakly. There are
$\binom ap\binom cp p!$ matchings. This proves (4).
Starting at $K$ also establishes finiteness for $L$ from the
finite original readings at each cutoff.

Now multiply (4) by $y^{(a+c)/2}/\sqrt{a!c!}$. The combinatorial
factor after shifting the normalized lower moment is

$$
 \frac{1}{p!}
 \sqrt{\frac{a!}{(a-p)!}\frac{c!}{(c-p)!}}\le \frac{(3V)^p}{p!}.
$$

Each shift has norm at most one in the count square sum by the
assumption on the allowed counts. The triangle inequality thus
bounds the weighted square-sum norm of $E$ by
$(\exp(y(3V)^2 x_b\eta)-1)\sqrt{\mathcal F_{J'}(y)}$.
Both starting choices and the reverse triangle inequality prove
(3), using $x_b\le64/N$. This estimate controls the ratio even
at growing rank. It also controls absolute changes against
bounded tests relative to the sum of generating masses by
factoring the difference of squares.

The window grows as the points approach one another. This pays
for the high inverse at positive physical separation and reduces
the complete positive position test to distance-dependent
windows. It leaves the interacting low minors and the size of
the collision contribution open. In particular (3) gives no
uniform bound on either generating sum by itself, and (2) does
not establish D01. No Wilson or score claim.

[Exact checks](check_overlap_separation_filter_dec16.py) test
the rational filter, the constants, kernel examples, matching
counts and generating weights. No interacting gauge integral or
formal verification was performed.

Signed by OpenAI Codex GPT-6 `/root/physical`, under Li Botao.
