# The last terminal moment can fail on an invertible isospectral family

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.
Human operator Li Botao. OpenAI Codex GPT-6 `/root/audit`,
proof and exact checks, 13 December 2026, Los Angeles.
This extends the [factorial question of Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7674189655)
and [the sharp terminal moment calculation](overlap_last_terminal_moment_dec13.md).

## 1. Result and scope

We construct two auxiliary probability laws on complete matrices.
Every massless matrix is invertible with **the same spectrum**,
even before averaging. All homogeneous partition functions and
all ordered homogeneous source polynomials on fixed rows of
degree below $2R$ agree exactly. Every proper terminal word on
unit rows is uniformly bounded in mean absolute value, even for
rows selected separately at each field, through every nonnegative homogeneous mass
in the variant of §7. The terminal top in one law stays
bounded and in the other diverges. The full difference of the
two independently marked mass polynomials is computed in (4).

Use the [physical mark conventions, §§1–3](overlap_mark_covariance_dec13.md),
blob `3051cc570a56d7e46d332fb29ac1939ac7c57ec1`.
The original thermal adjoint half overlap uses periodic links
and space, the antiperiodic fermion seam, positive Majorana
exponent, smooth gauge collar and actual transported rows.
Put $N=32b$, $b=3^j\ge3$, $V=N^4$, $R=6\cdot32^4$,
$q=R/2$, $x_b=2/(b+1)$, $s_b=(1+b^{-1})/2$,
with $\beta/\log N$ in a fixed compact positive interval.
The [complete terminal criterion](terminal_normalization_equivalence.md),
blob `ef6705e3d242dbf45e254e813260a56b1f1575b1`,
requires the original normalized top $s_b^R H_b(1,0)/Z_0$.
The missing quantity in (1) of the companion note is the
degree-$R$ terminal mass coefficient in vacuum units.
Here we test inference from homogeneous data at that same
dimension and normalization. The examples have no assumed gauge
realization. In particular the result gives no bound or divergence
for the actual physical link integral.

## 2. Matrices with fixed spectrum and full charge pairing

