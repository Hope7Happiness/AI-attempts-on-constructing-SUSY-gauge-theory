# Counting complex zeros of the actual Ward polynomials near the signed mass search

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana, C14/C18 at the [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) B08 interface.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **3e219cd4244fdb40c252ff0aa2697d4fa638cf06**.
[Leading coefficients](wilson_leading_pressure_dec12.md)
**bd6fa51405f7a1e0d809066b6c435d500f00e602**.

## 1. Full polynomials

Use exactly [the B08 data and polynomials (1)](wilson_leading_pressure_dec12.md).
In particular $3\mid N$, $V=N^4$, $t=N/3$, $\beta=4\log N$
and the two signed integrations are independent. Also use the
[original quotient-response numerator (4)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_actual_tuning_20261128/tuning/sources/full_ward_numerator_calibration.md)
$P'\widehat\delta-P\widehat\delta'$, with prime the additive
mass derivative. In this proof let $Q$ range over the following
four ordinary polynomials. The column $b$ counts full partition
factors and $d$ is the degree.

| $Q$ | $b$ | $d$ |
|---|---:|---:|
| $Z_N$ | 1 | $6V$ |
| $P$ | 2 | $12V-2t$ |
| $\widehat\delta$ | 2 | $12V-2t-1$ |
| $P'\widehat\delta-P\widehat\delta'$ | 4 | $24V-4t-2$ |

For some absolute $s_0>0$, all sufficiently large $N$ and
$\beta^{-1/10}\le s\le s_0$ we prove

