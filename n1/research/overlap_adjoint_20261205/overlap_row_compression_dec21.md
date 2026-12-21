# The full transported mass response on growing overlap cells

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **cafb63c257cbaeed40dd4ef8a0c57cba8c44b615**.

## 1. The physical compression

Retain [the thermal rows and laws](overlap_row_spectrum_dec21.md)
at **7126fa0c20b4779f441753732834e5cd49c475dd**, including the
original smooth collar, periodic gauge and spatial spin, antiperiodic
time spin and the positive single Majorana exponent. Thus
$N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ lies in a fixed compact
positive interval, $\ell=1+\log\beta$, $\alpha=\sqrt{\ell/\beta}$,
$s=\ell^{33}\beta^{-3/2}$, $\epsilon=(s/\beta)^{1/4}$,
$\rho=\ell^5\epsilon$. For ternary $1\le a\le1/\rho$ set $n=N/a$,
$r=12n^4$, $Q=Q_{a,x}$ at fine origin $x$. For the massless half
overlap $D$, $D_m=D+m(1-D)$, use the mass derivative matrix
$$
 T_m=m(1-D)D_m^{-1},\qquad B_m=Q T_m Q^T,\qquad 0<m\le1/2 .
$$
In particular, with $|D|^2=D^\dagger D=(D+D^\dagger)/2$,
$$
 \begin{aligned}
  \operatorname{Re}T_m=T_m^\dagger T_m
    &=\frac{m^2(1-|D|^2)}{m^2+(1-m^2)|D|^2},\\
  \|2T_m-1\|&=1,\qquad\|2B_m-1\|\le1,\\
  a^{-1}Q D_m^{-1}Q^T&=a^{-1}1+\frac{1-m}{am}B_m .                \tag{1}
 \end{aligned}
$$
These follow by multiplying by $D_m^\dagger$ in the first line
and using $D_m^{-1}-1=(1-m)(1-D)D_m^{-1}$ in the last.
The real part is the Hermitian part. On $\ker D$ one has $T_m=1$.
The covariance of [the actual blocked fields (1)](overlap_blocked_propagator_dec14.md)
at **c4776647e8da55235ce35973cbdf9221b48f0247** uses precisely the
last line, adding $c_a1=(1-a^{-1})1/2$ and multiplying on the
right by $-C^{-1}$ with the original charge $C$.

