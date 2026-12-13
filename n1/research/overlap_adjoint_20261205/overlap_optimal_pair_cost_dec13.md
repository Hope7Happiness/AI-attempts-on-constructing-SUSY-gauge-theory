# The calibrated terminal argument determines the optimal source bound per pair

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **9f54d94d48165dce1e401854e8ceed08beee650b**.

## 1. Simultaneous control on a critical mass interval

Use the [terminal disk (1)–(4)](overlap_zero_centered_disk_dec13.md)
**b46233a76f1928e085a4d9e824a73237405caea2**
for the original thermal adjoint half overlap $D$, positive
Majorana exponent, full smooth gauge weight $d\mu_\beta$,
periodic space and links, antiperiodic gluino time.
Thus $N=32b$, $b=3^j\ge3$, $\beta/\log N$ in a compact
positive interval, $r=12\cdot32^4$, $R=r/2$,
$x_b=2/(b+1)$ and $s_b=(1+b^{-1})/2$.
Keep the same terminal coisometry $Q_b$, vacuum $p_z$
at mass $z$, partition $Z_z$ and undivided words $F_z$
with all contacts. Let $H_U(s,t)$ be the positive-coefficient
polynomial in terminal and complementary masses $x_b s,x_b t$
at the links $U$. Write $H_b$ for its gauge integral.
The counts $A,B$ are the exponents of $s,t$ under the
corresponding tilted gauge and monomial law. We use $A\le R$
and evenness of $A+B$.

