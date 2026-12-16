# Signed propagation past the inverse cube root and the Wilson mass interval

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**922fc36c9d7f77184b94d47245dd294c1da19fea**.

## 1. Two ranges

Use the [signed propagation problem §§1–2](wilson_deeper_propagation_dec13.md)
**d9906e3a7afa5788e8807e6c9afec55beefe91f6**.
Take $N$ any sufficiently large integer, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval. Let $I^\eta$ be the periodic gauge
integral with the full adjoint Wilson–Majorana field
in spin signs $\eta$, negative exponent and divisor
$\operatorname{Pf}(C)$ with the original charge $C$.
Write $Z_\eta=I^\eta[1]$, $Z_4$ for all antiperiodic,
$Z_1$ for antiperiodicity in time alone. Put

$$
    u=|m|\le1/2592,\qquad E_*=|\log(1+m)|,\qquad
    \ell=1+\log\beta,\qquad s=u\beta^{-1-1/2000}.
$$

For a sufficiently large fixed $a_*$ we prove for
**all sixteen signs**, including fully periodic,

$$
 \boxed{\displaystyle
 u\ge a_*\beta^{-667/2000}\ell^{11/3}
 \quad\Longrightarrow\quad
 0\le 1-Z_\eta/Z_4\le e^{-E_*N/400000}.}                             \tag{1}
$$

There is also a stronger decay estimate for fixed
$a,\epsilon,\delta>0$, $0<\xi<1/2$, in the range

$$
        u\ge a\beta^{-667/2000}\ell^{16/3+\epsilon},\qquad
        L=\lfloor\ell^{4+\epsilon/2}/u\rfloor .                      \tag{2}
$$

Take the $k$ ordinary bounded polynomial factors of
[nested cuts §1](wilson_nested_cuts_dec13.md)
**05f36235fcc169c28191e916c1b0561a36ad7ef3**
with maximum step degree $R$ below and $p$ bounded-dimension
unitary transport entries of total length $\Lambda$.
Write $P$ for their product. For $2h$ ordered deterministic
site or extended rows $r_i$ let $D$ be the least sum
of paired support distances over all matchings, using
minimum distance of sets and maximum cyclic coordinate
distance on sites. Take $D=0$ at $h=0$ and omit the
trivial case of zero rows. For fixed $h$, with full
lattice Euclidean norms,

