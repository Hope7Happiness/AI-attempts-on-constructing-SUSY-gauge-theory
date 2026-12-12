# Nine singular directions for every scalar component of the neutral quartet Hessian

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14. Input main __09adaa8444b7288438968e8df0dbdfe5625c39de__. Use the original thermal half overlap at $V=N^4$, with the one-quartet hypotheses of [the rough two-link opening](rough_quartet_two_link_opening.md): the two opposite low chiral quaternionic lines span a reducing projection $P$, their common singular value obeys $\sigma<1/V$, the hard inverse has norm at most $AN$ and site-column norms at most $A$, and $\sup_x\|P_xP\|\le A/\sqrt V$. Let $u,w$ be unit vectors of opposite low chiralities. Assume $V\sum_{x\,{\rm sites}}|u(x)|^2|w(x)|^2\ge\delta>0$ and total fundamental Wilson deficit $E\le C_E V/\beta$ on the same original gauge field, with $\beta=3\log N/\pi^2$.

There is one fixed shape of 72 positive links and constants $c,\theta,\rho>0$ independent of the cutoff with the following property. For at least $\theta V$ translates, let $z$ be the raw left Lie coordinates of these links, in three real color components per link. At this same reference and in fixed paired orthonormal frames of $P$, take the negative-from-positive quaternionic entry $y(z)$ of $S(z)(1-S(z))^{-1}$, where $S$ eliminates $1-P$ with $P$ held fixed. For *every* real unit covector $\omega$ on the four-dimensional output quaternion, the real Hessian in the $216$ input coordinates satisfies
$$
 s_9\!\left(\operatorname{Hess}_{z}\,[\omega(V y(z))]\right)\ge c
 \qquad(|z|_\infty\le\rho) .                                           \tag{1}
$$
Here $s_9$ is the ninth singular value in decreasing order. The marked shape and translate in (1) are common to all covectors. The nine directions exhibiting the bound may depend on $\omega$. Coordinates are measured in the fixed source Lie basis $iT_i$, $T_i=\sigma_i/2$; changing to a fixed orthonormal raw metric alters the constants only. The quaternionic entry, and hence its covectors, use the real norm fixed by the original antiunitary.

### A finite set of spin and color tests

Work first in the free pointed limit at a retained site. The two constant opposite-chirality spin-color profiles, again denoted $u,w$, are allowed to be entangled in color and spin. The three color components in each Weyl spin fiber are elements of a quaternionic line. For a real unit vector $x$ in color space let $u(x),w(x)$ be the corresponding linear combinations of the three color components. The fourth-moment calculation in [the rough opening](rough_quartet_two_link_opening.md) gives
$$
 \max_{x\in S^2}|u(x)|\,|w(x)|
 \ge\|u\|\,\|w\|/\sqrt{15}.                                            \tag{2}
$$

For each missing axis $\kappa\in\{1,2,3,4\}$ take the other three axes in increasing order $(\mu_\kappa,\nu_\kappa,\rho_\kappa)$. Let $U_\kappa$ be the restriction of $\gamma^{\mu_\kappa}\gamma^{\nu_\kappa}\gamma^{\rho_\kappa}$ from the positive to the negative Weyl line. These four quaternionic maps are a real orthonormal basis for the real four-dimensional space of quaternionic linear maps between these two lines, in the norm of a quaternion. Indeed each is, up to a sign, chirality times $\gamma^\kappa$ on that line. The Euclidean Clifford identity yields
$$
 \left(\sum_{\kappa\,{\rm axes}} t_\kappa U_\kappa\right)^*
 \left(\sum_{\kappa\,{\rm axes}} t_\kappa U_\kappa\right)
  =|t|^2 1 \qquad(t\in\mathbb R^4).
