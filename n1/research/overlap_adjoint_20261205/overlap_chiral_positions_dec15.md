# The positions of all same-chirality bilinears in the massless overlap integral

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18
at D01, D02 and E11. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**b3da1888b995c2c71798c42c49218e4749b12270**.

## 1. Fine insertions at every fixed order

Use the [full thermal adjoint half overlap §§1–3](measure_and_chiral.md)
**1fd51842e3580d4434ec28a75565c891257b1d13**
on $N=32\cdot3^j$, $V=N^4$, with periodic gauge and spatial
spin, antiperiodic time and no external center background.
Keep the [original collar](gauge_weight.md)
**b48862a87ad76d1e70707bb647f582671a73238f**,
gauge weight $d\mu_\beta$, massless $D$, positive exponent
$\lambda^TCD\lambda/2$, charge $C$ and orientation
$\operatorname{Pf}(C)=1$. Write $p_0=\operatorname{Pf}(CD)$
and $Z_0=\int p_0\,d\mu_\beta>0$. The adjoint index $\nu$
belongs to $4\mathbb Z$ by the
[untwisted index calculation](nonabelian_center_index.md)
**2d17682fdcb527df320e3797973cdd1b4a13802c**.

Fix one Weyl chirality $s$. At each site choose an
orthonormal real color frame. The two complex Weyl
coordinates of each color form one quaternionic line,
a complex two-plane preserved by the antiunitary
$\mathrm{spinJ}$ followed by complex conjugation.
For the projection $P_i$ onto such a line with site
$x_i$ use the [original centered factors](reflected_chiral_powers.md)
**d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1**.
At order $d\ge1$ take the coefficient of $t_1\cdots t_d$
in the fermion integral of

$$
 \prod_{i\ {\rm lines}}\left[
 1+\left(\sum_{\substack{1\le j\le d\\{\rm insertion\ labels}}}
                  t_j f_j(x_i/N)\right)
            \left(\tfrac12\lambda^T C P_i\lambda-1\right)\right] .
$$

The profiles $f_j$ are functions on the unit torus.
Denote the resulting coefficient at fixed links by
$B(f_1,\ldots,f_d)$ and its gauge integral divided by
$Z_0$ by $Z(f_1,\ldots,f_d)$, extending the
[two-position convention (1)](chiral_bilinear_separation_law.md)
**8293366e08570ef85a84c8eb35f9a8f85281594c**.
All three lines at a site receive the same source.
Coincidences therefore keep the specified elementary
symmetric polynomial in the three lines, even when
several profiles are identical.

For odd $d$ this coefficient vanishes identically.
For $d=2k$ it vanishes off the fields with exactly
$4k$ complex zero modes, all of chirality $s$. On
such a field write $E$ for a paired orthonormal
frame of this entire kernel, $H_f=E^* f E$ for
compression of site multiplication and $p_{\rm red}$
for the product of square roots of all nonzero singular
values. For $H$ nonnegative quaternionic Hermitian
write $\sqrt{\det_{\mathbb C}H}$ with the nonnegative
root. Use the polynomial continuation from nonnegative
profiles for coefficient extraction. We prove

$$
 \boxed{\displaystyle
 B(f_1,\ldots,f_d)=p_{\rm red}\,[t_1\cdots t_d]\,
 \sqrt{\det_{\mathbb C}\!\left(
     \sum_{\substack{1\le j\le d\\{\rm insertion\ labels}}}
                            t_j H_{f_j}\right)} .}                   \tag{1}
$$

In particular the right side at all profiles one is
$d!\,p_{\rm red}$. This is an ordered coefficient.
The coefficient of a single scalar strength to degree
$d$ has no factorial.

## 2. The saturated polynomial

First assign a separate strength $z_i$ in $[0,1)$
to each line, with $S$ the operator acting there by
$z_i$ and zero on the other chirality. A line quadratic
has square zero. Thus the fixed-field integral is

$$
 \left(\prod_{i\ {\rm lines}}(1-z_i)\right)
       \operatorname{Pf}(C[D+S(1-S)^{-1}]).
$$

