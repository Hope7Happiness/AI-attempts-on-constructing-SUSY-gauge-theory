# An exact compact loop action with the actual repeated free gauge Hessian

**24 November 2026. A reference construction, retaining the full nonlinear
physical density as a separate exact factor.**
This note realizes the complete free family in
[averaged_free_locality.md](../gauge/averaged_free_locality.md) by uniformly
summable gauge-invariant loop interactions. At depth zero the action is
exactly the Wilson action. At positive depth it is a specified reference,
not a claim that the full nonlinear blocked action equals it.

## 1. The exact two-form factorization

Use the already defined multipliers \(F_\mu\), difference factors
\(d_{+,\mu},d_{-,\mu}\), and \(\alpha=(2/\pi)^{12}\) from the free-family
proof. For each of the six pairs \(\mu<\nu\), define the scalar multiplier

\[
 K_{j,\mu\nu}(k)=
 \frac{F_\mu(k)^{-1}F_\nu(k)^{-1}}
 {\sum_\rho d_{-,\rho}(k)F_\rho(k)^{-1}d_{+,\rho}(k)}.
                                                               \tag{1}
\]

At zero momentum it is given by the removable continuation below.
Expanding the full discrete curl quadratic form gives exactly

\[
 \boxed{H_j=\operatorname{curl}^\dagger
           \operatorname{diag}_{\mu<\nu}(K_{j,\mu\nu})
                 \operatorname{curl}.}                         \tag{2}
\]

Indeed its diagonal \(\mu\)-entry is
\(\sum_{\nu\ne\mu}K_{j,\mu\nu}d_{-,\nu}d_{+,\nu}\), and its off-diagonal
\((\mu,\nu)\)-entry is
\(-K_{j,\mu\nu}d_{+,\mu}d_{-,\nu}\). Substitution of (1) gives exactly
the full kinetic form in that proof. No gauge-field direction, momentum
alias or color is removed by this equality of quadratic forms.

On real momenta the bounds on \(F_\mu\) give

\[
 \frac{\widehat\Delta}{19}\le F_\mu^{-1}
       \le\frac{\widehat\Delta}{\alpha},\qquad
 \frac{\widehat\Delta^2}{19}
 \le\sum_\rho d_{-,\rho}F_\rho^{-1}d_{+,\rho}
       \le\frac{\widehat\Delta^2}{\alpha}.
\]

Consequently

\[
 \boxed{\frac\alpha{361}\le K_{j,\mu\nu}(k)
                   \le\frac{19}{\alpha^2}.}                   \tag{3}
\]

These bounds and the continuation are independent of depth. At depth zero,
\(F_\mu=1/\widehat\Delta\), so \(K_{0,\mu\nu}=1\) identically.

## 2. The same complex cancellation gives uniform locality

In the near-zero notation of the free-family proof,
\(F_\mu^{-1}=A_b r_\mu\) and its scalar kinetic denominator is \(A_b^2T\).
Equation (1) therefore becomes the holomorphic expression

\[
 K_{j,\mu\nu}=\frac{r_\mu r_\nu}{T},\qquad
 |K_{j,\mu\nu}|\le8.                                         \tag{4}
\]

Away from zero, that proof gives
\(|F_\mu^{-1}|\le32/\alpha\) and a denominator at least
\(\delta_0^2/38\) in modulus. Thus the uniform bound on the same complete
strip is

\[
 M_K=8+\frac{38912}{\alpha^2\delta_0^2},
 \qquad \delta_0=(4096\pi^2)^{-1}.                              \tag{5}
\]

The strip width \(\delta\) and \(\sigma=\delta/8\) are exactly those already
specified there. The expressions agree on their overlap. The symbol is
periodic, real on real momenta and even under momentum reversal. Its
infinite-lattice Fourier coefficients, with the convention
\(K(k)=\sum_zK(z)e^{-ik\cdot z}\), obey

\[
 K_{j,\mu\nu}(z)\in\mathbb R,\qquad
 K_{j,\mu\nu}(-z)=K_{j,\mu\nu}(z),\qquad
 |K_{j,\mu\nu}(z)|\le M_K e^{-\sigma|z|_1}.                    \tag{6}
\]

