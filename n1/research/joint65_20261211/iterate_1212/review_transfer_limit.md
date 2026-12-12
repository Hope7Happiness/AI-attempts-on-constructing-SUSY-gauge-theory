# Distinct scope review of the Wilson infrared transfer estimates

Li Botao (李博滔), operator. ChatGPT GPT-6, internal AI reviewer
`/root/second`, distinct from the author `/root`, same family.
Issue #270, Wilson–Majorana, map 1.7.0 at
e0db2ff6877dbcad0645d7fe72ad54e410580f7c.
Reviewed [the transfer proof](../charges_1212/wilson_transfer_limit.md),
SHA-256 `f699564f798e40268d957a42e5e17bcbd98f1eacabf2ab8a1c956c4a031842b7`.
I previously reviewed [the centered operator proof](review_charges.md)
and [graph products](review_graph_products.md). Their graph bounds,
joint representation and integer translations suffice. This is
an analytic scope review without additional numerical assertions.

**Decision.** Accept the default partial grades for Wilson F02
(weight two, proposed gain one) and F03 (weight one, proposed gain
one half) on separate assessment. The reasons are distinct. F02
has an unconditional small-transfer reduction in the full physical
energy graphs. F03 proves that a domain limit, if obtained in
the stated smearing class, necessarily commutes with time translations
and $H$. It also identifies a sufficient boundedness estimate for
spatial flux. Neither acceptance statement is complete. In particular
the F03 result does not certify a conserved current or use F02 as
an established convergence theorem.

## F02, all existing conditions

1. “Prove that the localized charge approximants converge on the stated
   dense domain as their spatial support tends to all space.”
   Equation (1) controls the error of replacing the original approximants
   by an explicitly smoothed sequence, without any spectral restriction
   on individual states. This is convergence of the discarded transfer
   part on the entire domain. Cauchy convergence for transfers within
   the shrinking neighborhood remains open.
2. “Show independence of the chosen spatial cutoff profile and auxiliary
   time smearing within the allowed class.” For any two of the prescribed
   fixed smooth profiles dilated with the radius, their discarded parts
   have difference tending to zero in each graph. Low-transfer differences
   remain to be controlled. Fixed physical time-width approximants do
   not admit this energy-transfer conclusion from the present argument.
3. “Control massless long-distance and boundary contributions without
   assuming a spectral mass gap.” The reduction is uniform in spectral
   multiplicity and does not divide by an energy difference. High
   transfers of the first flux derivatives satisfy the same estimates
   by applying them to the differentiated profiles. Zero and small
   transfers, including degenerate blocks, still require separate
   infrared control. The fixed positive spacing is essential.

I checked the normalization and spectral localization. The inverse
Fourier kernel at width $D=b^\delta$ has transform $f(Du)$.
Sampling at integer arguments periodizes the latter, without a second
copy near zero for $D\ge1$. The product measure is signed and has
uniform total variation and vanishing positive moments. The finite
partition argument applies on bounded input and output bands, where
fixed translates converge in operator norm and the total variation
dominates the integrals. On the torus use phase distance on the
circle, including transfers across the choice of branch. For the
spatial Taylor remainder the intermediate derivative, translated
by an arbitrary real fraction of the shift, has at most $C b^3$
nonzero samples. Minkowski before taking the shift moment therefore
costs $b^{3/2}(D/b)^k$. Time gives $(D/b)^k$ times the prescribed
time derivative norm, with its existing powers of $R^{-1}$. This
proves (1) with one graph loss. Telescoping a product of fixed length
costs the stated extra powers of $b$ and one graph index per charge.
Choosing $k$ after the word length proves decay faster than any fixed
inverse power. These are genuine strong estimates, including for
excited vectors. They do not use a vacuum-only criterion.

## F03, all existing conditions

1. “Prove the limiting charges are independent of time and commute
   with physical time translations, or their Hamiltonian generator,
   on the stated domain in the required sense.” For every strong
   domain limit in this family the implication is proved. It relies
   solely on the boundedness that convergence itself would supply.
   No F02 limit has yet been constructed on the whole domain.
2. “Pass the local current conservation equation to the global charge
   only after estimating the spatial boundary flux.” The estimate for
   one spatial derivative applies under the explicit additional
   pointwise boundedness of the undifferentiated spatial-current
   smearings. This condition remains unverified. The charge result
   proceeds through time translations directly and never asserts
   global conservation based on an unestimated boundary term.
   The renormalized Ward defect is also open.

For (2) the domain with increasing $L^j$ graph norms is a Fréchet
space. The Baire argument controls the sequence uniformly by one
finite input graph norm. Conjugating by translations preserves that
uniformity. The total variation cost of one time derivative of the
smearing measure is $\|p'\|_1/D$. Spatial differences cost no more
because the intervals between neighboring samples partition the
real line. Thus (2) follows for the averaged sequence. For the
difference from that sequence one needs $r=1$ for the left $aH$,
and $r=0$ on $aH\psi$ for the right one. Both fit the graph loss
of two. The error is bounded by the required $b^{-\delta}$ when
$k(1-\delta)>3/2+\delta$. On a strong-limit sequence the right side
of $H Q_R\psi=Q_RH\psi+[H,Q_R]\psi$ converges to $QH\psi$ and the
left argument converges to $Q\psi$, giving the unbounded-domain
statement by closedness. There is no interchange of limits involving
a momentum density or a presumed conserved-charge algebra.

No other gate, regulator, continuum limit or global vacuum assertion
is assessed in this review.