For the [zero-space determinant argument](chiral_terminal_zero_modes.md)
**dcb21fd9ecf04cd64ead9cc02f959d619a81972f**,
write $\Pi_0$ for the full kernel projection and
$q=\dim_{\mathbb C}\ker D$. A zero vector of the
opposite chirality is still null after adding $S(1-S)^{-1}$.
Otherwise let $E$ span the full kernel also when $q=0$,
with empty determinants one. Replace $D$ by
$D+\varepsilon\Pi_0$, $0<\varepsilon\le1$. On the
selected chirality the inverse compresses to
$1+(\varepsilon^{-1}-1)EE^*$ since $D^{-1}-1$ on
the complement reverses chirality. After squaring
the last display, extracting $\det(1-S)$ and applying
$\det(1+AB)=\det(1+BA)$, one obtains for the regularized
expression squared

$$
 \begin{aligned}
 &p_{\rm red}^2\varepsilon^q
  \det_{\mathbb C}(1+(\varepsilon^{-1}-1)EE^*S)\\
 &\hspace{12mm}
  =p_{\rm red}^2\det_{\mathbb C}
              (\varepsilon 1+(1-\varepsilon)E^*S E).
 \end{aligned}
$$

Indeed $D+\varepsilon\Pi_0$ is strictly accretive
by $D^*D=\operatorname{Re}D$ and normality.
Continuation from identity through the accretive
charge-compatible matrices and then addition of the
nonnegative term fixes the positive Pfaffian.
The limit at $\varepsilon=0$ is the original polynomial
in the independent $z_i$. It equals
$p_{\rm red}\sqrt{\det_{\mathbb C}(E^*S E)}$, as in
[the centered mass calculation](chiral_kinetic_residue.md)
**6ac434ec1a007387a559ab666b2c74dc460f133e**.
It is homogeneous of degree $q/2$ by scaling all $z_i$.
This proves the selection rule and (1), including
the absence of any assumption on the frequency of
accidental kernels. Equal site strengths remove all
color frame choices. Complex profiles use polynomial
continuation, never a complex square-root branch.

## 3. A positive law with the original total mass

The polynomial before identifying strengths has degree
at most one in each $z_i$. For a set $I$ of $d$ lines
let $E_I$ be the square complex matrix of the $2d$
rows of $E$ on these lines, in paired coordinates.
Evaluate at strength one on $I$ and zero off $I$.
By homogeneity this selects just its monomial. Its
weight after dividing by $p_{\rm red}$ is

$$
              \sqrt{\det_{\mathbb C}(E_I^*E_I)}
                   =|\det_{\mathbb C} E_I|.
$$

These weights sum to one by evaluation at all strengths
one. Draw the set using those weights and permute it
uniformly. Let $X_1,\ldots,X_d$ be the ordered sites
in physical coordinates. At fixed links the expectation
of $\prod_{j=1}^d f_j(X_j)$ is exactly (1) divided by
$d!p_{\rm red}$. The rule permits up to three slots
at the same fine site. In particular, for all
nonnegative profiles,

$$
 \begin{aligned}
 0\le B(f_1,\ldots,f_d)&\le d!\,p_{\rm red}
                              \prod_{j=1}^d\|f_j\|_\infty ,\\
 H_{f_j}\ge c_j1\quad(1\le j\le d)
 &\ \Longrightarrow\
 B(f_1,\ldots,f_d)\ge d!\,p_{\rm red}\prod_{j=1}^d c_j
                         \qquad(c_j\ge0).                            \tag{2}
 \end{aligned}
$$

For the second assertion one needs monotonicity
of the **mixed** coefficient. Here are details.
Decompose each nonnegative quaternionic matrix into
a sum of rank-one quaternionic forms by its spectral
resolution. Write these as $Y_i^*Y_i$ with $Y_i$
a paired row on the kernel. When their total is
positive definite, stack the rows and right multiply
by the inverse square root of the total. The stack
is then a paired isometry. The argument above applies
to an arbitrary such isometry. Indeed for any matrix
with paired orthonormal columns the root polynomial
can also be realized as the compressed skew Pfaffian
divided by the Pfaffian of the paired form. To verify
this, on the column space use a real unitary skew
matrix $J$ such that the antiunitary acts by
$v\mapsto J\overline v$. For a Hermitian matrix $H$
commuting with that antiunitary,
$HJ=J\overline H=JH^T$. Hence $HJ$ is skew and
$\operatorname{Pf}(HJ)/\operatorname{Pf}(J)$ squares
to $\det H$ and is positive on positive definite
matrices by continuation from identity. A rank-one
quaternionic summand has complex rank at most two,
so its contribution to this Pfaffian is affine in
its strength by exterior multiplication. Undoing the
common congruence multiplies the root by the positive
root determinant of the total. A singular total gives
zero for every nonnegative combination by the common
null vector. Thus all mixed coefficients are nonnegative.
Expand each $H_{f_j}=c_j1+(H_{f_j}-c_j1)$ and keep
the pure identity term to prove (2).

