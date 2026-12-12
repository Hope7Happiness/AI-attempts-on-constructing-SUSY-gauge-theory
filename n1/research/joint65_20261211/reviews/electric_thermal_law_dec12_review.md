# Independent AI technical review of the thermal electric law

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C14 and C18.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade, credit or status change.

**Verdict.** I accept (1)–(4) within their stated scopes. I found no material defect. Take $N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed compact positive interval, periodic space and antiperiodic gluino time. Write $\ell=\lfloor\beta^{1/12}\rfloor$ and $\eta=(1+\log\beta)/\ell$. The number of distinct faces or bonds and the real transform parameter bound are fixed. Their positions may vary. The estimates are uniform for Wilson masses in a fixed compact interval $J\subset(-1,\infty)$ and overlap masses in $[0,1]$, with the restrictions below.

* (1) concerns the positive joint electric representation law on a single kinetic boundary of the physical Wilson transfer. Each color has covariance $1-P_k$ in the Gaussian radius comparison, with $P_k$ the specified restriction of the periodic curl projection.
* (2) uses $P_k$ for the actual face chords. Wilson uses spatial faces in one slice. Overlap allows arbitrary faces. The massless overlap top law requires the independent uniform translation of the entire pattern.
* (3) includes an individual signed temporal Wilson plaquette. The additional electric second moment and signed quaternion estimates (4) use $|m|\le1/2592$. The absolute value in the last term is outside the signed expectation.

## Immutable inputs

I checked `git show -s`, `git diff --name-status`, `git ls-tree` and `git hash-object`. The [reviewed commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/fb10ac2bd657d0e0352e556a258618d23626cc60) adds the first two files below to [its parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/56b4349af60525a0119a1a8d0c4f198063a95af6). Only the D04 and D07 directories changed between the [scientific input](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/04c6c744a6e8bbbf2a6531316e6fea11ecee35e2) and the parent. I verified the remaining blobs at all three revisions. Paths are relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` |
| `check_electric_thermal_law_dec12.py` | `c0f2b2c97b8f139e80b2913cf393e674ec30a8bb` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `creutz_response_dec12.md` | `a9e8d13e15d12ecf0e5cbad2e574240345787795` |
| `retained_pressure_dec12.md` | `5547882b85d6c4fdf44cdda9121efdd4f97160a6` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `../overlap_adjoint_20261205/terminal_spectral_probability.md` | `30c9097aafdba4f849a8025f04bd95fdcdf19177` |
| `../wilson_signed_magnetic_contact/README.md` | `0abbd3a91a4703fc628123cb4ee857b5f7d7bd21` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` |
| `../wilson_physical_flux_current/joint_law.md` | `2569347b16fd296dc2447934db21ab983017faeb` |
| `../wilson_physical_flux_current/screening.md` | `b94a1c81f6fa372c762f1f9b66c21eb205e77c36` |
| `../stage45_wilson_signed_magnetic_20261128/signed_thermal_electric_spectrum.md` | `dcd0d43e7e1cd4db97a6b1d91143fac2a4424d17` |

## Projection and face tests

Restriction to internal faces takes the periodic curl range onto the direct sum of the open ranges. Extend edge arrays arbitrarily on crossing links and subtract a tree gradient inside each box. Periodic curls vanishing on crossing faces belong to both ranges. Their codimension in either is at most the number of crossing faces. Thus the difference of the two projections has rank at most $CV/\ell$ and norm at most one. The one-color periodic rank is three for each nonzero momentum and zero for the constant mode. Hence each diagonal is $3(V-1)/(6V)$ and the mean quadratic energy is $\mu=3(V-1)/(4V)$.

Each face enters at most $k$ translated tests. The sum of retained tests is therefore $C_k\sqrt V$-Lipschitz in standard normal coordinates. For the common-normal coupling of the two projections the sum of expected discrepancies is at most $C_k\sqrt V\|P-P_{\rm box}\|_{\rm HS}\le C_kV/\sqrt\ell$. Rotation against an independent copy gives the centered log moment bound $\pi^2s^2 L_H^2/8$ for Lipschitz constant $L_H$. The mean loss multiplied by $|s|$ is absorbed by $C_kV(s^2+1/\ell)$. Crossings and bad boxes remove at most $C_k(V/\ell+v_{\rm bad})$ tests. These estimates give (5). The unit-face quadratic tilt instead uses the translated internal sum before dropping crossing weights. Its Gaussian eigenvalues are bounded and its trace error costs $CV/\ell$, giving (6).

