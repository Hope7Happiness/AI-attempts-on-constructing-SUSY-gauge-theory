# A local Wilson inverse expansion within a power of the free time exponent

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**35acdbb7e3b8adbaa034f16573adc366e185650c**.

## 1. Quantitative range and statement

Use the [polynomial inverse construction (1)–(5)](wilson_polynomial_inverse_dec12.md)
**2f33e096a6d3031bf47070b2ff0918e135553619**
and [growing local filter §§1–2](wilson_local_spectral_filter_dec13.md)
**25e55c61e8d90a18dfc293a1231bfcf28c83585e**.
The former takes a fixed gap loss and the latter works
at smaller masses but with a short-range weight. Here
we approach the free time exponent with a specified
power loss and keep the cost of expanding the local
functions in link polynomials.

Use the full Wilson adjoint stencil on the gauge torus
of side $N$, $\beta=4/g^2$ with $\beta/\log N$ in a
fixed compact positive interval and arbitrary spin signs.
Write $X=\beta^{1/64}$, $b=\log X$. For all sufficiently
large $N$ take

$$
  2/X\le |m|\le1/2592,\quad d=1+m,\quad
  a=|\log d|-1/X,\quad
  w(z)=a|z_0|+\frac{\zeta}{X}
                    \sum_{i\ {\rm spatial\ axes}}|z_i|              \tag{1}
$$

on the integer cover, for a sufficiently small fixed
$\zeta>0$. Then $a\ge1/(2X)$ eventually. The spin matrices
commute with the unitary covariant shifts as in the
November [WilsonFrame and increment identities](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L20-L78)
**db71bd3e8cf38dc64154e75552717e434acbc64d**.
Use $H=\mathrm{chir}\,D_W(m)$, Hermitian, and
$J=C\,\mathrm{chir}$, unitary skew, with $JH$ skew.
For a step matrix use $\|\cdot\|_w$ of the polynomial
inverse proof, the maximum row sum of **entrywise
suprema over links** weighted by $e^{w(z)}$.

There is a real site polynomial $0\le q_x\le X^2 b^2$
such that $B(t)=J[H+\mathrm i(q+t)]$, $t\ge0$, is skew
and invertible on every field. There are step matrices
$Q$ and $D=1-QB(t)$, depending on $t$, with

$$
 \boxed{\begin{array}{c|cc}
 &\|Q\|_w&\|D\|_w\\ \hline
 0\le t\le\beta^2 &\le C X^2 b&\le1/8\\
 t>\beta^2 &\le C/t &\le C X^2 b^2/t
 \end{array}
 \qquad B(t)^{-1}=\sum_{j\ge0\ {\rm Neumann\ series}}D^jQ .}          \tag{2}
$$

Moreover put $R=\lceil X^3 b^9\rceil$ and
$L=\lceil X^{12} b^{25}\rceil$. Each step is a polynomial
supported in the cube of maximum radius $R$ about its
first site, with the spin sign of its unique short
displacement. After division by the corresponding row
upper bound in (2) and multiplication by its step weight,
each entry has degree $\le C L$ and sum of absolute
quaternion monomial coefficients $\le e^{C L}$.
The same assertions hold for $q_x/(X^2 b^2)$ with
displacement zero. It satisfies

$$
 q_x/(X^2 b^2)\le\beta^{-100}
 \quad\text{if every fundamental half-trace deficit }
      E_f=1-\operatorname{tr}_{\mathbf2}U_f/2
      \text{ in the cube is at most }X^{-22}.                       \tag{3}
$$

Only the auxiliary inverse is asserted in (2).

## 2. Summing the suprema of the free coefficients

Use infinite-lattice free rows $G_s(z)$ of
$(H_{\rm f}+\mathrm i s)^{-1}$, $s\ge0$, before multiplying
by $J^{-1}$. Uniformly in (1) we claim

