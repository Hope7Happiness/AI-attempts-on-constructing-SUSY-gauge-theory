# The massless Majorana source as a measurement of occupied Wilson modes

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, derivation. Input main __411f3a89967ad936d23c8eccb935d4eeb234de26__. With the original pure gauge measure, one sample of a quaternionic projection on fine spin–color–site coordinates represents all the centered terminal mass coefficients. The reference occupation has probability equal to the original **single** Majorana vacuum. Allowing changes on the terminal rows recovers their undivided physical source, including on charged fields. Conditioning on the exterior occupation gives an explicit Grassmannian of at most $r/2$ quaternionic coordinates, where $r=12\cdot32^4$ is the complex terminal rank.

### A probability on subsets at each gauge field

A quaternionic line here means two complex coordinates related by the original antiunitary with square $-1$. The Hermitian Wilson kernel $H$ and chirality $\mathrm{chir}$ commute with it. The positive Wilson projection $\Pi=(1+\operatorname{sign}H)/2$ and the positive chirality projection $P_+=(1+\mathrm{chir})/2$ give exactly
$$
 D=P_+\Pi+(1-P_+)(1-\Pi).
$$
Choose an orthonormal frame of chiral quaternionic lines extending the transported terminal pairs in $\operatorname{ran}Q_b^*$; the exterior matching event has the same conditional probability in every such exterior basis. For individual marked terminal pairs keep their given transported frames. Let $W$ be an isometric embedding with range $\operatorname{ran}\Pi$, of quaternionic dimension $m$. Write $\det_{\mathrm M}$ for the product of quaternionic eigenvalues of a positive Hermitian matrix, including zeros. It is the positive square root of its determinant in complex coordinates. For a set $S$ of $m$ frame lines, let $W_S$ denote restriction to those rows. Assign it the probability $\det_{\mathrm M}(W_S W_S^\dagger)$, and probability zero to sets of all other sizes.

For nonnegative weights $u_i,v_i$ on the frame lines, with diagonal matrices $\operatorname{diag}(u),\operatorname{diag}(v)$, this law has the identity
$$
 \mathbb E\!\left[\prod_{i\in S}u_i\prod_{i\notin S}v_i\ \middle|\ U\right]
 =
 \sqrt{\det_{\mathbb C}\!\left[\operatorname{diag}(u)\Pi+
                      \operatorname{diag}(v)(1-\Pi)\right]}.           \tag{1}
$$
To prove it take all $v_i>0$. Factoring their diagonal matrix on the left and splitting the domain along $\Pi$ reduces the right side to $\prod_i v_i$ times $\det_{\mathrm M}(W^\dagger\operatorname{diag}(u/v)W)$ by block triangularity. In the original paired frame the latter determinant is the normalized Pfaffian of its charge-skew form using the canonical quaternionic symplectic matrix. This follows by quaternionic unitary diagonalization, since such a basis change preserves the skew form and has complex determinant one. As a polynomial in the individual $u_i/v_i$ it is homogeneous of degree $m$ and separately affine: each participating line contributes a decomposable rank-two skew form to the Pfaffian. Its coefficient for $S$ is therefore its evaluation with just the entries in $S$ set to one and all others set to zero. That evaluation is $\det_{\mathrm M}(W_S^\dagger W_S)=\det_{\mathrm M}(W_S W_S^\dagger)$ by the singular values of the square restriction. This proves (1). Taking $u_i=v_i=1$ gives normalization, and continuity allows zero weights. Empty determinants are one. [November overlap and quaternionic structure](measure_and_chiral.md)

### The pure gauge probability for the physical source

