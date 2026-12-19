# A Wilson pairing bound without a power of the bare coupling

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Input main **d0ad57bc81ae08dee18dc65fa3ef16c35a99e497**.
Use [weighted contacts §§1–5](wilson_spread_contacts_dec19.md)
and [weighted rows (1)–(5)](wilson_spread_rows_dec19.md) at
**dcafe41075ace36334db577cd3debce914c80721**.

## 1. Every order in the physical thermal trace

Take the signed Wilson–Majorana integral on $N^4$, $N\ge36$,
$\beta=4/g^2\ge4$ with $\beta/\log N$ in a compact positive
interval, real $m\in J\Subset(-1,\infty)$. Keep the negative
exponent, charge divisor, periodic gauge and spatial spin,
antiperiodic temporal spin, all twelve original gluino rows
per site and all four leaves of each clover. Use any bounded
spinor readouts of the original $S_\mu/g,\chi/g,T_0/g$
of weighted contacts §1 in any order. Denote the normalized
expectation of $k=2h\ge2$ such rows at times $t_i$ by $A$,
each row summed with its own complex spatial profile $f_i$.
For odd $k$ the reading vanishes. Assume
$$
      \sum_{x\ {\rm spatial\ sites}}|f_i(x)|^2\le1,\qquad
                       \max_x|f_i(x)|\le1/N .                       \tag{1}
$$
In particular the actual Ward profile $N^{-3/2}$ and all its
plane waves are allowed. Condition (1) permits concentration
on just $N^2$ sites with equal absolute coefficients there.
An arbitrary profile costs $\max(\|f_i\|_2,N\|f_i\|_\infty)$
by homogeneity, with the zero case immediate.

Let $T_1=G_1^\dagger G_1$ on neutral Gauss invariants, $\Pi$ the
fermion parity and $p_-=\operatorname{Tr}((1-\Pi)T_1^N)/(2Z_1)$.
Allow $0\le a\le1$ with $p_-\le e^{-aN}$, always including $a=0$.
Use the shorter time distance $d(t,u)$ and write $n_t$ for the
label count on slice $t$. Order the labels cyclically with
directed gaps $d_i$ of sum $N$, including zeros at ties. Use
$D_*$ for the smaller sum over alternating gaps. Then
$$
 \boxed{\begin{aligned}
  |A|&\le C^k e^{-aD_*}\prod_{t\ {\rm times}}\sqrt{n_t!},\\
  |A|&\le C_1^h
      \sum_{\mathcal M\ {\rm perfect\ pairings}}
         \prod_{\{i,j\}\in\mathcal M} e^{-a d(t_i,t_j)} .
 \end{aligned}}                                                     \tag{2}
$$
Here the same $C,C_1$ work simultaneously for every order, every
placement, the stated couplings and all the masses, including
moving negative masses. With arbitrary unit spatial square norms
[thermal contacts (1)](wilson_thermal_contacts_dec19.md) gave
$\beta^{-1}(C_1\beta)^h$ on the second line. Our extra hypothesis
is the second condition of (1).

## 2. Order and contact count

Use the expansion of weighted contacts on every occupied
transition and slice. Keep a fixed term of that expansion,
including its fixed list with $c_t$ labels at $t$. The term
on each slice has the form
$$
             Y_{\rm left}\, G_{\rm left}^\dagger
                    H_*\,G_{\rm right}\,Y_{\rm right},
$$
where $H_*$ is the relative multiplication (3) there. All
static legs are retained as in
[pointwise contacts §2](../joint65_20261211/wilson_pointwise_contacts_dec12.md).
On the right a derivative with an open index is a column of
the three angular components at its center, an intertwiner to
the sector with that extra adjoint. On the left use the adjoint
version. Outer matched rows are invariant contractions. Thus every
half has exactly the form or adjoint form in weighted rows (5).

At time $t$ denote the counts of independent left, right and
middle labels by $r_t,s_t,v_t$, respectively. Then
$c_t+r_t+s_t+v_t=n_t$. Put the whole scalar product of
$H_i^{1/2}$ in weighted contacts (3) on the spatial side of
the **right** half. This is valid by dividing $H_*$ pointwise
by that product, which is at least one, and keeping the
remaining matrix in operator norm. For any integer $j\ge0$
the order factor in weighted rows satisfies
$$
       B_j=(1+j/N^2)^{j/2}\le(2e)^{j/2}\sqrt{j!}
$$
by $1+j\le2j$ for $j\ge1$, with $B_0=1$.
Divide each half by $\|G_1\|_{2N}=Z_1^{1/(2N)}$.
Thus the nonconstant order factors from these halves and
the spatial count of the fixed list are at most
$$
          C^k\prod_{t\ {\rm times}}\sqrt{c_t!r_t!s_t!v_t!}
                   \le C^k\prod_{t\ {\rm times}}\sqrt{n_t!}.         \tag{3}
$$
Schatten Hölder uses $1/(2N)$ once for each half with no
further powers for $H_*$. On unmarked neutral halves one uses
the exact norm one.

