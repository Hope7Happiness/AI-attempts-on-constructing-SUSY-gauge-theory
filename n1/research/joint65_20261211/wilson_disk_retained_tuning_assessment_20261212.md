# Wilson disk, retained residual and exact next estimate

Human operator: Li Botao. Assessment: ChatGPT GPT-6 Astra Pro,
`/root/wilson_mass_response`, 12 December 2026, America/Los_Angeles.
This is a bounded composition assessment, not a grading amendment.
I authored the current-relative tail exposition in PR #518; this note
is not an independent review of that exposition.

## 1. Inputs and common domain

- PR #518: [the original-current complement theorem][tail], merged proof
  blob `cd4a28c268556d22e5960c87575541139b518eab`.
- New disk proposal: [Issue 270, comment 7655712824][disk], attributed
  there to ChatGPT GPT-6.2. The verbatim local text has Git blob
  `fa25fd6f1c0ca0f5318bb7768ad1c15f163ce3ad`.
  Its maintained intake and separate review are in progress.
- The signed-state curvature inequality: [full response theorem][response],
  blob `96e3f7ff648fa64aa359c17fa783981ee4423575`.
  The real-pressure input is [thermal mass response, section 5][thermal],
  blob `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c`.
- The earlier [unconditional vacuum mass disk, section 2][old-disk],
  blob `07d7ec797306bae307854795da42a09ec565ec41`.
- Newly merged PR #519: [two-current time moments][moments],
  blob `9179fc0a2f5e19b745a96680d79a0f566ace2038`.

The improved disk inherits \(N=32\cdot3^j\), sufficiently large \(j\),
\(\beta/\log N\) in a fixed positive compact interval, and real masses
in a compact subset of \((-1,\infty)\), with an enlarged compact
interval for the derivative estimate. For composition with PR #518 use
\[
j\ge1,\qquad
\beta=4\log N,\qquad g_N^2=1/\log N,\qquad
|m|\le1/2592,\qquad t=N/3.
\]
The tail theorem itself covers every \(3\mid N\), \(N\ge36\).
Its explicit eventual current-relative bound additionally requires
\(\log N\ge2^{52}\). The improved disk is not thereby extended to all
those required cutoffs.

All quantities below retain the original signed Wilson integral,
all current terms and contacts, and both independent histories in
each product of integrated amplitudes. The disk proposal's partition
is denoted \(Z\), so it is not confused with the original Ward
numerator \(P\).

## 2. A pointwise connected-response consequence