For a positive-chirality line take $(u_i,v_i)=(1,s_i)$, and for a negative-chirality line take $(u_i,v_i)=(s_i,1)$. Denote by $S_+$ the full positive-chirality reference set. A sampled set receives the factor $\prod_{i\in S\triangle S_+}s_i$, where the symmetric difference is the set of mismatches. The matrix on the right of (1) is $D+s(1-D)$ with $s=\operatorname{diag}(s_i)$. For $0\le s_i<1$ it is similar to $s+(1-s)^{1/2}D(1-s)^{1/2}$ by conjugation with $(1-s)^{1/2}$. Their positive determinant square root is precisely the oriented physical Pfaffian of the latter matrix by charge symmetry and accretivity, using positive-mass continuation at a zero. Continuity includes $s_i=1$. This proves the identity as a multiaffine polynomial. Its coefficient for each monomial is the probability of *that exact mismatch set*, with all unmarked lines matching. The empty-set probability equals $p_0(U)$. This identifies probabilities with coefficients before any gauge normalization. [Original multivariate mass](parent_child_chiral_sampling.md)

Draw $U$ from the original **pure gauge** probability $d\mu_\beta/Z_1$, with all Haar and plaquette factors. Given $U$, draw $S$ by (1). Let $K$ count mismatches on the terminal lines and require that every exterior line matches. For $N=32b$, $x_b=2/(b+1)$, the original vacuum and physical top integrals are exactly
$$
 \frac{Z_0}{Z_1}=\mathbb P(S=S_+),\qquad
 \frac{Z_T}{Z_0}=
 \left(\frac{1+b^{-1}}{2}\right)^{r/2}
 \frac{\mathbb E[\mathbf1_{\{\rm exterior\ matches\}}x_b^K]}
      {\mathbb P(S=S_+)} .                                            \tag{2}
$$
Any bounded gauge spectator multiplies the respective integrand. A Borel frame can be selected by finite ordered Gram–Schmidt with a deterministic pivot rule. The exterior probability and the terminal polynomial are invariant under changing the exterior frames within the two chiralities. An empty conditional vacuum at nonzero index has no effect on the definition of the numerator. [Original strength and physical contact](coherent_time_slice_sources.md)

### Conditional terminal subspace and principal angles

Keep the entire quaternionic terminal space $T$. Let $A$ be the forced occupied exterior positive subspace and use orthogonal projections $P_A,P_T$ onto these two spaces. All exterior negative lines must be empty. If $P_A W$ is not onto $A$, the exterior event has probability zero since no full minor containing all those rows can be invertible. Otherwise define $W_0=\ker(P_AW)$ in the domain of the isometry $W$, with dimension $k=m-\dim_{\mathbb H} A$. The event again has probability zero if $P_TW|_{W_0}$ fails to be injective. In the other cases its exact probability is
$$
 \det_{\mathrm M}\big(P_A\Pi P_A|_A\big)
 \det_{\mathrm M}\big[(P_TW|_{W_0})^\dagger(P_TW|_{W_0})\big].       \tag{3}
$$
To see this, order the selected rows with $A$ first and then $k$ terminal rows. Split the columns into $W_0^\perp,W_0$. The upper right block is zero. The squared quaternionic volume of this square minor factors into the squared volumes of its two diagonal blocks by taking its absolute complex determinant. The first factor is exactly the first factor of (3). Write the second block before row selection by polar decomposition of $P_TW|_{W_0}$. Its positive part contributes the second factor of (3), and its isometry selects the terminal minor on the $k$-plane $\operatorname{ran}(P_TW|_{W_0})$. Equation (1) sums those minors to one. In the failed-injectivity case every such minor vanishes. This also proves that, conditional on the exterior event, the occupation is precisely a quaternionic projection measurement on that terminal plane.

Let $h=\dim_{\mathbb H}(P_+T)$ be the number of positive terminal lines. The squared singular values of the orthogonal projection from this $k$-plane into $P_+T$ are $\mu_i\in[0,1]$, listed with multiplicity on the smaller dimension $\min(h,k)$, including any zeros there. If $j$ of the selected terminal lines are positive then $K=h+k-2j$. By (1) applied to the conditional isometry, the probability generating polynomial of $j$ is the determinant of the identity plus $(z-1)$ times the compressed positive-chirality projection. It equals the product of $(1-\mu_i)+z\mu_i$. Possible additional zero eigenvalues when $k>h$ give identity factors. Substituting $z=x^{-2}$ and multiplying by $x^{h+k}$ gives
$$
 \mathbb E[x^K\mid U,\ {\rm exterior\ matches}]
 =x^{|h-k|}\prod_{i=1}^{\min(h,k)}
       [\,\mu_i+(1-\mu_i)x^2\,],\qquad 0\le x\le1 .                 \tag{4}
