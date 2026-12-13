# A monotone positive-mass test for every terminal source at fixed resolution

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **2082233b05a2929de465b934b5455ffeccfe7989**.

## 1. Statement

Use the [two mass counts (1)–(4)](overlap_mark_covariance_dec13.md)
**3051cc570a56d7e46d332fb29ac1939ac7c57ec1**
with the [physical susceptibility estimate (1)–(3)](overlap_susceptibility_gain_dec13.md)
**593b04916c6f8c1c9209a09a82a5260fd583ff32**.
The thermal torus has side $N=32b$, $b=3^j$, volume $V=N^4$,
$\beta/\log N$ in a compact positive interval, periodic
space and gauge links, antiperiodic time spin and the
original gauge collar. The terminal rank is $r=12\cdot32^4$.
Keep the transported rows $Q_b$, $R=r/2$, $x_b=2/(b+1)$ and
$s_b=(1+b^{-1})/2$. The undivided terminal and complementary
mass polynomial is $H_b(s,t)$, with respective masses
$x_b s,x_b t$. Its two counts are $A,B$ with $A\le R$
and $A+B$ even. All expectations below include the gauge
mixture. No fermion or gauge variable is fixed.

Choose any $0<\lambda\le1/(4R)$, possibly changing with
the cutoff. For each $0\le s\le1$ solve the single equation

$$
                  \mathbb E_{s,t_\lambda(s)} B=\lambda .            \tag{1}
$$

For all sufficiently large $N$ the solution is unique in
$(0,1)$, simultaneously for all these choices. The function

$$
          a(s)=\mathbb E_{s,t_\lambda(s)} A
$$

is continuous, zero at zero and strictly increasing.
Use $\sigma=1$ if $a(1)\le1$, and otherwise take the
unique $\sigma$ with $a(\sigma)=1$. Then

$$
 \boxed{\displaystyle
    \frac3{8}\,\sigma^{-2}
     \ \le\ \frac{\int T_b\,d\mu_\beta}{s_b^{r/2} Z_0}
     =\frac{H_b(1,0)}{Z_0}
     \ \le\ \frac2{1-\lambda}\,\sigma^{-R}.}                         \tag{2}
$$

