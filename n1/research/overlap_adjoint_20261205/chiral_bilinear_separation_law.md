# Separation of two chiral gluino bilinears on the massless gauge measure

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), C14/D01/E11. Input `a1f7ce951397892456656cdb416b1c0b407548da`. Li Botao, operator. On the unit thermal torus of side $N=32\cdot3^j$ retain the original overlap $D$, charge form $C$, massless partition function $Z_0$ and gauge weight $d\mu_\beta$. The two local bilinears use the same chosen Weyl projection $P_s$ and original color trace. Their sources are the [contact-subtracted chiral masses](reflected_chiral_powers.md): a quaternionic line with projector $P_i$ contributes the factor $1+u(\lambda^TCP_i\lambda/2-1)$ at strength $u$. Take the product over the three color lines at each site in that Weyl space, giving them all the same site strength. Extract the coefficient of $t u$ at strength $t f(x/N)+u g(x/N)$. This defines the specified coincident contact as well as the product at distinct sites. It is independent of the color frame by the [centered mass formula](chiral_kinetic_residue.md).

### The exact source in vacuum units

Only the sector with precisely four zero modes of the selected chirality contributes. Indeed an invertible field has centered chiral Pfaffian independent of the strength, an opposite-chirality kernel gives zero, and a pure kernel of complex dimension $q$ gives a homogeneous polynomial of degree $q/2$ in this chiral source. The untwisted index is divisible by four. Given an isometry $E$ with image the four-dimensional kernel, set $H_f=E^* f E$ where $f$ acts by site multiplication, and $\tau M=\operatorname{Tr}_{\mathbb C}M/2$ on this kernel. Write $p_{\rm red}$ for the product of square roots of the nonzero singular values. For real profiles, the two quaternionic eigenvalues of $H_f$ explain the degree-two identity
$$
 \sqrt{\det_{\mathbb C} H_f}=\tfrac12[(\tau H_f)^2-\tau(H_f^2)]
 \quad(f\ge0).
$$
The polynomial on the right extends to arbitrary real strengths. Polarizing it gives the original ordered two-bilinear coefficient in $Z_0$ units:
$$
 \frac{1}{Z_0}\int_{\rm four} p_{\rm red}
       [(\tau H_f)(\tau H_g)-\tau(H_f H_g)]\,d\mu_\beta.             \tag{1}
$$
Here and below the subscript four denotes the stated minimal pure kernel; no restriction is made on gauge roughness or on terminal visibility. Formula (1) concerns the original fine bilinears with physical-coordinate profiles, with the donor scalar source strength and the stated contacts. Identification of a continuum multiplicative renormalization is a further problem.

For $f,g\ge0$ its integrand is nonnegative: $((\tau H_f)\mathbf1-H_f)$ has the two eigenvalues of $H_f$ interchanged and its trace pairing with $H_g$ is nonnegative. At $f=g=1$ the bracket equals two. The integral $\int_{\rm four}p_{\rm red}d\mu_\beta$ is positive for all sufficiently fine cutoffs by the [smooth seed and its open neighborhood](thermal_charge_one.md). Thus dividing by the **actual homogeneous coefficient** $2\int_{\rm four}p_{\rm red}d\mu_\beta/Z_0$ gives a probability law on two fine sites. Its two one-site marginals are exactly uniform after gauge integration: the single-field marginal is $\tau H_f/2$, and the gauge law and sector are translation invariant including the thermal seam signs in the gluino bundle. The vacuum units in (1) are restored by multiplication by the displayed homogeneous coefficient.

At a bosonic physical momentum $p\in2\pi\mathbb Z^4$, put $f(x)=\exp(ip\cdot x)$ and use $g=\bar f$. Complex bilinear extension of (1) gives the Fourier coefficient of the physical separation law,
$$
 \frac{\int_{\rm four}p_{\rm red}
        [|\tau H_f|^2-\tau(H_f H_f^*)]\,d\mu_\beta}
      {2\int_{\rm four}p_{\rm red}\,d\mu_\beta}.                      \tag{2}
