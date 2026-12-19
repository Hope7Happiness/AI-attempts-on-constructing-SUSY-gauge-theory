# An inverse-coupling bound on the necessary Wilson mass with six logarithms

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14 and C18
at B08, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
19 December 2026 UTC. Prior repository inputs at
**45e030aaf409e7a36fb2bfb38bf1d0644ed6ae8b**.
Use [plane scale (1)–(6)](wilson_plane_scale_dec19.md) and
[plane cuts (1)–(5)](wilson_plane_cuts_dec19.md). Write
$V=N^4$, $\beta=4/g^2$, $\ell=1+\log\beta$, $u=|m|$,
$E_*=|\log(1+m)|$. Keep every sufficiently large integer side
$N$ with $\beta/\log N$ in a compact positive interval. Let
$Z_\eta=I^\eta[1]$ for the original signed Wilson–Majorana
integral in each of the sixteen spin choices, with periodic
gauge links, negative exponent and divisor $\operatorname{Pf}(C)$.
Write $Z_4$ for four-antiperiodic spin and $Z_1$ for the
time-antiperiodic, spatially periodic spin.

## 1. Signed coefficients

Fix $0<\xi<1/2$, $\epsilon>0$, $\sigma=\xi/16$ and take the mesh
of plane cuts (1). For sufficiently large fixed $K$, throughout
$$
                K\ell^6/\beta\le u\le 1/\sqrt\beta,                   \tag{1}
$$
we have
$$
 \boxed{\begin{aligned}
 0&\le1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N},\\
 \frac1{Z_\eta}\left|I^\eta\left[P
                      \prod_{i=1}^{2h}\lambda(r_i)\right]\right|
   &\le C_{h,\xi} u^{-h}
    \exp\left[\epsilon k+C(p+\Lambda/L)-(1-\xi)E_*D\right]
                                      \prod_{i=1}^{2h}\|r_i\|_2 .
 \end{aligned}}                                                       \tag{2}
$$
Here $P$ has the $k$ ordinary scalars and $p$ transport entries
of total length $\Lambda$ of plane cuts §1, $L=L_a\lceil\beta^{20}/L_a\rceil$.
Use the full Euclidean norms of the deterministic row lists,
allowing the fixed-cube endpoint polynomials of
[signed mesh §1](wilson_signed_mesh_dec15.md). The number $D$
is the minimum over pairings of the sum of distances of paired
supports, with maximum cyclic coordinate distance on sites,
minimum distance on sets and zero for no rows.
For fixed $h$ the thresholds may depend on $h$.
For ordered single-site rows of arbitrary even degree replace
$C_{h,\xi}u^{-h}e^{-(1-\xi)E_*D}$ by
$2(Cu^{-5})^h e^{-E_*D/200000}$ with thresholds independent
of $h$. Odd degree is zero by the Grassmann parity.
For $1/\sqrt\beta\le u\le1/2592$ the same conclusions hold
with the lengths of [line endpoint (2)](wilson_line_endpoint_dec19.md),
since $\ell^8\beta^{-2/3}\sqrt\beta\to0$.

## 2. Exact restoration and scale checks

