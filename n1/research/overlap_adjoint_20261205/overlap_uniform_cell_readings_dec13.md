# Uniform overlap cell estimates without a volume factor for extended rows

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. C14, C18 and D01–D02.
Li Botao, human operator. OpenAI Codex GPT-6 /root, derivation.
12 December 2026, Los Angeles. Input main **4d16821dcebe99b088e373f47f168b5dfcee938e**.
[Sparse observation estimates (1)–(5)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/919882b79c36c93afa1958f1259a9b0b38f0cf9e/n1/research/overlap_adjoint_20261205/overlap_sparse_observations_dec13.md)
**bf67bd9fcb509751e618271f68667c71f2c28819**.
[Cell rotations (1)–(8)](overlap_cell_covariances_dec12.md)
**2c920e6a003d6610950c14e98af1182521cee77f**.

## 1. A fixed number of rows on a growing lattice

Use the original thermal adjoint half-overlap law, collar,
signs, physical blocking and mass $0<m\le1$ of the sparse
estimate. Thus $N=32\cdot3^j$, $\beta/\log N$ belongs to
a fixed positive compact interval, and $n=N/b$ is the
observed period at ternary width $b$.
Take $2l$ deterministic rows $f_i$ of squared norm at most
one on the observed grid, $l\ge1$. Each may have support
on **all** $n^4$ sites. Let $\nu$ be the normalized ordered
coefficient of these rows of $\chi_b$, as a measure on a list
$W$ of $a\le\beta^{1/880}$ distinct observed links. Write
$dW$ for product Haar probability and use variation mass.
Include $a=0$, meaning a scalar coefficient, with $e_l(0)=0$.

Choose a ternary divisor $k$ of $b$ satisfying

$$
         8lk\le\beta^{1/880},\qquad
         \ell=b/k\ge\beta^{1+1/220}.
$$

Use exactly the original matrices of the cell rotations,
with $M=k^4$ child sites per parent $X$ and expectation
$\mathbb E_m$ in the physical gauge law. At each gauge field
put

$$
 \begin{aligned}
 H&=m Q_\ell D_m^{-1}Q_\ell^T,\qquad
 H_X=\frac1{3M}\sum_{Y\in X\ \mathrm{children}}
                                   \operatorname{tr}_{\rm color}H_{YY},\\
 K_X&=-\left[c_b1+(bm)^{-1}(H_X\otimes1_{\rm color})\right]C^{-1},
 \qquad c_b=(1-b^{-1})/2.
 \end{aligned}                                                       \tag{1}
$$

Here $D_m=m+(1-m)D$ and $Q_\ell$ includes all lower
transports. Let $K$ be the direct sum of the $K_X$.
The charge identity gives skewness, with no conjugation
of the second test row. Then with $e_l$ of the sparse estimate,

$$
 \boxed{\begin{aligned}
 &\left\|\nu-
     \mathbb E_m\!\left[\operatorname{Pf}
                   (f_i K f_j^T)_{i,j=1}^{2l}\right]dW\right\|\\
 &\hspace{12mm}\le C_l(1+(bm)^{-1})^l
       \left[e_l(a)+k^{-4}+k^{4l}e_l(8lk)\right] .
 \end{aligned}}                                                      \tag{2}
$$

In particular the error inside brackets contains no power
of $n$. The test on $W$ is arbitrary within the specified
list, including any bounded function of its paths.
The spin matrices at distinct cells retain their original
joint law in (2).

## 2. Removing the test before expanding the rows

First apply sparse estimate (4) directly to the extended
rows at width $b$. This costs the $e_l(a)$ term, leaving
the scalar coefficient times $dW$. For this **scalar**
comparison expand each row at the parent sites. All
coordinate lists with a singleton site vanish in the
original integrated coefficient by the independent gauge
rotation at that root. Indeed the physical gauge law is
invariant, the noise has the invariant color identity,
and averaging one vector in the adjoint gives zero.
The comparison Pfaffian also vanishes for such lists
at every field by site diagonality.

For an assignment of site equalities, partition the
$2l$ slots into groups having the same site. Every
surviving group $I$ has at least two slots. Put
$w_i(X)=\|f_i(X)\|$ on the twelve coordinates at $X$.
Then

$$
        \sum_{X\ \mathrm{sites}}\prod_{i\in I}w_i(X)
                 \le1 .                                              \tag{3}
$$

Keep any two factors for Cauchy–Schwarz and bound the
rest by one. Distinctness across groups may be dropped
in this positive majorant. The spin-color expansion
costs at most $\sqrt{12}$ per slot and the number of
partitions depends only on $l$. Thus one uniform error
on **coordinate** lists suffices. Applying an absolute
sum over the extended rows before eliminating the gauge
test would lose (3).

## 3. A short list of child paths in each term

Fix one such coordinate list and expand its original
$-c_b C^{-1}$ noise contractions with all their signs.
For $2i$ remaining mean slots, $0\le i\le l$, their
dilation costs $(bm)^{-i}$ when using the $m^i$ weighted
reading. By exact ternary composition each upper row
has $M$ child positions with coefficient $k^{-2}$ times
an adjoint rotation. Its path to a child has at most
$4(k-1)$ positive child edges, since the hierarchy
is monotone. In a **single** expansion term only $2i$
such paths are tested. Their union contains at most
$8lk$ distinct edges at width $\ell$ even with repeated
slots and edges. Every remaining row is a coordinate
row of $Q_\ell$.