The normalized integrated law, when its mass is positive,
averages this sampling over the stated pure kernel
sector with weight $p_{\rm red}\,d\mu_\beta$ divided
by its sector integral. Its marginals are uniform by
translation covariance including the real seam. The
original observable always carries the total mass

$$
             Z(1,\ldots,1)
              =\frac{(2k)!}{Z_0}
                \int_{\substack{\dim_{\mathbb C}\ker D=4k\\
                             \text{all of chirality }s}}
                              p_{\rm red}\,d\mu_\beta.                \tag{3}
$$

## 4. Exact counting on the fine sites

For a set $A$ of sites let $n_A$ be the number of
sampled entries in $A$, and let $\lambda_j$ be the
eigenvalues of $H_{\mathbf1_A}$ counted once per
quaternionic line. At the fixed field,

$$
 \mathbb E[z^{n_A}\mid U]
   =\sqrt{\det_{\mathbb C}(1+(z-1)H_{\mathbf1_A})}
   =\prod_{j=1}^d (1-\lambda_j+z\lambda_j).
                                                                         \tag{4}
$$

The first equality follows by assigning $z$ on $A$
and one off $A$. The last product supplies the polynomial
value at every complex $z$. Thus $n_A$ has the distribution
of a sum of independent Bernoulli variables of means
$\lambda_j$, including the deterministic endpoints.
It follows that $\mathbb E[n_A\mid U]=\tau H_{\mathbf1_A}$
where $\tau=\operatorname{Tr}_{\mathbb C}/2$ on the kernel.
With $\mu(A)=\tau H_{\mathbf1_A}/d$ and $1\le l\le d$,

$$
 \mathbb P(X_1,\ldots,X_l\in A\mid U)
  =\binom dl^{-1}\mathbb E\left[\binom{n_A}l\mid U\right]
  \le\mu(A)^l.                                                       \tag{5}
$$

Indeed the numerator is the elementary symmetric
polynomial of order $l$ in the eigenvalues. Replacing
any two by their mean can only increase it by the
gain in their product times the nonnegative polynomial
of order $l-2$ on the others for $l\ge2$. Averaging
a largest and smallest entry repeatedly drives the
variance to zero. For $l=1$ equality holds.

A second consequence tests collisions of two labels
even if the other $d-2$ are not restricted. Differentiate
the root at $1$ in two independent profile directions.
Using $\partial\log\det M=\operatorname{Tr}(M^{-1}\partial M)$
and differentiating the inverse gives

$$
 d(d-1)\mathbb E[f(X_1)g(X_2)\mid U]
       =(\tau H_f)(\tau H_g)-\tau(H_f H_g).
$$

The factor $d(d-1)$ counts ordered choices of the two
line positions. For nonnegative $f,g$ the subtracted
term is nonnegative by the trace of a product of
nonnegative matrices. Hence, with $d(x,y)$ the
Euclidean torus distance, at every radius $\rho\ge0$,

$$
 \begin{aligned}
 &\mathbb P\!\left(
  \min_{i<j} d(X_i,X_j)\le\rho\mid U\right)\\
 &\qquad\le
 \frac{d^2}{2}\sum_{x\ {\rm physical\ grid}}
      \mu(\{x\})\,\mu(\{y:d(x,y)\le\rho\}).
 \end{aligned}                                                       \tag{6}
$$

Apply the two-position identity with site and ball
indicators, sum and take a union bound. Conversely
for any set $A$ of diameter at most $\rho$,
$\mathbb P(\min_{i<j} d(X_i,X_j)\le\rho\mid U)
\ge (d\mu(A)-1)_+/(d-1)$ by $n_A\le d$ and the
mean in (4). Here the subscript $+$ means positive part.
These estimates can be integrated with (3), with the
conditional right sides kept **inside** the reduced
integral. Uniformity of the averaged marginal does
not yield an estimate of its random square.

[Exact diagnostics](check_overlap_chiral_positions_dec15.py)
test the original centered Berezin polynomial, non-real
paired compressions, ordered weights, count and
collision identities. Identification of a continuum
bilinear, its absolute normalization and constancy
of a separated limit remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
