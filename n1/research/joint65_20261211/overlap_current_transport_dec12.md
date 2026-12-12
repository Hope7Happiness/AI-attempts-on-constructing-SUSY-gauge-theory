# Two-current asymptotics in the original overlap law with a shrinking mass

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), overlap-adjoint-20261205, adjoint overlap.
C14 and C18. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **b9c82d1090e4070ee938f74c128929838f6ef85e**.

## 1. Both ends of the fermion line

Use [the original thermal family](overlap_physical_tails_dec12.md)
$N=32\cdot3^j$, $V=N^4$, $\beta/\log N$ in a fixed compact
positive interval, $0\le m\le1$, $g^2=4/\beta$. Gauge and
spatial spin are periodic, spin in direction four antiperiodic.
Use the entire original collar weight with Haar probability
$d\mu_\beta$, the [half overlap, charge form and **positive**
fermion exponent](../overlap_adjoint_20261205/ward20_current_and_defect.md).
Write $D_m=m+(1-m)D$, $p_m=\operatorname{Pf}(CD_m)$,
$Z_m=\int p_m\,d\mu_\beta$ and $\mathbb E_m$ for expectation in
$p_m d\mu_\beta/Z_m$. Write $\langle\cdot\rangle_m$ for the
original ordered gauge–Berezin expectation. We use the [fixed
index congruence](../overlap_adjoint_20261205/nonabelian_center_index.md)
on this untwisted support.

Consider components of the true ordered pair
$\langle S_\mu(x)S_\nu(y)^T/g^2\rangle_m$ with the full current
[(1)](../overlap_adjoint_20261205/ward20_current_and_defect.md).
For a plane $p=(i,j)$, $i<j$, put
$\Gamma_{p\mu}=\gamma^{ij}\gamma_\mu$ in the original spin basis.
Write $w_{p,x}$ for the real row with weights $1/4$ on the four
positively oriented faces of this clover and zero elsewhere.
Let $P$ be the one-color orthogonal projection onto periodic real
linear curls on the fine torus, and $D_{m,\mathrm f}^{-1}(x,y)$
the **spin** block of the free thermal inverse at this same mass,
with its color identity suppressed. Define the explicit matrix

$$
 \mathcal C_{\mu\nu}(x,y;m)=
 -3\sum_{p,q\ \mathrm{oriented\ planes}}
 (w_{p,x}P w_{q,y}^T)\,
 \Gamma_{p\mu}D_{m,\mathrm f}^{-1}(x,y) C^{-1}\Gamma_{q\nu}^T .         \tag{1}
$$

Here $C^{-1}$ denotes its original spin action at one site.
There are six choices of each plane, including the temporal
planes. With $\varepsilon_\beta=(1+\log\beta)^2/\beta$, for
**every** $0<m\le1$,

$$
 \boxed{\displaystyle
 \sup_{x,y,\mu,\nu}
 \left\|\left\langle S_\mu(x)S_\nu(y)^T/g^2\right\rangle_m
          -\mathcal C_{\mu\nu}(x,y;m)\right\|
       \le o(1)+ C_0\,\varepsilon_\beta/m .}                          \tag{2}
$$

The first error tends to zero uniformly in the mass. Thus for
$m\beta/(1+\log\beta)^2\to\infty$ this determines the pair
at arbitrary lattice spacings between insertions, including
coincidences and both relative chiralities. At large lattice
distance the assertion is in absolute units. It makes no
relative error claim for decaying correlations.

There is also a massless decomposition. Write
$A=\mathrm{chir}\,D_m$, Hermitian with $A^2=D_m^\dagger D_m$.
Let $\Pi_h=\mathbf1_{\{|A|\le h\}}$ be its full spectral
projection. For a spin test at $x$ of norm at most one let
$F_x$ be the corresponding fine row of $S_\mu(x)/g$ on
$\lambda$, with its gauge coefficients, and likewise $F_y$
for the second test. Put
$u=F_x^\dagger$, $v=\mathrm{chir}\,C^{-1}F_y^T$.
For $0\le m\le1$ the **entire** pair tested on these spinors is
the same test of (1), plus

