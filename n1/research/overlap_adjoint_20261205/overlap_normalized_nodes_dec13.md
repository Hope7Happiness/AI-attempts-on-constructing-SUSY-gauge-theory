# Normalized interpolation on every subset of the blocking scales

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof
and finite diagnostics. 13 December 2026, Los Angeles.
Input main **2082233b05a2929de465b934b5455ffeccfe7989**.

## 1. Inputs and error

Take $N=32b$, $b=3^j$, $V=N^4$ and $\beta/\log N$ in
a compact positive interval. Keep the full thermal
half overlap $D$, periodic links, spatially periodic
and temporally antiperiodic gluinos and the smooth
gauge collar $d\mu_\beta$. At $D_z=D+z(1-D)$ write
$p_z=\operatorname{Pf}(CD_z)$ with the original positive
quadratic exponent and $Z_z=\int p_z\,d\mu_\beta$.
Use the common positive mass $m_0$ determined by the
[physical condensate (1)](overlap_calibrated_sea_dec13.md)
**59bf085ff794429fb746a0aa82717348afa39556**.
At large $N$ this gives
$0<m_0<1$, $Z_0>0$ and $Z_{m_0}\le 2Z_0$.

Choose any nonempty subset of widths $3^i$, $0\le i\le j$,
including the fine width if desired. A list consists of
$2h$ ordered unit rows in the **direct sum** of the observed
spaces, with each row allowed to depend measurably on all
links and fixed as the mass varies. Let $F_z$ be its original
undivided coefficient at those links, including every mixed
contact of [the blocking kernels, §§2–3](uv20_exact_blocking.md)
**f1c9be16f985bef85869c7c86f04981537aa3ca4**.
Use ordered field insertions. The empty coefficient is $p_z$.
Define the normalized density $f_z=F_z/Z_z$. For $x>0$ use
the even reading $g_x=(f_{\sqrt x}+f_{-\sqrt x})/2$.

Let $P$ have vertical blocks $3^{-i/2}Q_{3^i}$, where the
real coisometry $Q_{3^i}$ includes the original hierarchical
adjoint transports. Before the charge factor, the noise
matrix $K$ has blocks

$$
 K_{i\ell}=c_{3^{\min(i,\ell)}}3^{-|i-\ell|/2}
                 Q_{3^i}Q_{3^\ell}^{T},\qquad c_d=(1-d^{-1})/2 .
$$

Use upper bounds $p$ on $\|P\|^2$, $c$ on $\|K\|$ and put
$B=c+\sqrt2\,p/m_0$. At one width $d$ take $p=1/d$,
$c=c_d$. At several widths with smallest width $d$ one
can take $p=3/(2d)$ by summing the squared block norms
and $c=(2+\sqrt3)/2$ by the scalar row and column sums
of $\tfrac12 3^{-|i-\ell|/2}$. No cost for the number
of observed scales occurs in these constants.

For integer $k\ge1$ use the $k+1$ Chebyshev extrema
$\cos(\ell\pi/k)$ mapped affinely and increasingly to

$$
        \left[\frac{m_0^2}{16(k+1)^2},\frac{m_0^2}{16}\right].
$$

Write $x_\ell$ for the nodes, $w_\ell$ for the cardinal
interpolation weights at zero. Then

$$
 \boxed{\displaystyle
 \int\sup_{\rm lists}\left|f_0-
       \sum_{\substack{0\le\ell\le k\\{\rm nodes}}}w_\ell g_{x_\ell}
                      \right|d\mu_\beta
       \le\frac{8\cosh 2}{9}\,B^h\,4^{-k}.}                          \tag{1}
$$

There is no restriction to fixed $h$ or fixed resolution.
Odd lists vanish. Multiplying by any common gauge spectator
of modulus at most one and integrating gives the same bound.
Section 3 implements every term using normalized readings at
strictly **positive** masses, without relative partition
data. In particular all input masses are at least
$m_0/[4(k+1)]$.

## 2. Complex disk for the normalized densities

By the [even quartet product](spectral_mass.md)
**a810a09999f758d7e4cd4db668409fff03e6bf27** all the
coefficients of the vacuum polynomial in $z^2$ are
nonnegative. Hence for $|z|\le\theta m_0$, $0\le\theta<1$,

$$
 |Z_z-Z_0|\le\theta^2(Z_{m_0}-Z_0)\le\theta^2 Z_0.                   \tag{2}
$$

For the numerator we claim

$$
       \sup_{|z|\le m_0}\sup_{\rm lists}|F_z(U)|
                 \le p_{m_0}(U)\, B^h .                            \tag{3}
$$

At invertible $D_z$ the skew ordered covariance is
$-(K+PD_z^{-1}P^T)C^{-1}$, with the charge on the observed
direct sum. Let $l_1\le l_2\le\cdots$ list the singular
values of $D_z$ **once per repeated pair**. Extend
$1/l_i$ by zero past the available pairs. The decreasing
singular values at positions $2i-1,2i$ of the covariance
are at most $c+p/l_i$ by compression, the norm inequality
for composition and the singular-value perturbation
bound. On $2h$ unit rows the Pfaffian thus has modulus
at most $\prod_{i=1}^h(c+p/l_i)$. Indeed dependent rows
give zero, and orthonormalizing independent rows costs
a determinant of modulus at most one. The determinant
of the compressed skew matrix is the square of its
Pfaffian.

