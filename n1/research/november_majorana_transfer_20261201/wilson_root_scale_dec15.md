# Wilson propagation and the physical mass interval at the logarithmic face threshold

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact checks.
15 December 2026, Los Angeles. Input main
**e44ad93339fb660ee185daee73dc0e9892415fd5**.

## 1. Physical coefficients

Keep [the signed mesh (1)–(2)](wilson_signed_mesh_dec15.md)
**c6c5ce14092f01d00033f3553f538102f446d31a**
at **dcebacc4c214a4879bdc5a1496d151adf6a9ef52**.
Use every sufficiently large integer side $N$, $V=N^4$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval, periodic gauge links, all real spin signs
$\eta$ and the full signed Wilson–Majorana integral $I^\eta$
with negative exponent and the original charge divisor.
Write $Z_\eta=I^\eta[1]$, $Z_4$ for the four-antiperiodic
partition and $Z_1$ for antiperiodicity in time alone.
Fix $0<\xi<1/2$ and $\epsilon>0$. Put

$$
 \begin{aligned}
 \ell&=1+\log\beta,\quad u=|m|,\quad E_*=|\log(1+m)|,\\
 \sigma&=\xi/16,\qquad \tau=1-8\sigma,\qquad
 \gamma_{\rm ord}=1/200000,\qquad A\ge\max(10^8,1000/\sigma).
 \end{aligned}
$$

Use $R,S,w,L$ of the mesh, in particular
$S=\lceil A\log\beta/E_*\rceil$, $w=\lceil1/u\rceil$,
$L=8\lceil R\ell^5/8\rceil$. For a sufficiently large
fixed $K_*$ and throughout

$$
             K_*\sqrt{\ell/\beta}\le u\le1/2592 ,
$$

we have in all sixteen cases

$$
          \boxed{0\le 1-Z_\eta/Z_4\le e^{-(1-\xi)E_*N}.}           \tag{1}
$$

Let $P$ consist of $k$ ordinary scalar factors and
$p$ transport entries of total length $\Lambda$ from
signed mesh §1, with fixed endpoints. For $2h$ ordered
external Majorana rows $r_i$ of arbitrary support let $D$
be the minimum over all matchings of the sum of distances
of paired supports. Use the shortest cyclic distance in
each coordinate, their maximum for sites and the minimum
over sites on the two supports. Take $D=0$ if $h=0$ and
omit trivial zero rows. Then for fixed $h$

$$
 \boxed{\displaystyle
 \frac{1}{Z_\eta}\left|I^\eta\!\left[
             P\prod_{i=1}^{2h}\lambda(r_i)\right]\right|
 \le C_{h,\xi}\,e^{\epsilon k+C(p+\Lambda/L)}
       u^{-h} e^{-(1-\xi)E_*D}
                         \prod_{i=1}^{2h}\|r_i\|_2 .}               \tag{2}
$$

Use the Euclidean norm on the full lattice including
spin and color. Each deterministic row coefficient
may carry a separate polynomial of modulus at most
one on a fixed cube at its site, of degree bounded by
a fixed power of $\beta$. Take the norm and support
of the deterministic list. For deterministic single-site
rows and **arbitrary** $h$ the same bound holds with

$$
       C_{h,\xi}\,u^{-h}e^{-(1-\xi)E_*D}
       \quad\text{replaced by}\quad
       2(Cu^{-5})^h e^{-\gamma_{\rm ord} E_*D}.                       \tag{3}
$$

Odd total degree vanishes. The threshold $K_*$ may depend
on $\xi$, the fixed data and in (2) on $h$. For (3) it
is independent of $h$. These statements use no positivity
of the signed field density.

## 2. Removing the auxiliary shift

Here are the precise uses of [restoration (3), (4), (6)](wilson_onsite_propagation_dec13.md)
**53926e898560127caa892216830ed95bde90a012**.
They are identities at fixed links. The site polynomial
$q_x$ is the one of signed mesh §3. With $J=C\,\mathrm{chir}$
for charge $C$ and spin chirality, use there
$B^\eta(t)=CD_W^\eta(m)+\mathrm iJ(q+t1)$,
$G_\eta(t)=B^\eta(t)^{-1}$ for $t\ge0$. In this and the
next section $t$ is the auxiliary integration variable.
The singular bound holds everywhere, the potentials
are common to all seams and the unshifted matrix can
be singular.

Apply the same unitary congruence to numerator, divisor
and external rows, giving six ordered pairs for $J$
at each site. At shift zero in $t$, restore the unshifted
action by factors $1+\mathrm i q_x\lambda_1\lambda_2$ on
these pairs. Thus every visited pair carries $\mathrm i q_x$
and each contraction uses $G_\eta(0)$. A pair left
shifted in the original action instead inserts
$1-\mathrm i q_x\lambda_1\lambda_2$.

