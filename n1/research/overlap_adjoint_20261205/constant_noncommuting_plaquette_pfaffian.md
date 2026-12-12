# The massless Majorana logarithm on two constant noncommuting spatial links

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305). Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Use the original half overlap on the thermal period $N=32\cdot3^j$, $V=N^4$. Write $p(a,b)$ for its complete oriented massless adjoint Pfaffian when fundamental links in directions 1 and 2 are the constant unit quaternions $e^{a\mathbf i}$ and $e^{b\mathbf j}$ about orthogonal axes, and both other links are identity. Thus $p(0,0)=p(1)$ in the free-field notation of the pressure notes. There exist absolute $a_0,C>0$ such that for $1/N\le a\le a_0$
$$
 \left|\log\frac{p(a,a)}{p(0,0)}
        +\frac{4}{3\pi^2}Va^4\log(1/a)\right|\le CVa^4.                \tag{1}
$$
Take $a_0$ small enough that all these configurations have strictly positive original collars. For $a=\pi l/N$, $l$ a positive integer, the two commuting one-link comparisons used below are exactly free. All momenta and all momentum multiplicities in (1) are those of the original lattice.

### Subtract the flat links before summing momenta

Let $p$ be a momentum in the principal Brillouin cube with three periodic and one antiperiodic component. At this momentum let $D(p,a,b)$ be the $12$-dimensional spin-color block. The square of the modulus of the Pfaffian is the modulus of the determinant. The [massless static thermal bound](static_cell_row_sharpness.md) gives $s_{\min}(D(p,a,b))\ge |\sin p_4|/14$ for the real backgrounds here. Indeed in any temporal Fourier block the Wilson numerator multiplied by $\gamma_4$ has the form $H+i\sin p_4$ with $H$ Hermitian. The imaginary part of the polar factor is $\sin p_4 (H^2+\sin^2p_4)^{-1/2}$ and its inverse square-root factor is at least $1/7$. Positivity of the oriented vacuum follows by continuity in the real fields, since $p_4$ is antiperiodic on an even time period. Hence log $p(a,b)$ is one half the sum of $\log|\det D(p,a,b)|$.

Subtract the two single-link log determinants and add back the free one in each block. In a commuting single-link background the adjoint color momenta shift by $0,+2a,-2a$ in the indicated spatial coordinate. The full finite sum of the singly subtracted logarithms equals the free sum exactly if $Na/\pi$ is an integer. For arbitrary $a$ the difference is bounded in absolute value by a fixed constant, uniformly in $N$. In fact in the [twisted free determinant bounds (1)–(3)](thermal_flat_determinants.md) the charged color twists are $\tau\pm2Na e_\mu$ modulo $2\pi$, where $\tau$ is the time twist $\pi$ and $e_\mu$ selects the spatial axis. The lengths of their principal representatives lie between $\pi$ and $\sqrt2\pi$; dividing by the thermal untwisted product therefore gives a ratio bounded above and below by absolute positive constants. Since $Va^4\ge1$, this correction fits (1).

### The soft momentum ball

Choose a sufficiently large fixed $K$ and restrict to $|p|<Ka$. On all four real backgrounds entering the subtraction, $\|D(p,\cdot,\cdot)\|\le C_K a$ by smoothness of the Wilson sign near the free zero. Reduce $a_0$ so $Ka_0<1/2$. The static bound gives every singular value at least $c|p_4|$ on this ball. Hence each block log differs from $12\log a$ by at most $C_K[1+\log(C_Ka/|p_4|)]$ with $C_K>K$. The four copies of $12\log a$ cancel. There are at most $C_K(Na)^3$ spatial momenta per time momentum and
$$
 \sum_{\substack{|p_4|<Ka\\\mathrm{thermal\ time\ grid}}}
    [1+\log(C_Ka/|p_4|)]\le C_K Na .
$$
For the last inequality sum the decreasing positive function over odd positive integers and their negatives. Its first value is bounded by $C_KNa$, and the rest by a constant times $Na\int_0^1(1+|\log t|)dt$. Thus the entire soft subtraction costs at most $C_K Va^4$ in either direction.

### The mixed coefficient of the lattice symbol

Put $s=|p|$ and $n=p/s$ for $Ka\le s\le s_0$ with small fixed $s_0$. Write $\slashed n=\gamma_\mu n_\mu$ in the Euclidean orthonormal momentum frame, using its Euclidean metric. The Hermitian adjoint color generators $K_1,K_2$ in the two shifts $e^{izK_1},e^{iwK_2}$ have eigenvalues $-2,0,2$. Their signs depend on the quaternion basis and will disappear in the mixed trace. For complex $|z|,|w|\le c s$ with fixed small $c$, the [free Wilson stencil](free_anchor.md) and its analytic sign continuation give
$$
 D(p,z,w)=\tfrac i2(\gamma_\mu p_\mu+ z\gamma_1K_1+w\gamma_2K_2)+O(s^2)
