# Simultaneous complex bulk and local Wilson sources with the full free local response

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D01 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**09a22d2ea31b56907b659506461cf7ced2b321fd**.

We prove and extend the [proposal of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7683225250)
with the [joint algebra check](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7683263856).
The local mass can have any fixed absolute sum in
the comparison theorem. The error after retaining
its **whole** free response is linear in that sum
at rate $(\log\beta)^2/\beta$.

## 1. Complex spin matrices

Take the setting of
[singlet errors §1](wilson_singlet_errors_dec13.md)
**91ef1e3b2dc17799ac2658ad32a3e46a5e605429**.
Thus $V=N^4$, $\beta=4/g^2$ with $\beta/\log N$
in a fixed compact positive interval,
$-cg^2<m\le 1/2592$, $0<c<c'<2G_0+4I_W$ fixed.
Keep periodic gauge and spatial spin, antiperiodic
time spin. For $D=D_W(m)$, charge $C$, odd tags
on the left and $d\mu_\beta=e^{-S_W/g^2}dU$ with
product Haar probability, use

$$
 \begin{aligned}
 Z_B(\eta;U)&=\int\frac{d\lambda}{\operatorname{Pf}(C)}
       \exp[-\lambda^T C(D+B)\lambda/2+\eta^T\lambda],\\
 P_m(B;U)&=Z_B(0;U),\qquad Z_m(B)=\int P_m(B;U)\,d\mu_\beta .
 \end{aligned}
$$

Write $P_m=P_m(0;U)$ and $Z_m=Z_m(0)$.
Take deterministic $B=B_0+B_1$, each site
diagonal with arbitrary complex spin blocks times
the color identity, and each $CB_i$ skew.
Write $D_{\rm f}$ for the thermal matrix at identity
links and set

$$
 \begin{aligned}
 q&=(\log\beta)/\sqrt\beta,\quad t=\|B_0\|_{\rm op},\qquad
 L=\sum_{x\ {\rm sites}}\|B_1(x)\|_{\rm op},\\
 \ell(B)&=\tfrac12\operatorname{Tr}(D_{\rm f}^{-1} B),\qquad
 p_{\rm f}(B_1)=P_m(B_1;1)/P_m(0;1).
 \end{aligned}
$$

The flat divisor is positive by the thermal
Fock representation. Uniformly for $V q^2 t+L\le R$
at any fixed $R<\infty$ and large $N$,

$$
 \boxed{\displaystyle
 \frac1{Z_m}\int\left|
  e^{-\ell(B_0)}P_m(B;U)-P_m p_{\rm f}(B_1)\right|\,d\mu_\beta
                        \le C_R(V q^2 t+L q^2).}                     \tag{1}
$$

In particular

$$
 \boxed{\displaystyle
 \left|e^{-\ell(B)} Z_m(B)/Z_m-1\right|
              \le C_R(V q^2 t+L q^2+L^2).}                          \tag{2}
$$

We will also keep arbitrary placements of the
scaled plaquette spectators $S$ of
[scaled spectators §1](wilson_scaled_spectators_dec13.md)
**9e9a85cdeffc86036a063e461849d0be59a195cf**, including $S=1$, in the
following estimates for the odd sources. Use its
Hilbert coefficient norm $\|\cdot\|_1$ and any
measurable rectangular $T$ with
$TT^\dagger\le W^2$ for a deterministic real
diagonal $W$ satisfying
$\sum_{i\ {\rm coordinates}} w_i^2\le M$ fixed.
Then, in original units,

$$
 \boxed{\begin{aligned}
 \frac1{Z_m}\int |S|\,
   \|e^{-\ell(B_0)}Z_B(T\eta;U)-Z_{B_1}(T\eta;U)\|_1\,d\mu_\beta
       &\le C_{R,M,S}\, V q^2 t,\\
 \frac1{Z_m}\int |S|\,
   \|e^{-\ell(B_0)}Z_B(T\eta;U)\|_1\,d\mu_\beta
       &\le C_{R,M,S}.
 \end{aligned}}                                                      \tag{3}
$$

For small fixed $Vq^2t+L$, (2) gives a margin
$1/2$ in its centered units. More generally
wherever $|p_{\rm f}(B_1)|\ge a>0$ and the right
side of (1) is at most $a/2$, the margin in the
units centered by $\ell(B_0)$ is $a/2$.
Dividing (3) by the corresponding bound gives
the normalized exterior estimate with $|Z_m(B)|$,
since $|\ell(B_1)|\le C L$. No pointwise no-zero
condition is imposed on the perturbed Pfaffian.

## 2. The local polynomial and its coefficients

