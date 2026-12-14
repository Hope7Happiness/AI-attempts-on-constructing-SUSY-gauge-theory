# A calibrated low-count test for every ordinary overlap degree

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **09354408b49420a6b1d13068710a6fbe1dc2d909**.

## 1. The physical probabilities

Take the complete thermal adjoint half overlap $D$
of [calibrated exterior §§1, 3](overlap_calibrated_exterior_dec13.md)
**0995b475999c7faa26da00d58d04d410007c9787**.
Use $N=32\cdot3^i$, $V=N^4$, periodic links and
spatial spin, antiperiodic time, smooth gauge collar
$d\mu_\beta$, positive Majorana exponent and the
original auxiliary division. Take $\beta/\log N$
in a compact positive interval, $N$ sufficiently
large. Write $p_m=\operatorname{Pf}(C[D+m(1-D)])$
for charge $C$ and $Z_m=\int p_m\,d\mu_\beta$.
Use the same single positive mass $m_0$ for all
orders and widths. At its gauge law
$p_{m_0}\,d\mu_\beta/Z_{m_0}$ mark the quartets
independently conditional on the links $U$, with
probabilities

$$
                \frac{m_0^2(1-v_i)}{v_i+m_0^2(1-v_i)} ,
$$

where $v_i$ is the squared singular value of one
quartet. All $3V$ quartets participate. The mean
mark count is $1/2$, $1\le Z_{m_0}/Z_0\le2$ and
$0<V m_0^2\le C$. Write $\mathbb E$ and $\Pr$ for
this joint law. Use

$$
 h=\beta^{-1/2},\quad q=(\log\beta)/\sqrt\beta,\quad
 \sigma=1/[\beta(\log\beta)^2],\quad
 \lambda=V\alpha_N m_0^2 ,
$$

where $\alpha_N$ is the free sum of massless
quartet odds per volume, $0<c\le\alpha_N\le C$.
Let $l$ be the number of low marks, $v_i\le h^2$,
and $H$ the number of high marks, $v_i>h^2$.
Use only $d_j(U)=\Pr(l=j\mid U)$ in the test below.
Every zero is a forced low mark.

With any ternary width $1\le b\le N/32$ and any
nonempty fixed choice of tested sites as in
[ordinary degrees §§1–3](overlap_ordinary_degrees_dec13.md)
**267cf8fcbc8ae51faf3076381eb5244caede2cf7**, take the corresponding
transported rows $Q$, their number $2R$,
$s_b=(1+b^{-1})/2$, $x_b=2/(b+1)$ and $u=m_0/x_b$.
Here the site set may vary deterministically with
the cutoff. Use the [fixed count acceptance](overlap_fixed_count_dec13.md)
**e9868bca41f937c14a7317deae9205b652da52f6**
on these rows. In detail, $p_{2j,h}$ is the coefficient
of $m^{2j}$ in the product

$$
 \prod_{v_i>h^2,\ {\rm quartets}}v_i
 \prod_{v_i\le h^2,\ {\rm quartets}}
                          [v_i+m^2(1-v_i)] .
$$

For $p^Q_{2j,h}$ replace the homogeneous argument
on $D\Pi_h+(1-\Pi_h)$ by $mQ^TQ$ in the doubled mass
polynomial, keeping the high product. Here $\Pi_h$
is the spectral projection of $|D|$ through $h$.
Put $Y_0=1$, and $Y_j=p^Q_{2j,h}/p_{2j,h}$ for $j>0$,
taken as zero at a zero denominator. By
[massless visibility (4)](overlap_massless_visibility_dec13.md)
**ca086e01f04d37a84e73e96fae2f9d41ccf9fd98**
the purely algebraic bounds $0\le Y_j\le1$ apply
to every such compression. Put

$$
                    z_j=u^{-2j}Y_j d_j,\qquad 0\le j\le R/2 .
$$

The estimate below drops the high count entirely.
The common denominator $\Pr(l=0)$
is at least $1/2$ by calibration.

## 2. A uniform estimate even after the large change of mass

Use the ordinary massless source $F$ with contact
Gaussian $G$ and its low version $F_h$ from ordinary
degrees, all in original units. Put
$N_a(F)=\|[F]_{2a}\|_1/(s_b^a\sqrt{\binom R a})$
with the Hilbert coefficient norm on the indicated
degree and $\mathcal N_a(F)=Z_0^{-1}\int N_a(F)\,d\mu_\beta$.
Take $0\le a\le R$ with

$$
               a\le V/[\beta(\log\beta)^4].
$$

This includes all orders for $b\ge 2\beta^{1/4}\log\beta$.
Define $D_j(a)=\binom a j/\binom R j$ for $0\le j\le R$,
zero at $j>a$, and put

$$
    B_a(z)=\left(
      \sum_{\substack{0\le j,k\le R/2\\{\rm low\ mark\ counts}}}
          D_{j+k}(a)z_j z_k\right)^{1/2}.
