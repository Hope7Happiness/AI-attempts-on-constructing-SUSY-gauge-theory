# A normalized one-gluino current and separated Ward identities in two ultraviolet limits

Li Botao (李博滔), human operator. ChatGPT GPT-6, internal AI author `/root/currents`.
Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, E09 and E11. Input main `273f9dd0e56da557f47bb04152d118b982e38027`.
Use the original [Ward conventions (1), (7), (11)–(12), (17)–(20)](../../../overlap_adjoint_20261205/ward20_current_and_defect.md), including the positive Berezin exponent, $g^2=4/\beta$, period sign in direction four and the full half-overlap. The [November definition and square calculation, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) apply by the [actual kernel gap](../../../overlap_adjoint_20261205/gauge_weight.md) and use no inverse of the physical massless operator. Here the first missing steps are a nondegenerate current normalization independent of gauge spectators and the convergence of separated divergence readings beyond a chiral selection rule.

## 1. A resolvable contact on the running thermal law

Use $p=(r,s)$, $r<s$, as a plane label, $F_p$ for the original four-leaf clover and $\gamma^p=\gamma^{rs}$. In this section $F$ and $\lambda$ are lattice fields. Work on the original zero-mass, zero-center family $N=32\cdot3^j$, $\beta=4\log N/K_0$ for fixed $K_0>0$. This includes the [expanding boxes](../../../overlap_adjoint_20261205/four_space_balanced_equations.md) with $N=32\cdot3^{2n}$, $a=(32\cdot3^n)^{-1}$ and their stated $\beta=3\log(1/a)/\pi^2$, by using the same proof with the bounded positive coefficient of $\log N$ below. For clarity on this last use, the [local law](../../../overlap_adjoint_20261205/running_local_wilson_law.md) and [energy law](../../../overlap_adjoint_20261205/running_energy_law.md) are invoked at $\beta_n=3(\log N+\log32)/(2\pi^2)$. Their open-box arguments require $\beta\to\infty$, $\log(1+\beta)/N\to0$ and the displayed powers of $\beta$ to fit inside $N$. In the relative-pressure comparison the free Pfaffian estimate, box comparisons and energy-shell bound are uniform when $\beta/\log N$ stays in a compact positive interval. The powers of $\beta$ and the deletion of crossing faces are unchanged. Alternatively §§1–2 on the expanding boxes can use any fixed $\beta/\log N>0$ directly.

Write
$$
 G_{pq}(x)=\sum_{i=1}^3 \frac{F_p^i(x)F_q^i(x)}{g^2}.
$$
For each sequence of cubical sets of consecutive sites $A_N$ of side tending to infinity up to the full period, the following convergence holds in $L^1$ of the original gauge marginal:
$$
 \frac1{|A_N|}\sum_{x\in A_N}G_{pq}(x)\longrightarrow \kappa\delta_{pq},\qquad
 \kappa=3\!\int_{[-\pi,\pi]^4}\!
 \cos^2(k_1/2)\cos^2(k_2/2)
 \frac{\sin^2(k_1/2)+\sin^2(k_2/2)}
 {\sum_{\mu=1}^4\sin^2(k_\mu/2)}
 \frac{d^4k}{(2\pi)^4},\qquad \frac3{1024}\le\kappa\le\frac32 .
 \tag{1}
$$
The result also holds for rectangular averages in any fixed positive number of expanding coordinate directions with the other coordinates fixed, in particular a three-slice average at a given time. Read the side of a rectangle as the minimum of its growing lengths and the number of sites of its comparison cube as $M$ to the number of growing directions. The expectation is plane diagonal already at finite spacing by axis reflections, using the spin lifts in [the rectangular symmetry proof](../../../overlap_adjoint_20261205/e01_symmetry_audit.md). It is strictly positive on each diagonal. Indeed a sufficiently small noncentral rotation of one edge on the outer side of a leaf gives a nonzero component of its plane clover, and an open neighborhood of it retains the positive collar and positive vacuum Pfaffian by the thermal free gap.

