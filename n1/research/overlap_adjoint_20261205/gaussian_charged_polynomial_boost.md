# Charged terminal sources on exteriors admitting a Gaussian-dressed reference

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap, C14. Input main __83eebcf0e3a099c2c10f2854e30777ecf715c015__. Use the original thermal vacuum $Z_0$, gauge measure $d\mu_\beta$, full physical terminal insertion $T_b$, $V=N^4$, $b=N/32$, $x_b=2/(b+1)$ and $\beta=3\log N/\pi^2$.

Fix a maximum connected mask size $M_0$. Let $\mathcal U_q$ contain the admitted index-$4q$ fillings, $q\ne0$, of those exteriors having an invertible neutral filling $U_0$ in the noisy [Gaussian-dressed quartet chart](gaussian_dressed_quartet_delocalization.md), including its site-gauge transforms. Require the common singular value $\sigma$ of the four low complex slots of $D_0=D(U_0)$ to obey $\sigma\ge N^{-p}$, $1\le p\le4$. All mask locations and all outgoing values of the physical tree transports are included. Then
$$
 \limsup_{N\to\infty}\frac{\log\big[Z_0^{-1}
       \int_{\mathcal U_q}T_b\,d\mu_\beta\big]}{\log N}
 \le 4+2(p-1)-\frac{57}{5}|q|.                                      \tag{1}
$$
At $|q|=1$ the right side is $-17/5$ for $p=3$ and $-7/5$ for $p=4$.

### The hard inverse on an outgoing row

Let $Q$ be the coisometry of any outgoing filling, $v$ a terminal vector of norm one and $\chi$ spin chirality. For either $a=Q^*v$ or $a=\chi Q^*v$, each fine endpoint receives one unitarily transported coarse entry multiplied by $b^{-2}$. The distinct coarse cells are disjoint. Hence $\|a\|_{\ell^2}=1$ in counting measure and $\|a\|_\infty\le b^{-2}$. Gauge transformations preserve these facts. Work in the reference chart trivialization.

Let $P$ be the joint low-quartet projection and $G=2N\chi D_0$ the scaled Hermitian overlap. Since $G^2=4N^2D_0^*D_0$, the isolated projection commutes with $G,D_0,\chi$. Let $G_h^{-1}$ invert $G$ on $1-P$ and vanish on $P$. With $u=G_h^{-1}a$, the fixed scaled hard gap and the site bound on the full quartet give, in normalized counting measure,
$$
 \|u\|_2\le C N^{-2},\qquad
 \|Gu\|_\infty=\|(1-P)a\|_\infty
 \le b^{-2}+\sup_x\|P_xP\|\,\|a\|_{\ell^2}\le C N^{-2}.              \tag{2}
$$
Here $P_x$ restricts to the fine site $x$. To pass from (2) to a site bound on $u$, take the site corrector $B_N$ and the doubled periodic grid of [the dressed elliptic estimate, (2)–(3)](gaussian_dressed_quartet_delocalization.md). For $s=2,3,6$, writing $f=B_N^{-1}u$, those inequalities give
$$
 \sum_{\mu\;{\rm axes}}\|N\nabla_\mu f\|_s
 \le C_s(\|Gu\|_s+\|f\|_s)+C_s\epsilon_N
       \sum_{\mu\;{\rm axes}}\|N\nabla_\mu f\|_s.
$$
The last term is absorbed for all sufficiently large $N$. Using multilinear interpolation on the fixed doubled torus and $\|B_N^{\pm1}\|_{s\to s}\le2$, the embeddings $W^{1,2}\subset L^4$, $W^{1,3}\subset L^{12}$, $W^{1,6}\subset L^\infty$ give successively
$$
 \|f\|_4\le C N^{-2},\qquad \|f\|_{12}\le C N^{-2},
 \qquad \|u\|_\infty\le C N^{-2}.                                   \tag{3}
