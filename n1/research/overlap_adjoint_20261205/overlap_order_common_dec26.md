# One microscopic sequence for the prescribed finite orders

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 26 December 2026 UTC.
Input main **fd3abe3c1c05acbd9baa419137589cbabfffe675**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Use §§7–16 and 118–120 in the construction of the two
periods. The first scheme may be the original
four-convolution scheme of the common trajectory.
The other schemes are as in limits §1.

* [Kernels §§1–5](overlap_order_kernels_dec26.md)
  **2defd13a61842e148cf526e84dd05a93ce149c19**.
* [Integration §§1–6](overlap_order_integration_dec26.md)
  **b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9**.
* [Normalization §§1–4](overlap_order_normalization_dec26.md)
  **6b5b14e9c0e6589d5c0e25181db3a5b9460f3299**.
* [Vacuum §§1–3](overlap_order_vacuum_dec26.md)
  **1ef67351493cd6eb3b4f2c9c4fcc570035972204**.
* [Reflection §§1–4](overlap_order_reflection_dec26.md)
  **9faaedec5696cb970fcdb082f1bddbe3b5ec9658**.
* [Limits §§1–4](overlap_order_limits_dec26.md)
  **3d5c89f9b1486d69f80da15a82b4fbf4979b3406**.
* [Running §§1–5](overlap_order_running_dec26.md)
  **ba6bc61899545c7db2ba84f64bdcf0d81f561da5**.
* [Comparison §§1–5, 8](overlap_scheme_change_dec25.md)
  **1daa6019ceb38486277facb8552e1b49c527b9f6**.
* [Fields §§2–8](overlap_fields_all_dimensions_dec25.md)
  **62a24320746e84e9a011578754baed6f9886bbbd**.
* [Original common trajectory §§1–2](overlap_antiperiodic_common_dec25.md)
  **7b906167516995dad0b39bbe0d74309ae5ea4eb4**.
* [Original hierarchy §§1–4](overlap_antiperiodic_hierarchy_dec25.md)
  **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
* [Original volume §§1–4](overlap_antiperiodic_volume_dec25.md)
  **d0b834d5678f515f8feec873a7cf4d8c76e14f85**.
* [Original running §§1–5](overlap_running_witness_dec25.md)
  **fc25eb5e0e1942bc56f8295f3e91f6762e24fed1**.
* [Tree §4](overlap_window_tree_dec25.md)
  **002b3d6d8e26d18537b122bae1a9df1d572a4d68**.
* [Small §§1–3](overlap_division_small_dec24.md)
  **f96d956f87a57a263ab083e8f49b8460e0f8896c**.
* [Target §§1–3](overlap_division_target_dec24.md)
  **6936a3f4221a396b3ca9ba879d862c113940fb99**.
* [Repair §1](overlap_occupied_repair_dec24.md)
  **675aca93ccc4f06c717cfcd21657901feff34368**.
* [Integrand §§1–3](overlap_occupied_integrand_dec24.md)
  **2d7533f6e81eb64d8a9b608248764072445d4367**.
* [Startup §§1–4](overlap_occupied_startup_dec24.md)
  **71c4234fcddd2237c65bbe7ace0651e1700e4e4d**.
* [Components §§1–5](overlap_occupied_components_dec24.md)
  **78e89b5f5123d3c7a9104642d7f2c4751a5217e4**.
* [Stationary §§1–4](overlap_occupied_stationary_dec24.md)
  **be6db9289afcec35ad04616a858153b785a437dd**.
* [Screening §5](overlap_occupied_screening_dec24.md)
  **31a8c82d9ff8e6e20d903d7e37b856edc8a633ee**.
* [Wave §§1–3](overlap_occupied_wave_dec24.md)
  **98e52052436fd601bd05b5449c38bdfced0c89c0**.
* [Reset §§1–4](overlap_occupied_reset_dec24.md)
  **24c9d1a2838b102f244d857bf10b0a29ab61f043**.
* [Trajectory §§1–2](overlap_occupied_trajectory_dec24.md)
  **861e6c03a5bd8857304e336f339076d1115f7b58**.
* [Spin repair §§1–3](overlap_spin_repair_dec25.md)
  **6bf8084a4db06129c35acf754e2be2dc60282466**.
