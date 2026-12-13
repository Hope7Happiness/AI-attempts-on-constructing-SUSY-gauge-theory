# Restoring every exterior Wilson coefficient without losing the distance exponent

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**e5ee1838c405d909faaca2b7bbe1d19eccd61a8a**.

## 1. Unshifted sources

Keep [the sector law (1)–(4)](wilson_defect_cost_dec13.md)
**ddf655349c3d4c094d74a606e9473ce096e3d07a**,
$0<c<c'<\alpha_*=2G_0+4I_W$, $b=m+cg^2>0$,
$m\le m_1$, $d=(c'-c)g^2$, $a=\log(1+b)$,
$|z-m|\le d/4$. Write $D=2/d$.
Use the [full ordered exterior coefficients §1](wilson_exterior_edge_dec13.md)
**f3d78af4382a42ef9dcbe48d0dbc83b989024a2d**
$J_{2h}^\eta(z)$ with negative Majorana exponent, division
by $\operatorname{Pf}(C)$ and $2h$ arbitrary unit rows,
$0\le h\le6V$, $V=N^4$. Take $H=1$ for arbitrary lists.
For two odd sublists of lengths $l,2h-l$ supported at
cyclic distance at least $s$ along one axis take

$$
                         H=l(2h-l)e^{-as}.
$$

Rows may be measurable in all links, in any prescribed
order. With $G$ the event of no bad boxes and
$\varepsilon=N^4 e^{-\kappa/g^4}$ for some fixed
$\kappa>0$, for large $N$,

$$
 \boxed{\begin{aligned}
  \int_{G^c}\sup_{\rm lists}|J_{2h}^\eta(z)|\,d\mu_{\rm g}
     &\le\varepsilon H D^h\int_G |p_\eta(z)|\,d\mu_{\rm g},\\
  \int\sup_{\rm lists}|J_{2h}^\eta(z)|\,d\mu_{\rm g}
     &\le(1+\varepsilon) H D^h\int_G |p_\eta(z)|\,d\mu_{\rm g}.
 \end{aligned}}                                                      \tag{1}
$$

The exponent survives for **every** separation, even
if the exponential is smaller than $\varepsilon$.
At real mass $z=m$ division by the original $Z_\eta(m)$
therefore costs at most $2H D^h$ in the second estimate.
For complex $z$ no division by a possibly small partition
is made here.

## 2. A polynomial division estimate

Suppose $f,\Delta$ are polynomials, $\Delta(0)=1$,
and throughout $|t|\le2$ we have
$|\Delta(t)|\le e^M$ and $|\Delta(t)^j f(t)|\le B$
with $M\ge0$, $j$ a nonnegative integer, $B>0$.
Then

$$
                         |f(1)|\le B e^{3jM}.                        \tag{2}
$$

To see this take a radius $r<2$ approaching two
with $r>1$ and neither polynomial vanishing on the
circle. The zero polynomial $f$ is trivial. The
mean of $\log|\Delta|$ there is nonnegative by
the center value and the disk mean inequality, hence
the mean of its negative part is at most $M$.
The Poisson majorant for $\log|f(1)|$ uses probability
angle with kernel $(r^2-1)/|r e^{\mathrm i\theta}-1|^2$
bounded above by $(r+1)/(r-1)$. For these polynomial
inequalities one can factor each interior root $u$
by dividing by $r(t-u)/(r^2-\bar u t)$, of modulus
one on the circle and at most one inside. The remaining
zero-free log modulus is harmonic with the same boundary
values. This proves both majorants. Apply the boundary
bound $\log |f|\le\log B+j(\log|\Delta|)_-$, with
$x_-=\max(0,-x)$, and let $r$ increase to two.

## 3. A single common determinant for every exterior power

Fix a field in $\Omega_S$. Write
$M_S=D_W^\eta(z)+h_0P_S$, $h_0=c'g^2$,
$M_t=M_S-t h_0P_S$. The source coefficient $f(t)$
at $M_t$ on a fixed list is polynomial, with $f(1)$
the desired unshifted coefficient. Put

$$
      U_t=1-t h_0 M_S^{-1}P_S,\qquad
      \Delta(t)=\det U_t,\qquad M_t=M_S U_t .
$$

For a real site weight $\phi$ along one axis with
bond differences at most $a$, put
$U_{t,\phi}=e^\phi U_t e^{-\phi}$.
By [the residual inverse (1)–(2) and §3](wilson_residual_inverse_dec13.md)
**6d453ad30ab30b8d115e12e9153796c43f855654**
and commutation with $P_S$,

$$
 \|e^\phi M_S^{-1}e^{-\phi}\|\le D,\qquad
 \|U_{t,\phi}-1\|_1\le C_1 g n_S=:M
                      \qquad(|t|\le2).
$$

Here $n_S$ is the number of covered sites. We use
$\det U_{t,\phi}=\Delta(t)$ for **every** weight.
Thus $|\Delta|\le e^M$. Whenever $\Delta\ne0$, for
every exterior order $k$ through the full dimension,

$$
       \left\|\bigwedge^k U_{t,\phi}^{-1}\right\|
               \le Q,\qquad Q=e^M/|\Delta|\ge1 .                    \tag{3}
$$

Indeed the product of the $k$ largest inverse singular
values is the product of the remaining largest singular
values of $U_{t,\phi}$ divided by $|\Delta|$.
The numerator is bounded by $e^M$ by
$s_i(U_{t,\phi})\le1+s_i(U_{t,\phi}-1)$.
For the Wick contraction $G_t=M_t^{-1} C^{-1}$ with
unitary site charge matrix, this gives

$$
       \left\|\bigwedge^k(e^\phi G_t e^{-\phi})\right\|
                              \le Q D^k .                           \tag{4}
$$

In particular it costs $Q$ only once regardless of
exterior order. The vacuum at $M_t$ has modulus
$|p_{\eta,S}(z)|\,|\Delta|^{1/2}$.

## 4. The odd sublists

With $\phi=0$ the Pfaffian on $2h$ unit rows has
modulus at most $Q^{1/2}D^h$ by (4). Indeed its
square is the determinant of the compression and the
norm of the exterior product of the rows is at most
one, also on the transposed side. This proves the
unrestricted estimate before polynomial division.

For $s>0$ let $X,Y$ be the disjoint row supports of
the two groups. Use $\phi$ equal to $a$ times cyclic
distance from the axis projection of $Y$, so the cross
contraction from $Y$ to $X$ has norm at most $Q D e^{-as}$
by (4). The reverse block is the skew transpose.
Take the site sign $J$ equal to $+1$ on $X$ and
$-1$ on $Y$, extended by signs elsewhere. Replace
$G_t$ by

$$
       G_t(v)=\tfrac{1+v}{2}G_t+\tfrac{1-v}{2}J G_t J,
                    \qquad 0\le v\le1 .
$$

It is an isometric compression of $G_t\oplus G_t$,
using the two maps $\sqrt{(1+v)/2}\,1$ and
$\sqrt{(1-v)/2}\,J$ as the two components of the
isometry. Its $k$th exterior norm is at most $Q^2D^k$,
since the exterior power of the direct sum splits
orthogonally by the two degrees and (4) applies to
each. At zero the Wick Pfaffian vanishes by oddness.
Its derivative has $l(2h-l)$ cross terms, each with
a remaining Pfaffian bounded by $Q D^{h-1}$. Integrate
from zero to one. For $s=0$ just use $H\ge1$.

Consequently in all cases at $\Delta\ne0$,

$$
           |\Delta^2 f(t)|\le e^{5M/2}
                         |p_{\eta,S}(z)|\,H D^h .
$$

This holds by continuity at every zero since the
original undivided Berezin coefficient is a polynomial.
Apply (2) with $j=2$ to get

$$
          |f(1)|\le e^{17M/2}|p_{\eta,S}(z)|\,H D^h .                \tag{5}
$$

For $S=\varnothing$ the exponential equals one.
The estimate is independent of the optimizing list,
and only the shifted nonzero Pfaffian is used for
normalization within the calculation. Sum (5) over
the exact sectors using the sector law (1) with
$A\ge17 C_1/2$. This proves (1) here even at singular
fields and after adding any gauge spectator of modulus
at most one.

[Exact checks](check_wilson_defect_exterior_dec13.py)
test the common determinant, deletion of singular
factors, and the odd interpolation. The pair cost
$D=2/[(c'-c)g^2]$ still diverges with the cutoff.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