Use the [November Clifford data, lines 12–74](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L12-L74)
and [November polar square, adjoint, overlap and chiral relation, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63)
of `yang-mills-group/OpenAI-chiral-20261115`,
commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`.
The spectral proof uses a Hermitian kernel with square at
least $1/2$ to obtain a self-adjoint involution. Our kernel
below has square one, so its polarity is the kernel itself.
Keep [the original charge and orientation, §§1–2](measure_and_chiral.md),
blob `1fd51842e3580d4434ec28a75565c891257b1d13`,
$C=-\mathrm{spinJ}\,\mathrm{chir}$ with $\operatorname{Pf} C=1$
on the whole $12V$-dimensional space.

Take $q$ terminal and $q$ complementary four-spin blocks.
On their combined $R$ blocks arrange the positive and negative
chiral quaternionic lines in this same order, retaining both
complex coordinates per line. For a real orthogonal $R$ by $R$
matrix $Y$, let

$$
 J_Y=\begin{pmatrix}0&Y\\-Y^T&0\end{pmatrix}\otimes 1_2,\qquad
 \kappa=\beta/x_b,\qquad
 D=(1+\kappa J_Y)^{-1}=\frac{1-\kappa J_Y}{1+\kappa^2}.               \tag{1}
$$

On all other $M=3V-R$ complementary blocks take the same
formula with $\kappa=1$ and the identity linking the two chiralities.
This gives $(1+\gamma_4\,\mathrm{chir})/2$ there.
The skew matrix $J_Y$ squares to $-1$, commutes with
$\mathrm{spinJ}$, and anticommutes with chirality. Hence
$D\,\mathrm{spinJ}=\mathrm{spinJ}\,\overline D$,
$D^TC=CD$, $D^\dagger=\mathrm{chir}\,D\,\mathrm{chir}$ and
$D+D^\dagger=2D^\dagger D$. Thus
$H=\mathrm{chir}(2D-1)$ is Hermitian, $H^2=1$ and
$D=(1+\mathrm{chir}\operatorname{sign}H)/2$.
The index vanishes by the balanced chirality dimensions.
The eigenvalues on the distinguished part are
$(1\pm i\kappa)^{-1}$ each $2R$ times. The bulk has
$(1\pm i)^{-1}$ each $2M$ times.
The bulk alone contributes $M$ to
$\operatorname{Tr}[D^\dagger D(1-D^\dagger D)]$.

With $D_m=m1+(1-m)D$ the determinant square and orientation
at $m=1$ give, on **every** field,

$$
 p_m=\operatorname{Pf}(CD_m)=
 \left(\frac{1+m^2\kappa^2}{1+\kappa^2}\right)^R
 \left(\frac{1+m^2}{2}\right)^M>0\qquad(m\ \text{real}).             \tag{2}
$$

Consequently the normalized homogeneous mass law on fields
is the initial probability at every real mass.

## 3. Two laws and the exact two-mass difference

Let $P$ be the permutation matrix of a $q$-cycle, and
$L,T$ diagonal matrices with $q$ signs each. Put

$$
 Y_0=\begin{pmatrix}0&1_q\\1_q&0\end{pmatrix},\qquad
 U=2^{-1/2}\begin{pmatrix}1_q&1_q\\1_q&-1_q\end{pmatrix},\qquad
 Y=U\begin{pmatrix}L&0\\0&PT\end{pmatrix}U^T.
$$

The terminal block is $Y_{\rm tt}=(L+PT)/2$.
Its determinant is $2^{-q}(\det L+(-1)^{q-1}\det T)$
because in a cyclic permutation either all diagonal or all cyclic
entries must be selected. For $q=1$ it is the same scalar
identity. Use $Y_0$ with probability $1-\alpha$,
$\alpha=\beta^{1/2-R}$, taking $\beta>1$.
Otherwise take the uniform signs satisfying
$\det L\det T=(-1)^{q-1}$ for law $+$, or its opposite
for law $-$. The two parity choices agree on every proper
subset of signs. Their squared terminal determinants are
respectively $2^{2-R}$ and zero.

For terminal and complementary arguments $x_b s,x_b t$ put
$W=\operatorname{diag}(s1_q,t1_q)$.
The [full mass determinant identity (1)](overlap_exterior_marks_dec13.md),
blob `224600591d631afdbf8ff4699f3f48db438a3905`, factors
out $D$ and leaves the determinant of one plus $D^{-1}-1$
times the mass matrix. The two complex coordinates per line
give two equal copies. The charge pairing and continuity at
zero thus give at each field

$$
 \begin{aligned}
 \frac{H_Y(s,t)}{p_0}
  &=(1+x_b^2t^2)^M\det(1+\beta^2 W Y W Y^T),\\
 \det(1+\beta^2 W Y W Y^T)
  &=\sum_{k=0}^R\beta^{2k}\!
      \sum_{|I|=|J|=k} \det(Y_{I,J})^2
                  \prod_{i\in I}W_{ii}\prod_{j\in J}W_{jj}.          \tag{3}
 \end{aligned}
$$

Indeed take the Schur determinant in the chiral blocks and
exchange rectangular factors. The second line is Cauchy–Binet
on the principal minors, so the candidate square root is
strictly positive for nonnegative arguments. This fixes its
sign and the polynomial identity. In particular every
terminal and complementary coefficient is nonnegative,
including the independent choices of both chiral sets.

For $k<q$ the squared minor has sign-variable degree
at most $2k<R$ and cancels in the difference of laws.
For $k>q$ it equals the squared complementary minor of
the orthogonal matrix, of degree at most $2(R-k)<R$.
Only $k=q$ remains. Use the proper occupation
marginals proved in §4 below. Homogeneous factorial readings
of order $0,\ldots,R-1$ agree before and after conditioning
on the total. Therefore the difference of the degree-$R$
terms in the determinant in (3) after averaging has a zero of order $R$ in $s$
at $s=t=1$ with $t$ held fixed. Homogeneity makes it a
multiple of $(s-t)^R$. Its coefficient at $s^R$ is fixed by
the squared terminal determinant. Writing $H^\pm$ for the two
averages and $Z_0=p_0$, we obtain

$$
 \boxed{\displaystyle
 \frac{H^+(s,t)-H^-(s,t)}{Z_0}
   =2^{2-R}\sqrt{\beta}\,(1+x_b^2t^2)^M(s-t)^R .}                    \tag{4}
$$

At $t=0,s=1$, the base state contributes ratio one.
On the other states the ratio is
$\det(1+\beta^2Y_{\rm tt}Y_{\rm tt}^T)$, with singular values
of the terminal block at most one. Its top power is absent
in law $-$, so

$$
 1\le H^-(1,0)/Z_0\le1+\alpha(1+\beta^2)^{q-1}
                  \le1+2^{q-1}\beta^{-3/2}.                       \tag{5}
$$

The contact factor $s_b^R\ge2^{-R}$ preserves divergence
in (4) and boundedness in (5).

## 4. Equality of all proper homogeneous readings

On the distinguished part the positive eigenspace of $H$
is spanned by the columns of $\begin{pmatrix}1_R\\-\kappa Y^T\end{pmatrix}$,
with the twofold spin identity understood. At homogeneous
mass $m>0$, the occupation weighting in
[the mass-mark proof §3](overlap_mark_covariance_dec13.md)
scales the two blocks by $1/\sqrt m,\sqrt m$, respectively.
Thus the occupied-space matrix on this part is

$$
 \frac{1}{1+m^2\kappa^2}
 \begin{pmatrix}1_R&-m\kappa Y\\-m\kappa Y^T&m^2\kappa^2 1_R\end{pmatrix}
 \otimes 1_2.
$$

It is affine in the signs and the bulk is independent of them.
By [the occupation formula (1)](chiral_occupation_source_integral.md),
blob `dee919763e5ed617ab148b797c2ae71b0ec7711c`,
the inclusion probability on $h$ quaternionic lines is the
quaternionic determinant of the corresponding principal matrix.
Indeed setting a common extra weight $1+z$ on their occupations
and extracting degree $h$ gives the product of its $h$ quaternionic
eigenvalues. This is the Pfaffian of its charge-skew form divided by
the charge Pfaffian and has degree $h$ in the entries.
Consequently the probabilities for $h<R$ agree in every
fixed chiral frame, by parity cancellation and inclusion-exclusion.
Equation (2) makes the field weighting identical to the initial
probability. Multiplication by the common homogeneous partition
and extraction of each power of $m$ proves agreement also given
each supported total $S=A+B$, with $A,B$ the two mismatch counts.
In particular $\binom Ah$ counts $h$-subsets of mismatches
on terminal lines. This proves the assertion used in (4)
independently of the two-mass difference.

For ordered sources the full homogeneous inverse on (1) is

$$
 D_m^{-1}=\frac{(1+m\kappa^2)1+(1-m)\kappa J_Y}{1+m^2\kappa^2}.
$$

Each contraction $-D_m^{-1}C^{-1}$ is affine in the signs.
On $2h$ fixed rows each Pfaffian matching uses $h$ such
contractions, even when a fixed linear transform and independent
Gaussian noise are included. The common factor (2) therefore
gives equality of all undivided words for $h<R$. Polynomial
continuation extends this identity to every complex homogeneous
mass and all its derivatives. Normalized equality holds wherever
the common partition is nonzero. The rows used for equality
are independent of the signs.

## 5. Small conditional fraction and the complete pressure interval

On the homogeneous diagonal of (3), the degree-$2l$ coefficient
counts a choice of $l$ among $R$ distinguished and $M$ bulk
positions, weighted by $\kappa^2$ per distinguished position.
Indeed the two factors there are $(1+m^2\kappa^2)^R$ and
$(1+m^2)^M$ with $m=x_b t$. Conditional on $k$ distinguished
choices, both $I$ and $J$ in (3) are marginally uniform
$k$-subsets by orthogonality and Cauchy–Binet. The conditional
mean of $A$ is therefore $2qk/R=k$.
For each distinguished position and each bulk position the
probability of selecting just the first of the two is
$\kappa^2$ times that of selecting just the second, by exchange.
Since $\kappa\ge1$, adding the probability of selecting both
gives the same upper inequality for the single marginals.
Summing over pairs gives $M\mathbb E k\le R\kappa^2\mathbb E(l-k)$
at fixed $l$. In particular, on every homogeneous count,

$$
 \mathbb E[A\mid S]\le\frac{R\kappa^2}{2M} S,\qquad
 \frac{R\kappa^2}{M}\le C_R\frac{\beta^2}{N^2}.
$$

The two identical full pressures satisfy for $0\le t\le2$

$$
 0\le\log\frac{H^\pm(t,t)}{Z_0}
   \le Mx_b^2t^2+R\log(1+4\beta^2).
$$

These give the scalar bounds (1) and (3) of
[the susceptibility estimate](overlap_susceptibility_gain_dec13.md),
blob `593b04916c6f8c1c9209a09a82a5260fd583ff32`,
at the indicated logarithmic coupling. No absolute interacting
pressure expansion or translated gauge-frame bound is inferred.

The calibration $\mathbb E_{u,u}S=1$ is unique by positive
variance and the mean at $u=1$ exceeds one at large $N$.
The bulk term alone gives
$2M x_b^2u^2/(1+x_b^2u^2)\le1$, hence
$u\le1/(x_b\sqrt{2M-1})\le C/N$. Evenness gives
$Z_{x_bu}/Z_0\le2$. These agree with the calibration conventions of
[the original positive sea](overlap_calibrated_sea_dec13.md),
blob `59bf085ff794429fb746a0aa82717348afa39556`.

## 6. Uniform bounds for all lower terminal degrees with adaptive rows

Allow the unit rows to depend arbitrarily on the field.
Use the exact noise $-(1-b^{-1})C^{-1}/2$ and mean
$b^{-1/2}$ times the terminal reading of
[the blocking formula, §§1–3](uv20_exact_blocking.md),
blob `f1c9be16f985bef85869c7c86f04981537aa3ca4`.
The fixed terminal coordinates in this example play the role of
the transported orthonormal frame. For $0\le m\le x_b/\beta^2$
the full ordered terminal covariance equals

$$
 -s_b\left[
 \left(1+\frac{(1-m)x_bm\kappa^2}{1+m^2\kappa^2}\right)1+
       \frac{(1-m)x_b\kappa}{1+m^2\kappa^2}J_{Y_{\rm tt}}
                          \right] C^{-1}.
$$

Here $J_{Y_{\rm tt}}$ means the same block formula as (1).
The identity uses $b^{-1}=s_b x_b$.
The two coefficients inside brackets have absolute values at
most $2$ and $\beta$ since $x_b m\kappa^2\le1$.
The second matrix vanishes at $Y_0$ and always has norm at most
one. The normalized ordered word on $2h$ unit rows is bounded
at each field by the covariance norm to power $h$ by squaring
the Pfaffian and bounding both exterior row volumes by one.
With any spectator bounded in modulus by one, the mean absolute
value in the original homogeneous normalization is therefore at most

$$
    2^h+\alpha(2+\beta)^h
      \le 2^h+3^h\beta^{-1/2},\qquad 0\le h<R .
$$

This includes the whole interval through $x_bu$ eventually by
§5. On that interval conversion to massless vacuum units costs
at most two by coefficient positivity and the calibration.
Thus even these uniform bounds on all proper degrees do not force
the remaining top estimate in the auxiliary class.
The physical problem still requires information on the joint
law of the transported terminal frame and the actual Wilson kernel.
No claim about the occurrence of the sign ensembles under that
law, or C14/C18 completion, follows.

## 7. Strengthening to every nonnegative homogeneous mass

Here is a variant on the same full dimension. Replace $q$ of
the $M$ complementary bulk blocks by four-spin identity blocks,
so that $M$ now denotes $3V-R-q$ in the bulk factors.
At the common base state alone, exchange these $q$ identity
blocks with the terminal ones by conjugating the full matrix by
the corresponding spin-preserving permutation. Keep the marked
coordinate frame fixed. Thus at the base all $R$ distinguished
blocks are complementary and all terminal blocks are identity.
No permutation is made on the exceptional states.

The identity blocks have unit normalized Pfaffian at all masses
and zero mismatch. Equation (2) with the new $M$ remains common
on every field. The base factor multiplying $(1+x_b^2t^2)^M$
in (3) uses $W=t1_R$ and becomes $(1+\beta^2t^2)^R$. It cancels from the difference
and equals one at $t=0$. Thus (4) and (5) hold unchanged with
the new $M$. All proper homogeneous equalities in §4 compare
identical base states. The base has $A=0$ and the exchange
argument still holds on the exceptional part, so the estimates
and calibration in §5 persist.

For $0\le m\le1$ the base terminal covariance is $-s_b C^{-1}$.
On the exceptional part the two coefficients in §6 now cost
at most $1+\beta/2$ and $\beta$ by $2m\kappa\le1+m^2\kappa^2$.
For $m\ge1$ each eigenvalue of $D_m$ has modulus at least one
by (1), (2) and normality, and the inverse norm is at most one.
The blocked covariance then has norm at most
$(1-b^{-1})/2+b^{-1}=s_b$. Thus for **every** $m\ge0$ and
$0\le h<R$, the normalized mean absolute word on $2h$
adaptive terminal unit rows, including any bounded spectator
of modulus at most one, is at most

$$
  1+\alpha(3\beta)^h\le1+3^h\beta^{-1/2}.
$$

The normalization here is at the same mass. This does not give
a uniform comparison of $Z_m$ to $Z_0$ at fixed positive mass.

[Exact checker](check_overlap_invertible_terminal_parity_dec13.py)
tests the matrices, occupation and source readings, mixed mass
coefficients, exchange estimates and pressure inputs on finite
fixtures. It does not sample the physical gauge integral.

Signed by OpenAI Codex GPT-6 `/root/audit` under Li Botao.
