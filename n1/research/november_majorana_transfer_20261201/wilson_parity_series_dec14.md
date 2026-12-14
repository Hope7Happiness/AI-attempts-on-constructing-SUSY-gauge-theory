# Pairing decay for the whole signed Wilson current series

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact checks.
14 December 2026, Los Angeles.
Input main **7a038c7d8093a3654e7c7b6b8106b8771df52725**.

## 1. The actual thermal odd probability at every order

Use the [complete sheets (1)–(8)](wilson_sheet_series_dec14.md)
**4a8fe6fce059745c810a8ae5920e37935aa570dd**.
Take $N=32\cdot3^j\ge36$, $\beta=4/g^2\ge4$ with
$\beta/\log N$ in a compact positive interval, real mass
$m\in J\Subset(-1,\infty)$, periodic gauge and spatial
spin, antiperiodic spin time, negative Majorana exponent
and the original charge divisor and signed normalization.
For an ordered list of $2h$ clover–gluino probes or
supercurrents divided by $g$, with bounded readouts,
write $A(t_1,\ldots,t_{2h})$ for their normalized
coefficient at the indicated center times. Each spatial
profile has Euclidean norm at most one. Odd lists vanish.

Use the original positive transfer $T_1$ in the neutral
Gauss space, fermion parity $\Pi$ and the thermal odd
probability of [current threshold §1](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**,

$$
 p_-=\frac{\operatorname{Tr}[(1-\Pi)T_1^N]}
                {2\operatorname{Tr}T_1^N}.
$$

The two polar representations have the same parity traces
because the half factors are even. Take any $0\le a\le1$
with $p_-\le e^{-aN}$. For times $t,u$ let
$d(t,u)=\min(|t-u|,N-|t-u|)$ on the grid.
For every $\delta>0$, with $C_\delta$ independent of
the order, period, rate and center times,

$$
 \boxed{\displaystyle
 |A(t_1,\ldots,t_{2h})|\le
  (C_\delta\beta^{1+\delta})^h
   \sum_{\mathcal M\ {\rm perfect\ pairings}}
      \prod_{\{i,j\}\in\mathcal M} e^{-a d(t_i,t_j)} .}              \tag{1}
$$

The sum bounds an interacting signed expectation. It
retains the contacts and makes no factorization assumption.

## 2. Leaving the blank slices in their parity sectors

Order all labels cyclically, with any consistent order at
ties. Write $n_t$ for the number at time $t$, $d_i$ for the
successive directed gaps in this order. At complete coincidence
take the last gap to be $N$. Use the union of three-slice
intervals centered at **all** insertions. On this union
the relative transfer estimate of sheet series §§3–4
costs, including the spatial sums,

$$
 (C_\delta\beta^{1/2+\delta/2})^{2h}
                \prod_{t\ {\rm times}}\sqrt{n_t!} .                  \tag{2}
$$

To see that the same proof applies to isolated centers,
put all $2h$ labels in the list used in its §3. The
neighbor graph still uses temporal distance at most
two and spatial distance at most ten. A time-isolated
center is always in the remaining list. Its private
temporal derivative and joint odd block use only its
own interval. The independent sum estimate (6) there
applies also with a singleton at its time. The fixed
spatial positions still use at most 168 static ends
per site and retain the common Haar projections by
[static multiplicity §§1,4](wilson_static_multiplicity_dec14.md)
**73ac4a4f1886bb37da757ee6214bab6a91dc2544**.
The odd block compression of
[joint rows (4),(5)](wilson_joint_odd_blocks_dec14.md)
**cc6dac600abbedcea6c5fbd9a239033720b0cbf2**
keeps the full joint coherent coefficient.
Use parameter $2\delta$ in sheet series (7).
These arguments bound the product of the Schatten
norms before taking the remaining neutral trace.
The cost in reciprocal exponents is the number of
covered slices divided by $N$.

Each component of the union changes physical fermion
parity by its number of labels modulo two. Indeed each
current inserts one odd field. Moving a derivative through
the coherent map adds zero or two fields. All unmarked
factors, static tensors and Haar projections are even,
and the physical map after any auxiliary compression
has that same parity. On either side of a blank run
there are neutral cuts. Between successive labels
$i,i+1$ there are precisely $(d_i-3)_+$ blank steps,
where $x_+=\max(x,0)$. Their normalized transfer
is a power of $\rho=T_1^N/\operatorname{Tr}T_1^N$.
For a run of $l>0$ steps of odd parity the Schatten
norm at index $N/l$ is

$$
 \left\|\frac{1-\Pi}{2}\rho^{l/N}\right\|_{N/l}
                       =p_-^{l/N}\le e^{-al}.                      \tag{3}
$$

The even counterpart costs at most one.

If any blank step exists, split its trace into the
two parities and propagate their unique assignments
through the components. The extra cut projections are
contractions. This is a sum of two terms, independent
of the number of blank runs. Across each occupied
component, advancing the gap index by its label count
gives exactly its parity change. The odd runs are thus
the positive blank lengths of one alternating class
of gaps. The other trace term uses the other class.
All seam and original ordering signs have modulus
one. The signed spin shifts here use the November
[WilsonFrame, lines 21–55](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L55)
**db71bd3e8cf38dc64154e75552717e434acbc64d**,
where unitarity includes the wraps and gives the
half squared difference for the Wilson Laplacian.
We use the thermal trace after retaining these signs.

For either class $I$ of alternating gaps,

$$
 \sum_{i\in I\ {\rm gaps}}(d_i-3)_+
   \ge\sum_{i\in I\ {\rm gaps}}d(t_i,t_{i+1})-3h                     \tag{4}
$$

where the labels here are in cyclic order.
Schatten Hölder with (2),(3) bounds each term
by (2) times the product of the exponentials on
the corresponding matching and $e^{3ah}$.
If there are no blank steps, (2) already bounds
the trace and (4) allows either matching. This
includes circles covered by overlapping intervals.

## 3. The number of labelings of a tied matching

Permute labels independently at each time in one
of these matchings. Its product of scalar exponentials
is constant on the orbit. Let $b_t$ count its internal
pairs at time $t$, and $c_{tu}$ the number between
distinct times $t,u$. The orbit has size

$$
 \frac{\prod_t n_t!}
      {\prod_t 2^{b_t}b_t!\prod_{t<u}c_{tu}!}
       \ge 2^{-h}\prod_t\sqrt{n_t!}.                                 \tag{5}
$$

Indeed the stabilizer permutes and flips the internal
pairs, and permutes the edges with identical distinct
endpoints jointly at the two ends. In an alternating
matching of adjacent labels, any occupied time block
has at most two edges leaving it. Thus $c_{tu}\le2$,
$c_{tu}!\le 2^{c_{tu}}$, and $(b_t!)^2\le n_t!$.
The total pair count is $h$. Replacing each of the
two scalar products times the tie factor by its
orbit sum times $2^h$ proves (1), since
$2^{h+1}e^{3ah}\le(4e^3)^h$ for $h\ge1$.
This argument needs no equality of the actual
coefficients after reassigning labels.

## 4. Integrated orders and odd separation

Now allow arbitrary deterministic profiles $f_i(t,x)$
with

$$
 \frac1N\sum_{t\ {\rm times}}\sum_{x\ {\rm spatial\ sites}}
                          |f_i(t,x)|^2\le1 .
$$

Use their actual sizes in $A$ and let $B_{2h}$ be
the normalized sum $N^{-2h}\sum_{t\ {\rm time\ tuples}}|A(t)|$.
For two odd groups suppose the supports of the times
in different groups are at cyclic distance at least
$L$ grid steps, $L$ a nonnegative integer.
Use $L=0$ for arbitrary profiles without grouping.
For $a>0$ put $q=\min(1,2/[N(1-e^{-a})])$, and
take $q=1$ at zero. Then

$$
 \boxed{\begin{aligned}
 B_{2h}&\le e^{-aL}\frac{(2h)!}{2^h h!}
                (C_\delta\beta^{1+\delta}q)^h ,\\
 \sum_{\substack{h\ge1\\{\rm pair\ counts}}}
        \frac{|z|^{2h}}{(2h)!}B_{2h}
    &\le e^{-aL}
         \left(\exp(C_\delta\beta^{1+\delta}q|z|^2/2)-1\right) .
 \end{aligned}}                                                     \tag{6}
$$

At every tuple first normalize the nonzero spatial
rows and take out their norms. For a paired edge
use the symmetric kernel $e^{-a d(t,u)}/N$. On
$d(t,u)\ge L$ its restricted row sum is bounded by
$e^{-aL}q$ by the trivial count and at most two sites
per distance in the geometric series. The column
bound agrees. Cauchy–Schwarz in the edge sum with
these weights gives the product of the normalized
profile norms times this bound. The disjoint edges
sum independently. Every perfect matching has a cross
edge between two odd groups, so use its restricted
bound once. The matching count and exponential series
give (6) for any choice of the lists at each order.

## 5. Consequences on both sides of the mass window

Throughout $|m|\le1/2592$ consider either of the
following subdomains.

* At $|m|\ge C_*/\sqrt\beta$ take
  $a=(1-\xi)|\log(1+m)|$, $0<\xi<1/2$ with the
  sufficiently large fixed $C_*$ from
  [coupling window (1), §4](wilson_coupling_window_dec13.md)
  **1f0cb768206aa9f1cc2bc0060a66cc63abcb53e7**.
* Let $\alpha_*=2G_0+4I_W$ be the positive one-loop
  magnitude of [one-loop exclusion §§1–2](wilson_one_loop_exclusion_dec13.md)
  **8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
  Fix $0<c<\alpha_*$. For $m\ge-cg^2$ take
  $a=c_1g^2$ with $c_1=(\alpha_*-c)/4$.

The first rate follows from the two physical spin
partitions. For the second apply (2) of one-loop
exclusion with lower threshold $c'=(\alpha_*+c)/2$
and any upper threshold strictly between $c'$ and
$\alpha_*$. Its exponent for small masses is at
least $\log(1+(c'-c)g^2)$, greater than
$3(c'-c)g^2/4$ eventually. The factor $C N^3$
is absorbed by the remaining $(c'-c)Ng^2/4$ in
the exponent. The fixed positive branch there
has a strictly positive constant rate. Thus (3)
applies uniformly for large $N$ in either subdomain.

In particular $q\le C/(Na)$ there. For every fixed
$\epsilon>0$ the full nonconstant sum in (6) tends
to zero uniformly on the growing disks

$$
                 |z|\le\sqrt{Na}\,\beta^{-1/2-\epsilon}
$$

by choosing $0<\delta<2\epsilon$. With odd groups
at distance $L\ge\rho N$, $\rho>0$ fixed, it
decays at least as fast as $\exp(-aL/2)$ on the
larger disks $|z|\le Na\,\beta^{-1/2-\epsilon}$.
Indeed the positive exponent in (6) is then at
most $C Na\,\beta^{\delta-2\epsilon}$.
Hence even a lower reading $\exp(-o(Ng^2))$
from such separated odd groups in a factorial series
at $|z|\le Ng^2\beta^{-1/2-\epsilon}$ would force
$c g^2<-m<C_*/\sqrt\beta$ eventually for every fixed
$c<\alpha_*$ positive. For this implication use the
same exponent estimate with $g^2/a$ bounded on both
excluded subdomains.

[Exact checks](check_wilson_parity_series_dec14.py)
cover blank runs, matched multiplicities, the
parity trace and the restricted convolution.
The estimates concern original currents in their
bare units. Neither the relative Ward sign nor a
nonzero physical lower reading on the critical
trajectory follows.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