$$
The maps commute with the original quaternionic structure. In the fixed frames, composing on the left and the right with the paired evaluation of $w(x)$ and $u(x)$ is quaternion multiplication, scaling *every* real direction by $|u(x)|\,|w(x)|$. Thus for each unit real output covector,
$$
 \sum_{\kappa\,{\rm axes}}
   |\omega(w(x)^*U_\kappa u(x))|^2=|w(x)|^2|u(x)|^2 .
$$
The arguments of $\omega$ here are quaternionic entries, retaining both paired spin columns. Combining with (2) gives a test with absolute scalar value at least $\|u\|\|w\|/(2\sqrt{15})$ for a rank-one color insertion $xx^T$ and one of the four axis triples.

Only six raw directions are required to replace the rank-one test. For $n$ a real unit vector put $A_n=\operatorname{ad}_{i n\cdot T}$, so $A_n^2=nn^T-1$. Use the three unit coordinate vectors $e_i$ in real color space and the three $(e_i+e_j)/\sqrt2$ for $i<j$. Since $\sum_{i\,{\rm color\ axes}}A_{e_i}^2=-2\,1$,
$$
 xx^T=\sum_{i\,{\rm color\ axes}}
   \left(x_i^2-\sum_{j\ne i\,{\rm color\ axes}}x_i x_j-\tfrac12\right)A_{e_i}^2
     +2\sum_{i<j\,{\rm color\ pairs}}x_i x_j A_{(e_i+e_j)/\sqrt2}^2 .
$$
The sum of absolute coefficients is at most $1+3/2+4\sum_{i<j\,{\rm color\ pairs}}|x_i x_j|\le13/2$, by $\sum_i x_i^2=1$. There is therefore an actual same-generator pair and triple such that
$$
 \big|\omega\big(w^*(U_\kappa\otimes A_n^2)u\big)\big|
       \ge\frac{\|u\|\|w\|}{13\sqrt{15}}.                              \tag{3}
$$
The norm bounds and the candidate list are uniform over both external profiles and the scalar covector.

### Nine disjoint copies in one shape

Fix $R$ so large that the uniform $C R^{-4}$ error in [the free mixed vertex, (4)](separated_link_quadratic_vertex.md) is at most $1/(52\pi^2\sqrt{15}\,R^3)$ in a paired chiral operator norm, enlarging $C$ to cover all 24 tests. For the successful choice $(\kappa,n)$ from (3), the scalar mixed response, on an $e$-link along $\mu_\kappa$ and an $f$-link along $\nu_\kappa$ displaced by $R$ along $\rho_\kappa$, then has modulus at least
$$
 d_0\|u\|\|w\|,\qquad d_0=(52\pi^2\sqrt{15}\,R^3)^{-1}.                \tag{4}
$$
Here and in the next paragraph the local-limit derivatives already include the factor $V$ for the original constant external normalizations. The two variable links in this test both use $i n\cdot T$.

For arbitrary link separation $l\ge2$ the scalar mixed response has upper bound $C\|u\|\|w\|/(1+l)^3$ independently of orientations and of the six real directions. Indeed the direct two-mark Wilson sign derivative is bounded after summing its two external sites by $C e^{-a l}$. For each of the two propagating terms the free inverse kernel is bounded everywhere by $C(1+|x-y|)^{-3}$ by equation (3) of the free calculation. Convolution on both sides with the exponentially localized derivative legs preserves this decay, including for separations not on a coordinate axis. The constant does not depend on $R$ or $l$.

For each $\kappa$ and $j=0,\ldots,8$ put a pair of the indicated link orientations and displacement at anchor $[9(\kappa-1)+j]L e_1$, using this time the first *lattice* coordinate vector. Take the common integer $L>4(R+2)$ so large that $8C/(1+L-R-2)^3\le d_0/2$. All 72 links are distinct. Select the nine $e$-links and nine $f$-links for the successful triple, using the same successful raw direction on each. Form the $9$ by $9$ mixed submatrix by using the former nine directions on the left and the latter on the right. Each diagonal entry obeys (4) by free translation invariance. Each off-diagonal entry is at most $C\|u\|\|w\|/(1+L-R-2)^3$ since it couples different anchors. The largest row and column sums of absolute off-diagonal entries are thus at most $d_0\|u\|\|w\|/2$. The diagonal lower bound and the operator norm bound by the geometric mean of these sums give
$$
 s_9(\text{mixed submatrix})\ge d_0\|u\|\|w\|/2 .                      \tag{5}
