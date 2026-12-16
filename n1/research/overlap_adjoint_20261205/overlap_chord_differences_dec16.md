# Cubic differences for the weighted overlap pair

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**9cb19ba623008afe624e87358c7712ce1859dd82**.

## 1. The ordered measure

Use [tree moments (1)–(5)](overlap_tree_moments_dec15.md)
**7fd558e7fbb2558c5ee66525e2478a86408f71f9**
and [the full centered minor (1)–(3)](overlap_centered_minors_dec15.md)
**33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c**.
The first missing estimate here is the two-label
weighted mass in physical units with the neutral
inverse included. We derive a criterion in the
original integrated readings and a matrix identity
for its invertible part.

Keep the massless adjoint half overlap $D$ on
$N=32b$, $b=3^j\ge3$, $V=N^4$, periodic gauge
and spatial spin, antiperiodic time. Use the
original positive exponent $\lambda^T C D\lambda/2$
with charge $C$, smooth collar measure $d\mu_\beta$,
$\beta/\log N$ in a compact positive interval,
$x_b=2/(b+1)$ and $Z_0=\int\operatorname{Pf}(CD)d\mu_\beta$.
Write $p_{\rm red}$ for the product of square
roots of all nonzero singular values with complex
multiplicity, $E_+,E_-$ for the inclusions of the
whole kernel by chirality. Write $h_+,h_-$ for
their quaternionic dimensions. A quaternionic
line consists of two complex coordinates paired
by the antiunitary of the centered minor.
Use $D^+$ for the inverse on the complement,
extended by zero, and

$$
       K=D^+-(1-E_+E_+^*-E_-E_-^*) .
$$

This removes the identity contact on the complement.
The block $K_{+-}$ maps minus to plus.

For two ordered physical sites $X,Y$ on the unit
torus grid, $\mu_N(\{(X,Y)\})$ is $x_b^2/Z_0$
times the gauge integral of the sum of the undivided
ordered line readings $B(I,J)$ of tree moments
(1). Here use one plus line at $X$ and one minus
line at $Y$, summing independently over the three
colors. The factors are $\lambda^T C P_i\lambda/2-1$
for the line projections $P_i$.
At each field write $a_\pm(X)$ for half the complex
trace of $E_\pm E_\pm^*$ at the site. The **sum
before gauge integration** is exactly

$$
 p_{\rm red}
 \begin{cases}
  \tfrac12\|K_{+-}(X,Y)\|_{\rm HS}^2,& h_+=h_-=0,\\
  a_+(X)a_-(Y),& h_+=h_-=1,\\
  0,&\text{otherwise}.
 \end{cases}                                                         \tag{1}
$$

The norm is the Hilbert–Schmidt norm on the complex
coordinates. Indeed in the first case a quaternionic
scalar has complex determinant equal to half its
squared Hilbert–Schmidt norm. In the second the
matrix of the centered minor is block triangular
after swapping columns. Its determinant in modulus
is the product of the two squared projected line
norms. Each site trace sums to one over the sites
in this case. All other fields are excluded by
the exact selection rule. Equation (1) includes
$X=Y$ without deleting either factor.

## 2. Positive trigonometric tests with the mesh term

Let $q_{12}$ be the squared chord between $X,Y$,
the sum of $2-2\cos(2\pi(X-Y)_\ell)$ over the four
axes $\ell$. As in tree moments (3) take

$$
 t_{12}=\max(N^{-1},\min(1,\sqrt{q_{12}})),\qquad
             w(t)=t^4(1+\log(1/t))^2 .
$$

For any nonnegative two-label measure $\mu$ on
this grid let $\widehat\mu(k)$ be its integral
against $\cos(2\pi k\cdot(X-Y))$ for an integer
frequency vector $k$. For each axis $\ell$ write
$e_\ell$ for its unit lattice vector. Set
$J=\lfloor\log_2(N/2)\rfloor$. Use the following
nonnegative combination, with the zero-frequency
term kept even on the diagonal,

$$
 \begin{aligned}
 &w(1/N)\widehat\mu(0)\\
 &\quad+
  \sum_{\substack{0\le j\le J\\{\rm dyadic\ levels}}}
  2^{-4j}(1+j)^2
  \sum_{\ell\ {\rm axes}}\left[
    20\widehat\mu(0)-30\widehat\mu(2^j e_\ell)
     +12\widehat\mu(2^{j+1}e_\ell)-2\widehat\mu(3\cdot2^j e_\ell)
                              \right] .
 \end{aligned}                                                       \tag{2}