* [Spin Gaussian §§1–6](overlap_spin_gaussian_dec25.md)
  **212e71e34a99046ca939b7b14b8947b2d1f4d4d5**.

## 1. Claim and order of choices

**Theorem.** Use the original common trajectory with
the selected real target $x_*$ at physical spacing
$a_0^1$ and the massless adjoint overlap integrals
on the four-axis antiperiodic spin mesh, periodic
links and trivial center background. Assume its
pinned estimates with their stated hypotheses.
There is a subsequence of the same cutoffs and
periods on which the following holds for every
prescribed finite pair $(p,\Delta)$ of limits §1.

* One has the conclusions of limits §§1–4 with a
fixed scheme for this pair. The order of limits
is first cutoff at each retained period, then
period to infinity. At a given pair of regulators
all the physical insertions are evaluated with
the original bare parameters and measure. The
positive lower bound used for the compensated
vacuum of the additional scheme holds eventually
at each period with a common constant over the
periods.
* The spacing of this scheme at its terminal
level is a fixed power of three times $a_0^1$,
at most $a_0^1$. All limits can be taken in
the original length units. In particular every
original coordinate reflection plane is available
for these fields with the margins in limits §4.

This is a simultaneous assertion about a countable
collection of prescriptions on one microscopic
sequence. It leaves open equality of a lower
label between two prescriptions, convergence
of their mixed words, and the choice of a single
family of compatible local subtractions.

Use comparison §§1–5. We prove the needed continuation
with a slightly larger intermediate box, to allow
even polynomial losses at the two-period step.
Indices $1,2$ denote the original and one further
scheme respectively. In a single scheme let
$L=3^k$, $n_j$ be the side in sites at level $j$,
$a_j$ its spacing, $N$ its bare level and
$\mathsf b=\beta_N$ the actual Wilson coefficient
after the common collar shift. As in trajectory §2 use
$$
 x_j=x+j\ell,\quad \ell=\frac{11}{3\pi^2}\log L,\quad
 b_j=\lceil(\log x_j)^2\rceil,\quad
 S_j=e^{(\log\log x_j)^2},\quad
 r_j=\frac{x_j}{(1+\log x_j)^{30}},\quad d_j=C/S_j .
$$
Use $w(x_j)$ of integration §1, the regular and
exceptional norms there, and the ordinary six
derivatives and two moments in the original scheme.
Write $m_j=u_{g,j}+u_{f,j}$ for the stationary
increment as in trajectory. We use exclusively
$$
 \begin{split}
 c_{j+1}&=c_j-m_j,\qquad c_0=x,\qquad
 \beta_j=\beta_{j+1}+m_j-\Delta_j,\qquad |\Delta_j|\le d_j,\\
 |c_j-c_i-(3/\pi^2)\log(a_i/a_j)|&\le C,\qquad
       4d_j\le r_{j+1}-r_j,\qquad
       r_{j+1}\le(11/10)r_j\qquad (i\le j).                         \tag{1}
 \end{split}
$$
These are normalization §4 and kernels (9) or
trajectory §2 and comparison (1)–(2) in the
original scheme. The recursion exists down to
$s$ if $|\beta_j-c_j|\le r_j$ for $s\le j\le N$.
At any intermediate level the upper part alone
determines the arrays. There is no reset to a new
bare integral there.

## 2. Changing the side inside one scheme

**Lemma.** Take sides related by a power of three
at the same depth, both with $n_s/n_0$ an integral
power of three and at least one. Denote the smaller
side at $j$ by $n_j$ in the error estimates. Require
$n_s\ge B b_s^2$ at a sufficiently large $x_s$.
All geometric constants including $B$ can be fixed
before the lower bound on $x_s$. For the shortened
box only the levels $j\ge s$ are required to be
admissible. Anchor its centers at the old $c_s$,
then continue them by its own stationary increments.
If the flow on the given box exists to $s$ with
$|\beta_s-c_s|\le r_s/2$, the flow at the same
$\mathsf b$ exists to $s$ on the other box.
For $j\ge s$ one has
$$
 |\beta'_j-\beta_j|\le C e^{-c n_j/b_j},\qquad
 \left|\frac{u'_s}{V'_s}-\frac{u_s}{V_s}\right|\le C,               \tag{2}
