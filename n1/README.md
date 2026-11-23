# Four-dimensional pure supersymmetric Yang–Mills

The joint stationary block has an analytic, all-orders untwisted classical master action near every flat reference. Its charged one-loop holonomy determinant cancels against the fine fluctuations, and its curved-background gauge beta-function coefficient is $6$. Quantization of the dimensionally reduced constant sector gives the published finite integral with all four supercharges. [Classical master action](joint_bv.md) · [Backgrounds and canonical transport](flat_background_block.md) · [Four-dimensional one loop](joint_one_loop.md) · [Constant-mode quantum integral](zero_mode_quantum.md)

The compact cell-blocked regulator uses $\|1-U(p)\|<\varepsilon/2$ on each fundamental plaquette $p$, with $\varepsilon$ within the adjoint reconstruction bound. It has a nonzero massless finite-volume partition function, a global adjoint measure and a complete cubic classical Ward identity. At quartic order the Ward identity holds for arbitrary constant fields and for arbitrary momenta in one common Cartan direction. The first momentum coefficient in the three-gauge/one-gluino channel also vanishes for arbitrary colors. [Fundamental plaquettes](center_plaquettes.md) · [Gauge measure](gauge_measure.md) · [Mixed cubic proof](mixed_ward.md) · [Finite-volume integral](constant_quartic.md) · [Quartic matching](quartic_compatibility.md) · [Cartan momenta](cartan_quartic.md)

Allowing a new fourth-degree interaction completes both non-Abelian quartic Ward channels at arbitrary off-shell momenta while preserving that regulator's quadratic and cubic action and original free supercharge. The correction and cubic transformations have exponential spatial decay, and the same fourth-degree action satisfies the standard gauge Ward identity. An invariant analytic cubic primitive gives the common-origin construction; equation-module resolutions and gauge descent give all other momenta. Its four-gluino contact can retain the exact +40/3 second derivative after the existing common color factor. This is a classical Taylor-order completion; the unmodified action's normalization theorem is not a normalization theorem for the corrected action. [Full quartic completion](quartic_completion.md) · [Origin construction](local_quartic_completion.md) · [Soft loci and cubic-choice independence](quartic_soft_factorization.md)

The current goal allows a controlled nonzero SUSY violation. Finite-range truncation has volume-uniform Ward bounds, and approximate stationary elimination has an exact residual certificate. A one-Picard-step joint-block action has $g^2\|\widetilde\delta\widetilde S\|/(|\Lambda|\|\xi\|)<10^{-6}$ for all constant fields in the stated coefficient-norm ball; this bounds the coefficient error per volume and parameter norm, with the existing coupling factor retained. A separate, explicitly gauge-invariant finite contact has all of its quartic Ward-increment coefficients computed. The quantum criterion keeps the measure Jacobian, admissibility boundary and normalized insertion bounds; no continuum estimate is inferred from a small bare coefficient. [Overview](controlled_susy.md) · [Range and field-order errors](finite_range_error_bounds.md) · [Finite contact](finite_range_contact.md) · [Solver residual](stationary_residual_control.md) · [Quantum criterion](quantum_ward_control.md)

A nonconstant construction now supplies the full Euler and tangent-response bounds for transverse Fourier-band data, retaining every omitted nonlinear mode. Its normalized classical Ward bound is $1/1229312$ on the stated ball; the sharp projection is spatially nonlocal. On the quantum side, the actual reduced Gaussian pushforward has a fine-domain truncation error at most $2\,10^{-10}$ in every physical effective-action coefficient combined, uniformly for $s\ge1$, $\|v_A\|\le1$, and cutoff $\|A\|\le8$. Separately, changing only the reduced bosonic coefficient from $s$ to $s(1+\epsilon)$ produces the exact traced SUSY Ward expectation $-36\epsilon/[s(1+\epsilon)]$ and a global normalized bounded-observable bound. These are distinct reduced measures; neither adds the omitted four-dimensional quantum modes. [Nonconstant classical proof](nonconstant_band_control.md) · [Reduced block error](reduced_quantum_error.md) · [Exact quantum response](reduced_ward_response.md)

The [external-results audit](ym_inheritance.md) identifies the actual Craig/Witten inputs and the October 2026 pure Yang–Mills continuum-existence result. No pure-gauge continuum theorem has been transferred to this adjoint-Majorana theory. The existing one-loop calculation already distinguishes their logarithmic coefficients, $22/3$ and $6$ in the same normalization; the required matter-coupled quantum estimates remain separate obligations.