$$

There are absolute constants $0<c<C$ such that
(2) lies between $c\mu(w(t_{12}))$ and
$C\mu(w(t_{12}))$. Thus boundedness of (2)
for the mixed measure is equivalent to the two-label
hypothesis of tree moments. The same comparison
holds for either same-chirality measure of that
note. It does not assert the hypothesis.

To prove this, use the exact identity

$$
   |1-e^{\mathrm i\theta}|^6
       =20-30\cos\theta+12\cos(2\theta)-2\cos(3\theta).
$$

Let $d$ be the maximum of the four shortest
coordinate distances in the unit torus. Then
$4d\le\sqrt{q_{12}}\le4\pi d$. At $d=0$ the
pointwise value in (2) is $w(1/N)$.
Otherwise $1/N\le d\le1/2$. Choose $j_*$ largest
with $2^{j_*}d\le1/2$. Then $0\le j_*\le J$ and
$1/4<2^{j_*}d\le1/2$. In a maximizing axis the
sixth power is at least eight at that level.
Moreover $2^{-4j_*}(1+j_*)^2$ lies between fixed
positive multiples of $w(t_{12})$ by the chord
bounds and these inequalities. In detail the
ratio $t_{12}/d$ lies in $[1,4\pi]$ and
$1+\log(1/d)$ differs from $1+\log(1/t_{12})$
by at most $\log(4\pi)$. This proves the lower
bound.

For the upper bound the sixth power in each axis
is at most $\min(64,(2\pi\,2^j d)^6)$. For
$j\le j_*$ the sum is bounded by

$$
 C d^6 (1+j_*)^2
       \sum_{\substack{0\le j\le j_*\\{\rm dyadic\ levels}}} 2^{2j}
          \le C' 2^{-4j_*}(1+j_*)^2 .
$$

For $j>j_*$ use the geometric tail with the
quadratic factor. The mesh term costs at most
$w(t_{12})$ by monotonicity. This proves the
comparison pointwise, so also with any additional
nonnegative weight.

## 3. Matrix form

Let $U_{j,\ell}$ denote site multiplication by
$\exp(2\pi\mathrm i\,2^j X_\ell)$ on all internal
slots. This phase need not preserve a paired
line. Use the complex spaces in this calculation.
For a matrix $T$ between two site spaces let
$\operatorname{ad}_U T=UT-TU$, using the same
phase on the row and column sites. Then

$$
 \|(\operatorname{ad}_{U_{j,\ell}})^3 T\|_{\rm HS}^2
      =\sum_{X,Y\ {\rm sites}}
             |1-e^{2\pi\mathrm i\,2^j(X-Y)_\ell}|^6
                                 \|T(X,Y)\|_{\rm HS}^2 .            \tag{3}
$$

This follows entry by entry, also at a seam.
Consequently the first case in (1) contributes
to (2) precisely

$$
 \frac{x_b^2}{2}\mathbb E_0
 \left[w(1/N)\|K_{+-}\|_{\rm HS}^2
      +\sum_{\substack{0\le j\le J\\{\rm dyadic\ levels}}}
        2^{-4j}(1+j)^2
           \sum_{\ell\ {\rm axes}}
                \|(\operatorname{ad}_{U_{j,\ell}})^3 K_{+-}\|_{\rm HS}^2
                    \right] .                                      \tag{4}
$$

Here $\mathbb E_0$ uses $\operatorname{Pf}(CD)d\mu_\beta/Z_0$
on the invertible locus, of full vacuum probability.
The second case contributes (2) evaluated on the
site product in (1) integrated with
$x_b^2 p_{\rm red}\,d\mu_\beta/Z_0$ on that case.
It is not contained in (4). At every fixed cutoff
the original undivided line integrals are bounded
functions of the matrix entries. Positivity and (1)
therefore justify these integrations even near a
zero. Dropping the mesh term could lose an
arbitrarily large coincident mass in a family of
positive measures.

[Exact checks](check_overlap_chord_differences_dec16.py)
test the ordered line weights, torus scales, Fourier
coefficients and noncommutative commutator identity.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
