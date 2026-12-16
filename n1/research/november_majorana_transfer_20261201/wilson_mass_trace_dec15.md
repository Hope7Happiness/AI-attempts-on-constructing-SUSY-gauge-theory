# Localizing the Wilson mass trace to a common quadratic center

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**922fc36c9d7f77184b94d47245dd294c1da19fea**.

## 1. The fluctuation needed for the two masses

Use the Wilson setting in [opposite masses §§1–2](wilson_opposite_masses_dec13.md)
**9d4d97b85562a49846040a8cabb13fce82035a99**.
Thus $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$ in a
compact positive interval, $N$ any sufficiently large
integer. Keep the negative exponent, charge divisor,
periodic gauge and spatial spin and antiperiodic time.
With $D_m=D_W(m)$, $A=\mathrm{chir}\,D_m$ Hermitian,
and subscript $\mathrm f$ denoting the free thermal field,
use

$$
 F_m(s)=\tfrac14\operatorname{Tr}\log(A^2+s^2),\qquad
 G_s=(A-\mathrm i s)^{-1},\qquad q=\beta^{-2/5},\qquad
 J=\lfloor\beta^{1/500}\rfloor .
$$

The value of $q$ here is that of [smoothed transport (1)–(7)](wilson_smoothed_transport_dec13.md)
**56b8bcd110ac5a454d97577885003321cd1de5c7**.
For any $B>0$ and deterministic
$\beta^{-3/8}\le u\le1/2592$, there is a real number
$a=a(\beta,u)$ of bounded magnitude independent of $N$
such that except on a set of pure gauge probability at
most $e^{-B V q^2}$,

$$
 \boxed{\displaystyle
 \left|\frac{F_{-u}(\beta^{-1})-F_{+u}(\beta^{-1})
               -F_{-u,\mathrm f}(0)+F_{+u,\mathrm f}(0)}V
             -\frac{2u a}{\beta}\right|
                    \le C_B u\,\beta^{-1-1/2000}.}                    \tag{1}
$$

This is a statement about the difference of **two**
log determinants on the same history. The center is
given by [local concentration (2)](wilson_local_center_dec15.md)
**51e17f52aaef7d0486a1ebd387c1d9c6d1f30085** at
**5891c1ac611f49f0e2107f53f67dbdea5214dbe5**
for the local rule below. We need a common center to
cancel it in the ratio to the signed partition. We do
not set the leading difference from free to zero.

## 2. Both imaginary parts of the inverse

Work on [the rectangle event (1)](wilson_wide_rectangles_dec13.md)
**2dfba55654652d65de6c681298b380dbd0a97a09**,
with parameter $2B$ and large fixed permitted width constant.
For $r=1+\operatorname{dist}(x,y)$ in periodic graph
distance use the color contractions $Q_y(x)$, width
$w(r)=\min(\sqrt r,(\beta/r)^{1/3})$, cutoff $\chi_y$
and $T=\beta^{4/5}$ of smoothed transport §§2–3.
For $0<|s|\le1$ set

$$
 K_s(x,y)= Q_y(x)\chi_y(x)G_{\mathrm f,s}(x,y),\qquad
 L_s=(A-\mathrm i s)K_s-1.
$$

We use the same sign convention as [two-sided trace (3)](../joint65_20261211/joint_two_sided_trace_dec12.md)
**be27dd1d34698ed9d6bf8ee6f4358e87922b3ace**. Namely

$$
 G_s=K_s-K_{-s}^*L_s+L_{-s}^* G_s L_s .                              \tag{2}
$$

Indeed $K_s=G_s(1+L_s)$ and $K_{-s}^*=(1+L_{-s}^*)G_s$.
Here the star denotes the Hermitian adjoint. All claims
in this section are simultaneous for $|m|\le1/2592$.
The projected estimates (7) of smoothed transport apply
to both signs. To see this, in every column the new
scalar shift commutes through the cutoff and the color
frame. It cancels against the free operator. The only
free input in the proof of (7) is the bound $C r^{-3}$,
which is uniform by [projected residual (4)](../joint65_20261211/joint_projected_residual_dec12.md)
**de8fad41c9713a4df50a3ffc14457a67f5e0e9d4**.
Consequently, for any orthogonal projection $P$ of rank
at most $V v^4$ with $q\le v\le4$,

$$
 \|P L_s\|_{\rm HS}\le C_B \sqrt{V/\beta}\, v^{3/4},\qquad
 \|L_s\|_{\rm HS}\le C_B\sqrt{V/\beta}.
