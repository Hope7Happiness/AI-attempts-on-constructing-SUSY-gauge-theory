# The temporal zero mode of the projected mixed-ghost equation

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap E15. Li Botao, operator. OpenAI Codex, calculation with the source-independent Haar construction suggested by Codex `source_review`. Fix the thermal box and the original temporal opposite-Weyl bracket. Use a product $O$ of any odd number of centered mass sums of the same chirality, with pairwise spatial separation greater than two edges. Each mass profile may depend on time. Its spatial dependence and its complex temporal Fourier modes are arbitrary. The field-space covector $dO$ differentiates the mass polynomial alone. The external link test $L$ in $L\,dO$ may depend on every link and need not be translation invariant.

At a site $x$ set $c_x$ equal to one eighth of the sum of the temporal face traces $W_p$ through $x$, counted positively on their lower temporal vertices and negatively on their upper ones as in [the local correction](plaquette_mixed_antifield_source_derivative.md). In the original fixed Grassmann frame use the odd density $D^I=\rho c_x\lambda^I(x)$ for each coordinate $I$ at $x$. Denote by $F_O$ its Berezin pairing with the left derivative $\partial_I O$. This is exactly the full bare link density on $dO$ in the specified temporal comparison. Indeed, the [odd mass bracket proof](temporal_bracket_chiral_mass_profiles.md) up to the final temporal summation applies before imposing static profiles. The clover trace at the marked site is $6c_x$. For the Euler derivative the $2(M-3)$ terms have $4k+2$ Wick rows and vanish, and the constant $6$ multiplies the remaining $4k$-row coefficient, where $2k+1$ is the number of masses. Cross-site replacement contacts miss the separated supports. The central gluino translation has zero on-site trace and the equation row has zero same-Weyl contact. These statements hold on every admitted field and extend to the smooth undivided density with zero exterior value.

### A necessary and sufficient condition with the temporal links held fixed

Order the $3V$ spatial links, where $V$ is the number of sites. On coefficient functions let $E_e$ integrate just the spatial link $e$ against normalized Haar measure, retaining the others. For each $e$ let $D^I_e$ be $D^I$ averaged over all preceding links. Put
$$
 J_e^I(Y)=\int_{SU(2)} dk\int_0^1 ds\,
        (\log k)\,D^I_e(\ldots,\exp[-s\log k]Y_e,\ldots).
 \tag{1}
$$
Take the principal logarithm off the single Haar-null antipode. The other link arguments and the Grassmann frame stay fixed. Each $J_e^I$ is smooth in all output links by differentiation under the integral over a compact parameter domain, and is equivariant under site gauge transformations by conjugating $k$ in the link-tail frame. If coordinate symmetries permute the chosen spatial edge order one may average over the permuted orders. The generator norm is that for $T_i=-i\sigma_i/2$. The left generator derivative along $\log k$ of the integrand's scalar factor is minus its $s$ derivative, since $\log k$ commutes with its own exponential. Thus the link divergence equals $D^I_e-E_eD^I_e$. Summing in the edge order telescopes:
$$
 \mathrm{div}_{\rm sp}J^I=D^I-\int D^I\,dU_{\rm sp}.
$$
Here $dU_{\rm sp}$ is spatial product Haar at the fixed temporal links. After Berezin contraction, subtracting the divergence leaves exactly $\int F_O\,dU_{\rm sp}$ as a function of those temporal links. Conversely every smooth spatial divergence has zero spatial Haar mean. Vanishing of this conditional mean is therefore necessary and sufficient for a smooth spatial **density** solution tested against all $L$. The same tensor (1) works for all the mass words with vanishing conditional mean.

Suppose each profile is a temporal character times a spatial profile. Write $m_j$ for its integer character modulo the fine period $N$, with forward shift factor $\exp(2\pi i m_j/N)$. At fixed temporal links apply the endpoint $R_1$ of [the time transport](charged_temporal_translation_flux.md), which is a product-Haar-preserving permutation and rotation of the spatial coordinates. It shifts gauge observables by one unit of time up to a site gauge transformation. The signed spin translation across the thermal seam has Berezin determinant one and a mass is even. Consequently $F_O(R_1U)$ is $F_O(U)$ times the inverse of the product of the source shift factors; this follows either by renaming the sites in the mass sums or by time-translating the undivided cofactors before evaluation. If
$$
 \sum_{\substack{j\\\mathrm{mass\ slots}}}m_j\ne 0\pmod{N},
 \qquad\text{then}\qquad \int F_O\,dU_{\rm sp}=0.
$$
Formula (1) therefore cancels the projected response against **every** smooth external $L$ in each nonzero total temporal momentum sector. By linearity this includes any superposition without a total zero mode. Static spectators with one arbitrary first profile also satisfy the conditional mean identity since their all-static component is fieldwise zero. For arbitrary opposing nonzero slot frequencies with zero total momentum, (1) retains precisely the conditional Haar remainder.

For a projected scalar input, integration over $Y$, $k$ and $s$ gives $\|J_e\|_1\le\pi\|F_O\|_1$ for (1) after pairing. The constant is the mean norm of the principal logarithm, $(4/\pi)\int_0^\pi\theta\sin^2\theta\,d\theta=\pi$. For the separated two static, nonnegative spectator profiles and a fixed Lipschitz physical first profile in the [anisotropic Ward estimate](anisotropic_plaquette_susy_bound.md), this gives
$$
 \frac{\sum_{e\ {\rm spatial\ links}}\|J_e\|_1}{V^2 Z_0}
 \le \frac{3\pi C_{g,h}\operatorname{Lip}(f)}{N\beta^{81/80}}\,Z(g,h).
$$
The norm here is after testing the Grassmann slots with $dO$. The two-mass coefficient $Z(g,h)$ retains its original normalization. Formula (1) works on the ambient link group. Its density can have support outside $w_\beta>0$, where division by $\rho$ to obtain an action coefficient fails. For a smooth action coefficient on the original measure and the exact residual there, see [the interior construction](charged_interior_mixed_action.md).

Signed by OpenAI Codex.