$$
   \sum_{z\in\mathbb Z^4\ {\rm displacements}}
     e^{w(z)+c|z|_1/X}
         \sup_{s\ge0}(1+s)\|G_s(z)\|_{\rm op}\le C X^2 b            \tag{4}
$$

for some fixed $c>0$. Here $|z|_1$ sums all four absolute
coordinates. A pointwise bound followed by the volume of
the summation region would lose two powers.

In the Fourier variable $p$ shift time by any imaginary
part of modulus at most $|\log d|-1/(2X)$, the three other
components by at most $2\zeta/X$. With
$u=\sum_{i\ {\rm spatial\ axes}}(1-\cos p_i)$ the inverse
symbol is $(H_{\rm f}(p)-\mathrm i s)/(\mathcal D(p)+s^2)$,
where

$$
 \mathcal D(p)=(d+u)^2+1+
       \sum_{i\ {\rm spatial\ axes}}\sin^2 p_i-2(d+u)\cos p_0.
$$

This is the free Clifford multiplication of the polynomial
inverse proof §2. Write $k$ for real parts in the principal
cube. When the spatial shifts vanish, at imaginary time
height $v$ the real part is exactly

$$
 \begin{aligned}
 &(d+2-d^{-1})u+
       2\sum_{i<j\ {\rm spatial\ pairs}}
                   (1-\cos k_i)(1-\cos k_j)\\
 &\quad+2(d+u)\big[\cosh(\log d)-\cosh v+
                               (1-\cos k_0)\cosh v\big].
 \end{aligned}
$$

The cosh difference is at least $1/(8X^2)$ by integrating
$\sinh y\ge y$ over the discarded interval. All other
quadratic contributions dominate $c|k|^2$ in total, by the
positive lower bound on $d+2-d^{-1}$ and
$1-\cos y\ge2y^2/\pi^2$ on this cube. In the spatial
shifts the real first variation comes only from
$\operatorname{Im}\cos p_0$ and costs at most
$C\zeta |k_0|/X$. The real remainder is at most
$C\zeta^2/X^2$ by bounded second derivatives.
Absorption gives, for sufficiently small $\zeta$,

$$
          \operatorname{Re}\mathcal D(p)\ge c(|k|^2+X^{-2}).         \tag{5}
$$

This holds throughout the contour change. The numerator
is bounded by $C(1+s)$.

For each of the sixteen choices of shift signs take the
maximal heights. On that shifted torus let $F_s$ be the
inverse symbol times $1+s$. With normalized torus measure,
Parseval and the elementary radial bounds give

$$
 \|F_0\|_2\le C\sqrt b,\qquad
 \|\partial_s F_s\|_2\le C\left(\sqrt b+
                  \frac{s}{X^{-2}+s^2}\right),\qquad 0\le s\le1 .
$$

Indeed for $A=X^{-2}+s^2$ the squared integral of
$(|k|^2+A)^{-1}$ costs $C(1+|\log A|)$ and that of
$(|k|^2+A)^{-2}$ costs $C/A^2$ by integration in four
dimensions. The latter term differentiates the denominator
and carries $2s$. For $s\ge1$ the derivative is bounded by
$C/s^2$, by expanding the rational function at infinity
whose constant term is $-\mathrm i1$, and using (5) on
the remaining compact interval. Thus its integrated
$L^2$ norm is at most $C b$.

For each Fourier coefficient take the initial modulus
plus the integral of its derivative modulus. By the
triangle inequality in $\ell^2$ and Parseval the resulting
sequence has $\ell^2$ norm at most $C b$. This bounds the
supremum in $s$ **inside** the sequence norm. Shifting in
the decaying direction in each orthant adds
$w(z)+2c|z|_1/X$ to the coefficient weight, for small $c$.
Cauchy–Schwarz with the remaining $e^{-c|z|_1/X}$,
whose squared sum is at most $C X^4$, proves (4).
Fixed-dimensional spin matrix norms change only constants.

## 3. A slowly varying local polynomial