$$

Use the Hilbert–Schmidt norm on all complex slots.
For the diagonal trace against either $1$ or spin
chirality with color identity, $K_s$ has the free
diagonal. Restrict both columns in $K_{-s}^* L_s$
to $r\le J$. The error per volume in this traced
term is at most $C_B \beta^{-1} J^{-1/2}$.

Indeed on a dyadic shell $R\le r<2R$ use (4) of
smoothed transport with the **actual** $w=w(R)$.
The free factors give $C R^{-6}$ and the number
of allowed displacements is at most $C R^4$.
Thus the absolute color-traced cost per volume is

$$
            C_B\big(w/(R\beta)+w^2\beta^{-9/5}\big)
$$

apart from the cutoff commutator, whose total is
$O(T^{-2})$ by the column estimate in §3 there.
All these estimates apply also to a subset of the shell.
The first term sums from $R>J/2$ at cost
$C_B\beta^{-1}J^{-1/2}$. For the second, use
$w^2\le\beta^{2/5}$ on both sides of $R=\beta^{2/5}$.
The cost is at most $C_B \beta^{-7/5}(1+\log\beta)$.
Including the shorter shells gives a full trace bound
$C_B V/\beta$.

Write $L_s^{(J)}$ for $L_s$ with each column restricted
to $r\le J$. From (3) and (5) of smoothed transport
at threshold one,

$$
 \frac1V\|L_s-L_s^{(J)}\|_{\rm HS}^2
 \le C_B\left[T^{-4}+
       \sum_{\substack{J/2<R\le4T\\{\rm dyadic\ shells}}}
        \left(\frac{w+R/w}{R^2\beta}+\beta^{-9/5}\right)\right]
 \le C'_B\beta^{-1}J^{-3/2}.                                         \tag{3}
$$

The first summand inside the sum is $2R^{-3/2}/\beta$
through $1/q$ and at most $C/(\beta R)$ above $1/q$
since $1\le w\le R$ for large $\beta$.

## 3. Regularization of only the middle factor

For $0<s\le q$ the absolute trace of the last term
of (2) against either test, divided by $V$, is bounded by

$$
                          C_B(\beta^{-1}+q^4/s).
$$

Indeed the number of complex eigenvectors of $A$
through modulus $v\ge q$ is at most $C_B Vv^4$
by smoothed transport (1). Apply the two projected
bounds and Cauchy–Schwarz, enlarging $v$ by a fixed
factor or using the full bound when appropriate.
On the band through $q$ this costs
$C_B q^{3/2}/(\beta s)=C_B q^4/s$. Each successive
dyadic band $v<|\lambda|\le 2v$ costs $C_B v^{1/2}/\beta$,
which sums to $C'_B/\beta$ because $\|A\|\le9$.
Hence

$$
 \frac1V|\partial_m(F_m(q)-F_{m,\mathrm f}(q))|
                       \le C_B/\beta,\qquad
 \frac1V|\partial_s(F_m(s)-F_{m,\mathrm f}(s))|
                       \le C_B(\beta^{-1}+q^4/s).                    \tag{4}
$$

The two derivatives use one half the real trace of
$G_s\mathrm{chir}$ and one half the imaginary trace
of $G_s$, respectively, with free subtraction.

At $s=q$ replace the middle $G_q$ in (2) by $G_h$
with $h=J^{-1/2}$. The error in the last traced term
per volume is at most $C_B \sqrt h/\beta$.
Through modulus $q$ use $2/q$ in the previous bound.
Up to modulus $h$ sum the same dyadic bounds with
factor two. Above $h$ the resolvent difference is
bounded on the band by $h/v^2$, giving
$C_B h v^{-1/2}/\beta$ per band. One band meeting
$h$ can be included in the lower range. The new
middle factor has operator norm at most $1/h$.
Now restrict both residual columns to $r\le J$.
By (3) and Hilbert–Schmidt Cauchy–Schwarz the error
per volume is bounded by $C_B J^{-3/4}/(h\beta)$.
Both errors fit $C_B J^{-1/4}/\beta$.
Using (3) with the original middle norm $1/q$ would
not suffice.

## 4. The local rule

For a site $y$, let $K_{-q}^{(J)}(\cdot,y)$ be the
restricted column of $K_{-q}$, and use the corresponding
restricted $L_{\pm q}^{(J)}(\cdot,y)$ of (3). A column
here has the twelve input coordinates at that site.
Make two replacements.

