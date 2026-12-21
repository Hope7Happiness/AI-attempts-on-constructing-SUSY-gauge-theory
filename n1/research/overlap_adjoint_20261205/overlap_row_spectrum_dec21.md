# Spectral concentration of the actual transported overlap rows

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **cafb63c257cbaeed40dd4ef8a0c57cba8c44b615**.

Keep [the bounded array estimate (1)](overlap_row_resolvent_dec21.md)
at **64216dc1b0ec688a483c9444d545afa0e91c4a7a** with all its
laws and notation. In particular $N=32b$, $b=3^i$, $V=N^4$,
$\ell=1+\log\beta$, $\alpha=\sqrt{\ell/\beta}$,
$s=\ell^{33}\beta^{-3/2}$ and $\epsilon=(s/\beta)^{1/4}$.
The single adjoint Majorana exponent is positive, the gauge links
and spatial spin periodic, the temporal spin antiperiodic.
Keep the original smooth gauge collar and half overlap $D$.

## 1. Every width and origin

At every ternary width $a\le b$ use the $r=12V/a^4$ rows
$Q_{a,x}$ of [the physical hierarchy §§1–3](uv20_exact_blocking.md)
at **61242d2e5dd580fce85cf9ba88379de67981b388** with fine origin $x$.
Write $P_{a,x}=Q_{a,x}^T Q_{a,x}$, $\overline P_a=V^{-1}
\sum_{x\ {\rm origins}}P_{a,x}$. Set
$$
 \rho=\ell^5\epsilon,\qquad
 \tau=\ell^8/\sqrt\beta,\qquad
 \begin{array}{c|c}
 P&\delta\\ \hline
 P_{a,x}&1/a+\tau\\
 \overline P_a&1/a+\rho .
 \end{array}
$$
For every fixed $B>0$ the following simultaneous result holds
off a common exception of probability at most $e^{-BVs}$ under
all sea, homogeneous coefficient and terminal top probabilities
of bounded array §1. For $0<t\le1$ and $\Pi_t=\mathbf1_{\{|D|\le t\}}$,
$$
 \boxed{\displaystyle
 \frac1r\operatorname{Tr}\left[P\frac{|D|^2}{|D|^2+t^2}\right]
    +\frac1r\operatorname{Tr}[P(1-\Pi_t)]
             \le C_B\min(1,\delta/t).}                              \tag{1}
$$
This includes **every** fixed grid on a field sampled with one
fixed terminal top. The second row of the table averages projections
on that same field. For any translation invariant law on the list
the second rate holds in expectation for each prescribed grid
by translating the links and restoring the spin seam.

At $a=b$ the second rate tends to zero already at $t=\beta^{-3/5}$.
The previous rates in [translated spectrum (1)](overlap_translated_spectrum_dec14.md)
and [high row trace (1)](overlap_high_row_trace_dec13.md) were
$\sqrt{\log\beta/\beta}$ and $\beta^{-441/1100}$ in the respective
numerators apart from $1/a$. The proof below estimates the rows in
the original field. Multiplying an unweighted mode count by the
operator norm of $P$ would lose the normalization by $r$.

## 2. Sparse and translated rectangles

Use [perimeter (1)](overlap_path_perimeter_dec20.md)
at **7141e276b4565e432fc255eb049d30129dcb6c3f** in the pure
overlap probability. Let $d\le\beta$ be ternary and take a
fundamental axis rectangle with both sides at most $d$.
For every offset and every $d$-grid let $U_I(y)$ be its
translate by a root $y$ of that grid. We may impose
$$
      \frac{d^4}{V}\sum_{y\ {\rm roots}} |1-U_I(y)|^2
               \le C_B\frac d\beta(1+d^4s)                         \tag{2}
$$
alongside $\mathcal E$ of [translated tails (2)–(4)](overlap_path_law_dec20.md).

Indeed split roots according to the residues of all four
grid indices modulo 27, giving $27^4$ classes.
For each class take cells of side $27d$ centered to contain
the displaced rectangles with their closed $d$-neighborhoods
strictly inside. For large $N$ one has $54d\mid N$.
Perimeter (1) gives the log moment of $c\beta/d$ times the
sum within each class at cost $C$ per rectangle. Use exponential
Markov with additional cost $A V s$ per class, for an arbitrarily
large fixed $A$. The union over offsets, sides, grids and classes
is polynomial in $N$. The transfer of this pure exception to all
the indicated laws follows by the same Cauchy–Schwarz estimate
as translated tails §2, using [corner pressure (1),(3)](overlap_corner_pressure_dec19.md)
and the fixed-rank bound in translated tails §2 for the top. Increase $A$ and
the input exponent for $\mathcal E$ before taking the union.

With the average over **all** fine translations, translated tails
(3) at threshold zero gives instead
$$
        V^{-1}\sum_{y\ {\rm sites}} |1-U_I(y)|^2
                          \le C_B(d/\beta+d^4\epsilon^4).            \tag{3}
$$

## 3. Differences of actual columns