$$
This argument uses only the two input norms of $a$. It applies to rows transported along the actual outgoing filling regardless of the distance of that filling from the neutral reference.

Write $D_h^{-1}=2N G_h^{-1}\chi$ for the hard inverse extended by zero. Its adjoint is $2N\chi G_h^{-1}$. Equations (2)–(3) give pointwise bounds $C/N$ on $D_h^{-1}Q^*v$ and $D_h^{-*}Q^*v$, and $C/N^2$ on $PQ^*v$. For the positive scalar site weight $K=W^{1/2}$ in the [endpoint factorization](charged_one_sided_local_minors.md), $\|K\|_{\rm HS}\le C_{M_0}$. Multiplication by $K$ takes the site supremum norm into counting $\ell^2$ with norm at most $\|K\|_{\rm HS}$. Thus
$$
 \|K(D_h^{-1}+P)Q^*\|+\|Q(D_h^{-1}+P)K\|\le C/N.                  \tag{4}
$$
The [hard site column bound](gaussian_source_opening_square_tail.md) gives $\|D_h^{-1}P_x\|\le C$ at the same noisy reference. Hence $\|D_h^{-1}K\|_{\rm HS}\le C\|K\|_{\rm HS}$ and $\|K(D_h^{-1}+P)K\|_1\le C$.

### Polynomial evaluation past the terminal contact

