# Common Wilson graph limits for products of localized charges

Human operator Li Botao (李博滔). ChatGPT GPT-6, internal AI worker
`/root/wilson`. Issue #270, Wilson–Majorana D09/F01/F04/F05.
Input main e0db2ff6877dbcad0645d7fe72ad54e410580f7c and the
[localized-current proof](README.md), §§1–6.
Use precisely its domain, units, cutoffs, signed mass interval and
joint spatial subsequence. The issue is whether two successive charges
or their adjoints really converge as **products** on the physical
domain. Weak convergence of each marked matrix would leave this open.

The limit here removes the spatial box **at fixed lattice spacing**
after the thermal ground-state limit. The final diagonal statement
permits a growing charge radius in comparing finite and infinite boxes.
It does not assert a Cauchy property of the infinite-box charges when
their radii diverge.

## 1. Operations and domain

Let $L=1+aH$. In both a box and the limiting representation include:

* (1) of the localized-current proof for every spinor component and
  its actual adjoint, with any finite spatial weights $w$, any time
  test $h\in C^\infty_c(\mathbb R)$, and the same operations for the
  spatial components of the current.
* Every bounded spatial source operation of §5, or kinetic test there,
  with smooth compactly supported real-time smearing. Transport a
  spatial operation to the kinetic copy by $U^\dagger(\cdot)U$.
  Include arbitrary finite linear combinations, words and adjoints.
  The inserted operator for each coincident Grassmann polynomial is
  its full source map.
* The Hamiltonian, time and lattice space translations. The bounded
  spatial difference generators $(T_i-T_i^{-1})/(2a)$ here use $T_i$
  as the physical unitary lattice translations, distinct from the
  covariant shifts in the action. No continuous spatial rotation or
  translation symmetry is assumed.

All act on $\mathcal D_\infty$. For a bounded test operator $Z$,
the graph estimate follows from differentiation under the integral:
\[
 L^r Z(h)\psi=\sum_{j=0}^r\binom rj(ia)^j
 Z(h^{(j)})L^{r-j}\psi,\qquad
 \|L^r Z(h)\psi\|\le\|Z\|
 \left(\sum_{j=0}^r\binom rj a^j\|h^{(j)}\|_1\right)\|L^r\psi\|.
\]
The identity first holds between bounded energy bands by integration
by parts. Exhausting the bands and using closedness gives the formula
on the stated domain. It is the **smeared** observable operation that
is used for the common graph assertion.

Write $C_r(w,h)$ for the explicit coefficient
\[
 \frac{C_r\|w\|_2}{g\sqrt a}
 (\|h\|_1+a^{r+3}\|h^{(r+3)}\|_1)
\]
from (2). Since $1+aH/\beta\le L$, for **either** order of any two
charge or adjoint operations,
\[
 \|L^r Q_1Q_2\psi\|
 \le C_r(w_1,h_1) C_{r+1}(w_2,h_2)\|L^{r+2}\psi\| .           \tag{12}
\]
The anticommutator costs the sum for the two orders.
Here subscripts $1,2$ label the chosen smearings and spinor entries.
For products the same recursion loses one power per charge and
per $H$, with the latter costing $a^{-1}$. Thus all these products
exist on a common invariant domain, with bounds independent of the
box. Their reflected adjoint words also act there, so each product on
this domain is closable. We make no assertion that a product of
closed operators is already closed on a maximal product domain.

## 2. Graph convergence on a core and its extensions

The finite and limiting Hilbert spaces can differ. Use the following
concrete comparison. A basic vector is a finite linear combination of
the ground-state words of §5 of the proof, on the kinetic copy, with
a continuous compact energy function of $aH$ on the left. Its box
representative uses the same words and function. Ground mixtures use
the direct sum of ground-vector representatives with their normalized
weights. More precisely these direct sums identify with maps from
the ground eigenspace to the physical space with the normalized
Hilbert–Schmidt norm. Translation acts on a map by the physical
translation on its output and the inverse ground representation
on its input. This fixes the cyclic ground inclusion even for a
degenerate mixture. All inner products of such vectors, including after $L^r$
on either side, converge: the continuous compact energy multipliers
are continuous functions of $A$ vanishing near zero. They can be
uniformly approximated by polynomials there. A basic component with
vanishing limiting norm has vanishing limiting norm in each fixed
graph as well, since its spectral support lies in one bounded interval.
These vectors are dense in every graph on $\mathcal D_\infty$:
first cut off the energy of the target, approximate in Hilbert norm by
ground words, and apply the same continuous compact cutoff, equal to one
on the retained band. The graph multiplier on that cutoff is bounded.
Using an increasing sequence of graph orders gives simultaneous density.

For fixed $r$, a sequence of vectors with a specified limiting vector
converges in the graph comparison if for every $\delta>0$ one basic
vector and its representatives approximate both, with limiting error
and box limsup error below $\delta$ in $\|L^r\cdot\|$. This implies
convergence of all graph norms and mixed inner products by the triangle
inequality. Every $\psi\in\mathcal D_\infty$ admits one sequence with
this property for every $r$: use simultaneous density and select
successive thresholds beyond which the differences between the first
$j$ basic approximants have their limiting graph norms to within
$2^{-j}$ through order $j$. Use the $j$th approximant between successive
thresholds. Conversely, the results below hold for **any** sequence
convergent in every one of these graphs.

