# Simultaneous Wilson propagation and transport bounds in thermal units

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18, D01 and D02. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Graph insertions (1)–(3)](wilson_graph_insertions_dec12.md)
**1f94e0300c8d8b147e2b91fea940b262348929de**.
[Signed open paths (3)–(6)](wilson_open_paths_dec12.md)
**bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01**.
[Polynomial inverse (2)–(3), §4](wilson_polynomial_inverse_dec12.md)
**ac0672d2f5356ee35085e386657633d7a243f080**.
[Spin characters (1)](wilson_seam_sectors_dec12.md)
**68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744**.
[Exterior estimate (2)–(5)](wilson_exterior_haar_dec12.md)
**cbcf381f653983200e1e6cbaad3e290ab7fb3751**.

## 1. Common estimate

Keep the [graph density variables](wilson_graph_density_dec12.md)
on every large integer torus and any spin $\eta$,
**now dividing by the actual $Z_\eta$**. Use $2h$
ordered unit or smaller site rows at $x_1,\ldots,x_{2h}$
and $k$ ordinary local factors as in the graph insertions
proof. The measure $\nu$ includes both these lists
and keeps all the fundamental products on the $a$
bond-disjoint straight edges of lengths $1\le L_j\le N$.
The polynomials can touch the segments. Let $D$ be the
least total distance for a perfect pairing of the row
sites, zero for no rows. Choose one of these regimes:

1. $0<m_0\le |m|\le1/2592$, with $\beta/\log N$ in a
   compact positive interval. Use the distance of
   the signed open paths proof,
   $(|\log(1+m)|-\delta)\operatorname{dist}_N(x_0,y_0)
     +\zeta\sum_{i\ \mathrm{spatial\ axes}}\operatorname{dist}_N(x_i,y_i)$,
   with its original fixed admissible $\delta,\zeta>0$.
   Here $\operatorname{dist}_N$ is cyclic distance.
2. $\beta=4\log N/K$ at fixed $K>0$,
   $-b/\beta\le m\le1$ for fixed $0<b<b_{\rm pole}$.
   Use graph distance times $c_0/\beta$.
3. $m\ge1$ with no upper bound, with $\beta/\log N$
   in a compact positive interval. Use graph distance
   times a fixed $c_0>0$.

The positive $c_0$ in cases 2 and 3 can depend on the
regime constants. For any $\epsilon>0$ and appropriate
fixed $C,c,A>0$, write $r$ for the number of segments
shorter than $A\beta$. For all degrees and all locations,

$$
 \boxed{\begin{aligned}
  |\nu(1)| &\le 4 C^{2h} e^{\epsilon k-D},\\
  \left\|\frac{d\nu}{dW}-\nu(1)\right\|_\infty
   &\le 4 C^{2h}e^{\epsilon k-D}
    \left[(C\beta^6)^r
       \prod_{j:\ L_j\ge A\beta}(1+C e^{-c L_j/\beta})-1\right].
 \end{aligned}}                                                      \tag{1}
$$

