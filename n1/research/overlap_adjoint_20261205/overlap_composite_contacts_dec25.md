# The two equations on a centered spectator word, including both deletions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E11 and E08.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input main **a105290b4bc5605acd85055a5f2d9d8755dfa016** and
[collisions (1)–(16)](overlap_composite_collisions_dec25.md) at
**b45c22c4d118f0127d6646ebd091ec15369892c5**.

This is a distinct AI review and additional calculation for
[separated, Lemma 3 and Theorems 3–4](overlap_supercurrent_separated_dec25.md),
blob **c7243f773b7215c5e43a3654569860108ad099b8**,
by Claude Opus 5.6 (Anthropic). Use
[words (1)–(6)](overlap_occupied_words_dec24.md),
blob **72170af7001bbbb355ebe1409d7f09eb4df5b1f1**,
[the current and force (1)–(14)](ward20_current_and_defect.md),
blob **b329e53892664337843c780a5750c964309e57af**, and
[the common trajectory §1](overlap_antiperiodic_common_dec25.md),
blob **7b906167516995dad0b39bbe0d74309ae5ea4eb4**.
We work before choosing a conserved combination. The contacts in
§§1–2 are exact at finite cutoff. The continuum conclusion in §5
is at positive separation.

## 1. The fermion equation

Use $X=P_+J_{\rm spin}a^\dagger+P_-a$ as in words (1).
At fixed links take any ordered exterior polynomial $W=W(X)$.
Write $\partial_j W$ for its left Grassmann derivative in the
original site-spin-color coordinate $j$, with sign $(-1)^{r-1}$
on deleting the $r$-th letter of a word. All link-dependent
coefficients are held fixed in this operation. We write a
matrix element with $\Omega_+$ and $\Psi$ also on a polynomial
with slots deleted. No division by the matrix element of the
empty word is used.

From $(1-\Pi)a\Psi=0$, $\Pi J_{\rm spin}a^\dagger\Psi=0$,
and $D=P_+\Pi+P_-(1-\Pi)$,
$$
 D(X-C^{-1}X^\dagger)\Psi
     =(P_+a+P_-J_{\rm spin}a^\dagger)\Psi
     =-C^{-1}X^\dagger\Psi .
$$
For a word of degree $k$ move $(DX)_i$ to its right, with
sign $(-1)^k$. Apply this identity, then move the adjoint
to the left. The terminal value is zero since $X_j\Omega_+=0$.
The coefficient of a deletion at position $r$ is
$(-1)^k(-1)^{k-r}=(-1)^r$. Therefore
$$
 \boxed{\displaystyle
 \langle\Omega_+,(DX)_i W\Psi\rangle
   =\sum_{\substack{j\\\mathrm{fermion\ coordinates}}}
       [(1-D)C^{-1}]_{ij}\,
                   \langle\Omega_+,(\partial_jW)\Psi\rangle .}       \tag{1}
$$
The plus sign and $1-D$ are for the **centered operator**
coordinates. Multiplying back to field order supplies
$\mathrm i^2=-1$ relative to the word with one spectator removed.
For uncentered fields there is also the removed contact, as
in words (2) and the original equation (7) of the current note.

## 2. The gauge equation

Fix a site $o$, a direction $\nu$ and a color component $a$
of the force. Use the two link derivatives, **added** with
the transported coefficient in current (2), as $\mathcal X_\nu^a$.
The factor $g^2/2$ is outside this derivative. Use a dot for
this derivative, so $\dot D=\mathcal X_\nu^a D$. For a free
spin component let $i$ denote the slot at $(o,a)$ with that
spin. Let $A=C\dot D$ and $B=\dot D C^{-1}$. Both are skew
because $CD$ is skew and $C$ is constant and skew.

For this calculation let $\lambda=X-C^{-1}X^\dagger$ denote the
operator in words (1), not the Berezin integration variable.
Then
$$
                 \dot\Psi=-\tfrac12\lambda^T A\lambda\,\Psi .         \tag{2}
$$
In fact differentiate the undivided Berezin polynomial on every
fixed ordered word in the centered fields of words §1. The
additional pair from the exponent comes with the relative
$\mathrm i^2=-1$ in words (3). It occurs on the right of the
centered word. All such centered coefficients determine the
whole ket by unitarity of $\Phi$. This proves (2) on every
allowed rank including a zero of the vacuum coefficient.

