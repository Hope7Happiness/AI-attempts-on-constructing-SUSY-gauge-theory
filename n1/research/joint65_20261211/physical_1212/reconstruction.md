# Reflection and the vacuum sector with collisions inside each half

Li Botao (李博滔), operator. ChatGPT GPT-6 /root, internal AI author.
Issues #270 and #305. Input b269cb361075db617fe1ebf15dbb9d66de2fc45b.
Use the joint spacing and volume limit of [products](products.md) on
the original Wilson and adjoint overlap laws. Only the resulting
four-space limit is reconstructed. The following extension of the
singlet construction is important because normal ordering within
each vertex alone does not remove internal singularities *between*
vertices in the same half.

## 1. The form, including every internal contraction

Use finite linear combinations of the ordered positive-time tests
of the products theorem, with invariant color contractions contained
in each half. Each support is compact, a distance $\epsilon>0$ from
the plane after taking the minimum over the list. Reflection reverses
the order, conjugates coefficients, changes sign for every temporal
curvature index, and uses the spin matrices of
[Wilson §1](../seventy_1212/action/README.md) and
[overlap §4](../graded_1212/tangent.md). In particular put $w=|p|$
for spatial momentum $p\ne0$. The cross spin matrices, with the
exponential $e^{-w(t+t')}$ removed, are respectively
\[
 C\,\frac{1+i\gamma_0\gamma_j p_j/w}{2}\,C^\dagger,\qquad
 C(1+i\gamma_4\gamma_j p_j/w)C^\dagger.
\]
The matrices inside the conjugations have nonzero eigenvalues 1
and 2 respectively, by the Clifford relations. For curvature use
the spatial polarization projector $(\delta_{ij}-p_i p_j/w^2)/(2w)$
with curls on both ends. Temporal derivatives act on $e^{-wt}$,
spatial derivatives on the spatial plane wave. Reflection of an
additional time derivative contributes the chain-rule sign. These
Gram kernels come from the scalar spatial transform
$e^{-w(t+t')}/(2w)$ and have no cross contact.

In one half choose a partial matching of all its slots, and use the
internal extended distributions of [the same prescription](currents/extension.md)
on its paired slots. Insert the above one-leg waves on its remaining
slots, in order. Smear against the full joint test, keeping the
momenta of the remaining slots free. Permute the internal pairs
with the Grassmann sign, then sum over partial matchings.
On $r$ remaining boson and $q$ remaining spin slots take the usual
orthogonal symmetrization and antisymmetrization with multiplier
$\sqrt{r!\,q!}$. This is precisely the permanent and determinant
normalization of the ordered contractions. The zero-slot term is
the full internally extended expectation.

These vectors are square integrable. Differentiating the test times
the waves in the finite seminorm (1) of the products proof costs a
polynomial in the sum of the $w$'s times $e^{-\epsilon\sum w}$.
At zero the spin factors are bounded and the curvature costs
$C\sqrt{w}$ per slot, including electric polarization. The measure
is $d^3p/(2\pi)^3$ per slot. Hence all polynomial energy weights
are allowed. Factorization of the extension on the separated
halves and adjoint reversal imply that the reflected functional
is the inner product of those sums. Explicitly, for two fixed
internal matchings the remaining ordered spin permutation contributes
its sign, because reversal on the left cancels the sign of nesting
the identity cross matching. The remaining boson permutations all
have positive sign. Every full matching has precisely these two
internal restrictions and one cross permutation of each species.
Thus arbitrary linear combinations, including odd vectors, give
the squared norm. In particular **only** factorization on separated
groups and adjoint compatibility of the chosen internal extensions
are needed for this positivity result. Contact terms need not
be positive separately. Without separation from the plane this
proof does not define a boundary field.

This verifies the positive diagonal hypothesis in
[November GChess.lean, coreSchwarz, lines 24–33](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/SU5/Reconstruction/AllGrades/GChess.lean#L24-L33).
That lemma assumes a complex module and a sesquilinear form with
nonnegative diagonal for every element. The proof represents the
kernel by vectors and applies the norm inequality. Here the
representation has just been constructed, with the original
odd reflection signs and arbitrary collision distributions inside
each half. For any two such tests the squared absolute cross
reading is at most the product of the two reflected diagonal
readings. No positivity of the bare overlap transfer is invoked.
At finite $a$ all inter-half stencils vanish for sufficiently small
$a$, the internal stencils remain inside their own halves and
(8) of the products proof passes the actual signed polynomial to
this Gram form. In particular the lower limit is nonnegative
even when both tests require diverging local counterterms.

## 2. Identification of the completion and the field operators

Allow the root-transported invariants of the products theorem as
well as single-site invariants. By choosing distinct time intervals
for independent elementary slots we recover the entire invariant
tensor space. Indeed products of one-leg packets are dense before
the compact color projection. On compact momentum annuli the
spin matrices span their ranges and the curls span the transverse
plane, with bounded local right inverses. A nonnegative smooth time
smear inside each chosen interval has strictly positive Laplace
transform on the annulus. Spatial Fourier transforms of compact
smooth functions are dense with any fixed polynomial weight by
smooth momentum approximation followed by spatial cutoff of the
inverse transforms. Then exhaust the annuli. Projecting by the
compact adjoint action commutes with translations and the graded
permutations. To isolate a desired tensor from the corresponding
field word, remove the lower tensor terms inductively. At distinct
times each internal contraction is smooth and contractions of an
invariant tensor again give invariant tensors. Thus the isometric
image is dense in the color singlet Fock space. It is nonzero even
off the vacuum. For example the tensor $\delta_{ab}$ times two
identical nonzero curvature packets has positive squared norm.

Time translation away from the plane multiplies each unpaired
wave by $e^{-w t}$, since internal distributions are translation
invariant. Hence the energy is the sum of these $w$'s. Likewise
spatial translations have the sum of the same momenta. Their
joint spectrum is forward by the triangle inequality. On the
one-particle space the corresponding Minkowski distributions are
obtained from the positive massless cone measure
$2\pi\,1_{p^0>0}\delta(p^2)d^4p/(2\pi)^4$ by taking a curl at each
end of the potential metric or the spin derivative with the above
coefficient. In a frame with temporal polarization zero the two
curl kernels of the metric agree with the spatial projector:
the longitudinal and temporal parts of the difference are sums
of tensors containing the null momentum on at least one end and
vanish under that curl. The spin numerator transforms by the Clifford
intertwiner and $S^T C S=C$ for the spin lift $S$. These facts,
invariance of the cone measure, and the tensor change of the test
show that translations and the proper time-oriented spin group act
by isometries before quotient. The inverse is supplied by the
inverse transformation. Continuity on smooth compact tests and
then density give strong continuity. Tensoring and projecting
give the action on the same completion. At Euclidean collisions
Spin(4) covariance follows instead from the radial scalar before
the continuation in the independent edge parameters. The lattice
subtraction matches every allowed Taylor moment to this prescription.
Thus no residual electric versus magnetic splitting is inferred
from lattice rotations alone.

Use the real-time Wick operators of these waves, on the intersection
of all energy graph domains. The precise bound from
[the two-route domain proof §3](../seventy_1212/action/domain.md)
for a degree $d$ monomial with $k$ total derivatives can be taken as
\[
 \|(1+H)^s O(f)\psi\|
 \le C_{s,d,k}\sum_{i=0}^{s+3d+k+4}\|\partial_t^i f\|_1
                 \|(1+H)^{s+3d+k}\psi\| ,\qquad s\in\mathbb N .
\]
Indeed between unit energy blocks $l,j$ set $M=2+l+j$. Curvature
waves cut at $M$ have squared norm bounded by $C\int_0^M w^3 dw$
and weighted squared norm with an extra $w^{-1}$ by
$C\int_0^M w^2 dw$. A boson annihilation costs the weighted norm
times $\sqrt{(d+1)M}$ and creation adds the unweighted norm. The
spin wave squared norm costs $C\int_0^M w^2 dw$ by CAR. Each derivative
costs at most $M$. Normal ordering keeps every participating incoming
or outgoing energy below $M$. The resulting $C M^{3d+k}$ bound is
deliberately enlarged. Applying the block commutator inverse in the
linked proof $s+3d+k+4$ times gives summable weighted rows and columns.
Separated products of smeared slots with compact color contraction
have the iterated bounds. The adjoint test acts on the same domain,
which proves closability. The one-particle graded commutators are
derivatives of the difference of positive and negative frequency
massless waves. In three space dimensions the scalar difference,
apart from the Fourier factor $-i$, is
$[\delta(t-|x|)-\delta(t+|x|)]/(4\pi |x|)$, by the radial sine
integral. Its support and hence that of all derivatives is causal.
For Wick products first separate slots within each support by
small displacements, subtract the internal pairings and pass to
coincidence on smeared normal products. The same block bound is
uniform in the displacements because they add only phases. On
bounded-energy blocks each phase converges by dominated convergence,
and the weighted summable rows give strong convergence on the
smooth domain. Thus spacelike separated operations graded commute.
This argument works also for compact products whose entire supports
are spacelike to one another.

On strictly ordered positive Euclidean time slabs the Wick functions
of these operators, with heat evolution between slabs, give the same
graphs by the one-leg Laplace formula. The heat factors make each
cross momentum integral convergent. At a collision internal to one
half the preceding Gram-vector construction specifies the Euclidean
product including its local counterterms. A collision prescription for
Euclidean time-ordered products is distinct from restricting a
Wightman distribution to a diagonal. No second spectrum or arbitrary
additive shift of the energy is used.

## 3. Sector and clustering

Only the zero-particle sector has total energy zero since the sets
with every $p_i=0$ have measure zero in all positive degrees.
For two vectors in any fixed nonempty degree the translated matrix
element is the Fourier transform, in the total spatial momentum,
of an integrable density. To see this integrate the product of the
two wave functions over all but the last momentum, setting the
last equal to the total minus the others. Its $L^1$ norm is bounded
by the product of the two $L^2$ norms. Therefore it vanishes at
infinite spatial translation by the Fourier decay of $L^1$ functions.
The degree tails are uniform by Cauchy–Schwarz in the direct sum.
For arbitrary vectors the only remaining matrix element is their
vacuum projection. This gives spatial clustering for local words
and bounded operations in this vacuum representation. The sector
used for the charge problem is generated from this vector by
compactly supported invariant operations, with no imposed wall,
string or external color flux. No spectral gap is used.

The same statements for the interacting vacuum require new input.
In particular for the fixed four-space dictionary used here every
separated Wick prediction, **including all contractions between
composites**, is the entire answer. D05 and hence the D11 interaction
clause cannot be satisfied by this sequence. Neither local
reconstruction nor the charge calculation discards that limitation.

For the real-time local-word domain used in [the charge argument](charges/README.md),
the analogous density proof uses time profiles supported sufficiently
close to zero on each fixed annulus. In detail, a nonnegative
unit-integral profile supported in $|t|<1/(2R)$ has transform differing
from one by at most $w/(2R)$ for $w\le R$. Its translates have an extra
unit phase. Hence they can be put in disjoint compact time intervals
with the same lower bound. Take spatial tests as in §2, then project
elementary products supported in their compact union to the color
singlet. Wick contractions of these independently smeared slots are
finite scalars multiplying shorter invariant products. Induction
therefore gives density of the real-time word domain, with the same
permission for invariant compact products as in §2. It is invariant
under multiplication by another such product. Infinitesimal translations
differentiate its test slots by the energy bounds, so every momentum
component also leaves this domain invariant.