$$
It is real, equals one at zero and has absolute value at most one. The separation probabilities live on the compact physical torus. They therefore have common subsequential weak limits for all continuous tests, with the two uniform marginals on the corresponding translation-invariant joint law. For a given convergent subsequence the separation law is constant off coincidence if and only if **all nonzero fixed physical momenta have the same limiting coefficient**. If their common value is $c$, uniqueness of Fourier coefficients of finite measures identifies that limit with $(1-c)dx+c\delta_0$, where $dx$ is normalized torus volume. Positivity gives $0\le c\le1$. This tests a flat separated chiral correlation while retaining the allowed coincident mass. It is a criterion for the susceptibility-normalized shape; (1) still requires its overall interacting normalization.

### The two-region integral has the vacuum bulk pressure

For any fixed nonnegative bounded continuous $f,g$, each positive on a nonempty open physical region, the positive coefficient $Z(f,g)$ in (1) obeys
$$
                 |\log Z(f,g)|\le C_{f,g} N^4\beta^{-1/40}          \tag{3}
$$
for all sufficiently large $N$ on $\beta=3\log N/\pi^2$. The regions may be disjoint. The upper bound follows from the positive mixed trace, bounded by $2\|f\|_\infty\|g\|_\infty$, and $p_{\rm red}\le N^2p_{1/N}$ on this sector. Indeed the four vanishing singular values supply mass factor $N^{-2}$ in the Pfaffian, and every nonzero singular value grows under the [original mass deformation](spectral_mass.md). Apply [the joint massive and massless pressure bound (1)](massless_relative_pressure.md).

For the lower bound take the fixed smooth charge-one seed. Weak unique continuation for the continuum Dirac operator makes both $H_f$ and $H_g$ positive definite on the four-dimensional continuum kernel: a vector with zero weighted norm vanishes on an open region. Their smallest eigenvalues are positive by finite dimension. The [smooth spectral compactness and kernel matching](smooth_thermal_singular_values.md) give the same lower bounds up to a fixed factor on the fine zero spaces. The mixed trace at this seed is therefore bounded below by a constant independent of $N$. Its reduced Pfaffian differs from the free vacuum Pfaffian $p(1)$ by at most $C N^4\beta^{-1/40}$ in logarithm, by [the charged smooth spectral count and clipped logarithm](charge_four_relative_pressure.md). We spell out the transfer to an integral because the seed itself has zero Haar volume.

Use the seed-translated log boxes and their Gaussian comparison in [the four-mode pressure proof](charge_four_relative_pressure.md). For arbitrary allowed real log arrays $X$ on these boxes the complex ray $U_e(z)=U^0_e e^{zX_e}$, $|z|\le4$, has $\|D(z)-D(0)\|\le C d$, $d=C_0\lfloor\beta^{1/32}\rfloor\beta^{-2/5}$. Continue the centered coefficient by its original exterior expansion. It is a sum of at most $C N^8$ terms up to fixed spin-color factors, each an original Pfaffian minor deleting zero, two or four rows, times products of bounded profile values. There are no transported row factors. With $V=N^4$ and singular values $\sigma_i$ in increasing order at the seed, each minor is bounded on the disk by $(1+Cd)^2\prod_{i>4}(\sigma_i+Cd)^{1/2}$. This follows by compression and the perturbation bound. Dividing by the lower seed value and using $\sum_{i>4}\sigma_i^{-1}\le CV$ bounds the log modulus of the relative holomorphic coefficient by $C_{f,g}\log V+CVd$. On the real ray it is nonnegative. The normalized radial Blaschke–Harnack estimate on $1-\beta^{-1/32}\le z\le1$ in [the vacuum pressure proof (3)](massless_relative_pressure.md) lower bounds its average by its seed value times $\exp[-C_{f,g} Vd(1+\log\beta)]$. The real change $Y=zX$, collar weights, Gaussian density and gluing Jacobian are exactly those of the charged pressure proof; they cost at most $C V\beta^{-1/40}$ in log relative to the pure gauge integral. Since $Z_0$ obeys the same comparison with $p(1)$ times that integral, (3) follows. This bound controls bulk logarithms. The finite, multiplicatively renormalized limit of (1) and the equality of the nonzero Fourier limits in (2) remain open.

Signed by OpenAI Codex.
