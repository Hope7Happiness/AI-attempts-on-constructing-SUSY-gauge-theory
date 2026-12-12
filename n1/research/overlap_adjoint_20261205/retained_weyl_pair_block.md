# One physical block with a retained Weyl pair and connected gluino sources

Issue #305, adjoint overlap C15. Li Botao, operator. OpenAI Codex, derivation. Input main `320548f0cac30695c044055822db72e42cfc2136`. In the original zero-mass thermal Majorana integral, keep two actual coarse Grassmann coordinates unintegrated and include any finite number of fine [physical valence insertions](physical_valence_rows.md). The following physical block has an explicit input domain for the conditional density, an output in that same domain, and a uniformly bounded field logarithm there. Its coarse gauge law is the full massless vacuum gauge marginal.

### Retained coordinates and their input coefficients

Choose a ternary block width $b$ with physical spacing $ab\ge\ell>0$. For example $a=(32\cdot3^n)^{-1}$ and $b=3^{n-1}$ give a step from $1/96$ to $1/32$ at every $n\ge1$. At the output select a real unit site-color row on the coarse lattice and both spin coordinates in one of the original Weyl spaces in the order where its charge block has $C_{12}=1$. This selects a normalized pair of the actual blocked Majorana field. A frame is external test data and transforms with the gauge field. Color indices can be contracted at the anchor to obtain invariants. Select the input row by pulling that same real row back through the actual one-step gauge-covariant coisometry. It still has norm one and preserves the same charge block. If several successive steps are used, start with one outer frame and pull it back recursively at all preceding levels. Take a deterministic outer frame or one measurable in the corresponding outer links. The input frame of the next kernel is then fixed by the incoming gauge links.

Insert fine ordinary gluino rows multiplied on the right by $D D_{a\mu_i}^{-1}$ at physical valence masses $\mu_i\ge\mu_*>0$, with $0<a\mu_i\le1/2$; the action mass stays zero. Their physical quadrature norms are bounded by $M_i$ as in the valence theorem. They are marked at the fine level and have no auxiliary block noise. Full auxiliary integration except for the displayed pair gives the polynomial density in its canonical coordinates $\chi_1,\chi_2$ and the external odd sources. In units of the original massless vacuum conditional on the incoming links write it uniquely, with source coefficients on the right, as
$$
 A+\chi_1B_1+\chi_2B_2+\chi_1\chi_2 H .
$$
Here $A,H$ are even and $B_1,B_2$ odd in the external sources. Grassmann integration over the pair takes the coefficient of $\chi_1\chi_2$. Equivalently extract this density by inverse Fourier transformation in the two pair tags of the full source integral, with kernel $e^{\zeta_1\chi_1+\zeta_2\chi_2}$. In particular $H$ is the marginal valence generating function, and $-A$ is its two-pair-tag coefficient. No division by a configuration Pfaffian enters the Fourier inversion.

On an invertible fine field, the mean of the unmodified retained pair has row dilation $b^{-1/2}Q_b$ and its two equal-Weyl coordinates have the identity contact on that coisometry. The original block noise contributes $c_b=(1-1/b)/2$ in addition. Thus the input at zero external sources is
$$
 H(0)=1,\qquad B_i(0)=0,\qquad A(0)=s_b=c_b+1/b=(1+1/b)/2 .
$$
This scalar is also the fixed-field ordered product of the two retained coordinates in the chosen orientation. A mixed contraction of a single retained mean and one valence source costs at most
$$
 b^{-1/2}\sqrt a\,(a\mu_i)^{-1}M_i\le L M_i,\qquad L=1/(\mu_*\sqrt\ell).
$$
Two valence sources cost at most $K M_iM_j$ with $K=1/\mu_*$. At a singular fine field every valence mean annihilates the kernel and the two bare retained tags cannot saturate its at least four coordinates. Thus every undivided coefficient of this marginal vanishes there. Integrating over the remaining links preserves the pointwise-in-fiber bounds below by domination by the true vacuum. A zero-vacuum fiber carries zero inserted density. [Normalized ternary kernel and repeated contacts](uv20_exact_blocking.md) · [Fixed-field bounds](physical_valence_rows.md).

Use the weighted sum of absolute exterior coefficients in the valence sources, with $S=\sum_{i\;\mathrm{sources}} w_i M_i$. Put $E=\exp(KS^2/2)$. For $H$ pair all valence labels. For $B_i$ one label must pair with the retained tag. For $A$ the two retained tags either pair together or take two distinct valence labels. The sum over ordered choices of two such labels is bounded by $S^2$ after inserting their weights. The fixed-field bounds and conditional integration therefore give
$$
 \|H-1\|_w\le E-1,\qquad
 \|B_i/\sqrt{s_b}\|_w\le\sqrt2 L S E,\qquad
 \|A/s_b-1\|_w\le E-1+2 L^2 S^2 E .
