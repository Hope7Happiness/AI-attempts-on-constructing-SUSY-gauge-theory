# A quadratic chord estimate for the whole centered overlap hierarchy

Li Botao (operator), OpenAI Codex GPT-6 /root (analysis), issue #305.
The chiral mass law and the power supplied by each soft derivative enter
separately. Neither gauge fixing nor a weak-field expansion enters §§1–3.

## 1. One positive integral with two mass insertions canceled

Keep the thermal conventions and the untwisted quartet hypothesis of
[weighted marks §1](../overlap_adjoint_20261205/overlap_weighted_marks_dec16.md).
The lattice has $N=32b$, $b=3^J\ge3$, $V=N^4$, periodic gauge and spatial
spin, antiperiodic time and the original smooth collar $d\mu_\beta$.
Use the positive exponent and the complete half overlap $D$. Its squared
singular values $v$ run once per quartet, including exact zeros.
Write $w=1-v$, $p_m=\operatorname{Pf}(C[D+m(1-D)])=\prod(v+m^2w)$,
$Z_0=\int p_0\,d\mu_\beta$. The normalized soft strength in this note
is $zd$ where $d=1/N$ and $0<z\le1/2$. Each insertion is therefore
$zd/x_b$ times the one at $x_b=2/(b+1)$ in the dictionary. The dictionary
itself stays unchanged. The choice $z=Z_J/2$ is motivated by
[soft transport](soft_flow.md) when $Z_J\le1$, with a fixed multiplicative
matching factor allowed by decreasing the reference strength.

Choose the two squared masses $a_\pm=d^2(1\pm\sqrt{1-4z^2})/2$.
Define

$$
 Q(z)=\frac{p_{\sqrt{a_+}}p_{\sqrt{a_-}}}{p_d}
   =\prod_v\left[v+\frac{z^2d^4 w^2}{v+d^2 w}\right],\qquad
 \mathcal Q(z)=Z_0^{-1}\int Q(z)\,d\mu_\beta.                         \tag{1}
$$

Indeed $a_++a_-=d^2$ cancels the analytic term linear in squared
mass and $a_+a_-=z^2d^4$ supplies the remaining term. The quotient
is taken **before** gauge integration. At $z=1/2$ this is exactly
[the cyclic quotient](chiral/mass_quotient.md) with $k=2,s=d/2$.
Each zero contributes $z^2d^2$. For $v>0$ set
$q_v=z^2d^4 w^2/[v(v+d^2w)]$. Put $p_{\rm red}=\prod_{v>0}v$.
If $h$ is the sum of the quaternionic dimensions of the two chiral kernels,
there are $h/2$ zero quartets and
$Q=p_{\rm red}(zd)^h\prod_{v>0}(1+q_v)$.

For ordered lists of $k_+,k_-$ fine lines as in
[tree moments (1)](../overlap_adjoint_20261205/overlap_tree_moments_dec15.md),
let $k=k_++k_-$. Use their nonnegative undivided centered reading
$B(I,J)$ including both kernel inclusions and all contacts. Each distinct
line is selected once, repeated identical indices in a polarized subset sum
contribute zero. Let $t_{ij}$ be the physical chord clipped to $[d,1]$ as in
[chord differences §2](../overlap_adjoint_20261205/overlap_chord_differences_dec16.md).
Take the minimum over spanning trees of the product of **$t_{ij}^2$**
on edges, denoted $W$, with empty product one. Then with a collar
constant $C_*$ independent of the counts, cutoff, $z$ and gauge field,

$$
 (zd)^k\sum_{I,J\ {\rm ordered}} W B(I,J)
 \le C_*^k\, k_+! k_-!\min(k_+,k_-)!\ Q(z).                          \tag{2}
$$

Thus a bounded $\mathcal Q$ suffices at all fixed degrees and even after
summing (2) divided by the three factorials with any geometric weight
less than $1/C_*$. The edge weight $t^2$ dominates
$t^4(1+\log(1/t))^2$ on $0<t\le1$. It requires more near collisions.
The price for the new normalization when returning to the original $x_b$
is exactly $(x_b/(zd))^k$. The inverse-edge expectation in the sampling
test of tree moments §2 now has short-distance tail $C\rho^2$ since each
dyadic shell of radius $r$ costs $Cr^4/r^2$. Integrate leaves and choose
a minimizing tree containing a shortest edge as there.

## 2. A single commutator at the borderline power

Let $K$ be the centered inverse on the complement of the whole kernel,
extended by zero. Split $K=A+L$ with
$A=(D_d^{-1}-(D_d^{-1})^*)/[2(1-d)]$, $D_d=D+d(1-D)$.
By [screened pair (2)](../overlap_adjoint_20261205/overlap_screened_pair_dec16.md)
$L=K d^2 w/(v+d^2w)$ on each positive quartet. Both pieces vanish
on the kernel and reverse chirality. The squared quaternionic singular
values of the plus-from-minus block of $(zd)L$ obey, per positive quartet,

$$
 \ell_v=(zd)^2\frac{w}{v}\frac{d^4w^2}{(v+d^2w)^2}
        =q_v\frac{d^2w}{v+d^2w}\le q_v .                            \tag{3}
$$

Unit endpoints cost zero. Write $H=(zd)^2\sum_{i,j}t_{ij}^2|A_{ij}|^2$
over opposite fine lines, plus first. For each of the four axes let
$U$ multiply by the first circle character in that direction. Since
$t^2\le d^2+\sum_{\rm axes}|U(X)-U(Y)|^2$,

