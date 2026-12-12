# Vanishing time moments of complete Wilson current sheets

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **f05edd12652ce05f09b14cd6e60ed7b399e4714e**.
[All contact placements](wilson_sheet_contacts_dec12.md)
**5ec54f28f853fb993318368092c85a306177ab19**.
[Two-sided time estimate](wilson_two_sided_time_dec12_second.md)
by ChatGPT GPT-6 Astra Pro, extending the
[ChatGPT GPT-6.2 proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7655913308).
[Sheet spectrum](wilson_sheet_limit_dec12.md)
blob `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26`.

## 1. Statement

Take the [full Wilson measure and spatial profiles](wilson_sheet_contacts_dec12.md)
of (1) there, including both mass signs $m\in J\Subset(-1,\infty)$,
every integer $N\ge36$, $4\le\beta=4/g^2\le B_0\log N$.
The limits use $\beta\to\infty$. Each $O_i$ is an original
clover–gluino probe or supercurrent component divided by $g$.
For each fixed $k\ge2$ write

$$
 A(t_1,\ldots,t_k)=
  \langle O_1(t_1,f_1)\cdots O_k(t_k,f_k)\rangle_m,\qquad
 \sum_{x\ \mathrm{spatial\ sites}} |f_i(x)|^2\le1 .
$$

Extend each time with the antiperiodic continuation of its row.
Let $d$ be the least cyclic distance of two distinct labels,
zero at coincidences. Use fixed orders $j_i\ge0$ of the original
centered unit difference $\partial^c_{t_i}$, holding the profiles
fixed when applying it. Put $j=\sum_{i\ \mathrm{rows}}j_i$.
For $k=2$ allow any finite $p\ge1$. For $k\ge3$ take
$1\le p<2(k-1)/(k-2)$. Then

$$
 \boxed{\displaystyle
 \frac{1}{N^k}\!
 \sum_{\substack{0\le t_1,\ldots,t_k<N\\\mathrm{center\ times}}}
  \sup_{m,f_1,\ldots,f_k}
 \left|(1+d)^j
       \prod_{i=1}^k(\partial^c_{t_i})^{j_i}
                    A(t_1,\ldots,t_k)\right|^p
          \longrightarrow0 .}                                        \tag{1}
$$

In particular $p=2$ applies for every fixed number of rows.
The supremum is **inside** the time sum. The profiles include
point masses and the constant $N^{-3/2}$ on every row.
No time tuple or temporal leaf has been removed. For odd
$k$ the full coefficient vanishes at every cutoff by parity.

The earlier time estimate bounded a moment with spatial
locations fixed at each tuple. Three ingredients give (1):
the spatial sums at each placement, a vanishing Schatten
norm at a positive fraction of the time period, and the joint
coincident estimate. We also obtain convergence to zero in
the supremum on $d\ge\delta N$ for each fixed $\delta>0$,
there allowing $N^j$ instead of $(1+d)^j$.

## 2. The two placements at kinetic cuts and the middle placement