Set
$M=\lceil X b^2\rceil$, $W_0=X^3 b^6$,
$T=X^2 b^2$, $r=X^{-6} b^{-8}$ and
$\tau=X^{-18} b^{-34}$. Anchor each positive face $f$
at its base vertex. Let $A_x$ be the weighted average of
$E_f/2$ over the six face types and bases at maximum
distance at most $W_0 b^2$ from $x$, with weights
$\exp(-\operatorname{dist}_\infty(x,f)/W_0)$ using the
base vertex. Its denominator is translation independent,
between fixed positive multiples of $W_0^4$. All cubes
fit in the torus for large $N$.

If some deficit in the radius $M+2$ cube exceeds $r$,
then $A_x\ge c r/W_0^4\ge\tau$ eventually.
If $|x-y|_1\le M+2$, comparison term by term gives

$$
 A_y\le e^{(M+2)/W_0} A_x+C b^8 e^{-b^2/2},                          \tag{6}
$$

and conversely. Indeed a base lost by the truncation is
within $M+2$ of its boundary, there are at most
$C W_0^4 b^8$ such bases, and the old or new weight there
is at most $e^{-b^2/2}$.

For $n=\lceil X^9 b^{19}\rceil$ use the Chebyshev
polynomial $T_n(\cos v)=\cos(nv)$ and let

$$
 G(y)=1-
  \left[\frac{T_n((1+\tau-2y)/(1-\tau))}
              {T_n((1+\tau)/(1-\tau))}\right]^2,\qquad
                        q_x=T G(A_x)^{4096}.
$$

On $[0,1]$, $0\le G\le1$ and $G(0)=0$. On $[\tau,1]$
we have $1-G\le4\exp(-4n\sqrt\tau)\le4e^{-4b^2}$ by
$\operatorname{arcosh}((1+\tau)/(1-\tau))=2\operatorname{artanh}\sqrt\tau$.
On $[0,\tau]$ the function $G$ is increasing and concave:
$T_n$ has nonnegative derivatives on $[1,\infty)$
by its positive leading coefficient and its real roots
strictly below one. Thus $G(y)/y$ is decreasing there.
Also $|G'|\le C n^2$ on $[0,1]$ by the polynomial
Markov inequality at degree $2n$. For example, the
endpoint derivative bound on $[-1,1]$ follows by
interpolation at the extrema of $T_{2n}$: the cardinal
derivatives at one alternate starting positive, so the
sum of their absolute values is $T_{2n}'(1)=(2n)^2$.
Apply the rescaled endpoint bound to the longer of the
two subintervals at each point. On a good cube of (3)
this gives $G(A_x)\le C X^{-4} b^{38}\le X^{-3}$
eventually, proving (3) by the power $4096$.

For $|x-y|_1\le M+2$ we have

$$
        |q_y-q_x|\le C X^{-2}b^{-4}(1+q_x).                         \tag{7}
$$

To see this, extend $G$ constantly above $\tau$ by its
value $G(\tau)$ there, at cost at most $4 e^{-4b^2}$.
Extend this constant also beyond one. It is increasing and concave, so multiplication
of the argument by $e^{(M+2)/W_0}$ increases it by at
most that factor. Its Lipschitz bound handles the additive
error in (6) at cost $C n^2 b^8 e^{-b^2/2}$. Apply both
directions of (6), raise to the fixed power and restore
$T$. All exponential errors here decay faster than any
inverse power of $X$. Since $(M+2)/W_0\le C X^{-2}b^{-4}$,
this gives (7). At every rough center above, $q_x\ge T/2$.

## 4. The transported trial row

For $0\le t\le\beta^2$ take the row at $x$ with
displacements $|z|_1\le M$ given by

$$
               G_{t+q_x}(z) U(x,z)J^{-1},
$$