$$
Both selections of nine directions are isometries into the full real input tangent space, as they use distinct links. Singular values of their rectangular compression are bounded by the corresponding singular values of the full scalar Hessian. This proves the rank-nine bound independently of the sizes and signs of entries on the same link or between two selected $e$-links or two selected $f$-links.

### Transfer at the same translates for all output directions

The proof of (1) in [the rough two-link calculation](rough_quartet_two_link_opening.md) supplies at least $\theta V$ centers where $V|u(x)|\,|w(x)|\ge\sqrt{\delta/2}$ and the connection approaches identity in rooted frames on every fixed neighborhood along each cutoff sequence. Precisely, retain the large-profile sites farther than $\lfloor\beta^{1/16}\rfloor$ from plaquettes with chord exceeding $\beta^{-1/8}$. The discarded fraction tends to zero by the energy bound. The entire present shape is fixed before $N$ is increased and fits in these growing neighborhoods. From any sequence of retained centers extract subsequences with limiting constant bounded profiles $\sqrt V u,\sqrt V w$ on the translated boxes. Their norm product is at least $\sqrt{\delta/2}$ by their common center value. The same pointed convergence gives all fixed hard site-kernel entries of $D_h^{-1}$ converging to the free Green kernel. The original exponential locality of the external Wilson legs, the uniform hard site-column bound and the finite candidate list pass every mixed scalar test on this fixed shape to the free one. The rooted-frame rotations may depend on the reference; they are held fixed while differentiating its raw links and act isometrically on input generators.

The fixed-plane Schur matrix and its Weyl entry have the [uniform analytic mask control](higher_order_real_fiber_opening.md) on a fixed polydisc. In particular $V\|\partial_i\partial_j[S(1-S)^{-1}-S](0)\|\le C/V$ uniformly on this shape, including $\sigma=0$. Testing the free compressed derivatives of $S$ therefore evaluates the limits for the actual $Vy$. To check the uniform lower bound at zero for every retained center and every covector, assume a violating sequence and extract also a limit of its unit output covectors in the paired frames. Equation (5) chooses one of the finite tests for this limiting covector and profiles. Its mixed submatrix converges entrywise on the sequence, and its limiting ninth singular value is at least $(d_0/2)\sqrt{\delta/2}$. Thus for all large cutoffs the entire pencil satisfies a common positive lower bound at those same centers.

On a smaller fixed complex polydisc, Cauchy's estimate for $V S(1-S)^{-1}$ bounds all third derivatives by constants depending only on the fixed shape and the original assumptions. The real Hessian in the fixed frames is therefore Lipschitz uniformly in the unit covector and the cutoff. Decreasing $\rho>0$ once preserves half the central lower bound simultaneously on the indicated real cube. This proves (1). It is a lower bound on nine singular values of each scalar Hessian, without a requirement of definite signature or of nine fixed input eigenvectors for every output direction.

### A mean hard-column bound and local weighted profiles suffice

The same conclusion (1) holds under the following weaker assumptions. Keep the four reducing slots with $0\le\sigma\le C/V$ and the energy bound. Suppose $D_h$ is invertible on $1-P$, with the inverse extended by zero, and
$$
 V^{-1}\|D_h^{-1}\|_{\rm HS}^2\le A^2,\qquad
 \#\{x:\ V|u(x)|\,|w(x)|\ge d_1\}\ge\theta_1 V                      \tag{6}
$$
for fixed $A,d_1,\theta_1>0$. No pointwise global bounds on the profiles or the hard columns are required here.

