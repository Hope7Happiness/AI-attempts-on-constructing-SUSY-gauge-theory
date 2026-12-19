# Independent finite-diagnostic and packet review

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited immutable checker commit: `64e578569bec176d4d076c41a4b2d2f569ae1898`\
Source main referenced by the packet: `25a5c5338536ca36d70a1e318499826213f64ad5`

## Finite diagnostics

Both working-tree scripts matched the pinned blob hashes and were run with Python 3 in isolated mode:

$$
\texttt{check\_overlap\_collective\_opening\_dec19.py}:
\qquad 57184\ \text{exact checks passed},
$$

$$
\texttt{check\_overlap\_collective\_words\_dec19.py}:
\qquad 370323\ \text{exact checks passed}.
$$

The opening replay covers exact rational quaternionic frame identities, moving-frame Schur cancellations, rank-one quaternion contractions, pivot/elimination bounds, Cauchy--Binet volume identities, accidental-zero cases, square-root volume powers, forced zeros, and the $N$-power conversion. The word replay covers weighted velocity normalization, torus determinant identities, noncommuting prefix slots, square combined-label matrices, positive fixed points and Neumann tails, repeated-link Cauchy estimates, partial ternary suffixes, divisor residues, convexity, origin probabilities, Hölder, scale maximization, neutral/charged powers, trace windows, shrinking gaps, contact pair counts, and cycle bounds.

These are finite algebraic diagnostics. They use rational/integer fixtures and toy matrices; they do not perform gauge quadrature and do not prove Wilson locality, analytic resolvent bounds, Haar-density integrability, thermodynamic limits, or normalization.

## Independent packet decision

The #305 collective packet is technically coherent but conditionally complete only. For fixed low ranks and fixed derivative/moment orders, the packet supplies the following chain:

1. The collective real opening gives the $V^{-1/2}=N^{-2}$ lift for every paired low singular value on the strict admitted event, with fixed coordinate lists and separated complementary gap.
2. The weighted metric and word flow extend the construction to arbitrary distinct-link words up to $4V$ and arbitrarily small positive gauge margins. The $s_f^{-4}$ collar term compensates small positive margins; the boundary $s_f=0$ remains excluded.
3. The transported-word oscillatory estimate has frequency $\sqrt R$ for $R=N^\epsilon$ and beats any fixed polynomial site-list count after choosing a sufficiently high fixed integration-by-parts order.
4. The origins argument gives the spatial moment under the explicit global event $\mathcal A_{p,\eta}$; the ternary divisor repair makes the partial-suffix geometry valid.
5. The terminal theorem converts the moment into all mean-row assignments. The neutral estimate requires $\Gamma_l(p,\eta)>l$ for the finite low-row set. The charged estimate requires the two-plane event, coupling, strict charged saving, and $c<\delta/8$.
6. The contact theorem has a separate rank-free invertible branch under

$$
 \operatorname{Tr}G^{-2}\le C_0N^{2+\alpha},
 \qquad \|G^{-1}\|\le C_0N^\kappa,
 \qquad \alpha<2/5,
$$

with the stated rate, but it does not control the complement of this intersection.

## Precise analytic qualifications

The packet still assumes, rather than proves internally, the following:

- fixed separated spectral circles/collars and Wilson exponential locality, including the complex angular strip used for the resolvent supremum;
- fixed-rank moving-frame and complementary-gap bounds in the low-cluster branch;
- translation covariance of the original gauge law, including thermal seam signs, before measurable terminal restrictions are imposed;
- the pressure/collar exponential moment used to control the residual small-face-margin set;
- charged comparison in original $Z_0$ units on the explicitly tested two-plane event;
- fixed derivative order, fixed polynomial/contraction degree, and fixed low ranks. Constants are not uniform in these quantities when they grow with $N$;
- open positive gauge support. No logarithmic density is evaluated on a zero-weight face;
- event restrictions such as $\mathcal A_{p,\eta}$ or the invertible set $\mathcal S$ are not removable by the finite checkers.

The finite diagnostics do not certify analytic compactness, trace-class convergence, Haar pushforward integrability, complement probabilities, or equality of physical source normalizations.

## Remaining milestone gaps

The packet does not by itself close C14 or C18. It proves conditional overlap/contact coefficient estimates on admitted or explicitly spectral/moment-restricted events, but does not establish the complete physical source theorem after adding all event complements, unrestricted large clusters, and the required global normalization/readback.

It does not close D01 or D02. In particular, charged-sector estimates remain conditional on the two-plane/coupling/strict-saving hypotheses (or else are stated in $Z_{\rm red}$ units), and the rank-free contact result controls only invertible fields satisfying (2). The vacuum-null charged sector and the complement of (2) remain outside the proved $Z_0$ comparison.

No continuum or volume-reconstruction statement, uniform growing-rank theorem, or final Ward/physical-source identification follows from these checkers or from the conditional integrated lemmas alone.

## Overall decision

The packet is accepted as a coherent collection of conditional technical lemmas with the finite diagnostics reproduced exactly. It is not accepted as unconditional closure of C14/C18/D01/D02. The scientifically correct status is: finite checker validation passed; analytic hypotheses and event restrictions remain active; physical milestone closure remains open.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
