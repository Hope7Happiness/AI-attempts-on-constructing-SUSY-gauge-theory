# Joint low-box probabilities for arbitrary Wilson periods

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[Fold image bound (6)](wilson_random_reflections_dec12.md)
**ce08a3bb55da57838fadb77aa0df11cd6af9d122**.
The three inputs from #53 are at
**5884e998493c44981587568f31c21cfe000da252**.

## 1. The original constrained boxes

Keep periodic Wilson links on the four-torus of
integer side $N$, $V=N^4$, $\beta=4\log N/K$
for fixed $K>0$. Write $\mathbb P_{\rm g}$ for
the pure Wilson gauge probability, with weight
$\exp(-\beta E)$, $E$ the sum of fundamental
half-trace deficits. Recall the one-loop number
$b_{\rm pole}$ of [the constrained calculation (1)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_dirac_maxwell_edge.md).
For fixed $0<b<b_{\rm pole}$ choose the finite
positive $\lambda$ in (8) there so the coefficient
increases past $b$. Choose fixed thresholds
$b<b_1<b_2<b_3$ below that coefficient.

On a rectangular box $T$ with all four side lengths
in $[\sqrt\beta,2\sqrt\beta]$ use the original
constrained quadratic form
$W+\lambda D_0^\dagger D_0$ restricted to internal
bonds for the covariant Wilson half-Laplacian $W$
and to rows with all eight neighbors inside for the
mass-zero Wilson operator $D_0$. Each side counts
vertices. A spin seam in an open box is removable by
site signs. Denote the least eigenvalue by $\gamma_T$.
For **any** collection of $k$ vertex-disjoint boxes
in this range and all sufficiently large $N$,

$$
 \boxed{\displaystyle
 \mathbb P_{\rm g}\left\{\gamma_T\le b_2/\beta
             \ \text{for every prescribed } T\right\}
                            \le \exp(-c k\beta^2).}                   \tag{1}
$$

The boxes may have different sizes, and neither a
partition nor divisibility of $N$ is assumed.
This extends [the single-box and tiling estimate](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_quenched_chessboard_review.md)
to simultaneous tests needed for a nonuniform partition.

## 2. The fixed-density input

For every fixed $\eta>0$, the event in (1) for
a disjoint family covering at least $\eta V$ sites
has probability at most $e^{-c_\eta V}$. We specify
the use of the extensive input of [the single-box
proof (2)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_quenched_chessboard_review.md).
The direct sum of constrained low eigenspaces has
rank at least $\eta V/(16\beta^2)$. The upper bound
in (2) there applies without any common box tiling.
Indeed subdivide each box separately into fixed
side-$l$ cubes, retaining its boundary remainder as
bad. The low subspace has at least $1-b_2/b_3$ of
its squared mass on the remainder and the cubes
of least eigenvalue at most $b_3/\beta$, by dropping
the cross bonds and the other Dirac rows. The Neumann
$W$ spectral projection through $A/\beta$ has
diagonal trace bounded by $C_A\beta^{-2}$ on every
box. The bond heat expansion is dominated by the
scalar Neumann one by unitary parallel transport.
For the latter the interval cosine modes have squared
entries at most $2/L$ on a side $L$ and eigenvalues
$1-\cos(\pi j/L)\ge 2j^2/L^2$, $0\le j<L$.
At time $\beta$ each one-dimensional heat diagonal
is therefore at most $C\beta^{-1/2}$, and the
projection costs a further factor $e^A$.
The complementary $W$ projection takes at most
$b_2/A$ of any unit low vector's squared mass.
Choose $A$ sufficiently large. Thus at least a
fixed fraction of the full volume consists of bad
sites, by the trace estimate with the two projections.
Averaging the subdivisions over all offsets incurs
a boundary fraction at most $C l/\sqrt\beta$.
Consequently at least a fixed fraction of all
fixed-cube origins have least eigenvalue at most
$b_3/\beta$. The fixed-box result and
[the pure translation-average bound](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_maxwell_neumann_edge.md)
as applied [after (8)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_dirac_maxwell_edge.md)
give the stated exponential cost, taking $l$
sufficiently large first. No fixed-volume weak limit
is being used as a tail bound on its own.

## 3. Cutting a collection without requiring tiling symmetry

Use a translated pair of opposite reflection planes
as in [the pure link reflection proof](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/5884e998493c44981587568f31c21cfe000da252/n1/research/october_ym_majorana_20261124/wilson/signed_window/critical_mass_quenched_chessboard_review.md).
One plane bisects bonds. The other does likewise for
even $N$ and passes through a slice for odd $N$.
Discard any box meeting either plane. This increases
the probability by positivity of the pure law.
For the remaining two events on opposite sides,
reflection Cauchy–Schwarz bounds the log probability
by the average of the two log probabilities obtained
by retaining either half and adjoining its mirror.
The box events are gauge invariant. Coordinate
reflection preserves the spectrum by the spin lift
interchanging the two projected normal hops and
fixing the tangential ones. The odd-period argument
conditions on the shared slice and has the same
inequality. Reflected boxes remain vertex-disjoint.

