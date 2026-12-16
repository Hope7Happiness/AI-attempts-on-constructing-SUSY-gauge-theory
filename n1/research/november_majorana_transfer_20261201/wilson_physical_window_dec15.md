# Where the two Wilson energies must lie at the physical separation

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana C14 and C18
at B08, D01 and E07. Human operator Li Botao. OpenAI Codex GPT-6 /root,
analysis and exact diagnostics. 15 December 2026, Los Angeles.
Input main **587d1052ba508fb9ea28f99c89eb09eb8854f7e2**.

## 1. The original two signed energies

Use [Ward Gram §§1–2, (7)](wilson_ward_gram_dec14.md)
**1075468f60b03889e0ea8332514c6aca279911af** and
[the spectral rate (1), (8)](wilson_spectral_rate_dec15.md)
**c5f9acd7ae0dde98a537873ceb39a8d85fe0964b** at
**9e352ffb3a1acfe85bca2a97e8d50a960187408f**.
Keep the original signed Wilson–Majorana law and partition $Z_N$,
charge divisor, negative exponent, periodic links and spatial spin,
antiperiodic time spin, $3\mid N$, $t=N/3$, $\beta=4/g^2=4\log N$
and $|m|\le1/2592$. Both placements, all outputs divided by $g$,
the spatial sink, point probe and both independent integrations
in the two Ward products are retained.

For signed transition energies $E,E'$ use $v=NE$, $v'=NE'$,
$x=\sinh E$, $y=\sinh E'$, $f_t(E)=e^{-tE}/(1+e^{-NE})$ and
$K=f_t(E)f_t(-E')-f_t(-E)f_t(E')$. In the positive spin half
use the two-weight adjoint measures $\mu,\mu_{\rm E}$ of the
full and electric rows and their real mixed measure $\omega$.
For the original Wronskian $W$, determinant $\widehat\delta$
and numerator $P$, Ward Gram (2) gives

