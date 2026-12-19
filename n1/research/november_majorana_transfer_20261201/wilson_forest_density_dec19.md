# All Wilson source degrees, the terminal density and the physical spin cost

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Inputs on main
**5499556fc6ed37878882ba07fe82be77ec0047fc**.

## 1. One factor per occupied cell

Use [forest graph §§1–5](wilson_forest_graph_dec19.md),
**02b1bd9b71a12aade84bdeedd0ce704d6fb3ffd2**,
with the complete signed Wilson–Majorana integral, negative exponent,
charge divisor and periodic gauge links. Take $N=nb$, $n\ge2$,
$b=3^j$, $\beta=4/g^2$ in the same logarithmic range and real
$m\in J\Subset(-1,\infty)$. At each level the new root first
uses the increasing-coordinate path on links of the preceding
level. Each of those links is the ordered product of the three
finer ones. Substituting the average for each daughter appends
its own path. Induction gives the highest-place-first order and
site factor $(3^{-1/2}/9)^j=b^{-5/2}$ in forest graph (1).
Temporal signs multiply along the concatenation. Thus we use the
[original successive kernels](../stage30_20261124/wilson/exact_blocking.md)
also on a translated grid crossing the seam.

Let $v=n^4$ be the terminal volume, $I$ a subset of the $12v$
mean coordinates in fixed order, and $p_X$ its count in cell $X$.
The Grassmann algebra gives $0\le p_X\le12$ including after
reduction of products of these same means. For doubled-spin
list $l$ write $\mathcal F_I(l)$ for the sum of absolute Fourier
entries of $H_I$ including the dimensions for inversion.
For each $X$ let $L_X$ be its four outgoing labels. There are
constants $A,C,c>0$ such that for $b\ge A\beta$, with
$a_*=C\beta^C$ and $\epsilon=C e^{-c b/\beta}$,
$$
 \begin{aligned}
 \mathcal F_I(l)&\le\prod_{\substack{X\\\mathrm{cells}}}
                             w(p_X,L_X),\\
 w(0,0)&=1,\qquad
          \sum_{\substack{L\ne0\\\mathrm{label\ lists}}}w(0,L)
                                                    \le\epsilon,\\
 w(p,0)&\le a_* b^{-p/2-2(p\bmod2)},\\
 \sum_{\substack{L\ne0\\\mathrm{label\ lists}}}w(p,L)
       &\le a_* b^{-p/2-4+2(p\bmod2)} .
 \end{aligned}                                                       \tag{1}
$$
The last two bounds apply for $1\le p\le12$. The $w$ are
nonnegative majorants, with constants independent of $v,|I|$.

Apply [graph densities (3)](wilson_graph_density_dec12.md)
once on the union. Its row factor $(C\sqrt\beta)^{|I|}$
factors over the cells, and its other log costs are sums over
pieces. Thus use forest graph (5) with $p_X$ and active length
$\Lambda_X$ in each occupied cell, treating its four outgoing
paths there. In each empty cell use just the four long-edge
bounds including their original Fourier dimensions. These
are the factors in the first sum of (1). The upper bounds
before summing over labels within a cell give the $w$.

In each occupied cell use forest graph (7) in intervals of
its own total active length. At most $\lfloor p/2\rfloor$
clusters move freely. When $L\ne0$ and $\Lambda_X<b$, an
anchored occurrence leaves at most $\lfloor(p-1)/2\rfloor$.
The powers are
$$
 \begin{aligned}
 -5p/2+4\lfloor p/2\rfloor&=-p/2-2(p\bmod2),\\
 -5p/2+4\lfloor(p-1)/2\rfloor&=-p/2-4+2(p\bmod2).
 \end{aligned}
$$
For $\Lambda_X\ge b$ reserve half the length exponent, using
$b^4 e^{-c b/\beta}\le C'\beta^4$ to pay for one more freely
moving cluster. Sum the large labels as in forest graph §4.
Take the largest constants and smallest positive exponential
rate over $1\le p\le12$. There is no factorization of the
interacting law in this argument.

## 2. Root constraints after the full integral

At fixed tag radius $r>0$, use the norm
$$
 \|H\|_r=\sum_{\substack{I\subseteq\{1,\ldots,12v\}\\
                      \mathrm{ordered\ subsets}}}
                r^{|I|}\|H_I\|_\infty .
