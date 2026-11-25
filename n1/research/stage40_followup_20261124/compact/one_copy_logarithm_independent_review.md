# Independent review: the all-degree one-copy connected logarithm

**24 November 2026. Human operator: Li Botao. AI reviewer: ChatGPT,
GPT-6 Astra Pro, compact-covariance agent.**
The theorem was authored by the separately running
hierarchical-source/extraction agent. This is an independent AI review,
not external human refereeing or formal verification.

Reviewed theorem:
[one_copy_connected_logarithm.md](../extraction/one_copy_connected_logarithm.md).
Its integrated bad-block input has the separate review
[one_copy_bad_block_independent_review.md](one_copy_bad_block_independent_review.md).
Its complete fine Majorana input is reviewed in
[global_interaction_independent_review.md](global_interaction_independent_review.md).

## Verdict and exact scope

**The abstract all-order grouping theorem passes.** Under its complete
elementary norm condition \(\varepsilon\le b/4\), the exact one-copy
integral has polymer norm at exponent \(2b\) and connected-logarithm
norm at exponent \(b\), each bounded by \(\varepsilon\). All canonical
fermion/source coefficients, the scalar coefficient, and the actual
forest Haar integrals remain present.

The companion
[one_copy_parameter_selection.md](../quartic/one_copy_parameter_selection.md)
now supplies the actual residual, tail, bad-region and source
parameters. Its separately attributed
[parameter review](../extraction/one_copy_parameter_independent_review.md)
was written by the hierarchical-source/extraction agent, reviewing
the response-pair agent's assembly. The present reviewer checked the
completed schedule and its scope against the abstract hypothesis;
the detailed parameter proof is credited to those separate documents.
It supplies a positive, volume-independent one-step domain.

The specialization in the reviewed file is explicitly uniform over
fixed real coarse backgrounds. Its section 8 correctly leaves actual
connected coarse-background dependence open. This pass therefore
does not close C12 or C13.

## 1. Exact integration objects and factorization

Each bad component carries a coefficient-valued measure on its entire
collar, including all 732 real coordinates and all 80 nonroot forest
Haar variables at every cell in that collar. Distinct allowed bad
collars are disjoint. The reference outside them is the normalized
good-cell Gaussian times normalized Haar.

Each weak label occurs at most once in the exact product. Its support
includes every fluctuating coordinate, retained endpoint, original
source endpoint, and any explicitly assigned connecting path.
Short weak factors that touch an actual bad center vanish through
their complete good indicator; the corresponding strong factor is
already in that center component's measure. A long weak label that
joins two bad collars remains in the exact product.

Expanding the weak-label product gives a graph of elementary objects,
with an edge precisely when their full supports meet. Distinct graph
components have disjoint integration variables. Their integrals
therefore factor, even though a bad-block measure need not factor
inside its own collar. This uses the declared reference and the
disjoint block measures, not a factorization of the correlated physical
gauge law.

This establishes the exact hard-core polymer identity. The original
restrictions on distinct weak labels and disjoint bad collars remain
in each exact activity. They are dropped only in a nonnegative upper
bound.

## 2. Total variation and the first tree sum

The even coefficient algebra is commutative and its complete
canonical coefficient norm is submultiplicative. Consequently a
component integral is bounded by the product of the coefficient total
variations of its bad measures and the uniform coefficient norms of
its weak labels. Integration over the remaining probability measures
adds no factor.

Write \(w(Y)\) for an elementary norm majorant with its label retained.
For a chosen root label the nonnegative tree recursion is

\[
 T_{n+1}(Y)=w(Y)e^{2b|Y|}
    \exp\!\left(\sum_{Y'\cap Y\ne\varnothing}T_n(Y')\right).
\]

