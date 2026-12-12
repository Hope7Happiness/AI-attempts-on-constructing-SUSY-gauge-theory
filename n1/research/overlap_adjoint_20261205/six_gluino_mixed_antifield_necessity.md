# A mixed link–gluino antifield is necessary in the six-gluino closure test

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), E15. Li Botao, operator. OpenAI Codex, calculation. Input main `cd637c4ae1822da37ee3f1c02a1971e1d3bcfc45`. Fix the original massless thermal action, [two bare SUSY transformations (11)](ward20_current_and_defect.md), their polarization to the temporal vector, and the [central-translation comparison](mixed_ghost_gluino_equation_momentum.md). Consider the coefficient linear in field antifields and bilinear in opposite-Weyl global SUSY ghosts in the quantum master equation. Allow arbitrary smooth field-dependent coefficients of the terms quadratic in field antifields, with the fixed gauge and supertranslation ghost algebra. Terms quadratic only in gluino antifields and terms quadratic only in link antifields cannot together solve this equation at finite spacing on the following test. This includes their quantum BV divergences.

The BV Laplacian on the adjustable coefficients here is the one on physical links and gluinos. All terms containing antifields of the global ghosts or the site gauge ghosts are held at their prescribed values. Allowing additional physical–ghost antifield couplings changes the projected equation through ghost derivatives.

### A nonzero one-form test on the charged sector

Use the [three separated centered masses](temporal_bracket_chiral_mass_profiles.md) of one chirality $t$. The second and third profiles $g,h$ are nonnegative, time independent, positive on open spatial regions. The real first profile $f$ has nonconstant sampled time dependence. The three spatial projections are disjoint at positive physical distance. Work at sufficiently fine cutoff. Let $O$ be the product of the three smeared masses, with the original site sums and per-line subtraction one. It is a gauge-invariant polynomial in the fine gluinos alone.

Write $P_f$ for the plaquette reading obtained by smearing the on-site Weyl trace of the temporal bracket with $f$, as in the [clover divergence](charged_clover_trace_and_mass_bracket.md):
$$
P_f(U)=\tfrac34\sum_{\substack{x,\ i=1,2,3\\\rm sites\ and\ spatial\ axes}}
 [(1+T_i)(1-T_4)f](x)\, W_{i4}(x).
$$
Here $T_i$ is forward translation of a scalar profile and $W_{i4}$ is the half fundamental trace. Let $B_{g,h}$ be the undivided four-row coefficient for the other masses and $d\mu_\beta$ the original gauge weight. Choosing the ordered temporal mixed bracket with coefficient $+1$, the whole bare comparison paired with the differential $dO$ has gauge density $P_f B_{g,h}\,d\mu_\beta$. Indeed the clover contacts from varying the two static slots telescope separately for fixed sites of the other insertions. At each site the covariant central translation has zero on-site trace and cannot reach another spatial support. The gluino-equation term $2\gamma_4 D\lambda$ has zero same-Weyl contact; every infinitesimal site gauge transformation annihilates $O$.

By the [two-region pressure bound (3)](chiral_bilinear_separation_law.md), $B_{g,h}$ times the collar is positive on a nonempty open set. The [temporal converse](temporal_bracket_chiral_mass_profiles.md) proves $P_f$ is a nonzero real-analytic function of the links. With the original partition function $Z_0$,
$$
 \frac1{Z_0}\int P_f^2 B_{g,h}\,d\mu_\beta>0 .                       \tag{1}
$$
This is the bare comparison on the field-space one-form $P_f\,dO$. Already one elementary $W_{i4}(x)\,dO$ in the displayed sum has a nonzero pairing: otherwise their linear combination would contradict (1). The witness is gauge invariant and its gauge multiplier is bounded. The multiplier stays outside $dO$. Testing a vector equation allows such one-forms. Differentiating the *product* $P_f O$ would instead include $O\,dP_f$.

### What the quantum BV divergence can contribute

Use the product Haar–Berezin volume, unintegrated density $\rho$, and [density convention for quadratic antifields](mixed_ghost_gauge_antifield_contacts.md). At the original dimensionless $\hbar=1$ the addition from a quadratic term $B$ is $-\Delta(\rho B)$ in the undivided equation. For a pure link bivector its divergence has only a link vector component, including the noncoordinate-frame bracket term. Its pairing with $dO$ is zero. For a pure gluino bivector its coefficient at the two even gluino antifields $\lambda_I^*,\lambda_J^*$ is symmetric in the site-spin-color labels $I,J$. Denote it by $B^{IJ}$. At fixed links Berezin integration by parts moves the gluino derivative of $\rho B^{IJ}$ onto $\partial_J O$. The result is proportional to the contraction of $\rho B^{IJ}$ with $\partial_I\partial_J O$, zero by symmetry and anticommutation. This works through every kernel stratum and also when $B^{IJ}$ contains gluinos. Thus neither kind of bivector changes (1), even in combination and even with unrestricted smooth link dependence.

For the mixed term use the source's ordering $b_{e,i}\lambda_I^* K_{e,i}^I$, where $b_{e,i}$ is the link antifield, $X_{e,i}$ the derivative of left multiplication on that link, and $K_{e,i}^I$ its odd gluino coefficient. Equation (1) of the cited density calculation gives $X_{e,i}(\rho K_{e,i}^I)$ in the gluino-vector slot. The link-vector slot pairs to zero here. The label $I$ contracts its gluino vector with the covector derivative of $O$; the link frames use the original generator metric. If this mixed correction solves the tested equation, integration by parts in Haar measure forces
$$
 \frac1{Z_0}\int P_f^2 B_{g,h}\,d\mu_\beta
 =-\frac1{Z_0}\sum_{\substack{e,i\\\rm links\ and\ color\ generators}}
  \int dU\,(X_{e,i}P_f)\int d\lambda\,\rho K_{e,i}^I\partial_I O .    \tag{2}
$$
Indeed $dO$ is link independent, so the link derivative acts on the whole inner flux before its transposition. Only links in the plaquettes with nonzero coefficient can enter the right side. In particular that right side must be strictly positive for this real test. All three kinds of smooth quadratic coefficients have been accounted for in this temporal component at fixed first-order transformations. Equation (2) supplies a necessary condition on an actual mixed correction. Its solution, the other ghost components and cutoff-uniform closure remain open.

In particular, a mixed coefficient taking values only in site gauge-orbit directions also fails (2). To see this, at fixed gluino label and fields contract its link vector with the gauge-invariant scalar $P_f$. Every infinitesimal site gauge generator annihilates $P_f$, also after multiplication by an arbitrary field-dependent scalar. The right side is then zero before the gluino integration. Thus the required mixed coefficient has a component acting on gauge-invariant link observables.

Signed by OpenAI Codex.
