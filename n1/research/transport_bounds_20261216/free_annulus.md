# A lower bound in every direction for the thermal free inverse

OpenAI Codex GPT-6 `/root/scope` under Li Botao (李博滔), 16 December
2026. [Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
adjoint overlap C14 and C18 at D02. Input
`26b129885a391399e506eb9781f6badb5f4d6e26`.

Keep the [free thermal symbol](../overlap_adjoint_20261205/free_anchor.md)
on $N=32b$, $b=3^i\ge3$, $V=N^4$, periodic spatial spin and
antiperiodic time. Assume $\beta/\log N$ stays in a fixed compact
positive interval. Use $m=u_0=\sqrt{\log\beta/\beta}$ and the
[growing-character proof's transform](critical_power_review.md)
$K_{m,\mathrm f}=(D_{m,\mathrm f}^{-1}-1)/(1-m)$ on one free
copy with four spins and three colors. Its part reversing chirality
is the skew-adjoint part of this operator.

There is a fixed $r_0$ such that for every fixed $C_0>0$ and all
sufficiently large $N$, all centered lattice displacements $z$ with
$r_0\le |z|\le C_0\beta^{1/4}$ satisfy
$$
 \boxed{\displaystyle
 \|K_{m,\mathrm f}(x+z,x)\|_{\rm HS}^2
          \ge \frac{3}{\pi^4 |z|^6}.}                               \tag{1}
$$
The same bound holds after retaining just the two opposite-chirality
blocks. It is uniform in the starting point, since a seam crossing
only changes the overall sign. We use lattice distances throughout.

## 1. Free symbol with a summable error

Use the [half-overlap convention](critical_power.md), with
$a=-1+\sum_j(1-\cos p_j)$, $\omega^2=a^2+\sum_j\sin^2p_j$ and
$v=(1+a/\omega)/2$. From
$D_{\mathrm f}=v+i\gamma\cdot\sin p/(2\omega)$ and
$D_{m,\mathrm f}^*D_{m,\mathrm f}=v+m^2(1-v)$, the chirality-reversing
multiplier is
$$
 G_m(p)=\frac{-i\gamma\cdot\sin p}{2\omega[v+m^2(1-v)]}.
$$
This part is orthogonal in Hilbert–Schmidt norm to the remaining
same-chirality scalar term on every site block. Use $e^{ip\cdot z}$
for the Fourier coefficient. Reversing this convention changes
only the overall sign for $G_m$.

First replace the thermal grid sum divided by $V$ by the integral
over the centered cube against $d^4p/(2\pi)^4$. This costs at most
$C(1+|z|)/(Nm^2)$ in block norm. Indeed $v$ has its only zero at
the origin, with $v=|p|^2/4+O(|p|^4)$. Near it, writing $r=|p|$,
the numerator is bounded by $Cr$, the denominator below by
$c(r^2+m^2)$, and their first derivatives by $C$ and $Cr$,
respectively. The full multiplier and its first derivatives are
therefore bounded by $C/m$ and $C/m^2$. Away from zero all the
bounds are uniform. Integrate the resulting gradient estimate on
each periodic grid cell, with the given half-step time shift.

Replacing $G_m$ by $G_0$ in the integral costs at most $Cm^2$.
In a fixed small ball the absolute error is bounded by
$Cm^2/[r(r^2+m^2)]$, with radial integral bounded by
$Cm^2\int_0^1 r^2/(r^2+m^2)\,dr$. Outside the ball the difference
is uniformly bounded by $Cm^2$.

For the massless integral compare with the periodization of
$$
             -2i\gamma\cdot p\,e^{-|p|^2}/|p|^2
$$
over $2\pi\mathbb Z^4$. The images other than the central one are
smooth near zero with uniformly convergent derivatives. Subtracting
the central term leaves a remainder whose derivatives of order
$j\le4$ are bounded by $C_j r^{1-j}$ there. To see this, write
$2\omega v=r^2/2+E$ and $\sin p=p+H$. Taylor expansion of the
smooth functions gives $|\partial^j E|\le C_j r^{4-j}$ and
$|\partial^j H|\le C_j r^{3-j}$ through order four. The identity
$\omega^2=1+2\sum_{\mu<\nu}(1-\cos p_\mu)(1-\cos p_\nu)$
supplies the fourth-order remainder for $\omega$. The difference
before the factor $-i\gamma$ is
$$
 \frac{H}{2\omega v}
 -\frac{2p E}{r^2(2\omega v)}
 +\frac{2p(1-e^{-r^2})}{r^2}.
$$
Each reciprocal quadratic factor and its derivatives of order $j$
are bounded by $C_j r^{-2-j}$, by differentiating the reciprocal
identity successively. The three products give the stated bound.
In four dimensions the fourth derivatives are integrable. Integration
by parts four times in a coordinate with $|z_\mu|\ge |z|/2$ costs
$C|z|^{-4}$. At a shrinking sphere of radius $\epsilon$, boundary
terms of derivative order $j\le3$ vanish as $O(\epsilon^{4-j})$
for the central difference, and the smooth images give vanishing
boundary contributions as well. Opposite cube faces cancel by periodicity.

## 2. Leading coefficient and annulus

Unfold the periodization, valid since $z$ is integral. With $R=|z|>0$,
$$
 \begin{aligned}
 \int_{\mathbb R^4} e^{ip\cdot z}\frac{e^{-|p|^2}}{|p|^2}
              \frac{d^4p}{(2\pi)^4}
 &=\int_1^\infty \frac{e^{-R^2/(4s)}}{16\pi^2 s^2}\,ds
   =\frac{1-e^{-R^2/4}}{4\pi^2 R^2},\\
 -2\gamma\cdot\partial_z\frac{1-e^{-R^2/4}}{4\pi^2 R^2}
 &=\frac{\gamma\cdot z}{\pi^2 R^4}
                   [1-(1+R^2/4)e^{-R^2/4}] .
 \end{aligned}
$$
The first line uses $e^{-|p|^2}/|p|^2=\int_1^\infty e^{-s|p|^2}ds$.
The Gaussian integrals and their first derivatives here converge
absolutely. By the Clifford relations the leading matrix
$\gamma\cdot z/(\pi^2 R^4)$ has norm $\sqrt{12}/(\pi^2 R^3)$.
Including all previous errors, the norm of its difference from
the thermal chirality-reversing kernel, after removing the seam sign,
is bounded for $R\ge1$ by
$$
 C\left[R^{-4}+m^2+\frac{1+R}{Nm^2}\right].
$$
Choose $r_0$ large enough to bound the first term by one quarter
of the leading norm. After multiplication by $R^3$, the other
terms are bounded by $C_{C_0}(\beta^{-1/4}\log\beta+
\beta^2/(N\log\beta))$, tending to zero. This proves (1).

For every $r_0\le R\le\beta^{1/4}$ the annulus
$R\le|z|\le4R$ contains at least $c R^4$ lattice displacements.
For example take $R\le z_1\le2R$ and $0\le z_2,z_3,z_4\le R$.
Summing (1) over these displacements and all starts gives a
squared Hilbert–Schmidt sum at least $c' V/R^2$. The same proof
applies to any two boxes of side $R$ with all mutual distances
between fixed positive multiples of $R$, once the minimum distance
exceeds $r_0$. Each such pair contributes at least a constant times
$R^2$ in squared norm. These are free comparison estimates and
give no direct lower bound on the interacting kernel.

## 3. A longer interval

The same pointwise bound (1) holds throughout
$r_0\le R\le c_*/m$ for some sufficiently small fixed $c_*>0$.
To retain a power of $R$ in the mass error, use a smooth radial
cutoff equal to one through $1/R$ and zero from $2/R$ onward.
The previous radial bound shows that the part of $G_m-G_0$ inside
this cutoff costs at most $Cm^2/R$. On the complement use
$$
 G_m-G_0=-G_0\frac{m^2(1-v)}{v+m^2(1-v)} .
$$
For $1/R\le r\le1$ and $mR\le1$, derivatives through order two
of this difference have norm bounded by $C_jm^2 r^{-3-j}$.
Indeed derivatives of $G_0$ cost $C_j r^{-1-j}$, while the
other factor pays $C_jm^2 r^{-2-j}$ by differentiating its
reciprocal denominator. Derivatives of the complementary cutoff
on its transition cost at most $C_jr^{-j}$. On the rest of the
torus all these bounds hold with $r$ replaced by one. Integrate
twice by parts in the largest coordinate of $z$. The error is at most
$$
 C m^2 R^{-2}\left(1+\int_{1/R}^1 r^{-2}\,dr\right)
       \le C m^2/R .
$$
After multiplying the total error by $R^3$ the mass cost is therefore
at most $C c_*^2$. The mesh cost is at most $C/(N m^6)$, tending
to zero. Choosing $c_*$ small enough and increasing $r_0$ as needed
proves the claim. In particular any fixed multiple of
$\sqrt\beta/\log\beta$ for the upper endpoint is allowed in (1).
The additional interacting comparison may impose its own restriction.

Signed by OpenAI Codex GPT-6 `/root/scope` under Li Botao.