$$
where $V_j,V'_j$ are the two volumes in sites.
Primes denote the other box irrespective of size.
The constants are uniform in $s,N$, the sides
and the sufficiently large $x_s$.

**Lifts.** In each comparison keep a common list of
all choices, extending labels by zero as in reset §4.
For a small positive $\kappa$ lift a term from the
smaller box if its connected cover is below
$\kappa n_j/b_j$. Lift all its sites, paths, argument
lists, signs and decisions together and copy to every
translate by the old periods. The remaining terms
are set to zero by this operation, denoted $\Pi$.
Use lifted shortest paths on short lists, retaining
separate labels for winding kernel paths. If the
projected read set of a path has small cover and
contains that entire path, it cannot wind. For
kernels represented using only their endpoints
first split the translates of their summable
cover kernel, and include the traversed sites
for a path-dependent entry. The nonlocal translates
of a free matrix kernel cost $C e^{-c n_j}$ by
its exponential row and column sums.

In fact a connected cover by $a$ balls of radius
$b_j$ has a lifted diameter at most $C(1+a)b_j$
when $a<\kappa n_j/b_j$. Follow a spanning tree
of the ball intersections and check each extra
edge by the length bound on its fundamental cycle.
For small $\kappa$ each such cycle has displacement
strictly below $n_j$, hence zero period. The same
proof applies to the fixed enlargements of lists,
with constants chosen at fixed $L$. The cover
number agrees, since a smaller competing cover on
either torus lifts with the same bound. Distances
from the anchor, the tests and the weighted
coefficient norms therefore agree. There is no
side multiplicity in the norm at a fixed anchor or
site hit. The original short labels of cover below
$m_L=\lceil L^{1/3}\rceil$ all lift. Their scalar
zeros and the summed short two-slot zeros on the
lift are unchanged. Thus the lifted inputs satisfy
the linear hypotheses of integration §1 or
components §1. In particular the finite wave
zero of the *whole* input is not required for
these one-step estimates. The signed placements
and root averages commute with this operation.

Take spare cover exponents in the output bounds,
including the last restorations. This is allowed
by taking the desired exponent instead of one
at the end of normalization §§2–3 and using the
larger input to each restoration there. The
factor $e^{A m_L}$ is used with $q_f,q_g\le e^{-L}$
or the tail at exponent at least $A$.
The same choice is available in wave and reset
for the original scheme. Hence deleting a long
*input* of either computed flow costs at most
$Cw(x_j)e^{-c n_j/b_j}$ at exponent one,
and similarly at the top by startup (2).

**Comparison before fitting.** Use the same allowed
coupling and trial wave at the two inputs. Compare
the larger box applied to $\Pi$ of the smaller input
with the lift of the smaller output. In the regular
and exceptional norms before fitting, in the extracted
constants per site and in the stationary increments,
the error is at most
$$
                      C x_j^C e^{-c n_j/b_j}.                        \tag{3}
$$
Here are the details giving (3).

