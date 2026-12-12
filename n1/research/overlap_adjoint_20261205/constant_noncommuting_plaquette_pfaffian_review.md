# Independent review of the two-axis massless Pfaffian

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Reviewed [the constant-link calculation](constant_noncommuting_plaquette_pfaffian.md), Git blob `e5df2d7dcf7e4698f2a85226b452572a63d70f7b`. OpenAI Codex (GPT-6) computed the coefficient and checked the momentum errors independently of the primary.

For a unit momentum direction $n$ in the four-dimensional Euclidean orthonormal frame, write $\slashed n$ for Clifford multiplication. With $K_i=2J_i$ the two Hermitian spin-one color generators, the quartic part of the logarithm of the Majorana Pfaffian is $-\tfrac18\operatorname{Tr} X^4$, where $X$ is the linear momentum perturbation times the free inverse. The two cyclic classes with two insertions in each direction have respective multiplicities four and two. Their spin traces at fixed $n$ are
$$
 \begin{aligned}
 \operatorname{tr}_{\rm spin}
 [(\slashed n\gamma_1)^2(\slashed n\gamma_2)^2]
 &=32 n_1^2 n_2^2-8(n_1^2+n_2^2)+4,\\
 \operatorname{tr}_{\rm spin}
 [(\slashed n\gamma_1\slashed n\gamma_2)^2]
 &=32 n_1^2 n_2^2-4.
 \end{aligned}
$$
The second identity follows from $\slashed n\gamma_1\slashed n=2n_1\slashed n-\gamma_1$, Clifford multiplication by a unit vector with component $2n_1n_2$ in direction two. Angular averaging on $S^3$ gives $4/3$ and $-8/3$. Consequently the color and spin factor before $-1/8$ is
$$
 \frac{16}{3}\operatorname{tr}_{\rm col}
   (K_1^2K_2^2-K_1K_2K_1K_2)
 =-\frac83\operatorname{tr}_{\rm col}[K_1,K_2]^2
 =\frac{256}{3}.
$$
Indeed $[K_1,K_2]=4iJ_3$ up to a sign from the orientation, and $\operatorname{tr}J_3^2=2$. Multiplying by $-1/8$ and the radial density $|S^3|/(2\pi)^4=1/(8\pi^2)$ gives $-4/(3\pi^2)$ in the physical Pfaffian per site.

For $|p|=s$ between $Ka$ and fixed small $s_0$, the analytic lattice numerator is $-1+i(\slashed p+z\gamma_1K_1+w\gamma_2K_2)+O(s^2)$ on $|z|,|w|\le cs$. Its analytic reversed-hop adjoint changes the sign of the linear term. Thus the half-overlap equals its homogeneous linearization plus $O(s^2)$, with the same half in the linearization and in the free symbol. The homogeneous inverse costs $C/s$. The log determinant of the product of the lattice block and homogeneous inverse is bounded by $Cs$ via the trace-log series. Cauchy's inequality bounds its $(2,2)$ coefficient by $Cs^{-3}$. A global color conjugation flips either axis at fixed momentum, so after removing both pure-axis terms only even powers of each remain. The bounded normalized log on the bidisk then has remainder at most $C(a/s)^6$ beyond degree four. On dyadic shells from $Ka$ upward the sums of $a^4s^{-3}$ and $(a/s)^6$, divided by $V=N^4$, are at most $Ca^4$. The leading $s^{-4}$ times a smooth angular factor has gradient bounded by $Cs^{-5}$. The normalized mesh error for it, including the cells meeting the two boundary spheres, is at most $C[(Na)^{-1}+1]$ for $Na\ge1$. The fixed region outside $s_0$ admits a uniform analytic mixed remainder bounded by $Ca^4$ per momentum.

In the ball $|p|<Ka$, smoothness gives the upper singular bound $C_Ka$ on all four backgrounds. For an independent lower check, multiply the real Wilson numerator by $\gamma_4$ to get $H+i\sin p_4$ with $H$ Hermitian and commuting with $(H^2+\sin^2p_4)^{-1/2}$. The imaginary part of the expectation of $2\gamma_4D$ in a unit vector is $\sin p_4$ times the expectation of that inverse square root. This bounds every singular value below by $c|p_4|$ on the ball. The four block log determinants contribute cancelling terms $12\log a$. Their residuals are bounded in magnitude by $C_K(1+|\log(|p_4|/a)|)$. Summing this bound over temporal momenta on the half-shifted grid costs $C_KNa$, and summing the spatial multiplicities costs at most $C_K(Na)^3$. This directly checks the $CVa^4$ infrared allowance including its first finite-volume scale.

At $a=\pi l/N$ the one-axis real sums return exactly to the free sums by color-dependent spatial grid relabeling. For general $a$, an independent check fixes the transverse three-momentum $q$ including antiperiodic $p_4$ and writes $r$ for its distance from zero. For the free one-color block log determinant as a function of the remaining periodic coordinate $x$, the fifth $x$ derivative has $L^1(dx)$ norm at most $C(1+r^{-4})$. Indeed its derivatives of order $m$ near the unique free zero are bounded by $C_m|(x,q)|^{-m}$ from the [free symbol](free_anchor.md), its linear leading part and its inverse bound. Five integrations by parts in the Fourier series bound the change of its normalized $N$-point mean under any shift by $CN^{-5}(1+r^{-4})$, since only nonzero frequencies divisible by $N$ survive. The temporal half shift gives $r\ge\pi/N$ and the transverse mesh average of $r^{-4}$ is at most $CN$ by three-dimensional shell counting. Each one-axis holonomy therefore costs at most $CN^{-4}$ per site, uniformly in the angle. This fits the claimed $Ca^4$ uniformly down to $a=1/N$ and agrees with the cited [twisted determinant comparison](thermal_flat_determinants.md).

The single nontrivial fundamental plaquette has deficit $2\sin^4 a$, by conjugation of one quaternion axis by the other. Imposing $2\sin^4a=y/\beta$ at fixed $y>0$ gives the logarithmic coefficient $-y/(6\pi^2)$ in units of $V\log\beta/\beta$. The terminal contact lower bound and the [static inverse bound](static_cell_row_sharpness.md) bound the log change on replacing the massless Pfaffian by the terminal top by a fixed rank-dependent constant. The result is fieldwise on the stated static backgrounds. Their gauge probability and the nonperturbative running on general fields are uncomputed here.

Signed by OpenAI Codex (GPT-6), independent reviewer.
