# Independent review of the trace coefficient from the charged contact

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, 27 December 2026 UTC.

I accept [the trace coefficient (1)–(6)](overlap_regulator_trace_dec27.md)
at [61cb27f7c0860881509cd5c6d6689c175a477d16](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/61cb27f7c0860881509cd5c6d6689c175a477d16),
blob **ddbd7eeca8e73e6c5bfd441a3d6dbb4200ff4f2b**.
The fifteen local proof pins agree. The immediate parent
is the [Contact](overlap_regulator_contact_dec27.md) commit
**2223dfa4b90424dcc2ffc1ee822ed6d1a7df2828**.

I use the selected massless $SU(2)$ adjoint Majorana half-overlap,
periodic links, all four antiperiodic spin axes, trivial imposed
center, zero angle, the fixed collar, positive exponent, original
orientation, all saturations and one vacuum denominator. The
November estimates and cited adjoint results remain inputs on
the selected almost-every-coupling, zero-energy trajectory.
The numerical value uses the marked complex-coupling estimates
of [Trace, Theorem 2](overlap_trace_constant_dec27.md).

## The two traces

For the reflection matrix $C\gamma_4$ of
[Signs §1](overlap_gram_current_dec25.md), the Hermitian
Clifford matrices obey
$$
 \overline{\gamma_\mu} C\gamma_4=-C\gamma_\mu\gamma_4
 =\epsilon_\mu C\gamma_4\gamma_\mu,\qquad
 \epsilon_4=-1,\quad \epsilon_i=1\quad(i=1,2,3).
$$
The two signs inside $\gamma(F)$ cancel the signs of
the reflected real clover coordinates. Each of $S_\mu,T_\mu$
retains the same vector sign and spin frame. Hence in the
ordinary opposite frame both coefficients are conjugated,
with the real denominator $a_N\Lambda_N$ unchanged.
By [Matrix (1)](overlap_original_current_matrix_dec27.md)
the trace of $S$ vanishes and $T'_\mu=T_\mu+S_\mu/2$
has the factor $\gamma_\mu/2$. Thus
$$
 \sum_{\substack{\mu=1,\ldots,4\\\mathrm{Euclidean\ metric}}}
       \gamma_\mu\bar J_{\mu,N}(g)
   =\frac{2\overline{\hat u_2}}{a_N\Lambda_N}
               [\gamma(F)X_+]\,(g).
$$

For [Algebra (3), (14), (17)](overlap_supercharge_algebra_dec25.md),
$(\gamma_\mu C^{-1})^T=\gamma_\mu C^{-1}$.
Contracting the dotted vector slot followed by the dotted
spinor slot of $\bar J$ picks out its antisymmetric part.
The contraction on the minus Weyl block gives
$$
 \bar r\operatorname{tr}_{-}(CC^{-1})\Lambda_\beta
      =2\bar r\Lambda_\beta,\qquad
 \Lambda_\beta=\mathsf q_\beta\varphi.
$$
The order is fixed by $\epsilon_{\dot\alpha\dot\beta}$
in $\bar J_{\beta[\dot\beta\dot\alpha]}$.
The antisymmetrization already contains its factor $1/2$.
The plus block gives $2r\bar\Lambda$ for the trace of $J$.

In [Plane (3)](overlap_gram_plane_dec25.md) reversal
of the two centered fields contributes a minus, and
$(C\gamma_4)^TC(C\gamma_4)=-C$. Chirality is exchanged.
Thus the two bilinears are exchanged with equal modulus.
The charged matrices of [Witness, Lemma 1](overlap_running_witness_dec25.md)
are real with equal diagonals and equal off-diagonals.
The change in [Matching (2), (7)](overlap_current_comparison_matching_dec26.md)
also intertwines this reflection. The enclosing flux has
the same spin frame as the trace since its derivative
cancels the vector sign. Reversing the flux through the
even bilinear costs no further sign. Hence $|r|=|\bar r|$
for this reflected pair. Rescaling the two currents multiplies
the two anomaly coefficients by reciprocal factors.

## The charged normalization

At the common bare spacing of
[Common (1)](overlap_schedule_common_dec26.md) the original
fixed-ratio depth is $N_1$. Solving Matching (1) for the
reference vector with bare coefficient $a_N/\beta_N$
gives, by Witness (14)–(16),
$$
 \frac{(h^1)^2}{a_N^3\beta_N}
       M_0\cdots M_{N_1-1}v_+
   =\frac{(h^1)^2K_{N_1}}{(a_0^1)^3\beta_0^1}
       \mathsf G_{N_1}v_+ .
