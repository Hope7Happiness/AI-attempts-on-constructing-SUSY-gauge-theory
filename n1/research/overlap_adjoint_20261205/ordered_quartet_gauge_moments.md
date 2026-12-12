# Unequal quartet thresholds and mixed inverse moments under the gauge integral

Issue #305, C14. Li Botao, operator. OpenAI Codex, derivation. Keep the eligible field set $E$, $q$ paired low quaternionic lines, $h=|\nu|/2$ excess lines, ordered scaled Dirac values $z_1\le\cdots\le z_q$, complete original terminal source $T_b$, lowest saturated sector source $B$, and $I=\int B\,d\mu_\beta$ of the [multiple-quartet theorem](multiple_quartet_gauge_integrability.md), input blob __e57111b042ed150bb73e6591e48c860212b3f15e__. For $k\le q$ and $0<s_1\le\cdots\le s_k\le s_0+1$, integration over the original gauge weight gives
$$
 \int_{E\cap\{z_i<s_i,\ 1\le i\le k\}} T_b\,d\mu_\beta
 \le C I\prod_{\substack{1\le i\le k\\\mathrm{ordered\ quartets}}}
                         s_i^{\,4(h+2i-1)},
 \qquad
 \int_{E\cap\{z_i<s_i,\ 1\le i\le k\}} B\,d\mu_\beta
 \le C I\prod_{\substack{1\le i\le k\\\mathrm{ordered\ quartets}}}
                         s_i^{\,4(h+2i-1)+2}.                           \tag{1}
$$
The constants have the cutoff-uniform dependence of the input theorem. The scales can have arbitrarily different sizes.

### Jacobian of the rectangular quaternionic singular values

Let $Y$ be the low $(q+h)$-by-$q$ quaternionic matrix and let $0<u_1<\cdots<u_q$ be its quaternionic singular values at a regular matrix. Its singular-value decomposition has central block $\Sigma=(\operatorname{diag}(u_i),0)^T$, meaning the diagonal $q$-by-$q$ block stacked above $h$ zero rows. The left and right quaternionic unitary groups are $\mathrm{Sp}(q+h)$ and $\mathrm{Sp}(q)$. At the displayed central block the common stabilizer consists of matching diagonal unit quaternions on the paired lines and an arbitrary unitary rotation on the $h$ excess rows. Thus the angular space is the same compact homogeneous space for all ordered positive distinct $u_i$.

For skew-Hermitian quaternionic tangent matrices $A,C$ on the left and right groups the differential in a central frame is $d\Sigma+A\Sigma-\Sigma C$. Remove the stabilizer coordinates by setting the excess-excess block of $A$ and each imaginary diagonal coordinate $C_{ii}$ to zero. The real diagonal variations are $du_i$; the remaining imaginary diagonal entries give $u_i A_{ii}$, of real dimension three. Below the paired square, each quaternionic entry in column $i$ is $u_i A_{\alpha i}$, with $\alpha$ one of the $h$ excess rows. For each $i<j$, the two output entries, conjugating the second for this real-coordinate calculation, are
$$
 \begin{pmatrix}u_j&-u_i\\-u_i&u_j\end{pmatrix}
 \begin{pmatrix}A_{ij}\\ C_{ij}\end{pmatrix}.
$$
The scalar $2$-by-$2$ matrix acts once on each of four real quaternion components. Its absolute determinant contribution is $(u_j^2-u_i^2)^4$. Left and right unitary multiplication preserves real Frobenius volume. Hence its expression in these coordinates, up to a positive constant depending only on $q,h$, is normalized invariant angular measure times
$$
 \prod_{\substack{1\le i\le q\\\mathrm{singular\ slots}}}
    u_i^{4h+3}\,du_i
 \ \prod_{\substack{1\le i<j\le q\\\mathrm{distinct\ slot\ pairs}}}
    (u_j^2-u_i^2)^4 .                                                  \tag{2}
$$
To justify discarding exceptional matrices, use the degree-$q$ polynomial with roots $u_i^2$. Its coefficients are polynomials in real matrix entries by Newton identities applied to half the complex trace of powers of $Y^*Y$. Its constant coefficient and its discriminant are nonzero on a diagonal example with positive distinct entries (use discriminant one when $q=1$). Each exceptional set has Lebesgue measure zero.

For $i<j$, $(u_j^2-u_i^2)^4\le u_j^8$. Formula (2) is therefore bounded by a fixed multiple of the product of $u_i^{4h+3+8(i-1)}\,du_i$ on each bounded matrix region. The Cayley relation $z_i=u_i(1+u_i^2/(4N^2))^{-1/2}$ compares the two coordinates by fixed factors on the relaxed spectral window. Integrating the first $k$ variables up to the respective $Cs_i$, and the rest up to the common bound, gives precisely the first product in (1).