At $t=0$ expand the entire insertion
$\exp(-\lambda^T C B_1\lambda/2)$ in the
unmodified Berezin integral. At each order $k$
the sum over ordered site choices, with the
norm of each block removed into the coefficient,
costs at most $L^k/k!$. At a zero block use zero.
The factors left are precisely the bounded site
bilinears in singlet errors (1). The free series
with the same signs is $p_{\rm f}(B_1)$. The
constant terms cancel. Therefore

$$
 \frac1{Z_m}\int |P_m(B_1;U)-P_m p_{\rm f}(B_1)|\,d\mu_\beta
 \le q^2\sum_{\substack{k\ge1\\{\rm insertion\ orders}}}
        \frac{C^{k+1}(1+k)^{k/2+C}L^k}{k!}
 \le C_R q^2 L .                                                     \tag{4}
$$

The last series converges by $k!\ge(k/e)^k$.
The same expansion with the Pfaffian bound (7)
there on flat coefficients gives
$|p_{\rm f}(B_1)-1-\ell(B_1)|\le C_R L^2$.
The sign of the linear term follows directly by
differentiating the square of the Pfaffian, the
determinant with its fixed charge factor. The
free diagonal blocks are bounded, giving the
claimed bound on $\ell(B_1)$.

For clarity we record the majorant used below.
Fix any ordered list of $2h$ coordinate rows,
and consider all additional insertions of $k$
site bilinears with their spin-block norms removed.
Suppose the cost of each resulting monomial
before the site sums is at most

$$
             A\,C^{h+k+1}(1+h+k)^{(h+k)/2+C} .                       \tag{5}
$$

This can be pointwise with a common field factor
$A$, or a bound on the integral of the supremum
over **all** those coordinate choices. The number
of spin and color terms is absorbed in $C^{k+1}$.
At external degree $2h$ use first $W$ itself.
The sum of squared exterior weights over increasing
$2h$-tuples is at most $M^{2h}/(2h)!$ by expanding
the full power. Hence we may multiply (5) by

$$
                 \frac{M^h}{\sqrt{(2h)!}}\,\frac{L^k}{k!}
$$

and sum over $h,k\ge0$, obtaining $C_{R,M}A$.
Indeed $\sqrt{(2h)!}\ge h!$, and grouping at
$h+k=j$ gives $(M+L)^j/j!$. In the integrated
case take the coordinate supremum **before**
integration. No first-moment estimate for individual
rows is exchanged with a square sum. The result
for $T$ follows by exterior contraction since
$T=W U'$ with $U'$ contractive, using zero on
vanishing rows of $W$. This is the rectangular
argument of scaled spectators §1.

## 3. The bulk factor on the common event