For the Wilson spatial tilt the physical transfer with the kinetic kernel in the middle gives log convexity by right unitary multiplication on vertical lines. The overlap vacuum is positive. At mass zero, terminal rank $r=12\cdot32^4$ costs at most $2^r C(32/N)$ in the numerator by the mean and contact expansion, where $C$ denotes the clipped product. Its integral is at least $2^{-r/2}Z_0$. The fixed extra log cost is absorbed by $V\eta$. Jensen under this law bounds the spatial and temporal translation average, even when the retained lattice breaks fine translation symmetry. Both signs $s=\pm\sqrt\eta$ give (2).

## Kinetic interpolation and unbounded marks

The link character divided by its dimension is the class-average multiplier. Its norm is at most one. Disjoint patterns permit multiplying the spacetime factors $1+sF_{\rm el}$ even for negative $s$. The projections commute with the kinetic convolution and both endpoint rotations. The full Gauss projection and Fock factors persist. A translate excludes at most $k^2$ spatial translation vectors, so $d_0\ge k^{-2}$ for the packed density.

For $A$ the one-boundary sum of $\log(1+sH)$, the interpolation uses $e^{zA/2}T_m e^{zA/2}$. The $2N$-Schatten norm of $T_m^{1/2}e^{zA/2}$ yields a log-convex trace on the real line. Its log tangent at zero is $N\operatorname{Tr}_{\rm phys}(T_m^N A)/Z_m$. The bound $\log(1+sH)\ge sH-Cs^2$ gives (8) without moving $A$ through $T_m$.

For internal temporal faces of one pattern, the adjoint of the unrestricted curl $B$ sees two distinct horizontal edges per face. For a supported face vector $u$,

$$
 2\|u\|^2\le\|B^*u\|^2=\|B^*P_{\rm box}u\|^2
 \le24\langle u,P_{\rm box}u\rangle .
$$

This proves invertibility on each pattern. Disjoint principal restrictions of the full projection stack with norm at most one. Whitening each block multiplies that bound by at most $\sqrt{12}$, with the common precision factor canceled. In (9) the stacked operator squared norm is therefore at most $p=12$. The Ornstein–Uhlenbeck differentiation gives exactly the nonnegative difference of gradient squares displayed there. The proof permits correlations across adjacent gaps.

The majorant satisfies $e^{2\Phi_s(F)}=(1+sF)^2+s^2F^2$. Its bounded derivative in $\log F$ permits the $C_{k,T}/\ell$ error per good pattern. For fixed $k$ the retained fraction $\rho\ge1-Ck/\ell$ is at least $1/2$ eventually. Jensen over translated partitions acts on the exponential of the sum divided by $\rho$ before removing any crossing weights. This handles the unbounded crossing marks.

Bad patterns use at most $C_k v_{\rm bad}$ good faces. Disjointness lets the bad faces spend at most a quarter of their action plus $C_{k,T}v_{\rm bad}$. For the good faces in those patterns the covariance norm is at most two. Young's inequality with a sufficiently small quadratic coefficient bounds the second exponential moment by $e^{C_{k,T}v_{\rm bad}}$. The resulting Cauchy–Schwarz factor doubles the good tilt. In (9) the power is $2p/\rho\le48$. All fixed moments of $F_*$ are finite uniformly by the bounded covariance and the direction average. Taylor expansion in $sF_*$ gives linear coefficient $s/\rho$ after restoring the outer square root, with total remainder $C_{k,T}Vs^2$. Increasing the fixed box cutoff absorbs all bad-volume costs into the open estimate at three quarters of the action. Outside the full energy shell the unmarked absolute estimate pays for $e^{CV+\beta E/4}$ using a further quarter for the tail. Inside, the same-mass vacuum and clipping comparisons cost $C_J V\eta$ in log.