1. In the two connected expansions first keep all
support and exclusion lists of integrand §3, including
negative decisions, incidence, shared priorities and
every path. Work at a fixed root or hit. Charge one
extra exponential in the connected size of integration
§§3–4 and components §§4–5, with a small coefficient.
For an old cover $a$, $d$ slots and total kernel length
$D$ use the spare weights after (2) of components,
in $a,d,D$, before taking the sum. For the remaining
lists use the spare cover in the attached windows
and the unused part of the seed rate in the number
of seeds. The diameter in units of $b_j$ is bounded
by a constant times the resulting sum of sizes.
This also applies to the incompatibility links of
the second expansion, which join intersecting
enlarged sets. At a fixed hit, changing to the first
allowed anchor costs only the polynomial count in
components §4. A list which does not fit the common
lift therefore has price $C x_j^C e^{-c n_j/b_j}$
by the rough estimates there, before any subtraction
of the prescribed terms. In particular if one
incident input is deleted by $\Pi$, its size alone
suffices. If a large input on the smaller torus
produces a short collapsed term, apply this estimate
before combining labels. For the bare startup the
same conclusion uses the pre-summation bounds of
integration §2 and startup §§2–4.
2. On the common lift all the real tests agree. The
colors have the same joint restriction since for
each prescribed displacement only open segments
occur and their adjacency and separation agree.
This follows from repair §1 or the argument of
limits §4. A whole cycle would have to leave the
lift, as the displacement is fixed and the margins
include its length. The remaining frames, forests
and tree records have their original shared laws by
vacuum §3. The coarse-root choices, inverse assignments
and signed paths agree, including the seam by spin
trivialization on each lift. For the Gaussian step
the truncated rows of November §10.2 are cut before
composition. Their complete windows, including the
crossing rows of §10.4.2, are common. Hence so are
the active means and every entry of the retained
window covariance. Use the marginal on the complete
retained index set as in Spin Gaussian §§2–3.
This gives equality of the local integrals also
on the held arguments of hard tests and on links
read by several labels. The correction series for
determinants and ratios uses the ordered lists of
(10.24)–(10.25). A discarded long list uses item 1.
There is no comparison by differentiating a selector
or by postulating independence across its boundary.
3. The prescribed Wilson path arrays are on the
cover before periodization by November §§8.2, 9.1,
9.5.2, and the gauge increment is the period-limit
one by screening §5. The untruncated flat kernels
use Lemma 8.2 or the exponential inverse bounds of
tree §4. The finite gauge determinant error in Lemma
9.3 is $C_L e^{-c_L n_j}$ on the smaller mesh and
the analogous quantity on the larger one. In using
a rooted array from such a bound, Fourier inversion
costs at most a fixed polynomial in the side at
fixed Taylor order. One can use a small enough
exponential weight on the finite translations to
retain a positive rate. For the stationary fermion
rows apply the comparison of tree §4 and kernels
§4, first on the two graph orders then on the scalar
of stationary §4. The reanchoring and axial sums
on winding rows have only polynomial losses in
the side. The ordinary moment there, including
the factor two extracting $u_{f,j}$, is bounded
in the resulting norm. The discrepancy propagated
from finer widths is bounded by
$$
       \sum_{\substack{l\ge0\\\mathrm{finer\ levels}}}
                 C_L^{l+1} e^{-c_L L^l n_j}
                  \le C'_L e^{-c'_L n_j}.
$$
It follows in particular that
$|m_j-m'_j|\le C e^{-c n_j}$ and
$|c_j-c'_j|\le C e^{-c n_s}$ for the stated
choice at $s$.
4. For the use of these rows in the actual arrays,
telescope once on their difference. In a finite
product the marked place has its smaller exponential
bound. In a convergent inverse or logarithm series
one obtains at most the number of factors, absorbed
by a strict reserve in the geometric ratio as in
kernels (6). For a generator series its factorial
gives the same estimate by integration §2. The
stationary graph and scalar occur in smooth factors
on the common arguments of integrand §§1–2.
The physical tests and the clipping decisions do
not use their Taylor coefficients. Thus the
distinguished difference is a hit of size
$C x_j^C e^{-c n_j}$ at a fixed root. The
multiplication by other occurrences is bounded
by the distinguished-factor estimate of integration
§4, or components §5. Concretely, raise that
difference majorant to the available small hit
threshold and undo it once, leaving a fixed part
of the convergence margin for the other factors.
All inverse thresholds here cost fixed powers of
$1+b_j+S_j$ or $x_j$, hence at most $C x_j^C$.
The inserted difference retains all compulsory
prices in the exceptional lists. In particular no
inverse of an exceptional activity enters this
calculation. For additive subtractions of the
classical, loop and stationary rows, apply the
same estimate to the separate rooted terms. Terms
that are shortened in a comparison use their
full lift before shortening. A true tail of length
$\delta_L b_j$ need not be small at the rate in
(3). It is matched on both sides up to lengths
of order $n_j$, after which the full exponential
rate applies.

**Fitting and the scalar.** The tests are site
averages and commute with the common copies. For
the two spin modes their characters at $n_j$ are
antiperiodic on each coordinate, and on the larger
box the ratio of the two sides is odd. The gauge
test uses a periodic wave on both meshes. The
free projections at the allowed momenta agree
at common width. Thus one obtains (3) for the
trial wave function with the loss of at most a
polynomial, by the moment bound in normalization
§2 or wave (2). The unique wave differs by at
most twice this bound by the contraction on
the common disk. Changing the wave on that disk
in the outputs costs at most a polynomial by
Cauchy's estimate on a slightly larger trial disk.
The short constant, kinetic copies, affine Hessians,
and unit gauge test use the same lists at their
base sites. For the rest use the full second
direction estimate of normalization §3 or
reset (4), with cost at most $C/\tau(x_j)^2$.
The unit response is bounded away from zero.
The indicator changes that these numbers multiply
are retained in full. Thus the fitted arrays and
$\Delta_j$ still satisfy (3), increasing its
fixed power. This use of the second direction
bound also covers the jump on a periodic reset.

