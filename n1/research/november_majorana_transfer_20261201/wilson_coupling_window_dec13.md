# Signed Wilson decay and a necessary interval between the coupling and its square

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**2e304602a1040db9a389b5f5fcf8d2ed04d8318c**.

## 1. All spin seams

Use [cell products (1)–(6)](wilson_cell_products_dec13.md)
**8dfaf79ef9b0e65b99dea3205520067e48aa2237**,
[the sparse potential (1)–(5)](wilson_sparse_potential_dec13.md)
**5ec1aa45740b587e1ddde83dc6e5ea7623a6612b**
and [the logarithmic window (1)–(4)](wilson_logarithmic_window_dec13.md)
**e2b27e0d75347be7025f9b218280ba0e0b5cf496**.
Keep the original signed Wilson–Majorana integral $I^\eta$
with periodic gauge links, negative exponent and division
by $\operatorname{Pf}(C)$. For the sixteen real spin choices
put $Z_\eta=I^\eta[1]$, with $Z_4$ all antiperiodic.
The physical thermal choice has only temporal antiperiodicity.
Keep $N$ any sufficiently large integer, $V=N^4$ and
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval. For fixed $0<\xi<1/2$, $\delta>0$ and a
sufficiently large fixed $C_*$ take

$$
     C_*/\sqrt\beta\le u=|m|\le1/2592,\qquad E_*=|\log(1+m)| .
$$

Use $d,L$ from cell products (1). Let $P$ consist of
$k$ ordinary factors and $p$ transport entries of total
length $\Lambda$ there, with $R$ as in §2. For $2h$
deterministic rows $r_i$ of arbitrary support use $D$
for the minimum, over their matchings, of the sum of
distances between the paired supports. Distances use
the minimum over sites of maximum cyclic coordinate
distance. Set $D=0$ on the empty list and omit zero
rows. Then for each fixed $h$,

