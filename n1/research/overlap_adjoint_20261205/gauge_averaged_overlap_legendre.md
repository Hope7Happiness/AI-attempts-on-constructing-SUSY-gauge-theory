# The interacting overlap two-point vertex and the quadratic Wilsonian Ward defect

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), B08.5 supplier, input main `65c41caf512cd0f3e63ae953f57915a13261edc3`. At zero bare mass and zero center background use the original complete adjoint overlap $D$, the charge matrix $C$, the spin chirality $\mathrm{chir}$ and the thermal spin structure. Block to any depth $b=3^j>1$ with the original transported coisometry $Q_b$; $Q_b^T=Q_b^*$ in the real color frame. Let $d\mu$ be the positive gauge weight on a fixed final coarse-link Haar fiber, or its unrestricted integral including the coarse links. The original blocking contact, the centered physical contact, and the coefficient in the lifted fine matrix are
$$
 c_b=(1-b^{-1})/2,\qquad c=c_b+b^{-1}=(1+b^{-1})/2,\qquad t_b=(b c_b)^{-1}.
$$
The two probability weights used below are the scalar coefficients of the source polynomial and the Wilsonian density respectively. Their bodies are the vacuum $p_0=\operatorname{Pf}(CD)$ and the original terminal top $T_b$; neither is substituted for the other.

### Raw source amputation and the finite Legendre transform

Let $\mathcal Z_b(\eta)$ be the actual integrated source polynomial in the original odd source $\eta$, with its blocking contacts. Its body is $\mathcal Z_b(0)=\int p_0\,d\mu$. Assume this body is positive in this section; the unrestricted gauge integral satisfies it. Define $W(\eta)=\log[\mathcal Z_b(\eta)/\mathcal Z_b(0)]$ by the terminating Grassmann series. Its constant and linear parts vanish. Write its quadratic term as $\eta^T G C^{-1}\eta/2$, so that the raw field covariance in the positive Berezin exponent convention is $-G C^{-1}$.

At an invertible fine field the [composed original kernel](uv20_exact_blocking.md) gives the raw source quadratic matrix $(c_b 1+b^{-1}Q_b D^{-1}Q_b^*)C^{-1}$. At any singular fine field, the nullity of $D$ is at least four. Indeed on its kernel each chiral multiplicity is even by quaternionic reality and their difference is divisible by four by the [untwisted index theorem](nonabelian_center_index.md). The scalar and all two-row complementary minors therefore vanish, including the contact times the scalar. Thus
$$
 G=c1+\frac{b^{-1}}{\mathcal Z_b(0)}
       \int_{\{p_0>0\}}p_0 Q_b(D^{-1}-1)Q_b^*\,d\mu .
                                                               \tag{1}
$$
The integral is a finite two-row coefficient before division by the positive number $\mathcal Z_b(0)$. For example, every matrix entry of $p_0D^{-1}C^{-1}$ at invertible fields is a signed complementary Pfaffian of the contraction $CD$, of absolute value at most one by its determinant. Higher source coefficients retain their original undivided contributions on $p_0=0$.

The fine circle gives $\operatorname{Re}D^{-1}=1$ and $\mathrm{chir}\,D^{-1}\mathrm{chir}=D^{-*}$. Since $Q_b$ preserves chirality,
$$
 G+G^*=2c1,\qquad \mathrm{chir}\,G\,\mathrm{chir}=G^*,
 \qquad \|G^{-1}\|\le c^{-1}.
$$
Putting $A=G^{-1}$ yields the exact interacting Ginsparg–Wilson equation for the amputated quadratic vertex:
$$
 \mathrm{chir}\,A+A\,\mathrm{chir}=2c A\,\mathrm{chir}\,A.
                                                               \tag{2}
$$
This estimate allows arbitrary finite inverses of the fine massless matrix to enter (1). Its uniform inverse bound is for the charge-factored raw averaged two-point matrix, including the physical contact.

Use left Grassmann derivatives and put $\phi=\partial^L_\eta W$. The linear part of this map is $GC^{-1}\eta$, invertible by (1). To solve for $\eta(\phi)$, start with $CG^{-1}\phi$ and successively cancel the error in each odd homogeneous degree by applying $(GC^{-1})^{-1}$. Nonlinear terms start at degree three and cannot change a degree just canceled. The recursion terminates in the finite Grassmann algebra and is unique. In the physical plus convention set
$$
 \Gamma(\phi)=W(\eta(\phi))-\eta(\phi)^T\phi .
$$
With left variations $\delta W=\delta\eta^T\phi$ and $-\eta^T\delta\phi=\delta\phi^T\eta$, so $\partial^L_\phi\Gamma=\eta$. The quadratic term of $\Gamma$ is $\phi^T C A\phi/2$. The recursion uses the **complete** $W$ and includes all induced higher vertices.

For $R=i\,\mathrm{chir}$ the [all-depth axial source identity](axial_block_contacts.md) gives, since $R C^{-1}R^T=-C^{-1}$,
$$
 W(R^T\eta)=W(\eta)-c\,\eta^T C^{-1}\eta .