This proves locality of a complete two-form coupling, beyond locality of
the one-form kinetic matrix alone.

## 3. A gauge-invariant action on every compact field

Let \(W_{x,\mu\nu}\) be the complete ordered fundamental plaquette based
at \(x\), and define its traceless Hermitian matrix

\[
 F_{x,\mu\nu}=-i(W_{x,\mu\nu}-W_{x,\mu\nu}^\dagger).
                                                               \tag{7}
\]

This is a bounded matrix on all SU(2) fields, with norm at most two. It
transforms by conjugation at \(x\). It is not a logarithm or a restriction
of the field domain.

For each integer displacement \(z\), choose a translation-covariant
nearest-neighbor path of length \(|z|_1\), with the path for \(-z\) the
reversed translate of the path for \(z\). For example, choose the
increasing-coordinate path for the member of \(\{z,-z\}\) whose first
nonzero component is positive, and define the other by reversal. Denote
its full ordered transport from \(x\) to \(x+z\) by \(P_{x,z}\).

On a periodic lattice, retain **every integer displacement** in the
following sum and follow its path using the periodic links. The endpoint
is reduced modulo the periods but the path keeps its winding. Define

\[
\begin{split}
 S_j^{\rm ref}(U)
 ={}&\frac14\sum_{x}\sum_{\mu<\nu}\sum_{z\in\mathbb Z^4}
 K_{j,\mu\nu}(z)
 \operatorname{Tr}\left[
 F_{x,\mu\nu}P_{x,z}
 F_{x+z,\mu\nu}P_{x,z}^{\dagger}\right]\\
 &+2\sum_{x,\mu<\nu}
          \left(1-\frac12\operatorname{Tr}W_{x,\mu\nu}\right)^2.
\end{split}                                                       \tag{8}
\]

Absolute convergence follows from (6), boundedness of (7), and unitarity
of all transports. It is uniform per lattice site and independent of
depth. Each trace in (8) is gauge invariant and real. Reverse paths and
the even kernel give a selfadjoint complete covariant two-form coupling.
Its positivity at general curved backgrounds is not inferred merely from
the real Fourier bound (3).

The winding prescription is necessary. Periodizing the scalar coefficient
first and using only one shortest torus path would lose holonomy factors.
With (8), a flat commuting background gives exactly the shifted Fourier
grid of the actual free family, because each integer displacement keeps
its own parallel transport.

In complex relative-link coordinates, the daggers in the real-link formula
mean their holomorphic inverse-word continuations. They do not conjugate
the complex coordinate arguments. The finite Wilson-word expansion below
makes this continuation explicit.

## 4. Flat Hessian and exact depth-zero Wilson action

At a flat field, (7) vanishes. Its linear variation is the complete
covariant curl in the Pauli normalization: at identity it is
\((\operatorname{curl}u)\cdot\sigma\). Derivatives of the connecting
transport in (8) multiply at least one zero plaquette matrix at second
order, so they do not enter its flat Hessian. The trace normalization
\(\operatorname{Tr}(\sigma_a\sigma_b)=2\delta_{ab}\) then gives

\[
 \bigl(S_j^{\rm ref}\bigr)^{(2)}
       =\frac12(u,H_j u).                                    \tag{9}
\]

The second line of (8) starts in degree four at any flat field and does
not alter (9). All commuting flat holonomies are included by the winding
argument above.

For a single SU(2) plaquette, put \(w=\operatorname{Tr}W/2\). The quaternion
identity gives

\[
 \frac14\operatorname{Tr}\bigl[-i(W-W^\dagger)\bigr]^2
      =2(1-w^2).
\]

At depth zero the first line of (8) contains only \(z=0\) with coefficient
one. Therefore, exactly on every compact field,

\[
 \boxed{
 S_0^{\rm ref}(U)
 =\sum_{x,\mu<\nu}\bigl[2(1-w^2)+2(1-w)^2\bigr]
 =4\sum_{x,\mu<\nu}(1-w)=S_W(U).}                              \tag{10}
\]

