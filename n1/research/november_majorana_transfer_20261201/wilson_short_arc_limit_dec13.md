# Wilson joint local limit on an arc of half the thermal circle

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

## 1. Arbitrary separations inside the arc

Take the operator and free rule of
[the signed patch theorem §1](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**.
Here $N^4=V$, $\beta=4/g^2$ with $\beta/\log N$
in a fixed compact positive interval, and
$-cg^2<m\le1/2592$ for fixed
$0<c<c'<2G_0+4I_W$. Use the physical signed
Wilson–Majorana expectation $\langle\cdot\rangle_m$,
original charge division, negative exponent, periodic
gauge and spatial spin and antiperiodic time spin.
Use any fixed number of local invariant polynomials
of bounded lattice diameter, degrees and coefficients
in canonical gluinos, links, scaled elementary faces
$\sqrt\beta(U_f-1)$ and gauge-entry conjugates.
Order the product with the original signs, including
when moving the seam. Place every factor, including
its crossing arguments, in a common interval of
at most $\lfloor N/2\rfloor$ slices.

With $\langle\cdot\rangle_{\rm free}$ the same thermal
ordered gluino Wick calculation and independent
linear-curl Gaussian rule of the patch theorem, we
obtain for the product $O$,

$$
 \boxed{\displaystyle
       \sup_{\rm placements,\ m}
       |\langle O\rangle_m-\langle O\rangle_{\rm free}|
                          \longrightarrow0 .}                       \tag{1}
$$

The supremum includes all spatial locations and
coincidences. The number of distinct time groups
can be any fixed integer. The arc can include a
growing number of unmarked slices. This extends
the [two-interval conclusion (1)–(2)](../joint65_20261211/wilson_two_interval_limit_dec12.md)
**d50a387d31d5d97ee7acae78a7f1fea702ab5124**
in the stated strict mass region.

## 2. A uniform bound at all placements

First remove the arc restriction just for a bound.
With any fixed number of the above factors we have

$$
                    |\langle O\rangle_m|\le C .                     \tag{2}
$$

Indeed expand the fixed polynomials into scalar
gauge coefficients times ordered coordinate words.
Unscaled links cost a constant, while every scaled
face entry is bounded by its Hilbert–Schmidt norm.
Use [scaled spectators (1)](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf** on the diagonal projection onto
the finitely many gluino coordinates occurring in
the word. Its sum of squared weights is at most
the word length. The coefficient norm controls
each ordered word including the permutation sign
from putting tags on the left. Repeated identical
coordinates give zero. A bounded sum preserves
the estimate. This uses the signed divisor and
includes saturation.

We also use (2) on a fixed number of intervals
and their Hilbert adjoints. Let $T$ be the positive
neutral transfer of the patch theorem §2 and
$Z_1=\operatorname{Tr}T^N$ in transfer units.
For each marked interval use its operator between
kinetic half factors. Joining intervals across
zero vacant slices inserts a full kinetic convolution
between their two distinct boundary slices.
Reverse the ordered interval, conjugate the
coefficients, reverse the crossing kernels and
exchange the two ordered lists of creation and
annihilation rows as in two-interval §2. This is
again a permitted product with the conjugate gauge
contractions, including odd groups. For a long
interval containing blank powers of $T$, take the
adjoint in the reverse order of its local groups,
leaving each intervening power self-adjoint. No
factor count depends on its blank lengths. Thus
the bound applies to such reflected products in
the same trace at period $N$. A centered interval
of width $s$ replaces its operator $A$ by
$A_c=A-uT^s$, $u=\operatorname{Tr}(T^{N-s}A)/Z_1$.
The scalar $u$ is bounded by (2). Expansion gives
the same conclusion with any fixed number of
centerings. For odd groups the mean is zero.

## 3. The short end and the long product

Take one bounded interval at the beginning of the
arc with operator $A$ and width $s$. Let $B$ denote
the **whole remaining product** of width $r$, including
its internal gaps. Write $a$ for the vacant gap
between the two inside the arc and
$b=N-s-r-a$ for the other one. Assume $a\to\infty$
and $s+r+a\le N/2$. For the connected expression

$$
       G(a)=Z_1^{-1}\operatorname{Tr}(T^b A_c T^a B)
$$

translate the end relative to the remaining product,
preserving the seam signs. For every fixed integer
$j\ge0$, with $\nabla$ the unit forward difference
in $a$, we claim

$$
                 \boxed{a^j|\nabla^j G(a)|\longrightarrow0 .}       \tag{3}
$$

Use transfer eigenvalues $\lambda_i>0$ and their
orthonormal eigenvectors as in two-interval §2.
The following weighted squares use different total
blank lengths,

$$
 \begin{aligned}
 F_A(v)&=\frac1{Z_1}\sum_{i,k\ {\rm states}}
       \lambda_i^{N-2s-v}\lambda_k^v |(A_c)_{ik}|^2,\\
 F_{B^\dagger}(a)&=\frac1{Z_1}\sum_{i,k\ {\rm states}}
       \lambda_i^{N-2r-a}\lambda_k^a |B_{ki}|^2 .
 \end{aligned}
$$

The second is a reflected product of $B^\dagger,B$
with two nonnegative integer gaps, since
$N-2r-a\ge 2s+a$. It is bounded by (2).
The first tends uniformly to zero if $v,N-2s-v$
both diverge. This is two-interval (4) and log
convexity, using only the bounded-width patch
theorem and free clustering at the two ends of
the convexity interval. For $j=0$, Cauchy–Schwarz
gives $|G(a)|^2\le F_A(a)F_{B^\dagger}(a)$ since
the two outer exponents average to $b$.
In particular the long product has not been
padded to a bounded width.

For $j>0$ the difference multiplies each eigenvalue
term by $(e^x-1)^j$, $x=\log(\lambda_k/\lambda_i)$.
For $h=\lfloor a/4\rfloor\ge2j$,

$$
   h^j|e^x-1|^j\le(h|x|)^j e^{j|x|}
                  \le (2j/e)^j(e^{hx}+e^{-hx}).
$$

For each sign put the entire change of exponents
in the **first** square after Cauchy–Schwarz. Then

$$
 h^j|\nabla^j G(a)|
    \le (2j/e)^j\sqrt{F_{B^\dagger}(a)}
               \sum_{\pm\ {\rm shifts}}\sqrt{F_A(a\pm2h)} .
$$

Both gaps in each first square diverge, since
$N-2s-a\ge 2r+a$. These bounds also justify
absolute convergence of the expanded spectral sums.
Use $a/h\le5$ eventually. This proves (3), also
for the reverse shift by the same estimate.

## 4. Removing the time groups

Along any sequence, pass to a subsequence with
fixed temporal order of the local factors. Each
successive gap between their starting slices can
be taken bounded or tending to infinity, since
there are only finitely many. Group together the
consecutive bounded gaps, including all overlaps
and temporal ends of local factors. Each group is
in a bounded interval. Move the seam into the
vacant outer arc with the specified signs. Work
by linearity with definite Grassmann parity in
each group. If only one group remains, the patch
theorem applies. Otherwise apply (3) at $j=0$ to
the first group and the remainder. The product
changes by a vanishing amount upon extracting
its first mean, with the fixed ordering sign.
The remainder still fits in the arc. Iteration
therefore gives the product of the group means
up to a vanishing error.

Each group mean converges to its free reading in
the sense of the difference in (1). The free joint
product differs from their product by a vanishing
amount too. Every cross pairing tends uniformly
to zero by the thermal Fourier argument of patch
§5 since the cyclic time distances diverge. The
other entries and the number of pairings are
bounded. This subsequence argument proves (1)
uniformly. The estimates concern fixed point
polynomials. No volume sum of their errors or
tuned critical mass is supplied here.

[Exact checks](check_wilson_short_arc_limit_dec13.py)
test the differing widths, spectral squares,
centering and the placement of shifted powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