Here are details proving (1) on physical subregions, which need not occupy a fixed fraction of the torus. For any fixed finite set of offsets, attach the four clover paths at each offset by an outgoing path and its reverse to one common root. The local law gives convergence for bounded continuous invariant functions of this collection by approximation on compacta, with tightness from the single plaquette bound. Its loop coordinates use $-i\sigma_i=2T_i$, and $g=2/\sqrt{\beta}$. Thus $F_p^i/g$ becomes the mean of the four linearized plaquette variables with precisely the unit-color curl covariance. In the limit the transport paths cancel from the linearized closed edge currents. The local law (2) and its uniform-integrability argument give uniform integrability of each squared scaled chord. Each $|G_{pq}|$ is bounded by a fixed linear combination of these squares by Cauchy–Schwarz. The same argument applies to any **fixed** number of translated terms and to the absolute value of their centered mean.

The limiting clover multiplier on a curl in plane $(r,s)$ is $(1+e^{-ik_r})(1+e^{-ik_s})/4$. Multiplying its squared modulus by the curl-projector diagonal and summing the three colors gives (1). Reflection gives zero for distinct planes. The upper bound drops the cosines and uses permutation symmetry. For the lower bound use $\pi/3\le |k_1|,|k_2|\le 2\pi/3$, a fraction $1/9$ of the domain. Each cosine square is at least $1/4$. The numerator of the quotient is at least $1/2$, and its denominator exceeds that numerator by at most two. Thus the quotient is at least $1/5$, giving $1/240$.

Let $A_M$ have fixed side $M$ in the expanding directions. In the Gaussian limit the variance of its mean tends to zero as $M\to\infty$. Indeed the fixed-offset covariances are Fourier coefficients of bounded multipliers on the four-torus. Their squared absolute sums are finite by Parseval, also on a coordinate sublattice. In the covariance of two quadratic readings, Wick expansion removes the within-site pairing and gives the two cross-products. Cauchy–Schwarz bounds their absolute sum over offsets by a constant, so the variance is at most $C/|A_M|$. For the original measure first tile $A_N$ by translates of $A_M$. The triangle inequality and translation invariance bound the expected absolute deviation of its mean by that for one $A_M$ plus $C M/\operatorname{side}(A_N)$ for the uncovered strips. Take $N\to\infty$ using the fixed-$M$ integrability above, then $M\to\infty$. No rate of decorrelation on the interacting measure has been assumed.

On the expanding four-space boxes this gives, for a continuous compact test $f$,
$$
 \lim_n\ \sup_{\|h\|_\infty\le1}
 \left|
 a^4\sum_x f(ax)\langle h\,G_{pq}(x)\rangle
  -\kappa\delta_{pq}\langle h\rangle\int f
 \right|=0. \tag{2}
$$
Here $h$ is any one bounded function of the entire gauge history, even cutoff dependent. Approximate $f$ uniformly by a step function on finitely many cubes of positive physical side. The error in the random integral is bounded in mean by the uniform error times a bounded volume times $\sup_n\langle |G_{pq}(0)|\rangle$. The finite sum uses (1). This proves (2) by $L^1$ duality. It does not allow an independently chosen $h_x$ at each point inside the sum.

## 2. Current calibration by the physical gluino shift

Allow arbitrary constant spin matrices $M_{\mu p}$ multiplying $F_p^i\lambda^i/g$ in a dimension-$7/2$ current with output a spinor, and denote this linear combination by $J_\mu$. This contains all dimension-$7/2$ clover channels of the [rectangular classification](../../../overlap_adjoint_20261205/e01_symmetry_audit.md), before axis and spin constraints. The only one-gluino gauge singlets at that dimension use $F\lambda$ since traces of a lone covariantly differentiated adjoint vanish. The original current is the choice $M_{\mu p}=\gamma^p\gamma_\mu$.