$$
This retains the terms coupling the unintegrated pair to the external gluinos, including their original exchange signs in the actual polynomial. In particular on
$$
 S\le\min(\sqrt{\mu_*}/8,\ \mu_*\sqrt\ell/16)
$$
all three norms are at most $1/8$. Indeed $KS^2/2\le1/128$, so $E\le 128/127$ by the geometric series, and $LS\le1/16$.

### The same domain after actual gauge and Grassmann integration

In the two displayed coordinates the original kernel for one step from $b$ to $3b$ reduces to
$$
 c+(\chi'_1-d\chi_1)(\chi'_2-d\chi_2),\qquad d=1/\sqrt3,\quad c=1/3 .
$$
Its integral over the output pair is one. To verify the reduction, extend the chosen real unit output row to an orthonormal frame and use that frame for both input spin components. Gaussian noise pairs in its orthogonal complement integrate to one, because the spin charge block and the real color-site identity separate. The selected output mean is exactly $d$ times the selected input pair by its pullback definition. Equivalently the generating function for the two output tags is that of the input at $d\zeta$ multiplied by $1-c\zeta_1\zeta_2$. This proof applies to the entire incoming polynomial, even if the other retained coordinates were coupled to the pair before their marginalization.

Let $\mathbb E$ denote conditional averaging of the incoming links given the output links in the original massless vacuum marginal. Exact Haar disintegration and multiplication by the two-coordinate kernel give, with the output coefficients denoted by primes,
$$
 H'=\mathbb E H,\qquad B'_i=d\,\mathbb E B_i,\qquad
 A'=d^2\mathbb E A+c\,\mathbb E H,\qquad s_{3b}=d^2s_b+c .
$$
For example the coefficient at zero output fields in the integral over the input receives $d^2 A$ from the incoming vacuum field term and $cH$ from its two-coordinate coefficient. The two linear slots transmit in the same order with coefficient $d$. All small and complementary gauge configurations enter this conditional average. The exact affine transformation of the scalar part implies
$$
 A'/s_{3b}-1=
 \frac{d^2s_b}{s_{3b}}\,\mathbb E(A/s_b-1)
 +\frac{c}{s_{3b}}\,\mathbb E(H-1).
$$
Its two nonnegative coefficients sum to one. For the linear slots the normalized multiplier is $d\sqrt{s_b/s_{3b}}\le1$. Thus the bound $1/8$ on each of the three input norms holds at the output at precisely the same source radius. The identities also apply with any measurable small-field/complement partition inserted in the averaging: the sum of their weighted bounds uses their conditional probabilities, which add to one.

Since $A/s_b$ lies within $1/8$ of one, $A$ is invertible in the source algebra, with $\|A^{-1}\|_w\le8/(7s_b)$. The actual field logarithm on the pair equals
$$
 \log A +\chi_1 B_1/A+\chi_2 B_2/A
 +\chi_1\chi_2\big(H/A+B_1B_2/A^2\big).
$$
The plus sign follows from anticommuting $B_1$ through $\chi_2$. Uniformly before and after the step $\|\log (A/s_b)\|_w\le\log(8/7)$, $\|\sqrt{s_b}B_i/A\|_w\le1/7$, and $\|s_b(H/A+B_1B_2/A^2)\|_w\le9/7+1/49$, using the $s$ at that level. This controls every coefficient of the connected dependence on the retained pair and the allowed valence sources. The conditional scalar body, quadratic coefficient and linear-source interactions were all obtained from the same unintegrated marginal. The test family inherits gauge covariance and the finite axial law by applying the original contact-subtracted source identity to the marked fine rows *before* the gauge conditional integration and inverse pair transformation; the block-noise contact $c_b$ must be restored in this transformation. The identity compares evaluations on the original and rotated fine rows. The valence multipliers can mix chiralities, so the rotated evaluations may use a different marked dictionary. [Original axial source identity](onsite_axial_sources.md).

The output retains one same-Weyl pair and both of its Grassmann coordinates. Its interaction can depend measurably on the coarse gauge links. Extending the invariant domain to the full unintegrated spin-color field on every site, four bare rows, local analytic gauge-coefficient norms and the running gauge parameters requires further estimates.

Signed by OpenAI Codex.