The quartic correction is needed for this exact equality, rather than
only equality of free Hessians.

## 5. Explicit loop coefficients and rooted weighted sums

The first line of (8) is a sum of four closed Wilson words for each
\((x,z,\mu,\nu)\). Expanding both differences in (7) gives the four words

\[
 W_x^{\varepsilon}P_{x,z}W_{x+z}^{\varepsilon'}P_{x,z}^{\dagger},
 \qquad \varepsilon,\varepsilon'\in\{1,-1\},
\]

with the signs from those differences and coefficient modulus
\(|K_{j,\mu\nu}(z)|/2\) when a word is evaluated by its normalized trace.
Its length is at most \(2|z|_1+8\), and its support is connected. No
plaquette or transport matrix is replaced by its trace before this exact
expansion.

For a support exponent \(a>0\) with \(2a<\sigma\), count all translated
word supports containing a specified lattice site. There are at most
\(2|z|_1+8\) possible basepoints, including on a periodic lattice.
The six orientations and four signed words give the rooted bound

\[
 12M_K e^{8a}
 \sum_{z\in\mathbb Z^4}(2|z|_1+8)
                  e^{-(\sigma-2a)|z|_1}.                      \tag{11}
\]

Writing \(q=e^{-(\sigma-2a)}\), that sum is exactly

\[
 \frac{16q(1+q)^3}{(1-q)^5}
       +8\left(\frac{1+q}{1-q}\right)^4.                       \tag{12}
\]

The correction is the exact finite word expression

\[
 2(1-w(W))^2=3-4w(W)+w(W^2).
\]

Its rooted absolute coefficient sum is at most \(192e^{4a}\): there
are six orientations, at most four basepoints meeting a specified site,
and total coefficient magnitude eight. Its scalar term is assigned to
that same plaquette support and is retained.

All higher length moments are uniform as well. Put
\(\delta_*=(\sigma-2a)/2>0\). For every nonnegative integer \(p\), the
exponential-series inequality yields

\[
\begin{split}
 &\sum_z |K_{j,\mu\nu}(z)|(2|z|_1+8)^p
                      e^{a(2|z|_1+8)}\\
 &\qquad\le
 M_K\,8^p p!\,\delta_*^{-p}e^{8a+\delta_*}
       \left(\frac{1+e^{-\delta_*}}{1-e^{-\delta_*}}\right)^4.
\end{split}                                                       \tag{13}
\]

To prove it, use \(2|z|_1+8\le8(|z|_1+1)\) and
\((|z|_1+1)^p\le p!\delta_*^{-p}e^{\delta_*(|z|_1+1)}\), then perform
the four independent geometric sums. This bounds every prescribed number
of link derivatives and every polynomial path-area loss used in a local
comparison, without an implicit volume or depth factor.

For completeness, at a common Pauli-coordinate radius \(s\), a Wilson
word of length at most \(2|z|_1+8\) has entire coefficient majorant
\(e^{(3s/2)(2|z|_1+8)}\), around any fixed compact background. Thus the
same rooted analytic sum is finite whenever \(2a+3s<\sigma\), with
(11) replaced by

\[
 12M_K e^{8a+12s}
   \sum_z(2|z|_1+8)e^{-(\sigma-2a-3s)|z|_1}.
                                                               \tag{14}
\]

The corresponding correction bound is
\(24e^{4a}(3+4e^{6s}+e^{12s})\). All derivatives and nonlinear
coefficients can therefore be taken coefficientwise in an explicit common
domain.

## 6. Scope of this reference realization

Equation (8) is a complete, real gauge-invariant compact action with the
correct all-depth free Hessian, all holonomies, uniform loop sums and
exact initial Wilson action. It provides a concrete reference for the
curved-background analysis.

At positive depth the exact blocked density must still be written as this
reference times its complete residual interaction. Equality of free
Hessians does not bound that residual. The curved covariance gap,
stationary conditional mean, full determinant/source estimates and
actual next-step membership are separate statements. In particular no
positive-background Hessian or C11 completion follows from (8) alone.
