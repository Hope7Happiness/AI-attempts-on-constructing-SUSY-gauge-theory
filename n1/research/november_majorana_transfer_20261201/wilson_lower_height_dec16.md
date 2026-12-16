# Centering the Wilson mass difference at a lower spectral height

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
16 December 2026, UTC. Input main
**663477021a165941173251130af3282fbbb93757**.

## 1. Statement in the original normalization

Use the Wilson conventions and intermediate
identities (2)–(5) of [mass trace §§1–4](wilson_mass_trace_dec15.md)
**0fc7b7a8a967e4ac13c6c030baf30553f5145ee3**.
The fundamental gauge links are periodic, spin
periodic in space and antiperiodic in time. The
pure gauge probability $\mathbb P_{\rm g}$ uses
$\beta=4/g^2$ with $\beta/\log N$ in a fixed compact
positive interval, $N$ any sufficiently large integer,
$V=N^4$. With $A=\mathrm{chir}\,D_W(m)$ Hermitian,
write

$$
 F_m(t)=\tfrac14\operatorname{Tr}\log(A^2+t^2 1),\qquad
 G_t=(A-\mathrm i t)^{-1}\quad(t\ne0) .
$$

A subscript $\mathrm f$ denotes identity links
with the same spin signs. Set $f(m)=F_{m,\mathrm f}(0)$,
the log of the normalized free thermal Majorana
Pfaffian with negative exponent. Keep
$q=\beta^{-2/5}$ for the singular count,
$J=\lfloor\beta^{1/500}\rfloor$ and let

$$
              \beta^{-5/9}\le u\le 1/2592,\qquad
              z=\min(q,u\beta^{-1/2000}) .
$$

For every deterministic such $u$ and fixed $B>0$,
outside an event of pure probability at most
$e^{-BVq^2}$,

$$
 \boxed{\displaystyle
 \left|\frac{F_{-u}(\beta^{-1})-F_{+u}(\beta^{-1})
                         -f(-u)+f(+u)}V
                -\frac{2u a}{\beta}\right|
            \le C_B u\beta^{-1-1/2000}.}                             \tag{1}
$$

The real $a=a(\beta,u)$ is bounded and independent
of $N$. It uses the quadratic expectation of
[local concentration (2)](wilson_local_center_dec15.md)
**51e17f52aaef7d0486a1ebd387c1d9c6d1f30085**
with the rule in §3. For $z<q$ we change that
rule. The preceding mass trace (1) only claimed
$u\ge\beta^{-3/8}$. At the new lower endpoint the
old vertical cost $q/\beta$ is too large.

## 2. Keeping the original counting threshold

Use [wide rectangles (1)](wilson_wide_rectangles_dec13.md)
**2dfba55654652d65de6c681298b380dbd0a97a09**
at allowance $2B$ with sufficiently large fixed
width constant and [smoothed transport (1), (3)–(7)](wilson_smoothed_transport_dec13.md)
**56b8bcd110ac5a454d97577885003321cd1de5c7**.
All the following estimates on this event are
uniform in $|m|\le1/2592$. At either shift sign
and $0<|t|\le q$, let $K_t$ be the transported free
inverse with the averaged color paths and cutoff of
mass trace §2. Let $L_t=(A-\mathrm i t)K_t-1$.
Use

$$
              G_t=K_t-K_{-t}^*L_t+L_{-t}^*G_t L_t .                \tag{2}
$$

Indeed $K_t=G_t(1+L_t)$ and
$K_{-t}^*=(1+L_{-t}^*)G_t$. The diagonal of $K_t$
is free. The scalar shift cancels in computing the
transport error and the free bound by $C r^{-3}$
at $r=1+\operatorname{dist}(x,y)$ in graph distance
is uniform in $t$, by
[projected residual (4)](../joint65_20261211/joint_projected_residual_dec12.md)
**de8fad41c9713a4df50a3ffc14457a67f5e0e9d4**.
Consequently the estimates in mass trace §§2–3
before picking the horizontal height apply unchanged.
For clarity, the projected bound for either residual
and a projection $P$ of rank at most $V v^4$ is

$$
      \|P L_{\pm t}\|_{\rm HS}\le C_B\sqrt{V/\beta}\,v^{3/4},
                           \qquad q\le v\le4 .
$$

This restricts $v$, not the spectral height $|t|$.
For $\Gamma$ equal to spin chirality or identity,
the trace against $\Gamma$ of the second term in
(2) divided by $V$ costs at most $C_B/\beta$.
Restricting its columns to $r\le J$ loses at most
$C_B\beta^{-1} J^{-1/2}$ by the shell sums of
mass trace §2. The squared Hilbert–Schmidt norm
per volume of the discarded part of either residual
is at most $C_B\beta^{-1} J^{-3/2}$ there.

For the third term in (2) take $P$ through modulus
$q$ in the spectrum of $A$, of rank at most
$C_B V q^4$. Use $v$ a fixed large multiple of
$q$ to include this rank. The absolute trace per
volume on this band costs at most
$C_B q^{3/2}/(\beta |t|)=C_B q^4/|t|$ by
Cauchy–Schwarz. On successive dyadic bands
$v<|\lambda|\le2v$ of eigenvalues $\lambda$ starting
at $v=q$, the same argument costs at most
$C_B v^{1/2}/\beta$ each, using the full norm at
fixed positive $v$ if needed. Thus for $0<t\le q$,