$$
It is submultiplicative by the disjoint-subset product.
The mean polynomial $H$ uses odd tags on the left. Its tag
coefficients differ from the ordered insertions only by signs.
Let $\bar H$ be its Haar integral and $R_\eta=Z_\eta/Z_4$.
For $b\ge A\beta$, increasing the constants of $a_*$ depending
on $r$, we have
$$
 \boxed{\begin{aligned}
 \|\bar H-R_\eta\|_r
     &\le (1+a_*/b)^v-1,\\
 \|H-\bar H\|_r
     &\le C v(\epsilon+a_*^2 b^{-5})
                             \exp[Cv(a_*/b+\epsilon)] .
 \end{aligned}}                                                       \tag{2}
$$
For the empty subset alone the gauge error is at most
$(1+\epsilon)^v-1$.

A gauge rotation at a terminal vertex acts on the means there
by the triplet and on incident terminal links by left or right
multiplication. The Haar disintegration and the action have
exactly this covariance. The site Grassmann change has determinant
one and commutes with spin signs. Thus a vertex with only one
nontrivial representation, counting the means and incident
labels, kills the Fourier tensor before absolute values.
At $l=0$ no cell with $p_X=1$ survives. Summing the at most
$\binom{12}p$ subsets per occupied cell proves the first line.

For the second line call a cell occupied if $p_X>0$.
After summing subsets in one occupied cell a nonzero outgoing
list costs at most $C_r a_* b^{-5/2}$ by (1). Summing all
possibilities at any one cell costs at most $1+C_r a_*/b+\epsilon$.
Terms with a nonzero outgoing list at some empty cell cost at
most $v\epsilon$ times the product of these unrestricted bounds.

In a remaining nonconstant Fourier term choose a nontrivial
edge from $X$ to $Y$. Thus $X$ is occupied. If $Y$ has a
nontrivial outgoing label it also pays $C_r a_* b^{-5/2}$.
If there is a second nontrivial incoming label at $Y$, its
origin is different from $X$ because the four targets from
$X$ are distinct for $n\ge2$. That origin then pays the same
price. Otherwise $Y$ has one nontrivial incoming label and
zero outgoing labels. Keep the decomposed arms at $Y$.
Unless a site occurrence is at its root or an active arm
starts there, gauge rotation at this fine vertex acts solely
on the single incoming matrix. All outgoing root arms are
then trivial representations, the other incident links are
untested or carry trivial labels, and the action and measure
are invariant. Haar averaging at the vertex kills such
terms. An active root arm here leads to an occurrence in
the root component. No terminal leaf has a nontrivial last
bond, and an end away from fixed vertices without an occurrence
is forbidden. Thus an occurrence is anchored, giving the same
$C_r a_* b^{-5/2}$ bound by (7) of forest graph. The selection
uses the full integral, including when the incoming path
shares bonds with a mean in its starting cell. Its final bond
crosses the boundary and is used by no mean.

There are at most $4v$ first edges and at most five choices of
the partner cell for each. Bound the other factors freely.
This proves the second line of (2).

## 3. Full unintegrated coefficients and the scalar at zero field

The following two positive normalizations are considered separately.
Take either four antiperiodic signs or the physical one and write
$S=Z_4/Z_\eta\ge1$. For the latter the original
[seam estimate (1)](wilson_signed_pressure_dec12.md) gives
$\log S\le72N^3/(1+m)$. Both scalar denominators are strictly
positive by the thermal transfer.

Let $D(W,\chi_b)$ be the complete unintegrated density after all
$j$ steps, divided by $Z_\eta$, relative to $dW\,d_C\chi_b$.
Put $c_b=(1-b^{-1})/2$ and write the exact contact factor outside:
$$
 D(W,\chi_b)=c_b^{6v} e^{-\chi_b^T C\chi_b/(2c_b)}\,U(W,\chi_b).
                                                                        \tag{3}
$$
For the mean $M=b^{-1/2}Q_b\lambda$, expand the finite polynomial
$$
 \exp\left(\chi_b^T CM/c_b-M^T CM/(2c_b)\right)
  =\sum_{\substack{I\\\mathrm{ordered\ subsets}}}
                             L_I(\chi_b) M_I .