Probe it on the right by the gauge-invariant equation row $\sum_i(F_q^i/g)(D\lambda)^i(y)$, with $F_q$ evaluated at $y$. In the ordered, unsquared thermal functional one obtains
$$
 \left\langle h\,J_\mu(x)
 \left[\sum_i(F_q^i(y)/g)(D\lambda)^i(y)\right]^T\right\rangle
 =-\delta_{xy}\sum_p M_{\mu p} C^{-1}\langle h\,G_{pq}(x)\rangle .
 \tag{3}
$$
This follows from (7) of the input, exchanging the two odd rows and using $(C^{-1})^T=-C^{-1}$. It is a polynomial identity before normalization, even on a kernel. Use the antiperiodic delta on the seam. An extra gluino word would also have its own derivative terms. The reading uses the **coefficient of the local delta** in lattice units. In physical units $J$ and the equation probe have dimensions $7/2$ and $9/2$, so their integrated collision has power $a^{-4}$. Equation (2) measures its leading coefficient, not an unsubtracted finite coincident distribution.

The physical one-gluino condition is to pair the actual shift from (11) with the principal derivative coefficient of the kinetic action. With the commuting spinor $\xi$ it reads
$$
 \xi^T C J_\mu
 =-\tfrac12\sum_i(Q_\xi\lambda^i)^T C\gamma_\mu\lambda^i,\qquad
 Q_\xi\lambda^i=2\sum_p\gamma^p(F_p^i/g)\xi .
 \tag{4}
$$
The derivative coefficient is $1/2$ from (12) and the overall sign comes from the negative kinetic contribution to the action. In particular
$-(\gamma^p)^TC=C\gamma^p$. Subtract the prescribed right side, probe by (3) and use the integrated diagonal coefficient for every $q,\mu,\xi$. At $h=1$ and any finite site average of total weight one (or after dividing by an eventually nonzero sampled test integral) one gets exactly
$$
  \sum_p(M_{\mu p}-\gamma^p\gamma_\mu)
         \langle G_{pq}(0)\rangle=0 .
$$
Hence every matrix is fixed, with inverse diagonal sensitivity tending to $\kappa^{-1}$. Formula (2) makes the same limiting test valid with one arbitrary bounded gauge spectator. A family of such tests with nonvanishing limiting mean thus gives the identical limiting coefficient. The exact unaveraged solution also satisfies (4) as a polynomial at each link field. This is a kinematic contact condition on the actual running family. In particular it cannot itself control finite mixing from the full breaking $B$ of the Ward identity. We next verify the physical transformation independently by the separated limit and its contact extension.

## 3. The two separated limits

Use [the joint kernel estimates](../tangent.md) with the following explicit scopes.

* On the logarithmic law use the indicated polynomially filtered ordinary spectator rows and the stated order of curvature truncation and removal. A single current may carry a bare gluino as in that proof. The comparison concerns those source readings only.
* In the supplementary order $g\downarrow0$ first at each fixed even $N$, then $N\to\infty$, [the central holonomy theorem](central_holonomies.md) gives the same infinite-lattice input on **all** unfiltered adjoint polynomial words, with no curvature truncation. The proof bounds all singular sectors by their original undivided integrals. The first limit does not commute by assumption with the removal of $N$.

Now let $R\to\infty$ with positions $x/R$ in fixed compact sets and engineering factors $R^2 F/g$, $R^{3/2}\lambda$, $R^{7/2} S/g$. From here on $F,\lambda,S$ denote the continuum fields in this limit. Coordinate volumes in sums are $R^{-4}$. The result applies to any finite number of separated elementary insertions with colors contracted in a gauge singlet, including products connected by common adjoint transports. For polynomial insertions at distinct base points use Wick ordering inside each composite in the free lattice limit. This prescription means the finite expansion subtracting all within-composite contractions with the free lattice kernels, with the signs of their ordered positions. It can equivalently be executed on the termwise limits of finitely many lattice readings at fixed $R$. For the current no within-composite contraction occurs. Common transported frames reduce to the same free frame, with each finite path fixed before $R$ grows. These prescriptions do not control coincident products of arbitrary renormalized operators in the interacting theory.

