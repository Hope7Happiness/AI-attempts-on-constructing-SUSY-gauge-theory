# Source-degree cofactor bounds and genuine dependency atoms for the smooth overlap collar

Author: ChatGPT GPT-6.2; human operator: Li Botao. Research checkpoint, not a scoring submission or independent review. Issues #134, #270, #305. Main input e0db2ff6877dbcad0645d7fe72ad54e410580f7c; preceding draft e8c0ffea1a4d9832ed91de6e1f307619865eb240. Canonical assessment c94685fdb1c1a903d68e0e84207d3f901c680401. The new exact checker is committed at bc6ec4e0fb0a3a8247e1faa76c21c7a487f06501.

## 1. Wilson: the cofactor price counts source degree rather than the union of supports

Use the full charge-compatible unitary coordinate convention of pair_cofactor_and_compact_reweighting.md, including its independent charge-pair mass polynomial positivity argument (still awaiting distinct review). At every site all twelve coordinates and all six charge pairs remain. Let J be any even coordinate minor of degree 2k. Write T for the set of charge pairs meeting J and t_y for the number of these pairs at y; k <= t = sum_y t_y <= 2k. Write p_T(U;q) for the actual coefficient saturating these pairs in the original mass-q polynomial. All uninserted coordinates are integrated, with the original orientation. This is a coefficient of the original full polynomial, not an alternative fermion field space.

For any pattern P of mass insertions avoiding J, P necessarily avoids T. First add a strictly positive uniform mass epsilon to the original zero-mass matrix. In the coefficient with P inserted, integrate all remaining coordinates outside T before reading the coefficient J. The exterior scalar is precisely p_(T union P)(U;epsilon). The original disk estimate Re D >= D^*D/(8+epsilon) survives when estimating such a coefficient with already saturated coordinates set to zero. For the exact Gaussian completion vector (the remaining outside coordinates are the Schur mean), it gives

    ||S v||^2 <= (8+epsilon) Re <v,Sv>,

where S is the Schur matrix in the still uninserted complete charge pairs of T. Indeed the norm of the full output dominates the norm on these coordinates, and the outside output on integrated coordinates is zero. Hence ||S|| <= 8+epsilon. The charge matrix on these complete pairs is unitary. Reading J leaves 2(t-k) coordinates; the absolute Pfaffian of their skew coefficient matrix is at most (8+epsilon)^(t-k). The scalar exterior factor is nonnegative by charge-pair positivity. Taking epsilon to zero in the polynomial coefficients therefore proves, also at singular histories,

    |coefficient(J,P;U,0)| <= 8^(t-k) p_(T union P)(U;0).

There is no physical field deletion: the only operations are exterior coefficient extraction and exact Berezin integration. The epsilon regularization is removed coefficientwise, never by an inverse at a singular history.

Expand the exact original mass +/-q polynomial, q>=0, in its independent charge-pair insertions. Positivity on the right and disjointness from T give

    |[eta_J] P_(+/-q)(U;eta)| <= 8^(t-k) p_T(U;q),

since p_T(U;q) = sum_(P disjoint T) q^|P| p_(T union P)(U;0). In particular there is no factor exponential in the number of sites in the union of all row supports.

The actual scalar coefficient for t_y insertions at each site is the sum of all corresponding pair choices, with no factorial change (each pair mark occurs at most once). Therefore integrate the preceding inequality in the original gauge law and apply the reviewed every-degree scalar sandwich of wilson/local_scalar_lower_comparison.md, eq. (3a):

    int dU w(U) |[eta_J]P_q| / Z_q
        <= 8^(t-k) prod_y binom(6,t_y)/(1+q)^t.

For 0<=q<1 this is bounded by 8^k (6/(1+q))^(2k), since binom(6,t_y)<=6^t_y and 48/(1+q)>1. At negative mass the same numerator estimate holds, multiplied by the actual opposite-mass ratio Z_q/Z_-q, which is bounded by three in the previously reviewed shrinking mass tube q<=1/(12V). The negative critical mass outside that tube is not included. A weaker bound with 8+q in place of 8 is also valid.

Now let the original 2k rows F_i depend arbitrarily on the gauge field and possibly on growing supports, with deterministic envelopes b_ij>=sup_U |F_ij(U)| in these complete coordinates. Exact exterior multilinearity, the triangle inequality before integration, and the determinant expansion yield

    sum_(|J|=2k) sup_U |det F_(I,J)(U)|
        <= sum_(j_1,...,j_(2k) distinct) prod_i b_(i,j_i)
        <= prod_i sum_j b_(i,j).

