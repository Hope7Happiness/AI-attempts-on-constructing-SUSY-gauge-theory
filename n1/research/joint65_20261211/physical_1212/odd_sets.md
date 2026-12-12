# Simultaneous exponential gain for every separated odd Wilson cluster

Li Botao (李博滔), operator. GPT-6 /root. Issues #270 and #16.
Input b269cb361075db617fe1ebf15dbb9d66de2fc45b and the two regimes
and constants in [the signed odd estimate](wilson_band.md).
The following uses its lifted inverse and its integrated exponential
moment, with a different marking polynomial.

Partition the original rows into groups with fermion supports $X_i$,
allowing even as well as odd groups. Choose integer radii $r_i\ge0$
with $r_i+r_j\le\operatorname{dist}(X_i,X_j)$ for different groups.
The same signed estimate (1) holds with $C_1$ replaced by $3C_1$
and the factor $e^{-\kappa d/\beta}$ replaced by
\[
 \exp\left[-\frac{\kappa}{\beta}
     \sum_{i:\,\#\mathrm{rows\ in\ }i\ \mathrm{odd}} r_i\right].           \tag{1}
\]
The cutoff threshold needed for the lifted moment is that for
$u=18 C_1 h_0$. The constants have no dependence on the number
of groups. In particular one may take half the nearest other
support distance, rounded down, at **every** odd group. One
two-group comparison alone would give a single gap.

Attach a site $x$ to label $i$ and height
$h(x)=r_i-\operatorname{dist}(x,X_i)$ when this is positive.
The radii condition gives uniqueness. All other sites have one
common label 0 and height zero. Every original row has fixed label
and height on its support. As in the signed proof, expand the
restoring masses into pairs at single sites. For two rows with
labels $i,j$ and heights $h_i,h_j$ mark their covariance by
$z^{|h_i-h_j|}$ if the labels agree and $z^{h_i+h_j}$ otherwise.
This power counts the number of sets
$\{x:\text{label }i,\ h(x)\ge l\}$, $1\le l\le r_i$, over all
positive labels, which separate the endpoints. Inside each such
set there are the corresponding source rows and an even number
of added mass rows. Every matching crosses each odd cut. Hence
the Pfaffian polynomial is divisible by the power of $z$ in
the sum in (1).

Here is a uniform boundary bound for this marking. Order all
rows by label and then decreasing height. Put $s=\kappa/\beta$,
$z=e^{s+i\theta}$ and denote the common norm on the two factors
of the inverse in [§3](wilson_band.md) by
$L_i=\sqrt{C_3}C_4\rho(H_i)$ for row $i$ (now indexing rows).
For **equal labels** use the height tilt $h$ on all sites and
multiply by phases on both ends. Tensor both factors with the
unit vector of their own label. This supplies the equal-label
part of the upper triangle with those factor bounds, including
the zero label.

For **different labels** use independent signs $\epsilon_j=\pm1$
with equal probabilities for all labels including zero. For each
choice use the tilt $\phi(x)=\epsilon_{\text{label}(x)}h(x)$.
It is 1-Lipschitz: inside one label this follows by the distance
inequality, at two different positive labels by
\[
 h(x)+h(y)\le r_i+r_j-\operatorname{dist}(x,X_i)
                     -\operatorname{dist}(y,X_j)
             \le\operatorname{dist}(x,y).
\]
For an unlabelled site use its distance at least $r_i$ from
$X_i$. The phases are again unitary. Multiply the left factor
by twice the indicator of its label sign being positive, the
right factor by twice the indicator of its label sign being negative.
Take the direct sum over signs with the square roots of the
probabilities in both factors. For different labels the retained
probability is $1/4$, the exponent is exactly the sum of heights,
and the product multiplier before averaging is four. For equal
labels the product is identically zero. Each resulting squared
factor bound is $2 L_i^2$. Adding the first direct summand now
gives squared bound $3 L_i^2$ for the full upper triangle. The CAR
vacuum recursion, maximum modulus and restoration of all marked
pairs in [§4](wilson_band.md) prove (1). There is no absolute
matching count or volume-dependent cost for the random signs.

### A spacetime integral consequence

For $2j$ odd point groups take fixed lattice support radius $l$
about their centers $x_i$. Let $d_i$ be the nearest other center
distance. The choice $r_i=\max(0,\lfloor d_i/2\rfloor-l)$ is
admissible, including at coincident centers. In absolute integrated
readings with compact position tests and $n$ sites per physical
unit, the gain from (1) after the $2j$ position sums with weights
$n^{-4}$ is bounded by
\[
 e^{2j\kappa(l+1)/\beta}\,(2j-1)^{2j} C_K^{2j}
                (\beta/n)^{4j},\qquad 1\le\beta\le n .                      \tag{2}
\]
The constant depends on $\kappa$ and the compact support with the
seam convention of the signed result. Factor out the maximum of
the test, scalar cost and row bounds separately. To prove (2),
bound each $e^{-\kappa d_i/(2\beta)}$ by the sum over choices of
one other center of $e^{-\kappa\operatorname{dist}(x_i,x_k)/(2\beta)}$.
There are at most $(2j-1)^{2j}$ resulting directed graphs. Each
connected component has at least two vertices, hence there are at
most $j$ components. Drop edges to a spanning tree in each, which
increases the bound. Each leaf summation costs
\[
 n^{-4}\left(1+2\sum_{s=1}^\infty e^{-\kappa s/(2\beta)}\right)^4
 =n^{-4}\left(1+\frac2{e^{\kappa/(2\beta)}-1}\right)^4
 \le n^{-4}(1+4\beta/\kappa)^4.
\]
There are at least $j$ leaves summed successively. Each remaining
root costs the quadrature volume of the compact support. This
gives (2). For the current dimension $7/2$ the estimate alone is
insufficient at a collision. No interacting current convergence
or admissible mass root follows from it.