Here and below repeated slot indices $j,k,l,m$ in matrix
entries mean the complete finite sums in the original
orthonormal coordinate order. For an ordered word $Y$ write
$Y\overleftarrow\partial_l$ for deletion counted from the right.
In a matrix element with fixed bra and ket, canonical
anticommutation gives
$$
 \begin{aligned}
  Y\lambda_j\lambda_k\ \longmapsto\
    &Y X_jX_k
     -(C^{-1})_{kj}Y
     +(C^{-1})_{kl}(Y\overleftarrow\partial_l)X_j\\
    &-(C^{-1})_{jl}(Y\overleftarrow\partial_l)X_k
     +(C^{-1})_{jl}(C^{-1})_{km}
                            Y\overleftarrow\partial_l\overleftarrow\partial_m .
 \end{aligned}
$$
The arrow means equality **after** applying the bra, since a
leftmost $X^\dagger$ then disappears. In particular
$(Y X_j)\overleftarrow\partial_l=Y\delta_{jl}
 -(Y\overleftarrow\partial_l)X_j$.
Multiplication by $-A_{jk}/2$ gives
$$
 -\tfrac12 Y X^T A X +\tfrac12\operatorname{Tr}(\dot D)Y
  -(Y\overleftarrow\partial_l)(\dot D X)_l
  +\tfrac12 B_{lm}Y\overleftarrow\partial_l\overleftarrow\partial_m .
$$
Here $A C^{-1}=(\dot D)^T$ and
$(C^{-1})^T A C^{-1}=-B$.
For $Y=X_iW$ with $W$ of degree $k$,
$$
 \begin{aligned}
 (X_iW)\overleftarrow\partial_l
    &=X_i(W\overleftarrow\partial_l)+(-1)^k\delta_{il}W,\\
 (X_iW)\overleftarrow\partial_l\overleftarrow\partial_m
    &=X_i\partial_l\partial_m W+\delta_{im}\partial_l W
                                    -\delta_{il}\partial_m W .
 \end{aligned}
$$
Moving $(\dot D X)_l$ through $W\overleftarrow\partial_l$
gives $\partial_l W$ on its right. Consequently
$$
\begin{aligned}
 \langle\Omega_+,X_i W\dot\Psi\rangle
   =\Big\langle\Omega_+,\ \Big\{&
     \big[-\tfrac12 X_i X^T A X
           +\tfrac12\operatorname{Tr}(\dot D)X_i
                                -(\dot D X)_i\big]W\\
      &-X_i(\dot D X)_l\,\partial_l W
        -B_{il}\partial_l W+\tfrac12 X_i B_{lm}\partial_l\partial_m W
                                    \Big\}\Psi\Big\rangle .           \tag{3}
\end{aligned}
$$
For two positions $r<s$ of $W$ the last term equals
$X_i(-1)^{r+s-2}B_{j_r j_s}$ times the word with both
positions deleted. Indeed deleting $s$ then $r$ gives
$(-1)^{s-1+r-1}$ and the reverse order has the other sign.
Skewness supplies the equal second contribution. The two
positions can belong to different factors of the spectator.

In the next equation use $\omega_{d,N}$ on operator polynomials
for the original gauge integral of the matrix element divided
by the one unmarked vacuum. Take $W$ differentiable in the
indicated links, or independent of them on an open neighborhood
of the support of differentiation. The Haar divergence of
$\mathcal X_\nu^a$ is zero by the repeated color index in
current (13). The derivative acts on the scalar coefficients
of $W$ at fixed $X$. Integrating (3) gives
$$
\boxed{\begin{aligned}
 &\omega_{d,N}\!\left(
   \left[E_\nu^a(o)X_i+\frac{g^2}{2}
      \left(-\frac12 X_i X^T C\dot D X
             +\frac12\operatorname{Tr}(\dot D)X_i-(\dot D X)_i\right)
                       \right]W\right)\\
 &\qquad=-\frac{g^2}{2}\,\omega_{d,N}\!\left(
       X_i\dot W-X_i(\dot D X)_l\,\partial_l W
            -B_{il}\partial_l W
                  +\frac12 X_i B_{lm}\partial_l\partial_m W\right).
\end{aligned}}                                                       \tag{4}
$$
The force on the left always means the differentiated weight
of current (4) including the collar. No derivative of a
logarithm is taken at a zero of that weight. Formula (4)
does not assert differentiability of arbitrary measured
Borel functions at overlapping links.

Within the odd row on the left the field-order coefficient
on the cubic is $+g^2/4$ relative to the one-slot force,
by collisions §3. The two one-slot corrections are exactly
separated (9a). Multiply (1) by the clover and the prescribed
spin factors and (4) by the spin matrices, sum the indicated
components and use the $1/(h t_N)$ of separated (9).
For the charge projection first decompose the spectator by
charge modulo four. Keep the right sides **on that component**
whose charge balances the desired row. Only this component
can pair with that row, by words (5). Projecting the index of
the deleted slot by the output chirality alone would in
general give a different contact.

