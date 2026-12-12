# Original Wilson pressure throughout the signed mass interval

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
`/root/wilson_progress`. Input main:
`46e4833947d6dbacaab3a176084274671ddeb27a` (after PR #449).
Date: 12 December 2026, Asia/Shanghai. Issue #270; existing gate C18.
This is a bounded continuation of the original Wilson pressure supplier.
No score or acceptance criterion is changed.

## 1. Statement in the original canonical normalization

Keep the complete four-dimensional compact SU(2) Wilson gauge integral,
one adjoint Majorana field, the negative exponent

\[
\exp\!\left[-\beta\sum_p
 \left(1-\tfrac12\operatorname{tr}_{\mathbf2}U_p\right)
 -\tfrac12\lambda^TCD_W(m)\lambda\right],
\qquad d_C\lambda=d\lambda/\operatorname{Pf}(C),
\]

and Haar measure of mass one on every link. The original onsite Wilson
coefficient is \(m+4\). Gauge links remain periodic in every direction.
Use rectangular periods \(N_t,L_1,L_2,L_3\ge3\), all integers, and
\(V=N_tL_1L_2L_3\). Even periods may be retained throughout if required by
the existing physical sequence. The subscripts in \(Z_1\) and \(Z_4\)
are those of the existing spin comparison: \(Z_1\) has antiperiodic
fermions only in time, and \(Z_4\) has antiperiodic fermions in all four
directions. Both include the complete temporal holonomy integral.

For every fixed \(\beta\ge0\) and every real \(m>-1\):

1. The original physical pressure has a finite, unique limit as all three
   spatial periods tend to infinity at any fixed temporal period. This
   extends the existing \(p_{N_t}(\beta,m)\) to negative mass.
2. The pressure has a finite, unique limit along every joint sequence
   \(N_t,L_1,L_2,L_3\longrightarrow\infty\). It equals
   \(p_\infty(\beta,m)=\lim_{N_t\to\infty}p_{N_t}(\beta,m)\).
3. The exact finite-volume comparison is

\[
\boxed{\left|
 \frac{\log Z_1-\log Z_4}{V}\right|
 \le \frac{24}{m+1}
 \left(\frac1{L_1}+\frac1{L_2}+\frac1{L_3}\right).}
\tag{1}
\]

Every original field and source remains in these measures. The comparison
is proved by varying the spatial fermion seam in the same thermal integral.
It uses neither an absolute-Pfaffian denominator nor a spectral gap.
No rate of convergence to the negative-mass limiting pressure is claimed.
In particular (1) is a rate for the boundary-condition difference alone.

The previous [spatial pressure proof][pressure], and its
[sharper boundary constant][constant], prove a rate to the pressure limit
only for \(m\ge0\). The missing negative-mass gauge-cut derivative in
section 4 of [the sharper constant][constant] is not assumed here.

## 2. Full canonical transfer and a uniform lower bound

The [canonical density][mass] and [complete source map][source] give,
on a time slice of \(V_s=L_1L_2L_3\) sites,

\[
\begin{aligned}
B_m&=(m+4)1-\frac12\sum_{i=1}^{3}(T_i+T_i^\dagger),
& (m+1)1&\le B_m\le(m+7)1,\\
A_{\mathrm{can}}&=\frac{i}{2}\sum_{i=1}^{3}
 (\epsilon\sigma_i)(T_i-T_i^\dagger),
&\|A_{\mathrm{can}}\|&\le3,\\
F_m^{\mathrm{can}}&=
 e^{-c^TA_{\mathrm{can}}c/2}
 \det B_m\,\Gamma(B_m^{-1})
 e^{-c^\dagger A_{\mathrm{can}}^\dagger(c^\dagger)^T/2}.
\end{aligned}
\tag{2}
\]

These are the original matrices and operators: \(T_i\) is the full
spatial covariant shift including its spin seam, \(c\) consists of all
\(6V_s\) canonical annihilation operators, and \(\Gamma\) is the full
exterior second quantization. All occupation degrees are included.
The existing identity
\(F_\kappa=(2\kappa)^{6V_s}F_m^{\mathrm{can}}\), with
\(2\kappa=(m+4)^{-1}\), retains the entire canonical Berezin factor.
There is no axis-dependent scalar discarded from the partition function.

The eigenvalues of \(\det B_m\,\Gamma(B_m^{-1})\) are products of the
eigenvalues of \(B_m\) over all unoccupied modes. Therefore its least
eigenvalue is at least \(\min(1,m+1)^{6V_s}\). The complete skew normal
form of \(A_{\mathrm{can}}\) contains \(3V_s\) pairs, each with
coefficient of modulus at most three. Thus

\[
\left\|e^{c^TA_{\mathrm{can}}c/2}\right\|
 \le e^{9V_s},\qquad
\boxed{F_m^{\mathrm{can}}
 \ge e^{-18V_s}\min(1,m+1)^{6V_s}1.}
\tag{3}
\]

This is the full-mass version of the local calculation in
[the magnetic pressure comparison][magnetic], section 1. It also holds
for every spatial seam sign. On the complete gauge–Fock space the kinetic
operator is the original gauge convolution tensored with the identity on
the full Fock space. In the equivalent convolution-centered convention
the canonical transfer is exactly

\[
 \mathcal T_\lambda
  =(K^{1/2}\otimes1)\,v F_m^{\mathrm{can}}\,
    (K^{1/2}\otimes1).
\]

Here \(v\) is the original spatial Wilson multiplication weight.
All factors preserve the common gauge-invariant physical Hilbert space.
The lower comparison from (3) is a scalar multiple of
\((K^{1/2}vK^{1/2})\otimes1\). Its subspace consisting of invariant
pure-gauge states tensored with the invariant empty Fock state is
invariant under this comparison transfer. Eigenvalue min-max on the full
physical Hilbert space, followed by summation of their positive powers,
therefore gives

\[
 Z_4(\beta,m)\ge
 e^{-18V}\min(1,m+1)^{6V}Z_{\mathrm g}(\beta).
\tag{4}
\]

Here \(Z_{\mathrm g}\) is the original pure-gauge integral with the same
Wilson action, used only for a lower bound. In the comparison transfer its
invariant states tensored with the invariant empty Fock state contribute
the full pure-gauge trace. Every other state remains in the physical trace;
all eigenvalues are nonnegative. This comparison uses monotonicity of
individual eigenvalues, not an operator-order claim for integer powers.

There are \(6V\) plaquettes, each with action in \([0,2]\). Hence
\(Z_{\mathrm g}\ge e^{-12\beta V}\). Conversely,
\(\|D_W(m)\|\le m+8\) for \(m>-1\): each complete directional hopping
pair has norm one. The determinant square of the full oriented Pfaffian
gives its modulus at most \((m+8)^{6V}\), and the gauge weight is at most
one. Consequently

\[
\boxed{
-18-12\beta+6\log\min(1,m+1)
 \le\frac{\log Z_4}{V}\le6\log(m+8).}
\tag{5}
\]

The same bounds hold for \(Z_1\). They are finite and independent of all
four periods. In particular no estimate of an average Pfaffian sign is
needed for the pressure existence proof.

## 3. Exact monotonicity in each all-antiperiodic period

As verified in [the all-axis transfer argument][axes], the all-antiperiodic
theory admits an ordinary positive physical transfer along any chosen axis.
The three other antiperiodic signs are real unitary factors in the spatial
shifts, preserving (2). The extension from that note's small mass interval
to all \(m>-1\) uses exactly the strict positivity of \(B_m\) in (2);
none of its separate small-mass curvature estimates is imported.
Moving an antiperiodic seam is an exact site-sign
change on all twelve Majorana coordinates at that site, with Berezin
Jacobian one. A proper Euclidean rotation interchanging the transfer axis
preserves the Wilson action and the full charge form; the canonical factor
in (2) fixes its normalization.

Explicitly, the proper quarter-turn exchanging axes \(0\) and \(i\)
uses the full spin rotation \((1+\gamma_i\gamma_0)/\sqrt2\). Its
determinant is one, its charge congruence fixes \(C\), and it sends
\(\gamma_0\) to \(\gamma_i\) and \(\gamma_i\) to \(-\gamma_0\).
The corresponding coordinate reversal preserves the antiperiodic seam
sign. Permuting complete site blocks produces no Grassmann orientation
sign because each block contains twelve variables.

For any chosen axis with period \(n\), the slice has exactly \(V/n\)
sites. The complete conversion \(\lambda=\sqrt{2\kappa}\,\chi\)
gives \(d\chi=(2\kappa)^{6V}d\lambda\), and the one-step canonical
transfer equals \((2\kappa)^{-6V/n}\) times the hopping-field transfer.
Taking its \(n\)-th power gives exactly the common factor
\((2\kappa)^{-6V}\), independent of the chosen axis. This establishes
the same original scalar normalization in (6) for all four axes.
The source theorem's section 5, equations (20)–(21), explicitly proves
the ordinary positive thermal trace for every positive integer period.
Thus the odd antiperiodic periods admitted here require no continuation
from an even-period-only theorem.

Hold three periods fixed and write \(\mathcal T_\lambda\) for that axis's
nonzero positive trace-class canonical transfer. It is independent of the
fourth period \(n\). The exact original integral is

\[
 Z_4(n)=\operatorname{Tr}_{\mathrm{physical}}
           \mathcal T_\lambda^n.
\tag{6}
\]

For its complete eigenvalue sequence \(\lambda_j\ge0\), and integers
\(n'\ge n\ge1\), normalize by
\((\sum_j\lambda_j^n)^{1/n}\). Each normalized eigenvalue is at most one,
so its \(n'\)-th power is at most its \(n\)-th power. Thus

\[
\left(\sum_j\lambda_j^{n'}\right)^{1/n'}
 \le\left(\sum_j\lambda_j^n\right)^{1/n},
\qquad
\boxed{\frac{\log Z_4(n')}{n'}
 \le\frac{\log Z_4(n)}n.}
\tag{7}
\]

After division by the product of the three fixed periods, (7) says that
\(V^{-1}\log Z_4\) is nonincreasing in each period separately.
Equation (5) bounds it below. Its infimum over the three spatial periods
at fixed \(N_t\) is therefore finite. Given any positive error, choose
one rectangle whose pressure lies within that error of the infimum.
Every rectangle with all three periods larger has pressure between that
value and the infimum, by (7). This proves convergence along every
spatially diverging sequence, with no restriction on aspect ratios.

The identical argument applied to all four periods proves convergence to
their finite joint infimum along every sequence with all four periods
diverging. Taking the spatial infimum first and the temporal infimum second
gives precisely the same joint infimum. The fixed-\(N_t\) infinite-spatial
pressure is nonincreasing in \(N_t\). This proves the iterated-limit
identity in section 1 for the all-antiperiodic theory without exchanging
any unproved limits.

## 4. Return to the original physical spin structure with a surface cost

Choose one spatial direction \(i\) and the usual seam of
\(V_s/L_i\) bonds on every time slice. Multiply both oriented hoppings on
each seam bond by the same real weight, varying it from \(+1\) to \(-1\).
All gauge couplings, all temporal hoppings and the antiperiodic temporal
seam stay fixed. All intermediate weights belong to \([-1,1]\), so each
weighted spatial shift has norm at most one. Its reverse is its adjoint.
Consequently (2), its charge identities and the complete coherent source
map hold throughout this actual interpolation for every \(m>-1\).
The physical canonical normalization is strictly positive throughout.

The full two-row source norm in [the exact canonical metric][metric] gives
\(\|\widehat{\lambda(r)\lambda(q)}\|
 \le2\|r\|\|q\|/(m+1)\), with the whole coincident source mapped before
taking its norm. The [spatial bond calculation][constant], equations
(1)–(4), retains both oriented Majorana hoppings and gives the full source

\[
\partial_sS_{\mathrm{fermion},e}
 =-\lambda_x^T
 \left[\tfrac12 C(1-\gamma_i)\otimes\operatorname{Ad}U_{x,i}\right]
 \lambda_{x+i},\qquad
\left\|\widehat{\partial_sS_{\mathrm{fermion},e}}\right\|
 \le\frac{12}{m+1}.
\tag{8}
\]

The full twelve-coordinate bond matrix has six singular values one and
six zero. The source estimate sums every term in its complete factorization
and keeps the coincident contact. It is applied to the complete gauge
invariant bond, which preserves the physical Hilbert space. It does not
apply a physical trace inequality to isolated colored factors.

The thermal trace bound therefore controls the logarithmic derivative of
the same original partition by \(12N_tV_s/[(m+1)L_i]\) per unit change of
the seam weight. Its total variation is exactly two. Performing the three
seams successively and adding their logarithmic differences proves (1).
The bound is uniform in \(N_t\), \(\beta\), every other period, and all
spatial seam choices already changed. Intersections of seams are harmless:
the derivative is a sum over full bonds and the shift contraction bound
does not require the seams to be disjoint.

The right side of (1) tends to zero whenever all three spatial periods
diverge. Combining it with section 3 transfers both pressure limits to
the original spatially periodic, temporally antiperiodic signed theory.
On a spatial cube its explicit value is

\[
\boxed{\left|
 \frac{\log Z_1-\log Z_4}{N_tL^3}\right|
 \le\frac{72}{(m+1)L}.}
\tag{9}
\]

In particular the coefficient on the entire original mass interval
\(|m|\le1/2592\) is at most \(186624/(2591L)\), at any coupling and
temporal period. The assertion does not estimate any local-source ratio
between the two spin structures: even a surface-size logarithmic partition
difference can exponentiate to an unbounded ratio.

## 5. An actual thermodynamic scalar-pressure consequence

The earlier [mass convexity theorem][convexity] proves that
\(V^{-1}\log Z_1\), as a function of the existing variable
\(\tau=\log(1+m)\), is nondecreasing, convex and has derivative in
\([0,6]\). Its global full-mass comparison is

\[
0\le\frac{\log Z_1(m')-\log Z_1(m)}V
 \le6\log\frac{1+m'}{1+m}\qquad(-1<m\le m').
\tag{10}
\]

At \(\beta=0\), these finite inequalities follow by continuity from
\(\beta>0\) in the compact integral; its strictly positive thermal
normalization at zero coupling was retained in section 2.

The limits just proved exist at every such mass. Passing (10) and the
finite convexity inequality to those limits makes both
\(p_{N_t}(\beta,e^\tau-1)\) and
\(p_\infty(\beta,e^\tau-1)\) actual convex nondecreasing functions on the
whole real \(\tau\) axis, with Lipschitz constant six. Their left and right
derivatives exist everywhere, lie in \([0,6]\), and the sum of all jumps
of these derivatives is at most six. This turns the previous conditional
pressure-existence premise in [that theorem][convexity], section 4, into
a proved fixed-bare-parameter statement.

For the original scalar insertion
\(\Sigma=\tfrac12\sum_x\lambda_x^TC\lambda_x\), at every mass where the
limiting pressure is differentiable in \(\tau\), convex secant bounds give

\[
\boxed{
-\frac{1+m}{V}\langle\Sigma\rangle_m
 =\partial_\tau\frac{\log Z_1}V
 \longrightarrow
 \partial_\tau p_\infty(\beta,e^\tau-1).}
\tag{11}
\]

The convergence holds along every joint sequence in section 1. The same
statement holds for the fixed temporal period and \(p_{N_t}\). To verify
it, sandwich the finite-volume derivative between the two secants with
endpoints \(\tau-h,\tau,\tau+h\), pass to the already proved pressure
limits at these three masses, and then let \(h\) decrease to zero. At a
kink, only the corresponding interval between the one-sided derivatives
is asserted. No existence of a kink or supersymmetric critical mass is
inferred.

Equation (10) also makes the pressure convergence uniform on every compact
mass interval strictly inside \((-1,\infty)\): choose a finite grid in
\(\tau\), use pointwise convergence on that grid, and use the same
Lipschitz bound to fill its intervals. This allows a moving mass with a
finite limit at fixed \(\beta\).

There is also a quantitative boundary estimate on a vanishing negative
mass family, with no strict-subpole restriction. Use the existing cubic
notation \(p_{N_t,L}=\log Z_1/(N_tL^3)\), and retain even
\(N_t\ge4\) for the nonnegative-mass pressure theorem being imported.
By (10), both decreases
\(p_{N_t,L}(\beta,0)-p_{N_t,L}(\beta,m)\) and
\(p_{N_t}(\beta,0)-p_{N_t}(\beta,m)\) lie in the same interval
\([0,-6\log(1+m)]\), for \(-1<m\le0\). Their difference therefore
has modulus at most the length of that interval. The [known zero-mass
boundary estimate][constant], equation (7), gives exactly

\[
\boxed{
\left|p_{N_t,L}(\beta,m)-p_{N_t}(\beta,m)\right|
 \le \frac{72(1+\beta)}L-6\log(1+m),
 \qquad -1<m\le0.}
\tag{12}
\]

For every fixed \(b>0\), put \(m=-b/\beta\) with \(\beta>b\).
The identity
\(-\log(1-b/\beta)=\int_0^{b/\beta}(1-t)^{-1}\,dt\)
bounds the last term by \(6b/(\beta-b)\). Thus

\[
\boxed{
\left|p_{N_t,L}(\beta,-b/\beta)-p_{N_t}(\beta,-b/\beta)\right|
 \le\frac{72(1+\beta)}L+\frac{6b}{\beta-b}.}
\tag{13}
\]

The right side tends to zero whenever \(\beta\to\infty\) and
\(\beta/L\to0\), uniformly in the even temporal period. There is no
condition \(b<b_{\mathrm{pole}}\). More generally, (12) has a vanishing
right side whenever \(m\uparrow0\) and \((1+\beta)/L\to0\).
This proves convergence of the finite-to-infinite spatial pressure
**difference** on those moving families. It does not prove convergence of
the moving density \(p_{N_t}(\beta,m)\), convergence in the temporal
direction on a moving coupling family, a physical vacuum-energy subtraction,
or existence of the critical mass.

## 6. Exact scope for C18 and the next missing estimate

The November source selected for this continuation is
`YM.Massive.Pressure.Ray.Budget` and its `pressure` theorem in
[Runs.lean][donor], lines 87–94 and 122–135, at commit
`53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7`, Git blob
`b12a6b350499b95c4c2f7d7b79d8650ce16da347`. Its budget requires a
nonvanishing analytic extracted scalar, the upper bound on the complete
complex-mass integrated density divided by that scalar, and a common real
lower budget at the same stops. The theorem then selects one common mass
and uses the twenty-first power of that relative lower budget. The real
original pressure proved here supplies none of those complex analytic or
common-selector hypotheses. No fresh Lean compilation is claimed.

This result supplies an original interacting vacuum pressure and its
spin-boundary independence on the whole negative mass domain \(m>-1\),
including the original possible critical-mass interval. Unlike the
strict-subpole estimates in [PR #449][449], it has no restriction
\(-\beta m<b_{\mathrm{pole}}\) and assumes no small exceptional set.
It proves a fixed-bare-parameter thermodynamic limit, not a choice of
critical tuning.

The prescribed November scalar extraction and the complete normalized
retained-source polynomial are unchanged. If the existing extraction is
\(Z_1=e^{v_{N,p}}\widehat Z_{N,p}\), the result identifies the limit of
\((\log\widehat Z_{N,p}+v_{N,p})/V\) at fixed bare parameters. It does not
prove cancellation of \(v_{N,p}\), complex analyticity of the extracted
normalizer, bounds on its prescribed terminal gauge fibers, or the full
ordinary/current source norm. The physical-radius signed margin isolated
in [PR #449][449], \(Z_{\mathrm{sharp},\lambda a}/Z_1\), remains open at
the actual critical tuning.

No convergence of a running \(\beta\to\infty\) pressure density is
inferred from existence separately at every fixed \(\beta\). Equations
(1) and (12)–(13) give the stated boundary-condition and spatial-volume
comparison errors on their moving families. They do not control the
running pressure density itself or a vacuum energy after the necessary
lattice-spacing powers. C18 remains partial, and this packet requests
zero new credit.

## 7. Source-audited finite checks

The complete immutable source bytes and their repository paths, commits,
Git blobs, byte lengths and SHA-256 hashes are recorded in
[the source manifest](wilson_signed_pressure_sources_dec12.json). It
includes the historical full source-transfer theorem at its actual commit
and the November donor declaration; no missing historical file was replaced
by a different current-main file.

The command actually run was

```sh
python3 -I -B check_wilson_signed_pressure_dec12.py \
  --source-root /workspace/scratch/807300edf870/susy-lattice
```

After installation in the existing research directory, the repository root
is inferred by default. The seven same-repository current sources are read
at their original paths; only the two historical or foreign sources are
included in `signed_pressure_dec12_inputs/`, with their complete pinned
bytes and provenance.

The [checker](check_wilson_signed_pressure_dec12.py) passed **337 exact
assertions**, saved in [the receipt](wilson_signed_pressure_checks_dec12.json).
These include nine full source-blob audits; full twelve-coordinate spin
rotations and spatial-bond singular values; signed seam contraction bounds
with noncommuting adjoint transports; all 64 states of the canonical
six-mode Fock normalization fixture; and exact free Majorana Pfaffian power
comparisons with 972 through 2592 coordinates at masses
\(-1/2,-1/2592,0,1/3,2\), including odd and even antiperiodic periods.
The finite Fourier fixture retains the full Wilson scalar, all four spinor
coordinates and all three color coordinates. It uses rational identities,
with no floating arithmetic or gauge-integral extrapolation.

The checks concern finite full matrices, source normalization and exact
constants. The interacting pressure existence and its thermodynamic limits
are the analytic proof in sections 2–5. A separately attributed review
is recorded in the companion review note.

[pressure]: ../november_majorana_transfer_20261201/wilson_spatial_pressure_dec09.md
[constant]: ../joint65_20261209/wilson/spatial_pressure_constant.md
[mass]: ../stage35_followup_20261124/sources/signed_mass_transfer_boundary.md
[source]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/dca73e7869c364b5a1a712f1da1ce65a6974ef6a/n1/research/stage25_20261124/source_transfer_theorem.md
[magnetic]: ../wilson_signed_magnetic_contact/README.md
[axes]: ../wilson_temporal_clover_sources/chessboard_review.md
[metric]: ../team_20261124/c14/canonical_source_metric_20261125/proof.md
[convexity]: ../team_20261124/c14/canonical_source_metric_20261125/continuation/physical_ward_compiler/inputs/pr75_convexity.md
[449]: ../joint65_20261211/physical_1212/signed_radius.md
[donor]: https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Massive/Pressure/Runs.lean