$$
 \frac{|\partial_m(F_m(t)-F_{m,\mathrm f}(t))|
       +|\partial_t(F_m(t)-F_{m,\mathrm f}(t))|}{V}
                          \le C_B(\beta^{-1}+q^4/t).                 \tag{3}
$$

The derivatives are one half the real trace against
chirality and one half the imaginary trace against
identity, respectively, with free subtraction.

At $t=z$ replace **only** the middle $G_z$ in
the third term by $G_h$ at $h=J^{-1/2}$. Up to
modulus $q$ this costs $C_B q^4/z$. Between $q$
and $h$ the dyadic contributions sum to at most
$C_B \sqrt h/\beta$. Above $h$ use the bound
$h/v^2$ for the resolvent difference, giving
$C_B h v^{-1/2}/\beta$ per band. After replacement
the restriction of both residuals to $r\le J$
costs at most $C_B J^{-3/4}/(h\beta)$ by their
discarded squared norms and the full norms.
The total error per volume is at most

$$
 C_B\left(q^4/z+\beta^{-1}J^{-1/4}\right)
                    \le C'_B\beta^{-1-1/2000},                     \tag{4}
$$

since $q^4/z\le\beta^{-8/5+5/9+1/2000}$
and $8/5-5/9-1/2000>1+1/2000$.
No spectral count through $z$ of order $V z^4$
has been used.

## 3. One rule for the two volumes

Use the replacements of mass trace §4. For each
base site $y$, compute the free columns at heights
$\pm z$ on its open graph ball of radius
$\lceil\beta^2\rceil$, build the transport and
residual as above and then truncate these columns
to $r\le J$, indicated by superscript $(J)$.
Use the interacting inverse at $h$ on the graph
ball of radius $3J$. Undo any seam inside these
balls by site phases. All products below are of
columns at the same $y$, with the trace on the
twelve base coordinates,

$$
 F_y=\frac1{2u}\int_{-u}^{u}\frac12\operatorname{Re}
  \operatorname{tr}\!\left[\mathrm{chir}\left(
     (K_{-z}^{(J)})^*L_z^{(J)}
         -(L_{-z}^{(J)})^*G_h L_z^{(J)}
                                 \right)\right]\,dm .               \tag{5}
$$

Conjugating by the exponential of $c |t|$ times
a distance changes either Hermitian stencil by
at most $C c |t|$. Its inverse at spectral height
$t$ in the conjugated frame therefore costs at most
$2/|t|$ for small fixed $c$. By the resolvent
identity at the removed boundary hops the new
free error is at most $C z^{-2} e^{-c z\beta^2/2}$.
For the compressed interacting inverse the error
is $C h^{-2}e^{-c hJ}$. Both tend to zero faster
than any fixed inverse power of $\beta$ by the
bound on $z$ and $hJ=\sqrt J$. At identity links
the residual vanishes on the retained column
since the cutoff is one on its stencil there.

The free column with one extra step has bounded
Euclidean norm by the summable square of $C r^{-3}$
and the last comparison. The free ball introduces
no dependence on the gauge field. The relevant
paths have length and radius at most $C_0 J$
and convex weights, so derivatives to order $j\le3$
of the indicated columns are bounded by $C J^j$
in the maximum angle norm of local concentration.
These bounds use only a fixed number of stencil
neighbors. The derivatives of the local middle
resolvent cost at most $C h^{-1-j}$ by differentiating
the inverse. Thus (5) is gauge invariant with
bounds $C J^{j+1/2}$ including order zero on the
domains there. It is one rule independent of $N$
at fixed $\beta,u$, even when $u$ is chosen for
a particular original side. Use the **same** $u$
when changing the side.

The sign in (5) integrates (2) from positive to
negative mass. Apply local concentration (1) to
this deterministic rule. Outside an additional
event of probability at most $2e^{-c V J^{-77/4}}$,
the error in replacing its site mean by $a/\beta$
is at most $J^{-1/4}/\beta$. The total exceptional
probability fits the allowance since $J^{-77/4}/q^2$
diverges. Equations (3)–(4) and the mass integral
at height $z$ on the nonempty intersection also
give $|a|\le C$ by taking one fixed allowance.

## 4. Vertical segments

At both endpoints of the horizontal integral now
descend only from $z$ to $\beta^{-1}$. Equation
(3) gives for each free-subtracted change per volume

$$
 C_B\left(z/\beta+q^4\log(z\beta)\right)
                \le C'_B u\beta^{-1-1/2000},
$$

since $z\le u\beta^{-1/2000}$,
$z\beta\to\infty$ and $8/5>5/9+1+1/2000$.
The free step from $\beta^{-1}$ to zero costs
$C\beta^{-2}$ per volume by the [thermal inverse
square moment §2](../joint65_20261211/thermal_mass_response_dec12.md)
**8ce6b397e8c87036f9fdb1c252c96a0a04980f4c**.
Combining the horizontal and vertical bounds proves
(1). The pressure of the signed negative mass still
requires a lower bound on its integral. No inverse
at an unregularized interacting negative mass has
entered this proof.

[Exact checks](check_wilson_lower_height_dec16.py)
test the shifted traces, the two height changes
and each of the scale comparisons.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
