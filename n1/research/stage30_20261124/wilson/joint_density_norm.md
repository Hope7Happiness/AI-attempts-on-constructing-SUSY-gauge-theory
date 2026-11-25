# C10: the same full-density norm applied to the actual Wilson block

This note applies the general norm theorem proved in
[the reviewed native density note](../../milestone25_20261124/joint_density_norm.md)
to the Wilson–Majorana map in [exact_blocking.md](exact_blocking.md).
The norm and the block-operator estimates are repeated here, and every
new Wilson hypothesis is checked. The original theorem is independent
of the physical gauge action; its reference Gaussian is a device for
estimating the entire density, not a replacement physical measure.

The conclusion is deliberately the same scope as the already credited
native C10: full-density and source operator bounds, with an explicit
extensive envelope, plus a local-polymer theorem on its stated small
activity domain. It does not assert that the actual critical theory is
already in that small domain, or that the envelope stays bounded after
infinitely many steps.

## 1. Norm defined directly on the complete Grassmann polynomial

For a linear form consisting of a spinor row and finitely many source
tags, assign the size

\[
 h\|f\|_2+\sum_j\rho_j|c_j|
 \quad\hbox{to}\quad f^T\lambda+\sum_j c_j\eta_j,
 \qquad h>0,\quad\rho_j>0.
 \tag{1}
\]

For each homogeneous exterior form, take the infimum of the sum of
absolute coefficients times the products of these row sizes, over
all its finite wedge decompositions. Sum these norms over **all**
Grassmann degrees, including the scalar degree. Finally take the
supremum over the full compact gauge-link arguments. This defines
the norm of a gauge-dependent source polynomial without reference
to an integration map or to a choice of physical preimage.

In particular, a polynomial with zero scalar coefficient can have
nonzero norm. No division by that coefficient occurs.

For two such polynomials, wedge multiplication of decompositions gives

\[
 \|FG\|_{h,\rho}\le\|F\|_{h,\rho}\|G\|_{h,\rho}.
 \tag{2}
\]

If a normalized Grassmann Gaussian has covariance norm at most `M`,
the Pfaffian Gram bound and expansion over contracted versus
uncontracted rows give