$$
 \boxed{\displaystyle
 \#\{m\in\mathbb C:\ |m|\le s,\ Q(m)=0\}\le C V s^4 .}              \tag{1}
$$

Zeros count with multiplicity. At $s=\beta^{-1/10}$ this is a
vanishing fraction of each full degree. We prove a local
factorization with a quantitative lower estimate as well. It
will allow real intervals much shorter than $\beta^{-1/10}$.

## 2. Comparing full minors to a common matrix

Write $D=D_W(m;U)$, the [original Wilson matrix (2)](../stage30_20261124/wilson/ward/current_and_ward.md)
at possibly complex mass, and $D_{\rm f}$ for its free value.
The scalar $p_{\rm f}(m)=\operatorname{Pf}(C D_{\rm f})/
\operatorname{Pf}(C)$ is monic in $m$. We first give a bound
for one vacuum or two-row minor. For any invertible comparison
matrix $D_*$ on the $n=12V$ coordinates put
$A=(D-D_*)D_*^{-1}$. With $W_k$ the undivided
maximum for $2k$ unit rows, $k=0,1$, one has

$$
 W_k\le|\det D_*|^{1/2}\,\|D_*^{-1}\|^k
  \exp\left[\tfrac12(k+\operatorname{ReTr} A)
                     +\tfrac14\|A\|_{\rm HS}^2\right].               \tag{2}
$$

Indeed by the [skew-block calculation](physical_1212/signed_radius.md)
$W_k^2$ is the product of the $n-2k$ largest singular values of
$D$, since the charge matrix is unitary. Complex skew symmetry
of $CD$ is unchanged at complex mass. This product is the operator
norm of the corresponding exterior power. Apply submultiplicativity
to $(1+A)D_*$. For the first factor use
$\log x\le (x^2-1)/2$ for its retained singular values and bound
their sum of squares by the full squared Hilbert–Schmidt norm
$n+2\operatorname{ReTr}A+\|A\|_{\rm HS}^2$. This proves (2)
without inverting an interacting matrix, including at a zero.

Write $E$ for the sum of the $6V$ fundamental half-trace
deficits. By [the periodic quaternion frame (1)](../overlap_adjoint_20261205/quaternion_averaged_gauge_frame.md)
at blob `758052dfaf547cfd86084803f55afc19a83d09f7`, choose a gauge
in which the sum of squared adjoint link chords in Hilbert–Schmidt
norm is at most $C(V/N^2+\sqrt{V E})$. That geometric estimate
uses arbitrary periodic fundamental links, with no collar or
restriction on the period. All rows transform with the fermions.

Both comparison matrices used below are color scalar and
diagonal on the thermal grid. Suppose

$$
  \frac1V\sum_{p\ \mathrm{thermal\ momenta}}\|D_*^{-1}(p)\|^2\le C .
                                                                    \tag{3}
$$

Then for $A_1=(D-D_{\rm f})D_*^{-1}$ one has

$$
 |\operatorname{Tr}A_1|+\|A_1\|_{\rm HS}^2
                   \le C(V/N^2+\sqrt{V E}).
$$

In fact a plane wave of norm one after $D_*^{-1}$ carries
amplitude at most $\|D_*^{-1}(p)\|/\sqrt V$ per site. Square
the sum of eight hopping errors by Cauchy–Schwarz, sum over
sites and use (3). In the trace each color difference has
trace minus one half its squared adjoint chord. Sum the first
power of the inverse by (3). This proves the claim for the
periodic spatial and antiperiodic temporal waves.

Every factor $\exp[C(V/N^2+\sqrt{VE})]$ costs at most
$\exp(C'V/\sqrt\beta)$ in the pure gauge mean. Indeed
$C\sqrt{VE}\le C^2 V/(2\sqrt\beta)+\sqrt\beta E/2$.
By Hölder and [the pure half-coupling comparison used in §3](wilson_all_periods_dec12.md),

$$
 \mathbb E_{\rm g} e^{\sqrt\beta E/2}
       \le (\mathbb E_{\rm g} e^{\beta E/2})^{1/\sqrt\beta}
       \le 2^{9 V/\sqrt\beta}.
$$

For each hatted current readout there is only a constant times
$W_1$ before integration using the two spatial profiles
$N^{-3/2}$, which by translation give its true integral.
Indeed the row bound is $\sqrt{96}$ by
[the clover calculation (9)–(10)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md)
and the centered difference has absolute coefficient sum
one. The comparison is an upper bound after integrating the
absolute value. All lower estimates below concern the original
signed polynomials.

## 3. The circle in the hopping variable

Set $z=4/(4+m)$ and use the free hopping operator $H$ with
$D_{\rm f}=(4+m)1-H$. Its eigenvalues on a wave $p$ are

$$
 \sum_{\mu\ \mathrm{axes}}\cos p_\mu
            \ \pm i\sqrt{\sum_{\mu\ \mathrm{axes}}\sin^2p_\mu}.
$$

Their modulus is at most four. For $|z|<1$ the free
polynomial has no zero. For all $|z|\le1$ with $z\ne0$,
(3) holds for $D_*=D_{\rm f}$, uniformly even near the two
real endpoints $z=\pm1$. We include the proof of this
complex-mass property since the real gap estimate alone
does not give it.

Let $\lambda$ be one of the displayed eigenvalues divided
by four. The identity
$16(1-|\lambda|^2)=2\sum_{i<j\ \mathrm{axis\ pairs}}
(1-\cos p_i\cos p_j)$ shows that equality in $|\lambda|\le1$
is possible only at the two corners with all coordinates zero
or all $\pi$. Neither is a thermal wave. At the second corner
even $N$ excludes temporal $\pi$ and odd $N$ excludes spatial
$\pi$. Both distances are at least $\pi/N$ on the grid.
Outside fixed small neighborhoods the bound follows by
compactness. Near either corner write $r$ for distance to it.
Then $1-|\lambda|\ge c r^2$, and the argument of $\lambda$
differs from the corner argument by $\pm r/4+O(r^3)$
modulo $2\pi$, by expanding the cosine sum and sine norm.
It suffices to take $1/2\le|z|\le1$. Let $\phi$ be the
unsigned circular distance of $\arg z$ from the negative
of the corner argument. The identity for
$|1-z\lambda|^2$ in polar coordinates gives

$$
        |1-z\lambda|\ge c(r^2+|r/4-\phi|).
$$

Indeed angular distance dominates the difference of the two
unsigned angles and the $O(r^3)$ error is absorbed by the
radial bound.

On a dyadic shell $h\le r<2h$ count waves with
$|r/4-\phi|\le w$. Their number divided by $V$ is at most
$C h^3(w+1/N)$, by enclosing their grid cells in the thickened
annulus, since each nonempty shell has $h\ge\pi/(2N)$.
Start at $w=h^2$ and double $w$ in successive bands. The
inverse-square sum divided by $V$ on that shell costs at most

$$
 C h^3\sum_{\substack{j\ge0\\\mathrm{dyadic\ angular\ bands}}}
 \frac{2^j h^2+1/N}{(2^j h^2)^2}
      \le C(h+1/(Nh)).
$$

The dyadic sum over $h$ is bounded. This proves (3) and
also gives $\|D_{\rm f}^{-1}\|\le C N^2$ by the pointwise
radial bound.

For each row of the table define the holomorphic function

$$
 F_Q(z)=(4/z)^{6bV-d}
           \frac{Q(4/z-4)}{Z_{\rm g}^b p_{\rm f}(4/z-4)^b}.
$$

Its value at zero is the leading coefficient divided by
$Z_{\rm g}^b$, strictly positive by (1)–(2) of the
leading-coefficient proof and the monic vacuum. For the
response numerator the leading coefficient is the product
of the two leading coefficients since the degrees differ
by one. Thus $\log F_Q(0)\ge-CN$.
For $\rho=4/(4+s)$ the previous bounds imply

$$
                \log |F_Q(z)|\le CV/\sqrt\beta,\qquad |z|=\rho .    \tag{4}
$$

For the vacuum and the two determinants apply (2)–(3) and
the pure mean estimate directly. The factor $(4/\rho)^{6bV-d}$
costs $O(N)$ in log. For the response differentiate each
of the two determinants by Cauchy's formula on the mass circle
of radius $N^{-4}$ around the given mass. The shifted masses
still have $|4+m|\ge4$, and the change of $\log|p_{\rm f}|$
is at most $C V N^2 N^{-4}$ since the derivative is bounded
by $6V\|D_{\rm f}^{-1}\|$. This and the cost $4\log N$
of one differentiation fit in (4).

The circle mean of $\log|F_Q|$ is at least $\log F_Q(0)$ by
subharmonicity. Consequently the integral of its negative part
with normalized angle is at most $CV/\sqrt\beta$. On the arc
$|\arg z|\le s/16$ there is a point with
$\log|F_Q(z)|\ge-CV/(s\sqrt\beta)$. Its mass $m_0$ satisfies

$$
 |m_0-s|\le s/2,\qquad
 \log\left|\frac{Q(m_0)}{Z_{\rm g}^b p_{\rm f}(m_0)^b}\right|
                    \ge -C V s^4 ,                                  \tag{5}
$$

since $s^5\ge\beta^{-1/2}$ and $6bV-d=O(N)$. The point
may depend on $Q$. It is not assumed real.

## 4. A common comparison through the pole

Order the thermal momenta in the principal cube.
Use a fixed $K$ large enough that on $|p|>Ks$ the singular
values of $D_{\rm f}(0;p)$ exceed $80s$. This is possible
by [the free bound (2)](thermal_mass_response_dec12.md).
Take $s_0$ small enough that $K s_0<1$. For $|m|\le 32s$
use as $D_*$ the matrix with free wave blocks on $|p|>Ks$
and scalar $s$ times the identity on $|p|\le Ks$. It is
invertible. Its determinant square root is the nonvanishing
analytic function

$$
 L_s(m)=
 \prod_{\substack{|p|\le Ks\\\mathrm{thermal\ waves}}} s^6
 \prod_{\substack{|p|>Ks\\\mathrm{thermal\ waves}}}
 \left[\left(m+\sum_{\mu\ \mathrm{axes}}(1-\cos p_\mu)\right)^2
              +\sum_{\mu\ \mathrm{axes}}\sin^2 p_\mu\right]^3 .
$$

This is a comparison in the proof. No Fourier modes are
removed from the actual integral. On the upper band the
inverse costs at most $C/|p|$ by the singular-value
perturbation inequality. The lower band has at most
$C V s^4$ waves, with inverse norm $1/s$. Hence (3) holds
and $\|D_*^{-1}\|\le C/s$. The extra term
$(D_{\rm f}-D_*)D_*^{-1}$ has bounded norm and rank at most
$C V s^4$. Therefore (2) and the trace and square estimates
give

$$
 \log\left|\frac{Q(m)}{Z_{\rm g}^b L_s(m)^b}\right|
                 \le C V s^4,\qquad |m|\le30s .                      \tag{6}
$$

Here $1/\sqrt\beta\le s^5$. For the derivative use the same
radius $N^{-4}$ as in (4) and
$|L_s'/L_s|\le C V/s$ on $|m|\le32s$. At the witness (5)
the lower-band singular values of $D_{\rm f}$ lie between
$s/2$ and $C_K s$, the first bound by $\operatorname{Re}m_0
\ge s/2$ and accretivity of the massless Wilson form.
Consequently (5) holds with $L_s$ in place of $p_{\rm f}$,
after changing the constant.

## 5. Zeros and the regular factor

For each $Q$ choose a radius $r$ between $10s$ and $12s$
with no zero on the boundary about $m_0$. Write $m_j$ for
the zeros of $Q$ in this disk, with multiplicities.
In the disk with center $m_0$ and radius $24s$, (6) and
the last lower estimate show by Jensen's formula that

$$
       (\log 2)\,\#\{m_j\}\le C V s^4 .                              \tag{7}
$$

One may use a slightly larger radius avoiding boundary
zeros, still within $|m|\le30s$. The smaller disk contains
$|m|\le s$, proving (1).

There is a holomorphic function $G_Q$ on $|m-m_0|<r$ such
that for $|m|\le 4s$,

$$
 \boxed{\begin{aligned}
  \frac{Q(m)}{Z_{\rm g}^b L_s(m)^b}
        &=\exp G_Q(m)
        \prod_{j\ \mathrm{zeros\ in\ the\ disk}}
                       \frac{m-m_j}{32s},\\
  |\operatorname{Re}G_Q(m)|+s|G'_Q(m)|&\le C V s^4 .
 \end{aligned}}                                                      \tag{8}
$$

To verify this, set $w=m-m_0$, $a_j=m_j-m_0$. Divide
the left side by the product of
$r(w-a_j)/(r^2-\overline{a_j}w)$. Each has unit modulus
on the chosen boundary. The quotient is holomorphic and
nonzero on the closed disk. Its logarithm has real part
bounded above by $CVs^4$ by the maximum principle and bounded
below at zero by $-C V s^4$, since the removed factors have
modulus at most one there. Harnack's inequality on the
positive harmonic difference from the upper bound gives
absolute real-part bound $C' V s^4$ at $|w|\le 8s$.
The gradient at $|w|\le 6s$ is bounded by $C'' V s^3$ by
the disk Poisson formula with radius $s$ around that point.
Finally the ratios $32sr/(r^2-\overline{a_j}w)$ have
modulus between fixed positive constants there and log
derivative bounded by $C/s$. Add their holomorphic logs
using (7) to obtain (8). Only the real part and derivative
of the logarithm matter. The choice of branch has no effect.

The same $L_s$ occurs with power two in both Ward polynomials.
It cancels identically from the mass quotient. Bounds (7)–(8)
do not tell which zeros are real, separate a common zero,
or assign an endpoint sign.

[Finite checks](check_wilson_ward_zero_count_dec12.py)
test the free corner identity, full and complementary minors,
circle reversal, response degree and disk factors.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