Write $Y_x=(a^2/\sqrt{12})Q_{a,x}^T$, $W_x=F^\dagger Y_x$ with
the site coisometry of bounded array §1. Both have site
Hilbert–Schmidt norm one. Write brackets for evaluation at one
origin in the first case of the table and the origin mean in the
second. In both cases for each axial free shift $S$ and integer
$h\ge1$ we claim
$$
                  \left\langle |(S^h-1)W_x|_2^2\right\rangle
                                           \le C_B h\delta .        \tag{4}
$$
It suffices to take $h\delta<1/4$. Thus $h<a$ and
$h\le 1/(4\epsilon)<R$ in color rows (1). For transport on the
straight joining segment of length $h$, the difference of the two
$F^\dagger$ frames after transport costs in squared second mean at most
$$
             C_B(\ell^2\alpha^2 h+\ell^4 h^2\epsilon^2)
                      \le C'_B h\delta .
$$
Here we used the site norm one on the right of this frame difference
and $h\delta<1/4$. The remaining term uses the physical covariant
shift on $Y_x$.

A fraction $h/a$ of the sites leave the cell. For the others let
$d$ be the side of the smallest common ternary parent of the
two sites. Then $d>h$ and the fraction at this side is at most
$3h/d$ since they cross a boundary of side $d/3$. At a fixed
relative position in the parent, the paths to that parent cancel.
The two remaining paths from the parent root to the later site,
one using the joining segment, are monotone, with identical endpoints.
For a negative direction interchange the sites. The spin signs
agree on the lift. At $d\le\beta$ each path has at most $C\ell$
straight runs, by the descending digits. Sort them into coordinate
order by at most $C\ell^2$ adjacent exchanges. Each exchange costs
at most twice the chord of a translated fundamental rectangle of
sides at most $d$ in adjoint operator norm. All prefix and suffix
matrices have norm one. Cauchy–Schwarz on this sum and (2) or
(3) applied at the fixed relative position bound the **mean
squared** difference at this position by
$$
 C_B\min\left(1,\ell^4 d/\beta+
          \begin{cases}
             \ell^4 d^5 s/\beta &\text{one origin},\\
             \ell^4 d^4 \epsilon^4 &\text{mean over origins}.
          \end{cases}\right) .
$$
Indeed each parent contributes once to the mean over this position,
and the further origin mean makes its root uniform over all sites.
The shared upper paths may depend on the field since their common
isometries cancel in the norm.

Multiply by $3h/d$ and sum over ternary $d$. For $d>\beta$
use only the constant bound, giving $C h/\beta$. The first term
for $d\le\beta$ gives $C_B h\ell^5/\beta$. For $q=4,5$ use
$$
 \sum_{d\ {\rm ternary\ sides}} d^{-1}\min(1,d^q z^q)
                 \le C z\qquad(z>0)
$$
by splitting at $1/z$. The two choices of $z$ are
$(\ell^4s/\beta)^{1/5}=\ell^{37/5}/\sqrt\beta$ and
$\ell\epsilon$, respectively. This proves (4).

## 4. Smoothing in the free frame

Use $L=\lceil 1/t\rceil$. Smooth $W_x$ by the product of the
four means of $S^j$, $0\le j<L$, one mean per positive axis.
Denote the result by $W'_x$. By (4), telescoping the product,
and cancellation of the interior differences,
$$
 \begin{aligned}
 \langle|W_x-W'_x|_2^2\rangle &\le C_B L\delta,\\
 \langle|(1-S)W'_x|_2^2\rangle &\le C_B\delta/L .
 \end{aligned}
$$
The free symbol bound
$|A_{\rm f}(p)|^2\le C\sum_{\mu\ {\rm axes}}|1-e^{\mathrm i p_\mu}|^2$
follows by smoothness, vanishing at zero and the elementary
sine bound on the principal cube. Thus
$$
 \left\langle\left| A_{\rm f}(A_{\rm f}-\mathrm i t)^{-1} W_x
                                      \right|_2^2\right\rangle
               \le C_B(L\delta+\delta/(Lt^2))\le C'_B\delta/t .    \tag{5}
$$
Here the operator on $W_x-W'_x$ is a contraction and on $W'_x$
the inverse after $A_{\rm f}$ costs $1/t$.

Use the trivial trace bound for $t\le\delta$. Otherwise
$t\ge2\epsilon$ eventually. Apply bounded array (1) to $Y_x$
using $A(A-\mathrm i t)^{-1}=1+\mathrm i t(A-\mathrm i t)^{-1}$.
The added squared cost is at most
$C_B(\ell^4\alpha^2/t+\ell^8\epsilon^2/t^2)\le C'_B\delta/t$.
Since $F^\dagger$ is an isometry and $A^2=D^\dagger D$,
the resulting physical square averaged over origins as indicated
is exactly the first trace in (1), including its factor $1/r$.
On $(t,1]$ its scalar multiplier is at least $1/2$. This proves (1).

[Finite checks](check_overlap_row_spectrum_dec21.py) test the actual
digit paths and shared prefixes, thermal signs, both root counts,
the two sparse exponents and the resolvent trace calculation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