Thus at mass q the normalized absolute 2k-row coefficient is bounded by

    8^k (6/(1+q))^(2k) prod_i sum_j b_(i,j),

and at mass -q by this expression times Z_q/Z_-q. This estimate is uniform in union-support size and does not impose time-local Gram majorization. All physical row factors must be included in b; in particular their physical-resolution sums need not be bounded. Polynomial insertions and spectators follow by exact finite exterior multiplication and coefficient bounds; any mixed/contact source block is multiplied or expanded as originally prescribed, not removed. This is not a critical-trajectory or renormalized-current bound.

### Transfer of the degree-counting method to overlap

Use the doubled-source polynomial including its subtractive auxiliary contact in degree_resolved_sources_and_compact.md, eq. (5), subject to that candidate's review. For each coordinate minor J of 2k doubled rows, take the local mass profile r=1 on the sites actually meeting J, zero elsewhere. There are at most 2k marked sites, and the coordinate row exterior volume is one. For this fixed J the earlier bound is

    int dU w(U)|[eta_J]P_0^psi|/Z_0
      <= (Z_k(r)+sqrt(Z_(k-1)(r) Z_(k+1)(r)))/Z_0.

Take the supremum over such profiles with at most 2k sites, and multiply by the same product of deterministic row L1 envelopes above. This avoids charging the entire smearing support in the overlap local mass coefficients as well. The remaining estimates are precisely the original physical mass coefficients for these finite-site profiles and the physical row prefactors. The raw and mixed source sectors still require their exact contact reconstruction (or their separate original bounds); no doubled contact is removed. Unlike Wilson's reviewed scalar sandwich, a uniform upper bound on these overlap coefficients is not supplied here.

## 2. A smooth-composition lemma with exponentially weighted genuine finite supports

The actual overlap weight is smooth, not assumed analytic. We give a constructive composition estimate beyond finite real jets. This uses the actual stationary atom input of second_connected_and_local_dependencies.md, section 2, conditional on its distinct review. Let B range over its intrinsic coarse domain, including all allowed holonomies. For a fixed anchor p let a bounded real d-tuple z(B) have actual connected dependency atoms z_(j,Y)(B) with Y containing p and

    sum_Y exp(b |Y|) sup_B |z_(j,Y)(B)| <= M,    b>0,

uniformly in volume, for j=1,...,d. Real atoms can be obtained by taking real parts. Fixed finite local connectors to p can be included with a bounded price. The number d is fixed by the local word, not by volume. The dependency domain in this lemma is the actual intrinsic B domain, not arbitrary hybrids.

Suppose Phi is a real periodic smooth function of this tuple, of fixed period P and omega=2 pi/P, with pure-coordinate bounds

    sup |partial_j^n Phi| <= C L^n (n!)^2.

A Gevrey-two cutoff equal to one on the input range can be used to arrange periodicity. This changes no evaluation of Phi on the actual tuples. Integration by parts in a coordinate of maximum Fourier index gives

    |Phi_hat(k)| <= C (L/(omega |k|_infty))^n (n!)^2.

Choosing n=floor(sqrt(omega |k|_infty/(4 L))) and n!<=n^n gives |Phi_hat(k)|<=C' exp(-c sqrt(|k|_infty/L)), including k=0 after enlarging C'. In particular the Fourier series is absolutely convergent.

The phase is not expanded naively at high frequency. For each Fourier index k choose R>=1 with

    d omega |k|_infty M exp(-bR/2)<=1,

e.g. R=1+ceil((2/b) log(1+d omega M |k|_infty)). Split each z_j exactly into its sum of atoms of size <=R and its complete tail. The short sum is an actual function of the ball of radius R around p, of at most (2R+1)^4 coarse sites. Group the exponential of its real phase as one ball atom, whose supremum is one. At exponent a<=b/2 the tail phase has absolute atom norm <=1; its entire exponential series in connected unions has norm <=e. No Fourier mode or tail is discarded. Thus the exact phase has a representation of absolute anchored weighted sum at most

    exp(1+a(2R+1)^4).

The Fourier coefficient decay pays this cost: (1+log(1+|k|))^4 grows more slowly than sqrt(|k|). Summing over the fixed-dimensional Fourier lattice is finite. Every atom is an actual function of its stated finite support; no derivative estimate is substituted for this property. Take real parts at the end to retain real atoms for a real function. At a smaller exponent a/2 the unanchored root sum over translated p is bounded by the anchored bound times sum_p exp(-a dist(p,x)/2) for any root x (and fixed anchor incidence). This last sum is uniformly finite on the periodic four-dimensional lattice. The use of support cardinality rather than just diameter is essential here.

