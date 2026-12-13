# Aligned overlap sources and straight terminal links at fixed positive physical mass

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap C14, C15 and C18.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **a12e81edfbcd431d654f358c5e98c66e9dcae058**.
[Arbitrary rows (1)](overlap_arbitrary_rows_dec12.md)
**58aa2ee6366091a50d1654a9fca5940d8cb8df5f**.
[Full vacuum Haar theorem](full_terminal_haar_dec12.md)
**6e613ac6c16baa59f1fc7128524c65043cb9a33b**. [Original hierarchy, §§1–3](uv20_exact_blocking.md).

## 1. The same grid for the source and the gauge observable

Use the thermal adjoint half-overlap family
$N=32b$, $b=3^j$, $V=N^4$, $\beta/\log N$ in a fixed
compact positive interval. Keep the positive exponent,
original orientation, all fine collars, periodic gauge
and spatial spin, and antiperiodic temporal spin.
Use $0<m\le1$ and the measure $\mathbb P_m$ of
[the sign proof §1](overlap_source_signs_dec12.md).
Use all $4\cdot32^4$ positive straight fundamental
links of the terminal grid, denoted by $W$, with
joint product Haar measure $dW$. Take the **same**
origin for all original hierarchical averages $Q_b$
and the products $W$. We work at one origin throughout.

Let $I_{m,J}$ be the undivided fine Berezin coefficient
of an ordered word on a subset $J$ of the $r=12\cdot32^4$
terminal coordinates, using the full normalized kernel
including its $c_b=(1-b^{-1})/2$ contact. Define the
complex measure $\nu_J$ by pushing
$I_{m,J}\,d\mu_\beta/Z_m$ forward to $W$. Use variation
mass $\|\nu\|=\sup_{|f|\le1}|\nu(f)|$, allowing complex
Borel tests. For every $\mu_0>0$ and all sufficiently
large $N$,

$$
 \boxed{\displaystyle
  \sup_{\mu_0\le Nm,\ m\le1}\ \max_J
             \|\nu_J-\nu_J(1)dW\|
                       \le C_{\mu_0,r}(\log\log\beta)^{-1/2}.}        \tag{1}
$$

The full terminal polynomial is finite at this fixed
resolution. Thus (1) applies coefficient by coefficient
to it, including the top. In particular at $m=\mu/N$
for **fixed** $\mu>0$ both the vacuum and the positive
top word divided by its own integral have unconditional
product-Haar limits in total variation. The bound is
also uniform in any common fine origin, translating the
spin seam with the rows.

The [earlier positive-mass argument](terminal_link_vanishing_mass.md)
required $Nm\ge(\log N)^{28}$ for its top comparison.
The [massless average (9)](full_terminal_haar_dec12.md)
fixes a source while the test grid varies. Here the
source and test grids move together in the proof, so
there is no exceptional relative position.
The lower mass bound in (1) is essential to the present
estimate in the original terminal units.

## 2. Varying source resolutions and all contacts

Let $h$ be a fixed number of rows. For each index $i$
use a level with block width $b_i=3^{j_i}$, $0\le j_i\le j$
and let $f_i$ be a unit-norm or smaller row on the
corresponding coarse spinors. Use the same nested cells
at every level. Write $\chi_{b_i}$ for the retained field
at width $b_i$, with $\chi_1=\lambda$. Denote by $J(U)$
the fixed-link reading of the ordered product of
$f_i\chi_{b_i}$, normalized at fixed $U$ by $p_m(U)$,
including all blocking integrations.
For now the $f_i$ may depend on all transverse fine links
$Y=U_{\ne\mu}$ for a specified direction $\mu$.
Write

$$
               a_i=1+(m b_i)^{-1/2},\qquad
               \mathcal A=\prod_{i=1}^h a_i .
$$

These are upper-bound factors only.
For any complex Borel test $|F(W^\mu,Y)|\le1$ of
the complete terminal list in this direction and
the transverse links, we prove

$$
  \boxed{\displaystyle
  \left|\mathbb E_m\!\left[
        J(U)\left(F-\int F\,dW^\mu\right)\right]\right|
               \le C_h\mathcal A(\log\log\beta)^{-1/2},}             \tag{2}
$$

where $dW^\mu$ is product Haar on that list.
The widths and the number of blocking steps are
absent from $C_h$. For deterministic $f_i$, telescope
the four directions, using the other three lists as
functions of the transverse links. Thus the full
pushforward has the same estimate with constant
$4C_h$. Setting all $b_i=b$ gives (1) since
$(mb)^{-1}\le32/\mu_0$.