For any given box the chance of meeting a uniformly
translated plane pair in the current direction is
at most $C\sqrt\beta/N$. Use $s_0=\lfloor N/(D\sqrt\beta)\rfloor$
independent steps in each direction for a large
fixed $D$, also choosing the retained half fairly.
Each box missed by the planes has one descendant in
expectation, since it gives two or zero. If $k'$ is
the resulting number of boxes, then

$$
                   \mathbb E k'\ge (1-4C/D)k\ge k/2 .                \tag{2}
$$

The probability is here over the random cuts.
Every final box has a corner mapping to an original
corner by the composition of folds. On each axis
the probability that the image contains a given
coordinate is at most $(9+32 N/s_0)/N$ by the
fold image bound. The four axes are independent.
A union bound on the sixteen corners per box gives

$$
                   \Pr(k'>0)\le C_D k\beta^2/V .                     \tag{3}
$$

Put $\delta=1/(4C_D)$, increasing $C_D$ if necessary
so $\delta\le1$. The contribution to (2) from
$0<k'<\delta V/\beta^2$ is at most $k/4$ by (3).
Since $k'\le V/\beta^2$, we have

$$
                    \Pr(k'\ge\delta V/\beta^2)
                            \ge k\beta^2/(4V).                       \tag{4}
$$

On these branches the boxes cover at least $\delta V$
sites. Use §2 in the iterated log inequality there,
and probability at most one otherwise. This gives
(1), including arbitrarily sparse initial collections.

## 4. A smoothed test retaining every low box

For use in a signed reflection argument construct
$0\le y_T\le1$ with

$$
       \mathbf1_{\gamma_T\le b_1/\beta}
             \le y_T\le\mathbf1_{\gamma_T\le b_2/\beta}.              \tag{5}
$$

We need an absolutely converging expansion in products
of single-bond unitary matrix entries. For each term
multiply the modulus of its coefficient by the product
of the dimensions of all its representation factors.
The sum of these charges can be chosen at most

$$
                     \exp(C |T|\log\beta),                            \tag{6}
$$

where $|T|$ counts vertices. Only internal bonds occur,
at most once each in a term.

Indeed the operator norm variation of the constrained
matrix is at most $C_\lambda$ times the largest link
chord change. Each adjoint link is Lipschitz on the
compact group, and the finite sum of restricted
weighted shifts has bounded norm and the same
Lipschitz estimate. The product inequality gives it
for the squared Dirac term. The variational principle
transfers it to $\gamma_T$. Average the indicator at
threshold $(b_1+b_2)/(2\beta)$ after multiplying each
internal link independently by a group element from
a smooth nonnegative central probability density
supported within chord $c_0/\beta$ of identity.
Take $C_\lambda c_0<(b_2-b_1)/2$. This gives (5).
The operation respects gauge changes and reversals
since the density is central and inversion invariant.

For detail, take a nonnegative smooth bump of the squared
chord divided by $(c_0/\beta)^2$, supported below one
and positive near zero, and divide by its Haar integral.
The integral before division is bounded above and below
by positive constants times $\beta^{-3}$ by the round
three-sphere volume. In a smooth chart at identity the
normalized function $\varphi$ has derivative of order
$j$ bounded by $C_j\beta^{3+j}$. Expand in the
characters $\chi_l$ of $D_l$ from the adjacent-transport
proof, with coefficients $\alpha_l=\int\varphi\,\bar\chi_l$.
For the round three-sphere Laplacian $\Delta$,
$\Delta\chi_l=-l(l+2)\chi_l$ by the radial identity
$\chi_l(\theta)=\sin((l+1)\theta)/\sin\theta$.
Applying $(1-\Delta)^4$ by integration by parts and using
$|\chi_l|\le l+1$ gives

$$
                 |\alpha_l|\le C\beta^{11}(l+1)^{-7}.
$$

Thus the character series converges absolutely to the
density by completeness of the central characters
(equivalently ordinary sine series in the class angle).
For an old link $U$ and integration variable $V'$,
$\chi_l(U^{-1}V')$ is a sum of $(l+1)^2$ products of
one entry at each argument, each of modulus at most
one. Including the stated dimension cost we pay at most
$\sum_{l\ge0\ \mathrm{spin\ labels}}|\alpha_l|(l+1)^3
\le C\beta^{11}$ per link. Take products, integrate
against the bounded indicator and use at most $4|T|$
links. This proves (6).

[Finite checks](check_wilson_disjoint_marks_dec12.py)
test the joint cut calculation, the two densities
in (2)–(4), the heat count and the Fourier powers.
This is a pure-law estimate. The signed application
must still pay for every box meeting a cut.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