Here $dW$ is product Haar and the bound is for the
continuous density. The constants for the first
regime need not stay bounded as $m_0$ decreases.
In particular (1) covers the [lower and heavy upper
Wilson search values](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/d65fb0c241e1230ee64617846ee531ca4fd7ebfd/n1/milestones/catalog.md#L3090-L3094)
for sufficiently large periods. It does not cover
all intermediate masses.

## 2. Fixed nonzero signed masses

Let $l_j$ be the Fourier label on segment $j$,
$d_j=l_j+1$ its dimension. Write $B(l)$ for the
following nonnegative factor, equal to one at
the trivial list,

$$
 B(l)=
 \prod_{j:\ l_j>0,\ L_j<A\beta} C d_j^2 e^{-c l_j/\beta}
 \prod_{j:\ l_j>0,\ L_j\ge A\beta} e^{-c l_j L_j/\beta}.
$$

The Fourier entry bound (4) of the graph density
proof, as extended by (1) of the graph insertions
proof, gives $B(l)$ times the scalar and row price
there in $Z_4$ units. Use it **after** the open path
expansion, so its row price applies only to internal
insertions. Here is the complete accounting.

At fixed links use (3) of the signed open paths proof
for the original source minor. It separates the open
paths joining prescribed coordinate rows from closed
cycles. For a system with $j$ internal canonical pairs
its remaining Pfaffian is the original signed integral
with factors
$1-i q_{x(p)}\lambda_{p1}\lambda_{p2}$ on just those
pairs $p$, by [the restoration (8)](wilson_spin_winding_dec12.md).
Keep the Fourier entries and all other scalar factors
in this integral. Choose
$q_x=T(q'_x/T)^8$ by §4 of the polynomial inverse
proof. The **external** $q_x$ from an internal
pair in the open matching supplies eight distinguished
factors times $T$. Their multiplicity at a site is
at most 48 by pair disjointness. The **additional**
$q_x$ inside the displayed restoration can cost one
ordinary factor times $T$.

Use the graph estimate with parameter at most
$\min(\epsilon,\log 2)$. For each internal pair
the price, before the inverse edge weights, is at
most

$$
          2^8 T\beta^{-2}(1+2 T C^2\beta)
                         \le C'/\beta .                              \tag{2}
$$

Indeed the two site rows are paid only when the
second term of the restoration is used. The original
external rows are already endpoints of open paths.
The factor $B(l)$ occurs once for the entire system.
Every inverse polynomial costs at most twice its
supremum as required in (3) of the polynomial
inverse proof. The constants for the combined
polynomial class are fixed before summing paths.

For each prescribed starting slot the sum over
all terminal slots and inverse terms with their step
weights is at most $C_1$ by that same row estimate.
A transition to an internal pair forces the next
slot. The product of the weights on the complete
system is at least $e^D$ by the periodic triangle
inequality. The cost per open path therefore sums to

$$
             C_1\sum_{\substack{j\ge0\\\mathrm{internal\ pairs}}}
                       (C_1 C'/\beta)^j\le 2 C_1
$$

eventually. As in the signed open paths proof,
discard repeated external coordinates only when
their complete coefficient is identically zero.
Choose the first unused external slot for the
next start. All choices of unused terminal slots
are included in the row sum. Pair restrictions are
dropped only in the numerical majorant after (2).
The fixed-cutoff series can be integrated termwise
by the uniform absolute inverse expansion and
finite restoration. Allow $\sqrt{12}$ per external
row for the coordinate expansion. This yields
$C^{2h}e^{\epsilon k-D} B(l)$ in $Z_4$ units.
Use $Z_4/Z_\eta\le2$ from the spin comparison for
the original denominator. The bound has no factor counting
Wick matchings.

## 3. Through zero and out to unbounded positive mass

In regime 2 the [single-minor bound](wilson_seam_sectors_dec12.md)
with unit site rows applies against the entire unit
scalar product, including any Fourier entry. Thus
each coefficient is at most $4 C^{2h} e^{-2D}$ by
taking $2c_0$ at most the rate there. Independently
use the exterior proof up to (4) and the angular
change **without** the minimum length cutoff at (5).
At shift $i\kappa/\beta$ each additional ordinary
polynomial is bounded by $1+C/\beta$, even if it uses
a shifted link, by §3 of the graph insertions proof.
The deformed fermion bound is unchanged. Keeping
the angular resolution dimensions gives

$$
     2 C^{2h}e^{\epsilon k}
       \prod_{j:\ l_j>0} d_j e^{-c_1 l_j L_j/\beta}.                  \tag{3}
$$

For regime 3 write $D_m=(m+4)1-Q$ from the
[original Wilson stencil (2)](../stage30_20261124/wilson/ward/current_and_ward.md).
The two projected shifts per direction together form
one unitary by the two orthogonal spin projections.
Thus $\|Q\|\le4$, and $\|D_m^{-1}\|\le1/m\le1$.
The oriented vacuum is positive by hopping
interpolation on this whole interval. Mark each
hop in the inverse,

$$
           [(m+4)1-zQ]^{-1}C^{-1}
           =\frac1{m+4}
            \sum_{\substack{j\ge0\\\mathrm{geometric\ series}}}
                     (z Q/(m+4))^j C^{-1}.
$$

This is skew by the charge transpose identity,
and has norm at most two for $|z|\le9/8$.
Every Wick matching pays at least the total
unweighted pairing distance in its exponent.
Applying the maximum modulus principle after
dividing out this power and the Gram bound on
the circle gives $2^h e^{-2D}$ for
$2c_0\le\log(9/8)$. Integrate with the original
positive vacuum probability.

For (3) at $m\ge1$ use (2) of the exterior proof
with no scalar lift. If $L$ counts the shifted bonds,
then $\|D_m^{-1}\Delta\|\le C|\tau|$ and its
rank is at most $24L$. The linear derivative
in the log determinant again has zero real part
after multiplying by $i\tau$. The quadratic and
higher trace cost is at most $C L\tau^2$ and
$\|(D_m+\Delta)^{-1}\|\le2$ at the chosen shift
for large $N$, uniformly in $m$. Indeed both
variations in (2) there involve just hopping terms.
The plaquette and scalar shifts are the same,
so (3) holds uniformly, including arbitrarily
large bare masses.

Take the geometric mean of (3) and the respective
pairing bound. For a short segment $L_j\ge1$ and
$\sqrt{d_j}\le d_j^2$. For a long one absorb
$\tfrac12\log d_j\le l_j/2$ into half the remaining
gain by taking $A$ large. The resulting factor is
bounded by $B(l)$ with new constants. In all three
regimes, summing the nontrivial Fourier coefficients
with the $d_j^3$ charges of §4 of the graph proof
gives (1).

## 4. Consequences for gauge dressing

Any bounded Borel function of the full graph, of
modulus at most one, may be read against (1).
One may work at **every prescribed** $W$ with the
same bound on the undivided density in thermal
units. When the bracket in (1) is below $1/8$,
the actual vacuum density at $W$ is at least
$1/2$ by $h=k=0$. Thus dividing by it costs at
most two. This distinction matters for short
segments. They need no pointwise denominator
for an integrated reading.

For instance, a finite product of the original
[S, T and probe fields](../joint65_20261211/wilson_ward_spectrum_dec12.md)
on $2h$ sites has a finite coordinate expansion into
the indicated rows and local polynomials. The
clovers have bounded coefficients on compact links.
For fields divided by $g$, include the exact factor
$(\sqrt\beta/2)^{2h}$, before any smearing, physical
powers of the spacing or differences. At
$m=-1/2592$ with two such fields at cyclic time
distance $t$, the variation of their graph measure
is at most

$$
        C\beta e^{-(|\log(1-1/2592)|-\delta)t}
            (C\beta^6)^r\prod_{j:\ L_j\ge A\beta}
                                      (1+C e^{-c L_j/\beta}).
$$

The number of terms and powers from a sheet sum
or a physical scaling must still be charged.
[Finite checks](check_wilson_graph_propagation_dec12.py)
test the path weights, power of the scalar shift,
spin projections and unbounded positive-mass bound.
The estimate supplies no sign of the two-history
Ward determinant and no critical-domain inclusion.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
