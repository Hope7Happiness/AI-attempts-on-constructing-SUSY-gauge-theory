# Connected coefficients on the momentum conservation plane

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205, adjoint overlap, E15.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root.
Input main **fd51be19139e4eccc88401304d7f292a406dc87c**.
Use [the common threshold (1)](overlap_gap_ward_uniform_dec27.md)
at **b3304759c962df85354e03d893bc5d8774fa1279**, with its
construction, selected limits and November hypotheses. Keep
the massless SU(2) adjoint Majorana half-overlap with periodic
gauge links, four antiperiodic spin axes and trivial imposed
center, all saturated terms and the one original normalization.

* [Fibers (1)–(6)](overlap_diagonal_density_fibers_dec26.md)
  **8b774d4f37e5013115ad45d2af33023fc6f9d25b**.
* [Tempered (1)–(4)](overlap_diagonal_density_tempered_dec26.md)
  **d86d12b4a6a882aa7330ddf524ee465583071b7c**.
* [Sector identities (1)–(4)](overlap_diagonal_density_charges_dec26.md)
  **f0725bfdee9839073c1b6a4699f8b62d2b297e58**.
* [Covariance (1)–(5)](overlap_full_action_covariance_dec26.md)
  **1557853631869268666bd7bf68d3ff42cfce6106**.
* [Null operators (2)–(12)](overlap_schedule_null_operators_dec26.md)
  **bd745e458279910f444eaa5ad59139a968b680b9**.
* [Orders §§1–3](overlap_full_action_orders_dec26.md)
  **5abf7d1955d0baebcec3ca7903501f2fb9090f2a**.