Consequently the [complete terminal algebra criterion](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**
holds if and only if $\inf_N\sigma>0$ on the large-cutoff
sequence. It is equivalent to the existence of a fixed
$s_*>0$, at most one, with $a(s_*)\le1$ eventually.
The finitely many earlier cutoffs have positive vacuum
and finite unnormalized coefficients. The factor
$s_b^{r/2}$ stays between $2^{-r/2}$ and one.

At a supplied $s>0$ the test needs only homogeneous
physical massive laws. For $t>0$ put $y=s/t$. Then for
$F=A,B$ use the exact positive reweighting

$$
            \mathbb E_{s,t} F =
        \frac{\mathbb E_{t,t}(F y^A)}{\mathbb E_{t,t}(y^A)}.          \tag{3}
$$

These are expectations at actual common mass $x_b t$
with a polynomial in $y$ of degree at most $R$. No
probability of zero total count, massless normalization,
or covariance integral is needed to define $\sigma$.
The reweighting may be large. This is a criterion, not
a claim of uniform sampling cost.

## 2. The complement cannot lose the extensive mass response

Let $n=12V$ be the full complex dimension and $P=Q_b^TQ_b$.
For $s,t>0$, $s,t\le1$, define the full mass matrix
$W=x_b[sP+t(1-P)]$ and write $m=x_b t$. At fixed links
use the fine matrices

$$
 Z=D+(1-D)W,\qquad
 K=Z^{-1}(1-D),\qquad L=W^{1/2}K W^{1/2}.
$$

Here $Z$ denotes a matrix only in this section. It is
invertible, since $\det Z=H_U(s,t)^2$ by the original
mass formula, and nonnegative coefficients give
$H_U(s,t)\ge p(x_b\min(s,t)1)>0$ by the full quartet
factorization. By the overlap circle and normality,

$$
  Z(K+K^\dagger)Z^\dagger
      =(1-D)Z^\dagger+Z(1-D)^\dagger=2(1-D)W(1-D)^\dagger .
$$

Consequently $\operatorname{Re}L=LL^\dagger\ge0$.
The fixed-field mean of $B$ by the determinant derivative is
$\frac12\operatorname{Tr}[(1-P)\operatorname{Re}L]$.
On the complementary compression $L$ equals the compression
of $mK$. Compared to uniform mass $m$ the latter matrix
changes by rank at most $r$, since the change in $Z$ has
rank at most $r$. Its Hermitian part changes by rank at
most $2r$. On a subspace of codimension at most $3r$ in the
full space, contained in $\ker P$, the two Hermitian forms
therefore agree. At uniform mass the Hermitian matrix is

$$
 \frac{m^2(1-D^\dagger D)}{D^\dagger D+m^2(1-D^\dagger D)}
             \ge m^2 D^\dagger D(1-D^\dagger D).
$$

The [full Wilson-stencil trace in the bulk estimate (2)](massive_vacuum_bulk.md)
**4edc8e693b09c4f71a071c1a8e5c1aa959319a42**
gives $\operatorname{Tr}D^\dagger D(1-D^\dagger D)\ge n/128$
on every admitted field. The positive matrix in this trace
has norm at most $1/4$. Taking the trace on the common
subspace and using positivity on the rest of $\ker P$,
we obtain, also after gauge integration,

$$
 \mathbb E_{s,t} B\ \ge\
       \frac{m^2}{2}\left(\frac n{128}-\frac{3r}{4}\right)
          \ge\frac{n x_b^2 t^2}{512}\qquad (n\ge192r).              \tag{4}
$$

At $s=0$ pass to the limit in the integrated polynomials.
The pointwise bound before division also extends, by
multiplying through by $H_U(s,t)$ first. Integrating (4)
in $dt/t$ from zero gives

$$
  H_b(s,t)\ge H_b(s,0)\exp(n x_b^2 t^2/1024).
$$

Thus at $t=1$ the probability of $B=0$ is exponentially
small in $N^2$, uniformly over $s$, even in the presence
of the terminal marks. This argument uses the centered
physical mass everywhere on the complement.

## 3. Inverting the complementary mean

By coefficient positivity the mean of $B$ is zero at
$t=0$. At $t=1$, (4) exceeds one for large $N$. The
variance is its logarithmic derivative. The massless
coefficient gives positive probability at $B=0$ and
(4) forces positive probability at $B>0$. Thus the
derivative is strictly positive for $t>0$ and (1) has
a continuous solution, differentiable at positive $s$.
For an explicit location, if $0<t\le1/2$ then for every
integer $k\ge1$ one has $k t^k\le t$. Use positivity and
$H_b(s,t)\ge Z_0$ to get $\mathbb E_{s,t}B\le t Z_{x_b}/Z_0$.
By (4) the solution is below $1/2$ eventually. Hence

$$
 \boxed{\displaystyle
       \lambda Z_0/Z_{x_b}
           \le t_\lambda(s)\le\frac{\sqrt{512\lambda/n}}{x_b}.}      \tag{5}
$$

For fixed $\lambda$ the left bound can be as weak as
$\lambda\exp(-CV\beta^{-221/220})$ by the known pressure
estimate. The upper bound tends to zero.

Implicit differentiation of (1), with covariance and
variance taken at the same $(s,t_\lambda(s))$, yields

$$
 \begin{aligned}
 \frac{d\log t_\lambda(s)}{d\log s}
    &=-\frac{\operatorname{Cov}(A,B)}{\operatorname{Var}B},\\
 s a'(s)
    &=\operatorname{Var}A-
                    \frac{\operatorname{Cov}(A,B)^2}{\operatorname{Var}B}>0 .
 \end{aligned}                                                       \tag{6}
$$

For the strict inequality, the support contains $(0,0)$
and $(0,k)$ for some $k>0$ by (4) at $s=0$. The term
$(2,0)$ has positive weight by the [free thermal terminal
estimate (2)](overlap_terminal_aliases_dec13.md)
**02b0d415729e337beb8797db8ba1a182a139bbda**.
Indeed its coefficient is strictly positive at identity
links and hence on an open positive-weight neighborhood
by continuity. These three points are noncollinear and
retain positive weight at every $s,t>0$. This proves
positive definiteness of the full covariance matrix.
Also $|\operatorname{Cov}(A,B)|\le R\lambda$ since
both $\mathbb E AB$ and $\mathbb E A\,\mathbb E B$
belong to $[0,R\lambda]$. Integrality gives
$\operatorname{Var}B\ge\lambda(1-\lambda)$, so the
absolute first derivative in (6) is at most $R/(1-\lambda)$.

## 4. Proof of the terminal test

At $s=\sigma$ one has $\mathbb E(A+B)\le1+\lambda$.
Since the first nonzero total degree is at least two,

$$
 \frac{Z_0}{H_b(\sigma,t_\lambda(\sigma))}
        =\Pr(A+B=0)\ge(1-\lambda)/2 .
$$

Every monomial at $t=0$ has terminal degree at most
$R$. Consequently $H_b(1,0)\le\sigma^{-R}H_b(\sigma,0)$,
which proves the right side of (2).

At any $s$, $\Pr(B>0)\le\lambda$. The conditional law
given $B=0$ is exactly the one at $(s,0)$.
In particular the full joint probability at the
selected positive masses differs from that endpoint
by at most $2\lambda$ in variation mass, uniformly in
all gauge spectators of modulus at most one. At
$\sigma<1$ one has

$$
  1=a(\sigma)\le \mathbb E_{\sigma,0} A+R\lambda,
          \qquad \mathbb E_{\sigma,0} A\ge3/4 .
$$

For $\sigma^2<3/8$ and even $k\ge2$, $k\sigma^k\le
2\sigma^2$, since the ratio of successive even terms
is at most $2\sigma^2<1$. Use this in the numerator of the conditional
mean and $H_b(\sigma,0)\ge Z_0$ in the denominator to get

$$
           3/4\le2\sigma^2\left(\frac{H_b(1,0)}{Z_0}-1\right).
$$

For $\sigma^2\ge3/8$ use $H_b(1,0)\ge Z_0$.
This completes (2).

## 5. Separation from comparable masses

If $\sigma<1$, put $y=\sigma/t_\lambda(\sigma)$.
The [conditional fraction (1)](overlap_susceptibility_gain_dec13.md)
gives $\mathbb E_{s,t} A\le C\delta\max(1,(s/t)^R)
\mathbb E_{s,t}(A+B)$ with $\delta=32^4\beta^{-1/220}(\log\beta)^4$.
Indeed at each homogeneous count the tilt by $y^A$
increases its conditional mean by a factor at most $y^R$
for $y\ge1$. For $0<y<1$ it can only decrease the mean
by monotonicity in the tilt. Average with the actual
tilted count probabilities. Hence

$$
               y\ge[C\delta(1+\lambda)]^{-1/R}
$$

eventually. At $\sigma=1$ the upper bound in (5) already
gives a ratio at least a constant times $N$. Thus the test
necessarily goes outside fixed-ratio rays as the cutoff
increases.

[Finite checks](check_overlap_fixed_complement_dec13.py)
test the rank loss, calibration derivative and bounds.
An actual lower bound for $\sigma$ independent of $N$
is still needed. This result involves no prescribed
terminal link values.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