$$

Then

$$
 \boxed{\displaystyle
 \left|\log\frac{\mathcal N_a(F)\Pr(l=0)}{\mathbb E B_a(z)}\right|
       \le a\log(1+x_b/h)+C\lambda q^2 .}                            \tag{1}
$$

Thus at $a x_b/h\to0$ the logarithmic error tends
to zero, even if the number of observed sites grows.
The cost of replacing the high probability by its
free value is independent of $a$. In particular no
factor $u^{-2a}$ multiplies the error term.

To prove this put $f(U)=\Pr(H=0\mid U)$. Conditional
independence gives the fieldwise **undivided** identities

$$
  x_b^{2j} p^Q_{2j,h}=p_{m_0} f z_j,\qquad
                       p_0=p_{m_0} f d_0 .                           \tag{2}
$$

At zero denominators the identities hold by positivity.
The same $f$ occurs in every entry. By ordinary degrees (1),

$$
              \mathcal N_a(F_h)
                      =\frac{\mathbb E(f B_a(z))}{\mathbb E(f d_0)} .
                                                                         \tag{3}
$$

A bound in total variation for the unweighted count
law alone cannot control $B_a(z)$ when $u$ is small.

On the event of [threshold erasure §§2–3](overlap_threshold_erasure_dec13.md)
**8cbc9b166efa367fa3b6457ab8f4e26425ef2850**
the high odds $w_i=(1-v_i)/v_i$ have sum within
$C V q^2$ of $V\alpha_N$ and sum of squares at most
$CV(\log\beta)^2$. Hence

$$
 \left|\log f+\lambda\right|
 =\left|\lambda-\sum_{i\ {\rm high\ quartets}}
                       \log(1+m_0^2 w_i)\right|
 \le C\lambda q^2 .
$$

Use $0\le y-\log(1+y)\le y^2/2$ and $V m_0^2\le C$.
At all fields $0\le-\log f\le3\beta V m_0^2\le C\beta\lambda$,
so $|f-e^{-\lambda}|\le C\beta\lambda$.

For the common exceptional set $\mathcal B$ use
$\Pr_{\beta^{-1}}(\mathcal B)\le e^{-V\sigma}$
under the homogeneous positive gauge law at mass
$\beta^{-1}$. By [coefficient laws (3)](overlap_coefficient_laws_dec13.md)
**cfe0608166ac0852715f81b19fdab8077ea3b58b**
and the free odds bound,

$$
    \log(Z_{\beta^{-1}}/Z_0)
         \le C V(\beta^{-2}+\beta^{-221/220})=o(V\sigma).
$$

Indeed the free log increment is at most
$V\alpha_N\beta^{-2}$, and the first pressure correction
is Lipschitz with prefactor $V/\beta$. By positivity,
$B_a(z)\le\sum_{0\le j\le\min(a,R/2),\ {\rm low\ counts}}z_j$.
For each $j$ the coefficient $p^Q_{2j,h}$ is at most
the unrestricted homogeneous $p_{2j}$. Using (2)
and $x_b\le1$, we get the single comparison

$$
        p_{m_0} B_a(z)\le
              e^{C\beta\lambda}\beta^{2a} p_{\beta^{-1}} .
$$

Every term uses a distinct homogeneous coefficient.
Since $2a\log\beta=o(V\sigma)$ uniformly,
$\mathbb E[B_a(z)\mathbf1_{\mathcal B}]\le e^{-V\sigma/2}$.
This step pays for the rare fields **after** multiplication
by the original mass factors, also at the largest $a$.

For $T=B_a(z)$ or $d_0$ we have $\mathbb E T\ge1/2$
because $B_a(z)\ge d_0$. Therefore

$$
   |\mathbb E(f T)-e^{-\lambda}\mathbb E T|
       \le C\lambda q^2\mathbb E T+C\beta\lambda e^{-V\sigma/2}
       \le C'\lambda q^2\mathbb E T .
$$

Use bounded $\lambda$ in (3), then apply the two
directions of ordinary degrees (4). This proves (1).
The relative errors for the low gauge laws in (3)
hold also in total variation after the two separate
normalizations. Indeed the absolute difference can
be put inside each of the last expectations by
the identical estimates.

## 3. Actual massless criterion at period 32

Take $b=N/32$ and all sites, so $R=6\cdot32^4$
is fixed. At $a=R$ the function $B_R(z)$ is the
sum of all $z_j$. Also
$\mathcal N_R(F)=H_b(1,0)/Z_0$ for the original
terminal scalar polynomial at mass $x_b$, with
the actual top including $s_b^R$. Consequently
[terminal normalization equivalence](terminal_normalization_equivalence.md)
**ef6705e3d242dbf45e254e813260a56b1f1575b1**
and (1) give the following necessary and sufficient
test for uniform boundedness of the full terminal
algebra with bounded gauge spectators in the
massless vacuum units,