\[
 \left\|\mathbb E\,F(T\chi+\zeta,\eta)\right\|_{h',\rho}
 \le\|F\|_{\|T\|h'+\sqrt M,\rho}.                     \tag{3}
\]

To check the absence of a Wick factorial, apply the determinant Gram
inequality to the full skew covariance matrix of any selected `2r`
rows. Its Pfaffian has absolute value at most `M^r` times the product
of their Hilbert norms. The sum over which rows are contracted is
the binomial expansion of the product of row sizes in (3). Summing
the wedge decompositions and taking their infimum proves (3).

## 2. Exact contact reference and its conditional covariance

At every site use the normalized contact Gaussian

\[
 d\gamma_0(\lambda)=2^{-6V}d_C\lambda\,
                       e^{-\lambda^TC\lambda}.
 \tag{4}
\]

Its covariance is `C^{-1}/2`. The actual physical blocking kernel
has mean `Q lambda/sqrt(3)` and independent covariance `C^{-1}/3`.
The identities (1) in `exact_blocking.md` show that its pushforward
of (4) is exactly the same normalized contact Gaussian on the coarse
sites. The conditional fine Gaussian has mean and covariance

\[
 \frac{Q^\dagger\chi}{\sqrt3},\qquad
 \left(\frac12\mathbf1-\frac16Q^\dagger Q\right)C^{-1}.
 \tag{5}
\]

The second operator has norm at most `1/2` and is nonsingular: its
scalar factors lie between `1/3` and `1/2`. This calculation does
not delete any of the fine Majorana variables. The proof uses only
the coisometry, charge compatibility and reality of `Q`, all of
which hold for every compact Wilson gauge field, including rough
fields and temporal seam links.

Use `h=h'=2`. Then

\[
 \frac2{\sqrt3}+\frac1{\sqrt2}
 <\frac65+\frac34=\frac{39}{20}<2.
 \tag{6}
\]

Equations (3), (5) and (6) show that the complete fermionic
conditional block has norm at most one at this fixed radius.
Conditional reference Haar integration also has norm at most one
by its probability normalization and the gauge supremum. Their
combination is the exact physical block of the full relative
density. The action, determinant and all sources stay inside that
density; none are replaced by a different sampling law.

## 3. The actual Wilson input belongs to the full-density domain

In the hopping convention, the complete source density relative
to (4) and Haar measure is

\[
 (4\kappa)^{6V}e^{-S_W(U)}
 \exp\!\left[-\frac12\lambda^TC(D_W(m)-2)\lambda
                  +\eta^TF\lambda\right].             \tag{7}
\]

In (7), `F` already contains `(2 kappa)^{-1/2}` for each source row
originally specified in the hopping-field convention. This retains
precisely the field-independent normalization fixed by
the earlier transfer construction. In the `D_W` convention replace
the prefactor by `2^{6V}` and rescale every hopping-source row as
stated in the common prescription. Both descriptions give exactly
the same normalized physical functionals.

For each direction, the operator
`(1-gamma_mu)T_mu/2+(1+gamma_mu)T_mu^dagger/2` is unitary, because
the two spin factors have orthogonal images and commute with the
unitary gauge shift. Thus

\[
 \|D_W(m)\|\le8+|m|,
 \qquad
 \|C(D_W(m)-2)\|_1\le12V(10+|m|).                    \tag{8}
\]

The subscript `1` is the matrix trace norm. For a skew matrix `A`,
its unitary two-form decomposition and (2) give

\[
 \|e^{-\lambda^TA\lambda/2}\|_h
       \le e^{h^2\|A\|_1/2}.                          \tag{9}
\]

Since `S_W>=0` on the full compact domain, (7)–(9) yield

\[
 \|\rho\|_{2,\rho_j}
 \le
 \exp\!\left[
  \{240+24|m|+6|\log(4\kappa)|\}V
  +2\sum_j\rho_j\|F_j\|_2\right].                    \tag{10}
\]

Equation (10) is the hopping-normalized density bound. In the `D_W`
convention its constant prefactor instead costs `6V log 2`.
This is a declared extensive estimate, not a uniform physical
partition-ratio bound. The actual first fine integration may
alternatively be written using `L=D_W+Q^dagger Q`; the fine packet
controls its full determinant and bordered source kernel on a
common complex radius. Equation (7) shows that no such rewrite is
needed to define the norm at a physical Dirac zero.

## 4. Volume envelope, rescaling and local activity statement

An envelope with coefficient `k` means the norm
`exp(-kV)||F||`. Products add their envelope coefficients. One
three-to-one step takes `V=81V_c`, so an input coefficient `k`
is bounded by output coefficient `81k`. After `j` steps the
coefficient is `81^j k`. This loss is explicit; it is not a
continuum induction.

For retained spinor forms of degree `r`, the deterministic mean
map through `j` steps has Hilbert norm at most `3^{-j/2}` per row.
The full degree-`r` mean contribution is therefore bounded by
`3^{-jr/2}`. Original spectator source tags keep their specified
weights. A physical smooth test has cell row `a^{5/2}` times its
sampled values, so its counting row norm is `sqrt(a)` times its
cellwise physical `L^2` norm. The same rescaling holds in the
source modules and in (2) of `exact_blocking.md`.

There is also the same conditional local-polymer theorem as in
the referenced density proof. An even activity on a connected
site set must include its **entire gauge, fermion and source
support**. Its rooted norm is the supremum over an anchor of
the sum of activity norms times `exp(a|X|)`. Products and
reblocking are regrouped exactly by connected overlap components.
The reference fibers factor by coarse cells, and each coarse cell
contains 81 fine sites. If the input rooted norm is `epsilon`,

\[
 81\epsilon\le\tau,\qquad a-\tau>0,
 \quad\Longrightarrow\quad
 \|K'\|_{a-\tau,2,\rho}\le81\epsilon.                 \tag{11}
\]

The combinatorial proof is the one in the cited norm theorem:
select the first fine anchor in each connected component, use
the product estimate (2), and spend the decrease `tau` in the
exponential support weight to sum all overlapping attachments.
Its only block assumptions are the cell reference factorization,
the contraction (3), and at most 81 preimages per coarse anchor.
Sections 1–2 and the actual Haar disintegration verify each of
them for this Wilson block. The marked-source version allows
arbitrary fixed mark size; only the unmarked background activity
is required to satisfy the smallness condition.

Equation (11) is a theorem on its stated activity domain. The
massless free quadratic need not be small relative to (4).
Nothing here assumes that it is. Establishing an actual critical
local domain, integrating the nonlinear gauge weight into it,
and closing its scale recursion remain C11–C18.

**Scope:** the norm covers every finite density, every generated
even degree, and zero scalar coefficients on the full coarse
gauge image. The product, contraction, conditional integration
and physical rescaling estimates are proved. Neither physical
massless source integrability nor an interacting continuum
construction is inferred from the extensive envelope.
