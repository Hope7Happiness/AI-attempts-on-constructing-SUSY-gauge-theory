# A full fermionic reference gap on intrinsically curved compact backgrounds

**24 November 2026. A new curved-background lemma; not a C11 closure.**

The compact link field in this note can have nonzero plaquette curvature.
It need not be gauge-equivalent to a globally small perturbation of a flat
field. Every color, spinor, site, winding and Majorana coefficient is retained.

The operator constructed here is an explicit covariant completion of the
known free reference \(D_j\). At step zero it is the physical Wilson operator.
At later steps it is a reference for the complete interaction; it is not
asserted to equal the interacting blocked Dirac kernel.

## 1. The exact covariant completion

Write the infinite-lattice free kernel as its full spinor matrix
\(D_j(x-y)\) tensored with the adjoint color identity.
Use the established common estimate
\[
 \|D_j(r)\|\le4e^{-\sigma|r|_1},
 \qquad \sigma=(2^{21}\pi^2)^{-1}.
                                                               \tag{1}
\]
For each displacement \(r\), average the ordered adjoint parallel
transports along all coordinate-order shortest paths joining its two
endpoints; duplicate permutations when a coordinate vanishes are counted
with their actual multiplicity. There are 24 permutations. Denote this
matrix average by \(\overline{\operatorname{Ad}U}(x,y;r)\).

Define the full covariant kernel on a finite torus by
\[
 D_j^{\,\mathrm{cov}}(U)(x,y)
 =\sum_{\substack{r\in\mathbb Z^4\\x-y=r\ {\rm modulo\ periods}}}
  (\text{original temporal spin sign of }r)\,
  D_j(r)\otimes\overline{\operatorname{Ad}U}(x,y;r).
                                                               \tag{2}
\]
Every winding in this absolutely convergent sum remains. Each path average
has norm at most one. Reversing a path permutes the same complete path
family, so charge-conjugation antisymmetry and the free
\(\gamma_5\)-Hermiticity are preserved. Endpoints transform covariantly
under arbitrary compact gauge transformations. For a flat connection,
(2) is exactly the corresponding shifted-momentum free operator, with its
full holonomies. At \(j=0\) the nonzero off-diagonal kernel has only the
nearest-neighbor Wilson hoppings, so (2) is exactly \(D_W(0;U)\).

Use the actual full 81-site forest average \(Q_3(U)\) and define
\[
 L_j(U)=D_j^{\,\mathrm{cov}}(U)+Q_3(U)^\dagger Q_3(U).
                                                               \tag{3}
\]
No inverse of the physical massless operator is assumed.

## 2. Explicit uniform constants and the curvature domain

Let \(M_f=4374\pi^2\), and for \(0<q<1\) define the exact lattice sums
\[
\begin{aligned}
 S_0(q)&=\left(\frac{1+q}{1-q}\right)^4
           =\sum_{r\in\mathbb Z^4}q^{|r|_1},\\
 S_1(q)&=\frac{8q(1+q)^3}{(1-q)^5}
           =\sum_r|r|_1q^{|r|_1},\\
 S_2(q)&=\frac{8q(1+q)^2(1+8q+q^2)}{(1-q)^6}
           =\sum_r|r|_1^2q^{|r|_1}.
\end{aligned}                                                     \tag{4}
\]
Choose an integer \(R\), a power of three, large enough that
\[
 R\ge1,\qquad
 R^2\ge2\pi^2M_fS_2(e^{-\sigma}).
                                                               \tag{5}
\]
These are explicit finite positive inequalities; such a power of three
exists. Set
\[
 \delta_{\rm curv}
 =\frac1{4M_fR\,[72S_1(e^{-\sigma})+288]}.
                                                               \tag{6}
\]
Assume only the intrinsic plaquette condition
\[
 \sup_p\|\mathbf1-\operatorname{Ad}(U_p)\|
                  \le\delta_{\rm curv}.                        \tag{7}
\]
A fundamental-representation bound by \(\delta_{\rm curv}/2\) is sufficient.
Adjoint-flat center backgrounds also obey (7); no fundamental gauge
weight is changed by that fact.

Prove the gap first on the infinite periodic cover, and then use the exact
cover-to-quotient estimate in [cover_quotient_gap.md](cover_quotient_gap.md).
This proves the result for every finite torus compatible with the actual
three-site cell partition and its original spin structure. No lower bound
on its periods is required. Local boxes in the proof lie on the cover,
where they are ordinary boxes even when the displayed torus is smaller.

## 3. A local compact gauge change and the full local gap