where $U(x,z)$ transports in coordinate order with the
adjoint matrices and the lifted seam. Initially use
the exact free coefficients. In the product with $B(t)$
the charge factors cancel. Compare with constant shift
$t+q_x$ and the common ordered transport to the final
point. By (4) the truncation error in the weighted row
sum is at most $C X^2 b e^{-c(M-1)/X}$. Indeed the
constant shift in the onsite term costs at most
$C(1+t+q_x)$, already available in (4). The variation
of the onsite term costs at most
$C X^{-2} b^{-4} X^2 b$ by (7).

If all local face deficits through radius $M+2$ are at
most $r$, commuting the appended hop past the ordered
path costs at most $C(M+1)\sqrt r$ by the face chord
bound in the polynomial inverse proof §3. On the other
rows use the bound two and $q_x\ge T/2$. Thus the total
hop error is bounded by

$$
       C X^2 b[(M+1)\sqrt r+T^{-1}]\le C/b.
$$

All estimates use the common summable envelope (4) at
each displacement. They allow different fields for
different entries of the row. The step weight changes
by a bounded factor for an extra unit hop. Thus the
residual norm tends to zero.

## 5. Degree and coefficient cost of the actual steps

We still need polynomials in the gauge links.
For each retained $z$ approximate $e^{w(z)}G_{t+q}(z)$
as a function of $q\in[0,T]$. It extends analytically to
$|\operatorname{Im}q|\le c_0/X$ with a uniform bound
$C X^2$ there, for small $c_0$. Indeed (5) loses at
most $c_0^2/X^2$ in the real denominator, and the
additional nonnegative $(t+\operatorname{Re}q)^2$ absorbs
linear growth of the numerator. Use the same contour
shift to supply $e^{w(z)}$.

Map $q=T(2+w+w^{-1})/4$. For $|\log|w||\le c_1/(XT)$
the image lies in the strip. By the Laurent coefficient
formula, cutting the symmetric series at
$\lceil X^3 b^4\rceil$ costs at most
$C X^2(XT)e^{-c_2 b^2}$ in the weighted entry, since
$XT=X^3 b^2$. The symmetric truncation is a polynomial
in $2q/T-1$, by the Chebyshev recurrence, continuous in
$t$. This error times the polynomial number of entries
and the norm $C(1+T+\beta^2)$ of the final stencil
still tends to zero. Undo the weight, transport and
use these polynomial rows for $Q$. This proves the
first line of (2). For $t>\beta^2$ use
$Q=(\mathrm i t)^{-1}J^{-1}$ with residual
$-(H+\mathrm i q)/(\mathrm i t)$. Its two estimates
follow directly. The strictly contracting residual gives
the inverse on the finite torus. The real site shift commutes
with $J$, so the shifted matrix is skew.

Each $A_x$ has bounded coefficient sum and bounded degree
by the face formula and normalized weights. The recurrence
of $T_n$ therefore gives $q_x$ degree $O(X^9 b^{19})$ and
absolute coefficient sum $\le\exp(C X^9 b^{19})$. The
denominator in $G$ exceeds one. The final univariate
composition multiplies these costs in degree and **log**
coefficient sum by at most $C X^3 b^4$. In detail, the
inner affine polynomial $2q_x/T-1$ has coefficient sum
at most $\exp(C X^9 b^{19})$ and each recurrence step
multiplies the running maximum by at most twice that
sum plus one. The Laurent coefficients cost at most
$C X^2$ each. The path of length $M$ has coefficient
sum $\le e^{CM}$ by matrix multiplication. The stencil
adds boundedly many neighbors, at most the coefficient
cost of another $q_x$ and polynomial factors in $\beta$
for the first line of (2). For the second line the
factor $1/t$ cancels in the specified normalization.
Step weights cost at most $e^{C(M+1)}$. These bounds
fit $C L$ and $\exp(C L)$. Supports, including the
adjacent stencil in the residual, fit in radius $R$.
The short lift is unique and seam factors telescope
along every concatenation, independently of winding.

[Exact checks](check_wilson_power_strip_dec13.py) test
the dispersion margin, polynomial trap, variation,
pressure powers and the step budgets. The use of this
inverse in the signed integral still requires removal
of the whole shift.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