$$
All $\chi_b$ precede the ordered means, $L_\emptyset=1$.
The symmetric pairing of two odd columns through $C^T=-C$
gives the plus sign of the cross term. By the original kernel
(10), including its normalizing power in (3),
$$
             U=S\sum_{\substack{I\\\mathrm{ordered\ subsets}}}
                                      L_I H_I .                       \tag{4}
$$
Here $H_I$ denotes the **ordered insertion**, before the optional
tag permutation. In each cell the exponential factors alone use
twelve coordinates of each kind, $1/c_b\le3$ and $\|C\|=1$.
Keeping only terms with the selected mean variables cannot
increase the sum of absolute coefficients. The norm of the
cell exponent is at most $432(r+1)$ at $\chi_b$ radius $r$ and
mean radius one, by counting entries. Its exponential has norm
at most $e^{432(r+1)}$. Since empty cells in $I$ contribute
exactly one, $\|L_I\|_r\le e^{432(r+1)|I|}$. The actual terms
in (4) use all their signs. No separate division by a fine
Pfaffian or a lifted scalar is made.

For the corresponding integrated terminal field with left odd
sources $z$, the generating density is exactly
$$
          e^{-c_b z^T C^{-1}z/2}\, S H(W,z).                         \tag{5}
$$
This follows by the translation $\chi_b=M+\chi'$ in (3) before
fine integration, with the prescribed signs for $H(W,z)$.
In particular there is no contact contraction across two
different cells. At physical spacing $R=ab$ the mean per
physical field is $R^{-3/2}M$ by
[physical rows (25)](../stage35_followup_20261124/sources/conditional_density_and_full_sources.md).
Use tag radius $R^{-3/2}r$ in (5) for these fields. A fixed $R>0$
does not change the rates below. The contact remains explicit.

For either $U$ or $S H$ write $P$ for the polynomial, and $\bar P$
for its Haar mean. Combining (2) and (4) at the necessary fixed
radius gives, after increasing $a_*$,
$$
 \boxed{\begin{aligned}
 \|\bar P-1\|_r&\le S[(1+a_*/b)^v-1],\\
 \|P-\bar P\|_r&\le C S v(\epsilon+a_*^2 b^{-5})
                                e^{Cv(a_*/b+\epsilon)},\\
 \|P-1\|_r&\le S[(1+a_*/b+\epsilon)^v-1]=:\Delta .
 \end{aligned}}                                                       \tag{6}
$$
For the last line sum (1) directly, removing only the empty
subset with zero labels. Its coefficient after multiplication
by $S$ is exactly one. In the $U$ case the subset index in
this argument still counts mean insertions, including those
contracted into the scalar body.

If $\Delta<1$, both $U(W,0)$ and $S H_\emptyset(W)$ lie in
$[1-\Delta,1+\Delta]$ at **every** prescribed gauge array.
Reality follows also by the real adjoint transports, the
charge and conjugation relation of [the Wilson readouts](wilson_current_threshold_dec12.md)
and the real scalar coefficient at zero. For $U(W,0)$ the
extra quadratic is the original charge matrix times the
real spin-independent symmetric $Q_b^\dagger Q_b/(bc_b)$,
which obeys that same conjugation relation. Consequently
$$
 \|\log P\|_r\le-\log(1-\Delta),\qquad
 \left\|\frac{P}{P(W,0)}-1\right\|_r\le\frac{\Delta}{1-\Delta}.
$$
The log uses the convergent series at one. This bounds the
whole generated exterior algebra after the explicit contact
is removed. The real constant term of the exact log of (3)
is $6v\log c_b+\log U(W,0)$ in the prescribed units.
Its difference from $6v\log c_b$ is at most
$-\log(1-\Delta)$ including every signed integration.
No positivity claim is needed for individual fine histories.