$$
 \boxed{\displaystyle
 \mathbb E[Y_j\mathbf1_{\{l=j\}}]\le C_j u^{2j}
           \qquad(1\le j\le 3\cdot32^4).}                            \tag{4}
$$

Here $\mathbb E[Y_j\mathbf1_{\{l=j\}}]=\mathbb E(Y_j d_j)$.
The same left sides divided by $u^{2j}$ must all
tend to zero for convergence to the pure contact
in integrated absolute error. Indeed the sum of
the positive-order terms in (1) must then tend to
zero by the top reading. Conversely if they vanish,
$\mathcal N_R(F)\to1$. At each field this top
quantity before integration is $p(x_b Q^T Q)$.
The nonnegative expansion of ordinary degrees (2)
gives convergence at every degree by Cauchy–Schwarz
and fixed rank. This also bounds all measurable unit
dual tests.

In fact at every fixed degree $2a$, $a\ge1$,
the exact low test for boundedness or convergence
of the contact error is the corresponding property
of the expectation of

$$
 \begin{aligned}
 &\sqrt{\frac{a(R-a)}{R(R-1)}z_0z_1}
   +\sum_{\substack{1\le j\le d\\{\rm low\ mark\ counts}}}
                             (a/R)^j z_j\\
 &\hspace{5mm}
   +\mathbf1_{\{a\ {\rm odd},\ a\ge3\}}
                           (a/R)^{a/2}\sqrt{z_d z_{d+1}},
               \qquad d=\lfloor a/2\rfloor .
 \end{aligned}                                                       \tag{5}
$$

Use ordinary degrees (3) on $F_h$ and pull out the
common factor $p_{m_0} f$ in (2). For the expectation
of (5) the same exceptional estimate applies since
each square root is bounded by half the sum of
its inputs. Thus $f$ may be removed with a bounded
multiplicative cost and an additive error tending
to zero, even if the expectation tends to zero.
Return to $F$ by ordinary degrees (4). The two
probabilities in any mixed product in (5) are
conditional probabilities at the **same** links.

## 4. A uniform gain relative to the actual low probabilities

Let $\eta=\beta^{-1/220}$, $r_b=\lceil V\eta/b\rceil$.
For any fixed $0<\epsilon<4$ we have, simultaneously
for $1\le j\le\min(R/2,N^{4-\epsilon}/4)$,

$$
 \boxed{\displaystyle
       \mathbb E[Y_j\mathbf1_{\{l=j\}}]
          \le \frac{C_\epsilon n^4\eta}{j}\Pr(l=j)+e^{-r_b},}         \tag{6}
$$

where here $b=N/32$, $n=32$. The same estimate
holds for the corresponding low acceptance at
every ternary width $b'\le b$ with $n=N/b'$
and any subset of that grid, with $R$ chosen for
that subset and the same $r_b$ from the largest width.

Indeed by massless visibility (4),
$Y_j\le\operatorname{Tr}(A_{j,h} Q^TQ)$ with
$A_{j,h}$ independent of the tested origin, positive
of trace at most one and bounded by $(4j)^{-1}1$
by exterior marks (8). Enlarge $Q$ to the full
grid. In the expectation weighted by $d_j$ use
signed translation covariance to replace this grid
projection by its average $\overline P_{b'}$ over
all fine origins. Both $d_j$ and the gauge law
are translation invariant. Thus at fixed links
after averaging, the trace is bounded by one
and by $(4j)^{-1}\operatorname{Tr}_{4j}\overline P_{b'}$,
where the latter trace sums the largest $4j$
eigenvalues. By [volume rank (1)](overlap_volume_rank_dec13.md)
**55884609990dfe3dfe62478a9a47fd568ad95941**
under the actual calibrated law, the moment norm
of this sum at order $r_b$ is at most
$C_\epsilon n^4\eta$. Markov at the natural
exponential base times that bound gives (6).

One can keep a single exceptional event. For an integer $1\le k\le\min(R/2,N^{4-\epsilon}/4)$,

$$
   \mathbb E[l Y_l\mathbf1_{\{1\le l\le k\}}]
        \le C_\epsilon n^4\eta\Pr(1\le l\le k)
                                      + k e^{-r_b}.
$$

Use $\operatorname{Tr}_{4k}$ once, and on the bad
event use $l\le k$. Omitting the factor $l$ on the left keeps the
same main term and reduces the exceptional bound
to $e^{-r_b}$. Neither the power of $\eta$
nor this exceptional probability proves (4).
In particular the calibration only gives
$u\le C/N$ and may be much smaller.

[Exact checks](check_overlap_calibrated_low_counts_dec13.py)
test independent high erasure before and after
reweighting, zero modes, the full triangular array
of measured degrees, and the common trace bound.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