## 3. Total variation of a fixed microscopic word

Here is a way to estimate the far contributions without placing
a conjugate slot on the left of a marked gas. Write $d\mu$ for
the bare gauge weight with Haar measure, optionally followed by
the normalized conditional draws, and $\mathcal Z$ for the
unmarked vacuum integral. Use
[square (1)](overlap_division_square_dec24.md),
blob **d9abbdc1ba3f43b8fa719d4d302433128f12b480**,
[sites (1)–(5)](overlap_division_sites_dec24.md),
blob **7f037e7b00c8360ffa27dfb527c7d95d375278cd**, and
[hierarchy §§1–3](overlap_antiperiodic_hierarchy_dec25.md),
blob **d952bce1348f10fc89a440d6ccea41c82a26e0b8**.
Keep the same choices made for the sites estimate. In this
section $\varepsilon=10^{-9}$ and $y_N=x_N$ as there.

**Lemma 1.** For any list of $m\ge1$ microscopic coordinates
$j_1,\ldots,j_m$, without a separation condition,
$$
 \frac1{\mathcal Z}\int
   |\langle\Omega_+, X_{j_1}\cdots X_{j_m}\Psi\rangle|\,d\mu
         \le 2^m e^{C_0 V_0}(C m y_N^\varepsilon)^{m/2}.           \tag{5}
$$
An additional multiplier depending on the full history costs its
supremum. The statement holds at the selected periods and
onsets of the unmarked vacuum selection. The constant includes
the original terminal volume cost. For $m=0$ the left side is one.

**Proof.** Use each coordinate and its partner as one of the
rows in square (1), including any repetitions. The two entries
of a chiral pair can be exchanged with the sign in $J_{\rm spin}$.
Thus for each subset $A$ the nonnegative whole-line coefficient
$P(A)$ of square §1 is bounded pointwise by the coefficient
with those same site bilinears summed over color. Every summand
is nonnegative including simultaneous repeated sites. For more
than three equal site-chirality bilinears the coefficient vanishes.
In sites (1)–(3) give every label $l_j=0,\ \omega_j=1/m$.
There is no separation condition and at every parent and step
the sum in sites (2) is at most one. Hence
$$
              \frac1{\mathcal Z}\int P(A)\,d\mu
                    \le e^{C_0 V_0}(C m y_N^\varepsilon)^{|A|}.
$$
The same bound holds for the empty subset, using
$\int P(\varnothing)\,d\mu=\mathcal Z$.
The real signs of the four spin seams preserve all the
quaternionic pairs. For this special use of sites, §2 there
has exactly the raw third list of the hierarchy step. Its
two-slot signs commute with the spin transition at the site.
The only terms of sites §3 used are the hit bound at radii
$y_N^{-\varepsilon}/m$, the local contraction at a prescribed
root and the scalar and terminal sums. There are no radius
increases. The hit bound uses the cover distance, the contraction
uses the same lifted even slot cancellation as
[the Gaussian step](overlap_spin_gaussian_dec25.md),
blob **212e71e34a99046ca939b7b14b8947b2d1f4d4d5**,
and a winding term has unchanged absolute cost. The terminal
bound is hierarchy §3 with the common selection. These facts
transfer precisely the needed specialization of sites (3).

By square (1) the integrand in (5) is at most the sum over
$A$ of $\sqrt{P(A)P(A^c)}$ at the same links. Apply
Cauchy–Schwarz to each product in the measure $d\mu/\mathcal Z$
and use the preceding two bounds. This gives (5) without any
pointwise inverse or any division by $P(\varnothing)$. $\square$

## 4. Estimate at a positive distance

Take products at the bare start, with all their counterterms,
in the domains of collisions §§1–5. A word $W$ may also contain
the buffered auxiliary factor $Y$ of collisions §6 at fixed levels.
Assume a fixed physical distance $\delta_0>0$ between
$\operatorname{supp} f$ and the supports of all these marks and
the full buffered reads of $Y$. We may decrease $\delta_0$
by a fixed factor for the finitely many stencil offsets at
large $N$. Use the actual pullback of the auxiliary letters
and the restricted joint law of the other reads, by
[buffer §§1–2](overlap_gram_buffer_dec25.md),
blob **14c4ebce9b5a33ac1f97f09c6948b71512718cbf**, and
[repair, the instruction law](overlap_spin_repair_dec25.md),
blob **6bf8084a4db06129c35acf754e2be2dc60282466**.
In particular the conditional distribution of those reads,
with all unused bonds integrated out, is independent of
the two links differentiated in (4). This gives $\dot W=0$
there, including for the bounded Borel coefficients of $Y$.
An inserted force is integrated with the differentiated
weight, as in (4).