* In forming **all** these columns use the free inverse
  of $A_{\mathrm f}\mp\mathrm i q$ on the open graph
  ball of radius $\lceil\beta^2\rceil$ about $y$, with
  its stencil restricted to the ball. Compute the
  residual before restricting its output to $r\le J$.
* For the middle factor use $G_h$ from the **interacting**
  stencil restricted to the graph ball of radius $3J$
  about $y$. Untwist the seam in these contractible
  balls. The removed spin phases are scalar, equal on
  both outputs in each column pairing, and cancel.

These replacements add a cost smaller than any fixed
inverse power of $\beta$ per site. For clarity, for
either real Hermitian stencil in a ball or on the
torus, conjugation by the exponential of $c s$ times
a distance function changes the operator norm by
at most $C c s$ when $0<s\le1$. Use the bounded hops
and the unit Lipschitz property. With $C c<1/2$ the
Neumann series gives inverse norm $2/s$ in the
conjugated frame. Thus the inverse between sets at
distance $l$ has norm at most $2 e^{-c s l}/s$.
Decouple the ball from its complement by deleting
the crossing links from the matrix, keeping the
diagonal fixed. The resolvent identity uses only
these boundary hops in the difference. For the free
columns it gives $C q^{-2} e^{-c q\beta^2/2}$ on the
required sites. For the middle compression it gives
$C h^{-2}e^{-c h J}$. The column norms and all extra
factors cost only powers of $\beta$. Since $hJ=\sqrt J$
the latter bound also beats every such power.

Use these replacements in the following expression
for $F_y$, keeping only the indicated local factors
inside the mass integral. All column products are
at the same base $y$ and $\operatorname{tr}$ traces
its twelve coordinates,

$$
 F_y=\frac1{2u}\int_{-u}^{u}\frac12\operatorname{Re}
  \operatorname{tr}\!\left[
   \mathrm{chir}\left(
    (K_{-q}^{(J)})^* L_q^{(J)}
             -(L_{-q}^{(J)})^*G_h L_q^{(J)}
       \right)\right]\,dm .                                         \tag{5}
$$

The sign comes from integrating **from positive to negative**
mass in (1). The free open inverse uses no links, so
(5) is a translate of one volume-independent rule
on a cube of radius $C_0 J$. Indeed the paths for the
smoothed columns at $r\le J+1$ stay within this cube.
Gauge covariance follows from the two endpoints in
each transport and the local stencil. Its trace is
gauge invariant. At identity the restricted residuals
vanish exactly since $\chi_y=1$ on all the needed sites.

The free column including one extra step has norm at
most $C$ by the summable square of $C r^{-3}$ and
the free replacement estimate. A derivative of order
$j\le3$ of any path in the column costs at most
$C J^j$ for angle directions of maximum norm one.
There are at most $C J$ factors of bounded derivatives
and each untouched factor is unitary. The averages
are convex. Thus the same derivative bound holds on
both kinds of columns since the stencil has bounded
operator derivatives through order three by finite
range. For the local middle inverse each derivative
adds at most one resolvent and a bounded stencil
derivative, costing at most $C_j h^{-1-j}$ in total.
Leibniz therefore bounds the derivatives in (5) by
$C_j J^{j+1/2}$, including the global bound at $j=0$.
This verifies the local concentration hypotheses.

## 5. Returning to the real axis

The preceding estimates compare the horizontal
difference at height $q$ after free subtraction to
$2u\sum_{y\ {\rm sites}} F_y$ with error at most
$C_B V u\beta^{-1}J^{-1/4}$. Integrate (4) in the
height at each endpoint down to $\beta^{-1}$.
The total additional cost per volume is at most

$$
 C_B(q/\beta+q^4\log\beta).
$$

The free height from $\beta^{-1}$ to zero costs
$C\beta^{-2}$ by the thermal inverse square sum,
as in opposite masses §2. These fit the right side
of (1), since $u\ge\beta^{-3/8}$.
Applying local concentration (1) to the single rule
(5) finishes (1) by a union bound, since
$J^{-77/4}/q^2\to\infty$ and
$J^{-1/4}\le 2\beta^{-1/2000}$ eventually.
The joint event is nonempty. On it (4) already
bounds the mass difference at height $q$ after
free subtraction by $C_B Vu/\beta$, so $|a|\le C_B$.
The center itself is independent of $B$.
The projected estimates use no invertibility at a
negative real mass.

[Exact checks](check_wilson_mass_trace_dec15.py)
test the two-sided identity, spectral-height replacement,
stencil restriction and summation powers.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