$$
       -\mathbb E_m\langle\Pi_h u,A^{-1}\Pi_h v\rangle
                 +o(1)+O(h+\varepsilon_\beta/h),
                         \qquad 0<h\le1 .                            \tag{3}
$$

The inner product is conjugate linear in its first entry.
One can take $h=\sqrt{\varepsilon_\beta}$ or any $h\to0$
with $\varepsilon_\beta/h\to0$. Section 2 justifies the inverse
in (3) at zero mass. It is essential to keep the displayed
term. These estimates are for the two-source coefficient.
No assertion about a higher source on the singular set follows.

## 2. Singularity and sign

The [spectral mass theorem, §§1–3](../overlap_adjoint_20261205/spectral_mass.md)
gives $\|D_m^{-1}\|\le1/m$ at $m>0$. At $m=0$ the antiunitary
there preserves both chiral kernel spaces, so the negative
chiral dimension is even. The total nullity differs from the
index by twice this dimension. Since the untwisted index is a
multiple of four, so is the nullity. If positive it is at
least four. A pair of sources cannot saturate it. Thus on that
set both the vacuum coefficient and the undivided two-source
coefficient vanish. On its complement the ordered Berezin
coefficient is

$$
          -p_m F_xD_m^{-1} C^{-1}F_y^T
                    =-p_m\langle u,A^{-1}v\rangle .                  \tag{4}
$$

The minus sign follows from the positive fermion exponent
or by moving the second left-placed odd source through the
first field. This calculation includes every background,
also at $m=0$. The absolute inverse in the vacuum is integrable
at each fixed cutoff: $p_0\|D^{-1}\|$ is the product of all but
the least singular skew pair, hence at most one. In particular
(3) is well defined. The [earlier equal-chirality identity](../overlap_adjoint_20261205/chiral_supercurrent_contact.md)
is exact at zero mass. We address the full matrix, keeping its
other chirality blocks.

## 3. A transported column with a current at its base

Write $r=1+d(z,y)$ with $d$ the periodic graph distance. Use
[the transported resolvent, §§2–3](transported_resolvent_dec12.md)
with the free matrix $A_{\mathrm f}$, sending the imaginary
spectral parameter to zero **only on the free thermal grid**.
The free gap is positive at each cutoff, and its bound (3)
gives $\|A_{\mathrm f}^{-1}(z,y)\|\le C_0 r^{-3}$ uniformly
in $m$. With $g_y(z)$ the adjoint transport from $z$ to $y$
on its increasing-coordinate tree and $\chi$ the cutoff equal
to one through $N/10$ and zero from $N/5$, set

$$
 K(z,y)=g_y(z)^*\chi(z,y) A_{\mathrm f}^{-1}(z,y),\qquad
 R=A K-1 .
$$

The free spin and transported color factors commute.
For either of our site columns $v$ (also for any unit site
column multiplied by bounded gauge entries), we claim

$$
 \boxed{\mathbb E_m\|v\|^2+\mathbb E_m\|K v\|^2\le C_0,\qquad
             \mathbb E_m\|R v\|^2\le C_0\varepsilon_\beta .}         \tag{5}
$$

The same estimates apply to $u$. All norms include the full
fine spin and color coordinates. The proof must allow the
base curvature and the errors of the transported frame to
depend on the same links.

For $X_f=\beta(1-\operatorname{tr}_{\mathbf2}U_f/2)$ the
[physical tails (5)](overlap_physical_tails_dec12.md) state

$$
 \mathbb E_m[X_f\mathbf1_{\{X_f\ge t\}}]
                 \le C_0(\varepsilon_\beta+e^{-c t}),\qquad t\ge0.    \tag{6}
$$

Each of $\|u\|^2,\|v\|^2$ is bounded by a fixed sum of such
variables times a constant, by the four-leaf formula,
$g^{-1}=\sqrt\beta/2$ and $\|1-U_f\|^2=2X_f/\beta$. This
proves the first bound in (5) since $\sum_{z\ \mathrm{sites}}
(1+d(z,y))^{-6}\le C_0$.