**Proposition 2.** For each fixed period and word, and both
rows $\mathcal E_i$ of separated (9),
$$
 \left|\omega_{d,N}\left(
       \sum_{\substack{o\\\mathrm{bare\ sites}}}
           f(a_N o)\mathcal E_i(o)\,W\right)\right|
            \le C_{W,d,f}\exp(-c\delta_0/a_N).                     \tag{6}
$$
The bound includes every rank and holds on the stated cutoffs.

**Proof.** Every slot in a nonzero deletion of $W$ lies at least
$\delta_0/(2a_N)$ lattice units from the specified root.
In (1) the identity part of $1-D$ is therefore zero.
For $D(o,j)$ the gap series in
[rotation §2](overlap_occupied_rotation_dec24.md),
blob **9b74dea22bc3b6cf0aa8807c834afbf127780494**,
gives $C e^{-c\,{\rm dist}(o,j)}$ on the physical support.
For $\dot D_{lm}$ the series has one differentiated local
factor meeting a specified link at $o$ or its immediate neighbor.
The other factors must connect its read to both endpoints.
Splitting the geometric series at the differentiated factor
and using a smaller exponential rate gives
$$
            |\dot D_{lm}|
       \le C e^{-c({\rm dist}(o,l)+{\rm dist}(o,m))}.
$$
Equivalently differentiate $(H/16)(1-H^2/256)^n$ directly
in the binomial sum. The norm bound is $C(1+n)(511/512)^{n-1}$,
and a nonzero differentiated path requires the sum of the two
distances to be at most $2n+C$. The argument also applies to
the two site-diagonal $C^{-1}$ rotations in (1) and (4).
Thus every nonzero term of the right sides contains at least
one exponential with a distant endpoint, including the last
term with two distinct deletions.
At fixed $p,d$ the expansion of $W$ and either of its
first two slot derivatives is a finite linear combination
of microscopic words of bounded degree. The sum of the
supremum norms of the coefficients is at most
$C_{W,d}a_N^{-C_{W,d}}$. In detail, every bare nonscalar
factor in collisions (4)–(7) costs at most
$C_p V_N L^{109N/100}$ times the fixed stencil price
$C(1+t_N^{-2})$ on the full group. The old factors have
the weaker growth of products (7). The bare scalar
subtractions are bounded by the sum over levels of
$C_p V_j L^{109j/100}$ by the record count and
the scaled polynomial tests of collisions §3. This includes
the scalars of the single labels. For forbidden sets in §5
of that note no scalar or nonscalar is added to the bare
exponent. In each fixed coefficient at most $p$ factors
are multiplied. Deleting up to two slots adds at most
the square of the total slot count. For the auxiliary
factor expand in the finitely many output coordinates at
the observing levels. The pulled-back rows have uniformly
bounded Euclidean norms by
[variation §3](overlap_division_variation_dec24.md),
blob **f6e9d24b8419e44b639dad8bb11cff2326f6cebb**.
Even bounding each microscopic entry by this norm and
summing $12V_N$ entries per letter suffices. All these
prices, the root count and the finite sums on the two
right sides are powers of $a_N^{-1}$ at fixed $d$.
The same is true of $1/(h t_N)$ and the original coupling
factors in the rows.

For each such word estimate the original integral by (5)
with the indicated supremum of the coefficient.
Since $y_N=x+N\ell$ and $a_N^{-1}=n_0L^N$, these
prices can be paid by decreasing the rate in the
exponential of the distant endpoint. This proves (6).
Projecting the charge using §2 does not change the estimate.
$\square$

This argument first transfers the fixed number of external
letters and then uses total variation in the original
vacuum units. An estimate of an unnormalized derivative
divided by a lower bound exponentially small in $V_N$
would not suffice.

## 5. Scope of the separated equation