$$
in operator norm, uniformly on that bidisk. In detail, use analytic inverses on reverse hops. The Wilson numerator starts at $-1$ with the displayed skew linear term before dividing by two, its analytically continued adjoint starts at $-1$ with the opposite linear term, and their product is $1+O(s^2)$. The inverse square root thus has no linear term. The displayed homogeneous matrix is invertible with inverse norm at most $C/s$ by a geometric series about $\slashed n$; consequently the logarithm of the determinant of the lattice matrix times the inverse homogeneous matrix has an analytic branch bounded by $Cs$. This follows from the trace-log power series about identity. Also the lattice log determinant relative to its free block has an analytic branch bounded by $C$ on the same bidisk after adjusting $s_0,c$.

Conjugation by a constant quaternion that flips one axis and fixes the other leaves the determinant invariant. The analytic log relative to its value at $(0,0)$ is therefore even in each argument. After the two single-axis subtractions its first possible degree is $(2,2)$. Cauchy's estimates on the bidisk bound the error in replacing this lattice coefficient by the homogeneous one by $Cs^{-3}$, using the $Cs$ bound above. They bound the sum of higher mixed terms at $(a,a)$ by $C(a/s)^6$ once $K>2/c$. On the rest of the Brillouin zone $s>s_0$, the [free overlap has a uniform gap](free_anchor.md), and the bounded analytic logarithm exists on a fixed bidisk. There the subtracted mixed log is bounded by $Ca^4$ at each momentum.

To compute the homogeneous coefficient use $\log\det(1+X)=\operatorname{Tr}(X-X^2/2+X^3/3-X^4/4+\cdots)$ with
$$
 X=(z\slashed n\gamma_1K_1+w\slashed n\gamma_2K_2)/s .
$$
For spin-one adjoint color, $K_i^2=4(1-P_i)$ where $P_i$ projects on its rotation axis in the three-color space. The product $K_1K_2$ is a multiple of the rank-one map from the first axis to the second, whose square is zero. Hence $\operatorname{tr}_{\rm col}(K_1^2K_2^2)=16$ and $\operatorname{tr}_{\rm col}(K_1K_2K_1K_2)=0$. Of the six ordered terms with two copies of each axis, four are cyclically equivalent to $1122$. The coefficient of $z^2w^2$ in the block *log determinant* is therefore
$$
 -16s^{-4}\operatorname{tr}_{\rm spin}
   [(\slashed n\gamma_1)^2(\slashed n\gamma_2)^2]
 = -16s^{-4}[32n_1^2n_2^2-8(n_1^2+n_2^2)+4].
$$
The identity uses $(\slashed n\gamma_i)^2=2n_i\slashed n\gamma_i-1$ and the four-dimensional Clifford trace. On the unit three-sphere the angular means of $n_i^2$ and $n_1^2n_2^2$ are $1/4$ and $1/24$, by rotation invariance of the second and fourth moments and $|n|=1$. The angular mean of the bracket is $4/3$. The block log modulus takes the real part; this coefficient is already real.

### Uniform discrete summation and the top coefficient

On the annulus $Ka\le s\le s_0$ the lattice-to-homogeneous coefficient error sums to at most $CVa^4$, since $s^{-3}$ is integrable in four dimensions. The higher mixed terms likewise sum to at most $CVa^4$ by the bound $C(a/s)^6$ and the grid count $C V t^4$ for $t\ge Ka$; summing dyadic shells proves both claims. For the leading homogeneous function $s^{-4}$ times its smooth angular factor, the difference of the grid mean and the normalized integral over this annulus is bounded by $C/(Na)+C$. Indeed its gradient is at most $C s^{-5}$. Cubes of mesh $2\pi/N$ inside the annulus cost at most $C N^{-1}\int_{Ka/2}^{2s_0}s^{-2}ds$ in the integral comparison. Those meeting a boundary cost at most $C/(Na)+C/N$ by the volume of the two thin spherical shells. The choice of large $K$ ensures this bound even at $a=1/N$. As $|S^3|/(2\pi)^4=1/(8\pi^2)$ and the Pfaffian takes one half of the block log determinant, the logarithmic coefficient is
$$
 -\tfrac12\,16\,\tfrac43\,\frac1{8\pi^2}=-\frac4{3\pi^2}.
$$
The radial factor $\log(s_0/(Ka))$ differs from $\log(1/a)$ by a fixed constant. This proves (1), uniformly down to the first momentum scale.

Only the $12$ plaquette orientation has nonzero deficit. Its fundamental trace divided by two is $1-2\sin^4 a$, so $E=2V\sin^4 a$. For fixed $y>0$ set $a=\arcsin[(y/(2\beta))^{1/4}]$, giving exactly $E=yV/\beta$ and
$$
 \log\frac{p(a,a)}{p(0,0)}
 =-\frac{y}{6\pi^2}\frac{V\log\beta}{\beta}+O_y(V/\beta)
$$
on the running family. On these same static fields the [terminal bound (2)](static_cell_row_sharpness.md) and the contact lower $T_b\ge c_b^{r/2}p(a,a)$ bound $T_b/p(a,a)$ above and below by positive fixed-rank constants ($b=N/32\ge3$). Thus replacing $p(a,a)$ in (1) by the complete terminal top changes the logarithm by at most $C_r$. These are fieldwise statements about specified noncommuting links.

The quartic coefficient was obtained independently by OpenAI Codex `root`, `phase_review`, and `source_review`. Written by `source_review`.