For reset (7) divide the scalar *increment* by
the outgoing volume. The noise and Haar terms
are identical at the same input coupling since
the bond counts per site are $4,3L^4+1$.
For the flat slice determinant take a repeated
one-cell tree by Spin Gaussian §2. On this
slice the precision has a uniform gap at fixed
$L$ and exponentially summable rows. Hence its
logarithm has exponentially summable rows by
the resolvent contour at a fixed distance from
the positive spectral interval, conjugating by
a small exponential distance weight as in
stationary §3. The common diagonal per cell
changes by at most $C e^{-c n_j}$ by cutting
at a small fraction of the side and comparing
the two inverses there. The flat occupied Gram
logarithm has the same property by kernels §3.
This proves (3) for these terms as well. The
restored bare factor in startup (1) per bare
site is identical at common $\mathsf b$.

**Iteration.** Let $D_j$ be the norm of the larger-box array
minus the lifted smaller-box array in the input
space, divided by $w(x_j)$, taking the maximum
of the two array costs. Let
$\epsilon_j=|\beta'_j-\beta_j|$. The arrays have
input norms at most $w(x_j)$ and the one-step
bounds apply on lines in the ball of radius
$16 w(x_j)$ with the linear hypotheses just
checked. In the coupling the distance to the
trial boundary is at least $r_j$ on segments
in the bands under comparison, using item 3
and increasing the starting threshold. Cauchy's
estimate on the common zero-extended list, as
in reset §4, applies to both arrays, the calibrated
coupling and (7) of reset divided by the output
volume. Thus, writing $H_j=D_j+\epsilon_j$ and
$T_j=n_j/b_j$, the rough bound
$$
 \begin{aligned}
 H_N&\le C x_N^C e^{-c T_N},\\
 H_j+\left|\frac{u'_j-u'_{j+1}}{V'_j}
               -\frac{u_j-u_{j+1}}{V_j}\right|
    &\le C x_j^C (H_{j+1}+e^{-c T_j}) \qquad(s\le j<N)             \tag{4}
 \end{aligned}
$$
suffices. The first bound uses the common $\mathsf b$
and startup. The polynomial allows $w(x_j)^{-1}$,
the logarithmic scalar bound and the change of
coupling at the next step. For the second compare
first at the common trial input by (3), then vary
the input on the larger box, even if this is the
box with the previously known flow. In particular
the smaller *output* need not be inserted as a
trial input at that level to obtain (4).

Here $T_s\ge B b_s$ and $T_{j+1}\ge(L/2)T_j$.
After increasing the lower bound on $x_s$ we
have $C x_j^C\le e^{c T_j/4}/4$ for all $j\ge s$
since $T_j\ge B b_j$ by $L\ge4$.
Backward induction gives $H_j\le e^{-c T_j/2}$
and the same bound for the increment difference.
There is room in the disks since on the known flow
$$
 |\beta_j-c_j|\le r_s/2+(r_j-r_s)/4\le r_j/2 .
$$
The other flow starts in its disk at $N$ by
item 3 and the small endpoint difference. In each
step from $j+1$ its next integral can be formed
before checking the band at $j$. Now (4) and
item 3 put this output inside the required disk.
This proves continuation on either side of the
comparison. Finally
$$
 \sum_{\substack{s\le j<N\\\mathrm{levels}}}
               L^{4(j-s)} e^{-c T_j/2}\le C
$$
proves (2), since the bare constant cancels per
site and $V_j/V_s=V'_j/V'_s=L^{4(j-s)}$.

## 3. The intermediate boxes

For the original scheme use comparison §3 with
original running. For the additional scheme use
running §§1–5. Here is the precise enlargement
of those statements used below. For
$$
 B b_s^2\le n_s\le B' b_s^2,\qquad
 s+x_s(\log x_s)^{18}\le q\le N-3\log x_q,\qquad
 a_{q+1}\le\mathsf r a_N\le a_q
$$
one has
$$
 e^{-C x_s V_s}\le e^{-u_s}\mathcal Z\le e^{C x_s V_s},\qquad
 \left|(\beta_q/\mathsf b)^2\mathcal R_{n,\mathsf b}(\mathsf r)-1\right|
                              \le C S_q^{-1/2}.                     \tag{5}
$$
The first bound uses the first-box proof only.
Indeed $n_s^2/x_s\to0$ and
$V_s(w(x_s)+1/x_s)\to0$, since
$V_s\le C_{B'}(1+\log x_s)^{16}$. These are the
smallness requirements in vacuum (2)–(4) or
small (2)–(4) with the four antiperiodic signs.
The lower bound follows by the same product
of $6 V_s$ singular values and the Haar ball in
each bond, since $\log n_s+\log x_s\le C x_s$.
The upper bound uses the unrestricted exponential
of vacuum (1). In the second assertion the
terminal volume enters only in (9) of running
or (8) of comparison. With the new lower margin
on $q-s$,
$$
 \frac{\log p_q+2C x_s V_s}{q-s}\longrightarrow0
$$
uniformly, because $x_q=x_s+\ell(q-s)$ and
$\log p_q\le C(1+\log\log x_q)^2$.
All window and endpoint estimates apply unchanged.
The side restriction in (5) has no role in
defining the measured ratio.

## 4. Continuation between schemes

Keep $x^1,x_*,a_0^1,n_0^1$ and the original
scheme fixed. Write $\delta=x_*-x^1$.
Fix the further scheme, including $L_2=3^{k_2}$,
up to the choice of delay and reference side.
For $s_1$ sufficiently large take the unique $N_2$
with
$$
 a^1_{s_1}/L_2<a^2_0=a_N L_2^{N_2}\le a^1_{s_1},\qquad
              x^2=x_*+\frac3{\pi^2}\log(a_0^1/a_0^2).               \tag{6}
$$
Use all sufficiently large original depths $N$
and the same $a_N=a^1_N=a^2_{N_2}$. For a
given $s_1$ the possible choices are indexed
by the residue of $k_1(N-s_1)$ modulo $k_2$,
where $L_1=3^{k_1}$. In particular the terminal
spacing and $x^2$ have finitely many values.
Use the minimal $n_0^2$ of vacuum §1 at each
such reference. Here $n_0^2$ denotes a reference
mesh size, while the actual terminal side in sites
is the physical period divided by $a_0^2$.

Choose $s_1$ so large that all the following
conditions hold for all its possible residues.
First require both references at the comparison
levels to meet every size threshold in §§2–3
and the further scheme to meet all its delays.
Next require
$$
       \sum_{\substack{0\le j<s_1\\\mathrm{levels}}}d_j^1
                                   \le r_{s_1}^1/100 .              \tag{7}
$$
This is possible by splitting the sum where
$x_j^1=\sqrt{x_{s_1}^1}$, with integer rounding.
Below the split the cost is $C\sqrt{x_{s_1}^1}$,
above it at most $C x_{s_1}^1/S_{\sqrt{x_{s_1}^1}}$
with $S_y=\exp((\log\log y)^2)$.
Both divided by $r_{s_1}^1$ tend to zero.
Finally the smallest original period has side
at $s_1$ growing as $L_1^{s_1}$ times a fixed
integer. The reference $n_0^2$ grows at most as
$C(1+\log(1+s_1))^2$. Require that the actual
sides already admit the intermediate boxes
constructed below on that smallest period.
The divisibilities hold since all physical sides
in sites are $32$ times powers of three.

**Matching lengths.** For $s\ge s_1$ and $\sigma\ge0$
with $(L_1L_2)^{-1}\le a^1_s/a^2_\sigma\le L_1L_2$,
(1) and (6) give
$$
 |c^1_s+\delta-c^2_\sigma|\le C,\qquad
 r^1_s\le\tfrac54 r^2_\sigma,\qquad
 C^{-1}\le S^1_s/S^2_\sigma\le C .                                \tag{8}
$$
Indeed the lengths differ by a bounded amount
on the logarithmic scale. The two $x$ parameters
both have slope $11/(3\pi^2)$ below $a_0^2$, while
the change of reference in (6) has slope $3/\pi^2$.
Thus $x_s^1/x^2_\sigma$ lies between $1-o(1)$
and $11/9+o(1)$ uniformly as $s_1$ increases,
since $\delta$ is fixed. This gives the second
inequality as $11/9<5/4$. The logarithms of the
two $S$ values differ by at most
$C\log\log x_\sigma^2/\log x_\sigma^2$.
The radii $b_s^1,b_\sigma^2$ have bounded ratio.

For each such comparison choose the *same*
smaller physical torus in both descriptions.
For example take its side at $s$ to be the
least $32$ times a power of three above
$$
 B\max\left\{(b_s^1)^2,\,
             (b_\sigma^2)^2 a_\sigma^2/a_s^1\right\}.
$$
Its side at $\sigma$ is obtained by multiplying by
$a_s^1/a_\sigma^2$, a power of three. Both sides
are above their own $n_0$ for large $s_1$,
and below $B'$ times their respective squared
radii for $B'$ depending only on the fixed
choices. The sides at the bare mesh then agree.
The original side at $s_1$ divided by $(b_{s_1}^1)^2$
can be made arbitrarily large, and that ratio
increases with $s$. The same holds in the second
description. This verifies the box requirement
following (7) at every comparison. The choice
may depend on the two levels being compared.
Only within each such comparison do we change
the period, keeping $\mathsf b$ unchanged.

**The first possible stop.** Let $\sigma$ be
the smallest level for which the second flow
exists down to $\sigma$ within the half radii
on the original torus. It exists at the bare
end, since $\beta_{N_2}^2=\beta_N^1$ and
$$
 |\beta_s^1-c_s^1-\delta|
      \le\sum_{\substack{0\le j<s\\\mathrm{levels}}}d_j^1
      \le(r_s^1-r_0^1)/4                                            \tag{9}
$$
and (8) applies there. The first flow itself
is within its half radii since $|\delta|<r_0^1/8$.
Take $s$ at a matching length, with $s=s_1$
if $\sigma=0$. Such an $s$ exists by (6)
and equality at the bare endpoint. In the
next displays write $x_\sigma,S_\sigma$ for
the second scheme. Set
$$
 q=\sigma+\left\lceil x_\sigma(\log x_\sigma)^{19}\right\rceil .
$$
If $q<N_2$ take the first-scheme level $\bar q$
with $a^1_{\bar q+1}\le a_q^2\le a^1_{\bar q}$,
using either index at equality within the
available range. Then
$$
 \left|\bar q-s-(q-\sigma)\frac{\log L_2}{\log L_1}\right|
          \le C,\qquad
 \left|N-\bar q-(N_2-q)\frac{\log L_2}{\log L_1}\right|\le C .
$$
The lower margins in (5) hold in both schemes
by (8) and the extra power of the logarithm.

Suppose both upper margins in (5) hold.
On the intermediate torus just constructed
use (2) at $s,\sigma$. The two flows there
exist and (5) holds for both at
$\mathsf r=a_q^2/a_N$. The unmodified ratio
is identical, including its projections at the
bare end. Divide the two estimates, using
$S_{\bar q}^1/S_q^2$ bounded in both directions
and positivity of the couplings. Return to the
original torus using (2). This gives
$$
       |\beta_q^2-\beta_{\bar q}^1|
                          \le C(1+x_q^2 (S_q^2)^{-1/2}),             \tag{10}
$$
where superscripts on the running parameters
are scheme indices. Since $(\beta_j-c_j)$ changes
by at most $d_j$ at each step, (8) and (10) give
$$
 \left|(\beta_\sigma^2-c_\sigma^2)
                 -(\beta_s^1-c_s^1-\delta)\right|
     \le C\left(1+x_\sigma(\log x_\sigma)^{19} S_\sigma^{-1/2}\right).
                                                                        \tag{11}
$$
Indeed $x_q^2\le C x_\sigma(\log x_\sigma)^{19}$,
and each sum of $d_j$ over the two intervals
is at most $C(q-\sigma)/S_\sigma$.

If $q\ge N_2$ or either upper margin fails,
$N_2-\sigma\le C x_\sigma(\log x_\sigma)^{19}$
by the two length estimates. Use the bare ends
in place of $q,\bar q$. Their actual difference
is zero, so (11) follows by (1), (8) directly.
This case uses no ratio.

Increase $s_1$ once so the right side of (11)
is at most $r_\sigma^2/100$ at every $\sigma$.
This is possible because
$(1+\log x_\sigma)^{49}S_\sigma^{-1/2}\to0$.
Equations (8)–(9) give
$$
  |\beta_\sigma^2-c_\sigma^2|
        \le(5/16+1/100)r_\sigma^2 < r_\sigma^2/3 .
$$
If $\sigma>0$ integrate once more. Relative to
$r_{\sigma-1}^2$ the resulting bound by (1) is
at most $11/30+1/40=47/120<1/2$. This contradicts
minimality. Hence $\sigma=0$, and by (7)–(8)
and (11) the terminal displacement has bound
$$
          |\beta_0^2-x^2|
             \le(5/400+1/100)r_0^2 < r_0^2/40.                    \tag{12}
$$
It is in the real target interval for the unique
solution of normalization §4. This terminal
coupling may depend on both regulators. No new
physical Ward root is selected. Equality of the
microscopic parameters means that the original
Ward condition continues to hold. In particular
there is no division by another determinant.

## 5. Lower bound and common subsequences

Take $s=s_1$, $\sigma=0$ in the intermediate
box comparison. The two actual volumes in sites
at these levels have fixed ratio for a fixed
residue. The smaller box has the very same
microscopic $\mathcal Z$ in both descriptions.
By (5) the absolute difference of the two
extracted scalars on this box is bounded by
a constant times its first volume. Use (2)
on both sides to return to the original period,
multiplying the two per-site estimates by
the corresponding original volumes. The ratio
of volumes is unchanged, so
$$
             |u_{s_1}^1-u_0^2|\le C V_{s_1}^1 .
$$
Here $C$ may depend on $s_1,x_*$ and both schemes.
By original target (2)–(3) with the physical spin
prescription, the first compensated vacuum at $s_1$
has lower bound $\exp(-C V_{s_1}^1)$ along the
original cutoffs beyond the onset at each retained
period. Therefore on this same set
$$
 e^{-u_0^2}\mathcal Z
    =e^{u_{s_1}^1-u_0^2}e^{-u_{s_1}^1}\mathcal Z
    \ge e^{-C' V_0^2}.                                             \tag{13}
$$
The constants are independent of period and depth.
Higher fixed levels use the scalar increment bound
of normalization §3 exactly as in vacuum (9).

For each pair $(p,\Delta)$ choose the finite order
of limits §1 and a further scheme as above. The
possible weights of fields are half integers,
so only countably many bounds are needed. At
fixed $s_1$ for a given scheme select one
residue among the infinitely recurring ones
in (6). The physical periods in units $n_0^2 a_0^2$
are now powers of three since both reference
mesh sizes are $32$ times powers of three. If
different units are needed in the profiles use
their fixed dilation, including the measure and
derivative factors. All constants in limits (1)
and (6) are then changed only by fixed factors
on the given compact sets. For example a derivative
of order $l$ of $f(\lambda\,\cdot)$ has supremum
bounded by $\lambda^l\|f\|_{C^l}$ for $\lambda>0$.

At each further scheme use the same fixed choice
of terminal field readings through the sequence.
Where an external normalization of the field
coordinates needs a reference coupling, use its
fixed reference $x^2$ as in comparison §5.
All bounds of limits §§2–4 are uniform in the
displacements (12) with (13). At fixed period
use the compactness there and include the numbers
$\beta_0^2$, the fixed-level matrices, couplings
and waves in the selection. A nested subsequence
of the *original depths* followed by its diagonal
performs the residue and convergence selections
for every scheme and every fixed retained period.
For each fixed scheme the properties are eventual
on this diagonal. Then apply limits §§3–4 to the
resulting cutoff limits. Select a diagonal of
the original periods for the countably many dense
families of these schemes, extending with their
own seminorms. No interchange of cutoff and
volume limits has been used. The originally
established limits are unchanged.

Finally $a_0^1/a_0^2$ is an odd integer. A plane
at $(l+1/2)a_0^1$ has coordinate
$(l'+1/2)a_0^2$ with $l'$ integral. The finite
reflection matrices of each individual scheme
therefore have the common planes asserted in §1.
This proves the theorem. A matrix with entries
between different schemes is a separate question.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
