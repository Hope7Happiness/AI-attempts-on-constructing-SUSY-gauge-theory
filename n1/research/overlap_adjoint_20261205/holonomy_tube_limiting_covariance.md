# Limiting thermal covariance at the fixed terminal resolution

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Use the twelve-dimensional marked ball and transverse tube of [the terminal coefficient comparison](holonomy_tube_terminal_hierarchy.md), with its original contact and ordering. Let $q$ be a momentum on the terminal period-$32$ torus, periodic spatially and antiperiodic temporally. For each alias $k=q+2\pi n$, $n\in\mathbb Z^4$, put
$$
 w(k)=\prod_{\substack{\mu\\\mathrm{coordinate\ directions}}}
       \left(\frac{\sin(k_\mu/2)}{k_\mu/2}\right)^2 ,
$$
using value one at a vanishing component. The ordered limiting covariance in the terminal Fourier basis is
$$
 -\left[\frac12\,1
   -2i\sum_{\substack{k\in q+2\pi\mathbb Z^4\\\mathrm{momentum\ aliases}}}
        w(k)\frac{\slashed{k}}{|k|^2}\right]C^{-1}.                        \tag{1}
$$
Here $\slashed k$ is Euclidean Clifford multiplication in the original Wilson numerator, $C$ the original charge matrix, and the color factor is the adjoint identity. Pairs of Fourier fields carry opposite momenta. The thermal shift excludes $k=0$. For every ordered terminal word the tube integral normalized by its vacuum differs from the Wick polynomial of (1) by at most $C_{A,M,r}(1/\log\log N+1/b)$, where $N=32b$.

To derive the finite-$b$ symbol, in the free field the normalized cell row averages $b^4$ sites with coefficient $b^{-2}$. Orthogonal Fourier normalization on the two volumes gives amplitude $b^{-4}\prod_\mu\sum_{j=0}^{b-1}\exp(ij k_\mu/b)$ on the corresponding fine plane wave. Its squared modulus is
$$
 w_b(k)=\prod_{\substack{\mu\\\mathrm{coordinate\ directions}}}
 \left[\frac{\sin(k_\mu/2)}{b\sin(k_\mu/(2b))}\right]^2 ,
 \qquad k/b\in[-\pi,\pi)^4 .
$$
Use the continuous value at zero. The sum over the retained aliases is exactly one by row coisometry. With $c_b=(1-b^{-1})/2$ the [positive-exponent Gaussian convention](uv20_exact_blocking.md) gives the ordered free covariance
$$
 -\left[c_b\,1+
  \sum_{\substack{k\in q+2\pi\mathbb Z^4,\ k/b\in[-\pi,\pi)^4\\
                   \mathrm{fine\ aliases}}}
       w_b(k)b^{-1}D_0(k/b)^{-1}\right]C^{-1}.
$$
The [free half-overlap](free_anchor.md) has expansion $D_0(p)=i\slashed p/2+O(|p|^2)$ in operator norm at zero, and has no other zero in the Brillouin torus. Inverting by the resolvent identity near zero and using compactness away from zero gives the uniform bound
$$
  \left\|b^{-1}D_0(k/b)^{-1}+2i\,\frac{\slashed k}{|k|^2}\right\|\le C/b
$$
on every retained alias. For $|k_\mu|\le\pi b$, the smooth function $(u/\sin u)^2$ on $|u|\le\pi/2$ differs from one by at most $C u^2$. Its product in the four components implies $|w_b(k)-w(k)|\le Cw(k)|k|^2/b^2$, including any zero numerator by continuity. The sum of $w(k)$ over all aliases is bounded by an absolute constant, since it is at most $C\prod_\mu(1+|n_\mu|)^{-2}$ for $q$ in the principal cube. On retained aliases $|k|\le2\pi b$, so the sum of $|w_b(k)-w(k)|/|k|$ costs at most $C/b$. Every omitted alias has $|k|\ge\pi b$, and the omitted $w(k)/|k|$ sum obeys the same bound. These inequalities prove absolute convergence of (1) and an operator-norm error $C/b$ for the free covariance, uniformly over the finite terminal grid. The contact contributes exactly $|c_b-1/2|=1/(2b)$ to this error bound. Applying the fixed-rank Wick polynomial and the tube comparison gives the assertion.

For a direct finite-spacing check take spatial momentum zero and any allowed temporal momentum $q_4$. The spatial aliases except zero have weight zero. In one temporal dimension the Wilson polar denominator is exactly one, so $D_0(p)^{-1}=1-i\gamma_4\cot(p_4/2)$. Twice differentiating the logarithm of the sine product over the $b$ translates $z_j=(q_4+2\pi j)/(2b)$ gives the squared cosecant sum, and differentiating it once more gives
$$
 \sum_{\substack{0\le j<b\\\mathrm{temporal\ aliases}}}\csc^2 z_j\cot z_j
 = b^3\csc^2(q_4/2)\cot(q_4/2).
$$
The squared average weight contains precisely $\sin^2(q_4/2)\csc^2 z_j/b^2$. Consequently the exact finite ordered covariance at this momentum is
$$
 -\left[\frac{1+b^{-1}}2\,1-i\gamma_4\cot(q_4/2)\right]C^{-1}.
$$
The kinetic term already equals its limit for every $b$. The remaining scalar difference is exactly $1/(2b)$.

The limiting expression is a finite-resolution Gaussian source functional conditioned on the specified tube. The [probability of its gauge saturation](small_total_curvature_probability.md) tends to zero for both unrestricted physical measures.

Signed by OpenAI Codex.
