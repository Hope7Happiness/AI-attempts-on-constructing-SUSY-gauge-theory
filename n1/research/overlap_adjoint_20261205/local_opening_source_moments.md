# The full physical source on fields opened by a local change of links

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), task overlap-adjoint-20261205, C14. Input main __fd88b0ee9bd0fd9a021c793f6ba4911b25dcc907__. Li Botao, operator. OpenAI Codex, derivation. Use the original thermal half-overlap $D$, physical row map $Q_b$ of complex rank $r=12\cdot32^4$, $N=32b$, $b=3^j$, $\beta=3\log N/\pi^2$. Write $t=2/(b-1)$ for the actual terminal insertion strength, $x_b=t/(1+t)$, $c_b=(1-b^{-1})/2$ and $T_b=c_b^{r/2}|\det(D+tQ_b^*Q_b)|^{1/2}$. All link integrations use the original plaquette weight $d\mu_\beta$.

Fix a sector of overlap index $\nu$. Put $h=|\nu|/2$, the number of protected quaternionic lines in the excess chirality. Take an orthonormal coordinate frame of the original terminal rows respecting chirality and the antiunitary pairing. For each subset $S$ of $h$ quaternionic rows of the excess chirality write $Q_S$ for its row map and
$$
 M_S=D+tQ_S^*Q_S,\qquad p_S=|\det M_S|^{1/2}.
$$
For $\nu=0$ use only the empty subset, so $M_S=D$, $p_S=p_0$. Assume there are at least $h$ available rows; otherwise the entire source vanishes on the sector. The lowest possible source degree at physical strength, and its sector integral, are
$$
 B=(1-x_b)^h\sum_{|S|=h\;\mathrm{chiral\ row\ subsets}}p_S,\qquad
 I=\int_{\nu}B\,d\mu_\beta .
$$
Indeed the [chiral selection rule](terminal_chiral_strength_and_index.md) on a probe confined to the excess sign allows only this degree. On a detected minimal kernel the contribution of $S$ is its projected quaternionic Gram determinant times $x_b^h$ and the reduced Pfaffian. On any field with additional zeros every such probe vanishes. Summing the Gram minors gives exactly the kernel volume for the full terminal map. In the neutral sector $B=p_0$ and $I=Z_0$. [Finite-rank saturation](profile_ordered_terminal_source.md)

Fix $g,L>0$ and a fixed finite pattern of positive links, with all its translations allowed. A field is in $\mathcal U$ if some translate has its touching plaquettes in a fixed compact subset of the positive collar, and changing only its links by fundamental chords at most $L/N$ reaches a field with $\sigma_{\min}(M_S)\ge2g/N$ for some $S$. The terminal rows in this test are evaluated on the reached links. The pattern is allowed anywhere in the volume. At large $N$ these local paths preserve admission and the sector. A finite family of such patterns also works. The constants below depend on these fixed choices and the physical rank. They are independent of $N$ and the location of the change.

There are $\epsilon,\alpha>0$ and $C<\infty$ for which the following bounds hold at all sufficiently large $N$:
$$
 \int_{\mathcal U\cap\{B>0\}} B\left(\frac{T_b}{B}\right)^{1+\epsilon}
 d\mu_\beta\le C I,\qquad
 \int_{\mathcal U\cap\{B=0\}}T_b\,d\mu_\beta=0 .                       \tag{1}
$$
In particular $\int_{\mathcal U}T_b\,d\mu_\beta\le C'I$. For $0<s\le1$ there is also a bound directly on the small-pole contribution exceeding a fixed multiple of the reference:
$$
 \int_{\mathcal U\cap\{N\sigma_{2h+1}(D)\le s\}}
                  (T_b-C B)_+\,d\mu_\beta\le C' s^\alpha I .            \tag{2}
$$
Here $\sigma_i$ are the ordered complex singular values starting at the smallest, and the positive part is $(v)_+=\max(v,0)$. All soft poles at the original field are allowed, with any mutual spacing. The earlier [local transversality test](multiple_quartet_gauge_integrability.md) used a separated cluster and lower bounds on its gauge derivatives to obtain sharper powers there. In (1) the hypothesis is a gap at one nearby field. The proof pays for the unknown location using only the fixed terminal row rank.

### A local Pfaffian as an analytic function around the opened field

At a reference field $U$ with $\sigma_{\min}(M_S(U))\ge g/N$, resample the links of translate $m$ by independent right Haar increments of chord at most $(L+1)/N$. For output $U'$ put $f=p_S(U')/p_S(U)$. Whenever the incident plaquettes lie in a slightly enlarged compact positive collar, the real moves used here keep the Wilson gap and sector. All unaltered plaquettes stay fixed.