$$
 \boxed{\begin{aligned}
     0\le1-Z_\eta/Z_4&\le e^{-(1-\xi)E_*N},\\
     \frac1{Z_\eta}
     \left| I^\eta\left[P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
       &\le C_{h,\xi} u^{-h}
          e^{\delta k+C(p+\Lambda/L)-(1-\xi)E_* D}
                           \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                       \tag{1}
$$

Here $\lambda(r_i)$ is evaluation of the Majorana field
on the row, in the indicated order. The block estimate
includes the polynomial row extension of logarithmic
window §1 with the Euclidean norms and supports of the
fixed coefficient lists. At arbitrary $h$ on one-site
deterministic rows replace $C_{h,\xi}u^{-h}$ by
$2(Cu^{-5})^h$ and $1-\xi$ in the second line by
$1/200000$. In that case $C_*$ is independent of $h$.

## 2. Checking all factors of the restoration

Take $\sigma=\xi/16$ and fixed $A\ge\max(10^8,1000/\sigma)$.
Use the sparse potential $q$, with $R,S,w$ of its §4.
In this section write $D_0$ for the constant called $D$
in its test (1) and in cell products (2), separate
from the matching distance. Choose it as specified below.
For the skew matrix $B^\eta(t)$ at auxiliary $t\ge0$ use
the inverse expansion in residuals $1-Q_S B^\eta(t)$
followed by $Q_S$. We have

$$
 \begin{aligned}
   R&\le C_A\sqrt\beta\log\beta,\qquad w\le S<R,\qquad
   R/S\le C,\qquad w^4\le\beta^2,\\
   C(S+1)^4&\le\beta^3,\qquad uL\longrightarrow\infty .
 \end{aligned}
$$

Thus the expansion converges absolutely at every field
by the all-field residual row bound. The link dependence
of $q$ has no spin seam and does not change the short
lift of any step. We check the enlarged list for
cell products (3).

* Divide the residual and inverse entries for
  $0\le t\le\beta^2$ by the ordinary or selected bounds
  in the table of sparse potential §4. Use the selected
  inverse also for a direct block element. Record radius
  $3R$ and all the face and box sets there. The global
  bound after division is at most $\beta^{C_A}$ since
  $e^{E_*(S+1)}\le C\beta^A$. The dilation expansion
  there and the column expansion of logarithmic window
  §3 have absolute coefficient sum bounded by a fixed
  power of $\beta$ with at most four ordinary entries
  per term. For $t>\beta^2$ use the onsite and range-one
  entries divided by $1/t$ and $16/t$ as ordinary factors.
* Divide $q_x$ by $\beta^{-30A}$. The result is a
  selected factor with its **own** cube of radius four
  or $\ell+4$, $\ell=\lceil(\log\beta)^{1/4}\rceil$.
  Its expansion has the single ordinary polynomial
  $q_x$ with coefficient $\beta^{30A}$. The witnesses
  are exactly the tests at $x$, with no tests copied
  to the other sites of its box. The unrestricted and
  good bounds and the overlap for twelve occurrences
  per site follow from sparse potential §1.

Use the exact identities of
[restoration (3)–(8)](wilson_onsite_propagation_dec13.md)
**53926e898560127caa892216830ed95bde90a012**.
In the onsite charge basis there are six ordered pairs.
The factor $1+\mathrm i q_x\lambda_1\lambda_2$ undoes
the shift on a pair. For an open collection, sum the
closed cycles off its occupied pairs, retaining all
possible initial choices even at the external labels.
For a change of spin, expand the changed seam on each
cycle as one plus its difference from one, summing
the unmarked cycles. In either case return the remaining
shifted vacuum to the original integral with
$1-\mathrm i q_x\lambda_1\lambda_2$ on the occupied
pairs. They are distinct before numerical majorization,
hence there are at most twelve potential factors per
site. There is no volume product of such factors on
unvisited sites.

On the $h$ open paths, or on one winding path for
a vacuum difference, use
[the level selection (3)–(5)](wilson_sparse_steps_dec13.md)
**8e9b8457282a10ec6795b38ef5b9d98c61f2236e**.
In a lift reaching the required distance $d_*\le N$
choose the residual steps among the first arrivals
at levels $j(S+1)$, up to two more residuals and the
last $Q_S$. The level starts lie in the intervals
of length $S+1$ preceding their respective levels.
Their cubes have overlap $C(1+R/(S+1))$ per path,
even projected to the circle. Nonfinal $Q_S$ and
selected residuals receive distance $S+1$, the last
$Q_S$ its actual distance. These cover $d_*$ by the
triangle inequality if all residuals were selected.
Otherwise for $b'$ inverse sequences the number
of full charges is at least
$\lfloor d_* /(S+1)\rfloor-b'+2+b'-1$.
Use no selected matrix steps in the arbitrary-degree
open bound.

The total overlap, all degree powers, and the powers
bounding witness counts and coefficients can thus be
fixed before $D_0$. Choose $D_0$ by cell products §4,
then choose $C_*$ by sparse potential §2 and so that
$u\ge d^{-2}$ eventually, e.g. require $C_*\ge4/c_0^2$
for the $c_0$ of cell products. All growth bounds
above still hold. One application of cell products (3)
to the entire term with $k'$ new divided factors and
$h'$ additional site rows costs in $Z_4$ units at most

$$
       e^{\delta k+C(p+\Lambda/L)} 2^{k'} (C\sqrt\beta)^{h'}.         \tag{2}
$$

## 3. Winding and open paths

With $\tau=1-8\sigma$ and the charged distances above
use rate $\tau E_*$ on selected paths. On ordinary paths
use $E_*/200000$ on actual displacements. As in
logarithmic window §4, after (2) the sum over the next
coordinate of a weighted residual is at most

$$
        C\beta^3(\beta^{-5\sigma A}+\beta^{-3A/200000})
                                                \le\beta^{-100}.
$$

This includes both labels if the choice is made after
the walk. Each nonfinal inverse summed over its ends
costs at most $\beta^{2A}$, followed by an internal
join and possible restoration costing at most
$2\beta^{-30A}(1+2\beta^{-30A}C^2\beta)\le4\beta^{-30A}$.
A final inverse at fixed ends costs $C_\sigma/u$.
Between unit block columns on sets of radius $w$,
keep the direct $Q_S$ element intact. Every remaining
term gains a residual or internal join, absorbing
the coordinate cost $Cw^4$. This proves the same
weighted block bound, with $d_*$ the distance between
the actual supports.

For the closed comparison use the integral of the
shifted logarithmic derivative and the marked cycles
of restoration (3)–(5). Every term after subtracting
the unmodified vacuum has a winding path, with
$d_*=N$. A trace costs $C V\beta^{2A+2}$ before
removing its weight on $0\le t\le\beta^2$, and
$C V/t^2$ above since a winding requires a residual.
A marked cycle with $j$ pairs costs
$24V(C\beta^{-28A})^j$. The trace series and ordered
disjoint cycles both have the list factorial in
the denominator. Selecting one winding path gives

$$
  \frac{|Z_\eta-Z_4|}{Z_4}
     \le C V\beta^{3A}e^{-\tau E_*N}
              \exp(C V\beta^{3A}e^{-E_*N/200000})
     \le e^{-(1-\xi)E_*N}.
$$

Indeed $E_*N/\log N\to\infty$ uniformly in this range.
Reality of the original orientation and $|Z_\eta|\le Z_4$
by reflection now give the first line of (1).
In particular $Z_\eta>0$ and $Z_4/Z_\eta\le2$ eventually.

For the second line, partition the row supports by boxes
of $w$ or $w+1$ sites on each axis. After removing rate
$(1-\xi)E_*$, each edge has remaining box kernel
bounded by $e^{-\xi E_* d(X,Y)/2}$ for boxes $X,Y$.
Its row and column sums are bounded by $C_\xi$ since
$E_*w\ge1/2$. Cauchy–Schwarz on each edge and the
$(2h)!/(2^h h!)$ matchings give (1) after division.
For arbitrary degree at one site per row expand into
coordinates and discard repetitions by alternation.
Sum from the first unused coordinate to every remaining
end using the ordinary inverse row sum $Cu^{-5}$ as
in restoration (8). The end determines the next matched
label, avoiding the factorial. No inverse of the original
unshifted matrix was used.

## 4. A necessary interval for the physical odd signals

Use the thermal odd probability $p_-$ and full electric
and magnetic clover–gluino matrix $M(t)$ of
[the physical threshold (1)–(3)](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
Here $t$ is the actual separation, $4\le t\le N/2$.
The parity identity and (1) with the two time signs
give $p_-\le e^{-(1-\xi)E_*N}$ eventually in the
mass range of §1. Indeed each partition in $Z_4$
units lies between $1-e^{-(1-\xi)E_*N}$ and one,
and $2p_-=1-Z_{\rm periodic}/Z_{\rm thermal}$.
The clover rows with spatial profile $N^{-3/2}$
and division by $g$ have fixed polynomial coefficients
with fixed-list norms at most $C/g$. Thus

$$
        \|M(t)\|\le C_\xi g^{-2}u^{-1}e^{-(1-\xi)E_*t}.               \tag{3}
$$

Use (1) with $h=1$ for the two sheets in both
placements. A fixed shift of an endpoint by at most
two sites changes only the constant. For an odd bounded
slice operator $B$ use the alternative upper bound
$2\|B\|^2p_-^{t/N}$ on its thermal two-point reading
by parity trace Hölder.

Now take any sequence in the **whole** cap satisfying
one of the following hypotheses.

* $-\log p_-=o(Ng^2)$.
* $t g^2/\log N\to\infty$ and $\|M(t)\|\ge e^{-o(tg^2)}$.
* The same times and lower bound for the thermal
  two-point reading of an odd $B$ of polynomially
  bounded norm in $N$.

For the positive magnitude $\alpha_*=2G_0+4I_W$ of
the original one-loop coefficient use
[one-loop exclusion (1)–(3)](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
For every $0<c<\alpha_*$ one necessarily has eventually

$$
                  \boxed{\displaystyle
                c g^2\le -m<C_* g/2 .}                               \tag{4}
$$

The lower inequality follows from the cited exclusion.
For the upper, a violating subsequence satisfies §1
since $g/2=1/\sqrt\beta$. Use $\xi=1/4$ and
$E_*\ge u/2$. In each of the three cases the exponential
cost at scale $g$ contradicts the stated lower bound
at scale $g^2$. The same upper restriction on $|m|$
alone holds already for $-\log p_-=o(Ng)$ or for
a separated odd reading with negative log modulus
$o(Ng)$, polynomial term and coefficient budgets
including row norms, fixed degrees and factor counts,
two odd groups at distance at least $\rho N$ with
fixed $\rho>0$ and $\Lambda=O(N)$. Indeed a cross edge
is required and $1/L=o(g)$. In the latter case use
the constants for its own fixed lists.

In particular take $\beta=4\log N$, $3\mid N$ and
the physical $t=N/3$. The interval (4) is a necessary
condition on light signals. Neither an admissible
zero of the full Ward quotient nor its sign is
deduced from absolute upper bounds on its readings.
No positive signal hypothesis in (4) is asserted
for the putative critical sequence.

[Exact checks](check_wilson_coupling_window_dec13.py)
test overlap, restoration charges, winding and spin
normalization, and the two mass scales.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