Expand the last product and select any $a$ inverse pairs.
On each quartet with $v$ the eigenvalue of $D^\dagger D$,
the two pair values are
$l=|\alpha+z(1-\alpha)|$, $l'=|\bar\alpha+z(1-\bar\alpha)|$
with $|\alpha|^2=\operatorname{Re}\alpha=v$. Put
$d_0^2=v+m_0^2(1-v)$. The quartet factor in
$|p_z|/p_{m_0}$ is $ll'/d_0^2$. With zero, one or two
selected inverses it contributes at most, respectively,

$$
   \frac{|v+z^2(1-v)|}{d_0^2}\le1,\qquad
   \frac{\max(l,l')}{d_0^2}\le\frac{\sqrt2}{d_0}\le\frac{\sqrt2}{m_0},
   \qquad
   \frac1{d_0^2}\le\frac1{m_0^2}.
$$

The middle bound follows from
$\sqrt v+|z|\sqrt{1-v}\le\sqrt2 d_0$.
This argument includes the zero and unit quartets.
The selected term costs at most
$c^{h-a}(\sqrt2\,p/m_0)^a$ after extracting $p_{m_0}$.
Binomial summation and polynomial continuity at singular
$D_z$ prove (3). Thus on $|z|\le m_0/2$ a common
majorant of $|f_z|$ is $4p_{m_0} B^h/(3Z_0)$.

The even part is analytic in $x=z^2$ for $|x|<m_0^2$,
and $g_0=f_0$. On $|x|=m_0^2/4$ use the last majorant.
At all nodes the Taylor remainder beyond degree $k$ is
at most that majorant times
$4^{-(k+1)}/(1-1/4)$. The truncation is reproduced
exactly at zero. The alternating signs of the cardinal
weights and the extremal values of the Chebyshev
polynomial give, as in [positive interpolation (3)](positive_mass_source_interpolation.md)
**fb7b42856f206b57328f36144694013293720b81**,

$$
 \sum_{\substack{0\le\ell\le k\\{\rm nodes}}}|w_\ell|
        =\cosh(k\log(1+2/k))\le\cosh 2 .
$$

Integrating the majorant uses $Z_{m_0}/Z_0\le2$, proving
(1). The possible zeros of a **field** vacuum cause no
poles in this argument.

## 3. Positive inputs including mixed contacts

Write $\Gamma=\mathrm{chir}$ at each width. The polar
identity $\Gamma(2D-1)\Gamma=(2D-1)^\dagger=(2D-1)^{-1}$
gives, for $0<m<1$,

$$
     D_{-m}^{-1}=\frac{2}{1-m}1-
        \frac{1+m}{1-m}\Gamma D_m^{-1}\Gamma .
$$

Indeed multiply by $1-m$ and substitute
$2D_{\pm m}=(1\pm m)+(1\mp m)(2D-1)$.
For $G_m=K+PD_m^{-1}P^T$ this implies

$$
 G_{-m}=\frac{2}{1-m}(K+PP^T)
             -\frac{1+m}{1-m}\Gamma G_m\Gamma .                     \tag{4}
$$

Here $P$ intertwines chirality and $K$ commutes with it.
The charge obeys $\Gamma^T C=C\Gamma$. Thus with the
ordered fields, expand the Pfaffian into even subsets
bearing the contact $-2(K+PP^T)C^{-1}/(1-m)$ and the
remaining positive-mass subword on rows multiplied on
the right by $i\sqrt{(1+m)/(1-m)}\,\Gamma$. Use the
permutation sign moving the contact subset to the front
in its original order. This is exactly $f_{-m}$ since
$p_{-m}=p_m$ and $Z_{-m}=Z_m$. In particular the
$PP^T$ term is required between different scales.
The contact, which may depend on the links, is part of
the measured gauge spectator before integration.

Suppose each normalized positive reading on unit rows
of every subword, with any required gauge spectator of
modulus at most one, has absolute error at most $\epsilon$.
For $m\le m_0/4<1/4$ the contact norm is bounded by
$A=8(c+p)/3$ and the squared row multiplier by $5/3$.
A $2a$-row contact Pfaffian costs at most $A^a$.
The absolute error after all operations is bounded by

$$
 \frac{\epsilon\cosh 2}{2}
   \left[1+
   \sum_{\substack{0\le a\le h\\{\rm contact\ pairs}}}
      {2h\choose 2a} A^a(5/3)^{h-a}\right]
 \le\frac{\epsilon\cosh 2}{2}
          [1+(\sqrt A+\sqrt{5/3})^{2h}].                            \tag{5}
$$

A zero contact contributes zero. Otherwise divide each
contact spectator by its uniform bound when taking the
input and restore that scalar in the sum. This estimate
is independent of the number of nodes and the cutoff
at fixed degree.

For any target $\tau>0$, taking

$$
 k\ge\max\left(1,\left\lceil
      \frac{\log(8\cosh 2/(9\tau))+h\log B}{\log4}
                          \right\rceil\right)
$$

suffices for (1). At width $b$ and $m_0=x_bu$ with
$x_b=2/(b+1)$ the bound $B\le1/2+\sqrt2/u$ gives
logarithmic growth in $1/u$ at fixed degree and
accuracy. The masses decrease in physical units.
No bound independent of the cutoff on the actual
positive source values or their massless limit
follows from the interpolation error alone.

[Exact checks](check_overlap_normalized_nodes_dec13.py)
test the disk estimate, quartet products, mixed contacts,
normalized reconstruction and error propagation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