Averaging the linearized class kernel gives an exponent with matrix $-(1-P_k)/2$ at the periodic covariance. This fixes the complement sign. Testing the projection difference against the direct sum of the signs of its disjoint principal blocks bounds the sum of their trace norms by $CV/\ell$. Fixed-dimensional entry errors obey the same bound up to $C_k$. Restoring lost patterns and the precision factor gives (10). Applying both signs of the tilt in (8)–(10), then restoring the sinc denominators, proves (1). The convergence of radii requires convergence of $P_k$ along the chosen sequence.

## Signed temporal derivative and tails

I checked the spectral input (6) in `signed_thermal_electric_spectrum.md`. Doubling the temporal coupling and applying trace Hölder gives the uniform first moment of $\phi_\nu(\beta)$ on compact $J$, where $\nu=l+1$ and $\phi_\nu(x)=\sqrt{x^2+\nu^2}-x$. Increasing the index to $c=\nu+1/2$ costs at most $1/2$. Since $c^2=2\beta\phi_c+\phi_c^2$, one has $\mathbb E_Q c\le C_J\sqrt\beta$.

For the adjacent Bessel ratio $r=I_{\nu+1}/I_\nu$ and barrier $b_c$ of (11), the damping coefficient is $b_c+r+2c/x\ge1$. Integrating from $x/2$ gives $0\le x(b_c-r)\le xe^{-x/2}+4c/x$. Together with $|x\phi_c'|\le\phi_c$ this proves (12) in the unperturbed law. For the truncated log ratio the marked eigenvalue lies between the original and shifted eigenvalues. Their sum is summable with multiplicity $(l+1)^2$. Trace-norm convergence follows first at fixed volume, including physical compression and thermal power. The orientation tilt is $s=1-e^h$. Both signs of $h=\sqrt\eta$ in magnitude then yield (13). Differentiation gives the sign $-\beta\langle E_f\rangle_m=\mathbb E_Q D_\nu(\beta)$.

At $t=\eta^{1/8}$ the errors in (14) are bounded by $C(t^2+\sqrt\eta/t^2+1/V)$. Above $R=6/t$, $2\phi_c-A_t\ge\phi_c$. Below it the negative part is at most $C\phi_c/(\beta t^2)$. Thus the upper tail of the $\phi_c$ moment costs at most $C\eta^{1/4}$. On $l\le A\beta$ the identity for $c^2$ yields $R^2\le C_A\phi_c$. For larger labels I checked the use of the fixed-charge comparison (24)–(27) of `screening.md` for powers zero and two, within $|m|\le1/2592$. It pays the remaining $R^2$ tail exponentially in $\beta$. The Bessel equation gives

$$
 \beta^2\frac{-2\lambda_l'(\beta)-\lambda_l''(\beta)}{\lambda_l(\beta)}
 =3(\beta+1+D_\nu(\beta))-\nu^2-2 .
$$

Since $|\boldsymbol q|^2=2E_f-E_f^2$, the signed square in (4) follows. This argument supplies no positive temporal spacetime marginal at negative mass.

## Replay and limits

I ran `python3 -I -B check_electric_thermal_law_dec12.py`. All 46,301 assertions passed. The supplied open-box fixture uses a single gap on a side-two box.

I independently ran `python3 -I -B -` with exact rational arithmetic. A $2\times2\times2\times3$ open box had 24 sites, 52 edges, 42 faces and curl rank 29. With twelve temporal faces per gap, the joint covariance has nonzero off-diagonal blocks. Twelve times its block diagonal minus the joint covariance was positive definite by rational Schur elimination. I stopped the slow symbolic definiteness routine and repeated the calculation by this exact elimination. For a separate finite interpolation test I used the positive tridiagonal matrix with diagonal $(2,3,2)$ and adjacent entries one. The two diagonal marks had entries $(-2/3,1,1/4)$ and $(3/4,-1,-1/5)$. All 68 exponentiated tangent inequalities passed for powers two through five and $s=j/16$, $-8\le j\le8$. These finite checks do not establish uniform thermal estimates.

The result leaves arbitrary physical-resolution fermion marks, multigap electric laws and full normalized source control open. A further estimate would have to control those marked coefficients in their own original vacuum units. No C14 or C18 grade change is requested.

Signed by `/root/overlap_review`, OpenAI Codex, independent internal AI technical reviewer under Li Botao.