$$
 \boxed{\begin{aligned}
 0\le1-Z_\eta/Z_4&\le e^{-(1-\xi)E_*N},\\
 \frac1{Z_\eta}\left|I^\eta\!\left[
      P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
 &\le C_{h,\xi}u^{-h}
 e^{\delta k+C(p+\Lambda/L)-(1-\xi)E_*D}
                         \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                      \tag{3}
$$

This includes the fixed-cube row extension and, with
its own powers and rate, the arbitrary-degree site
bound in [restoration (8) and §4](wilson_onsite_propagation_dec13.md)
**53926e898560127caa892216830ed95bde90a012**.
In particular every fixed lower bound $a\beta^{-1/3}$
lies in (2) eventually, with no logarithmic factor
needed at the old exponent.

## 2. A separated choice of the next two bands

Use [local decay (1)–(3)](wilson_local_decay_dec13.md)
**9503ad0516d3606191ee553e491ab849872e0a47**
with $\alpha=667/2000=(1+1/2000)/3<3/8$ and
$\nu=1/2-\alpha>0$. Its constant in the mass lower
bound can be one eventually, independently of $a_*$.
For (3) take $\sigma=\xi/16$ and for (1) fix
$\sigma=1/64$. Choose $A\ge\max(10^8,1000/\sigma)$.
Keep its site potential $q_x$, inverse approximation
$Q_S$, residual $1-Q_S B^\eta(t)$ at height $t$,
and its exact $w,S,R$, with

$$
 w=\lceil1/u\rceil,\quad S=\lceil A\log\beta/E_*\rceil,\quad
 w\le S<R\le C_A\ell/u,\quad R/S\le C_A .
$$

For $0\le t\le\beta^2$ divide each additional scalar
by its assigned price in [the step table §1](wilson_sparse_steps_dec13.md)
**8e9b8457282a10ec6795b38ef5b9d98c61f2236e**.
This includes ordinary and selected inverse and residual
elements and potentials, the latter divided by
$\beta^{-30A}$. Impose the table's fixed overlap on
selected cubes of radius $3R$ and fixed multiplicity
on potential centers. For $t>\beta^2$ use the separate
prices $1/t,16/t$ there. Let $k'$ count additional
scalars. We change the way the mirror in each single
reflection is chosen in §3.1 of the signed propagation
problem. The resulting expected log price per initial
ordinary degree-$d$ factor is at most

$$
                         C d\ell^3/N .                              \tag{4}
$$

For an intact divided matrix element use $R$ in place
of $d$. The constants are independent of the lengths
of the lists.

As in nested cuts §2, record the support of a degree-$d$
factor by a cube of radius $rd+r_0$ about its start
for fixed hop and link radii $r,r_0$. Let $j_0$ be
the least nonnegative integer with $2^{j_0}\ge R$.
Choose a fixed integer $B_0>10(r+r_0+1)$ and set

$$
                W_j=B_0(j+1)2^j,\qquad 0\le j\le j_0 .
$$

Start with a uniformly translated band of $W_{j_0}$
consecutive possible first mirror midpoints on the
circle. Its size is $O(R\ell)=o(N)$. Pair each
midpoint with its translate by $N/2$ on the continuous
circle, keeping the shared slice for odd $N$.
At level $j>0$ the next band is either the first or
the last $W_{j-1}$ positions, with equal probability.
Choose these independent bits **after** the current
expansion and maximization. At level zero take a
uniform singleton in the remaining band. Every level
including the singleton has uniform translation
marginal by the first draw. The discarded middle
positions at a given step introduce no bias in the
final mirror.

Each ordinary initial label enters at the smallest
$j$ with $2^j\ge d$, fixed at the beginning of the
reflection. For an intact divided matrix use $j_0$.
A positive-level test succeeds if a possible mirror
meets the recorded cube. A miss leaves the whole
occurrence intact until gluing. On a hit split a
degree $d>1$ by the binary Chebyshev expansion of
nested cuts (2), with log price $C\log(2+d)$.
A term has at most two factors of degrees at most
$\lceil d/2\rceil\le2^{j-1}$ and total degree at most
$d$. Their cubes are contained in the parent. Carry
a degree-one child unchanged. For a hit on an intact
step first expand as in local decay §5 at log cost
$C_A\ell$, including the division. There are at most
four constituents of degree at most $R$, allowing
the two fixed-cube polynomial endpoint columns. They
fit in the original radius-$3R$ cube by range two,
$w/R\to0$ and $S<R$. Split each immediately at this
level, so at most eight children arise on the first
hit only.

Maximize the modulus of the **uncut** integral after
charging the absolute coefficient sum, keeping all
waiting labels and missed labels unchanged. This
holds by linearity even when the link variables
overlap, as in §3.1 of the signed propagation problem.
The first test of an initial label thus has its
unconditional band marginal, with probability at most
$C d(1+\log(2d))/N$ of a hit, or $C R\ell/N$ for an
intact step. At level zero only test the actual
singleton. Resolve degree-one hits there by the
elementary Haar expansion and the two-half inequality
of nested cuts §2, including the fixed cost
$30A\log\beta$ of the potential division on a hit.

For each child of an expanded occurrence, condition
on the expansion just chosen. In the current band
its possible hits lie in an interval of diameter
at most $2r2^{j-1}+2r_0+2$. Indeed the opposite
mirror families are separated by $N/2$, so at most
one family can reach that child in a lift of the band.
But

$$
 W_j-2W_{j-1}=B_0 2^j>2r2^{j-1}+2r_0+2 .
$$

Hence each child can meet **at most one** of the two
next bands. This is also an upper bound if only the
singleton in the chosen next band is tested. The
conditional mean number of successful children is
at most one per success, or at most four at the first
intact expansion. The estimate sums over children
without an independence assumption. There are at
most $1+j_0\le C\ell$ generations and each success
costs at most $C_A\ell$. Multiplication by the first
hit probability proves (4). In particular the
factor $1+C'/M$ of the sliding choice at branching
number $M$ is no longer needed.

## 3. Terminal law and the two costs

Let $L\ge3R$ be an integer bounded by $\beta^{3/8}$.
Apply $\lceil N/L\rceil$ independent translated
reflections per axis with the gluing of
[random reflections §§3–4](wilson_random_reflections_dec12.md)
**18bf06f1fc5107f8d4afac954b0e5d38fa4f3ac8**.
Only the final pair of mirrors in §2 is glued,
maximizing the product of norms before the fair side.
Use the counting argument of §3.2 of the signed
propagation problem. In detail, charge an ordinary
occurrence its degree, an intact divided step $4R$
and an elementary entry the reciprocal of the maximum
number of links in a degree-one expansion. This total
cannot increase in conditional mean. The splits
preserve the bound before gluing. The fair side gives
mean multiplicity one also on bisected elementary
links by the auxiliary Haar maximization of nested
cuts §2. Their further log cost is $C\ell$ with
probability at most $2/N$ per occurrence per reflection.
Thus (4) costs at most $C(k+k')R\ell^3/L$ in total.

For $h'$ additional ordered unit site rows, the mean
terminal row count is $h'$ and the mean log cost of
basis changes is $Ch'$. Paths cost $C\Lambda/L$ in
the mean log. The final list is nonempty with probability
at most
$C(k+k'+h'+p+\Lambda/L)L^4/V$.
Indeed the final mirrors and choices of side have
the independent uniform laws of that argument.
Every surviving copy projects into its initial
footprint. The mean folded arc length is bounded by
$8+32L$ per axis and paths are covered by at most
$C(p+\Lambda/L)$ cubes of radius $O(L)$. The axes
are independent and the other initial cubes have
radius $O(L)$. This estimate is valid even if the
right side exceeds one.

At the four-antiperiodic seam use the positive
probability $\mathbb P_{+u}^{(4)}$ from
[centered pressure (1)](wilson_centered_pressure_dec15.md)
**88cd917fe9151d13faf73451932b27a0f8c062fe**
at **51bb728a7ab6223411ea4acb9fc8b366ed772037**.
Its lower bound on $u$ holds in the two ranges.
The joint face estimate (2) of the signed propagation
problem extends to this range. The proof discards
indicators meeting a mirror in the positive law and
reflects the remainder. For $j$ distinct faces it
retains at least $j/2$ in mean with probability at
most $C j/V$ of a nonempty final list. The terminal
cost for $j'>0$ at deficit threshold $\lambda$ is
bounded in the logarithm by

$$
      6V\log((8+u)/u)+9V\log 2-\beta\lambda j'/2 .
$$

The only mass requirement here is $\log(1/u)\le C\ell$.
Thus the joint probability is at most
$\exp(Cj\ell-\beta\lambda j/4)$. In particular,
at $\lambda=\beta^{-1+\nu}$, any list of $j$ bad
selected cubes has probability at most $e^{-c j\beta^\nu}$,
and likewise for potential cubes. Bounded overlap
gives $c j$ disjoint equal cubes by greedy selection
and the face choices cost at most $(C R^4)^j$. These
multiplicity conditions persist on the intact copies,
which miss the mirrors. Here $R\le\beta^{3/8}$ suffices.

For a nonempty terminal word pay $\sqrt\beta$ per
site row by [the complementary skew bound §2](wilson_signed_marks_dec12.md)
**18f53ebb511168a3489498d9f172d093ce5d0adc**.
In units of the actual $Z_4$ the remaining floor product
has second moment at most $e^{CVs}$ under the positive
law, including its density conversion. Apply Hölder
with exponents $2,4,4$ to it, the intact selected
factors and intact divided potentials. The last two
fourth moments for counts $j,j'$ are bounded by

$$
 (1+\beta^{4C_A}e^{-c\beta^\nu})^j,\qquad
 (\beta^{-40A}+\beta^{120A} e^{-c\beta^\nu})^{j'}\le1
$$

by expansion over the bad sublists, as in the step
table §2. Other normalized entries cost at most one.
The terminal word when empty costs exactly one.
Taking mean logs gives the following upper bound
on the log modulus of the integral with **divided**
factors, in $Z_4$ units,

$$
 \begin{aligned}
 &C(k+k') R\ell^3/L + C\Lambda/L+Ch'+
                      \tfrac12 h'\log\beta+o(1)k'\\
 &\hspace{22mm}{}+C(k+k'+h'+p+\Lambda/L)sL^4 .                       \tag{5}
 \end{aligned}
$$

The small term is uniform in list lengths. It uses
mean intact count at most $k'$. All constants in
(5) are independent of the choice of $L$ in its range.

## 4. Propagation with fixed-degree rows

With (2), $3R\le L\le\beta^{3/8}$ eventually. Indeed
$\alpha<3/8$ and $uL$ grows. Moreover

$$
  R\ell^3/L\le C_A\ell^{-\epsilon/2},\qquad
  sL^4\le\beta^{-1-1/2000}u^{-3}\ell^{16+2\epsilon}
                   \le a^{-3}\ell^{-\epsilon}.
$$

Thus (5) gives the step table (1) with the present
$L$ and $R$, at cost
$e^{\delta k+C(p+\Lambda/L)}(C\sqrt\beta)^{h'}2^{k'}$.
We detail how this suffices in the new range.
The selected steps of §3 there are the residual
first passages of levels spaced by $S+1$ along
a lifted path, up to two further residuals and
the final inverse step. Their overlap bound is
$C(1+R/(S+1))$ per path. Charge $S+1$ for the
selected residuals and nonfinal inverse steps and
the actual distance for the final inverse step.
If a residual remains unselected, for target distance
$d_*\le N$ and $b$ inverse sequences at least
$\lfloor d_* /(S+1)\rfloor-b+2+b-1$ steps are charged
the full amount. Otherwise use the triangle inequality.
Thus the assigned length covers $d_*$.

Use $\tau=1-8\sigma$ on these lengths and
$\gamma_{\rm ord}=1/200000$ on ordinary distances,
multiplying each rate by $E_*$. A weighted residual
costs $C\beta^{-5\sigma A}$ per end on selection and
$C\beta^{-3A/200000}$ otherwise by $e^{E_*(S+1)}\le
C\beta^A$. There are at most $C(S+1)^4\le\beta^3$
ends. Their sum including both choices is at most
$\beta^{-100}$. The weighted inverse step summed over
ends costs at most $\beta^{2A}$, a final step at fixed
ends at most $C_\sigma/u$. A joined site pair costs
at most $4\beta^{-30A}$ including its possible reinsertion
since $1+2\beta^{-30A}C^2\beta\le2$. Therefore at
fixed ends the weighted sum through $b-1$ pairs is
at most $(C_\sigma/u)(C\beta^{-28A})^{b-1}$. An
endpoint expansion costs $Cw^4\le C\beta^2$ and
is used only with an internal pair or a residual.
The direct two-block term keeps the full element
bound $C_\sigma/u$ after weighting. At $t>\beta^2$
a nontrivial inverse row with a residual costs $C/t^2$.

Apply the fixed-link polynomial identities (3), (4),
(6) of restoration, including the factors
$1-\mathrm i q_x\lambda_1\lambda_2$ on each visited
ordered onsite pair in the original exponent.
Every pair is eligible before contraction with
external rows. Disjoint marked pairs have at most
two potentials each, hence at most twelve per site.
Apply (5) before dropping any disjointness constraint
in numerical majorants. No inverse of the unshifted
matrix is used. The seam difference from one selected
winding and the exponential series for other windings
in $Z_4$ units is bounded by

$$
 CV\beta^{3A}e^{-\tau E_*N}
      \exp(CV\beta^{3A} e^{-\gamma_{\rm ord} E_*N})
                         \le e^{-(1-\xi)E_*N}.
$$

Indeed $\tau=1-\xi/2$ and $E_*N/\log N\to\infty$.
Reality and the empty reflection bound $|Z_\eta|\le Z_4$
give the seam assertion in (3). For the open terms
use the fixed number of matchings and the box sum
in restoration §3. Its remaining kernel at rate
$\xi E_*/2$ has bounded row and column sums since
$E_* w\ge1/2$ and $w^2<N$. Cauchy–Schwarz on the
box restrictions and $Z_4/Z_\eta\le2$ prove (3).
For the two extensions in restoration §4, §2 here
already included the four constituents. For arbitrary
site degree use only ordinary steps and sum to
distinct end coordinates, each row sum at most
$Cu^{-5}$ by the four-dimensional exponential at
rate $(1/40000-\gamma_{\rm ord})E_*$.

## 5. Charging a polynomial price for the vacuum

For (1) we need no external factors, no external
rows and no selected steps. Put $L=\lfloor K\ell^3/u\rfloor$
with fixed $K\ge1$. Again $3R\le L\le\beta^{3/8}$
eventually. In this case

$$
        R\ell^3/L\le C_A\ell/K,\qquad
        sL^4\le K^4 a_*^{-3}\ell .
$$

First choose $K$ sufficiently large at fixed $A$,
then $a_*$ sufficiently large at fixed $K,A$.
In (5) make the coefficients of $\ell k'$ and
$\ell h'$ due to these two costs at most $1/4$
each in total. For large $\beta$ this permits
$\beta$ per additional divided factor and
$\beta^{3/2}$ per inserted unit site row.
Only reinserted rows occur. Use $\gamma_{\rm ord}E_*$
on every actual distance. The ordinary residual
row sum is at most $C\beta^{4-3A/200000}\le\beta^{-100}$,
and the weighted inverse step still has row sum
at most $\beta^{2A}$ since $C\beta u^{-5}\le\beta^{2A}$.
Each onsite join with possible reinsertion costs at most

$$
       \beta^{1-30A}(1+\beta^{1-30A}\beta^3)
                                \le2\beta^{1-30A}.
$$

Thus the weighted sum for each inverse and subsequent
join is at most $2\beta^{1-28A}$ up to a fixed
geometric factor from residuals. For $t>\beta^2$
the weighted residual row sum is at most $C\beta/t<1/2$,
the last step at most $\beta/t$. The zero-residual
trace cancels between seams and the remaining bound
$C\beta^2/t^2$ integrates to $C$ there.

In restoration (3)–(5) every nonconstant term has
a changed winding of length at least $N$. A trace
has at most $12V$ starts and the low-height integration
costs $\beta^2$. A cycle with $j\ge1$ joins has at most
$24V$ times the $j$th power of $C\beta^{1-28A}$ as
its weighted bound, including the seam subtraction.
The visited-pair multiplicities are the same as
in §4. Use the trace exponential and the factorial
for unordered disjoint marked cycles before relaxing
the exclusions. Consequently

$$
 |1-Z_\eta/Z_4|
 \le \exp(CV\beta^{3A}e^{-\gamma_{\rm ord} E_* N})-1
 \le e^{-\gamma_{\rm ord} E_* N/2}.
$$

This proves (1) by the real orientation and
$|Z_\eta|\le Z_4$. The two choices of $L$ serve
different purposes. Paying $\beta$ for arbitrary
external factors would lose the coefficient in (3).

## 6. A necessary two-sided interval at the physical clock

Take now $3\mid N$, $\beta=4\log N$, $t=N/3$. Use the
actual determinant $\widehat\delta_t$, numerator $P_t$
and thermal $Z_N=Z_1$ of
[spectral rate §§5–6](wilson_spectral_rate_dec15.md)
**c5f9acd7ae0dde98a537873ceb39a8d85fe0964b**,
including both placements of the original clover
outputs, point probe, spatial sink, centered unit
difference and two independent histories. For the
one-loop magnitude $\alpha_*=2G_0+4I_W$ of
[one-loop exclusion §1](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**
and any fixed $\kappa>0$, eventually

$$
 \boxed{\begin{gathered}
 \max\left(\frac{N^9|\widehat\delta_t|}{Z_N^2 g^4},
           \frac{N^{10}|P_t|}{Z_N^2 g^4}\right)\ge\kappa\\
 \Longrightarrow\qquad
 -a_*\beta^{-667/2000}\ell^{11/3}<m
      \le-\alpha_* g^2+C_\kappa g^{2+1/100}.
 \end{gathered}}                                                    \tag{6}
$$

Indeed the odd thermal parity probability is
$2p_-=1-Z_{\rm periodic}/Z_1$. Under the mass
hypothesis of (1), with $x=e^{-E_*N/400000}$,

$$
      2p_-\le x/(1-x),\qquad E_*N/\log N\longrightarrow\infty .
$$

The ratio bound follows by subtracting the two
partition ratios in $[1-x,1]$. Either floor forces
$\log((1-p)/p)\le C_\kappa\log N$ for
$p=\min(p_-,1-p_-)$ by spectral rate (8), a
contradiction. Thus $|m|<a_*\beta^{-667/2000}\ell^{11/3}$.
Use [moving exclusion (2)](wilson_moving_exclusion_dec15.md)
**1404a44f59046f1b6c84db17166b9c9de54104bd**
at **92a8837730df37959a20c7b6a797f64f0d5dc530**
for the other side. In particular under either floor,
$\beta^\alpha |m|\to0$ for every fixed $\alpha<667/2000$.
The two sides have different powers. No physical
floor, negative retained sign, existence of a common
trajectory or two-sided one-loop asymptotic follows.

[Exact checks](check_wilson_inner_propagation_dec15.py)
test the mirror choice on both parities, branching,
the two ranges, restoration powers and parity bounds.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