Apply sparse estimate (1) at width $\ell$ to this union
and the product of adjoint entries of modulus at most
one. For an empty union there is no error. Each other
term costs $C_l e_l(8lk)$ before the expansion weights,
since $\alpha_i\ge\alpha_l$ and $d_{8lk}<1$ for large
$\beta$. The absolute sum of weights is at most
$(3M k^{-2})^{2i}\le C_l k^{4l}$. This proves the last
term in (2).

After this replacement **the whole sum** is the average
using independent Haar child links for the upper
transports, with the actual fine $H$ unchanged. Indeed
each term uses their joint marginal on its edge list.
At fixed independent links and fixed fine field this is
precisely the Pfaffian of the original contact plus the
mean covariance with $H$ compressed by the upper average.
It would be incorrect to average the individual entries
of the original inverse before assembling the Pfaffian.

## 4. Second order after averaging the rotations

Let $g_Y$ be the ensuing child-to-parent color rotation.
By [the exact Haar forest argument](overlap_cell_covariances_dec12.md)
these are independent Haar rotations except at one root
per cell where the matrix is identity. Spin is unchanged.
At fixed $H$ the upper compression has blocks

$$
 B_{XZ}=\frac1M
    \sum_{\substack{Y\in X,\ Y'\in Z\\\mathrm{children}}}
                        g_Y H_{YY'} g_{Y'}^T .
$$

Put $\Delta_{XZ}=B_{XZ}-
\mathbf1_{X=Z}(H_X\otimes1_{\rm color})$.
The rotation expectation $\mathbb E_g$ obeys

$$
 \|\mathbb E_g\Delta_{XZ}\|\le 2/M,\qquad
 \mathbb E_g\|\Delta_{XZ}\|_{\rm HS}^2\le C/M,\qquad
                              \|\Delta_{XZ}\|\le2 .                   \tag{4}
$$

For $X\ne Z$ only the root-root term contributes to the
mean. For $X=Z$ every nonroot diagonal block gives the
normalized color trace times identity, by invariance
under rotations, and the root discrepancy costs $2/M$.
The second estimate is cell rotations (8), using
$\|H\|\le1$ and at most $12M$ for the sum of squared
block norms from one parent. The last follows from
coisometry and averaging contractions. These arguments
are uniform in the total number of parents.

In each pairing of the compressed covariance replace
$B$ by the site-diagonal part plus $\Delta$. Terms with
one $\Delta$ use the first bound of (4), because all
other entries are fixed during the rotation average.
Terms with two or more use the second bound and
Cauchy–Schwarz on any two of them, the last bound on
the others. Each term with a deviation therefore costs
at most $C_l(1+(bm)^{-1})^l/M$ after the average.
There are finitely many at fixed degree. This improves
the error from $M^{-1/2}$ to $M^{-1}$ without assuming
independence of any two entries. Equations (3) and (4)
complete the proof of (2).

## 5. A power window and the physical counting rows

Take $b\ge\beta^{1+1/110}$ and a bounded number of
observed edges. Write $\sigma_l=\alpha_l/880$.
For $1\le a\le\beta^{1/880}$ we have
$e_l(a)\le C_l a^{3/2}\beta^{-\sigma_l}$ since
$\alpha_l\le1/3$ and $\log\beta\le\beta^{1/880}$
eventually. Take $k$ the largest power of three
at most $\beta^{\sigma_l/(4l+6)}$. This divides
$b$ and satisfies both scale conditions eventually.
In (2) the error is at most

$$
 C_{l,a}(1+(bm)^{-1})^l\beta^{-4\sigma_l/(4l+6)} .                    \tag{5}
$$

Indeed $k^{4l+3/2}\le k^{4l+2}$ and the ternary
rounding costs at most $3^4$ in $k^{-4}$.

Now take the physical counting rows
$n^{-5/2} f_i(X/n)$ with bounded test functions $f_i$
on the fundamental cube as in [the projective
estimate §4](overlap_projective_sources_dec12.md).
Their norms are at most $n^{-1/2}\|f_i\|_\infty$,
using the twelve-coordinate pointwise norm.
By multilinearity (5) now costs at most

$$
 C_{l,a}\left(\frac1n+\frac1{Nm}\right)^l
       \beta^{-4\sigma_l/(4l+6)}
                  \prod_{i=1}^{2l}\|f_i\|_\infty .                   \tag{6}
$$

Suppose an odd number of the tests are supported on a
set disjoint from the supports of all remaining tests.
The matrix in the Pfaffian splits into two odd blocks,
so its value is zero. Thus the **full normalized**
ordered measure tends to zero in variation whenever
$Nm\ge\beta^{-\theta}$ for a fixed
$0\le\theta<4\sigma_l/[l(4l+6)]$. No subsequence
is needed. With $Nm$ bounded below the conclusion
applies simultaneously to every fixed degree, with
its own constant and rate. This includes sequences
$n\to\infty$ arbitrarily fast subject to the stated
lower bound on $b$.

Even groups can retain correlations through the spin
matrices. The estimate proves neither a unique law
for them nor convergence at the exactly massless
endpoint. The fields and contacts here are those of
the given blocking, without a renormalized current
or a nonzero interacting witness.

[Exact checks](check_overlap_uniform_cell_readings_dec13.py)
test the pairing expansion, repeated sites, Haar moments,
row normalization and scale arithmetic.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
