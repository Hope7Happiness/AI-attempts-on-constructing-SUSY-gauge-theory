# The temporal mixed ghost on a separated spatial Wilson plaquette

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), task __overlap-adjoint-20261205__, E13/E14/F08 suppliers. Li Botao, operator. Input main __f16712a6aa093d8e0180af15d4d4edf0cd7779d8__. Use the untwisted thermal sequence $N=32\cdot3^n$, $\beta=3\log N/\pi^2$ and the original massless adjoint gauge–Majorana measure. In the spatial 12-plane write $W(x)=\operatorname{Tr}P_{12}(x)/2$ for the normalized elementary Wilson trace. At integer time separation $d\ge1$ use the bounded gauge spectator $h_d=\exp[-t\beta(1-W(d\hat4))]$, $t>0$ fixed. We compare the temporal component of the mixed supersymmetry anticommutator to the original central lattice difference $\partial_4^cW(0)=[W(\hat4)-W(-\hat4)]/2$.

### Exact cancellation at the spatial corners

For commuting spinors $\xi,\zeta$ of opposite chirality use the [original bare variations (11)](ward20_current_and_defect.md), with both spinors constant on the fundamental box and continued antiperiodically. The mixed bracket $\mathcal D_v=\{Q_\xi,Q_\zeta\}$ depends on $v_\rho=\xi^TC\gamma_\rho\zeta$. Extend it linearly to sums of Weyl dyads. The donor spin matrices give
$$
 \xi\zeta^TC+\zeta\xi^TC=\tfrac12\gamma(v),\qquad
 \gamma(v)=\sum_{\rho\ {\rm axes}}v_\rho\gamma_\rho .
$$
The four opposite-chirality basis dyads span all vector components, as checked in [the spin and link replay](check_mixed_ghost_translation.py). The temporal unit vector is half the dyad $(e_2,e_3)$ minus half the dyad $(e_1,e_4)$ in this basis. Its bracket is denoted by $\mathcal D_4$.

On the positive link $U$ from $x$ to $y=x+\hat\mu$, use $L_{x\mu}(\xi)=\sum_i(\lambda_x^{iT}C\gamma_\mu\xi)T_i$ from [the chiral square](chiral_ghost_square_plaquette.md). For each fixed direction $\mu$ its matrix anticommutator with $L_{x\mu}(\zeta)$ is
$$
 H_{x\mu}(v)=\tfrac14\sum_{\substack{i,j\\\mathrm{color\ generators}}}
       \lambda_x^{iT} C(2v_\mu\gamma_\mu-\gamma(v))\lambda_x^j[T_i,T_j].
$$
Indeed exchange the odd gluinos in the second matrix product, then symmetrize the spin dyad against the color commutator. For the original clover $F_{\rho\mu}(x)$ the graded product rule gives
$$
 \mathcal D_v U=-2\sum_{\rho\ {\rm axes}}v_\rho
 [F_{\rho\mu}(x)U+UF_{\rho\mu}(y)]
 +(g/2)^2[-H_{x\mu}(v)U+U H_{y\mu}(v)].                              \tag{1}
$$
The curvature variations of the left endpoint give $-\xi^TC[\gamma(F),\gamma_\mu]\zeta$ in each color by transposition. The Clifford commutator is $2\sum_\rho\gamma_\rho F_{\rho\mu}$. The right endpoint has the same sign, and the crossed left-right gluino terms cancel. The two thermal signs cancel in each spinor bilinear.

For $v=\hat4$, $H_{x\mu}(v)$ is independent of the spatial direction $\mu$ at fixed $x$. The last pair in (1) therefore acts on the full spatial graph by an infinitesimal site gauge transformation. Applying the even inverse derivative on reversed links makes all these terms cancel on every closed traced spatial word, also at turns and repeated traversals. Thus $\mathcal D_4 W$ is given at every field by the curvature terms of (1).

### Two responses under the same massless measure

Write $d_j=e^{ik_j}-1$, $c_j^2=(2+e^{ik_j}+e^{-ik_j})/4$, and $s_4=(e^{ik_4}-e^{-ik_4})/2$ for the Fourier multipliers. In each of the three norm-one Pauli color coordinates of [the local Wilson-loop law](running_local_wilson_law.md), the linear plaquette curl is $X=d_1A_2-d_2A_1$. The Gaussian edge components $A_j$ in the loop covariance have diagonal Fourier covariance $1/\sum_i|d_i|^2$. Only closed edge currents enter. The curl variation from (1) is $-4Y$, with
$$
 Y=s_4(d_1c_2^2 A_2-d_2c_1^2 A_1)
    -d_1d_2(c_2^2-c_1^2)(1+e^{-ik_4})A_4/2 .
$$
The four based leaves of $F_{4j}$ multiply $d_4A_j-d_jA_4$ by $(1+e^{-ik_4})(1+e^{-ik_j})/4$. Adding the endpoint transported from $y$ multiplies by $1+e^{ik_j}$. This proves the symbol; the $A_4$ term has zero covariance with $X$.