Let $b_y(z)$ be the maximum over the eight incident hops of
the Hilbert–Schmidt distance of the represented link from
identity in this tree frame. For $d(z,y)\le N/3$ the swap bound
in [the column construction (4)](transported_resolvent_dec12.md)
gives pointwise

$$
 b_y(z)^2\le C_0\min\left(1,\frac r\beta
              \sum_{p\ \mathrm{swaps}}X_p\right),
                     \qquad \#\mathrm{swaps}\le C_0 r .              \tag{7}
$$

Take the union of the swap lists with repetitions. This uses
the actual fundamental deficits and the adjoint chord bound.
For an arbitrary base face $f$, choose
$H=(2/c)\log\beta$. On $X_f\ge H$ bound $b_y(z)^2$ by a
constant and apply (6). If instead $X_f<H$, the contribution
of any swap with $X_p\ge H$ inside the sum in (7), before
multiplying by $r/\beta$, is at most $C_0 H\varepsilon_\beta$
in expectation. For the remaining products use Cauchy–Schwarz
and

$$
 \mathbb E_m[X_p^2\mathbf1_{\{X_p<H\}}]
 \le\int_0^H\mathbb E_m[X_p\mathbf1_{\{X_p\ge t\}}]\,dt
 \le C_0(1+H\varepsilon_\beta).
$$

It follows, including repeated faces, that

$$
 \mathbb E_m[(1+X_f)b_y(z)^2]
          \le C_0\left(\varepsilon_\beta+
                            \min(1,r^2/\beta)\right).                \tag{8}
$$

We used also the bounded chord and $\mathbb E_m X_f\le C_0$.
No independence is assumed.

In the $y$ frame the residual column is the commutator of
$A_{\mathrm f}$ with $\chi$ applied to its inverse column,
plus $(A^{(y)}-A_{\mathrm f})\chi A_{\mathrm f}^{-1}(\cdot,y)$,
where $A^{(y)}$ denotes the conjugated original matrix.
The [exponential resolvent calculation (6)–(8)](transported_resolvent_dec12.md)
bounds the first term by $C_0N^{-4}$ on the annulus
$N/20\le d(z,y)\le N/4$ plus $C_0e^{-cN}$ everywhere. The
second term for $d(z,y)\le N/4$ is bounded in block norm by