In exponential coordinates of the increments use radial parameter $z$, normalized so real $0\le z\le1$ runs to the boundary of the product of the Lie-algebra balls in the chosen direction. On $|z|\le4$ the analytically continued Wilson kernel differs from its value at $U$ in trace norm by at most $C/N$. Only a fixed number of hopping entries change. The two-resolvent formula on a common Wilson-sign contour gives the same trace-norm bound for $D(z)-D(0)$. Complex backward links use the continued inverse. In $Q_S^*Q_S$ continue the reverse row transports by their inverses too. Each path in an original composed row is a tree path of length at most $C b$ and uses each changed link at most once. Each path differs from the original by at most $C/N$, also on the complex disk. The two rectangular row maps differ in Hilbert–Schmidt norm by at most $C_r/N$ by normalized cell weights. Their product difference has rank at most $4h$ and trace norm at most $C_r/N$ there.

Take the oriented Pfaffian ratio on this disk; it has value one at zero and its modulus on the real interval is $f$. Charge skewness continues analytically. Its squared modulus is bounded by $\exp(\|M_S(U)^{-1}[M_S(z)-M_S(U)]\|_1)\le e^{C_g}$ by the determinant inequality. Thus for the normalized resampling law there exist constants $\epsilon>0$, $C$ such that
$$
 \mathbb E_{\rm increments} f^{-\epsilon}\le C .                       \tag{3}
$$
To see the uniformity, denote the holomorphic ratio by $F$ and take $\log\sup_{|z|\le4}|F|\le M$ with $M$ fixed. Jensen's formula from $F(0)=1$ gives at most $M/\log 2$ zeros in the disk of radius two. Remove their Blaschke factors for that disk, taking only interior zeros. The remaining function has modulus at most $e^M$ there and modulus at least one at zero. Harnack's inequality for its nonnegative harmonic log deficit gives modulus at least $e^{-2M}$ on $|z|\le1$. Each removed factor there has modulus at least $|z-a|/3$ for its zero $a$. Hence the length of the real sublevel set $|F|\le v$ on $[0,1]$ is at most $C_M v^{1/\max(1,\lceil M/\log 2\rceil)}$ for $0<v\le1$. Boundary zeros at radius two do not affect the interior Harnack estimate. The normalized radial Lebesgue density is bounded by the fixed real dimension of the link pattern. Haar and Lebesgue in these coordinates have uniformly comparable densities. Integrating the sublevel estimate gives (3) for any sufficiently small positive $\epsilon$. This calculation integrates over all independent link variables in the pattern.

### Summability of the physical response over all possible locations