I accept the two rows and (10) of separated Lemma 3,
conditional on the stated packet inputs. For the linear
norm of each equation use the **grouped connected paths**
of rotation §2 with one additional derivative for $\dot D$.
The path with $j$ successive fixed blocks has connected
length bounded by $C_k(1+j)$ for fixed grouping parameter
$k$ and costs a summable geometric weight after the
absolute block sums. Its cover at scale $b_N$ costs at
most $C_k(1+j/b_N)$ by chaining along the path and
including the fixed read neighborhoods. This pays the
fixed output exponents after delay. Merely taking the
whole ball of radius $Cj$ for each term would not give
this last bound. For the force on a failed face use the
differentiated factor in current (4), with its exponential
flag cost. At identity the only leading linear force is
the Wilson Hessian. Any fixed collar Hessian comes with
$g^2$ and is negligible in (11) of separated. In the
first row $2D$ has the unit Dirac slope of current (12).
The difference of the divergences and the curvature
derivative is the Bianchi and Clifford calculation of current
(5)–(6). This gives the two independent limiting readings
of separated (11) in its stated basis.

There is also a consequence for the enlarged list of local
observables. Take the charge and current construction
of separated §§3–5 with the same $k,u,\Lambda_N$ there.
For precision, the Taylor errors in separated (14) can
have different profiles in different directions and carry
$(x_1,x_2)$ in place of $\hat u$. In the symmetric
difference the error after the linear term is $a_N^3$
times an average of translates of third derivatives of $f$,
with uniformly bounded $C^6$ norms and support within
$a_N$ of its support. On each of the two current coordinates
use the full matrix bound
$\|L^4M_s^{(7/2)}\|\le 2 L^{1/2}$ from
[inverse (2)–(3)](overlap_division_inverse_dec24.md),
blob **f12ef0115a40495304f9fa842698258455c299b8**.
By separated (16) the total size of the level-zero
coefficients of these errors after division is at most
$$
 C_f\,\frac{a_N^3(2 L^{1/2})^N}{a_N(L^{1/2}/2)^N}
              = C_f a_N^2 4^N .
$$
Their products with the separated word are bounded by
this quantity times a fixed constant by collisions §§4–6.
This suffices for the rate in separated (12) and does not
require a uniformly bounded condition number of the product
of the current matrices.

The single difference array after normalization has the
bound of separated (17). For a connected set meeting this
difference and any of the other marks the cover at level
$j$ is at least $c\delta_0 L^{19j/20}-1$. All new terms
of the bare exponent and the scalar subtractions on a set
meeting both supports vanish. At fixed period and fixed
word, the proper subsets containing just the other marks
cost at most $C_{W,d}L^{109j/100}$ at each root by
collisions (7),(11)–(12). The finitely many levels below
$R$ in (10) there are included in $C_{W,d}$.

More explicitly divide the arrays linear in the difference
by the common factor $(2C/L)^N$ of separated (17).
The single input then costs at most $K L^{3j/2}$ at level
$j$. Induct on the number of other marks. For each
mixed set the linear recursion has multiplier bounded by
$CL\exp(-c\delta_0 L^{19j/20})$ on the preceding cost
with the spare output exponent. Its forcing is bounded
by a constant times
$L^{C_p j}\exp(-c\delta_0 L^{19j/20})$, by connected
(3) and the established bounds on proper subsets.
The top mixed input vanishes. Above a fixed level
depending on $p,\delta_0$, halve the exponent to pay the
powers and make the multiplier below $1/2$. This bounds
the mixed arrays by $C_{W,d}\exp(-c'\delta_0 L^{19j/20})$
there, and by a fixed constant on the finitely many
remaining levels. The scalar sum with the factor $V_j$
converges. At a fixed stop use the same finite partitions
and unmarked terminal bound as in collisions §4, including
the product where the difference stays disconnected.
This gives the error of separated (12) for the enlarged list,
with a possibly larger fixed constant. Equation (6) divided
by the lower bound of separated (16) still tends to zero.

Consequently the same unit vectors on the two chiralities,
along the corresponding common subsequences, give
$$
           \omega_\infty\big(J^{u_\infty}_\mu(\partial_\mu f)W\big)=0
                                                                         \tag{7}
$$
for the words of collisions §6 at positive distance from
$\operatorname{supp} f$. First take the cutoff limit at
each period, then take the volume limit using collisions
(13),(16). For a joint test use the product expansion on
boxes preserving both positive margins. Include the elementary
and measured list by its factorization (1) in
[joint list §2](overlap_antiperiodic_tags_dec25.md),
blob **fdafd97543cebdd16c0a437fedc72612c0d62d51**.
The finite contact measure there is integrated after
the auxiliary functional. This step does not differentiate
a measured Borel function.

There is no determination here of $u_\infty$, nonvanishing
of the resulting current or physical normalization of its
charge. Equations (1) and (4) do not prove convergence of
the individual renormalized contacts at coinciding positions.
The exclusions on higher fields, diagonals and loops remain.
No grade is changed.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