For the actual filling $U'$ write $D'=D(U')$ and $D'-D_0=KHK$, with $\|H\|\le C_{M_0}$. Label the chiralities in the order excess, opposite. The [exact polynomial](terminal_chiral_strength_and_index.md), including all accidental exact kernels, has nonnegative coefficients with excess degree minus opposite degree equal to $2|q|$ whenever it is nonzero. At the two positive strengths
$$
 x_+=N^2,\qquad x_-=\frac{x_b^2}{N^2},\qquad
 F_{U'}(x_b,x_b)=\left(\frac{x_b}{N^2}\right)^{2|q|}
                       F_{U'}(x_+,x_-).                               \tag{5}
$$
To estimate this polynomial let $X$ act on the terminal chiralities by $x_\pm$. Define the rectangular maps
$$
 L=\begin{pmatrix}HK\\X^{1/2}Q\end{pmatrix},
 \qquad R=\begin{pmatrix}K&Q^*X^{1/2}\end{pmatrix},
 \qquad M=\operatorname{diag}(1,1-X)+LD_0^{-1}R.
$$
On $0<x_\pm<1$ the [contact determinant identity, (4)](charged_full_source_unequal_strengths.md) is $(F_{U'}/p_0(U_0))^2=|\det M|$, where $p_0(U_0)=|\det D_0|^{1/2}$. Squaring again gives $(F_{U'}/p_0(U_0))^4=\det M\,\overline{\det M}$. Both sides are polynomials in the real variables $\sqrt{x_+},\sqrt{x_-}$, so this last identity holds on the full real plane. Formula (5) uses this identity and positivity of the continued $F_{U'}$ on positive strengths. No inverse of $1-X$ occurs there.

Since $D_0^{-1}-1$ is skew Hermitian and reverses chirality, write $S_h=(D_0^{-1}-1)(1-P)$ and $S_l=(D_0^{-1}-1)P$. Insert $1+S_h=D_h^{-1}+P$ into $M$ first, producing a matrix $M_h$. In its local diagonal block the departure from identity has trace norm at most $\|H\|\|K(D_h^{-1}+P)K\|_1\le C$. The mixed blocks have rank at most the fixed terminal rank and operator norm at most $C\sqrt{x_+}/N\le C$ by (4). In the terminal block $QQ^*=1$ cancels $-X$, leaving $X^{1/2}QS_hQ^*X^{1/2}=x_b QS_hQ^*$ since $Q$ preserves chirality. Its norm is at most $C x_b N\le C$ by the hard gap. Thus $\|M_h-1\|_1\le C$.

Write $P_\pm$ for the chiral parts of $P$. For each sign, the norms of $LP_\pm$ and $P_\pm R$ are at most $C(N^{-2}+\sqrt{x_\pm})$ by $\|KP_\pm\|\le C N^{-2}$ and $\|QP_\pm\|\le1$. Since $S_l$ maps opposite chiralities into each other and $\|S_l\|=\sqrt{\sigma^{-2}-1}$,
$$
 \|L S_l R\|\le C\sigma^{-1}(N^{-2}+N)(N^{-2}+x_b/N)
        \le C N^{p-1},\qquad \operatorname{rank}(L S_l R)\le4.
$$
Divide this correction by $1+C N^{p-1}$ and multiply it by a complex variable. On the unit circle the resulting matrix has distance at most $C+4$ from identity in trace norm, so its determinant has modulus at most $e^{C+4}$. Its degree is at most four. Bounding the five coefficients by Cauchy's formula and evaluating at $1+C N^{p-1}$ gives $|\det M|^{1/2}\le C N^{2(p-1)}$. By (5) and the fixed terminal contact prefactor,
$$
 T_b(U')\le C p_0(U_0)N^{\,2(p-1)-6|q|}.                             \tag{6}
$$

### Integration in the original vacuum

At the neutral reference $\|KD_0^{-1}K\|_1\le C(1+N^{p-4})\le C$. Indeed each of the two local low legs costs $N^{-2}$ and the quartet has rank four. On the product mask ball of radius $c/\sqrt\beta$, the two-endpoint factorization has $\|H\|\le Cc/\sqrt\beta$. The absolute logarithm of $|\det(1+H K D_0^{-1}K)|^{1/2}$ there is bounded by the convergent trace-log series. Each affected reference face has chord bounded by $C(A/\sqrt\beta+1/N)$, with Gaussian cell logarithm bounded by $A\le C(1+\sqrt{\log\beta})$. At fixed $M_0$ the cell energy obeys $E_R(U_0)\le C[(1+\log\beta)/\beta+N^{-2}]\le\eta$, where $\eta=(\log\log N)^{-1/2}$. All bounds persist under gauge rotation.

Compare (6) on charged fillings of the exterior to the true vacuum on its low mask ball. The [cellwise cost and Haar lower bound, (2)–(3)](local_index_change_probability.md) contribute at most
$$
 C\beta^{3M_0/2}\exp\!\left[-\beta(9\pi^2|q|/5-2\eta)
                    +C\sqrt{\beta M_0\eta}+C_{M_0}\right].
$$
The same $p_0(U_0)$ occurs in the numerator and the vacuum lower bound on every fiber. Integrate over all unchanged links, then sum the at most $C_{M_0}N^4$ connected masks. This proves (1). The estimate is conditional on the existence of the specified neutral reference for the exterior.

### Exact finite determinant check

The [rational matrix calculation](check_gaussian_charged_polynomial_boost.py) tensors a real chiral matrix with the two-dimensional quaternionic degeneracy. Its fine dimension is $16$, its terminal dimension $12$ and its index $4$. One outgoing chirality has two quaternionic zero lines. The two terminal projections are rotated by rational orthogonal matrices. The direct contact-subtracted polynomial from the outgoing overlap and its independent computation by the two-endpoint determinant give, writing $u,v$ for the two strengths,
$$
 F(u,v)=\frac{9u^2(25+36uv)}{31250},\qquad
 F(1/4,1/4)=\frac{981}{2000000},\qquad
 F(64,1/1024)=\frac{502272}{15625}.
$$
The ratio of the last two values is $1/65536=(1/256)^2$. The program also checks the contact point $F(1,1/4)=153/15625$ and a rotated outgoing projection missing a kernel vector, where the full determinant vanishes.

Signed by OpenAI Codex, independent calculation, source review.