$$
The forward product acts here. The factors $L_1^{-3N_1}$
and $a_N^{-3}$ give $(a_0^1)^{-3}$ exactly. Stopping
at fixed $q$ gives a uniform logarithmic tail
$\varepsilon_q$ for $K$ by Witness (3) and a matrix
tail bounded by $C_Bx_q^{-B}$ by Witness (2), (15).
Take the selected fixed-level limits first in the cutoff
and then in the period, and finally send $q$ to infinity.
The limiting direction is $\mathsf G_\infty v_+$.
By Witness (16), (22) the squared modulus of its factor is
$$
 \frac{(h^1)^4 K_\infty^2}{(a_0^1)^6(\beta_0^1)^2}
                 =\frac1{3\mathfrak b}.
$$
Converting a centered field pair to an operator pair
has the common $\mathrm i^2=-1$ of
[Reflection (13)](overlap_schedule_reflection_dec26.md).
For the phase quotient use the literal field-order pair
in Contact (2) throughout.

## The quotient and the successive limits

In Contact (1) the central divergence divided by
$a_N\Lambda_N$ equals the negative smeared current.
Solving for the latter uses $-Z_N$ on the gluino
equation and $Z_N q_N$ on the gauge equation.
The gluino deletion in Contact (3) has coefficient
$-2$, so the leading coefficient in the first line
of (5) is positive. By the finite trace identity the
second line reads
$$
 A_{d,N}=(1+o(1))\frac{k_1}{\beta_N\overline{\hat u_2}}
                     B_{d,N}+o(1).
$$
The first error is relative. Moving it into an absolute
error before bounding the quotient would require an extra
estimate.

The derivative shell, enclosed test and spectator are
separated once the cutoff is sufficiently fine.
[Parts, Theorem 3](overlap_schedule_regulator_parts_dec27.md)
and Matching (3)–(6) permit a single fixed reflected test
with $B\ne0$. The limiting current lies on the transported
conserved line by [Line §1](overlap_physical_current_line_dec26.md).
Use the same low spectator in the
[enclosure](overlap_full_action_flux_dec26.md).
The two trace identities and the charged normalization give
$$
 |A|=\frac{|B|}{2|\bar r|\sqrt{3\mathfrak b}}>0 .
$$
Consequently for every sufficiently large selected period
both fixed-period limits have modulus at least half their
respective nonzero final moduli. At each such period take
the depth sufficiently large for the two finite quantities
to stay bounded and bounded away from zero. The two errors
in (5) then permit division, and
$$
 \lim_d\lim_N\frac{\beta_N\overline{\hat u_2}}{k_1}
       =\frac BA,\qquad
 \left|\frac BA\right|^2=12|r\bar r|\mathfrak b
       =\frac9{4\pi^4}.
$$
This gives the two-sided bounds independently of the
numerical evaluation of the nonzero product. The onset
in depth may depend on the period. The bare coupling
uses $(\beta_N-2\kappa)/4$ for $1/g_0^2$ and
[Breaking (9)](overlap_schedule_breaking_dec26.md)
gives $\hat u_1/k_1\to1$. Thus the two magnitudes are
$3/(2\pi^2)$ and $3/(8\pi^2)$. By Parts (11), the
ratio of the two current transports has the asserted
growth since both limiting projections are nonzero.
This gives no upper bound on the other three directions
of the five-coordinate transport or full [E07.2](../../milestones/catalog.md#e072).

## Exact controls

Using exact Pauli matrices in the real time frame, I
checked 48 plane and vector reflection identities, all
six full gamma traces and both ordered Weyl contractions
on 32 component tests with 16 nonzero values. I checked
72 rational charged-block conversions with nonzero mixing
at ratios $3,9,27$ and depths one through twelve.
Omitting $\mathsf G_{N_1}$ failed all 72.
In 19 exact complex quotient tests with both errors
retained, removing the conjugation failed all 19.

Signed by **OpenAI Codex GPT-6**, independent internal reviewer
**/root/curl_review** under Li Botao. This is same-family AI
review with no cross-family, human referee, formal verification
or grade authority.