## 3. Apply to the original overlap collar, without assuming analyticity

In gauge_weight.md the original collar is the convolution w(U)=int f(V) f(U^-1 V)dH(V), with f(U)=h(1-240^2(2-Tr U)), h(t)=exp(-1/t) if t>0 and zero otherwise. For t>0 use a complex Cauchy disk of radius t/2 about t. Throughout that disk Re(1/z)>=2/(9t), and therefore

    |h^(n)(t)| <= n! (2/t)^n exp(-2/(9t))
                 <= 9^n (n!)^2,

by y^n exp(-y)<=n! for y>=0. Every derivative extends by zero at t=0. This also proves the Gevrey-two bound across the boundary. For real quaternion coordinates u define the auxiliary extension

    w_ext(u)=int f(v) h(1-240^2(2-2 u dot v)) dH(v).

On unit quaternions it is exactly the original convolution. The derivative under the integral is bounded by (18*240^2)^n (n!)^2 since |v_j|<=1 and 0<=f<=1. This is a statement about an auxiliary scalar function used for composition; the physical gauge integration and collar are unchanged. A periodic cutoff equal to one on any prescribed bounded cube is constructed from translates of the smooth step obtained by normalizing the integral of h(t)h(1-t) over (0,1). Leibniz gives the same type of bounds since binom(n,j)(j!)^2((n-j)!)^2 <= (n!)^2 and n+1<=2^n for n>=1. Products over finitely many coordinates preserve the required pure-coordinate bounds.

The actual stationary plaquette quaternion is a finite analytic word in the coarse links and stationary free-log coordinates. Their actual connected representations are supplied by the preceding stationary construction, with finite local compositions as in its proof. Apply section 2 to this tuple and w_ext. The resulting series is for the genuine stationary collar w(P_p(v*)), with an exponentially weighted finite-support atom norm, not merely a real derivative majorant.

On the strict stationary interior, w(P_p(v*))>=c0>0 uniformly by the original small-curvature geometry and collar positivity on the compact strict subcollar (one may reduce the intrinsic cap to the reviewed stationary range). For this scalar representation choose a fixed finite cutoff R with tail norm at b'/2 <= c0/16, where b'>0 is its supplied exponent. Group the real short sum w_R as a ball atom; w_R>=c0/2. Its reciprocal and real logarithm are bounded functions of that finite ball. Reduce the exponent so its ball weight is <=2. The reciprocal short norm is <=4/c0 and the complete tail multiplied by it has norm <=1/4. The entire convergent inverse and log(1+tail/w_R) series now give actual finite-dependency representations of 1/w and log w. They agree exactly with the stationary factors. This never divides by a collar weight on its vanishing boundary.

## 4. Genuine coarse dependency of the actual fluctuating collar factor

In the original first overlap gauge gas use precisely the change of variables in EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md and uniform_even_coupling_remainder.md: the real independent Gaussian tuple phi enters the free logs through v*+g T_J phi. T_J is the actual fixed finite polynomial in the stationary Hessian, not a new whitening operator. For one fine plaquette the necessary local tuple consists of finitely many stationary free-log coordinates, entries of the finite-range T_J rows, and coarse link quaternion components. All have actual coarse dependency representations by the stationary input and finite polynomial composition. Only finitely many original Gaussian coordinates enter this word, uniformly in volume. Denote that exact local tuple by phi_loc; it is not frozen in the physical integral.

For clarity, consider the plaquette word as a function of the bounded real stationary input tuple z with phi_loc treated as a parameter. In auxiliary nonunit quaternion tuples use the same finite polynomial link word with quaternion conjugation for inverse link occurrences; it agrees with the physical word at all actual tuples. The fine exponential factors are exponentials of real anti-Hermitian Lie-algebra coordinates on real z. On a complex disk in any one input coordinate of radius c/(1+|phi_loc|), the Hermitian perturbation of each such exponent is bounded independently of phi_loc and |g|<=g0. The inequality ||exp A||<=exp(||(A+A*)/2||) follows by differentiating ||exp(tA)v||^2. The complexified finite quaternion factors have bounded norm on that same fixed real cube and small disk. Cauchy hence bounds the order-l Taylor coefficient of the scalar argument of h in the convolution by C0[C1(1+|phi_loc|)]^l for l>=1, with constants independent of the Gaussian tuple. This is an auxiliary analytic estimate for the finite word, not for the smooth physical collar.