For clarity the incidence bounds in (3) are independent of the
length of the list. The first [contact review](wilson_spread_contacts_review_dec19.md)
asked whether this persists as $k$ grows. Here is the count
before applying the norm estimates.

* The exterior algebra at $(t,x)$ has dimension twelve in
  degree one. If $k>12N^4$ or any $n_t>12N^3$ the original
  coefficient vanishes by multilinearity before expansion.
  At every remaining order the fixed-list test separately
  allows at most twelve fixed labels at $(t,x)$, even if
  there are arbitrarily many independent sums.
* Only the fixed list supplies static pairs or unmatched
  derivatives. The four spacetime endpoints of a crossing
  bond supply at most $4\cdot12=48$ fixed labels **at that
  transition**. The six incident bonds therefore supply at
  most $6\cdot48$ ends at one site. Even allowing both
  endpoint slices, twelve brackets per site and the auxiliary
  pairs in both spatial directions along the chosen axis add
  at most $2\cdot12\cdot2\cdot2$ ends there. Their sum is
  below $2000$ for every $k$. The two ends of one spatial
  bond supply at most $2\cdot12=24$ fixed derivatives on a
  half. Additional matched powers there cost just the degree
  twelve of weighted rows (4), regardless of $r_t,s_t$.
* Consequently the single choice $s=12+24$ and the tail proof
  with $2s=72$ in weighted rows suffice at **every** order.
  The total over half sectors of the number of pairs is at
  most $6k$. Its cost is therefore at most $C^{6k}$, not a
  new factor depending on the maximal number of available
  sites. At most $6k$ halves touch the union of the three-slice
  intervals of the $k$ centers. The finite coefficient lists,
  the number of choices in weighted contacts §4 and the
  constants per participating half are all absorbed in $C^k$.
  Long products in (4) of weighted rows are allowed precisely
  because each endpoint product uses one canonical type.
  The factor $(1+j/N^2)^{j/2}$ has been retained through (3).

This proves (3) with a common base, without requiring an
order-independent bound on the full right side.

## 3. Parity and time summation

Use the blank powers outside the three-slice intervals as in
[parity series §§2–3](wilson_parity_series_dec14.md). A run of
length $l>0$ is normalized by $Z_1^{l/N}$ and costs at most
one in the even sector and $p_-^{l/N}\le e^{-al}$ in the odd
sector at Schatten exponent $N/l$. The full marked component
changes parity by its label count, since all extra hopping
rows occur in pairs. Thus the two possible assignments of
parity to the blank runs have odd lengths totaling at least
$D_*-3h$, using $(d_i-3)_+$ in place of $d_i$. When the
intervals cover the circle this lower bound is nonpositive.
No unused seam is required by the expansion. The original
temporal Haar integrations and the continuation signs are kept
in either case. This yields the first line of (2).

Pair successive labels over the shorter alternating class.
Their shorter-distance sum is at most $D_*$. Permuting labels
at each tie gives at least $2^{-h}\prod_{t\ {\rm times}}\sqrt{n_t!}$
distinct pairings of this weight or larger by
[thermal contacts §6](wilson_thermal_contacts_dec19.md).
Indeed with $b_t$ internal pairs the internal stabilizer costs
$2^{b_t}b_t!$ and $(b_t!)^2\le n_t!$. There are at most two
external edges at any occupied time, so their joint
permutations cost at most two per external pair. This proves
the second line of (2).

Now allow arbitrary probability measures $\nu_i$ on the time
circle for the individual labels. They may be point masses.
Let $B_{2h}$ be the integral of $|A|$ against their product,
allowing (1) even after the time tuple is fixed. If $q$ bounds
the pair integrals
$$
       \int e^{-a d(t,u)}\,d\nu_i(t)d\nu_j(u)\le q
                     \quad(i\ne j),
$$
then for complex $z$
$$
  \boxed{\displaystyle
   B_{2h}\le\frac{(2h)!}{2^h h!}(C_1 q)^h,\qquad
   \sum_{h\ge1\ {\rm pair\ counts}}\frac{|z|^{2h}}{(2h)!}B_{2h}
        \le e^{C_1 q|z|^2/2}-1 .}                                  \tag{4}
$$
This follows by integrating each pairing separately. For
uniform time averages one can take $q=1$ at $a=0$ and
$q=\min(1,2/[N(1-e^{-a})])$ otherwise. Between two odd
groups at separation at least $L$ one can include a factor
$e^{-aL}$ on both right sides of (4) for these uniform
averages with support indicators. Indeed at least one edge
crosses and the restricted geometric sum gains that factor,
also for the trivial bound one. Thus the series bound is
uniform on compact disks even if there is no information
on the odd probability.

This controls the bare sheets in the indicated spatial
norms. The full conversion of a physical current to
$a_{\rm lat}^{-7/2} S_\mu/g$, with $a_{\rm lat}$ the lattice
spacing, requires additional scale estimates. No lower bound
on the Ward denominator or existence of a critical mass is
used or inferred.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