On a selected marked chart the parameter-to-$Y$ map is uniformly bi-Lipschitz in the full output dimension. Thus this Lebesgue estimate bounds the parameter fraction in the second Haar averaging of the input theorem. Its bound for $T_b$ in terms of $p_{\rm hard}N^{-(2q+h)}$ persists. The sector coefficient $B$ carries the additional product of $z_i^2$, contributing at most $\prod_{i\le k}s_i^2$ up to the fixed bounds on the other slots. The first Haar averaging, the opening of all paired slots, the bound on incoming marks and the full reference $I$ are those of the same proof. These observations give both statements of (1). Taking a common threshold recovers the exponents $4k(h+k)$ and $4k(h+k)+2k$.

### Mixed inverse powers

Let $a_i\ge0$ be fixed. For all sufficiently fine cutoffs,
$$
 \begin{split}
 \int_E T_b\prod_{\substack{1\le i\le q\\\mathrm{ordered\ quartets}}}
        z_i^{-a_i}\,d\mu_\beta&\le C_a I
    &&\text{if }\quad
      \sum_{\substack{1\le i\le j\\\mathrm{first\ }j\mathrm{\ quartets}}}
        a_i<4j(h+j)\quad(1\le j\le q),\\
 \int_E B\prod_{\substack{1\le i\le q\\\mathrm{ordered\ quartets}}}
        z_i^{-a_i}\,d\mu_\beta&\le C_a I
    &&\text{if }\quad
      \sum_{\substack{1\le i\le j\\\mathrm{first\ }j\mathrm{\ quartets}}}
        a_i<4j(h+j)+2j\quad(1\le j\le q).
 \end{split}                                                           \tag{3}
$$
The zero set of the first paired value has zero weight by (1) and decreasing thresholds; any value there may be assigned to the integrand. Divide each $z_i$ by $s_0+1$. Their ordered dyadic shell indices satisfy $l_1\ge\cdots\ge l_q\ge0$ when the $i$th coordinate lies between $2^{-l_i-1}$ and $2^{-l_i}$. Relative endpoint equalities follow by enlarging the thresholds infinitesimally in (1), or by the chart Jacobian. With $w_i=4(h+2i-1)$ for $T_b$ or $w_i=4(h+2i-1)+2$ for $B$, the shell cost after insertion is at most $C_a I\,2^{-\sum_i(w_i-a_i)l_i}$. Write $l_{q+1}=0$. The coefficient of $l_j-l_{j+1}$ in this exponent's cost is the sum of $w_i-a_i$ over the first $j$ quartets. The $q$ differences can independently take any nonnegative integer values. Their geometric series converge precisely under the respective strict inequalities in (3).

For example, two paired neutral quartets permit $(a_1,a_2)=(3,12)$ in the $T_b$ integral: the two prefix sums are $3<4$ and $15<16$. A replacement of both factors by powers of $z_1$ loses this range.

At a fixed cutoff the limits of (3) are attained **if** there is an interior full-derivative field with all $q$ paired slots zero, strictly positive gauge density, and strict margins for all the conditions defining $E$. For the $T_b$ lower test also assume $Q_b$ detects the entire fine kernel there. For the $B$ lower test its prescribed detection of the protected subspace suffices, as guaranteed by the larger-side margin; in the neutral sector the empty-kernel Gram factor is one at full paired rank. The submersion theorem gives coordinates $(Y,v)$ in a full product about that point, where $v$ denotes the remaining gauge coordinates. Restrict to a smaller product with positive, bounded-below gauge Jacobian. There $T_b$ is bounded below under its extra assumption; on the full-rank subset $B$ is bounded below by a positive fixed-cutoff multiple of the product of the $u_i^2$, by the physical residue. If a prefix of length $j$ fails, fix the last $q-j$ slots in disjoint ordered intervals of strictly positive small values, and put the first $j$ in disjoint intervals of lengths proportional to $2^{-l}$ and mutual gaps at least a fixed multiple of $2^{-l}$, all tending to zero. One may use every second or a sparser sequence of $l$ to keep the shells disjoint. All slots then remain in the chart. Formula (2) gives a lower shell contribution at least a positive constant times $2^{-l\sum_{i\le j}(w_i-a_i)}$. The shell sum diverges whenever that prefix sum is nonpositive, with a fixed lower contribution per logarithmic scale at equality. This sharpness statement assumes such a physical field exists; (1)–(3) do not require one. The charged $I$ and the unrestricted vacuum $Z_0$ remain distinct normalization problems.

Signed by OpenAI Codex, independent calculation __source_review__.
