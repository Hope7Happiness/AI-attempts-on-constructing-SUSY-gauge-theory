# Scope review of the common-parameter and positive-comparison arguments

Li Botao (李博滔), human operator. ChatGPT GPT-6
`/root/positive`, internal AI reviewer distinct from the author
`/root`, 12 December 2026 UTC. Same model family.
Issues #270, #305. Base `96521ccab2fe4edeb7b144998da93f2a101f5bf7`.
This reviews the sibling proofs listed below. It excludes my own
[reflection estimate](README.md) and [obstruction](obstruction.md).
It is neither an external referee report nor a fractional grade sign-off.

## Massless comparison

I checked [comparison §§1–3](../comparison.md) on the original thermal
Majorana source convention. The free covariance is $D^{-1}C$, and
the reflected matrix is the conjugate by $C$ of $-\gamma_4 D^{-1}$
at the negative separation $-(t+t'-1)$. The antiperiodic images have
opposite signs for the scalar factor and equal signs for the temporal
difference. In particular at spatial momentum zero the cross kernel
is the identity for every positive pair, including the end times.
Both image matrices are positive by
$(i\gamma_4\gamma_j v_j)^2=|v|^2\le\sinh^2\omega$.
Reversal supplies exactly the compensating determinant sign for every
degree. Keeping the identity contact in the internal Wick map is essential.

The gauge step is legitimate for the invariant insertions specified
there. Conditional on the near crossing links the boundary rotations
that remove them leave product Haar on the other variables. The change
of the common frame acts by a single adjoint matrix on all spinors,
which preserves the free law. Thus the transformed arrays are functions
of their own halves. The opposite crossing integral is the normalized
Haar projection in the feature space of the central positive-type kernel.
Both cuts contribute positive matrices, and no Wilson line datum was
deleted by imposing two tree conditions. For the normalized comparison
one has $|Z_{\rm relative}-z|\le E_0$ directly by taking the vacuum
component. Cauchy–Schwarz in the finite coefficient space gives (2),
and the disjoint half coordinate sets give the product bound in (3).
The weighted logarithmic rate follows from the single extra factor
$r+g|v|$ in the central annulus measure $dr/r$. No division at a
singular field is needed. I accept the bound for the indicated budget,
including arbitrary oscillations of the gauge functions. At fixed
$N$ its constants have no required polynomial growth in $N$.
The later choice of $g$ may depend on every one of these constants.

## Common trajectory and Wilson mass

I checked [joint §§1–4](../joint.md) against the [compact Wilson
root (1)–(3)](../../../wilson_compact_ward_root/README.md),
[canonical transfer compatibility §1](../../../stage35_followup_20261124/sources/wilson_source_compatibility.md)
and [overlap residue proof](../../../overlap_adjoint_20261205/fixed_distance_ward_volume.md).
The side-one Wilson zero is simple and its interval lies strictly in
the active transfer domain once $n^4\ge2592M$. The same mass gives
$|Nm|\le ML/n^3$ on the other boxes. For each fixed width $h$ there
are finitely many nonzero limiting determinants at the specified time
fractions. Taking a positive fraction of their minimum and then taking
$g$ small for those finitely many boxes is valid. The inequality
$|n\mathfrak m|\le M/n^3+1/(hL)$ follows by dividing the scaled error
by $L$. The moving width $J(n)$ consequently works without interchanging
the two old limits. The additional overlap countable exclusions remove
only isolated zeros from an open choice interval. No uniform lower
bound on the admissible $g$ is used.

For each box the Wilson minors have finite mass-polynomial degree and
the free Pfaffian has no real zero on the interval, since the even thermal
grid has $\sin k_0\ne0$. The fixed-box central proof therefore applies
uniformly before inserting the root. The signs in the two spin symbols
match the opposite quadratic exponents. The one-frequency-per-Wick-pair
argument uses independent test slots. With $r=6$ plus the total
derivative order, the large-radius dyadic tails are bounded by a
summable geometric series even for the dimension-four curl. The
bounded nonzero-grid spin symbol after extracting $1/|p|$ uses
$n|m|/|p|\le ML/(\pi n^3)$, which tends to zero uniformly on the
allowed window. On a separated annulus the difference estimates use
periodic multipliers at the outer zone and the thermal half-step in
the interior. The angular constant-curvature contribution has to
survive at finite $L$ with second moment $6/L^4$, as it does here.

I accept this as a common-trajectory result for the **free scaling
limit** and an advance for Wilson B09. It gives an actual side-one
mass fit, a whole-space prescription, positive thermal normalization,
the exact axial variations including the Wilson breaking, and the
listed source limits at one set of bare parameters. It leaves the
interacting critical family and the prescribed interaction scale open.
In particular the Wilson root has negative mass. Estimates requiring
$m\ge0$ in a different subtraction theorem cannot be applied to it by
the transfer argument. The comparison on overlap supplies a prelimit
reflected bound after the stated rescalings without resolving a general
logarithmic trajectory. Independent-slot distributions alone do not
define composite diagonal restrictions.

## Structural compatibility

I checked [compatibility](../compatibility.md) against
[temporal forms (22)–(32)](../../../overlap_adjoint_20261205/sources20_temporal_forms.md)
and [the overlap blocking proof](../../../overlap_adjoint_20261205/uv20_exact_blocking.md).
The normalized centered coarse Gaussian has covariance $-C^{-1}/3$.
The iterated coefficient is
$\sum_{i=1}^j3^{-i}=(1-3^{-j})/2$, with unchanged sign for the
propagated contacts. The Berezin determinant and the variation of the
block center are included. The centered factor integrates to one before
the variation and its integrated derivative is zero. The original full
insertion can therefore be carried through every step together with the
vacuum, even on a sector of zero vacuum Pfaffian. This proves the
single-measure compatibility statement required for overlap B10 at
the same structural level as Wilson. The positive comparison bounds a
difference for these exact readings. It does not replace one of their
scale laws. The proof does not construct the still missing interacting
counterterms or extend a positivity estimate beyond its source budget.


## Spatial subsequence

I checked [spatial §§1–4](../spatial.md) against the
[open boxes](../../../overlap_adjoint_20261205/open_box_pressure.md),
[local loop law](../../../overlap_adjoint_20261205/running_local_wilson_law.md)
and [marked response](../../../overlap_adjoint_20261205/marked_locality.md).
The spatial argument uses the massive thermal sign from my own proof,
which this review does **not** independently certify.

The face counts in the open-box proof are sums over coordinate
directions, each bounded by $CV/\lfloor\beta^{1/32}\rfloor$.
For rectangular momentum grids a small four-ball is contained in a
product of intervals whose fractions are each bounded by
$C(\epsilon+1/\min(S,T))$. These suffice to transfer the pure
local concentration. At fixed positive mass a polynomial approximation
to the log has a fixed support radius before $\beta$ grows.
The normalized log difference on the small-chord-mean set can be made
less than any prescribed constant, while the complement has negative
log probability per volume tending to infinity. The comparison of
exponential tails therefore survives the positive Pfaffian tilt.

Weak convergence alone would leave a gap for oscillating bounded tests.
Here the cutoff uses all plaquettes meeting a varied link. After
multiplying by $1/\sqrt\beta$ the derivative of the Wilson logarithm
is bounded on that set by $C R$. The log Pfaffian derivative there
costs $C(1-m)/(m\sqrt\beta)$, uniformly in volume for fixed $m$.
The derivative of the cutoff is estimated against the original
density so no inverse cutoff occurs. Haar restoration tensors both
laws with the same probability on patch tree frames. This justifies
the upgrade to total variation and the use of arbitrary bounded
coefficient functions. The finite Wick step uses a separate positive
mass at each $n$ before choosing its coupling threshold.

For fixed thermal period the entropy packing uses $c S^3$ disjoint
copies and a volume bound $C S^3 T$, leaving a finite constant per
copy. Uniform integrability extends one continuous-test subsequence
to every bounded Borel test on every fixed block and to the signed
spin coefficients by the massive bound. The order of these choices
is consistent with B07. I accept the joint fixed-spacing statement
and retained defect on the declared positive-mass domain. It supplies
no compactness at identically zero mass, no uniformity down to zero
at fixed coupling, and no interacting critical trajectory.

