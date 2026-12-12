# Subexponential bounds on the highest coefficients of both Wilson Ward polynomials

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana, C14/C18 at the [#149](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/149) B08 interface.
Li Botao, human operator. OpenAI Codex GPT-6, /root, derivation.
12 December 2026. Input main **3e219cd4244fdb40c252ff0aa2697d4fa638cf06**.

## 1. Coefficients and normalizations

Use the [original B08 family (1)–(3)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_bv_current_defect_20261201/mass/complete_heavy_mass_polynomial_margin.md),
$3\mid N$, $N\ge36$, $V=N^4$, $t=N/3$, $\beta=4/g^2=4\log N$,
periodic space and gauge fields, antiperiodic temporal spin,
one Wilson adjoint Majorana gluino, negative exponent,
$d_C\lambda=d\lambda/\operatorname{Pf}(C)$. Denote the original
vacuum by $Z_N$, its pure Wilson integral by $Z_{\rm g}$, and keep
the complete integrated products
$P=Z_N^2(s_2\tau_1-s_1\tau_2)$ and
$\widehat\delta=Z_N^2(c_1\tau_2-c_2\tau_1)$.
At the same frozen pin the exact
[numerator (3)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_actual_tuning_20261128/tuning/sources/full_ward_numerator_calibration.md)
and [determinant (10)–(13), (18)–(20)](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/9942eea8a4cdf52620a997b54ae41ccb4e47ddd1/n1/research/cliff40_20261126/15/b08_physical_conditioning_20261128/inputs/absolute_original_determinant_anchor.md)
give

$$
 \begin{aligned}
 [m^{12V-2t}]P&=-2B(t-1)E(t-1),\\
 [m^{12V-2t-1}]\widehat\delta&=-4B(t)E(t-1).
 \end{aligned}                                                       \tag{1}
$$

These are the exact leading terms in the bare mass $m$.
The cited blobs are `7045cdbdfecc4a2fb134032bbe202d44d89764ef`
and `78763b28c179c38dea01e473f99fcab8df8c4a31` respectively.
Here $B(u)$ and $E(u)$ are unnormalized pure gauge integrals.
They contract the magnetic or electric clovers at one spatial
point separated by $u$ steps, along the straight adjoint time
line, summed over the three planes of that type. Both integrals
in each product are independent. The pure gauge measure appears
by extracting the highest coefficient of the original Pfaffian.

Set $R=\lfloor\beta^{1/100}\rfloor$. For $Q=P,\widehat\delta$
with its respective degree $d$ in (1), we prove for all
sufficiently large $N$,

$$
 \boxed{\displaystyle
 c g^4 R^{-8} e^{-C N/R}
       \le \frac{[m^d]Q}{Z_{\rm g}^2}\le C g^4 .}                     \tag{2}
$$

The exponent here is sublinear in time. The earlier explicit
all-cutoff lower estimates (5) of the B08 family remain in
force. Equation (2) improves the asymptotic scale and will be
used to propagate magnitude information from large mass.

## 2. A pure gauge estimate for the two transported clovers

Use the [original four leaves (4)](../stage30_20261124/wilson/ward/current_and_ward.md).
For $U_f=q_{0,f}1-i\boldsymbol q_f\cdot\boldsymbol\sigma$ with
Pauli matrices $\boldsymbol\sigma$, let
$x_f=\sqrt\beta\,\boldsymbol q_f$. In the basis
$-i\sigma_j/2$, $j=1,2,3$, the components of $F/g$ are
the averages with weight $1/4$ of the four $x_f$ transported
to the clover base. Indeed $U_f-U_f^{-1}=-2i\boldsymbol q_f\cdot
\boldsymbol\sigma$ and $g=2/\sqrt\beta$. In each dot product
transport the second clover to the first. For the comparison
replace the $x_f$ by a periodic real Gaussian with three independent
columns of covariance the orthogonal projection onto linear link
curls in the Euclidean face norm. Leave out the transports in this
Gaussian only.

Let $H(u)$ denote either $B(u)/(g^2 Z_{\rm g})$ or
$-E(u)/(g^2 Z_{\rm g})$, and $H_{\rm f}(u)$ the respective
Gaussian answer with the same sign. Put
$L=\lfloor\beta^{1/12}\rfloor$, $\eta=(1+\log\beta)/L$. We claim

$$
      |H(u)-H_{\rm f}(u)|\le C\sqrt\eta,\qquad 0\le u\le 2R .         \tag{3}
$$

Here both the gauge covariance and the temporal line use the
periodic torus. We give the estimate for the growing line length,
including odd periods.

Use [the pure open-box comparison (2)–(4)](creutz_response_dec12.md)
with no collar factor. Its proof partitions each circle into
intervals of lengths between $L$ and $2L$, with no divisibility
condition. Such a partition follows by distributing the remainder
among $\lfloor N/L\rfloor$ intervals. The integrated estimates
use only open boxes, their boundary counts and $2L<N$. Thus
the same proof applies at the present periods. In an open box
of $v$ sites let $X$ be the tree-gauge logarithms, $BX$ their
linear curl (here $B$ is the curl map only in $BX$), and
$E_{\rm box}$ the sum of the internal face deficits
$1-q_{0,f}$. For $\beta E_{\rm box}\le A v$ with fixed
sufficiently large $A$, that comparison gives

$$
 \max_e |X_e|\le D=C_A L^{5/2}/\sqrt\beta,\quad
 \sqrt\beta D^2\le C_A/L,\quad
 \beta\|BX\|_2^2\le C_A v .
$$

The last estimate follows also by expanding each face to
linear order with remainder bounded by $C D^2$. With common
frame at the initial site the transported $x_f$ differs from
$\sqrt\beta(BX)_f$ by at most
$C/L+C(u+1)D|\sqrt\beta(BX)_f|$. Indeed the transporter
along $u+O(1)$ links in this frame differs from identity by
at most $C(u+1)D$ by telescoping unitaries. The common
rotation from tree gauge cancels in each dot product.

Sum only over translates with the full pattern internal to
one box. There are $M\ge V[1-C(u+1)/L]$ such translates, so
$M\ge V/2$ eventually. The expected signed sum is **exactly**
$M H(u)$ by translation. Denote this random sum by $S$.
A face occurs in a bounded number of endpoint lists independent
of $u$, even though the intervening paths may overlap.
On a good box the total change in the quadratic sum on passing
to the linear curls is at most $C_A v/L$, by the last two
estimates and $(u+1)D\le C/L$. On every box the absolute
original sum is at most $C\beta E_{\rm box}$ since
$|x_f|^2\le2\beta(1-q_{0,f})$. For a real tilt $|s|\le c$
the bad box therefore retains at least three quarters of
its action. Its tilted integral is at most $e^{-c_A v}$ times
the corresponding Gaussian mass by (2) there.

For good boxes the pure upper comparison extends the linear
quadratic tilt to the full open Gaussian, with relative
precision change $O(1/L)$ and log cost $CV\eta$ after
division by $Z_{\rm g}$. The quadratic form on the real
face arrays has bounded operator norm by the endpoint
multiplicity and squared Hilbert–Schmidt norm at most $CV$.
After Gaussian projection the same bounds hold by contraction.
For eigenvalues $\lambda_i$ of this real symmetric form on
standard normals the log moment is

$$
 -\tfrac12\sum_{i\ \mathrm{eigenvalues}}\log(1-2s\lambda_i)
 \le s\sum_{i\ \mathrm{eigenvalues}}\lambda_i+CV s^2 .
$$

The mean of the full open sum differs from $M H_{\rm f}(u)$
by at most $CV/\sqrt L$, including the precision change.
Indeed the squared Hilbert–Schmidt distance between the
periodic and open projections is at most $CV/L$, as in
[the projection comparison after (5)](electric_thermal_law_dec12.md).
One can see the rank bound by zeroing the crossing face rows
of the periodic curl, which changes its range by at most the
number of those rows in each direction of comparison.
All columns of crossing links then vanish. Apply trace
Cauchy–Schwarz to the quadratic form. Removing bad boxes of
total volume $v_{\rm bad}$ changes the open mean by at most
$C v_{\rm bad}$, absorbed by their exponential cost. Summing
the bad box choices costs at most $\prod_{\rm boxes}(1+e^{-c v})$.
Consequently

$$
 \log\mathbb E_{\rm g} \exp[s(S-M H_{\rm f}(u))]
                              \le C V(\eta+s^2).
$$

Jensen at $s=\pm\sqrt\eta$ proves (3). This calculation
uses no fermionic positivity or charge truncation.

## 3. The sign and size of the periodic comparison

Write $k$ for spatial momentum in $[-\pi,\pi]^3$, $p_0$
for temporal momentum and $p=(p_0,k)$.
Use $a_\mu=4\sin^2(p_\mu/2)$,
$a=\sum_{i\ \mathrm{spatial\ axes}}a_i$,
$\cosh\omega=1+a/2$, and $h=\sqrt{a(a+4)}$.
For $u\ge2$ the infinite-grid integral corresponding to
$H_{\rm f}(u)$ is

$$
 3\int_{[-\pi,\pi]^3}\frac{d^3 k}{(2\pi)^3}
           \frac{e^{-u\omega}}{h}
 \begin{cases}
 \displaystyle\sum_{\substack{i<j\\\mathrm{spatial\ planes}}}
       (a_i+a_j)\cos^2(k_i/2)\cos^2(k_j/2), & B,\\[2mm]
 \displaystyle\sum_{i\ \mathrm{spatial\ axes}}
       (a-a_i)\cos^2(k_i/2)\,\dfrac{1+\cosh\omega}{2}, & -E .
 \end{cases}                                                         \tag{4}
$$

In fact the diagonal of the curl projection at plane
$\mu\nu$ is $(a_\mu+a_\nu)/(a_0+a)$ off the zero mode,
by the exterior product with the forward difference. The
four offsets give $\cos^2(p_\mu/2)\cos^2(p_\nu/2)$.
For electric planes split the diagonal as
$1-(a-a_i)/(a_0+a)$. The term one times $\cos^2(p_0/2)$
has zero Fourier coefficient for $u\ge2$. The remaining
minus sign cancels the sign in $H$. The coefficient of
$1/(a_0+a)$ is $e^{-|u|\omega}/h$, by the two geometric
series at $e^{-\omega}$, and the temporal clover averages
it with the two adjacent coefficients in weights $1/2,1/4,1/4$.
This proves (4) off the spatial origin, a null set.
The factor three counts color.

The error of replacing the periodic four-dimensional sum by
this integral is at most $C(1+u)/N$. Before integrating $p_0$
the bounded symbol has gradient bounded by
$C(u+1+|p|^{-1})$ off the origin. Integrate this estimate
cell by cell outside distance $10/N$ by the mean value
inequality, summing shells in four dimensions. The remaining
cells cost $C/N^4$, including the omitted zero mode.

In either case the numerator sum in (4) lies between $c a$
and $C a$ for $|k|\le1$ and is bounded above by $C a$ everywhere.
Moreover $c|k|\le h,\omega\le C|k|$. Integrating on
$1/(2u)\le |k|\le 1/u$ for the lower bound and using
$\int_0^\infty r^3 e^{-cu r}\,dr=6/(cu)^4$ for the upper
bound gives the following conclusion since
$R^4(\sqrt\eta+(1+R)/N)\to0$:

$$
                c u^{-4}\le H(u)\le C u^{-4},
                            \qquad 3\le u\le2R .                     \tag{5}
$$

## 4. Extending the lower estimate to the physical time

In the determinant reference (20), $T_0,T_{\rm adj}$ are
the pure spatial-centered positive transfer on the neutral
and one-static-adjoint spaces. Let their positive eigenvalues
be $\lambda_i,\mu_j$ respectively. For plane $p$ write
$J_p$ for its two-step mark (18) or (19) there. For
$3\le u\le N-3$ we have exactly

$$
 g^2 Z_{\rm g} H(u)=
 \sum_{p\ \mathrm{selected\ planes}}
 \sum_{\substack{i,j\\\mathrm{neutral,\ adjoint\ states}}}
  \lambda_i^{N-u-2}\mu_j^{u-2}
                 |\langle j|J_p|i\rangle|^2 .                        \tag{6}
$$

The negative electric sign is already included, by reversal
of the skew derivative. All four time steps inside the two
marks remain. This gives log convexity
$H(u)^2\le H(u-1)H(u+1)$ by Cauchy–Schwarz.
Positivity at one separation implies positivity throughout
the range by (6). The final slope before $2R$ is at least
the mean slope from $R$ to $2R$. Thus by (5),

$$
 \log H(u)\ge\log H(2R)
  +\frac{u-2R}{R}\log\frac{H(2R)}{H(R)}
 \ge \log(c'R^{-4})-C u/R,\qquad 2R\le u\le N-3 .                  \tag{7}
$$

For the uniform upper bound at any time use Cauchy–Schwarz
on the two clovers in the positive pure gauge integral and
orthogonality of the adjoint time line. Both squared moments
are bounded in units $g^2$ by (3) at zero with the electric
sign reversed. Applying (7) at $t-1,t$ proves (2).

In particular no volume exponential is needed for these
highest coefficients in units $Z_{\rm g}^2$. No inference
from (6) to positivity of finite-mass mixed spinor
determinants is made.

[Finite checks](check_wilson_leading_pressure_dec12.py)
test the clover factors, periodic inverse with all images,
discarded contact range and the two distinct transfers.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