The joint limits on the open set of pairwise distinct points are smooth and given by Wick contraction with
$$
 G(x)=\frac1{4\pi^2 |x|^2},\qquad
 \langle A_\mu^i(x) A_\nu^j(y)\rangle
    =\delta^{ij}\delta_{\mu\nu}G(x-y),\qquad
 F_{\rho\sigma}=\partial_\rho A_\sigma-\partial_\sigma A_\rho,\qquad
 \langle\lambda^i(x)\lambda^j(y)^T\rangle
     =2\delta^{ij}\gamma_\rho\partial_{x_\rho}G(x-y)C^{-1}.
 \tag{5}
$$
The auxiliary potential merely specifies the curvature kernel. For a compact joint test away from the diagonals, every covariance and its first lattice difference in the scaled variables converges uniformly there by the cited estimates. Products follow by their finite telescoping expansion. The centered difference of a product of two entries is the centered difference of the first times the forward second, plus the backward first times the centered difference of the second. Finite sums and Riemann integration therefore give the continuum divergence, with continuous bounds by a constant depending on the compact set and the word times the test supremum. The same statement follows by moving the difference onto the test, with a first-derivative bound. No interchange with an uncontrolled infrared or filter limit is needed.

For each ordered word $O$ in this separated class, both Weyl components obey
$$
 \partial_\mu\langle S_\mu(x)O\rangle=0. \tag{6}
$$
In fact differentiating inside the current gives
$$
 \tfrac12\gamma^{\rho\sigma\mu}:(\partial_\mu F_{\rho\sigma}^i)\lambda^i:
 -\gamma^\nu:(\partial_\mu F_{\mu\nu}^i)\lambda^i:
 +:\gamma(F^i)\gamma_\mu\partial_\mu\lambda^i: .
$$
The first term vanishes by the curl identity, the second by $-\Delta G=\delta$ after the gradient part cancels in a curl at the other end, and the third by $\gamma_\mu\gamma_\rho\partial_\mu\partial_\rho G=\Delta G$. Each vanishing holds on every allowed ordered Wick pairing. There is no restriction to a single chirality or to a two-source coefficient.

## 4. Transformation contacts, uniqueness and improvement freedom

For elementary rows at pairwise distinct points extend the current distribution up to their collisions **with the current** using the derivatives of the locally integrable $G$ in (5). No two singular contractions then meet in the current variable. Partitioning a compact test into neighborhoods of the individual rows and their complement makes all other factors smooth in each neighborhood. This fixes the derivative contacts in the extension. It does not assert convergence through collisions of the unrenormalized lattice product.

For a smooth compactly supported commuting spinor $\xi$, the extended identity is
$$
 -\int(\partial_\mu\xi)^TC\langle S_\mu(x)O\rangle\,d^4x
   =\langle Q_\xi O\rangle ,
$$
where the transformations on rows are
$$
 Q_\xi\lambda^i=2\gamma(F^i)\xi,\qquad
 Q_\xi F_{rs}^i=
 \partial_r(\lambda^{iT}C\gamma_s\xi)
 -\partial_s(\lambda^{iT}C\gamma_r\xi).
 \tag{7}
$$
Indeed the differentiated spinor covariance is $-2\delta C^{-1}$. Its factor on the contracted row is $-2\xi^T C\gamma(F)C^{-1}=2(\gamma(F)\xi)^T$. For the force term at $x$ the pairing with $F_{rs}(y)$ is
$$
 \langle-\partial_\mu F_{\mu\nu}(x)\,F_{rs}(y)\rangle
 =(\delta_{\nu s}\partial_{y_r}-\delta_{\nu r}\partial_{y_s})\delta(x-y).