$$
 C_0 r^{-3}\sum_{z'\ \mathrm{sites}}e^{-c d(z,z')} b_y(z').
$$

Indeed the two gapped Wilson contour resolvents have exponential
kernels, and the intervening changed Wilson hop is bounded by
$b_y(z')$ at its starting point. Transfer the inverse free
column bound to $r^{-3}$ at polynomial cost in the displacements,
absorbed by decreasing $c$. For $d(z,y)>N/4$ the cutoff and
the exponential resolvents give $C_0 e^{-c'N}$. In the inner
bound the sites $d(z',y)>N/3$ also cost an exponential.

Square by weighted Cauchy–Schwarz, multiply by $\|v\|^2$,
apply (8) and use $1+d(z',y)\le r(1+d(z,z'))$. The annulus
cost is at most $C_0 N^{-4}$ after summing over sites. The
other contribution, besides an exponential error, is at most

$$
 C_0\sum_{\substack{1\le r\le2N+1\\\mathrm{distance\ shells}}}
 r^{-3}\left(\varepsilon_\beta+\min(1,r^2/\beta)\right)
 \le C_1\left(\varepsilon_\beta+\frac{1+\log\beta}{\beta}\right).
$$

Split the sum at $\sqrt\beta$. This proves (5). The saturation
of (7) at large distance is needed here.

## 4. The second residual and the small spectrum

On the invertible set the following identity is exact without
commuting $A$ and $K$:

$$
             A^{-1}=K-K^\dagger R+R^\dagger A^{-1}R .                 \tag{9}
$$

Indeed expanding the last term gives
$K^\dagger AK-K^\dagger-K+A^{-1}$. By (5),

$$
 \begin{aligned}
 \mathbb E_m|\langle K u,R v\rangle|
       &\le C_0\sqrt{\varepsilon_\beta},\\
 \mathbb E_m|\langle R u,A^{-1}R v\rangle|
       &\le C_0\varepsilon_\beta/m\qquad (m>0).
 \end{aligned}                                                       \tag{10}
$$

For every $m$ the second inequality with $1/h$ in place of
$1/m$ holds on inserting $1-\Pi_h$ in the inverse. On the
remaining spectrum expand

$$
 R^\dagger A^{-1}\Pi_h R
   =\Pi_h A^{-1}\Pi_h-K^\dagger\Pi_h-\Pi_h K
                           +K^\dagger A\Pi_h K .
$$

The last term between $u,v$ has absolute mean at most $C_0 h$.
The preceding two terms cost at most
$C_0(h+\sqrt{\varepsilon_\beta})$ since
$\|\Pi_h v\|\le\|R v\|+h\|K v\|$ and likewise for $u$.
This proves the stronger absolute-error statements for (4)
with the leading field-dependent term $-\langle u,K v\rangle$.
They also hold against any gauge spectator of modulus at most
one, retaining that spectator on all terms. The next step
evaluates the leading term without spectators.

## 5. The interacting gauge expectation of the transported pair

Write $U_f=q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$
in the fundamental representation with Pauli matrices
$\boldsymbol\sigma$. Then $U_f-U_f^{-1}=-2i\boldsymbol q_f
\cdot\boldsymbol\sigma$. In the original color basis
$T_j=-i\sigma_j/2$ the vector of coefficients of $F_p(x)/g$ is
exactly $\sqrt\beta$ times the average of the four based
vectors $\boldsymbol q_f$ in that clover. Let $g_y(x)$ carry
the first color vector to the second base. At each fixed
displacement, [the polarized quadratic law §2, (3)](signed_clover_contact_dec12.md)
therefore gives

$$
 \mathbb E_m\!\left[
     \big(g_y(x)F_p(x)/g\big)\cdot\big(F_q(y)/g\big)\right]
       =3\,w_{p,x}P w_{q,y}^T+O_{x-y}(\sqrt\eta),\qquad
 \eta=\frac{1+\log\beta}{\lfloor\beta^{1/12}\rfloor}.
$$

The dot uses the real orthonormal color coordinates of the
current. The two rebasings of a leaf cancel at linear order in
the paths of the cited law. All orientations of positive leaves
enter with the same weight. Since
$A_{\mathrm f}^{-1}\mathrm{chir}=D_{m,\mathrm f}^{-1}$ and the
color transport is real, the spin matrix in (4) for the
transported term is precisely the one in (1). On each fixed
ball $\chi=1$ eventually. The seam sign is in the spin
propagator. A translated patch crossing the seam has the same
gauge expectation since the vacuum transforms by a site sign
congruence. Outside distance $R_0$ the absolute value of each
leading expression is at most $C_0(1+R_0)^{-3}$ by (5), the
free column estimate and $\|P\|\le1$. Taking first $N\to\infty$
then $R_0\to\infty$ proves uniform convergence. Combining with
(9)–(10) proves (2) and (3).

As a sign and normalization check at $m=1$ the inverse is the
identity. The leading term is supported on $x=y$ and
$w_{p,x}P w_{q,x}^T$ tends to $I\delta_{pq}$ with $I$ the
[clover integral (3)](../overlap_adjoint_20261205/chiral_supercurrent_contact.md).
The spin sum in that note gives the limit
$24 I( \delta_{\mu\nu}1-\gamma_\mu\gamma_\nu/4 ) C^{-1}$
at coincidence. At $m=0$ the two same-chirality parts of the
full answer are already fixed by the cited exact identity.
For the general matrix (3) controls the error on removing
a specified soft term. It does not estimate that term by a
vanishing quantity at zero mass.