Given any fixed $B>0$, outside a common exception of probability
at most $\exp[-BV(s+a^{-4})]$ at this width under each law of
row spectrum §1, the following holds. There is a sitewise real
isometry $G$ from the coarse colors to the free copies, with spin
identity. Use subscript $\mathrm f$ for the free operators on
the copies with the same seam and cell averaging. With
$\epsilon'=((s+a^{-4})/\beta)^{1/4}$, for $2\epsilon'\le m\le1/2$,
$$
 \boxed{\displaystyle
 \left\langle \frac1r\|GB_m-B_{m,\mathrm f}G\|_{\rm HS}^2
             \right\rangle^{1/2}
 \le C_B\left(\frac{\ell^2\alpha}{\sqrt m}
                  +\frac{\ell^4\epsilon'}m
                  +\ell^2\alpha\sqrt a+\ell^2 a\epsilon'+E\right).} \tag{2}
$$
Here the Hilbert–Schmidt norm squares and sums all entries.
The brackets and the last term are
$$
 \begin{array}{c|c}
  \text{mean over all fine origins}&E=0\\
  \text{each single origin}& E=\ell^2 a^{5/2}\epsilon^2 .
 \end{array}
$$
One can use the same $G$ for both inequalities at each grid and for
all masses. Both estimates also apply to $B_m^\dagger$ and
$B_{m,\mathrm f}^\dagger$ in place of the original two matrices.

At $am$ in a fixed compact positive interval the first rate tends
to zero throughout $a\le1/\rho$, since
$a\epsilon'\le\ell^{-5}+\beta^{-1/4}$ and
$\ell^4\alpha^2/\rho\to0$. The second does so if
$a\ell^8/\sqrt\beta\to0$. With translation invariant laws the
first rate holds in root mean square in the gauge integral for
every prescribed origin, with a vanishing exceptional term. The
terminal top at one origin need not be translation invariant.

## 2. The probability at the number of coarse sites

In [translated tails §§1–2](overlap_path_law_dec20.md)
at **fb04ebcbbf71d2727bc9e987a0263b2f9fd2ff46** use the additional
Markov budget $A V(s+a^{-4})$ in place of $A V s$.
The pure surface cost $CN^3\ell$ and the logarithm of every
polynomial-size union are smaller than $Vs$ eventually. The log
second-moment costs of the sea, coefficient and fixed-rank top
transfers are bounded by $CVs$, independently of the added budget.
Increasing $A$ after $B$ gives translated tails (3)–(4) with
$s+a^{-4},\epsilon'$ and the stated probability. Use that same
budget in row spectrum §2 at $d=a$. For each fixed translated
rectangle inside a cell with side lengths at most $a$, its mean
squared fundamental chord over all grid roots is at most
$$
         C_B\,\frac a\beta(2+a^4s).                               \tag{3}
$$
The event includes all offsets, orientations and grids.

For clarity, the [color construction (1)](overlap_path_rows_dec20.md)
at **d4312f41686e59c2fe91e03d5d6bf9fc92c88858**,
[Hermitian extension §§1–2](overlap_path_lift_dec20.md) at
**0a229df254d698163e2ac2b1491fffff452436c2** and
[bounded array (1)](overlap_row_resolvent_dec21.md)
at **64216dc1b0ec688a483c9444d545afa0e91c4a7a** then hold with
$\epsilon'$ in place of $\epsilon$. Their geometric sums use
the largest dyadic $R\le1/\epsilon'$, at most $C\ell$ levels,
$C R\le\beta$ eventually, $\ell^2\alpha\sqrt R\to0$ and
$\ell^4\alpha^2/\epsilon'\to0$. These persist by
$\epsilon'\ge\epsilon$ and $\epsilon'\to0$ uniformly.
No strengthened fourth moment is used.

## 3. Two errors at the ends of the matrix

Let $F$ be the resulting fine coisometry from copies. In a cell
rooted at $y$ let $O(z,y)$ be the actual color transport from
$y$ to $z$ along the descending ternary digits. Consider the
isometries from root colors into copies
$$
                          F(z)^\dagger O(z,y).
$$
Select for $G(y)$ one of these minimizing the mean squared
Hilbert–Schmidt distance to the list in this cell, using the
first minimizer in offset order. This is measurable, depends
only on the relative placement and links, and transforms as a
map from the root. At each entry of the two matrix differences
$$
              F^\dagger Q^T-Q_{\mathrm f}^T G,\qquad
              GQ-Q_{\mathrm f}F^\dagger                           \tag{4}
$$
the nonzero blocks are the corresponding frame differences times
$a^{-2}$ and the spin seam sign, up to right color rotation and
an overall sign. Thus their squared norms divided by $r$ coincide
and are the mean squared color distance divided by three.
This calculation uses spin multiplicity four and $a^4 r=12V$.

In the translation mean, compare to $F(y)^\dagger$ instead of
minimizing. For each fixed offset the path has at most four
runs of length at most $2d$ at each ternary $d<a$.
Their starts are uniform over the lattice. The color bound (1)
of the cited construction gives total second mean cost at most
$C_B(\ell\alpha\sqrt a+\ell^2a\epsilon')$ by geometric summation
in $d$. All lengths are at most $R$ eventually since
$a\epsilon'\to0$. Average squares over offsets.

For one origin use the mean over two independent uniform sites
$z,z'$ of the same cell as an upper bound for the minimized
square. Join them by at most four straight coordinate runs.
For the frame difference along this join, group the pairs by
the signed displacement on the cell lift. At each fixed
displacement, enlarge the sum over starts to **all** fine sites,
with the same translated join. Its contribution after division by
$Va^4$ is at most $C_B(\ell\alpha\sqrt a+\ell^2 a\epsilon')^2/a^4$.
There are at most $(2a-1)^4$ displacements. This uses the fine
mean bound without evaluating it on sparse roots.

It remains to compare the path via $z$ to $z'$ with the direct
path to $z'$ from the root. Hold both offsets fixed while
averaging over roots. Sort each path into coordinate order,
preserving the order of runs in the same axis. Adjacent transverse
exchanges use at most $C\ell^2$ rectangles with sides at most $a$.
The one possible signed correction in each axis follows that
axis's positive runs and cancels backtracking exactly. Throughout
the exchanges every intermediate coordinate is a partial sum in
that axis's original order and lies inside the cell. Both final
paths agree. Spin signs agree also across the seam by lifting.
For each exchange the adjoint chord costs at most twice the
fundamental chord in operator norm. By (3) and the triangle
inequality in second mean the total cost is at most
$$
        C_B\ell^2\sqrt{a(2+a^4s)/\beta}
              \le C'_B(\ell^2\alpha\sqrt a+E).
$$
This proves both bounds for (4). Minimization in each cell allows
the two estimates on one list of frames.

## 4. Moving the inverse

Write $A=\Gamma D$ with the original chirality $\Gamma$ and
$t=m/\sqrt{1-m^2}$. Then $A^2=|D|^2$ commutes with $\Gamma$,
$D^\dagger=A\Gamma$, and
$$
 \begin{aligned}
 m D_m^{-1}
    &=\frac{t^2}{A^2+t^2}
           +\frac m{(1+m)t}\frac{t A}{A^2+t^2}\Gamma,\\
 \frac{t^2}{A^2+t^2}
    &=\frac{t}{2\mathrm i}
             [(A-\mathrm i t)^{-1}-(A+\mathrm i t)^{-1}],\\
 \frac{t A}{A^2+t^2}
    &=\frac{t}{2}[(A-\mathrm i t)^{-1}+(A+\mathrm i t)^{-1}].
 \end{aligned}
$$
Both scalar prefactors of the first line are bounded.
Use the bounded array estimate on $(a^2/\sqrt{12})Q^T$ and
its left product by $\Gamma$. Their site Hilbert–Schmidt norms
are one and $2\epsilon'\le t\le1$. With (1) this gives
$$
 r^{-1/2}\|(F^\dagger T_m-T_{m,\mathrm f}F^\dagger)Q^T\|_{\rm HS}
 \le C_B(\ell^2\alpha/\sqrt m+\ell^4\epsilon'/m).
$$
In the adjoint calculation $\Gamma$ moves to the left, through
$F^\dagger$. Finally expand
$$
 GB_m-B_{m,\mathrm f}G
  =(GQ-Q_{\mathrm f}F^\dagger)T_m Q^T
    +Q_{\mathrm f}(F^\dagger T_m-T_{m,\mathrm f}F^\dagger)Q^T
    +Q_{\mathrm f}T_{m,\mathrm f}(F^\dagger Q^T-Q_{\mathrm f}^T G).
$$
The other factors are contractions. This proves (2). The
construction is translation covariant up to permutation of copies
and signed translation on spin, so translation invariance gives
the stated expectation estimate using the trivial bound two
outside the event.

[Finite checks](check_overlap_row_compression_dec21.py) test the
two rectangular errors, noncommuting path reductions, the exact
mass identities and the coarse normalization. This result does
not reach the physical terminal width $b=N/32$.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