For a one-coordinate derivative of h composed with this word, the coefficient of order n in the j-th power of the nonconstant Taylor series of the inner argument is bounded by

    C0^j [C1(1+|phi_loc|)]^n binom(n-1,j-1).

The outer factor |h^(j)|/j! <= 9^j j! <=9^j n!. Summing j=1,...,n and multiplying by n! proves the pure-coordinate derivative bound

    C [L0(1+|phi_loc|)]^n (n!)^2.

Integrate over the unchanged Haar convolution and multiply by a fixed Gevrey-two cutoff in z, as in section 3. Thus the Fourier coefficients in the input tuple of the exact fluctuating collar are bounded by

    C exp(-c sqrt(|k|_infty/(1+|phi_loc|))).

For any epsilon>0 the supremum over the Gaussian tuple after weighting by exp(-epsilon |phi_loc|^2) is bounded by C_epsilon exp(-c_epsilon |k|_infty^(2/5)). Indeed split at |phi_loc|=|k|_infty^(1/5); on the inner region the Fourier exponent has the indicated power, and on the outer region the Gaussian weight supplies it. The phase grouping in section 2 does not involve the Gaussian parameter: it still uses only the exact coarse atom inputs z. Its exp(O(log(1+|k|)^4)) cost is summable with this weighted Fourier decay. Thus the fluctuating collar has an actual finite coarse-dependency representation in an arbitrarily small local Gaussian-weighted supremum norm. Its Gaussian support remains exactly the original fixed local tuple; the enlarged coarse support labels are dependencies, not additional Gaussian variables.

Multiplying by the stationary reciprocal from section 3 gives a representation of the literal ratio

    w(P_p(v*+g T_J phi))/w(P_p(v*)).

This holds including every zero of the numerator. On a fixed good tuple |phi_loc|<=r the g derivative has the same Gevrey bounds with r-dependent constants: differentiating the finite word contributes bounded analytic factors on a fixed small complex disk, and h' obeys the Gevrey-two estimate after absorbing (n+1)^2 into a constant to the power n. Hence the Fourier coefficients of the difference from g=0 have the same stretched exponential bound multiplied by |g|, by the real fundamental theorem of calculus. Applying phase grouping and multiplying by the stationary reciprocal proves an O(|g|) anchored atom bound for the exact good collar ratio minus one. No division by the fluctuating collar is used.

On rough tuples the arbitrarily small epsilon price can be paid simultaneously: multiplying the weighted bounds over a selected set of fine plaquettes introduces exp(epsilon d_* sum_e |phi_e|^2), where d_* is the fixed maximum incidence of an original Gaussian coordinate in the local tuples. Choose epsilon to consume a strictly smaller part of the available rough Gaussian precision than its positive reserve. This controls this one family of exact original factors; it does not establish the full joined rough-gas expansion or the next compact complement. In particular it does not prove global hybrid extensions of the stationary atoms or stability of the full rough integral under all enlarged coarse-support labels.

The argument also applies to genuine finite analytic local factors on the Wilson route when its stationary inputs have the stated connected representation. It does not establish hard-Wilson interaction smallness by transfer from overlap.

## 5. Verification and boundaries

The adjacent checker check_gevrey_dependency_and_pair_source.js was executed before publication: 183226 exact assertions passed. It checks six full 24-coordinate rational charge/gamma-five-compatible disk-bounded fixtures including three exact singulars, all 4096 positive pair saturation coefficients per fixture, coordinate minors and selected higher-degree patterns, full signed mass expansions and the support-degree bound, deterministic row-envelope determinant sums, and exact rational Cauchy-disk and Gevrey product/composition coefficient inequalities. The finite checks do not certify the infinite Fourier series, Haar convolution or physical gauge integrals; the analytic arguments above provide the stated estimates conditional on their named inputs.

The remaining acceptance gaps are unchanged: the actual critical-trajectory original-vacuum source ratios and physical row prefactors; the full quantum gauge functional-dependency and translated nonquadratic connected bounds (other smooth guards, shared rough precision with all source and scalar factors, actual joined cluster labels); the hard-Wilson interaction smallness and the next overlap compact complement. In particular the collar representation is an intrinsic-domain component, not a globally guarded second-step quantum representation. The actual inherited Majorana quadratic, every mixed/contact coefficient and every original field remain intact. No criteria or ledger change, no duplicate component credit. Distinct analytic review of the new argument and its prior candidates is required before acceptance. No full repository check or actual physical Haar integration was performed in this checkpoint.