For two seams $\eta,\eta'$ the quotient of the fully
shifted Pfaffians at $t=0$ is

$$
 \exp\left\{-\tfrac12\int_0^\infty
        \operatorname{Tr}[(G_\eta(t)-G_{\eta'}(t))\,\mathrm iJ]\,dt
       \right\}.
$$

This follows by differentiation and the unit limiting
ratio at infinity. In each contraction use the exact
Neumann series with residual $1-Q_SB^\eta(t)$ followed
by $Q_S$. Its convergence follows also from the ordinary
row sums in §3. The signed mesh uses the same hopping
ranges, $R+1<N/2$ and seam-independent onsite shift,
so every term of a given step has its unique short
lift sign. Each closed path has relative sign
$s_\gamma$ given by the relative seam signs raised
to the integer windings.

In the partition difference expand each restored cycle
by $s_\gamma=1+(s_\gamma-1)$. Sum the unmarked cycles
exactly by restoration (4). The marked cycles are
disjoint in their onsite pairs. In each contribution
those pairs alone stay shifted in the original integral
with seam $\eta'$. Together with the exponential series
above, after subtraction each term contains a trace
or marked cycle with nonzero winding in some direction.
The trace terms of unchanged sign have canceled.

For external rows at one seam start with **all** pairs
available, including any appearing in a row. Paired
coordinates and Wick edges give open paths matching
the external labels and separate cycles. Moving a
two-slot block past another is even. Sum the cycles
by restoration (6). Exactly the pairs of the open paths
stay shifted, and their negative insertions return the
remaining Pfaffian to the original integral. The ordering
and the matching signs are retained until this identity.
Bilinear row evaluation uses the conjugated coefficients
as first test column of a matrix element.

Now in either calculation there are at most two potential
factors per visited pair, hence at most twelve per site.
This includes the negative insertions and is independent
of the number of windings. The trace expansion uses no
additional listed potential. Apply signed mesh (1) **once
to each complete term** before relaxing any exclusions.
This order is essential for the multiplicity hypothesis.

## 3. Weighted summation at the new scale

Use [selected steps §§3–4](wilson_sparse_steps_dec13.md)
**8e9b8457282a10ec6795b38ef5b9d98c61f2236e**
as in [inner propagation §4](wilson_inner_propagation_dec15.md)
**580ce258c6600b0fe9d6e758fd974064726990ad**.
We give the estimates with the present powers. For
a selected path of $b$ inverse sequences at $t\le\beta^2$
choose a signed axis reaching lift displacement at
least $d_*\le N$. Take $d_*=N$ for a winding and
the maximum shortest distance for two site endpoints.
Select the residuals among the first passages of levels
$j(S+1)$, $1\le j\le\lfloor d_* /(S+1)\rfloor$.
Add up to two more residuals and the final $Q_S$.
Charge length $S+1$ on each selected residual and
each earlier $Q_S$, and actual distance on the last
$Q_S$. If all residuals are selected this covers the
displacement by the triangle inequality. Otherwise at
least

$$
         \lfloor d_* /(S+1)\rfloor-b+2+b-1
$$

steps get full length, also sufficient. For a direct
block element use just its set distance.

The projected starting sites of level steps lie
within $S+1$ below their levels in a lift of length
at most $N$. A site belongs to at most
$C(1+R/(S+1))$ selected starting cubes per path,
including the three extra choices and wraparound.
By $u/2\le E_*\le2u$ and the explicit $R$, this bound
is uniform before choosing $K_*$. Take one selected
winding in the seam comparison or at most $h$ selected
open paths for (2), and none for the open paths in (3).
Thus the overlap and twelve-potential bounds can be
fixed before the mesh thresholds.

Multiply the prices by $e^{\tau E_*}$ per unit
of assigned length. For ordinary paths use
$e^{\gamma_{\rm ord} E_*}$ per actual unit.
Since $e^{E_*(S+1)}\le C\beta^A$, the two residual
bounds per end, including the factor two of the mesh,
are respectively

$$
 C\beta^{-(1-3\sigma)A+\tau A}
     = C\beta^{-5\sigma A},\qquad
 C\beta^{-A/50000+\gamma_{\rm ord} A}
     = C\beta^{-3A/200000}.
$$

An unselected residual in a selected path has no
extra weight and also fits the second bound.
Their sum over both choices and at most
$C(S+1)^4\le\beta^3$ ends is at most $\beta^{-100}$.
This permits the selection rule to use the entire walk.
A final selected $Q_S$ at fixed ends costs at most
$C_\sigma/u$ since $1-2\sigma-\tau=6\sigma$.
Any $Q_S$ summed over all ends, even at full assigned
length, costs at most $C u^{-1}\beta^{3+A}\le\beta^{2A}$.
Each shift and possible reinsertion together cost

$$
       2\beta^{-30A}(1+2\beta^{-30A}C^2\beta)
                  \le 4\beta^{-30A}.
$$

Indeed the two inserted rows together cost $C^2\beta$.
A coordinate at the end of an internal inverse determines
the next start. Summing the residual counts geometrically
gives at fixed endpoints at most
$(C_\sigma/u)(C\beta^{-28A})^{b-1}$.
At $b=1$ the terms with a residual gain an extra
$\beta^{-100}$ up to a constant.

For $t>\beta^2$ weight by actual distance also on
the selected winding. The residual has range one
with row sum bounded by $C/t$, the last entry is
onsite at cost $2/t$. At least one residual is needed
in the trace difference, so its row sum is at most
$C/t^2$. This gives absolute integrability. At fixed
cutoff all series and integrations above are justified
by the ordinary uniform bounds and this large-$t$ tail.

## 4. Winding and arbitrary supports

There are at most $12V$ trace starts. For each,
integrate the weighted inverse row bound on $[0,\beta^2]$
and the preceding integrable tail. For a marked cycle
through $j$ pairs the total after weighting is at most
$24V(C\beta^{-28A})^j$ since its initial coordinate
fixes the orientation by the ordered rule of restoration,
and $|s_\gamma-1|\le2$. After the mesh estimate
we can drop disjointness in summing numerical bounds.
The exponential series for traces already has the
factorial divisor. The collections of $j$ disjoint
marked cycles have $j!$ orders. Select one winding
in the union, overcounting by all possible choices,
and sum the others with their ordinary rate. Taking
$\eta'$ all antiperiodic gives

$$
 \left|\frac{Z_\eta}{Z_4}-1\right|
 \le CV\beta^{3A}e^{-\tau E_*N}
       \exp\left(CV\beta^{3A}e^{-\gamma_{\rm ord}E_*N}\right)
 \le e^{-(1-\xi)E_*N}.
$$

Indeed $\tau=1-\xi/2$ and
$E_*N/\log N\to\infty$ uniformly. The real orientation
and empty reflection bound $|Z_\eta|\le Z_4$ of
restoration §2 now prove (1).

For an open path with endpoint supports $X,Y$ of
radius at most $w$, normalize the deterministic lists
on these sets. With an internal pair or a residual,
expanding both columns into coordinates costs at most
$Cw^4\le C\beta^2$ by Cauchy–Schwarz. The extra polynomial
multipliers cost a bounded factor as ordinary entries.
The pair or residual gain pays this loss. For the
direct $Q_S$ keep the **whole** matrix element in
signed mesh (1), including the polynomial multipliers.
Summing over $b$ gives a bound per path of
$C_\sigma u^{-1}e^{-\tau E_*d(X,Y)}$.

For the general support partition each circle into
$\lfloor N/w\rfloor$ intervals of lengths $w$ or $w+1$,
possible since $w^2<N$. Use the products as boxes $T$.
For a matched pair extract its required exponential
at full support distance with rate $(1-\xi)E_*$.
The remaining kernel on boxes $T,T'$ is bounded by
$e^{-\xi E_* d(T,T')/2}$. At maximum cyclic box index
distance $j$ the site distance is at least
$w\max(j-1,0)$ and there are at most $C(1+j)^3$ boxes.
Since $E_*w\ge1/2$, both row and column sums are at
most $C_\xi$. Cauchy–Schwarz therefore costs at most
$C_\xi\|r_i\|_2\|r_j\|_2$ per matched pair after
summing the box restrictions. Sum the
$(2h)!/(2^h h!)$ matchings and use $Z_4/Z_\eta\le2$.
This proves (2).

For (3) expand the site rows into coordinates with
loss at most $\sqrt{12}$ each. Repeated coordinates
vanish. Start at the first unused coordinate and
sum the final inverse over the remaining distinct
external coordinates. Its end determines the matched
label. By the ordinary exponential on the final
$Q_S$ the sum is at most

$$
 \frac{C}{u}\sum_{j\ge0\ {\rm site\ shells}}
       (1+j)^3 e^{-(1/40000-\gamma_{\rm ord}) E_*j}
       \le C u^{-5} .
$$

The residual and internal pair sums are bounded
as before. Iterate on the unused labels. This sums
the matchings without a factorial. Actual lengths
dominate the minimum matching distance, proving (3).

## 5. The two unmodified Ward products

Set $3\mid N$, $\beta=4\log N$, $t=N/3$ now the physical
separation and $Z_N=Z_1$. Keep both temporal placements
of the clover outputs, the full probe at a point, the
spatial sink, and the two independent histories.
Use the full and electric readouts $c_i,e_i$ and the
centered unit difference $\partial_0^c$ in
[balanced derivatives (1)–(7)](wilson_balanced_derivatives_dec14.md)
**f41a57a5a74ffc8eea959369157cdefe5a646198**.
With $\widehat\delta_t$ the determinant and $P_t$ the
numerator,

$$
 \begin{aligned}
 \widehat\delta_t/Z_N^2&=c_1\partial_0^c e_1-c_2\partial_0^c e_2,\\
 P_t/Z_N^2&=(\partial_0^c c_1)(\partial_0^c e_2)
                 -(\partial_0^c c_2)(\partial_0^c e_1).
 \end{aligned}
$$

In the mass range of (1) we get the simultaneous bound

$$
 \boxed{\displaystyle
 \frac{1}{Z_N^2g^4}
 \left(\frac{|\widehat\delta_t|}{E_*+1/t}
       +\frac{|P_t|}{(E_*+1/t)^2}\right)
 \le C e^{-2(1-\xi)E_*t}
    \left(t^{-4}+
       \left(\frac{\ell}{\lfloor\beta^{1/12}\rfloor}\right)^{1/4}
    \right)^2 .}                                                     \tag{4}
$$

Indeed let $p_-$ denote odd thermal probability,
$x=e^{-(1-\xi)E_* N}$. The periodic and thermal ratios
to $Z_4$ both lie in $[1-x,1]$. Thus

$$
  0<2p_-=1-Z_{\rm periodic}/Z_1\le x/(1-x),\qquad
  a=\frac1N\log\frac{1-p_-}{p_-}
       \ge (1-\xi)E_* +\frac1N\log(2-3x)\ge(1-\xi)E_* .
$$

For strict positivity use balanced derivatives §1.
The smaller parity is now the odd one. In (6) there
for the eight-component physical current matrix $M(t)$
with each row divided by $g$, take $j=0,1$. The functions
$(v+1/t)^j e^{-vt}$ are nonincreasing for $v\ge0$
for these two orders. Consequently

$$
 \|(\partial_0^c)^j M(t)\|
 \le C(E_*+1/t)^j e^{-(1-\xi)E_* t}
                       (t^{-4}+\eta_N(m)),\qquad j=0,1,
$$

where $\eta_N(m)$ is the maximal cumulative spectral
error in the two conditional laws. Apply
[spectral rate (1)](wilson_spectral_rate_dec15.md)
**c5f9acd7ae0dde98a537873ceb39a8d85fe0964b**
and the bounded linear readouts of balanced derivatives
§4. This proves (4), including zero determinant.

Let $\alpha_*=2G_0+4I_W$ be the magnitude of the
[one-loop coefficient §1](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**.
For the **entire** cap $|m|\le1/2592$ and each fixed
$\kappa>0$ there is a fixed $K_*$ such that eventually

$$
 \boxed{\begin{gathered}
 \max\left(\frac{N^9|\widehat\delta_t|}{Z_N^2g^4},
           \frac{N^{10}|P_t|}{Z_N^2g^4}\right)\ge\kappa\\
 \Longrightarrow\qquad
 -K_*\sqrt{\ell/\beta}<m
      \le-\alpha_*g^2+C_\kappa g^{2+1/100}.
 \end{gathered}}                                                     \tag{5}
$$

Use (4) with $\xi=1/4$. Since $E_* N/\log N\to\infty$
uniformly on its mass range, the whole maximum tends
to zero there. Equivalently the lower bound for $Na$
above contradicts spectral rate (8) under either floor.
For the right endpoint apply [moving exclusion (2)](wilson_moving_exclusion_dec15.md)
**1404a44f59046f1b6c84db17166b9c9de54104bd**.
The two alternatives may alternate with $N$.

This sharpens the left endpoint of inner propagation
(6). The ratio of the new scale to the old one is

$$
 \frac{\sqrt{\ell/\beta}}{\beta^{-667/2000}\ell^{11/3}}
       =\beta^{-333/2000}\ell^{-19/6}\longrightarrow0 .
$$

Thus $\beta^\alpha |m|\to0$ for every fixed
$\alpha<1/2$ under either floor. The two sides
of (5) still have different powers. Both floors, the
negative retained sign, a common physical trajectory
and a two-sided one-loop law remain open.

[Finite checks](check_wilson_root_scale_dec15.py)
test ordered pair restoration, lifted levels, summation
powers, the box kernel and physical parity comparison.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