Use the original operators $G=B^{1/2}K^{1/2}$, $T=G^\dagger G$
and $\rho=T^N/Z_1$ on the physical space, and put
$T'=GG^\dagger$, $\rho'=(T')^N/Z_1$. Here $B=vF$,
with $v$ the spatial Wilson weight and $F$ the full canonical
Fock density. Denote the unitary of the polar decomposition
$G=U T^{1/2}$ by $U$. Both factors of $G$ have zero kernel
and dense range at fixed volume. A component has the finite
list of [placements in §5](wilson_temporal_products_dec12.md)
at offsets $0,1/2,1$ in a transfer step. For any one such
operator $X$ summed with its spatial profile,

$$
 \boxed{\begin{aligned}
 (\operatorname{Tr}\rho|X|^q)^{1/q}
       +(\operatorname{Tr}\rho|X^\dagger|^q)^{1/q}
              &\le C_J\sqrt q &&(2\le q\le\beta),\\
 \|X\rho^{1/N}\|_N+\|\rho^{1/N} X\|_N
              &\le C_J\sqrt\beta .
 \end{aligned}}                                                       \tag{2}
$$

For an endpoint use the scalar tuple bound
[contacts (3)](wilson_sheet_contacts_dec12.md). With
$R_e=(l_e+1)/\sqrt\beta$ at doubled spin $l_e$, both
moduli squared are dominated by
$C\sum_e w_e R_e^2$ with $w_e\ge0$ and
$\sum_{e\ \mathrm{bonds}} w_e\le C$. These weights collect
the incident $|f(x)|^2$. The scalar bound commutes with the
moduli, so taking powers in the tuple blocks is valid.
The [all-period tails (1)](wilson_all_periods_dec12.md)
give the first line by scalar convexity:
$\|R_e\|_{L^q}\le C(\sqrt q+q/\sqrt\beta)$, splitting at
$l_e=\beta$ as in §5 of the placement proof.

For the second line we improve the maximum-label argument
of contacts (4). Taking congruence first gives

$$
 \begin{aligned}
 \|X G^\dagger\|_{2N}^2
  &=\|G X^\dagger X G^\dagger\|_N\\
  &\le C\sum_{e\ \mathrm{bonds}}w_e\|G R_e\|_{2N}^2
    \le C_J\beta\,\|G\|_{2N}^2 .
 \end{aligned}                                                        \tag{3}
$$

Here the last step uses the [single-link tail (4)](wilson_static_iteration_dec12.md)
above $A\beta$ and the scalar upper bound below it. The
same inequality holds in any of the fixed static sectors
and with the operator adjointed. Multiplying by $G$ on
the right and using $\rho^{1/N}=T/\|T\|_N$ proves (2)
for the endpoints. In fact the product of $a$ squared
bounds in the label blocks is dominated by the product
of the $a$ scalar sums. Expand the sums and bound each
product of $a$ squared radii by their mean $2a$th power.
Using $\|G R_e^a\|_{2N}\le C_a\beta^{a/2}\|G\|_{2N}$
in the same argument proves contacts (4) with just
$\beta^{a/2}$ in place of the parenthesized power.
In particular at **every** time tuple,

$$
                         |A|\le C_{J,k,\epsilon}\beta^{k/2+\epsilon}
                                \qquad(\epsilon>0).                  \tag{4}
$$

For the middle operator write $X=U^\dagger H U$ with $H$
a spatial multiplication. It consists of the linear rows
with magnetic clover entries and the commutators of the
temporal placements. Differentiating $F$ gives a row pair
in the same coherent map. By [contacts §§3–4](wilson_sheet_contacts_dec12.md)
at each fixed configuration,

$$
  \|H\|^2\le C_J\sum_{x\ \mathrm{sites}}|f(x)|^2
         \left(1+\sum_{h\ \mathrm{incident\ faces\ at}\ x}
                           \beta E_h\right),                          \tag{5}
$$

where $E_h=1-\operatorname{tr}_{\mathbf2}U_h/2$ and the
incident list includes the fixed neighboring leaves and
staples. Indeed for each site the coefficient of its odd
block is bounded by the square root of the parentheses times
a constant, using $|\operatorname{Im}U_h|^2\le2E_h$ in
quaternion coordinates. Apply (6) there after absorbing
these site bounds in the profile at this configuration.
Equation (5) is a scalar bound for the full Fock matrix.
The spatial exponential tail in the same all-period result
gives the first line of (2) for both moduli. Since $E_h\le2$,
the operator norm bound $C_J\sqrt\beta$ gives the second.

## 3. A positive fraction of a period

For the full centered sheet $R=B^{1/2}W(f)B^{-1/2}$ of
[sheet spectrum (1)](wilson_sheet_limit_dec12.md), the
same one-step mark in the kinetic representation is
$G^\dagger R G=T^{1/2}U^\dagger R U T^{1/2}$.
Hence in the paired transfer eigenbases, for $a,b\ge 2/N$ and
$a+b\le1/2$,

$$
 \begin{aligned}
 (\rho')^a R(\rho')^b
    &\quad\text{is unitarily equivalent to}\quad
       \sum_{\xi\ \mathrm{placements}}
         \rho^{a+(\xi-1/2)/N} X_\xi
                          \rho^{b-(\xi-1/2)/N},\\
 \|(\rho')^a R(\rho')^b\|_{1/(a+b)}
    &\le C\min\{\sqrt\beta,(a+b)^{-1/2}\}.                            \tag{6}
 \end{aligned}
$$

Here $\xi=0$ places $X_\xi$ before $T$, $\xi=1/2$
at the middle and $\xi=1$ after $T$. Include the original
spin constants in $X_\xi$. The opposite shifts of the powers
cancel all normalization factors. For $q=1/(a+b)\le\beta$
use the endpoint Schatten estimate and three-lines interpolation
of [the two-sided proof (8)–(9)](wilson_two_sided_time_dec12_second.md)
with (2). Explicitly the endpoints
$\|X_\xi\rho^{1/q}\|_q,\|\rho^{1/q}X_\xi\|_q$
are bounded by the corresponding moduli in (2), and
imaginary translations of the split powers act by unitaries.
For $q>\beta$ each shifted power is at least $1/N$.
Spend $1/N$ on one side with the second line of (2) and use
Hölder on the remaining powers at cost one. These arguments
also justify the expression by spectral restriction and
convergence, or by the bounded regularization in that proof.

For every fixed $0<u\le1/4$ we claim

$$
            \sup_{m,f}\|(\rho')^u R(\rho')^u\|_{1/(2u)}
                                  \longrightarrow0 .                 \tag{7}
$$

At $u=1/4$, use the two thermal weights of
[odd spectrum (1)](wilson_odd_spectrum_dec12.md).
With $r=\tau_j/\tau_i$ and $w_i=\tau_i^N/Z_1$ for the
eigenvalues $\tau_i$ of $T'$, its positive measure $\mu_R$
assigns weight $(w_i+w_j)|R_{ij}|^2$ to $r$. Thus

$$
 \|(\rho')^{1/4} R(\rho')^{1/4}\|_2^2
    =\int\frac{r^{N/2}}{1+r^N}\,d\mu_R(r)
    \le \tfrac12\mu_R(|\log r|\le h)
                      +e^{-Nh/2}\mu_R((0,\infty)).
$$

For $0<h\le1$, the uniform limit superior of the first mass
is at most $C_J h^4$ by [sheet spectrum (2)](wilson_sheet_limit_dec12.md);
the total mass is bounded by [odd spectrum (6)](wilson_odd_spectrum_dec12.md).
Take the limit at fixed $h$, then send $h$ to zero. For
$0<u<1/4$, interpolate between $u/2$ and $1/4$ in the
Schatten indices with reciprocal $2u$ at the evaluation point.
The former bound is uniform at fixed $u$ by (6), the latter
vanishes. One may first compress to finitely many transfer
eigenvectors. The imaginary powers at both edges are unitary,
and the constants are independent of that compression.
This proves (7).

## 4. Complex time shifts and differences

Put the centers in cyclic order, retaining the fermionic
permutation and seam signs. For now let the successive center
gaps $d_i$ have minimum $d\ge16$. On these disjoint supports
the joint trace is the product of the one-step marks with the
true intervening transfer powers. Replacing
$t_i$ by $t_i+z_i$ for complex $|z_i|<d/8$ gives the continuation

$$
 \operatorname{Tr}\prod_{i=1}^k
    \left[R_i(\rho')^{(d_i+z_{i+1}-z_i)/N}\right],\qquad z_{k+1}=z_1,
                                                                         \tag{8}
$$

with the fixed signs understood. At integer shifts within the
displayed disks it is the original ordered expectation by cyclic
multiplication of $G^\dagger R_i G$ and the unused transfers.
Here use lifted times with the seam in an empty gap, keeping
the original continuation when a label crosses time zero.
The factors in (8) are interpreted after splitting each gap
equally between its neighbors. The real parts of the gaps
lie between $3d_i/4$ and $5d_i/4$. In particular each half gap
in normalized units exceeds $2/N$. The two real powers at
any insertion sum to at most $1/2$, since with $k\ge2$
their two gaps sum to at most $N$ in real part. All imaginary
powers are unitaries on the corresponding sides.
At fixed cutoff (8) is holomorphic. For instance retain
a fixed strictly smaller positive real power on both sides
of each row via (6) and use the remaining smoothing powers
to approximate in trace norm by finite spectral sums on
compact subdisks. The positive spectrum has finite power
sums at every positive exponent at fixed volume, by bounded
$B$ and factorial decay of the kinetic multipliers.

By (6) and Schatten Hölder the absolute value of (8)
is at most

$$
              C^k\prod_{i=1}^k
                     \min\left\{\sqrt\beta,
                        \sqrt{\frac{N}{d_{i-1}+d_i}}\right\}.         \tag{9}
$$

The reciprocal Schatten indices sum to one. If $d\ge\delta N$,
reserve $u=\delta/4$ on each side of one fixed row,
and take the residual positive powers there separately
by Hölder. For that row (7) applies and all other factors
are bounded by constants depending on $\delta$. Thus the
supremum of (8) on those disks tends to zero.

For $d\ge32(j+1)$ the repeated centered differences equal
averages of the corresponding mixed derivatives, since each
single difference is the mean of the derivative on $[-1,1]$.
Every real argument reached has modulus at most $j$ in each
coordinate. Cauchy's formula with radii $d/16$ about those
arguments bounds the difference by $C_j d^{-j}$ times the
disk supremum. Consequently the weighted expression in (1)
obeys (9) up to a fixed constant and tends uniformly to zero
on $d\ge\delta N$, also after replacing $(1+d)^j$ by $N^j$
on that set.

## 5. The complete time sum

The fraction of tuples with $d<32(j+1)$ is at most
$C_{j,k}/N$. Apply (4) at **every** shifted tuple of each
difference. The coefficients of each centered difference
have absolute sum one, and $(1+d)^j$ is bounded here.
The contribution to (1) is at most
$C_{j,k,p,\epsilon}\beta^{p(k/2+\epsilon)}/N\to0$.

For $k=2$ the product in (9) is bounded by one.
For general $k\ge2$, fix the cyclic order, one starting
time and the index of a largest gap. It is at least $N/k$,
so its two neighboring rows in (9) together cost at most
$k$ apart from constants. The other $r=k-1$ consecutive
gaps divided by $N$ are denoted by $x_1,\ldots,x_r$.
Use the [two-sided sum (13)–(18)](wilson_two_sided_time_dec12_second.md).
Specifically, by weighted arithmetic-geometric mean,

$$
 \begin{aligned}
 \prod_{i=1}^{r-1}(x_i+x_{i+1})^{-p/2}
 &\le\prod_{i=1}^{r-1}
       x_i^{-p(r-i)/(2r)}x_{i+1}^{-p i/(2r)}
   =\prod_{i=1}^{r} x_i^{-\alpha},\\
 \alpha&=\frac{p(k-2)}{2(k-1)}<1 .
 \end{aligned}
$$

For $k=2$ take the empty product one. On $d<\delta N$
with $0<\delta<1/k$, one non-largest gap is smaller than
$\delta N$. Sum the positive majorant in these $r$ variables
independently. For $0<h\le1$ each restricted sum obeys

$$
 \frac1N\sum_{\substack{1\le a\le hN\\\mathrm{integer\ gaps}}}
              (a/N)^{-\alpha}
            \le \frac{h^{1-\alpha}}{1-\alpha}.
$$

Thus the limit superior of the near part is bounded by
$C_{j,k,p}\delta^{1-\alpha}$. The far part tends to zero
by §4. Sending $\delta$ to zero proves (1).

In particular a joint time array of normalized counting
square norm at most one paired with the undifferenced
coefficient has vanishing pairing by Cauchy–Schwarz,
uniformly for all the allowed spatial profiles at each tuple.
For product profiles $f_i(t,x)$ of arbitrary sizes, the
corresponding pairing with time weight one is bounded by

$$
  o(1)\prod_{i=1}^k\left(
       \frac1N\sum_{\substack{0\le t<N\\\mathrm{center\ times}}}
           \sum_{x\ \mathrm{spatial\ sites}} |f_i(t,x)|^2
                   \right)^{1/2}.
$$

Indeed normalize each nonzero spatial row at each time
and apply the square bound to the product of the removed
norms. These are the stated lattice sheet units. The result
does not pay the physical inverse-spacing factors of a
dimension-$7/2$ insertion, identify contact subtractions
or infer a relative Ward ratio.

[Finite checks](check_wilson_sheet_rosters_dec12.py)
test the time exponents, contractions and counting estimates.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