Let $|y|_N$ be the periodic graph distance of the offset $y$ from zero. For each center $x$ sum over offsets the quantities
$$
 (1+|y|_N)^{-6}
 \left[V|u(x+y)|^2+V|w(x+y)|^2+
                   \|D_h^{-1}P_{x+y}\|_{\rm HS}^2\right].
$$
The mean over all centers is at most $C(2+A^2)$: translations preserve the sums, each low profile has norm one, the squared Hilbert–Schmidt norms of the site columns add to $\|D_h^{-1}\|_{\rm HS}^2$, and the offset weights sum to a cutoff-independent constant in four dimensions. Markov's inequality discards at most $\theta_1V/4$ centers by imposing a fixed upper bound on this weighted quantity. Remove also the $o(V)$ centers close to hot plaquettes as before. At least $\theta_1 V/2$ centers retain the lower product in (6), approach flatness on every fixed neighborhood and obey one common weighted bound.

At such centers the two rescaled low profiles and the norms of full hard columns at each offset are bounded by $C(1+|y|_N)^3$. This permits convergence on fixed boxes after gauge rotation and extraction. Because $DP$ reduces on four slots of singular value at most $C/V$, the local value of $\sqrt V Du$ is bounded by $C\sigma(1+|y|_N)^3$, by expanding $Du$ in the four normalized paired profiles; the same holds for $w$. The exponential Wilson-sign kernels applied to the rescaled profiles converge locally by polynomial domination. Thus the limits solve the free homogeneous equation and have polynomial growth. Their Fourier distributions are supported at the sole zero of the free symbol, so their site values are polynomials in $y$. Fatou's lemma gives each limiting profile finite squared norm with weight $(1+|y|)^{-6}$. A vector-valued polynomial of degree $j\ge1$ has magnitude at least $cR^j$ on a fixed positive-solid-angle part of each sufficiently large dyadic shell of radius $R$, by its nonzero leading homogeneous component. There are at least $c'R^4$ integer sites there. The weighted squared sum per shell is at least $c''R^{2j-2}$, whose sum over shells diverges even at $j=1$. Both limiting profiles are consequently constant. Their common-center product is at least $d_1$.

Every hard column at a fixed offset has bounded *full* $\ell^2$ norm. Extraction on successively larger boxes, extended by zero in rooted frames, gives weak $\ell^2$ limits. Matrix entries of $P$ at two fixed offsets tend to zero by the profile bounds and the rank four. Testing $DD_h^{-1}=1-P$ against local vectors gives the same free Green solution as in the pointwise proof, since the free kernel is trivial in $\ell^2$. Throughout the two-mark formula the hard entries are bounded by a polynomial in the source offset and both external rescaled profiles have polynomial growth. The two exponential marked legs therefore justify passage to the limit in each test. Equations (3)–(5) give the same lower bound with $d_1$ replacing $\sqrt{\delta/2}$.

For persistence on a real cube, center all exponential endpoint weights $K$ on the fixed 72-link shape. The centered polynomial bounds and fixed offsets give
$$
 \sqrt V\,\|PK\|\le C,\qquad \|D_h^{-1}K\|_{\rm HS}\le C .
$$
Indeed both follow by summing the squared local column bounds with $K^2$, which decreases exponentially away from the shape. These are precisely the two local inputs in the analytic hard inversion and Schur estimate for [the real mask calculation](higher_order_real_fiber_opening.md). For $\Delta D=K H(z) K$, $\|H(z)\|\le C|z|_\infty$, the hard preconditioned perturbation has norm at most $C|z|_\infty$; each low exterior leg in the Schur correction costs $V^{-1/2}$. Thus $V S$ and $V S(1-S)^{-1}$ stay bounded on a fixed complex polydisc. The same Cauchy and singular-value perturbation argument yields (1) on a common smaller real cube under (6). Equivalently, the proof applies directly at any family of centers with these weighted bounds, flat pointed limits, and the stated lower product, regardless of how those centers were selected.

Signed by OpenAI Codex, independent calculation, source review.