Use the site potential $q_x$ in plane scale §2 on the original
lattice, common to all spin choices. The negative exponent is
shifted with $J=C\,\mathrm{chir}$ by
$B^\eta(t)=C D_W^\eta(m)+\mathrm i J(q+t1)$. Its inverse exists
even at original kernels. By the fixed-field
[ordered restoration identities (3), (4), (6)](wilson_onsite_propagation_dec13.md)
and [restoration §§2–4](wilson_root_scale_dec15.md), the ratio of
two shifted Pfaffians at $t=0$ is
$$
 \exp\left[-\tfrac12\int_0^\infty\operatorname{Tr}
        ((B^\eta(t)^{-1}-B^{\eta'}(t)^{-1})\,\mathrm iJ)\,dt\right].
$$
The common limit at infinity fixes the ratio without a sign choice.
At each of six charge pairs per site the factor restoring the
unshifted exponent is $1+\mathrm i q_x\lambda_1\lambda_2$ in
the congruent basis of $J$. The same congruence acts on the rows
and charge divisor. Expand the inverses in residual steps
$1-Q_SB^\eta(t)$ followed by $Q_S$. Every term carries the sign
of its short lift since $R+1<N/2$ and $q$ has no seam sign.

In the partition difference expand a relative closed path sign
as $1+(s_\gamma-1)$, with $s_\gamma$ the spin ratio on its
windings. Sum the unmarked cycles at the reference seam.
Every remaining nonconstant term has a winding from the trace
or a marked cycle. For external rows take all charge pairs
available, including the pairs of the endpoints, and sum the
cycles disjoint from the open paths. In both cases the pairs
retained shifted in the original integral supply
$1-\mathrm i q_x\lambda_1\lambda_2$ each. Hence at most twelve
explicit $q_x$ occur per site. The polynomial and ordering
identities make no division by an unshifted fixed-field factor.

### Ordered length bound at every word length

For each oriented inverse edge with $t\le\beta^2$ the product
is in the order
$$
 B^\eta(t)^{-1}
  =\sum_{\substack{k\ge0\\\mathrm{Neumann\ series}}}
                        [1-Q_S B^\eta(t)]^k Q_S .
$$
Indeed left multiplication of $B^\eta(t)^{-1}$ by the residual
subtracts $Q_S$ from that inverse. The absolute row sums of the
residual are bounded by $C\beta^5\beta^{-A/50000}<1$ by the
ordinary bounds. A path of $j\ge1$ inverse edges has $j$ such
words in sequence, with onsite pair joins between them. In the
Wick expansion choose orientations first, using skewness of the
**inverse** with its sign when reversing an edge. The series is
then taken in that orientation. Never reverse the internal
factors of the inverse polynomial. The only operation below
on this ordered list is to specify which scalar bound to use
after the intermediate coordinates have been assigned.

Select one winding path, or at most $h$ open paths, and no
open paths for the arbitrary site-degree estimate. A residual
step has cyclic range at most $S+1$ and an inverse polynomial
step has range at most $S$. Lift the steps in order by their
unique short displacements. Their internal stencil paths of
length at most $R+1<N/2$ have exactly these same lifts.
For a winding choose a signed coordinate with net displacement
at least $d_*=N$. For point ends take $d_*$ the maximum shortest
cyclic distance and choose the sign of the lifted displacement
in a maximizing coordinate. Its final value from zero is at least
$d_*$ even if the path wraps several times. For $d_*=0$ there
are no levels.

For each $1\le i\le H=\lfloor d_* /(S+1)\rfloor$ let the first
crossing be the **first endpoint** at or above $i(S+1)$.
Its start lies in $[(i-1)(S+1),i(S+1))$. A step has increment
at most $S+1$, so these crossings exist and have strictly
increasing step numbers. Landing exactly on a level counts
once, and returning below it changes no assignment. Backtracks
and onsite joins therefore cause no extra crossing. Choose the
residual crossings and then the first two remaining residuals
in list order, or all remaining ones if fewer. Choose also the
last $Q_S$. Assign length $S+1$ to each chosen residual and
each of the $j-1$ earlier $Q_S$ steps, and the actual distance
to the last $Q_S$. If all residuals are chosen, the sum dominates
$d_*$ by the triangle inequality. Otherwise there are exactly
two extras and at most $j$ crossings on $Q_S$ steps. The number
of full charges is therefore at least
$$
                       (H-j)+2+(j-1)=H+1.
$$
This suffices also for $H<j$. Direct endpoint block elements
with no residual or join use just the set distance. All other
block elements are expanded into points, whose distance bounds
the required set distance from above.

The disjoint half-open intervals of crossing starts fit in
$[0,N)$ before projection to the chosen circle. To cover a
given site a selected crossing cube must have its start in a
cyclic interval of length $8R$. Splitting once at the origin
intersects at most $4+8R/(S+1)$ of the level intervals.
The remaining three choices contribute at most three. In the
notation of plane cuts, $A$ is the inverse parameter and
$$
 R\le 262144 A\log\beta/u+10,\qquad
 S+1\ge A\log\beta/(2u),\qquad R/(S+1)\le 2^{20}.
$$
Thus the two multiplicities in plane scale §4 can be taken as
$b_1=(7+8\cdot 2^{20})\max(1,h)$ and $b_2=12$, using the
pair count above. In the arbitrary site-degree estimate only
the winding may be selected, so use $h=1$ in this multiplicity
bound. Neither depends on word length, $T_0,K_1$ or $K$.
Each residual row has at most $12(2S+3)^4\le C\beta^5$
entries by plane cuts (3), giving the Neumann bound used above
from its unselected price. Apply the product estimate
to each complete word **before** dropping any exclusions or
disjointness.

For $t\le\beta^2$ assign rate $\tau E_*$, $\tau=1-8\sigma$,
on the charged lengths, and $E_*/200000$ per actual unit
on ordinary paths. By plane cuts (2)–(3) the weighted sum
over residual ends and both choices is bounded by
$$
 C\beta^5(\beta^{-5\sigma A}+\beta^{-3A/200000})\le\beta^{-100}.
$$
Here $A\ge\max(10^8,1000/\sigma)$ and
$e^{E_*(S+1)}\le C\beta^A$. An unselected residual of a selected
path carries no extra weight. The final inverse at fixed ends
costs $C_\sigma/u$, a summed earlier inverse costs at most
$C u^{-1}\beta^{5+A}\le\beta^{2A}$. A shift and its possible
reinsertion cost at most
$$
                2\beta^{-30A}(1+2C^2\beta^{1-30A})
                                \le4\beta^{-30A}.
$$
For each residual permit both choices of its bound in the
numerical sum, even if only one choice is compatible with the
first-crossing rule. At each starting coordinate this sums
over at most $C(S+1)^4$ ends, already included in the factor
$C\beta^5$. The sum over word lengths at each inverse is at
most $(1-\beta^{-100})^{-1}$ before its last $Q_S$. An internal
end fixes the next start by the prescribed charge pair.
Consequently for $j$ inverses the cost at fixed ends is at most
$$
  \frac{C_\sigma}{u(1-\beta^{-100})}
    \left(\frac{4\beta^{-30A}\beta^{2A}}{1-\beta^{-100}}\right)^{j-1}.
$$
At $j=1$ a required residual multiplies this by $\beta^{-100}$.
For a trace or a cycle use the summed last bound as well if
needed. No step of the argument assumes independent choices
of levels or a maximal path length.
This pays the coordinate loss $Cw^4\le\beta^5$ on normalized
endpoint boxes whenever a residual or internal pair occurs.
Otherwise use the entire matrix element. For $t>\beta^2$
the trace difference needs at least one residual, so the
weighted cost per start is at most $C/t^2$, using actual
step lengths. The uniform ordinary residual sums and the
large-height integrability justify the expansions at fixed
cutoff.

Sum over at most $12V$ starts. The trace exponential carries
its factorial. The marked disjoint cycles can be ordered with
reciprocal factorial, with one winding in the union distinguished.
This gives
$$
 |Z_\eta/Z_4-1|\le C V\beta^{3A}e^{-\tau E_* N}
              \exp(C V\beta^{3A}e^{-E_*N/200000}).
$$

### Orientation and removal of the seam comparison

The ratio just bounded contains only the original real seam
matrices. To check the sign convention let $H=\mathrm{chir}\,
D_W^\eta(m)$ for any of the sixteen choices. Reality of the
adjoint links and seams gives $H^*=H$ and $H^T J=JH$ by
[charge congruence §3](wilson_restricted_sign_dec12.md).
In a unitary eigenbasis of $H$, $J$ under congruence has
zero entries between distinct eigenvalues. Its diagonal blocks
are invertible skew matrices. Each eigenvalue has even
multiplicity $d_\lambda$ and, dividing by the same expression
at $H=\mathrm{chir}$, we obtain
$$
 P_m^\eta=(-1)^{6V}(-1)^{3V}
              \prod_{\substack{\lambda\\\mathrm{distinct\ eigenvalues}}}
                                    \lambda^{d_\lambda/2}\in\mathbb R .
$$
The first sign is from the negative exponent and the second
from $6V$ negative chirality slots. Zero eigenvalues give zero.
This reality argument has no smooth-field or even-period
hypothesis and it allows both signs at fixed links.

For a periodic axis use the
[canonical transfer](wilson_signed_pressure_dec12.md) and
[coherent parity trace](wilson_random_reflections_dec12.md)
in that direction with the three other signs held fixed.
A coordinate exchange acts by simultaneous spin congruence on
both Pfaffians and a permutation of site blocks of size twelve.
There is no orientation change. The transfer $T$ is the
positive operator on the full Gauss-invariant space for the
three tangential signs, including all Fock modes, and commutes
with the parity involution $\Pi$. Since $m>-1$ the spatial
one-body matrix is at least $1+m$ and the trace with no
parity insertion is strictly positive. In its eigenbasis
$$
 |Z_{\rm periodic\ in\ that\ axis}|=|\operatorname{Tr}\Pi T^N|
       \le\operatorname{Tr} T^N= Z_{\rm antiperiodic\ in\ that\ axis}.
$$
Iterate over every periodic sign, including the case of four,
to obtain $|Z_\eta|\le Z_4$ and $Z_4>0$. This calculation
does not use the auxiliary potential. Finally
$E_*N/\log N\to\infty$ uniformly, so the winding estimate
bounds the absolute difference by $e^{-(1-\xi)E_*N}<1$.
Reality and the upper bound one give the first line of (2)
and strict positivity of every integrated denominator.

Partition each circle into $w$- and $(w+1)$-site intervals
using $w^2<N$. On two boxes at maximum cyclic index distance $j$
the remaining kernel after extracting $(1-\xi)E_*$ at the
support distance is bounded by
$\exp[-(\xi/2)E_* w\max(j-1,0)]$. Both row and column sums
are bounded since $E_*w\ge1/2$ and the shell size is at most
$C(1+j)^3$. Cauchy–Schwarz, the fixed number of matchings and
$Z_4/Z_\eta\le2$ give the second line. At arbitrary site degree
expand in coordinates, discard repeats and sum the final end
over all unused distinct coordinates. It fixes the partner
at cost at most
$$
 C u^{-1}\sum_{\substack{j\ge0\\\mathrm{site\ shells}}}
 (1+j)^3 e^{-(1/40000-1/200000)E_*j}\le C'u^{-5}.
$$
Indeed, for every fixed preceding word one sums the last
ordinary $Q_S$ from its actual start, keeping the difference
between its ordinary rate and the rate already extracted on
the path. The $j$ here is the distance from that last start.
The residual sums were uniform at every starting point.
Iteration proves the stated bound without a matching factorial.

## 3. Two physical readings at the same coupling

For thermal spin take $Z_N=Z_1$, let $p_+$ and $p_-$ be
the even and odd probabilities and $x=e^{-(1-\xi)E_*N}$.
Then
$$
 0<2p_-=1-Z_{\rm periodic}/Z_1\le x/(1-x),
 \qquad p_-/p_+\le x/(2-3x)\le x
$$
for large periods, using (2) and the positive sectors of
[balanced derivatives §1](wilson_balanced_derivatives_dec14.md).
Take $3\mid N$, $\beta=4\log N$, $t=N/3$ and the original full
and electric clover–gluino readings $c_i,e_i$ with both placements,
spatial sink, point probe and centered unit difference
$\partial_0^c$. For the two independent integrations keep
$$
 \begin{aligned}
 \widehat\delta_t/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P_t/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
            -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}
$$
Here $3\mid N$, $\beta/\log N=4$, $|m|\le1/2592$,
$Z_N=Z_1$, and $2j+4\le t=N/3\le N/2$ for $j=0,1$ eventually.
Use [balanced derivatives (6)](wilson_balanced_derivatives_dec14.md)
and [spectral rate (1)](wilson_spectral_rate_dec15.md) in these
domains. Their eight centered clover rows are divided by $g$,
with spatial coefficient $N^{-3/2}$ per site. Translation of
the probe and summation over its $N^3$ translates remove
the two spatial factors exactly. The two-row matrix therefore
bounds each indicated reading divided by $g^2$, with fixed
spin coefficients. At difference order $j$ the bound is
$$
 C(a+1/t)^j e^{-at}
 \left(t^{-4}+
       (\ell/\lfloor\beta^{1/12}\rfloor)^{1/4}\right),
 \qquad a=N^{-1}\log(p_+/p_-)\ge(1-\xi)E_* .
$$
This uses both parity laws and both placements. The function
$(a+1/t)^j e^{-at}$ decreases for $a\ge0$ at these two orders.
Thus the two independent products, with total orders one and
two respectively, give [curvature endpoint (5)](wilson_curvature_endpoint_dec16.md)
on the present range,
$$
 \frac{|\widehat\delta_t|/(E_*+1/t)+|P_t|/(E_*+1/t)^2}{Z_N^2g^4}
 \le C e^{-2(1-\xi)E_*t}
 \left(t^{-4}+
       \left(\frac{\ell}{\lfloor\beta^{1/12}\rfloor}\right)^{1/4}
 \right)^2 .
$$
Take $\xi=1/4$. Thus for $K\ell^6/\beta\le u\le1/2592$,
$$
 F_N=\max\left\{\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
                 \frac{N^{10}|P_t|}{Z_N^2g^4}\right\}
                  \le C N^{10}e^{-Nu/4}\longrightarrow0 .          \tag{3}
$$
Combining with the separate
[dual upper endpoint](../chiral_flow_20261216/wilson/dual.md),
where $\alpha_*=2G_0+4I_W$ is the positive coefficient in
[one-loop exclusion §1](wilson_one_loop_exclusion_dec13.md),
uses its original thermal spin and **the same** $3\mid N$,
$\beta=4/g^2=4\log N$, $t=N/3$, $|m|\le1/2592$ and fixed
floor $\kappa>0$ on either normalized reading. For $m\le0$
the dual estimate bounds $p_-$ by $C_1N^3(1+b)^{-N}$ when
$b=m+(\alpha_*-C_0g^{2/17})g^2>0$. At $b\ge g^{2+2/17}$
this is at most $e^{-N g^{2+2/17}/4}$ eventually. Positive
mass uses the positive branch of one-loop exclusion §2 as
in the full-cap conclusion of the dual estimate. Its upper
bound on $m$ and (3) therefore give
$$
 \boxed{\displaystyle F_N\ge\kappa\quad\Longrightarrow\quad
    -K\frac{(1+\log\beta)^6}{\beta}<m
                        \le-\alpha_*g^2+C_\kappa g^{2+2/17}.}        \tag{4}
$$
The new lower scale divided by the one in line endpoint (1)
is $(K/c_0)\beta^{-1/3}\ell^{-2}\to0$ for each fixed $c_0>0$.
Its ratio to $g^2$ is still $K\ell^6/4$. In particular for
a separate growing separation $t_N$ with $t_N^4|m|\to21/2$
and a floor at the physical $N/3$, (4) implies
$$
 \liminf_{N\to\infty}\frac{t_N\ell^{3/2}}{\beta^{1/4}}
       \ge\left(\frac{21}{2K}\right)^{1/4},\qquad
 \limsup_{N\to\infty}\frac{t_N}{\beta^{1/4}}
       \le\left(\frac{21}{8\alpha_*}\right)^{1/4}.
$$

For the [thermal series (9)–(11)](wilson_thermal_contacts_dec19.md)
on the compact coupling range, replace the lower endpoint of
(11) there by $-K\ell^6/\beta$. Indeed on the new excluded
negative range $3 E_*/4\ge3K\ell^6/(8\beta)>g^{2+2/17}/4$
eventually. The positive and upper estimates are unchanged,
so for odd groups separated by at least $\rho N$, $\rho>0$,
the same nonconstant absolute sum is bounded by
$\beta^{-3/4}e^{-3\rho N g^{2+2/17}/16}$ at
$|z|\le c\sqrt\rho\,N g^{2+2/17}/(4\sqrt\beta)$ outside that
interval. Here $c$ is the constant in (10) there.

Neither (3) nor (4) provides a lower bound on either reading.
The actual numerator may have either sign at an excluded mass.
In particular (4) does not give a regular Ward zero or identify
a renormalized soft mass.

[Exact checks](check_wilson_plane_endpoint_dec19.py) test the
list classes, scale bounds and ordered length accounting.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