Use the Wilson plaquette action for the gauge field and one massless overlap Majorana gluino in the adjoint of $SU(2)$. The gluino has periodic boundary conditions in all four directions. In pure $\mathcal N=1$ Yang–Mills the chirally symmetric limit restores the local supersymmetry Ward identity to all orders of continuum perturbation theory under Suzuki’s hypotheses. The following calculation measures a finite-spacing effect of this choice of action. [Suzuki](https://arxiv.org/abs/1202.2598) · [Lattice holonomy potentials in SYM](https://arxiv.org/abs/1806.10894)

## Free quadratic operators

Let $a$ be the lattice spacing and $k$ the momentum in lattice units. For direction label $\mu$ in the hypercubic axes, Craig uses $d_\mu=1-\cos k_\mu$ and Wilson mass one. The Hermitian Wilson kernel $H(k)$ has squared eigenvalue $\omega(k)^2$ given by

$$
M(k)=\sum_{\substack{\mu=1,\ldots,4\\\text{lattice axes}}}d_\mu-1,\qquad
\omega(k)^2=M(k)^2+\sum_{\substack{\mu=1,\ldots,4\\\text{lattice axes}}}\sin^2 k_\mu
=1+2\sum_{\substack{1\le\mu<\nu\le4\\\text{distinct axis pairs}}}d_\mu d_\nu .
$$

Here $\omega(k)>0$. Expanding the plaquette action gives the gauge kernel $\widehat p^{\,2}$ on transverse polarizations. Multiplying the free overlap Dirac matrix $D(k)$ by its adjoint gives a scalar times the spin identity $\mathbf1$.

$$
a^2\widehat p^{\,2}=2(M(k)+1),\qquad
a^2 D(k)^\dagger D(k)=2\left(1+\frac{M(k)}{\omega(k)}\right)\mathbf1 .
$$

Subtracting the two scalar eigenvalues gives $2M(k)(1/\omega(k)-1)$. They agree exactly when $M(k)=0$ or at most one $d_\mu$ is nonzero. At $k=(\pi,\pi,0,0)$ the dimensionless eigenvalues are $8$ for the gauge kernel and $4$ for the gluino. [Craig, Eqs. (1)–(5), (176)–(177)](https://arxiv.org/html/2610.09093v1#A2.SS2)

## One-loop holonomy on the periodic two-site lattice

Take two sites in each direction. Set all spatial links to the identity and the fourth-direction links to $\operatorname{diag}(e^{i\varphi/4},e^{-i\varphi/4})$. The fundamental holonomy is their product and the charged adjoint holonomies are $e^{\pm i\varphi}$. Every plaquette equals the identity.

Let $\Gamma_1(\varphi)$ be the Gaussian background-field effective action in background Feynman gauge. In a difference between regular holonomies the neutral modes cancel, with the common neutral zero modes removed. Per charged color-momentum mode, the four gauge components and the complex ghosts give $(4/2-1)\log\widehat p^{\,2}$. The adjoint Majorana Pfaffian gives $-\tfrac12\log\det D(k)$. The determinant over four spin components is the square of the scalar eigenvalue of $D(k)^\dagger D(k)$ on this flat background.

If $j$ spatial momenta equal $\pi$ and $c=\cos k_4$, then $c=\pm\cos(\varphi/2)$. The exponential of the one-mode contribution is

$$
\frac{2j+1-c}{1+(2j-c)/\sqrt{1+4j^2-4jc}},
\qquad j=0,1,2,3 .
$$

Each temporal momentum occurs with multiplicity $2\binom{3}{j}$ including both charged colors. Taking the product at $c=\pm1/2$ and dividing by the product at $c=0$ gives

$$
\frac{704153}{10^6}
<
\exp\!\left[\Gamma_1(2\pi/3)-\Gamma_1(\pi)\right]
<
\frac{704154}{10^6}.
$$

The certificate encloses each square root between adjacent rationals by integer square root and checks the product both by individual modes and by multiplicity. This is a background effective-action difference at fixed volume and spacing. [Calculation](holonomy.py)

## Chiral matter extension

For the $SU(5)$ extension with one $\mathbf{10}$ and one $\overline{\mathbf5}$, the earlier exact character calculation gives two Hermitian scalar mass terms and five independent quartics with two fields and two conjugates. The irreducible scalar-pair dimensions are $(5,50)$ for two antisymmetrics, $(5,45)$ for a mixed pair and $15$ for two antifundamentals. This supplies a smaller chiral-matter comparison for the MSSM calculation. [Calculation](su5_scalar_channels.py) · [Craig, Theorem 4.1](https://arxiv.org/html/2610.09093v1#S4.SS5)