Take the [homogeneous calibration (1)–(4)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**
at mass $m_0=x_b u$, so $\mathbb E_{u,u}(A+B)=1$.
For $0<\lambda\le1/(4R)$ take the [complementary calibration
(1)–(6)](overlap_fixed_complement_dec13.md)
**1adbec367f964786ffc487a36fb5c5c07582f67e**.
Thus $\mathbb E_{s,t_\lambda(s)} B=\lambda$.
Use $\sigma$ where $\mathbb E_{s,t_\lambda(s)} A=1$, or
$\sigma=1$ if that value is not reached on $[0,1]$.
For all sufficiently large $N$ put $d=x_b t_\lambda(\sigma)$.
Then, uniformly also in $\lambda$,

$$
  \boxed{\displaystyle
  0<t_\lambda(\sigma)<u<\sigma,\qquad
    \frac{\sigma}{u}\ge c_r\delta^{-1/R},\qquad
      \delta=32^4\beta^{-1/220}(\log\beta)^4 .}                      \tag{1}
$$

For any complex mass with $Z_z\ne0$ let

$$
   M_h(z)=\int\sup_{2h\ {\rm rows}}
               \left|\frac{F_z(U)}{Z_z}\right|d\mu_\beta(U),
   \qquad M(z)=\max\left(1,\max_{1\le h\le R}M_h(z)^{1/h}\right).
$$

These are ordered unit terminal rows, allowed to depend
measurably on the full link field. Thus $M(z)$ is the least
number at least one bounding the nonempty integrated
absolute norms by its $h$th power at degree $2h$.
For positive real $m$ include also the endpoint $m=0$.
With constants independent of the cutoff and $\lambda$,

$$
 \boxed{\begin{aligned}
      M(m)&\ge c_r/\sigma &&(0\le m\le m_0),\\
      M(m)&\le C_r/\sigma &&(0\le m\le d),\\
      Z_z&\ne0,\qquad M(z)\le C_r/\sigma &&(|z|\le d/2).
 \end{aligned}}                                                       \tag{2}
$$

In particular the physical positive-mass point $m=d$
and the original massless endpoint give equivalent
optimal bounds per pair, even along sequences where
those bounds diverge. The ratio of the two is bounded
above and below by positive constants. The individual
degrees attaining the maximum can differ.

## 2. Locating the complementary mass

The homogeneous calibration gives $u\le64/N$,
$Z_0\le H_b(u,u)\le2Z_0$ and
$\mathbb E_{u,u} A\le C_r\delta$. Hence
$\mathbb E_{u,u} B\ge1-C_r\delta>\lambda$ eventually,
and $t_\lambda(u)<u$. By nonnegative coefficients,

$$
   \mathbb E_{u,t_\lambda(u)} A
     \le \frac{H_b(u,u)}{Z_0}\mathbb E_{u,u} A
     \le 2 C_r\delta<1.
$$

By strict monotonicity along the fixed complementary
mean, $\sigma>u$. At $(\sigma,t_\lambda(\sigma))$
the mean total is at most $1+\lambda$. The only point
with zero total is $(A,B)=(0,0)$ and the next total is
at least two. Consequently

$$
    H_b(\sigma,t_\lambda(\sigma))\le\frac{2Z_0}{1-\lambda}.           \tag{3}
$$

If $t_\lambda(\sigma)\ge u$, the unnormalized first
moment of $B$ at this point would give

$$
    \frac{2\lambda Z_0}{1-\lambda}
       \ge \lambda H_b(\sigma,t_\lambda(\sigma))
       \ge H_b(u,u)\mathbb E_{u,u} B
       \ge(1-C_r\delta)Z_0,
$$

impossible since $R\ge2$ and $\lambda\le1/(4R)$.
This proves $d<m_0$. For $\sigma<1$ the first
moment of $A$ now gives
$1\le2 C_r\delta(\sigma/u)^R$ by comparing every
monomial to $(u,u)$. At $\sigma=1$ use $1/u\ge N/64$
and $\beta$ comparable to $\log N$. This proves (1).

The disk estimate (1) of the first proof now applies
with $s=\sigma$ and $t=t_\lambda(\sigma)$, since
$t_\lambda(\sigma)/\sigma\le u/\sigma\to0$. By (3),

$$
 \int\sup_{|z|\le d}\sup_{2h\ {\rm rows}}|F_z|\,d\mu_\beta
                 \le(2/\sigma)^h\frac{2 Z_0}{1-\lambda}.             \tag{4}
$$

The real denominator is at least $Z_0$. For $|z|\le d/2$
use $|Z_z-Z_0|\le Z_0/4$ by evenness and the homogeneous
calibration. This gives both upper bounds of (2).
It also gives for every integer $k\ge0$ and nonempty
degree, with fixed rows in all mass derivatives,

$$
  \int\sup_{2h\ {\rm rows}}
       \left|\left.\partial_z^k(F_z/Z_z)\right|_{z=0}\right|d\mu_\beta
        \le k!(2/d)^k(C_r/\sigma)^h ,
$$

by Cauchy's formula since (4) includes the supremum
over the entire disk.

## 3. Reconstructing the positive mass tilt from the original word array

Take $0<m\le m_0$, $w=m/x_b$ and use
$B_m=Q_b(1-D)D_m^{-1}Q_b^T$ for the compressed
contact-subtracted response with $D_m=D+m(1-D)$.
The vacuum is positive at each field. For any scalar
$y$ the mass identity in the first proof gives

$$
 \frac{H_U(w+y,w)}{p_m}
   =\frac{\operatorname{Pf}[(1+x_b y B_m)C^{-1}]}
          {\operatorname{Pf}(C^{-1})} .
$$

Indeed the squares agree by the determinant identity,
and both polynomials equal one at zero. Here $C$ is
the terminal charge and $|\operatorname{Pf}(C^{-1})|=1$.
The full ordered covariance on the terminal coordinates
is $\Sigma_m=-s_b[1+(1-m)x_b B_m]C^{-1}$. Thus

$$
     (1+x_b y B_m)C^{-1}
          =\left(1-\frac{y}{1-m}\right)C^{-1}
                       -\frac{y}{s_b(1-m)}\Sigma_m.                 \tag{5}
$$

Expand the numerator on even coordinate subsets,
retaining the permutation sign of moving each subset
to the front. The product of $p_m$ and the Pfaffian
of $\Sigma_m$ on that subset is its original word.
The complementary charge minor has modulus at most
one by unitarity. At $y=\sigma\le1$, $m\le m_0\le1/2$
eventually, the first prefactor in (5) has modulus
at most one and the second at most $4\sigma$.
This proves

$$
  H_U(w+\sigma,w)
      \le p_m+
          \sum_{\substack{1\le h\le R\\{\rm terminal\ pairs}}}
             {r\choose 2h}(4\sigma)^h\sup_{2h\ {\rm rows}}|F_m|.
                                                                         \tag{6}
$$

Each undivided word is continuous at zero. The bound
also holds there by applying continuity first to the
finite coordinate expansion. This includes fields where
the vacuum vanishes and the full top need not vanish.

For $\sigma<1$, the mean of $A$ at the calibrated pair
is one. Since $A\le R$ and $\Pr(B>0)\le\lambda$,
the probability of $A>0,B=0$ there is at least
$1/R-\lambda\ge3/(4R)$. In particular

$$
   H_b(\sigma,0)-Z_0
         \ge\frac3{4R}H_b(\sigma,t_\lambda(\sigma))
         \ge\frac{3Z_0}{4R}.
$$

By coefficient positivity,
$H_b(w+\sigma,w)-Z_m\ge H_b(\sigma,0)-Z_0$,
using just the term of highest $\sigma$ degree from
each nonconstant pure terminal monomial. Integrate
(6), subtract $Z_m$ and divide by $Z_m\le2Z_0$.
Then

$$
 \frac3{8R}\le
      \sum_{\substack{1\le h\le R\\{\rm terminal\ pairs}}}
                  {r\choose2h}(4\sigma M(m))^h .
$$

If $4\sigma M(m)\le1$, the last sum is at most
$2^r4\sigma M(m)$. Otherwise the lower bound is
immediate. Thus $M(m)\ge3/(32R\,2^r\sigma)$.
At $\sigma=1$ use $M(m)\ge1$. This proves (2)
including both interval endpoints.

The comparison does not lose the first power of
$\sigma$ when the largest contribution comes from
a high source degree. In contrast, using only the
lower bound $H_b(1,0)/Z_0\ge3/(8\sigma^2)$ and taking
the $R$th root would give just a power $2/R$.

[Exact checks](check_overlap_optimal_pair_cost_dec13.py)
test both calibrations, the full contact expansion,
the positive difference and the two directions of (2).
No uniform lower bound on $\sigma$ is assumed or proved.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
