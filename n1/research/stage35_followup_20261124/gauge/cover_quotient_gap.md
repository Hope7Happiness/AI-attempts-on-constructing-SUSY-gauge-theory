# Passing a full gap from the periodic cover to every finite torus

**24 November 2026. Exact boundary estimate; no lower bound on torus size.**

Let a complete matrix kernel \(A(x,y)\), including all internal coordinates,
be periodic under simultaneous translation of both arguments by every
period vector. Suppose its absolute block row and column sums have common
bounds
\[
 M_0\ge\sup_x\sum_y\|A(x,y)\|,
 \qquad
 M_1\ge\sup_x\sum_y|x-y|_1\|A(x,y)\|,
                                                               \tag{1}
\]
and the analogous bounds with the two arguments interchanged. Both are
finite. Extra edge orientations can be included in the internal list; the
distance in (1) is that between their integer starting sites.

Let \(\Omega\) contain one full period in each of the four directions and
let \(N\) denote that ordered list of four integer periods. A unit-modulus
character \(\varepsilon(n)\), \(n\in\mathbb Z^4\), includes the original
antiperiodic temporal sign. The full finite quotient is
\[
 A_{\Omega,\varepsilon}(x,y)
       =\sum_{n\in\mathbb Z^4}A(x,y+nN)\varepsilon(n),
       \qquad x,y\in\Omega.
                                                               \tag{2}
\]
Every summand remains. Equation (1) makes the sum absolutely convergent.

Assume the infinite-cover inequality
\[
 \operatorname{Re}\langle v,Av\rangle\ge c\|v\|^2
                                                               \tag{3}
\]
for every finitely supported complete field \(v\), with \(c>0\).
Then
\[
 \boxed{\operatorname{Re}A_{\Omega,\varepsilon}\ge c}
                                                               \tag{4}
\]
for every finite period list, with exactly the same constant.

To prove it, take any full finite field \(w\) and repeat it, with its actual
twist, on \(m^4\) adjacent copies of \(\Omega\), setting it to zero outside.
Call this finitely supported field \(w_m\). Then
\(\|w_m\|^2=m^4\|w\|^2\). For a displacement by \(n\) whole periods, the
number of retained pairs of cells is
\(\prod_{\nu=1}^4(m-|n_\nu|)_+\), where \((t)_+=\max(t,0)\).
Its deficit from \(m^4\) is at most \(m^3|n|_1\), including when some
\(|n_\nu|\ge m\). The deficit bound follows by deleting the exiting slabs
in each direction and applying the union bound to their cardinalities.

For \(x,y\in\Omega\),
\[
 |n|_1\le |y+nN-x|_1+4.
\]
Consequently the matrix with entries
\(\sum_n|n|_1\|A(x,y+nN)\|\) has row and column sums at most
\(M_1+4M_0\). The column statement follows by periodicity and the change
of variable \(x\mapsto x-nN\). The full Schur bound therefore gives the
explicit finite estimate
\[
 \left|\langle w,A_{\Omega,\varepsilon}w\rangle
       -m^{-4}\langle w_m,Aw_m\rangle\right|
       \le\frac{M_1+4M_0}{m}\|w\|^2.
                                                               \tag{5}
\]
The twist has absolute value one and changes none of these bounds.
Apply (3), divide by \(m^4\), and let \(m\) tend to infinity in (5).
This proves (4), without selecting a field component or deleting a winding.

## Application to the compact references

The covariant Majorana reference is defined first on the infinite periodic
cover by its full displacement kernel. Its finite matrix is precisely (2)
with the original temporal sign. The full forest coisometry is periodic
with the cell pattern and follows the same rule. Thus a local-gauge and
cosine-window accretivity proof can be performed entirely on the cover;
no window must embed in the displayed finite torus.

The gauge reference is an absolutely summable collection of closed words
over every displacement. Its infinite formal action need not have a finite
scalar value, but every derivative row is absolutely convergent by the
word bounds. At a periodically repeated compact background its full
Hessian is periodic. The chain rule for every word shows that the finite
Hessian is its untwisted quotient (2): repeated appearances of one finite
link are exactly the distinct lifted occurrences summed by (2). The same
statement holds for the finite-range normalized soft kernel. Absolute
coefficient summability permits the word sum and the derivatives to be
interchanged. Hence the curved gauge gap also passes to every finite torus.

The finite inverse decay estimate is then proved directly by exponential
distance conjugation on that torus, using its quotient kernel and the
cover row moments. Finite-volume winding sums are included in those
moments; no volume factor is introduced.