$$
The longitudinal terms cancel because $\partial_{y_r}\partial_{y_s}=\partial_{y_s}\partial_{y_r}$. The derivative of the delta gives the derivative of the full coefficient $\xi^TC\gamma_\nu\lambda$, equal to $\lambda^TC\gamma_\nu\xi$ by symmetry of $C\gamma_\nu$. To hit a given spinor row, the odd contraction crosses exactly its preceding odd rows. To hit a curvature, the remaining odd gluino moves to that position and crosses the same preceding odd rows. Thus (7) has the ordered graded Leibniz signs in every degree.

Conversely these separated identities and the shift in (7) fix even general $M_{\mu p}$ in §2. Test against the singlet $\sum_i\lambda^i(y)F_q^i(z)$ with $y\ne z$. The term homogeneous of degree $-4$ in $x-y$ in the divergence difference from the stated current is
$$
  3\sum_{\mu,p}
  \langle F_p^1(y)F_q^1(z)\rangle
 (M_{\mu p}-\gamma^p\gamma_\mu)
 \,2\gamma_\rho\partial_\mu\partial_\rho G(x-y)C^{-1}.
 \tag{8}
$$
To extract it, test the divergence difference against $\phi((x-y)/\epsilon)$ with fixed compact smooth $\phi$, then send $\epsilon$ to zero. Terms with a derivative on the smooth curvature propagator have size bounded by $C_\phi\epsilon$ since $\partial G$ is homogeneous of degree $-3$. The same bound for the coefficient frozen at $y$ follows by transferring one derivative to the test times the coefficient difference, whose value is bounded by $C_\phi\epsilon$ and first derivative by $C_\phi$. The common gluino shift cancels the entire delta. Thus (8) is zero for all $\phi$. The unextended current at $y$ here has scaling degree three and is locally integrable. Its extension without increasing that degree is unique since point-supported distributions have scaling degree at least four.

Choose $z-y$ along axis four. For one color the $6\times6$ curvature covariance is diagonal, with entries $1/(\pi^2|z-y|^4)$ for spatial planes and their negatives for time planes. Indeed $\partial_i^2G=-2/(4\pi^2|z-y|^4)$ for $i\ne4$, $\partial_4^2G=6/(4\pi^2|z-y|^4)$, and each diagonal entry is minus the sum of the two corresponding derivatives. Hence (8) vanishes for each plane separately. The Fourier multiplier of $\partial_\mu\partial_\rho G$ away from zero frequency is $-k_\mu k_\rho/|k|^2$. Choosing $k$ on each coordinate axis gives
$(M_{\mu p}-\gamma^p\gamma_\mu)\gamma_\mu=0$ with no sum. Since $\gamma_\mu^2=1$, the prescribed matrices are the unique solution. Any spanning set of plane measurements gives the same result. The proof uses a physical transformation, independent of vacuum energy. Identically conserved additions $\partial_\nu K_{[\nu\mu]}$ are invisible to the divergence including its distributional contacts. Within the stated dimension and polynomial gauge singlets there is no such independent term, since a dimension-$5/2$ tensor would require a single differentiated adjoint with vanishing trace. Higher-dimension lattice improvements have not been bounded on the interacting limit.

The ultraviolet limits and (1)–(4) therefore leave open a common interacting continuum mixing prescription, control of every unfiltered reading on the logarithmic trajectory, and removal of the full interacting Ward defect. The physical cutoff-scale criterion in E09 and the complete interacting E11 require these further estimates.



From this directory I ran `python3 -I -B check_ward.py` with SymPy. Its 1,717 exact checks cover the group commutator, tube Jacobian and constant covariance, torus curl minors and ranks, charge signs, plane-response matrix and transformation symbols. They do not evaluate an interacting path integral or prove a limit.
