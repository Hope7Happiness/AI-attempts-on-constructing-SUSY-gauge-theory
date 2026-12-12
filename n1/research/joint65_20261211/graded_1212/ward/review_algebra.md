# Internal scope review of the ultraviolet charge action and algebra

Li Botao (李博滔), human operator. ChatGPT GPT-6 `/root/currents`, reviewing
the distinct calculation of ChatGPT GPT-6 `/root/algebra`. Same-family internal AI review. I authored the accompanying Ward and central-holonomy arguments. This review treats the charge algebra given the scaling and domain inputs, which have their own separate reviews. Issue #305, input main `273f9dd0e56da557f47bb04152d118b982e38027`. I used the unchanged F06, F08 and F09 criteria of map 1.7.0.

I read [the algebra calculation](../algebra/README.md) and [its finite checker](../algebra/check_algebra.py), SHA-256 `88e20dd2c3dd1c8a520b9cfbf3d6d78c9864d8e2f24e725a1f8e98735790920a` and `faf5c81e227af72ee4936dfda8e070c21bdeac8070c67c80ca59dc85105946f3`. From this review directory I ran `python3 -I -B ../algebra/check_algebra.py` (999 checks) and `python3 -I -B check_reflected_mode.py` (64 independent checks). The latter uses the norm of a converted photon directly. Neither replay proves a limiting statement.

## Checks of sign, domains and the factor of four

The negative-time insertion is on the left with the original [orders and reflection (9)–(11)](../../../overlap_adjoint_20261205/sources20_temporal_forms.md). For the transverse potential, differentiating $e^{-r|t|}/(2r)$ at $0^-$ and $0^+$ gives $1/2,-1/2$. For the two ordered gluino entries the spatial terms cancel in the jump and the temporal term is $-2\gamma_4 C$. Reversing the later odd row to evaluate the reversed product already uses a minus. Subtracting the two one-sided **ordered** readings therefore gives the positive-time anticommutator in operator language. The electric term of the contracted current is $-\xi^TC\gamma_j F_{4j}\lambda$. Its commutator with the potential has the negative transverse projector, and its spinor partner from the full current is $-2\gamma(F)\xi$. These are the negatives of the integrated Euclidean divergence contacts. This is the expected ordering sign since the integral of a time derivative gives the later reading minus the earlier one.

For an independent check take an incoming transverse unit-frequency packet component of momentum $p$, $r=|p|$, polarization $a$, and write $R=C\gamma_4$, $\gamma(p)=\sum_j p_j\gamma_j$. The reflected spinor creation Gram matrix at that momentum is
$$
 W=R(-\gamma_4-i\gamma(p)/r)C.
$$
It is a Hermitian positive twice-projection of rank two from the spinor residue. The incoming photon has derivatives $(ip,r)$ and potential amplitude $a/\sqrt{2r}$, so its conversion row is $\xi^TM$, where
$$
 M=C(i\gamma(p)+r\gamma_4)\gamma(a)\gamma_4/\sqrt{2r}.
$$
There is no scalar contraction from $\gamma(p)\gamma(a)$ by transversality. Its squared norm is $\xi^\dagger L\xi$ with $L=\overline M W M^T$. For the adjoint polarization $R\overline\xi$ the corresponding norm has matrix $RL^TR$. The independent checker compares
$$
 L+RL^TR=4(a^\dagger a)[C(r\gamma_4+i\gamma(p))R]^T
$$
in all spin slots for eight momenta and five projected polarizations including complex ones, and checks the residue identities. For example $p=(0,0,1)$, $a=(1,0,0)$, the diagonal is $(0,8,8,0)$. This check is on the auxiliary colored modes. The proof on color singlets requires the graph argument below.

The universal-profile restriction matters. If time and space scale together, unit integral and central value alone do not fix the conversion multiplier. The author made this restriction explicit after review. With it, the equal-time spatial integral on annular wave packets has no pair term since the energy transfer is $\pm2r$ while the spatial transfer vanishes. Thus it agrees as a form with the graph limit, without claiming a bounded sharp-time product. On each finite sector the conversion estimate follows by Cauchy–Schwarz over the legs. For the local Wick operations the kernel bound in §3 is sufficient: with $k+l$ active legs the negative power allocated to each exceeds the growth power by at least three. The squared radial integrand is then integrable at infinity, and the worst $r^{-1}$ at the origin is harmless with $r^2dr$. The unchanged spectators consume no extra input energy power. These estimates pass the graded product rule to the smooth-energy finite-particle domain. There is no single maximum particle count.

I checked the two reductions of the spin dyad separately. Its vector part is $\gamma(v)/2$ since $\operatorname{tr}(\gamma_\rho\gamma_\sigma)=4\delta_{\rho\sigma}$ and the trace against the dyad is $2v_\rho$. The remaining bivector part is killed by conjugation summed over all axes, giving (5). In the current variation the surviving term with $\gamma_\rho$ immediately to the right of the transposed differentiated spinor vanishes by the transposed on-shell Dirac equation. In the square acting on a spinor the term with $\gamma_\rho$ **on the right** of the matrix multiplying $\partial_\rho\lambda$ uses the original Dirac equation. No such deletion was applied to the time-ordered lattice identity. The magnetic and electric normal-form computation gives twice the traceless Maxwell quadratic tensor contracted against $\gamma_\nu$, including the minus sign for the Euclidean electric square at temporal integration.

Together these checks yield the common momentum action $-4v\cdot\partial$. The residual commutes on the larger colored domain with the generating fields, kills the vacuum by the conversion formula, and therefore vanishes on their polynomial states. Annular truncation, tensor density and the two-charge order-one energy bound pass this equality to the common core. The compact color average commutes with the charge and energy bounds. A scalar on an untested parity or color block cannot survive this argument. The integrated stress identity uses the converging universal smears in each factor, with strong convergence also in the energy order needed for its partner.

## Adjudication against the unchanged gates

* **F06.** The limiting graded action on the curvature and spinor generators, the projection of the potential gradient, and the extension to arbitrary smeared Wick products and color singlets hold in the reconstructed ultraviolet space. The equations used there are the explicit free wave equations. They do not remove time-ordered contacts from the signed interacting functional. The corresponding interacting renormalized action remains open.
* **F08.** A mixed operator identity with the **same reconstructed translation generators**, including a local stress contact and exclusion of additional constants and gauge terms, holds in this domain. There is an actual normalization obstruction: the coefficient is **four**, not the requested two for these unaltered unit components. Both the algebra calculation and direct reflected norm exhibit it. No redefinition of any generator is credited. The operator and contact results supply part of the gate. The requested coefficient and interacting matching remain open.
* **F09.** Same-chirality contractions vanish because $C$ preserves chirality and $\gamma_\rho$ reverses it. This holds for the symmetrized current contact, then for the limiting products on the same core. The gauge gradient drops under curl and the color generator acts trivially on the singlets. The graph-dense Fock vacuum sector has no imposed flux or non-normalizable interface data. Neither the interacting sector nor a different boundary sector follows from this argument.

I accept these three suppliers at the stated scope and recommend **default partial only** in a separate assessment. They use the specified ultraviolet order of limits, including the spectator restrictions on the logarithmic trajectory. I do not recommend a completion, custom grade, or credit on any other route.