Use $G\cap\mathcal A$ of scaled spectators §3.
On $G$ we have $P_m>0$, and
[residual inverse (1)–(2), §3](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
gives $\|D^{-1}\|\le C\beta$,
$\|D^{-1}\|_{\rm HS}^2\le C V(1+\log\beta)$.
The same source gives bounded entries and
single-site row and column lengths at most
$C\sqrt\beta$ for the inverse of $D+sB_0$,
$0\le s\le1$, because $t\le R/(Vq^2)$.
Above the upper endpoint of the residual proof
use accretivity instead. The complex $B_0$
requires no reality assumption for these bounds.

By [inverse moments §3](wilson_inverse_moments_dec13.md)
**fda4b2906c2c1e2b73718868e30acaf7fb063b7d**
on the intersection,

$$
      |\operatorname{Tr}(D^{-1}-D_{\rm f}^{-1})B_0|
                               \le C V q^2 t .
$$

Indeed the transported diagonal is the free one,
spin chirality is included in the test, and
the low count uses the actual residual gap as
in singlet errors §2. Write $X=D^{-1}B_0$ so
$\|X\|\le1/2$ eventually. The analytic Pfaffian
log continued from zero along $sB_0$ has first
term $\operatorname{Tr} X/2$. For $j\ge2$,
$|\operatorname{Tr}X^j|\le\|X\|_{\rm HS}^2\|X\|^{j-2}$
by Schatten Hölder. Thus

$$
 \begin{aligned}
 \left|\log\frac{P_m(B_0;U)}{P_m}-\ell(B_0)\right|
   &\le C(V q^2 t+V(1+\log\beta)t^2)\le C_R Vq^2 t,\\
 \left|e^{-\ell(B_0)}P_m(B_0;U)/P_m-1\right|
   &\le C_R V q^2 t .
 \end{aligned}                                                       \tag{6}
$$

The logarithm used here is only on this event
and only for $B_0$. The resolvent identity and
the two one-sided length bounds give, entrywise,

$$
            |[(D+B_0)^{-1}-D^{-1}]_{ij}|
                         \le C\beta t\le C Vq^2 t .                 \tag{7}
$$

Expand $B_1$ as in §2 both before and after
adding $B_0$. The ordered Wick rule extends
to the latter by polynomial continuation after
clearing the nonzero Pfaffian divisor, with
covariance $(D+B_0)^{-1}C^{-1}$.
For each monomial the two normalized Wick
values satisfy (5) with $A=1$ by Hadamard.
Their difference satisfies (5) with
$A=Vq^2 t$ by (7) and first derivatives on
the skew segment as in singlet errors §4.
Using (6), the centered undivided difference
therefore satisfies (5) with $A=C_R P_m Vq^2 t$.
The individual centered polynomial uses
$A=C_R P_m$. The integral after applying §2
has the required bound since
$\int |S||P_m|\,d\mu_\beta/Z_m\le C_S$ by
scaled spectators (2).

## 4. No division on exceptional fields

On $G^c$ the integral divided by $Z_m$ of the
supremum over coordinate lists of length $2j$
of each original undivided coefficient is at most

$$
                       C^{j+1} V e^{-\kappa/g^4}
$$

by [local row restoration (1)](wilson_residual_local_rows_dec13.md)
**ed33a822c6568f28a0dab68df37631abf69d9868**
at the original mass, without any $B$.
This includes the empty list. On $G\setminus\mathcal A$
the same estimate holds, by (5) with the factorial
growth removed as follows. The inverse factors
as $H^{-1/2} J H^{-1/2}$ with $\|J\|\le C$,
$H=\operatorname{Re}D_W(0)+g^2 1$, by residual
inverse (1). Each coordinate row of $H^{-1/2}$
has bounded Euclidean length by its §3, as does
each column, also with a charge factor. Thus
the determinant of a compression to $2j$ rows
is bounded by $C^{2j}$ by exterior volume on
both sides and the middle operator bound.
The Pfaffian costs $C^j$. Above the residual
endpoint the bounded inverse itself suffices.
Use the $C e^{-c_1 Vq^2}$ measure bound of
scaled spectators §4. Repeated or overfull
coordinates give zero. We may insert $|S|$
with a fixed additional polynomial in $\beta$
by its deterministic face bound.

Now expand **both** exponentials with $B_0$
and $B_1$ on these fields. The site norm sum
for $B_0$ is at most $Vt$. At external degree
$2h$ and respective insertion orders $j,k$,
the extra cost after restoring the coordinate
supremum and external coefficient norm is at most

$$
 \frac{(C M)^h}{\sqrt{(2h)!}}
 \frac{(C Vt)^j}{j!}\frac{(C L)^k}{k!}.
$$

For the difference in (3) sum first over $j\ge1$,
and add the $j=0$ term multiplied by
$|e^{-\ell(B_0)}-1|\le C Vt e^{C Vt}$.
The centering itself costs at most $e^{C Vt}$.
The total normalized error is at most

$$
      C_{R,M,S}\beta^{C_S} V e^{-\kappa/g^4}
                                      Vt\, e^{C Vt}
                       \le C_{R,M,S}' V q^2 t .                     \tag{8}
$$

Indeed $Vt\le R/q^2$, $\log V=O(\beta)$ and
$g^4=16/\beta^2$. For the individual polynomial
include $j=0$ without the difference factor,
using one instead of $Vt$ on the left bound
in (8). This is uniformly bounded. All expansions
before estimation are finite original Berezin
polynomials. In particular the proof also retains
terms supported on singular configurations.

This proves (3). Its constant term with $S=1$
and (4) prove (1). The free linear estimate of
§2 and $|\ell(B_1)|\le C L$ now prove (2).
All constants are uniform for bounded $R,M$.
For fixed complex directions $(B_{0,i},B_{1,i})$
and radii $r_i$ with

$$
 \sum_{i\ {\rm directions}} r_i
 \left(Vq^2\|B_{0,i}\|_{\rm op}
                +\sum_{x\ {\rm sites}}\|B_{1,i}(x)\|_{\rm op}\right)
$$

sufficiently small, Cauchy's formula for the
normalized source on the polydisk bounds the
integrated norm of its derivative at zero by
$C_{M,S}\prod_i j_i!r_i^{-j_i}$ for orders $j_i$.
Here $T,S$ are kept fixed in the complex parameters.
Apply the triangle inequality before the gauge
integral and use (2)–(3) on the integration
circles. This includes repeated directions and
differentiation of the original partition divisor.
The mass range remains the strict residual band.

[Exact checks](check_wilson_complex_sources_dec13.py)
include the signed double expansion at singular
vacua, the free linear term, the external weights
and the factor vanishing with the bulk direction.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