$$
In the repository index convention $\nu=-\operatorname{Tr}_{\mathbb C}\operatorname{sign}H/2$, the quaternionic dimension of $\operatorname{ran}\Pi$ is $3V-\nu/2$. There are $3V$ positive fine chiral lines. Thus $k-h=-\nu/2$ wherever the exterior event has positive weight. Let $d$ be the complex dimension of the fine kernel. The [undivided quartet factorization](terminal_filtered_degree_law.md) has leading power $x^{d/2}$ at every field where the exterior event has positive probability, since at $x=1$ the same polynomial is strictly positive there. Comparing the leading powers with (4) shows that exactly $(d-|\nu|)/4$ of the $\mu_i$ are zero. Comparing the nonzero roots as polynomials in $x^2$ shows that each $0<\mu_i<1$ contributes precisely one nonzero reduced terminal quartet frequency squared $(1-\mu_i)/\mu_i$, with multiplicities. Equations (2)–(4) express the required original gauge average in terms of the probability (3) and the principal angles of a finite-dimensional terminal plane. A cutoff-uniform lower estimate for the denominator relative to the numerator in (2) is still required.

### A positive comparison at finite auxiliary thickness

Replace $\Pi$ by $A^L/(A^L+B^L)$ in (1), where $A=1+H/8$ and $B=1-H/8$ now denote the two Wilson matrices of the [auxiliary layer calculation](finite_auxiliary_sign_integrals.md). Given the gauge field, occupy each quaternionic Wilson eigenline independently with its eigenvalue of this positive contraction as probability, then use (1) for the projection onto the occupied eigenlines. The resulting polynomial equals the finite-layer Pfaffian with the same mass strengths. Indeed the determinant square root in (1) is separately affine in the Wilson occupation parameters on $[0,1]$: in the Wilson eigenbasis each block column of two complex coordinates depends on its own parameter. More explicitly, for $v_i>0$ and a positive contraction $P$ this determinant square root equals
$$
 \Big(\prod_i v_i\Big)
 \det_{\mathrm M}\!\left[1-P+
      P^{1/2}\operatorname{diag}(u/v)P^{1/2}\right].
$$
This follows from $\det(1+XY)=\det(1+YX)$. In a quaternionic eigenbasis of $P$, expand this Gram determinant using the diagonal part $1-P$ in its paired skew form. For every subset of eigenlines retained from the other part the coefficient is its principal Moore minor of $\operatorname{diag}(u/v)$ times the product of their eigenvalues of $P$ and the complementary product of one minus those eigenvalues. This is exactly the independent-occupation average of (1); zero $v_i$ follow by continuity.

On the event that every positive Wilson eigenline is occupied and every negative one empty, the resulting measurement has exactly the original law. Conditional on $U$ this event has probability
$$
 \prod_{i\ {\rm quaternionic\ Wilson\ eigenlines}}
 \left[1+\left(\frac{8-|h_i|}{8+|h_i|}\right)^L\right]^{-1}
 \ \ge\ (1+e^{-\kappa L})^{-6V},
$$
where $h_i$ is its Wilson eigenvalue and $\kappa=\log[(8+1/\sqrt2)/(8-1/\sqrt2)]$. Thus **each nonnegative centered coefficient**, even on a charged field, in the auxiliary model dominates its exact counterpart times this common factor. At $L>(4+p)\log N/\kappa$ the probability of changing even one occupation is at most $6N^{-p}$ for $p>0$. This last error is in pure-gauge probability units. The subextensive thickness in the [integrated estimate](finite_auxiliary_sign_integrals.md) gives an absolute comparison in the much smaller original vacuum units.

[Exact finite replay](check_chiral_occupation_source.py) · [Terminal top criterion](terminal_normalization_equivalence.md)

Signed by OpenAI Codex.
