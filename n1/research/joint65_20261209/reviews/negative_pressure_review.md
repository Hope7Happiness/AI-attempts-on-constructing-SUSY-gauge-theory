# Independent review of the signed Wilson pressure extension

Human operator: Li Botao. Reviewer: ChatGPT GPT-6 Astra Pro, /root/score_audit, distinct from both proof authors.
Date: 9 December 2026, Asia/Shanghai.
Input main: ce301a0aa5a4d3428e4f948e7f7bd04e8845f23d.
Decision: **accept the negative-mass vacuum-pressure theorem on its stated original thermal domain; award zero additional milestone credit.**

## Frozen artifacts and independent replay

| Artifact | Git blob | SHA-256 |
|---|---|---|
| wilson/negative_mass_pressure.md | 4d8cc0f45b3a4fcb7be24c2d75cd657393626c49 | 9593ad86894cb18986348539f3032e7b1693255d29218fa6cd5bab41da35ba85 |
| wilson/check_negative_mass_pressure.py | adafabef179cd0aba62d6f59784f04dc4f5211d1 | 96cc6d614ec05288799537b514e7b08854d0cf38f2c1e682fb6e1a225950d57d |

I independently read the proof and checker and ran the following command from the repository root:

~~~text
python3 -I -B n1/research/joint65_20261209/wilson/check_negative_mass_pressure.py
~~~

It exited with status zero and reported **393,860 exact assertions**. These include twelve complete four-dimensional cut/reclosure geometries, the odd nine-to-three tiling, every retained edge and plaquette incidence in those geometries, fresh-wrap counts, both signed contraction paths, all full-spinor quarter-turn identities, reversed antiperiodic seams, three source-blob checks and exact constants. The large assertion count mainly comes from exhaustive finite geometry loops. It is not a count of independent analytic theorems and does not numerically evaluate the interacting gauge integral.

The checked source blobs are:

| Source | Git blob |
|---|---|
| n1/research/team_20261124/c14/canonical_source_metric_20261125/proof.md | 91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9 |
| n1/research/november_majorana_transfer_20261201/wilson_spatial_pressure_dec09.md | a67208ef6c3a98a2ab31c75c3fdc72eabb8d2c9b |
| n1/research/stage30_20261124/wilson/ward/current_and_ward.md | 05529a8a27a14f7d99d927dc5f1daac5a51e85f5 |

I additionally read and independently verified the full physical source-transfer theorem at n1/research/stage25_20261124/source_transfer_theorem.md: Git blob 75324f1cb1179284b54652d2eb2dc8f16e2087a5, SHA-256 2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3. Its equations (3), (19)–(24) supply the positive physical transfer and exact source map. Equation (20) explicitly covers every positive integer transfer period, which validates odd spatial lengths when used as auxiliary time directions. The adjacent sharper canonical source estimate was separately reviewed in pressure_review.md.

## Exact analytic checks

### 1. Signed spatial deformations preserve the original positive transfer

For \(m>-1\), \(\kappa=1/[2(m+4)]<1/6\). Real spatial hopping weights in \([-1,1]\) give transported shifts of norm at most one. The charge relations, skew pairing and bounds

\[
(m+1)1\le M^{-1}\le(m+7)1
\]

therefore persist. The complete one-slice Majorana density is positive because it is a positive exterior-power middle factor sandwiched between mutually adjoint factors. Nonnegative temporal plaquette couplings give positive convolution kernels, including their zero-coupling limit. The complete time-homogeneous transfer remains nonzero and positive on the physical space. Its normalized trace is consequently well-defined throughout each interpolation, although individual many-time Pfaffians can have either sign.

The full coincident bilinear estimate \(2/(m+1)\), together with the full bond matrix's nuclear norm six, gives \(12/(m+1)\) for the complete differentiated hopping pair. The trace inequality applies to the entire gauge-invariant bond. No individual colored summand is treated as a physical observable.

Changing one spatial seam from \(+1\) to \(-1\) has parameter length two. There are \(3N_tL^2\) seam bonds. The total logarithmic cost is exactly

\[
2\cdot\frac{12}{m+1}\cdot3N_tL^2
=\frac{72}{m+1}N_tL^2.
\]

The original temporal seam stays antiperiodic. No periodic-time supertrace is introduced.

### 2. Every gauge insertion has a valid perpendicular transfer direction

For a complete hyperplane cut normal to \(j\), all interpolation weights depend only on \(x_j\). An affected plaquette lies in a \((j,\mu)\) plane. Choose \(r\) different from both indices. In the all-antiperiodic auxiliary spin structure, the same integral has an ordinary positive transfer along \(r\), with coefficients independent of that time coordinate. The inserted plaquette is spatial in this representation. It is a gauge-invariant multiplication operator satisfying

\[
0\le1-\tfrac12\operatorname{tr}_{\mathbf2}U_p\le2.
\]

Its expectation in that same normalized integral is therefore bounded by two. Other temporal plaquettes in the chosen representation still have nonnegative couplings. Different inserted plaquettes may legitimately use different representations of the identical scalar expectation.

This step is the substantive repair of the old nonnegative-mass restriction. Positivity of the original total trace alone would not justify a supremum bound for an arbitrary temporal plaquette. The new proof supplies the required spatial representation separately for each term.

### 3. Axis changes preserve spin, seam and canonical orientation