On the infinite cover, take a box consisting of \(2R\) complete three-site cells in each direction,
hence side \(6R\) in fine sites. Gauge-transform along the increasing-
coordinate tree from one corner. For an individual fine link in the box,
the resulting based loop is filled by at most \(18R\) elementary plaquettes:
move that single link past the three later coordinate segments, each of
length less than \(6R\).

The exact non-Abelian plaquette word, its unitary conjugations and the
triangle inequality give
\[
 \|\operatorname{Ad}(U_e^{\rm local})-\mathbf1\|
 \le18R\,\delta_{\rm curv}.                                     \tag{8}
\]
For any path of length \(|r|_1\) inside the box, telescoping the complete
product gives a deviation at most \(18R\delta_{\rm curv}|r|_1\).
All coordinate-order shortest paths between points in this convex box stay
inside it. Hence the nonwinding Dirac compression differs from its full
free counterpart by row and column sums at most
\[
 72R\delta_{\rm curv}S_1(e^{-\sigma}).                           \tag{9}
\]
The \(Q_3^\dagger Q_3\) kernel joins two sites in one cell by at most sixteen
forest edges; its original absolute block row and column sums are one.
Its difference from the free kernel is therefore at most
\(288R\delta_{\rm curv}\).

The infinite-lattice free matrix \(D_j+Q_3^\dagger Q_3\) has real part at
least \(1/M_f\), by the same full Fourier and cell inequality used for the
finite free family. Compression to a union of complete cells preserves
this inequality by zero extension. This is the reference in (9)–(11),
not a periodized free compression. Two sites on the cover have one integer
displacement, and all its coordinate-order paths stay inside the convex
box; there is no winding tail in this comparison. Equations (6), (9) give
the entire comparison error
\[
 R\delta_{\rm curv}[72S_1(e^{-\sigma})+288]
                        \le\frac1{4M_f}.                       \tag{10}
\]
The cover compression therefore has real part at least \(3/(4M_f)\).
In particular the conservative estimate needed below is
\[
 \operatorname{Re} L_j(U)\big|_{\rm box}\ge\frac1{2M_f}.
                                                               \tag{11}
\]
The local gauge change is unitary, so (11) holds before it as well.

## 4. Localization of the positive real part on the entire torus

On each one-dimensional cell coordinate of the cover place centers \(kR\). Between two
adjacent centers use the two functions
\(\cos(\pi t/(2R))\) and \(\sin(\pi t/(2R))\), \(0\le t\le R\).
Take their four-dimensional tensor products and make them constant on
each complete three-site cell. The resulting real functions \(h_z\) satisfy
\[
 \sum_z h_z(x)^2=1,\qquad
 \sum_z|h_z(x)-h_z(y)|^2
       \le\frac{\pi^2}{4R^2}|x-y|_1^2.                          \tag{12}
\]
Each support lies in a box of the preceding kind. This follows by
telescoping the tensor-product unit vectors along lattice coordinate
steps; a fine step changes its cell coordinate by at most one.

For any matrix, the exact localization identity has error kernel
\[
 \left(\sum_z h_z L_j h_z-L_j\right)(x,y)
 =-\frac12L_j(x,y)\sum_z(h_z(x)-h_z(y))^2.                       \tag{13}
\]
The contribution of \(Q_3^\dagger Q_3\) is exactly zero, because its two
endpoints are in the same cell. The full cover Dirac kernel is bounded by
(1), so the row and column sums of the error in (13) are
at most
\[
 \frac{\pi^2}{2R^2}S_2(e^{-\sigma})\le\frac1{4M_f}.              \tag{14}
\]
Apply (11) to each \(h_z\lambda\), sum, and use (12)–(14). This first
proves the complete cover inequality. Its row first moment is finite by
(1), so equation (5) of cover_quotient_gap.md passes the same inequality
to (2), with every winding and the original temporal sign retained.
For every compatible finite torus the uniform statement is
\[
 \boxed{\operatorname{Re}L_j(U)\ge\frac1{4M_f},\qquad
              \|L_j(U)^{-1}\|\le4M_f=17496\pi^2.}               \tag{15}
\]

The source field in this proof is the full field. It is not selected by
chirality, color, topology, gauge momentum or a retained subspace.
The condition is on the compact background plaquettes, not on the field
components.

## 5. A common analytic neighborhood and exponential inverse decay

