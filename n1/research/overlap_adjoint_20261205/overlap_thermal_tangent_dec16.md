# A resonant physical fiber where the bare quadratic difference expands

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Adjoint overlap, overlap-adjoint-20261205. C14–C18 and B08.5.
Human operator Li Botao. OpenAI Codex GPT-6 /root, 16 December 2026.
Input **ca71f3f1d8a4b23e5a449a39193fc5a2a963ba57** and
[the comparison across depths](overlap_chiral_depth_dec16.md).

Here is an obstruction using the admitted fundamental links themselves.
It explains why one cannot remove the determinant cost in (1) of the
depth comparison even on one fixed first-block fiber.

## 1. The path

Use $b=3$, $c=3^j>3$, $N=32c$ and the thermal spin and collar of
the depth comparison. Set all spatial links to one. Give a temporal
link the fundamental diagonal entries
$\exp(\pm i(\pi/N+z f)/2)$, where $f$ is zero if all three spatial
coordinates are divisible by three and one otherwise. Here $z$ is a
real variation. The entire first coarse gauge field is independent
of $z$, since only links on the excluded lines enter its time links.
All plaquettes are the identity at zero. For sufficiently small $|z|$
they lie strictly inside the smooth collar. In particular the
intervening coisometry is fixed. No spin boundary condition changes.

At $z=0$ each charged adjoint direction has a unique momentum with
vanishing covariant momentum, because the temporal adjoint phase
$\exp(\pm i\pi/N)$ cancels the antiperiodic spin holonomy.
The neutral direction has none. With the donor negative Wilson mass
one, the symbol before multiplication by chirality is
$-1+\sum_\mu(1-\cos p_\mu)+i\sum_\mu\gamma_\mu\sin p_\mu$
in covariant momenta (a reverse Fourier convention reverses the vector
sign). The overlap can vanish only when all sines vanish and the scalar
is negative. This requires $p=0$ modulo $2\pi$. Hence the kernel has
dimension eight, four spinors in each charged direction. Its sections
are covariantly constant. On these sections both transport averages
$Q_a$ for $a=3,c$ are isometries, since the $a^4$ entries after transport
coincide and each has weight $a^{-2}$. In particular $p_3,p_c>0$
by the common-kernel criterion, and both remain positive in a
neighborhood at each finite $N$.

## 2. Differential at the same histories

A dot denotes differentiation at $z=0$. Take fixed unit fine sections
$u,v$ in the same charged kernel, and fixed retained vectors $Q_a(0)u$,
$Q_a(0)v$. Then for both widths

$$
 \boxed{\displaystyle
  \langle Q_a(0)u,\dot A_a Q_a(0)v\rangle
        =\frac{1}{x_a}\langle u,\dot D v\rangle .}                 \tag{1}
$$

Indeed $Q_a^*Q_a$ acts as identity on the sections,
$L_a^{-1}v=v/\alpha_a$ and $(L_a^*)^{-1}u=u/\alpha_a$.
Differentiate $A_a=(1+\alpha_a)(1-\alpha_a Q_a L_a^{-1}Q_a^*)$.
The two derivatives of the exterior rows give the matrix element of
$\dot Q_a^*Q_a+Q_a^*\dot Q_a$ after accounting for the inverse.
They cancel its occurrence in $\dot L_a$ exactly. The coefficient
of $\dot D$ is $(1+\alpha_a)/\alpha_a=1/x_a$.

The compressed derivative of $D$ in either four-spinor space is,
up to sign, $i(26/27)\gamma_0/2$. To see this, differentiate the
Wilson symbol or the two oriented hops. At zero covariant momentum
the scalar derivatives cancel and the vector derivative is
$\pm i\gamma_0$ times the site mean of $f$, which is $26/27$.
Multiplication by chirality gives the derivative of the Hermitian
Wilson kernel $H$ between these sections. At the unperturbed momentum
$H=-\gamma$ where $\gamma$ is chirality. The compressed derivative
anticommutes with it, so the derivative of $H^2$ has zero matrix
elements within this space. In the half-overlap formula
$D=(1+\gamma H(H^2)^{-1/2})/2$ the derivative of the inverse square
root therefore contributes zero there. Indeed the two exterior
eigenvalues of $H^2$ are one, so the derivative between them is
$-1/2$ times the corresponding matrix element of the derivative of
$H^2$, by differentiating the square-root equation.
Choosing $u$ with spin $\gamma_0$ applied to that of $v$ gives

$$
 \big|\langle Q_a(0)u,\dot A_a Q_a(0)v\rangle\big|
      =\frac{13(a+1)}{54}.
$$

This is an expansion by $(c+1)/4$ between the two readings.

## 3. Operator norm and the missing probability estimate

The full first derivative is uniformly bounded at width three.
The differentiated time shifts give $\|\dot H\|\le2$ and the sign
resolvent integral of [the filter §2](overlap_separation_filter_dec16.md)
gives $\|\dot D\|\le\sqrt2$ using the gap $1/\sqrt2$.
Each first tree path has length at most eight, so $\|\dot Q_3\|\le8$
by Cauchy–Schwarz over the 81 sites in each disjoint cell.
With $\|L_3^{-1}\|\le156$ from
[the first lift](donor334-first-lift-review.md) one obtains

$$
 \|\dot A_3\|_{\rm op}\le
 2\big(16\cdot156+18\cdot156^2\big),\qquad
 \|\dot A_c\|_{\rm op}\ge13(c+1)/54 .
$$

Thus no uniform Lipschitz comparison with constant independent of
$c$ holds for the unweighted quadratic difference on these physical
fibers. The same obstruction holds after restoring the bounded
factors $1/s_a$. This derivative uses a pair of actual fields on the
same fiber. It gives no lower bound on the probability of the
resonant neighborhoods as the cutoff grows. In particular it does
not exclude contraction in the full weighted law or convergence of
a renormalized observable. At the central field the eight exact
zero modes give the extra scalar determinant factor in §4 of the
depth calculation.