$$
Differentiating once and using the Legendre inverse gives the full finite transformation, with $\eta=\partial^L_\phi\Gamma$ on the right:
$$
 \phi'=R^{-1}(\phi-2c C^{-1}\eta),\qquad
 \Gamma(\phi')=\Gamma(\phi)+c\,\eta^T C^{-1}\eta .                  \tag{3}
$$
Indeed $R\phi'=\phi-2c C^{-1}\eta$ and $(R^T\eta)^T\phi'=\eta^TR\phi'$. The transformation in (3) is conjugate through the invertible source-gradient map to $\eta\mapsto R^T\eta$, hence its fourth iterate is the identity. In particular this explicitly performs the raw, contact-preserving amputation left open by the [connected-cumulant identity](axial_block_contacts.md). It does not require the contact-subtracted two-point matrix to have an inverse.

### Quadratic part of the actual averaged Wilsonian action

For the Wilsonian density in the retained Grassmann field $\chi$, assume its integrated scalar body $\int T_b\,d\mu$ is positive. This also permits a coarse fiber whose integrated fine vacuum vanishes. The [fixed-field terminal determinant](terminal_spectral_probability.md) gives, on $T_b(U)>0$,
$$
 D_b(U)= c_b^{-1}\{1-t_b Q_b[D+t_b Q_b^*Q_b]^{-1}Q_b^*\},
 \qquad
 \rho_b(\chi;U)=T_b(U)\exp[\chi^T C D_b(U)\chi/2] .
$$
On $T_b=0$ the full polynomial in $\chi$ vanishes. To see the zero-mode mechanism, a vector in the kernel of $D+t_b Q_b^*Q_b$ has $\|Dv\|^2+t_b\|Q_bv\|^2=0$ by $\operatorname{Re}D=D^*D$. The joint Gaussian then omits a fine Grassmann direction entirely, including in the cross term with $\chi$. On $T_b>0$ with $p_0=0$, this Gaussian formula still holds and its terminal quadratic matrix may be singular.

For completeness, on $p_0>0$ the Schur formula gives $D_b^{-1}=c1+b^{-1}Q_b(D^{-1}-1)Q_b^*$. Thus $D_b+D_b^*=2cD_b^*D_b$, with $\mathrm{chir}\,D_b\,\mathrm{chir}=D_b^*$. At $T_b>0$ with $p_0=0$, rotate the unitary polar factor temporarily, $D_\theta=[1+e^{i\theta}(2D-1)]/2$. It still satisfies the circle and is invertible along a sequence $\theta\to0$. The lifted matrix at $\theta=0$ is invertible, so the ordinary terminal Schur formula for $D_\theta$ converges and the circle passes to the limit. Only the circle is used for the complex rotation; chiral Hermiticity at the original real field follows directly by adjointing the actual Schur formula. In finite dimension $2cD_b-1$ is therefore unitary, also on these fine vacuum-null strata.

Denote averaging with the probability $T_b\,d\mu/\int T_b\,d\mu$ by $\mathbb E_T$. The original hard gauge integration gives exactly
$$
 \log\frac{\int\rho_b(\chi;U)\,d\mu}{\int T_b\,d\mu}
 =\log\mathbb E_T\exp[\chi^T C D_b\chi/2] .
$$
Its quadratic kernel is $\bar D_b=\mathbb E_T D_b$. Every higher coefficient is the corresponding finite cumulant from this same logarithm. Subtraction of the averaged fieldwise circle gives the quadratic defect exactly:
$$
 \begin{aligned}
 0\ &\le\ \bar D_b+\bar D_b^*-2c\bar D_b^*\bar D_b\\
 &=2c\mathbb E_T[(D_b-\bar D_b)^*(D_b-\bar D_b)]\\
 &=\frac{1-(2c\bar D_b-1)^*(2c\bar D_b-1)}{2c}
 \ \le\ \frac{1}{2c}\,1 .                                                \tag{4}
 \end{aligned}
$$
The final bound follows by averaging the unitaries $2cD_b-1$. Left multiplication by $\mathrm{chir}$ in (4) gives the defect of $\mathrm{chir}\,\bar D_b+\bar D_b\,\mathrm{chir}-2c\bar D_b\,\mathrm{chir}\,\bar D_b$. Positivity in (4) is for the Hermitian expression before that multiplication.

For the full, unrestricted gauge integral this defect is nonzero at every finite cutoff on $N=32b$ and every finite positive coupling. At the identity field the fine thermal overlap and $D_b$ are invertible, with $T_b>0$. At the [admitted flat thermal resonance](terminal_thermal_holonomy.md) the actual terminal rows detect the eight fine null modes, $T_b>0$, and $T_b\operatorname{Pf}(CD_b)=p_0=0$. Thus $D_b$ is singular there. Both fields have identity plaquettes. By continuity of their lifted inverses and strict positivity of the weights, open neighborhoods of both have positive $T_b\,d\mu$ mass and their $D_b$ matrices have separated least-singular-value ranges. A vanishing covariance operator in (4) would give $\mathbb E_T\|D_b-\bar D_b\|_{\rm HS}^2=0$, contradicting those ranges. This proves positive trace of the defect at each such cutoff. Its lower size can depend on $N$.

The two-point source amputation uses $\int p_0\,d\mu$. The Wilsonian density uses $\int T_b\,d\mu$. The exact equations (2)–(4) supply neither a uniform comparison of those two integrals nor locality of the full Legendre vertices in physical units. Matching the Ward mass prescription to a renormalized local mass coefficient under those uniformities remains open.

Signed by OpenAI Codex, independent investigator `spatial_review`.