If \(T_n(Y')\le w(Y')e^{3b|Y'|}\), its exponent is at most
\[
 |Y|\sup_x\sum_{Y'\ni x}w(Y')e^{3b|Y'|}
 \le |Y|\varepsilon\le b|Y|.
\]
The induction therefore gives
\(T_n(Y)\le w(Y)e^{3b|Y|}\).

For an unordered connected collection, selecting one root produces
the factor \(1/(k-1)!\) from the ordered enumeration of its other
labels. The exponential recursion is exactly the enumeration of
unordered children with those factorials. Repeated labels in the
majorant add positive terms; they do not omit an original distinct-label
configuration. Selecting any root whose support contains a specified
cell can only overcount a component containing that cell.

Using \(e^{2b|\cup Y|}\le\prod_Y e^{2b|Y|}\) proves
\[
 \sup_x\sum_{P\ni x}e^{2b|P|}\|z(P)\|\le\varepsilon.
\]
No factorial in retained or source degree has entered this argument.

## 3. Hard-core logarithm and its branch

The primary combinatorial input was independently opened and checked:
Fernández--Procacci,
[arXiv:math-ph/0605041](https://arxiv.org/pdf/math-ph/0605041),
Proposition 5, equations (4.3)--(4.6), and condition (2.15).
Here the incompatibility is exactly intersection of whole polymer
supports, including self-incompatibility. Thus the hard-core connected
graph coefficient is bounded by the number of spanning trees of the
intersection graph. No soft-interaction version is assumed.

Apply the preceding tree recursion to polymer vertices, now with
weight \(e^{b|P|}\|z(P)\|\) and proposed majorant
\(e^{2b|P|}\|z(P)\|\). The overlap sum is bounded by
\[
 \sum_{P'\cap P\ne\varnothing}
       e^{2b|P'|}\|z(P')\|
 \le |P|\varepsilon\le b|P|.
\]
Rooting the resulting connected cluster at a polymer containing the
specified cell proves the asserted logarithm bound at exponent \(b\).

Finite label and coefficient restrictions can be removed by the
uniform nonnegative absolute sums. The complete even algebra may
therefore contain all Grassmann degrees and convergent power series
in commuting marks. The convergent logarithm starts at zero when
elementary weights vanish. At the actual real zero-source law the
integral is positive; continuation from zero weights selects its
ordinary real logarithm.

## 4. Scalar normalization and complete sources

The exact factor \(p_r^{V_c}\), coordinate determinant, Haar constants,
Berezin normalization and the constants of every fine Pfaffian atom
are kept outside the relative integral. The scalar part of its
connected logarithm remains inside. Its bound
\[
 |\log\Xi(0,0)|\le V_c\varepsilon
\]
is explicitly extensive and is not used as an activity with uncharged
whole-volume support.

Only the exact retained quadratic at the stationary field is extracted.
The original-source/retained term and original-source contact remain
in the actual integral, with all forest dependence. Reducing strictly
positive original-source radii multiplies every nonempty source
monomial by its genuine radius factor and deletes no coefficient.
The retained radius remains two.

The complete non-Gaussian fine logarithm, including its scalar term,
can be inserted through globally weak factors when its full compact
rooted norm obeys the stated smallness bound. This yields a nonempty
input ball containing the bare member. A large scalar reference change
is correctly excluded from that argument.

The normalized identity is a ratio to the zero-retained-field lifted
normalization. Recovery of the original physical partition function
still requires the complete retained Majorana integral. The proof
does not divide by a possibly singular retained Dirac matrix or
identify the two partition functions.

## 5. Remaining parameter and joint-support checks

The integrated bad estimate pays the entire collar cardinality.
Its logarithmic cost includes
\[
 n\,[\log2+1+366\log(1/\alpha)],
\]
as well as the full decoration cost, Haar count and animal count.
Replacing this by a cost only logarithmic in \(n\) would not be justified.

The actual parameter calculation must additionally pay the complete
support enlargement for every weak label, including the residual
quadratic and both scalar and retained-source long tails. Positivity
of the remaining coupling and source radii must follow after those
finite selections. These are inputs to the abstract estimate, not
consequences of the tree recursion.

For fixed real coarse background, the support bookkeeping proves
connected decay between fluctuating-variable and external-source
endpoints. The moving stationary mean and whitening matrix can
nevertheless make the coefficients depend on further coarse links.
The stronger pinned joint norm requires those background arguments
in the assigned connected supports. The comparison is recorded in
[coarse_response_scope_review.md](coarse_response_scope_review.md).

The completed parameter schedule uses the elementary bad estimate at
exponent \(3b\) with norm at most \(b/8\). The long, residual-quadratic,
and short Mayer families each cost at most \(b/32\); the original-source
and complete interacting families each cost at most \(b/64\). Hence
\[
 \frac b8+
 \left(\frac b{32}+\frac b{32}+\frac b{32}
                  +\frac b{64}+\frac b{64}\right)=\frac b4.
\]
The underlying scalar potential estimates, rather than an inverse
comparison from Mayer factors, give the required omitted-potential
bound \(3b/64<1\). The fixed-radius and degree choices are made before
the volume, with exponential tails beating the explicitly recorded
polynomial costs.

The further
[coarse-response theorem](../extraction/original_variable_coarse_response.md)
has its constants independently checked in the addendum to
[coarse_response_scope_review.md](coarse_response_scope_review.md).
It supplies full patchwise coarse Taylor responses and preserves the
remaining background-support distinction.

No all-depth membership of the complete input family, summable
physical scale accumulation, full gauge-covariant operator reduction,
or C14 physical source-normalization estimate follows from the present
review. These exclusions preserve the frozen milestone criteria.