Write $W_m$ for the diagonal site weight given by a sum of $e^{-c d_N(x,e)}$ over the changed links, where $d_N$ is torus graph distance to either endpoint. Choose $c>0$ sufficiently small for the gapped Wilson resolvent. For every real output of this resampling there is a fine matrix $H_m$ with
$$
 D(U')-D(U)=N^{-1}W_m^{1/2}H_m W_m^{1/2},\qquad
 \|H_m\|\le C,\quad \operatorname{Tr}W_m\le C,\quad \sum_m W_m\le C1 .    \tag{4}
$$
In the Wilson contour the changed stencil is supported at the two endpoints of each modified link and has norm at most $C/N$. The resolvent entries decay exponentially into both endpoint distances in [the original two-resolvent estimate](local_quartet_contact_mass.md). After dividing the resulting kernel by the two square-root weights there is still an exponentially summable bound on rows and columns. Counting translates of the fixed pattern gives the last two bounds in (4).

Freeze the *output* rows temporarily. Let $M=D(U)+tQ_S(U')^*Q_S(U')$ and let $Q_R$ collect the remaining output rows. Relative to $M_S(U)$ the change has trace norm at most $C t/N$. At all large $N$, $\|M^{-1}\|\le 2N/g$ and $|\det M|^{1/2}\le C p_S(U)$. Since $M$ is accretive, so is $M^{-1}$. Thus $1+tQ_R M^{-1}Q_R^*$ has inverse norm at most one. Its norm is bounded by $1+2tN/g$, and its rank as a perturbation of the identity is at most $r$. Consequently the reference ratio $|\det(M+tQ_R^*Q_R)/\det M|^{1/2}$ is bounded by a constant independent of the field.

For fixed $S,U$ define $a_m$ as $t/N$ times the supremum over the indicated outputs of
$$
 \|Q_R M^{-1}W_m^{1/2}\|_{\rm HS}^2+
 \|W_m^{1/2}M^{-1}Q_R^*\|_{\rm HS}^2 .
$$
Both norms are complex Hilbert–Schmidt norms. Then
$$
                           \sum_m a_m\le C .                            \tag{5}
$$
First use the input rows and $M_S(U)^{-1}$ in both norms. The sum is at most $C(t/N) r (N/g)^2$ by (4). To include the moving rows, for each path to a fine endpoint the squared row change is at most $C b^{-4}N^{-2}$ if its path meets the pattern and zero otherwise. Summing over translates costs at most $C b$ per path by bounded incidence of each link. Summing all fine endpoint and spin-color rows with their cell normalization gives
$$
 \sum_m\sup_{U'}\|Q_b(U')-Q_b(U)\|_{\rm HS}^2\le C_r b/N^2 .
$$
The difference of the two reference inverses has norm at most $C N\|Q_b(U')-Q_b(U)\|_{\rm HS}$ by the resolvent identity and $tN\le96$. Replacing both rows and inverse in each norm therefore costs at most $C N\|Q_b(U')-Q_b(U)\|_{\rm HS}$ before squaring, since $\operatorname{Tr}W_m\le C$. The sum of the squared errors after the prefactor is bounded, proving (5) uniformly for every allowed reference. For $h=0$ the reference inverse is simply $D(U)^{-1}$.

Interpolate $G(y)=(1-y)M^{-1}+y(M+tQ_R^*Q_R)^{-1}$ with complex $y$. As in [the vacuum-subtracted Pfaffian identity](nullity_resolved_surgery.md), the determinant of $1+G(y)[D(U')-D(U)]$ is the square of a polynomial up to a fixed unit scalar. Indeed $G(y)C^{-1}$ and $C[D(U')-D(U)]$ are skew in the original charge matrix $C$. Their skew block matrix with off-diagonal blocks $1,-1$ has the stated determinant by block elimination. The absolute values of this polynomial at zero and one give, respectively, the changed-to-reference ratios for the frozen $S$ probe and for the full probe. In (4) use the rectangular determinant identity and bound the trace norm of $N^{-1}H_m W_m^{1/2} G(y) W_m^{1/2}$. Its constant term costs at most $C$ by $\|M^{-1}\|\le2N/g$. Its linear coefficient costs at most $C a_m$ by the inverse formula, the intervening contraction $(1+tQ_R M^{-1}Q_R^*)^{-1}$ and the two Hilbert–Schmidt factors. Thus the polynomial is bounded by a common constant on $|y|=2+1/a_m$, using (5); at $a_m=0$ it is constant. Cauchy's coefficient bound shows that the difference of its values at zero and one has modulus at most $C a_m$. The reverse triangle inequality gives the same estimate for their moduli. Multiplying by the full reference density, using its comparison to $|\det M|^{1/2}$ and then unfreezing the endpoint rows, proves
$$
              (T_b(U')-C B(U'))_+\le C p_S(U)\,a_m .                   \tag{6}
$$
In particular the extensive number of possible translates does not multiply the vacuum term.

### Integrating over the opening fields

At each eligible $U'$ one $S,m$ reaches the stronger gap $2g/N$. A product ball of radius $\rho/N$ about that witness still has gap $g/N$ for $\rho>0$ sufficiently small depending on the fixed data. This follows from the Wilson contour norm bound and the row estimate above. It lies within the resampling ball of radius $(L+1)/N$ from $U'$, choosing $\rho$ sufficiently small. The Haar probability of landing there has a positive lower bound independent of $N$. All touched plaquette weights in these moves are comparable, since the compact subcollar has bounded log derivative and the Wilson log change is at most $C\beta/N$ on the fixed stencil. The reverse moves use the same normalized product of right-increment laws by Haar invariance and inversion symmetry.

Thus the integral of any nonnegative observable on $\mathcal U$ is at most a fixed multiple of the sum over $S,m$ of the reverse integrals from references with gap $g/N$ and admissible incident faces, using their original gauge density. On each such reference (3) gives zero probability for $B(U')=0$, since $B(U')\ge(1-x_b)^h p_S(U)f$. There are finitely many translates at each cutoff. On $B(U')>0$, (6) bounds the excess raised to $1+\epsilon$ and divided by $B(U')^\epsilon$ by $C p_S(U)a_m^{1+\epsilon} f^{-\epsilon}$. After (3), (5) and summing the finitely many $S$, the integral is at most $C I$. Add the base term directly under the original gauge integral, using $(v+w)^{1+\epsilon}\le 2^\epsilon(v^{1+\epsilon}+w^{1+\epsilon})$. This proves (1). It also gives $\int_A T_b\,d\mu_\beta\le C I^{1/(1+\epsilon)}(\int_A B\,d\mu_\beta)^{\epsilon/(1+\epsilon)}$ on every measurable $A\subset\mathcal U$.

On the event of (2), the low plane of $D(U')$ has at least $2h+4$ complex directions of singular value at most $s/N$ for large $N$. This follows from the quaternionic pairing and the index, including the possibility of extra exact quartets. The kernel of $Q_S(U')$ intersects it in at least four complex directions. On this intersection $\|M_S(U')v\|\le(s/N)\|v\|$. Hence at least four singular values of $M_S(U)^{-1}M_S(U')$ are at most $s/g$. The matrix differs from identity in trace norm by at most $C$ by the real estimates used for (3). The product of all singular values above one is at most $e^C$ by singular-value min–max. Therefore $f\le C_g s^2$. By (3) the resampling probability of this event is at most $C s^{2\epsilon}$. Apply (6) and sum (5) to prove (2) with $\alpha=2\epsilon$.

In vacuum units this controls the whole physical source on the specified neutral fields throughout the intermediate pole window. On charged sectors it controls the full source relative to the true minimal insertion. To close C14 one still needs the integral outside the opening class and the absolute integrals of the protected charged residues.

Signed by OpenAI Codex.