At fixed $d$, $\beta(W(x)-1)$ and $\beta\mathcal D_4W(0)$ converge jointly in law to $-|X(x)|^2/2$ and $4X(0)\cdot Y(0)$, where the dot sums over the three colors. For the second result, cyclically rebase each endpoint insertion in the traced plaquette. Since $\operatorname{Tr}F_{\rho\mu}=0$, it pairs the rescaled clover with the rescaled $P_{12}-1$ exactly. The transport stems of these based loops cancel in their linear edge currents. The trace metric is $\operatorname{Tr}[(-i\sigma_i)(-i\sigma_j)]/2=-\delta_{ij}$. Each product is bounded by a fixed sum of scaled squared plaquette chords by Cauchy–Schwarz, including the terms involving a rebased plaquette. Those squares are uniformly integrable in the local Wilson law. A common stem to the spectator does not change its trace. Thus the complete expectations with the bounded $h_d$ also converge. The notation $\langle\cdot\rangle_0$ always uses the original $Z_0$.

For spatial momentum $\mathbf k$, let $a=\sum_{j=1}^3|d_j|^2$ over the three axes and $E=2\operatorname{arsinh}(\sqrt a/2)$. Put $B=|d_1|^2+|d_2|^2$ and $B_c=|d_1|^2c_2^2+|d_2|^2c_1^2=B-|d_1|^2|d_2|^2/2$. Each integral below uses the three-dimensional Brillouin-zone measure $d^3\mathbf k/(2\pi)^3$. The covariance of one component of $X$ at time difference $d$ is
$$
 G(d)=\int\frac{B}{2\sinh E}e^{-dE},\qquad G(0)=\tfrac12 .
$$
The temporal Fourier coefficient of $(a+2-2\cos k_4)^{-1}$ is $e^{-|d|E}/(2\sinh E)$, by solving the decaying difference equation with unit source at zero for $a>0$. The single spatial zero has measure zero. For $d\ge1$ write
$$
 H(d)=\int \tfrac12 B e^{-dE},\qquad H_c(d)=\int\tfrac12 B_c e^{-dE},
 \qquad \overline G(d)=\int\frac{B\cosh E}{2\sinh E}e^{-dE}.
$$
Then $H(d)=[G(d-1)-G(d+1)]/2$, $\overline G(d)=[G(d-1)+G(d+1)]/2$. The covariance of $Y(0)$ with $X(d\hat4)$ is $H_c(d)$ by its $s_4$ factor. The same-time covariance of $Y$ with $X$ is zero.

Tilting the Gaussian law by $e^{-t|X(d\hat4)|^2/2}$ has normalization $(1+t/2)^{-3/2}$. In each color the covariance of any two linear readings decreases by the product of their covariances with the tested curl times $t/(1+t/2)$ under the normalized tilt, by completing the one-dimensional square. With $C_t=3t(1+t/2)^{-5/2}$ the full massless lattice responses satisfy
$$
 \begin{aligned}
 \lim_{N\to\infty}\beta\langle h_d\,\mathcal D_4 W(0)\rangle_0
      &=-4 C_t G(d)H_c(d),\\
 \lim_{N\to\infty}\beta\langle h_d\,\partial_4^c W(0)\rangle_0
      &= C_t H(d)\overline G(d)>0 .                                    \tag{2}
 \end{aligned}
$$
For the second line the difference before multiplication by $C_t/4$ is $G(d-1)^2-G(d+1)^2$.

### The long-wavelength coefficient and its first correction

Denote the ratio of the two fixed-$d$ limits in (2) by $R(d)$. The bounds $B_c\le B$ and $\cosh E\ge1$, strict on open sets, give $-4<R(d)<0$ for every $d\ge1$. At large separation,
$$
 \lim_{d\to\infty}d^4G(d)=1/\pi^2,\qquad
 \lim_{d\to\infty}d^5H(d)=4/\pi^2.                                    \tag{3}
$$
Use $\mathbf k=\mathbf q/d$, $u=|\mathbf q|$. Pointwise $dE\to u$ and $d^2B\to q_1^2+q_2^2$. On the momentum cube $E\ge c|\mathbf k|$ and $\sinh E\ge c|\mathbf k|$, giving a dominated radial integral by a fixed polynomial in $u$ times $e^{-cu}$. The angular mean of $(q_1^2+q_2^2)/u^2$ is $2/3$. The remaining radial integrals are $3!$ and $4!$ respectively, with factor $(4\pi)(2/3)/[2(2\pi)^3]$.

Since $\cosh E-1=a/2$ and $B-B_c=|d_1|^2|d_2|^2/2$, dominated convergence in the corresponding differences gives
$$
 \lim_{d\to\infty}d^2\frac{\overline G(d)-G(d)}{G(d)}
 =\frac{5!}{2\cdot3!}=10,\qquad
 \lim_{d\to\infty}d^2\frac{H(d)-H_c(d)}{H(d)}
 =\frac{(1/15)6!}{2(2/3)4!}=\frac32 .
$$
Here the angular mean of $q_1^2q_2^2/u^4$ is $1/15$ by rotational invariance. Consequently
$$
 \lim_{d\to\infty}R(d)=-4,\qquad
 \lim_{d\to\infty}d^2[R(d)+4]=46 .                                    \tag{4}
$$
The limits of $d^9$ times the two fixed-$d$ responses in (2) are $-16C_t/\pi^4$ and $4C_t/\pi^4$, respectively. These calculations use the undeformed transformation on an interacting gauge-invariant observable. A nonzero fixed physical separation requires $d$ proportional to $N$. That regime and the supercharge algebra on a reconstructed Hilbert space remain open.

Signed by OpenAI Codex.