Thus $S v\beta^{C}/b\to0$ for a sufficiently large fixed $C$
suffices for the two errors to vanish, since $\epsilon\le C'\beta/b$.
For $S=1$ this includes $b\ge N^{4/5+\delta}$ for any fixed
$\delta>0$ on admissible grids. For the physical spin it holds
unconditionally on the [plane endpoint domain (1)–(2)](wilson_plane_endpoint_dec19.md)
and the [strict subpole region of graph propagation §1](wilson_graph_propagation_dec12.md)
at the same block sizes, because their spin comparisons are
uniform there. For fixed $n$ a positive lower bound on a
degree-$p$ mean coefficient in physical units requires
$S\ge c_p b^{p/2}/\beta^{C_p}$ at fixed $R$. If it is the part
varying with $W$, (2) of forest graph increases the required
power to $p/2+4$. In both cases the comparison refers to an
actual coefficient before any additional conditional division.
## 4. A bound without a spin hypothesis at growing resolution

Take $r\ge1$ fixed. In the expansions (4) and (5) after taking
out the displayed Gaussian in (5), keep the Fourier list $l$
and mean subset $I$ before summation. Let $k$ be the sum of
$|I|$ and the number of cells with nonzero outgoing label list.
Thus a term contributing to the scalar body in (4) may have
positive $k$. Define $B_k$ as the sum of the radius-$r$ norms
of these terms with that count, using the absolute Fourier
entry bounds of (1) with inversion dimensions replaced by the
actual dimension factors and the actual absolute entries.
Equivalently, use $S\mathcal F_I(l)\|L_I\|_r$ in (4) or
$S\mathcal F_I(l)r^{|I|}$ in (5) for each such term. Then
$B_0=1$. For every $0<\theta<1/2$,
$$
 \boxed{\begin{aligned}
 1\le\|P\|_r&\le
 \sum_{\substack{k\ge0\\\mathrm{counts}}} b^{\theta k}B_k
   \le S\exp(C_r v\beta^{C_r} b^{-1+2\theta}),\\
 \sum_{\substack{k\ge K\\\mathrm{counts}}} B_k
   &\le S\exp(C_r v\beta^{C_r} b^{-1+2\theta}-\theta K\log b).
 \end{aligned}}                                                       \tag{7}
$$
Indeed an empty cell with a nonzero list costs at most
$b^\theta\epsilon\le C\beta^2 b^{-1+2\theta}$.
For positive $p$ a zero outgoing list costs at most
$a_* b^{-(1/2-\theta)p-2(p\bmod2)}$ before fixed radii.
This is bounded by $a_* b^{-1+2\theta}$ also for $p=1$.
With a nontrivial list the exponent instead is
$-(1/2-\theta)p-4+2(p\bmod2)+\theta\le-1+2\theta$.
Multiply the resulting one-cell bounds of §1 and use
$1+x\le e^x$. For $S H$ the lower bound uses the unit integral
of the empty coefficient. For $U$ use the integral of (3),
also one. Every normalized contact integral of an ordered
coordinate monomial has magnitude at most one. For degree $2h$
its Pfaffian is that of a compression of $c_b C^{-1}$, with
modulus at most $c_b^h$ by the determinant bound, and odd
degree integrates to zero.

In particular take the **physical spin**, $0<\delta<1/8$,
$N^\delta\le b\le N^{1/4-\delta}$ on the admitted grids.
For the entire signed mass domain of §1,
$$
 0\le\frac{\log\|P\|_r}{v}
   \le\frac{72 b^4}{(1+m)N}+C_r\beta^{C_r} b^{-1+2\theta}
   \longrightarrow0 .                                               \tag{8}
$$
At any fixed $\alpha>0$ the tail $k\ge\alpha v$ costs at most
$\exp(-\alpha\theta v\log b/2)$ eventually, **in original
thermal units**. The counting includes contractions into the
pin at $\chi_b=0$. Restoring the prescribed contact in (3)
or (5) requires the full displayed Gaussian factor, which
is separate from this estimate.

Equation (8) controls the log norm per terminal site and the
large counts. It allows growth of fixed-degree normalized
readings. Neither (8) nor an estimate on a single positive
spatial slice supplies $\Delta<1$ at fixed $n$ in the critical
mass interval. No bound on arbitrary fine-history spectators,
critical tuning, physical operator renormalization or score
change follows here.

[Exact checks](check_wilson_forest_density_dec19.py) cover
ternary composition, the two-root constraint, degree prices
and both Gaussian contacts.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