* [Translations (1), (5), (9)–(10)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.

## 1. Exponential estimate including internal diagonals

Use the centered independent local polynomial labels and products
$T$ of Null operators, pulling any profile derivatives back to
their own original arguments. In every product prescription below, keep all original
singleton fields with their original global centering in all
sectors. In particular allow no degree-one numerical shift. Denote the sector expectation by $\omega_\lambda$,
its normalized formal source functional by $Z_\lambda$ and
its connected functional by $W_\lambda=\log Z_\lambda$.
Include in each slot a parameter of the parity of the field,
on the left, so the marked insertions commute. Polarize with
distinct parameters on every finite list. With parameters
removed the sign is the graded block shuffle of Orders (4).

For $n\ge2$ slots in an ordered list $I$, of fixed labels,
suppose $\Phi$ is supported on a product of translates of
fixed cubes. Write $R$ for the largest Euclidean distance
between their centers. The corresponding coefficient satisfies,
with the common $d$ of the threshold theorem,
$$
 \boxed{\displaystyle
   |W_\lambda(I)(\Phi)|\le
   C_I \exp\!\left(-\frac{dR}{2(n-1)}\right)
                  \|\Phi\|_{C^{r_I}} .}                            \tag{1}
$$
The constant and finite order are uniform on all translates and
on one full-measure set. They can depend on the cube size.

**Proof.** Start with product tests. One axis has spread at
least $R/2$. In increasing order on this axis the largest
successive gap is at least $R/(2(n-1))$. Split there into
two nonempty groups. At bounded $R$ use Tempered (2) directly
on all sublists. Otherwise, a proper signed rotation makes
the split a time gap. In the original coordinates one may
use Fibers (6) with Covariance (5). Its finite changes factor
on the two sides. For clarity, a block across a positive gap
is zero, and a block within one side restricts the test to a
common cube, possibly enlarged by a bounded amount. All slots
in a nonzero block have overlapping boxes. After restriction
the derivatives cost only fixed higher norms, and integrating
a number costs at most a fixed volume. This also proves the
uniform translated-box bound in the changed coordinates.

For every sublist meeting both sides, group the time intervals
on each side as in Tempered §2, using slabs with fixed margins.
Their products of operator norms are bounded by
$C_I$ times the individual test norms, uniformly even when
there are arbitrarily large gaps inside a side. Heat factors
between slabs contract. The gap $t$ remaining between the two
sides is at least $R/(2(n-1))-C_I$. For the projection
$(\mathsf E_0)_\lambda$ onto the one vacuum vector, the error
in replacing the heat factor by that projection costs
$$
    \|e^{-tH_\lambda}-(\mathsf E_0)_\lambda\|\le e^{-dt}.
$$
Here $H_\lambda$ is the sector Hamiltonian. The projected
answer is exactly the product of the two sublist moments with
the given shuffle. Empty sides just give the original moment.
For a finite change as above the projection gives the same
formula by its factorization and Fibers (6).

For a partition $\pi$ of $I$ with $|\pi|$ blocks, log assigns
the coefficient $(-1)^{|\pi|-1}(|\pi|-1)!$ to the product
of block moments. Replace the moments by the projected ones
and telescope each finite product. Every error has the
preceding exponential bound. The remaining sum is zero.
Indeed its formal moment series is the product of the series
on the two groups, whose log has no mixed coefficient.
This proves (1) on product tests with the product of individual
norms. To obtain (1) as stated, use a Fourier series on fixed
enlarged boxes with compact cutoffs as in Tempered §2. If $r_0$
suffices on each factor, $r_I=nr_0+4n+2$ suffices on the joint
test. The enlargement only changes the bounded loss of time.
The proof also works after any fixed local change of Null
operators (12), including derivatives and numerical blocks,
by applying the partition expansion on each sublist first.
No separation between positions on the **same** side was used.

## 2. The reduced coefficient and its derivatives

Write $\mu$ for the probability measure in Fibers. We use the
linear functional on lists
$$
              \int W_\lambda(I)\,d\mu(\lambda).                   \tag{2}
$$
In general it differs from the connected coefficient of the
original mixture. In particular no clustering of that mixture
is assumed. For a singleton, (2) is zero by the original
centering, even when the individual sector means are nonzero.

Fix one slot $j$ in $I$ and put $y_i=x_i-x_j$ for the other
positions. By translation invariance a distribution in (1)
is Lebesgue measure in $x_j$ times a distribution in the $y_i$.
Indeed all derivatives in the common variable annihilate it,
and every compact test of integral zero in that variable is
a sum of its coordinate derivatives of compact tests. This
last assertion follows by subtracting a unit-integral bump
times the partial integral in one coordinate, taking the
primitive there and iterating in the remaining coordinates.
Use any compact smooth bump of integral one in $x_j$ to read
the reduced distribution.

Use the momentum convention of a derivative on a test
$e^{\mathrm i p\cdot x}$, with Euclidean pairing. On the plane
of momenta satisfying
$\sum_{\substack{i\in I\\\mathrm{positions}}}p_i=0$ write
$W_\lambda(I;p)$ for the reduced distribution on
$\exp(\mathrm i\sum_{\substack{i\in I\setminus\{j\}\\\mathrm{positions}}}
p_i\cdot y_i)$. This is defined by a smooth partition of unity
on unit cubes of the relative coordinates. For compact sets in
the tube
$$
   \sum_{\substack{i\in I\setminus\{j\}\\\mathrm{positions}}}
                  |\operatorname{Im}p_i|<\frac{d}{2(n-1)}           \tag{3}
$$
each term and all its momentum derivatives of any fixed order
$k$ are bounded by $C_{I,k}(1+R)^k e^{-cR}$ with $c>0$.
Here $R$ is the diameter of the relative box centers including
zero. Indeed on its support the change to $x$ uses fixed
enlargements of the cubes in (1). Each momentum derivative
costs at most one power of the diameter plus a constant.
The number of boxes through diameter $R$ grows at most as
$C_I(1+R)^{4(n-1)}$. This proves holomorphy, local uniform
bounds, independence of the partition and differentiation
of (2) under the integral to every order. For real momenta
the same estimate with a factor $(1+|p|)^{r_I}$ justifies
the Fourier pairing on arbitrary Schwartz tests by inversion.
For a singleton the plane consists of zero, and the reduced
coefficient is its mean per unit volume.

Changing $j$ is a linear transformation of the relative
variables of absolute determinant one with the same common
translation. Thus the coefficient is intrinsic to the plane,
as is each homogeneous Taylor degree at its origin. In
particular a diagonal insertion with $k$ profile derivatives
takes the following form, with the marked test convention.
If a nonempty set $A$ of slots is replaced by one output,
its momentum is
$$
                        p_A=\sum_{\substack{i\in A\\\mathrm{positions}}}p_i .
$$
Multiply the reduced coefficient on the new list by the
homogeneous polynomial of degree $k$ obtained by substituting
$\mathrm i p_i$ in the differentiated test. A tangential
derivative of the output gives $\mathrm i p_A$. This follows
by Fourier inversion of the tests before diagonal restriction.
The transpose substitution sends the one remaining common
momentum constraint exactly to the original constraint, with
coefficient one. In particular no Fourier prefactor or
derivative of the common delta occurs. This rule includes
a local number on the whole list, whose reduced coefficient
is just the polynomial. A polynomial on the plane gives a
unique numerical functional on the diagonal by the reverse
substitution, since the difference of representatives is
a sum of total derivatives integrating to zero.

## 3. Symmetries and local equations

For every partition, the integral of the product of its
sector moments equals a limit of **original** moments with
the blocks translated apart. Translate each block by its own
integer multiple of a common vector going to infinity, using
different integers. Tempered (4) and its many-group version
give the pointwise limit in all good sectors, and Tempered
(2) gives domination. Use the graded shuffle once. Thus (2)
has the original linear symmetries of the products including
charge modulo four, lifted proper signed axes and antilinear
reflection with order reversal. Each of these transformations
carries separated translates to separated translates. This
does not require an individual sector to be charge invariant.
If using a covariant presentation, the same argument applies
to its linear spin action. Equation (3) makes the corresponding
equalities of Taylor coefficients legitimate.

For a centered null field $V$ on profile $f$, denote the
derivation $\partial_{\xi_{V,f}}-\partial_{X_{V,f}}$
of Null operators (7) by $\mathfrak d_{V,f}$, its numerical
right side by $b_{V,f}$. The profiles of odd fields carry
odd parameters, as in §1. For the contact system of Sector
identities (1) and its finite changes,
$$
   \mathfrak d_{V,f} Z_\lambda=b_{V,f}Z_\lambda,\qquad
   \mathfrak d_{V,f} W_\lambda=b_{V,f},\qquad
   \mathfrak d_{V,f}\int W_\lambda\,d\mu(\lambda)=b_{V,f}.          \tag{4}
$$
The identities for $Z_\lambda$ use the original numerical
coefficients on all incident subsets, first on compact
products of tests and then on joint tests by continuity.
For a linear combination of independent columns expand the
profile derivatives first. For a finite change use Null
operators (12), a finite partition operation at each order.
The logarithm is valid because the constant term of each
$Z_\lambda$ is one. Its chain rule eliminates every product
of a numerical contact with moments of untouched slots.
The remaining $b_{V,f}$ is local on the **whole incident list**
at each coefficient. The integration uses linearity of the
derivation and uniform bounds on every fixed list. For the
two supercurrents and translation, (4) holds for arbitrary
compact profiles, including all their derivatives. The
Taylor operations of §2 therefore apply to (4) as identities
on the momentum plane.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