$$
 \begin{aligned}
 \frac{NW}{g^4}&=\iint N(x-y)K\,d\mu(E)d\mu(E'),\\
 \frac N{Z_N^2g^4}\binom{\widehat\delta}{NP}
      &=2\iint Nx\binom{1}{Ny}K\,d\omega(E)d\mu(E'),\qquad
 \left|\frac{d\omega}{d\mu}\right|^2d\mu\le d\mu_{\rm E}.
 \end{aligned}                                                       \tag{1}
$$

Here $N(x-y)K\ge0$. Take **either** fixed floor with $\kappa>0$,

$$
 j=1:\quad \frac{N|\widehat\delta|}{Z_N^2g^4}\ge\kappa N^{-8},
 \qquad
 j=2:\quad \frac{N^2|P|}{Z_N^2g^4}\ge\kappa N^{-8}.
$$

Let $p$ be the smaller thermal parity probability, $X=\log((1-p)/p)$
and $u=((1+\log\beta)/\lfloor\beta^{1/12}\rfloor)^{1/4}$.
By spectral rate (8), $0\le X\le13\log N$ eventually.

The [logarithmic window proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7700154288)
uses separate intervals of radius $120\log N$ in $v$.
We first retain the dependence on parity, the two signs and
the sum of the two absolute energies.

## 2. The cost of either orientation

Put $h(v)=(X-|v|)_+$, where $b_+=\max(b,0)$, and let
$B$ denote $|v|\le120\log N$. For each diagonal measure
$\lambda=\mu,\mu_{\rm E}$,

$$
                    \int_B e^{h(v)}\,d\lambda(E)\le C u .           \tag{2}
$$

Indeed on $B$ the unweighted mass is at most $C u$ by spectral
rate (1) and the free edge estimate in
[balanced derivatives (1)–(4)](wilson_balanced_derivatives_dec14.md)
**f41a57a5a74ffc8eea959369157cdefe5a646198**. For each transition
with thermal weights $w_i,w_k$ the two states are of opposite
parity. Write $w_{\rm r}$ for the weight of the state in the
less probable parity. On $|v|\le X$,

$$
 e^{X-|v|}(w_i+w_k)\le 2e^X w_{\rm r}.
$$

Sum the conditional direct and adjoint masses over $B$ at that
parity to cover either orientation. Each is at most
$C[(120\log N/N)^4+u]$ and $e^Xp=1-p$. This proves (2).
It also holds for $\lambda=|\omega|$ by (1) and Cauchy–Schwarz.

Write $H$ for the following scalar on the two-energy plane,

$$
 H=|v|+|v'|+\mathbf1_{\{vv'>0\}}\min(|v|,|v'|)
                       +3h(v)+3h(v').
$$

Indeed the larger of the two thermal products in $K$ equals

$$
 \frac{\exp[-(H-3h(v)-3h(v'))/3]}
        {(1+e^{-|v|})(1+e^{-|v'|})}.
$$

Their ratio in descending order is $e^{|v-v'|/3}$. In particular

$$
 |K| e^{-h(v)-h(v')}
       \le e^{-H/3}\min(1,|v-v'|/3),\qquad
 H\ge2X+\big||v|-X\big|+\big||v'|-X\big|.                            \tag{3}
$$

In the same open half-line $H\ge3X$. To see this, for
$0\le r\le s$ the sum $2r+s+3(X-r)_++3(X-s)_+$
is minimized at $r=s=X$.

For a sufficiently large constant $C_\kappa$ put

$$
 L=24\log N+3j\log\log N+6\log u+C_\kappa .
$$

In the chosen component of (1) **the integral of the absolute
integrand over $H>L$ is at most $\kappa N^{-8}/4$** for all
sufficiently large $N$. Outside $B\times B$ use
$(1+N|\sinh E|)f_t(\pm E)\le C e^{-|v|/6}$ for $N\ge36$,
since $N|\sinh E|\le |v| e^{|v|/N}$.
The total masses are bounded, so this costs $C N^{-20}$.
On $B\times B$ use (2)–(3) and $N|x|\le2|v|$,
$N|y|\le2|v'|$. The cost there is at most

$$
 C u^2 \sup_{H>L}(1+H)^j e^{-H/3}
       \le C' e^{-C_\kappa/3}N^{-8},
$$

since $L/\log N\to24$. In particular $2X\le L$.
The region $H\le L$ lies in $B\times B$ and satisfies

$$
 \boxed{\begin{aligned}
  (2X-L/2)_+\le |v|,|v'|&\le L-X,\\
  \min(|v|,|v'|)&\le L/2,\qquad
  vv'<0\quad\text{if }3X>L .
 \end{aligned}}                                                      \tag{4}
$$

For the lower bound a value $|v|<X$ costs $X+2(X-|v|)$
in its own term, and the other term costs at least $X$.
Zero with any sign of the other energy also costs at least $3X$.

## 3. Two intervals without an engineering diagonal bound

Let $I$ be the closed interval $|v|\le L-X$ and let $M_F,M_E$
be the masses of $\mu,\mu_{\rm E}$ there, respectively.
All intervals in this section refer to the variable $v=NE$.
Integrating (1) over $H\le L$, the scalar kernels of both
components are uniformly bounded since
$(1+N|\sinh E|)f_t(\pm E)\le C$. Hence

$$
 \begin{aligned}
 c_\kappa N^{-8}&\le M_F\sqrt{M_F M_E},\qquad M_F+M_E\le C u,\\
 M_F^3 M_E&\ge c_\kappa N^{-16},\qquad
 \max(M_F,M_E)\ge c_\kappa N^{-4},\\
 M_F&\ge c_\kappa N^{-16/3}u^{-1/3},\qquad
 M_E\ge c_\kappa N^{-16}u^{-3}.                                      \tag{5}
 \end{aligned}
$$

There are two disjoint subintervals of $I$ at distance
at least $c_\kappa N^{-8}u^{-2}$ with product of full masses
at least $c_\kappa N^{-16}u^{-2}$. Each carries full mass
at least $c_\kappa N^{-16}u^{-3}$.

In fact the strip $|v-v'|\le d$ costs at most $C d u^2$
in the chosen component by the thermal ratio in (3) and
the bounded kernels with $K$ replaced by the sum of its
products. Choose $d=c_\kappa N^{-8}u^{-2}$ with a sufficiently
small positive coefficient. Let $J$ be $H\le L$, $|v-v'|>d$.
On $J$ the absolute integral is at least $\kappa N^{-8}/2$.
By (1) and Cauchy–Schwarz,

$$
 c_\kappa N^{-16}\le
   (\mu\otimes\mu)(J)(\mu_{\rm E}\otimes\mu)(J)
 \le C u^2(\mu\otimes\mu)(J).
$$

Take a median of $\mu$ restricted to $I$.
At least one member of every pair in $J$ is farther than
$d/2$ from the median. One of the two outer intervals has
mass at least $(\mu\otimes\mu)(J)/(4M_F)$. The opposite
closed half through the median has mass at least $M_F/2$.
This proves the product bound, allowing atoms at the median.
These distances can shrink and the intervals can move.

Finally let $\alpha_*>0$ be the full one-loop coefficient
of [one-loop exclusion (1)–(4)](wilson_one_loop_exclusion_dec13.md)
**8356333b95a52ba2c8135ff5ea0c855ca514ebca**. Along any sequence
of floor points $m/g^2$ has upper limit at most $-\alpha_*$.
Thus $|\log(1+m)|\ge c g^2$ eventually for every fixed
$0<c<\alpha_*$. The two free branches at this same mass
have no weight in $I$ by their rest gap.
By (5) one of the finitely many unit full or electric rows
carries at least $c_\kappa N^{-4}$ there, including its
fixed polarization norm in the constant. Subtract the
cumulative values at the right endpoint and the left limit
at the left endpoint. For actual and free two-weight laws
$\mu_z,\nu_z$ at unit polarization $z$ this gives the **unpadded**
bound

$$
 \sup_{z,b}\left|\mu_z((-\infty,b])-\nu_z((-\infty,b])\right|
                   \ge c_\kappa N^{-4}.                             \tag{6}
$$

## 4. Wronskian and mixing when the parity bound is nearly attained

The following inequalities hold under the selected floor,

$$
 \boxed{\displaystyle
 c_\kappa\frac{N^{-16}e^{2X/3}}{u^2(1+X)^{2j-1}}
          \le\frac{NW}{g^4}\le C u^2(1+X)e^{-2X/3}.}                 \tag{7}
$$

The upper bound uses (1)–(3) and the tail outside $B\times B$
as in §2. The tail $C N^{-20}$ is absorbed using $X\le13\log N$.
For the lower bound restrict the chosen component of (1) to
$H\le L$ as above. Separate the positive factor
$\sqrt{N(x-y)K}$ by Cauchy–Schwarz, with zero integrand on the
diagonal. This gives

$$
 c_\kappa N^{-16}
 \le\frac{NW}{g^4}
 \iint_{H\le L}
     (Nx)^2(Ny)^{2j-2}\frac{K}{N(x-y)}
                            \,d\mu_{\rm E}(E)d\mu(E').
$$

Using (3) and $N|x-y|\ge|v-v'|$, the kernel after transferring
$e^{h(v)+h(v')}$ to the measures is bounded by

$$
 C\,\frac{(1+H)^{2j}e^{-H/3}}{1+|v-v'|}
              \le C'(1+X)^{2j-1}e^{-2X/3}.
$$

Indeed if $H\ge5X/2$, the excess over $2X$ absorbs all
additional powers. Otherwise the energies have opposite
signs and $|v-v'|\ge 2X-(H-2X)\ge3X/2$. This proves (7).

Suppose in addition $L-2X$ stays bounded above by a fixed
constant. Then $X/\log N\to12$ and

$$
 c N^{-8}\le u^2(1+X)^j e^{-2X/3}\le C N^{-8}.
$$

On $H\le L$ the energies must lie on opposite sides in
$|v-X|\le C$ and $|v+X|\le C$, in either order.
The scalar kernel there is at most $C(1+X)^j e^{-2X/3}$
by the exact thermal products, since $|v|,|v'|\ge X-C$.
The retained integral therefore requires a product of
mixed variation on one interval and full mass on the other
of at least $c u^2$ in at least one orientation. By (1)–(2)
**both intervals have full mass at least $c u$** and at least
one has electric mass at least $c u$. For $j=1$, (7) gives
$c N^{-8}\le NW/g^4\le C N^{-8}$. The original determinant
and numerator obey the respective upper bounds
$C u^2(1+X)^j e^{-2X/3}$ in the scaled units of (1), by
(2)–(3) for either component. Thus at the determinant floor
in this regime, the original fit in Ward Gram §4 satisfies

$$
 c\le |2-A|=\frac{Z_N^2W}{|\widehat\delta|}\le C,\qquad
        N|\mathfrak m|=\frac{N|P|}{|\widehat\delta|}
                                     \le C(1+X).
$$

These conclusions require no assumed diagonal upper rates at
$\lfloor N/6\rfloor$. They do require a floor and, for the last
claims, the additional bounded difference $L-2X$.

## 5. Integer time differences in the exclusion strip

The [parity observation by Li Botao and ChatGPT GPT-6 Astra Pro](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7699963716)
follows from spectral rate (8) and one-loop exclusion (2).
Here we also verify the [integer difference argument by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7701914011).
It gives the derivative prefactor even when no floor holds.

Use the original eight-output transfer form $M(s)$ of one-loop
exclusion. For each unit row $z$, $z^\dagger M(s)z$ is a
positive mixture of $e^{-sE}$ with weights independent of $s$.
For integer $k\ge1$,

$$
 k|\sinh E|\le|\sinh(kE)|\le\cosh(kE),\qquad
 |z^\dagger\partial_0^c M(t)z|
 \le\frac{z^\dagger[M(t-k)+M(t+k)]z}{2k}.
$$

For $E\ne0$ the quotient $\sinh(kE)/\sinh E$ is the sum
of $k$ exponentials with exponents $(k-1)E,(k-3)E,\ldots,(1-k)E$.
Pair reciprocals and use the centered unit difference.
The assertion at zero follows directly. Take fixed
$0<c<c'<\alpha_*$, $m+c g^2>0$. With $a=\log(1+m+c g^2)$
on the small branch and the fixed positive exponent of
one-loop exclusion on its other branch, $0<a\le1$.
Take $k=\lfloor\min(N/12,1/a)\rfloor$. Then $ak\le1$,
$1/k\le2(a+12/N)$ and $4\le t-k<t+k\le N/2$.
By (2) of that proof and Hermiticity,

$$
 \begin{aligned}
 \|\partial_0^c M(t)\|&\le C_{c,c'}(\log N)^2(a+12/N)e^{-at},\\
 \frac1{Z_N^2g^4}\left(\frac{N|\widehat\delta|}{Na+12}
          +\frac{N^2|P|}{(Na+12)^2}\right)
       &\le C_{c,c'}(\log N)^4 e^{-2Na/3}.
 \end{aligned}
$$

The second line follows by expanding the two products in
balanced derivatives §4. Under either floor,
$2Na/3\le8\log N+4\log\log N+j\log(Na+12)+C_{c,c',\kappa}$.
Absorb the last logarithm first to get $Na=O(\log N)$,
then substitute. This excludes the fixed positive branch and gives

$$
 m\le-cg^2+\exp\left(
       \frac{12\log N+(6+3j/2)\log\log N+C_{c,c',\kappa}}{N}
               \right)-1 .
$$

The inequality is automatic for $m+c g^2\le0$. The constants
are for fixed $c,c'$. Taking a larger fixed $c$ already excludes
the whole strip $m\ge-c_0g^2$ eventually for every $c_0<c$.
No control as $c$ approaches $\alpha_*$ follows from this step.

[Exact diagnostics](check_wilson_physical_window_dec15.py)
test the thermal orientations, parity weights, pair restrictions,
median argument, mixed Gram inequality and discrete differences.
A physical determinant floor, the mixed sign and a common
regular mass trajectory remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
