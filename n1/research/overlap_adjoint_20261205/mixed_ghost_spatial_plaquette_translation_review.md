# Independent audit of the mixed ghost acting on a spatial plaquette

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Reviewed [the mixed temporal translation calculation](mixed_ghost_spatial_plaquette_translation.md), git blob `542e08dfa2ad678a10a28bcca20a6f0867cda540`, on input main `f16712a6aa093d8e0180af15d4d4edf0cd7779d8`.

For the source's odd endpoint matrices, interchange the two odd gluino factors in the reverse product. The resulting coefficient of $[T_i,T_j]$ is the symmetric spin dyad between the color components $i,j$ of the gluino. With $v_\rho=\xi^TC\gamma_\rho\zeta$ this dyad on a link in direction $\mu$ is $C\gamma_\mu\gamma(v)\gamma_\mu/4=C(2v_\mu\gamma_\mu-\gamma(v))/4$. For $v=\hat4$ and spatial $\mu$ it reduces to $-C\gamma_4/4$ independently of $\mu$. Thus the quadratic-gluino insertion at a site is the same even matrix for every incident spatial edge. On an inverse edge, the even derivative sends $U^{-1}$ to $-U^{-1}(\mathcal D_4 U)U^{-1}$. Its incoming and outgoing site terms telescope around every traced spatial path, regardless of repeated edges. Cyclicity kills the commutator at its base. The two supersymmetry parameters have cancelling temporal signs in the link coefficient. The surviving curvature insertion on each positive spatial link is exactly $-2(F_{4\mu}(x)U+UF_{4\mu}(x+\hat\mu))$ by the original normalized variations.

I retained $W=\operatorname{Tr}P/2$ throughout. Cyclic reordering of each curvature term gives a local trace $\operatorname{Tr}(F(P'-1))/2$ with its original traversal coefficient, because the transported clover is traceless and $P'$ is the plaquette based at that insertion. Consequently all errors in replacing loop variables by their limiting curls are controlled by joint convergence and uniform integrability. In detail, the absolute value of $\beta\operatorname{Tr}(F(P'-1))$ is bounded by a constant times a fixed sum of squared scaled plaquette chords, including the rebased plaquette. Their uniform integrability follows from [the local Wilson-loop theorem and its moment argument](running_local_wilson_law.md). For fixed integer $d$, all required loops can be based at one site by fixed stems. The trace of the spectator plaquette is unchanged and its linear stem currents cancel. The given $h_d=\exp[-t\beta(1-W(d\hat4))]$ tends jointly in law to the stated bounded Gaussian tilt. The norm-one Pauli basis has negative Euclidean trace metric after the factor $1/2$. Hence $\beta(W-1)$ tends to $-|X|^2/2$, and its variation along the linearized tangent $-4Y$ tends to $+4X\cdot Y$. This argument retains the interacting Haar–Majorana measure through the application of the Wilson-loop law.

For a one-color curl, the two endpoint evaluations and the four-leaf averages multiply the temporal-curl term in spatial direction $j$ by $c_j^2=(1+\cos k_j)/2$. In a mixed covariance with $X=d_1 A_2-d_2 A_1$ the $A_4$ term drops because the closed-current covariance is the diagonal Fourier inner product divided by the lattice Laplacian. The temporal difference gives the positive multiplier $\sinh E$ after taking the covariance at separation $d\ge1$. Thus the covariances of $X(0)$ and $Y(0)$ with the tilted component are $G(d)$ and $H_c(d)$, respectively; their mutual equal-time covariance is zero. For the variance difference in the translated trace they are $G(d-1)$ and $G(d+1)$.

Completing the square in the tilted component of variance $1/2$ subtracts $t/(1+t/2)$ times the product of its two cross covariances. The three-color unnormalized weight has the factor $(1+t/2)^{-3/2}$. With $C_t=3t(1+t/2)^{-5/2}$, the bracket response is $-4C_tG(d)H_c(d)$ and the central trace derivative is
$$
 \frac{C_t}{4}\big(G(d-1)^2-G(d+1)^2\big)
   =C_t H(d)\overline G(d)>0 .
$$
In particular the derivative has the stated sign also at $d=1$. The integrands of $G,H_c$ are positive on open sets. The open-set inequalities $H_c<H$ and $G<\overline G$ give $-4<R(d)<0$.

Under $\mathbf k=\mathbf q/d$, the limiting radial integrals for $d^4G$ and $d^5H$ are $3!$ and $4!$ with common factor $1/(6\pi^2)$. The lower bound $E\ge c|\mathbf k|$ on the cube dominates also the two additional polynomial weights below. Write $\omega=\mathbf q/|\mathbf q|$. Its sphere means are $\mathbb E(\omega_1^2+\omega_2^2)=2/3$ and $\mathbb E(\omega_1^2\omega_2^2)=1/15$. The factors $\cosh E-1=a/2$ and $B-B_c=|d_1|^2|d_2|^2/2$ give directly
$$
 \lim_{d\to\infty}d^2\frac{\overline G-G}{G}
   =\frac{5!}{2\,3!}=10,\qquad
 \lim_{d\to\infty}d^2\frac{H-H_c}{H}
   =\frac{6!}{15}\frac{1}{2(2/3)4!}=\frac32 .
$$
Inserting these limits in $R=-4(G/\overline G)(H_c/H)$ gives $\lim d^2(R+4)=4(10+3/2)=46$. The two $d^9$ limits follow from $d^4G\to1/\pi^2$ and $d^5H\to4/\pi^2$.

The signed limits refer first to $N\to\infty$ at fixed $d$ with the specified spectator and then to $d\to\infty$. Their signs hold asymptotically in the first limit for each fixed separation. A single trajectory with $d/N$ tending to a nonzero physical distance requires additional uniform control. I accept (1)–(4) with this scope.

Signed by OpenAI Codex, independent reviewer.