For clarity, the [composed kernel](uv20_exact_blocking.md)
gives mean $b_i^{-1/2}q_i\lambda$ at row $i$,
where $q_i=f_i Q_{b_i}$ and $\|q_i\|\le1$.
The noise contraction on the ordered pair $i,j$ is

$$
  -c_{\min(b_i,b_j)}
       \sqrt{\frac{\min(b_i,b_j)}{\max(b_i,b_j)}}\,
                       q_i C^{-1}q_j^T .                             \tag{3}
$$

Here $C$ acts on the fine space. This uses that each
$Q_{b_i}$ acts trivially on spin and is real.
In particular no conjugation of the coefficient
row $f_j$ occurs. For $h$ odd the whole reading
vanishes. Otherwise expand by even subsets of rows
assigned to the mean, keeping the shuffle sign in
each assignment. Contract the other rows by (3).
If the mean subset has size $2l$, its contribution
before the shuffle sign and noise factors is

$$
  \prod_{i\ \mathrm{mean\ slots}}(mb_i)^{-1/2}
     \ m^l\left\langle\prod_{i\ \mathrm{mean\ slots}}
                                      \lambda(q_i)\right\rangle_{m,U}.
                                                                         \tag{4}
$$

The number of pairings is finite for fixed $h$ and
$-m(CD_m)^{-1}$ has norm at most one. Thus
$|J(U)|\le C_h\mathcal A$.
If $\tilde q_i$ of norm at most one are substituted for
the $q_i$ everywhere in (3)–(4), the reading changes by
at most

$$
                C_h\mathcal A
                 \sum_{i\ \mathrm{row\ slots}}\|q_i-\tilde q_i\| .   \tag{5}
$$

This follows by multilinearity one row at a time.
In particular cross-level contacts receive the same
error estimate as a mean pair.

## 3. A common interval of selected links for all widths

The dependence of the rows on the tested links must
be removed **before** applying the sign construction.
In direction $\mu$ use longitudinal coordinates from
$0$ to $b-1$ inside each terminal cell. The same choice
of a longitudinal interval will be used in every cell.
The hierarchical path to each fine endpoint increases
coordinatewise within its width-$b_i$ cell, by the
[actual ternary composition](uv20_exact_blocking.md).
In a fixed such cell, the squared row weight of $q_i$
is distributed uniformly over its sites. Indeed each
site gets $b_i^{-2}$ times a unitary image of the
cell's coefficient row.

Choose the largest power $a$ of three with
$a^{2h+2}\le\beta^{1/440}$, so $a\to\infty$.
For large $N$ the powers below divide $b$.
Use the $h+1$ lengths $D_j=b/a^{2j}$, $0\le j\le h$.
The open intervals $(D_j/a,aD_j)$ are disjoint.
Choose one containing none of the $h$ widths and
write $D_*=D_j$, $L=D_*/a$. Then

$$
    L\ge b\beta^{-1/440},\qquad
     b_i\le L\quad\text{or}\quad b_i\ge aD_* .                       \tag{6}
$$

Partition the final $D_*$ longitudinal positions
into $a$ consecutive intervals of length $L$.
Use exactly one of these intervals in all terminal
cells, to be chosen below.

* For $b_i\ge aD_*$ delete the row entries at every
  fine site in the last $D_*$ positions of every
  terminal cell. Only the last longitudinal
  width-$b_i$ subcell is affected, with loss of at
  most $D_*/b_i\le1/a$ of its squared weight.
  All surviving paths avoid every positive $\mu$-link
  starting in those positions by monotonicity.
* For $b_i\le L$, delete the entries in the chosen
  length-$L$ interval only. Since $b_i$ divides $L$
  and all cells are aligned, this deletes entire
  width-$b_i$ subcells. The paths of every remaining
  endpoint avoid the links starting in that interval.

For the latter rows the sum of the squared deletion
costs over the $a$ candidate intervals is at most one
per row. Choose the interval minimizing the expected
sum of those squared costs. This is a deterministic
choice, at cost at most $h/a$ in expectation.
The retained rows $\tilde q_i$ are thus measurable
in the exterior of **all** $\mu$-links starting in
the chosen positions, and

$$
     \mathbb E_m\sum_{i\ \mathrm{row\ slots}}\|q_i-\tilde q_i\|
                                             \le C_h/\sqrt a .       \tag{7}