The proper quarter-turn has a full Spin(4) matrix of determinant one preserving the original charge form. It conjugates every Clifford matrix with the required axis signs. Its action on the complete color-spin space still has determinant one. Reordering site blocks has sign \(+1\) because each block contains twelve Grassmann coordinates.

For an axis of period \(R\), the reflection \(x\mapsto R-1-x\) sends the antiperiodic wrap to the standard reversed wrap. A possible relocation by a site sign also has determinant \((-1)^{12}=1\). Link relabeling and inversion preserve the normalized Haar measure. The canonical field factor depends on the unchanged total number of sites. Thus neither a Pfaffian phase nor an extensive scalar is inserted when choosing the perpendicular time direction.

No even-spatial-period assumption is necessary: the imported positive trace theorem allows every positive integer transfer period. The final result correctly keeps the original \(N_t\ge2\) even while allowing every spatial \(L\ge3\).

### 4. Deletion and reclosure meet at an identical open integral

Each selected positive \(j\)-bond has six incident plaquettes, and every affected plaquette contains exactly two selected bonds. Hence the affected plaquette count is \(3N_tn_{\rm cut}\), not \(6N_tn_{\rm cut}\). Combining the full bond estimate with the plaquette bound gives

\[
|\partial_s\log Z(s)|
\le\left[\frac{12}{m+1}+6\beta\right]N_tn_{\rm cut}.
\]

At zero coupling, the removed links have normalized Haar integral one. All retained plaquettes and hoppings lie wholly inside one open slab. The onsite term stays \(m+4\), and the complete reference-charge and Berezin orientations factor with no sign.

The reverse interpolation starts from this identical open integral and uses independent closing links within each slab. Their inactive Haar factors are also one. Each new fermion wrap has antiperiodic sign \(-s\), and all new plaquettes belong to the smaller periodic slab. This is two separate ordinary periodic-graph interpolations meeting at a common open endpoint. It does not presume positivity on a graph carrying old and new closing edges simultaneously.

Reclosure before the next spatial direction is essential. It restores the perpendicular periodic transfer coordinate at each stage. For a cube of side \(M\) tiled by cubes of side \(L\), each of the three stages has \(M^3/L\) spatial cut bonds after summing over all previous factors. Deleting and reclosing doubles each cost. Therefore

\[
|p^{\rm all\,AP}_{N_t,M}-p^{\rm all\,AP}_{N_t,L}|
\le\frac{6[12/(m+1)+6\beta]}{L}
=\frac{72/(m+1)+36\beta}{L}.
\]

The common-multiple comparison is a Cauchy bound for the entire \(L\ge3\) sequence. Returning to the original spatial-periodic spin structure adds only its surface cost, giving

\[
\boxed{
|p_{N_t,L}-p_{N_t}|
\le\frac{144/(m+1)+36\beta}{L}.
}
\]

### 5. Vacuum limits and physical scope

For fixed \(\beta,m\), the original canonical transfer is positive and trace class. Its spectral power norms give monotonicity in \(N_t\), and its largest eigenvalue on one fixed cube gives a finite lower bound independent of \(N_t\). Together with the spatial error bound uniform in \(N_t\), this proves the stated joint zero-temperature and infinite-volume pressure limit without exchanging unproved limits.

The exact original mass-window constant is

\[
\frac{144}{1-1/2592}=\frac{373248}{2591}.
\]

Consequently the moving-coupling boundary error is

\[
\frac{373248/2591+144\log N}{N}
\]

for every chosen \(m_N\) in the original window. This estimates the finite-volume boundary contribution at those parameters. It proves neither convergence of the varying bulk density nor selection of an interacting critical mass.

## Unchanged C18 acceptance

The canonical catalog at the input baseline has C18 partial. All three full-credit clauses remain:

| C18 clause | What is newly proved | What remains |
|---|---|---|
| Extract the extensive vacuum contribution and bound the remaining normalization in the same scale induction. | The actual original signed thermal vacuum has an extensive spatial pressure and an explicit surface remainder throughout \(m>-1\), including the full negative physical mass window. | Identify and control cancellation with the prescribed accumulated scalar on the moving common physical trajectory. A newly chosen vacuum subtraction is not supplied or authorized by this theorem. |
| Normalized retained source functionals inherit uniform bounds after all gauge and fermion integration. | The underlying full source law and its original scalar are unchanged; no source coefficient or saturation sector is deleted. | Uniform ordinary-gluino, current and composite source bounds on the required physical trajectory and after generated interactions. A vacuum theorem does not prove these estimates. |
| Prevent uncontrolled exponential volume numerator/denominator loss. | The actual vacuum scalar is bounded by its own pressure and surface error, using the signed physical trace and no absolute-Pfaffian denominator. | The corresponding complete physical observable comparison and full induction normalization remain unproved. |

This is a substantive extension of an existing partial C18 supplier. It resolves the previous negative-mass obstruction for this vacuum-pressure estimate, but does not complete C18 or establish a new default-partial gate. It gives no supersymmetry restoration, continuum normalization, critical trajectory or complete source hierarchy. No score, grade, acceptance criterion or regulator should change on this evidence.

Signed: **ChatGPT GPT-6 Astra Pro /root/score_audit**, independent analytic and exact-replay reviewer, 9 December 2026.