Here are details ensuring that the comparison passes through the
additional operations.

1. On a bounded energy band both $U$ and $U^\dagger$ are continuous
   word operations with energy cutoffs on their input:
   $U f(aH)=G A^{-1/2} f(aH)$ and
   $U^\dagger f(-\log V)=G^\dagger V^{-1/2}f(-\log V)$.
   Matrices with continuous compact energy cutoffs on both sides
   therefore include every transported bounded spatial test. The same
   holds for each charge density by $S=A^{-1/2} M A^{-1/2}$ between
   the two bands, using the uniform bounded-word approximation to $M$
   of §5. Time smearings between such cutoffs are uniform limits of
   finite sums by the Riemann integral: the phase on a compact energy
   interval has derivative bounded by its largest energy. These
   approximations cost only the bounded output graph multiplier.
   Lattice translations translate the word labels and preserve the
   ground mixture. Time translations and $H$ are continuous multipliers
   on each compact band.
2. Remove the output cutoff. Use a continuous multiplier $f_J$ equal
   to one on $[0,J]$, supported in $[0,2J]$, with $0\le f_J\le1$.
   For any one smeared operation $X$ applied to a basic input,
   \[
    \|L^r(1-f_J(aH))X\psi\|
    \le(1+J)^{-1}\|L^{r+1}X\psi\| .
   \]
   Section 1 bounds the right side uniformly in all sufficiently
   large boxes and in the limit. Hence the operation carries basic
   inputs into graph-convergent sequences at every order.
3. For a general sequence convergent in every graph, approximate
   its input at order $r+1$ for a charge or $H$, and at order $r$
   for a bounded smeared operation or a translation. The uniform
   graph inequalities bound the new error. Iteration proves graph
   convergence for every finite word, **including both orders of
   every charge product**. Thus the spatial thermodynamic limit
   exchanges with taking these products, in the specified sense.
   The vacuum is itself a basic vector, by a multiplier equal to one
   at zero energy. It needs no assumption of charge annihilation.

## 3. One simultaneous growing-radius comparison

A diagonal choice gives more than a fixed-radius comparison. Fix the
spacing, coupling and mass as above. Enumerate countable dense basic
input sets, and a countable dictionary of bounded local operator labels
from §5. Include all lattice translates needed for the chosen words;
one may instead allow translations of the first $j$ labels by
displacements of at most $j$ lattice sites in each direction at stage
$j$. Include the vacuum. At stage $j$ compare all of the following:

* The first $j$ inputs and labels, the four spinor components and
  reflected adjoints, products of length at most $j$, graph orders
  $r\le j$, and time translations in $[-j,j]$.
* For a word of length $k$ tested at graph order $r$, each smooth test
  supported in $[-j,j]$ with
  $\max_{0\le i\le r+k+4}\|h^{(i)}\|_\infty\le j$. For graph inner
  products between two different words apply this rule separately.
* All spatial weights on $|x|\le2j$ with $\|w\|_2\le(4j+1)^{3/2}$.
  These include every smooth cutoff of §1 of the proof with
  $0<R\le ja$.

At fixed $j$ these families are totally bounded for the comparison.
Indeed the spatial array varies in a compact finite-dimensional ball,
and every test family is totally bounded in $C^{r+k+3}$ by the extra
derivative bound and compact support. Equations (2) and (12) and the
bounded source estimate control replacement errors by telescoping
one operation at a time in those norms, uniformly in the box.
Translating time by $t$ changes a vector by at most
$|t|a^{-1}\|L\psi\|$, with the extra graph order available on these
bounded families. Thus a finite net suffices for each prescribed
absolute error. For an inner product use Cauchy–Schwarz with the
finite stage bounds on both word norms.

Choose increasing spatial period thresholds $N_j$ along the
subsequence, large enough to embed every support and with $N_j\ge
j^2+8j+8$. Demand that beyond each threshold all the above **graph
inner products**, including cross terms, differ from their infinite-box
values at the same cutoffs by at most $(1+j)^{-j}$. Step 2 and the
finite nets prove the existence of the thresholds. Equivalently take
the first eligible subsequence period after $N_{j-1}$ satisfying the
size bound and this condition on the remaining tail. Between $N_j$ and
$N_{j+1}$ take $R_N=ja$. Then $R_N\to\infty$, $R_N/(Na)\to0$.
Every fixed finite word in this dictionary with arbitrary fixed smooth
time tests eventually occurs, since its required derivative order is
fixed. In particular at graph order zero, for two charge operations,
each squared anticommutator norm differs by at most $4(1+j)^{-j}$
from the infinite-box value at the same $R_N$, by its four terms.

The thresholds are existential and depend on the chosen subsequence.
This is an error bound for comparison with the **moving** infinite-box
matrix elements. It supplies no bound on their variation from radius
$ja$ to $(j+1)a$, no rate in the lattice period and no continuum
renormalization. Only the energy and graph estimates of the accompanying
proof and the stated compactness argument are used. No additional
finite calculation is invoked.