$$

This also covers arbitrary transverse-link dependence
of the $f_i$. The loss in (7) is bounded by
$C_h/\sqrt{\log\log\beta}$ for large $\beta$.
The deletion is used only in the estimate (5).

## 4. Simultaneous translated tests

Translate the entire observable in just the three
directions transverse to $\mu$. In each take the fine
translations $0,3,\ldots,b-3$, giving
$p=(b/3)^3=V/(27\cdot32^4 b)$ copies. These are
expectations in a **single** gauge law. Moving a
thermal seam through a translation is a site-sign
change with unit Jacobian on the twelve fine slots,
and the same signs in each transported row. Thus
the expectation of every translated original
observable is the one on the left of (2).
The cost (7) is the same for each translate.
The choice of interval is unchanged.

At each translated origin telescope the Haar subtraction
in (2), one of the $32^4$ words at a time. Each term
is centered in its designated word and has modulus
at most two. For a fixed telescoping term choose in
each copy the $L$ links of that word starting in
the interval from §3. Across distinct copies the
transverse coordinates of the lines are separated by
at least three in some coordinate modulo $b$.
Within a copy all other tested edges are disjoint
from its designated word. No two of the selected
links share a plaquette. All other arguments of
that telescoping term use unselected links only.

Use (5) and (7) to pass to the retained rows in
all copies. The coefficients from (3) and the
retained rows in (4) are measurable in the common
unselected field. For any mean subset the product
of the test and its noise coefficient, after dividing
by two, has modulus at most one for a fixed noise
pairing. It has zero Haar integral in its designated
word. Split its real and imaginary parts. Apply
[the arbitrary-row estimate (1)](overlap_arbitrary_rows_dec12.md)
to (4) at all $p$ copies with the common $L$ of (6).
The estimate bounds the expected absolute value
of the average. This dominates the modulus of
its expectation, which is the required average of
the original readings up to (5) and (7).
Summing the fixed word and pairing lists proves (2).

## 5. Top density and full variation

The top word has density

$$
 T_{b,m}=c_b^{r/2}\operatorname{Pf}
                 \left(C[D_m+(bc_b)^{-1} Q_b^T Q_b]\right).
$$

The charge identity and reality are preserved and
the operator in brackets is strictly accretive.
The sign is positive by continuation from zero
strength as in [the top calculation](fixed_resolution_saturation.md).
Since $\operatorname{Re}D_m^{-1}\ge1$, the determinant
lemma gives

$$
  2^{-r/2}\le(c_b+1/b)^{r/2}
   \le T_{b,m}/p_m
      =\left|\det(c_b1+b^{-1} Q_b D_m^{-1}Q_b^T)\right|^{1/2}
   \le (c_b+1/(bm))^{r/2}.                                          \tag{8}
$$

Indeed on an overlap eigenvalue $z$,
$\operatorname{Re}z=|z|^2$ and
$\operatorname{Re}(m+(1-m)z)-|m+(1-m)z|^2
=m(1-m)(1-|z|^2)\ge0$.
The lower bound for the singular values follows
from the Hermitian part. Integrate (8) and divide
(1) by the resulting lower bound on $\nu_{\rm top}(1)$.
This gives the claimed product-Haar limit for the
physical top in its own units.

For example if $L_J(W)$ denotes the density of the
terminal source pushforward relative to the terminal
vacuum law, then (1) and [the vacuum estimate (1)](full_terminal_haar_dec12.md)
give

$$
       \int |L_J(W)-\nu_J(1)|\,d\mathcal L_m(W)
                              \le C_{\mu_0,r}(\log\log\beta)^{-1/2}.
                                                                         \tag{9}
$$

Such a density exists since the original positive
mass gives an integrable fixed-field reading. The
difference in (9) is variation mass after subtracting
$\nu_J(1)$ times the vacuum, using (8) or the word
bound after (4) for its bounded scalar coefficient.
No uniform lower bound on a prescribed fiber is used.

[Finite checks](check_aligned_terminal_sources_dec12.py)
test the blocking paths, interval choice, contacts
and mass comparison. The full action and all raw
coefficients are retained. At $m=0$ an undivided
source can detect [a vacuum-null sector](fixed_resolution_saturation.md);
neither (8) in ratio form nor (9) extends there by
this proof. The absolute massless top normalization
and the exact next-input interaction bounds remain open.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
