# Centered line estimates with the original signed Wilson denominator

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18. Li Botao, human operator. OpenAI Codex GPT-6, /root,
derivation. 12 December 2026. Input main **75505b985dff51c164909d695e35051282bc64b1**.
[Real signed pressure (1)–(2)](wilson_compact_pressure_dec12.md)
**d4a73248472b179667b0f9c5f16124b36fd3ec59**.
[Aligned circle integration](../overlap_adjoint_20261205/many_line_cancellation_dec12.md)
**f8d7cad1a1cfa1ddaaa8a312294217384e2eb933**.

## 1. Actual signed estimates

Take all sufficiently large integer periods $N$,
$V=N^4$, periodic gauge links, real
$m\in J\Subset(-1,\infty)$ and $\beta=4/g^2$ with
$\beta/\log N$ in a compact positive interval.
Use the [canonical Wilson–Majorana law](wilson_signed_pressure_dec12.md)
with negative exponent, $D_W(m)$, charge division
by $\operatorname{Pf}(C)$ and pure weight
$d\mu_\beta=e^{-\beta E}dU$, where $E$ is the sum of
fundamental half-trace deficits and $dU$ product Haar.
For spin signs $\eta$ write
$P_m^\eta=\operatorname{Pf}(-CD_W(m))/\operatorname{Pf}(C)$
with these signs on the shifts, and
$Z_\eta=\int P_m^\eta\,d\mu_\beta$.
Use $Z_1$ for the original thermal spin with periodic
space. Put $u=\beta^{-1}$ and $s=\beta^{-221/220}$.

In each of $q$ fundamental products $W_j$ select $L$ links,
each appearing once with positive orientation. All $qL$
links are distinct and no two share a plaquette.
All intervening factors are $SU(2)$ matrices measurable in
the unselected links $\mathcal F$ alone. Take any Borel
function $F(W_1,\ldots,W_q,\mathcal F)$ of modulus at
most one whose integral in each separate product is zero
for normalized Haar at fixed other arguments. For $L\ge C\beta$,

$$
 \boxed{\displaystyle
   \left|\frac1{Z_1}\int P_m^\eta F\,d\mu_\beta\right|
                     \le \exp(C V s-c q L/\beta).}                  \tag{1}
$$

All sixteen signs are allowed. If $\eta$ has at least
one antiperiodic direction, one may also use $Z_\eta$
in the denominator. For either denominator the same
right side times $u^{-h}$ bounds the insertion of $2h$
unit Majorana rows with coefficients fixed on the
selected fiber, in their original order. This includes
the minors surviving exact kernels. The result concerns
the full signed integral, without a pointwise sign
requirement. There is no inference of a positive
four-dimensional measure at negative mass.

## 2. A uniform bound on imaginary link shifts

With $X_e$ arbitrary traceless anti-Hermitian fundamental
generators of norm at most one, put
$U_e(z)=e^{zX_e}U_e$, using the inverse for the backward
hop in the holomorphic Wilson stencil. For
$|\tau|\le u$ real let $C_m^\eta(i\tau;u)$ be the
product over the singular values of $CD_W(m;U(i\tau))$
once per skew pair, floored at $u$. Write
$Z_{\rm g}=\int d\mu_\beta$ and $\mathbb P_{\rm g}$
for the corresponding pure probability. We need

$$
 \boxed{\displaystyle
  \mathbb E_{\rm g}\left[\left(
     \frac{Z_{\rm g}}{Z_1}
           \sup_{\eta,X,|\tau|\le u} C_m^\eta(i\tau;u)
                                      \right)^2\right]
                             \le e^{C V s}.}                         \tag{2}
$$

Write $D$ for the real Wilson matrix at the given spin
and $D_\pm$ for the two shifts. The
[November Wilson frame](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48)
uses the same directional projectors, with its mass
$-1$ replaced here by the original $m$ and its spin basis
changed to the [Wilson temporal frame](../continuum_20261124/all_slab_majorana_transfer.md).
The real adjoint links and spin seams give
$\overline{\gamma_\mu}J_0=J_0\gamma_\mu$ with
$J_0=C\gamma_5$ in the [original reality calculation (8)](wilson_current_threshold_dec12.md).
Thus $\overline{D_-}J_0=J_0D_+$, since a real Lie
generator of the adjoint shift is a real matrix.
The two singular lists coincide by unitarity of $J_0$.
The charge-skew relation continues by analyticity.

Each directional shift has variation bounded by the
largest block variation, and the adjoint generators
have norm at most two. Thus
$\|D_\pm-D\|\le C u$,
$\|D_++D_--2D\|\le C u^2$ and
$\|D\|\le C_J$. Expanding the two Gram matrices
and using log determinant concavity as in
[the opposite-shift argument (2)](../overlap_adjoint_20261205/imaginary_link_shifts_dec12.md),
for a fixed $A\ge1$ we obtain

$$
 \begin{aligned}
 C_m^\eta(i\tau;u)^4
   &\le\det(D_+^*D_++u^2 1)\\
   &\le\det\left((D_+^*D_++D_-^*D_-)/2+u^2 1\right)
    \le\det(D^*D+A u^2 1).
 \end{aligned}                                                       \tag{3}
$$

The last determinant is a real regularization of
the Wilson matrix. We use no overlap mass identity.

Changing to thermal spin changes $D$ by rank at most
$96 N^3$ since each changed seam has just two boundary
layers. For the increasing singular values, intersecting
the subspaces in the min-max principle with the kernel
of the difference gives interlacing up to that rank.
The logarithm of the fourth root on the right of (3)
therefore changes by at most $C N^3(1+\log\beta)$,
using $\sqrt A u$ as a lower floor. This is $o(Vs)$.
It remains to treat the thermal matrix, with