There is also a uniform complex link-coordinate domain around every
background satisfying (7). Perturb each current link by its complete Pauli
exponential at complex component radius \(\rho\).
In this complex domain the symbol \(Q_3^\dagger\) in (3) means the unique
analytic continuation of its real-link formula: reverse transports are
group inverses. It does not mean complex-conjugating the coordinate
arguments. The same convention applies to all charge-compatible transposes.
An adjoint path of length \(\ell\) has perturbation majorant
\(e^{3\rho\ell}-1\). The full Dirac and \(Q_3^\dagger Q_3\) perturbations
therefore have row and column norms bounded by
\[
 \rho\,[12S_1(e^{-\sigma/2})+96]
\]
if \(3\rho\le\sigma/2\) and \(48\rho\le1/2\).
Take the explicit common radius
\[
 \rho=\min\left\{\frac{\sigma}{12},\frac1{96},
       \frac1{8M_f[12S_1(e^{-\sigma/2})+96]}\right\}.
                                                               \tag{16}
\]
The inverse is then holomorphic and has norm at most \(8M_f\) throughout
the coefficient polydisc. The entire fine Pfaffian is nonzero there by
invertibility of the full skew matrix \(CL_j\); its local logarithm can be
continued from the center. No claim about the physical ungapped Pfaffian
is made.

Let
\[
 T_f=4S_1(e^{-\sigma/2})+32,\qquad
 \vartheta=\min\{\sigma/4,\,[16M_fT_f]^{-1}\}.                    \tag{17}
\]
For every complex field in (16), conjugation by an exponential distance
weight changes \(L_j\) in norm by at most \(\vartheta T_f\).
Indeed the covariantized Dirac coefficients have decay at least
\(3\sigma/4\), and the perturbed \(Q_3^\dagger Q_3\) has range eight
with coefficient sum at most \(e^{48\rho}\); its first-moment cost is
bounded by 32. Neumann inversion gives
\[
 \boxed{\|L_j(U_{\rm complex})^{-1}(x,y)\|
       \le16M_f e^{-\vartheta\,{\rm dist}(x,y)}.}                \tag{18}
\]
All constants are independent of step label, volume and the chosen
curved background in (7).

## 6. The complete oriented Pfaffian logarithm without a gauge-field homotopy

The full skew matrix \(CL_j(U)\) has an explicit analytic logarithm of its
Pfaffian relative to the fixed orientation \(\operatorname{Pf}C\). For
\(0\le t\le1\), set
\[
 L_{j,t}(U)=(1-t)\mathbf1+tL_j(U).
\]
This is only an identity used to calculate the scalar prefactor; it does
not replace the physical action or any integrated field. On a real
background (15) gives
\(\operatorname{Re}L_{j,t}\ge1/(4M_f)\). In the full complex domain (16),
the perturbation norm is at most \(1/(8M_f)\), uniformly in \(t\), so
\(\|L_{j,t}^{-1}\|\le8M_f\). The same first-moment proof gives (18) for
these inverses as well. The charge-compatible skewness is preserved by
the interpolation.

The finite-dimensional Pfaffian derivative identity, with initial value
one at \(t=0\), gives the exact full formula
\[
 \boxed{\log\frac{\operatorname{Pf}(CL_j(U))}{\operatorname{Pf}C}
       =\frac12\int_0^1
       \operatorname{Tr}\!\left[
           L_{j,t}(U)^{-1}(L_j(U)-\mathbf1)\right]dt.}
                                                               \tag{19}
\]
Its logarithm is the analytic continuation supplied by this displayed
integral. Indeed differentiating the Pfaffian gives one half the trace
of the full inverse times its derivative, and its ratio to the exponential
of the right side has zero derivative and initial value one.
No inverse of the physical ungapped Dirac matrix occurs, and no gauge-field
path to a trivial topological sector is chosen.

Equation (19) retains the complete scalar vacuum factor. A connected local
background representation of the inverses, once separately proved, can be
inserted into (19) and integrated over \(t\), with the same uniform
constants. Exponential pointwise decay alone is not being called that
stronger representation.

## 7. What this does and does not settle

Equations (15)–(18) supply an intrinsic small-curvature full-fermion
reference and its analytic neighborhood. They allow the complete
non-Gaussian interaction and all original source rows to be integrated
around a genuinely nonflat compact reference. The charge and source
normalizations are those of the same full Majorana kernel.

They do not identify \(D_j^{\rm cov}(U)\) with the interacting blocked
quadratic coefficient. That difference, and every higher coefficient,
must stay in the exact interaction with its actual norm.
The intrinsic curved gauge reference, its conditional gap and the exact
staircase coarse-to-fine reconstruction are separate proofs in
curved_gauge_hessian.md and the linked compact packet; they are not
consequences of this fermion lemma.
Finally, pointwise exponential decay of (18) is not itself a connected
finite-support representation of its dependence on the entire background;
that localization is another explicit interface if that stronger norm is
required. The complete joint integration still requires those interfaces;
it is not completed by (15).