$$
 H\le (zd)^2\left[d^2\|A\|_{\rm HS}^2+
                   \sum_{\rm axes}\|[U,A]\|_{\rm HS}^2\right].
$$

The full complex Hilbert–Schmidt sum dominates the quaternionic one.
By the collar resolvent proof in screened pair (4), $\|[U,D]\|\le C d$.
Use $[U,D_d^{-1}]=-(1-d)D_d^{-1}[U,D]D_d^{-1}$ and its adjoint version
with the opposite character. The product of two Schatten fourth norms
bounds the Hilbert–Schmidt norm after the middle operator norm is
taken out. As $D_d^*D_d$ has values $v+d^2w\le1$ of multiplicity four,
we obtain a fixed $C_0\ge1$ such that

$$
 H\le C_0 z^2d^4\sum_v(v+d^2w)^{-2}
 \le C_1\left[z^2(1+h)+\sum_{v>0}\min(1,q_v)\right].                \tag{4}
$$

In the second step, above $1/2$ use the full dimension $3V$ and $Vd^4=1$.
At zero each summand including the prefactor is $z^2$. On $(0,1/2]$ it
is at most $z^2$ and at most $4q_v$. This proves (4) without an inverse
at zero or a repeated pole in the gauge integral.

## 3. Summing matchings without reinserting a singular label

Only $k_+-h_+=k_--h_-=m\ge0$ contributes, with $h_\pm$ the two
quaternionic kernel dimensions. Expand along opposite pairs as in
[soft minors (1)–(3)](../overlap_adjoint_20261205/overlap_soft_minors_dec16.md).
The only changes are the common strength and the edge weight.
Each matching extends to a tree with remaining weights at most one.
The determinant root is subadditive in a quaternionic column, so
Cauchy–Schwarz costs at most the number
$\sum_p\binom{k_+}{p}\binom{k_-}{p}p!\le2^k\min(k_+,k_-)!$.
With unordered sets the resulting upper bound is this number times

$$
    p_{\rm red}(zd)^h [y^m]\exp(yH)\prod_{v>0}(1+y\ell_v).
$$

Here $[y^m]$ extracts a coefficient. The exponential supplies the $p!$
divisor for unordered pairs, and the remaining minor sum is the elementary
symmetric sum of (3). For $0<y\le1/2$ and $q\ge0$,

$$
 \log(1+q)-\log(1+yq)
 \ge(1-y)q/(1+q)\ge\tfrac14\min(1,q).
$$

Take $y=\min(1/2,1/(4C_1))$. Positivity bounds the coefficient by
the value divided by $y^m$. Equations (3)–(4) now absorb the entire
positive-label exponential into $\prod(1+q_v)$. The remaining factor
$\exp(yC_1 z^2(1+h))$ is at most $\exp(k/8)$ for $k\ge1$.
Ordered lists restore $k_+!k_-!$. This proves (2) with
$C_*=2e^{1/8}/\sqrt y$, and $k=0$ follows directly from $p_0\le Q$.

## 4. Unrestricted high-spectrum removal at running strength

Assume here $\beta/\log N$ lies in a compact positive interval.
For a threshold $d\le D_*\le1$, omit the correction to $v$ in (1)
only where $\sqrt v>D_*$. Denote the integrated ratio by
$\mathcal Q_{\le D_*}$, keeping **all** unmarked factors.
For every sufficiently large $N$,

$$
 1\le\frac{\mathcal Q(z)}{\mathcal Q_{\le D_*}(z)}
 \le\exp\!\left(C z^2
   \left[1+\log(1/D_*)+\frac{(\log\beta)^2}{\beta^2D_*^4}\right]\right)
          +\exp[-V/(2\beta(\log\beta)^2)].                         \tag{5}
$$

Use the full-law common event of
[weighted tail §§2–3](../overlap_adjoint_20261205/overlap_weighted_tail_dec16.md)
at the input main. There are at most
$CV(t^4+(\log\beta/\beta)^2)$ quartets through singular value $t$.
On dyadic bands starting at $D_*$ sum $q_v\le z^2d^4/v^2$.
The fourth-power count contributes a constant per band, and the other
term a geometric sum with ratio $1/16$. This proves the exponential
factor by $1+q\le\exp(q)$. Off the event, (1) is bounded by
$p_{zd}$ since $d^2w/(v+d^2w)\le1$. Use the common-event bound for
$p_{x_b}$ by monotonicity and $zd\le x_b$, exactly as in weighted tail.
The denominator is at least one in vacuum units. This argument retains
the exceptional fields and proves (5) also for any common truncation
in powers of $z^2$ by positivity and convolution.

With $z\le C/\log N$ one can take
$D_*=\sqrt{\log\beta}/\beta$ for equivalence of boundedness, or
$D_*=L_N\sqrt{\log\beta}/\beta\le1$ with $L_N\to\infty$ for a ratio
tending to one. On the latter choice the exponent is at most
$C'[(1+\log\beta)/\beta^2+L_N^{-4}]$.
The argument uses the actual prior spectral count only. If an improved
count $CVt^4$ held to the mesh with the same exceptional estimate,
the accumulated cost would be at most $C z^2(1+\log N)$.
The [thermal test](thermal/README.md) examines exactly this borderline.
The unrestricted low integral, including saturated kernels, is open.