$$
 F(t)=\tfrac14\operatorname{Tr}\log(D^*D+t^2 1),
                  \qquad t=\sqrt A u .
$$

## 3. Real regularization with a signed denominator

Let $\mathcal A$ be the [common counting set (1)](../joint65_20261211/joint_projected_residual_dec12.md)
on which the full count at every height $r$ is at most
$C V(r^4+\beta^{-4/3})$, with
$\mathbb P_{\rm g}(\mathcal A^c)\le e^{-V\beta^{-2/3}}$.
Write $C_m(u)$ for the real thermal clipped product.
For the complete singular list $\sigma_i$,

$$
 \begin{aligned}
 0\le F(t)-\log C_m(u)
 &=\tfrac14\sum_{i\ \mathrm{singular\ slots}}
     \log\frac{\sigma_i^2+A u^2}{\max(\sigma_i,u)^2}\\
 &\le C_A V(u^2+\beta^{-4/3})\qquad\text{on }\mathcal A .
 \end{aligned}                                                       \tag{4}
$$

Indeed the slots up to $u$ cost a constant each.
For $r<\sigma_i\le2r$, starting at $r=u$ and doubling up to
one, the cost per slot is at most $C_A u^2/r^2$.
Summing the increasing $u^2 r^2$ and decreasing
$u^2\beta^{-4/3}/r^2$ bounds and using dimension
above one gives (4). Hence the contribution on $\mathcal A$
in (2) follows from [the signed pressure (2)](wilson_compact_pressure_dec12.md).

On the complement, for the thermal free Pfaffian
$p_{m,\rm f}$ we have

$$
    F(t)-\log p_{m,\rm f}
       \le C(1+E)(1+\log\beta)^2+C V t^2 .                           \tag{5}
$$

This uses [the fieldwise transported resolvent (1)](../joint65_20261211/transported_resolvent_dec12.md)
and the uniform free inverse second moment from
[the thermal grid §2](../joint65_20261211/thermal_mass_response_dec12.md).
For arbitrary integer period the same resolvent proof
uses the centered periodic distance, the thermal lower
frequency $\pi/N$, the dyadic grid count $C V r^4$ above
that scale, and arbitrary periodic displacements with a
fixed tie choice as in [the all-period residual §3](../joint65_20261211/joint_projected_residual_dec12.md).
All swaps are below $N/3$ and all large displacements
use the norm tail. No even subdivision is needed.
The pure bound
$\mathbb E_{\rm g} e^{\beta E/4}\le 2^{9V/2}$
is [the face proof (3)](../joint65_20261211/overlap_physical_tails_dec12.md)
with constant collar and integer-period Schatten Hölder,
as applied on Wilson in [the pressure proof §3](../joint65_20261211/joint_pressure_integral_dec12.md).
Raise that estimate to the fractional power
$C(1+\log\beta)^2/\beta$ by Jensen and use
$\log[Z_{\rm g} p_{m,\rm f}/Z_1]\le C V/\beta$
by the real signed pressure. Then (5) gives

$$
 \mathbb E_{\rm g}\left[\left(\frac{Z_{\rm g}e^{F(t)}}{Z_1}\right)^4\right]
         \le \exp\left(C V(1+\log\beta)^2/\beta\right).
$$

Cauchy–Schwarz thus makes the complementary second
moment at most $e^{-c V\beta^{-2/3}}$. This proves (2).

When some direction is antiperiodic, take it as the
transfer direction. Adding a spatial seam or removing
one costs at most $24N^3/(1+m)$ in log partition by the
[spatial interpolation proof](wilson_signed_pressure_dec12.md).
Rotation to a thermal axis preserves the full orientation.
Thus $Z_\eta>0$ and replacing $Z_1$ in (2) costs
$e^{O_J(N^3)}$, absorbed as before. There is no
denominator assertion with all signs periodic.

## 4. Fiber integration

Apply [the circle calculation §§2–4](../overlap_adjoint_20261205/many_line_cancellation_dec12.md)
with the following verified inputs. The Wilson pure
conditional law on the selected links is a product,
with no collar. The one-link conditional exponent on
the unit quaternion $w$ is $\beta w\cdot v$ where
$v$ is the sum of the six staple centers. On the
eligible fibers of that proof $3\le |v|\le6$.
The mass in a ball of angular radius $\beta^{-1/2}$
at the normalized center has the same fixed lower
density relative to uniform ball probability. The
peak-reduced integral is bounded above by
$C\int_0^\pi \theta^2 e^{-c\beta\theta^2}d\theta
\le C'\beta^{-3/2}$ and on the ball the reduced
integrand is at least $e^{-3}$. For any prescribed
$k$ faces the exponential bound with exponent
$\beta/4$ times their deficit sum is $2^{3k/4}$
by the same pure comparison as in §3. These are all
the probabilistic inputs of that calculation.

The Wilson integrand on each selected fiber is entire
in the complex exponential coordinates. Its absolute
value on the shifted contours obeys (2). For $2h$
unit rows independent of the selected links, [skew
reduction](../joint65_20261211/physical_1212/signed_radius.md)
bounds the undivided coefficient on those contours by
$u^{-h} C_m^\eta(i\tau;u)$ since the charge division
has modulus one. Fixing the rows from the exterior
before integration leaves all contour arguments valid.
Thus (5)–(6) of the circle calculation, with the
second moment (2) here, give (1) and its source version.
The positive sign of a spacetime fermion density is
nowhere required in that fiber calculation.

[Finite checks](check_wilson_many_line_dec12.py)
test the Wilson shift, regularization, seam rank and
dyadic bounds. Neither the sign of the mixed Ward
numerator nor a mass-uniform physical source theorem
is inferred.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
