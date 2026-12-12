# Independent AI technical review of the transported resolvent

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana. [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap. C14 and C18.

Operator Li Botao. Author OpenAI Codex `/root`. Distinct internal AI technical reviewer OpenAI Codex `/root/overlap_review`. 12 December 2026. No external human refereeing or formal verification. No grade or status change.

**Verdict.** I accept the fieldwise estimates (1), (2), the uniform energy-shell limits (11), (12), and the original-denominator conclusions (13), (14) within the stated ranges. I found no material defect. At zero overlap mass the fieldwise estimates and shell limits apply, including exact kernels. Equations (13) and (14) on overlap require $m\ge\beta^{-a}$ for some fixed $a>0$.

## Immutable inputs

I checked [the reviewed commit](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/1d4d1518e31079a6ccea5000a506700caa95be12) against [its sole parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8d61c01d1bac23727a7857fc99d3d63d059ebe52) with `git show -s` and `git diff --name-status`. The first two files alone were added. I matched `git ls-tree` against `git hash-object` for the following files relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `check_transported_resolvent_dec12.py` | `857146c730a0ab905a7ba29589469d9e7a42b09d` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `retained_pressure_dec12.md` | `5547882b85d6c4fdf44cdda9121efdd4f97160a6` |
| `physical_1212/signed_radius.md` | `71057f789a1d39d6ef309601a30507b078cd8157` |
| `../overlap_adjoint_20261205/free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` |
| `../overlap_adjoint_20261205/plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` |
| `../overlap_adjoint_20261205/measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` |
| `../team_20261124/c14/canonical_source_metric_20261125/continuation/physical_ward_compiler/inputs/pr75_convexity.md` | `fff2a65b9b06e07de6a0fae4e316beab04e764ea` |

I use the note's thermal torus $N=32\cdot3^j$, $V=N^4$, fundamental deficit sum $E$, Wilson masses in a fixed compact $J\subset(-1,\infty)$ and original collared half overlap for $0\le m\le1$. With $A=\mathrm{chir}\,D_m$, Hermiticity gives $A^2=D_m^*D_m$. One fourth of the full log trace counts each skew pair once in the log modulus.

## Free kernel on the shifted grid

For the free singular value $q_m(p)$ the Wilson square is bounded below by $m^2+2(1+m)\sum_{i\ \mathrm{axes}}(1-\cos p_i)$. On overlap the free kernel square is between one and 49. When the Wilson scalar at height one is negative, $q_0(p)^2\ge\tfrac12\sum_{i\ \mathrm{axes}}(1-\cos p_i)$. Otherwise $q_0(p)^2\ge1/2$. The circle gives $q_m^2\ge q_0^2$. Thus $s_{\min}(A_{\mathrm f}(p)-is)\ge c_J(|p|+s)$ for both choices.

The antiperiodic temporal grid has minimum absolute temporal momentum $\pi/N$. The cutoff used when $s<1/N$ changes no sample. A temporal displacement shifted by a period changes the Fourier phase by a minus sign. A momentum shifted by $2\pi$ leaves the phase unchanged since the site displacement is integral. Thus summation by parts uses the usual cyclic difference on the shifted grid. With site distance $d$ and largest centered component of modulus at least $d/4$, the difference multiplier has modulus at least $c d/N$. At dyadic frequency $h$ the $l$th derivative costs $C_l h^{-1-l}$. Each of the $l+1$ translated supports has at most $CVh^4$ samples. Dividing by $V$ and combining the direct and difference estimates gives

$$
 C_l h^3\min\{1,(hd)^{-l}\}.
$$

At $d=0$ use the direct bound. The sum split at $h=(1+d)^{-1}$ gives (3) for $l>3+k$. For $s>1$ the full periodic symbol has derivatives bounded by $C_l/s$, giving the second branch of (3).

## Frame order and full overlap remainder

The column frame $g_y$ transports to $y$. For $x$ within distance $N/3$ the centered paths and their one-hop extensions have unique lifts relative to $y$. Sorting a new step costs at most $r=1+d(x,y)$ swaps, reversing the coordinate runs costs at most $r^2$. For a list of swaps, Cauchy–Schwarz costs its length once and summation of the translated list over $y$ costs the length again. This gives both powers in (4), including periodic wraps. The spin sign remains in the free hopping factor.

In the trace of $K(y,x)L(x,y)$ the first frame contributes $g_x(y)^*$ and the second $g_y(x)^*$. All free factors are color scalars. With $P_y(x)=g_x(y)^*g_y(x)^*$ and $B_y(z,z')$ the changed adjoint hop, the linear trace has exactly this order. Orthogonality gives

$$
 \operatorname{tr}(P_y B_y)
 =-\tfrac12\|B_y\|_{\rm HS}^2+\operatorname{tr}[(P_y-1)B_y].
$$

At fixed displacements (4) and Cauchy–Schwarz cost $CE[(r+d(x,z))^2+r^2(r+d(x,z))]$. This recovers the third power and avoids a term linear in a single link norm.

For the Hermitian Wilson kernel $H$ on the overlap collar, $H^2\ge1/2$ with bounded spectral radius. Conjugation by the exponential of a small multiple of graph distance changes the nearest-neighbor stencil by $O(a)$ in both Schur sums for exponent $a$. The contour stays a fixed distance from the spectrum, yielding exponential decay of the full and free resolvents. The sign equals twice the positive Riesz projection minus the identity. Hence the contour coefficient in $A^{(y)}-A_{\mathrm f}$ is $1-m$ with the usual factor $1/(2\pi i)$. For $\Delta=H^{(y)}-H_{\mathrm f}$ and resolvents $R,R_{\mathrm f}$ of (7),

$$
 R-R_{\mathrm f}=R\Delta R_{\mathrm f}
 =R_{\mathrm f}\Delta R_{\mathrm f}
  +R_{\mathrm f}\Delta R\Delta R_{\mathrm f}.
$$

The middle resolvent in the last term is the full one. The trace bound uses exponential decay along $x,z,w$, absorbing polynomial ratios of the free kernel majorants. Cauchy–Schwarz in $y$ costs $CE(r+d(x,z)+d(z,w))^2$ for the two changed hops. The support $d(x,y)\le N/5$ in the paired trace and the separate $N/4$ cutoff in the residual leave a fixed fraction of $N$ before (4) fails. Outside that range unitarity and exponential decay absorb every volume power.

## Shell summations and clipping

The commutator of the free operator with the cutoff costs $Cg_s(r)/N$ on the annulus for short jumps. There are at most $CVN^4$ ordered site pairs there. For $s\le1$ this costs $C(1+sN)^{-2k}$ in squared Hilbert–Schmidt norm and $CN(1+sN)^{-2k}\le C/s$ in the paired trace. Long jumps are exponentially small. The remaining sums have radial multiplicity at most $Cr^3$. Extending their upper limits to infinity gives

$$
 \begin{aligned}
 \sum_{r\ge1\ \mathrm{distance\ shells}} r^5g_s(r)^2
 &\le C[1+\log(1/s)],\\
 \sum_{r\ge1\ \mathrm{distance\ shells}} r^6g_s(r)^2
 &\le \int_0^\infty(1+st)^{-2k}\,dt=\frac1{(2k-1)s}.
 \end{aligned}
$$

The first sum splits at $1/s$ into a harmonic sum and a bounded tail. At $s>1$ both sums and the commutator costs are bounded by $C/s^2$. For $G=(A-is)^{-1}$ the exact identity $G=K-KL+GL^2$ requires no invertibility of $1+L$. The diagonal of $K$ is free, $\|GL^2\|_1\le s^{-1}\|L\|_{\rm HS}^2$ in trace norm, and $F'(s)=\operatorname{Im}\operatorname{Tr}G/2$. Integration from infinity proves (1).

For squared singular value $x$, the third forward difference of $\log(x+v u^2)$ starting at $v=1$ is between $1/32$ and $2$ times $u^6/(x+u^2)^3$. The free dyadic shells cost at most $CVu^4$ since doubling the height multiplies the count bound by 16 and the cubic resolvent tail by $1/64$. This yields (10). Starting the difference at zero controls the three-log error when $x\ge u^2$. Below this threshold the scaled logs are bounded and the cubic weight is at least $1/8$. The free clipping gain is half the free complex count integrated against $dh/h$ up to $u$. These facts prove (2).

## Limiting count and pressure restoration

On $\beta E\le A_0V$, assume $\beta/\log N$ lies in a fixed positive compact interval, $u\to0$, $m/u\to0$ and $\beta u^4/(1+\log\beta)\to\infty$. Third differences of $4F(u\sqrt v)/(Vu^4)$ with fixed positive start and step have zero total coefficient. Integrating (9) only between their extreme arguments costs at most $C(1+E)(1+\log(1/u))/(Vu^4)$, which tends to zero. This saves one logarithm. Starting at one with step one bounds the total mass of $\nu$ in section 5. Dividing by twice the cube of the step and shrinking it gives the test $[1+(v-1)y]^{-3}$. Its derivatives at one recover every moment, including the zeroth. The free momentum spacing divided by $u$ tends to zero and the weighted tail beyond $Ru$ costs $C/R^2$. The limiting measure has no atom at $1/2$. The two counts are therefore

$$
 \frac{12}{(2\pi)^4}\frac{\pi^2}{2}=\frac3{8\pi^2},
 \qquad
 2^4\frac3{8\pi^2}=\frac6{\pi^2}.
$$

The clipped scalar log minus the three-log combination, divided by $y^3$, extends to $-2$ at zero and is continuous at one. This proves (12) by the same weak convergence.

At $m\ge\beta^{-a}$ the positive-mass orientation and singular floor $m$ bound the smoothing cost at $s=\beta^{-a-1}$ by $3V/\beta^2$. The pure tail at $\beta E>A_0V$ beats the uniform exponential bound on the clipped product in free units for large enough $A_0$. On Wilson the canonical transfer is a sum of positive operator coefficients times powers of $1+m$ through degree six per spatial site. Its derivative in $\log(1+m)$ is bounded in operator order between zero and six times the spatial volume times the transfer. Cyclicity in the thermal trace gives the bound $6V$ on the log partition derivative in $\log(1+m)$. The cost from $\beta^{-1}$ down to $-M/\beta$ is at most

$$
 6V\log\frac{1+\beta^{-1}}{1-M/\beta}
 \le\frac{6V(M+1)}{\beta-M}.
$$

The free derivative uses the bounded first inverse moment. This restores the original signed denominator in (13) for $-M/\beta\le m\le m_1$ with fixed $M,m_1>0$. Using (2) at $\max(u,\beta^{-1})$ gives the upper ratio and $C(u)\ge|p(D_m)|$ gives the lower one. With the stronger $\beta u^4/(1+\log\beta)^2\to\infty$ and $m=o(u)$, the remaining free gain divides both count coefficients by eight since $\tfrac12\int_0^1 v^3\,dv=1/8$. This proves (14) in its mass windows. The sharper massless overlap denominator, uniform physical source ratios and Wilson tuning remain open.

## Replay

I ran `python3 -I -B check_transported_resolvent_dec12.py`. All 124,318 assertions passed. Independent `python3 -I -B -` calculations gave the following exact checks.

* On periods 4, 8, 16 and 32, integer phase arithmetic modulo $z^N+1$ verified 2,720 shifts, 232 orthogonality sums and 2,784 summation-by-parts identities through order twelve on periodic and antiperiodic grids.
* At all 256 momenta of the period-four thermal torus I checked the free kernel square and anticommutator, then 512 Wilson and 512 overlap Green products at $s=1/9$. The mass pairs were $0,-1/3$ and $0,1/3$ respectively. Squaring the free kernel removes the overlap radical in the constant term.
* Noncommuting signed permutation transports on period 32 gave 13,344 ordered color trace and bound checks, including 840 temporal wraps. Reversing the frame product would fail 3,389 of these trace comparisons.
* Four rational Hermitian matrix pairs with a nonzero commutator and spectra $(2,-3,-4)$ and $(1,-1,-5)$ gave exact Riesz residues at one and two. The two-hop remainder was nonzero in all four cases and the full expansion recovered the sign difference.
* I checked 42 finite radial sums and 30 derivatives of positive transfer powers with noncommuting coefficients. These fixtures check finite identities. The cutoff-uniform estimates require the analytic arguments above.

Signed by `/root/overlap_review`, OpenAI Codex, distinct internal AI technical reviewer under Li Botao.