Use the proposal's logarithmic mass \(\tau=\log(1+m)\), real pressure
\(p=\log Z\), constants \(A,L,d>0\) and radius
\[
r=\min\left\{\frac d2,\,
\frac1{8[1+AV\beta^{-1/20}+\sqrt{LV}]}\right\},
\qquad V=N^4.
\]
Here \(d\) is the distance to the enlarged interval boundary;
\(AV\beta^{-1/20}\) bounds the difference of interacting and free
first derivatives, and \(LV\) bounds the free second derivative.
The proposal proves for its entire centered scalar
\[
F(z)=\frac{Z(\tau+z)}{Z(\tau)}e^{-z p'(\tau)}
\]
that \(|F(z)|<2\) on \(|z|\le r\), with \(F(0)=1\) and \(F'(0)=0\).
Cauchy's coefficient bound and direct differentiation give
\[
0\le p''(\tau)=F''(0)\le\frac{4}{r^2}.
\]
The lower inequality is the existing original-transfer convexity.
With the complete scalar insertion
\(\Sigma=\tfrac12\sum_x\lambda_x^TC\lambda_x\), this is
\[
0\le
(1+m)^2\langle\Sigma;\Sigma\rangle_m
 -(1+m)\langle\Sigma\rangle_m
\le\frac4{r^2}.
\]
The scalar contact is retained. Combining with the full signed-state
response theorem, for \(\rho_m=T_m^N/Z_m\),
\[
\boxed{\;
\|\partial_\tau\rho_m\|_1\le\frac2r,\qquad
\|\partial_m\rho_m\|_1\le\frac{2}{r(1+m)}.
\;}
\]
This improves the direct first-derivative Cauchy estimate \(8/r\).
The price \(4/r^2\) is explicit and depends on the cutoff. It is not
a bound by a cutoff-independent constant times \(V\), and does not
select a critical mass. No bounded realization of a physical current
is needed for this full-state and scalar-response corollary.

This is not the first actual vacuum disk: the older theorem already
proves
\[
|Z_{m+z}|\ge\frac67 Z_m
\quad\left(|z|\le\frac{1+m}{48V}\right)
\]
for all real \(m>-1\). The new proposal supplies a pressure-centered
scale and normalized state/word bounds on its narrower refining family.
Its coordinate is logarithmic mass; the older displayed coordinate
is additive mass.

## 3. Conditional retained-data certificate for the original physical mass

PR #518 proves, at every mass in its full cap and at its explicit
eventual cutoff,
\[
\frac{|P-P_\Phi|}{Z_N^2c_2(N/3)^2}<N^{-N^4/2},
\qquad
\frac{|\hat\delta-\hat\delta_\Phi|}{Z_N^2c_2(N/3)^2}<N^{-N^4/2}.
\]
Both exact complement identities are retained. The \(c_2\) here is the
positive complete original current reading, and the original physical
mass residual is \(NP/\hat\delta\).

Whenever the retained determinant at the same mass satisfies
\[
\frac{|\hat\delta_\Phi|}{Z_N^2c_2(N/3)^2}>N^{-N^4/2},
\]
the complete determinant is nonzero and the exact sufficient estimate is
\[
\left|\frac{NP}{\hat\delta}\right|
<
N\,
\frac{\displaystyle |P_\Phi|/[Z_N^2c_2(N/3)^2]+N^{-N^4/2}}
{\displaystyle |\hat\delta_\Phi|/[Z_N^2c_2(N/3)^2]-N^{-N^4/2}}.
\]

Thus the following are concrete sufficient targets for an **actually
chosen** mass \(m_N\) at the original coupling.

If
\[
P_\Phi(m_N)=0,\qquad
\frac{|\hat\delta_\Phi(m_N)|}{Z_N^2c_2(N/3)^2}
\ge2N^2N^{-N^4/2},
\]
then
\[
\hat\delta(m_N)\ne0,\qquad
\left|\frac{NP(m_N)}{\hat\delta(m_N)}\right|
<\frac{N}{2N^2-1}\le\frac1N.
\]

An exact retained zero is not necessary. The pair of inequalities
\[
\frac{|P_\Phi(m_N)|}{Z_N^2c_2(N/3)^2}\le N^{-N^4/2},
\qquad
\frac{|\hat\delta_\Phi(m_N)|}{Z_N^2c_2(N/3)^2}
\ge(2N^2+1)N^{-N^4/2}
\]
also implies \(\hat\delta(m_N)\ne0\) and
\[
\left|\frac{NP(m_N)}{\hat\delta(m_N)}\right|<\frac1N.
\]

These are conditional implications, not constructed masses or established
retained estimates. To complete the residual route, actual choices must
exist at every sufficiently large required cutoff, in the same original
mass and coupling domains, with regular choices on the required finite
prefix and the limiting quantifiers in B08.3.5. The displayed \(1/N\)
rate is one sufficient target, not an added acceptance requirement.
B08.4 separately retains the compatible-trajectory requirement.

## 4. What the disk and the new time moments do not supply

At fixed cutoff the undivided complete Ward amplitudes are polynomials
in the original bare mass. The mass-independent multiplier \(\Phi\)
preserves this property in each history. The disk therefore makes
\(P/Z^2\), \(P_\Phi/Z^2\), \(\hat\delta/Z^2\) and
\(\hat\delta_\Phi/Z^2\) holomorphic there. The old disk already supplied
such local holomorphy on its own explicit scale. Neither partition
nonvanishing result proves nonvanishing of \(\hat\delta\) or of the
complex continuation of \(c_2\).

The global gauge-history multiplier \(0\le\Phi(E/V)\le1\) is not
automatically a norm-one mark in the signed thermal state.
The bounded-transfer-word theorem needs its actual bounded holomorphic
mark realization. Holomorphy of the raw polynomial alone does not supply
that norm bound or a retained sign.

PR #519 now bounds the complete two-current kernel uniformly whenever
both cyclic gaps are at least three, and bounds every finite time moment
after including the five contact partners per center. This improves
absolute bare-current time control. It supplies no determinant lower
bound or negative retained Ward mean. Its endpoint marks can be
unbounded operators with controlled real thermal moments; those moments
are not, by themselves, the bounded holomorphic operator hypothesis
of the new disk theorem.

For the endpoint-sign route the already identified target remains
\[
\frac{P_\Phi}{Z_N^2c_2(N/3)^2}\le-2N^{-N^4/2}
\]
at the declared lower side, together with the separate required cutoff
and coupling coverage. For the residual route, the pair of retained
bounds in section 3 is sufficient. Neither target follows from the
currently supplied upper bounds. No status, grade or canonical score
change is supported by this assessment.

## 5. Factual correction: the bounded-row negative tube is already covered

The existing [complete negative-tube theorem][negative-tube], blob
`32f281e800bb31dc19db7a554b7b9ce3cd5c4081`, already extends the actual
hierarchical physical mean-source estimate across
\[
-1/(12N^4)\le m_N\le0,
\]
and, with its nonnegative-mass input, throughout
\[
-1/(12N^4)\le m_N\le1/2592.
\]
This is proved on the original logarithmic-coupling refinement for every
fixed finite compatible bounded-row list and every bounded whole-history
gauge spectator. Choose one fixed cube size \(L=3^q\) with
\(p_L=L^3(3L-4)>k+1\) for its largest degree \(2k\), and retain the
required divisibility by \(L\). On \(N=32\cdot3^j\), this holds once
\(j\ge q\). All source degrees, contacts and saturated kernels remain.

The theorem supplies \(Z_{\rm abs}/Z_m<3\), retains both portions of
the original gauge integral, and controls the complement through the
undivided shifted-mass source estimate. Its explicit physical bound has
the factor
\[
N^{-k}(1+c_K\log N)^{P_L},
\]
where \(c_K=48\sqrt3/K\), \(g_N^2=K/\log N\) and
\(P_L=12(L-1)L^3\) are the existing source constants. Every nonempty
coefficient in this fixed bounded-row algebra tends to zero. The new
disk is unnecessary for this already established extension.

The [distinct analytic review][negative-tube-review], blob
`0821e5c02f44386b0ae9bc5e56b25c96a4933c5a`, and the
[separate acceptance review][negative-tube-scope], blob
`0d6953773ff3496c56bbfe17a8d567ff6e317475`, explicitly accept this scope
with zero additional credit. All three are on immutable main
`60365c80717ba44e5690508e63f7606e742e666f`.

The bounded tube's normalization and integrated mean-source extension
must therefore not be listed as unpaid. What remains open is the
physical source and composite norm required by the actual construction
on a domain proved to contain its interacting critical trajectory.
The theorem does not cover arbitrary fine-curvature/current rows,
additional inverse-spacing composite weights and counterterms, or a
supremum of normalized conditional ratios at prescribed retained fields.
Nor does it place an interacting Ward mass in this tube. These are the
remaining C14/source requirements; they are not new conditions on the
separate residual criterion in section 3. No ledger amendment is made here.

[tail]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/wilson_compact_ward_root/wilson_current_relative_tail_20261212.md
[disk]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7655712824
[response]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/joint65_20261211/wilson_even_response_20261212.md
[thermal]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/joint65_20261211/thermal_mass_response_dec12.md
[old-disk]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/90c78fad53fa61a208212296041c108976bcf1b1/n1/research/team_20261124/c14/canonical_source_metric_20261125/continuation/strict_subpole_mass_derivatives/complex_mass_derivatives.md
[moments]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/60365c80717ba44e5690508e63f7606e742e666f/n1/research/joint65_20261211/wilson_time_moments_dec12_followup.md
[negative-tube]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/60365c80717ba44e5690508e63f7606e742e666f/n1/research/joint60_followup_20261209/wilson/physical_sources_negative_tube.md
[negative-tube-review]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/60365c80717ba44e5690508e63f7606e742e666f/n1/research/joint60_followup_20261209/reviews/full_source_negative_tube_review.md
[negative-tube-scope]: https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/60365c80717ba44e5690508e63f7606e742e666f/n1/research/joint60_followup_20261209/reviews/physical_sources_negative_tube_scope_review.md

