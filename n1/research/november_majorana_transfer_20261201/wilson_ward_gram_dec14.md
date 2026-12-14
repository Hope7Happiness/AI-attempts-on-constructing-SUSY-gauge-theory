# A lower bound on the Wilson Wronskian from either physical Ward determinant

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201. Wilson–Majorana
C14 and C18 at B08, D01 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles. Input main
**6fd28f3af25777c433c325f7bbaa1538a0fc91b9**.

## 1. A bound before division

Use [Ward secants (1)–(4)](wilson_ward_secants_dec13.md)
**4d4076ae3516b42ea1f5d877a5e11deb2d3a573e**
and [the original system (2)–(7)](../cliff40_20261126/15/b08_actual_tuning_20261128/tuning/original_ward_common_zero_geometry.md)
**878b4443251dbf02417eccb338b9781de718b051**.
Take $3\mid N$, $N\ge36$, $t=N/3$, $g^2=1/\log N$,
$\beta=4/g^2$, $|m|\le1/2592$. Keep the full signed
Wilson–Majorana measure with negative exponent and charge
divisor, periodic links and spatial spin, antiperiodic
time spin, both placements of every clover, point probe,
spatial sink and unit centered time difference $\partial_0^c$.
The original thermal partition is $Z_N$. With $c_i$
the full readouts and $\tau_i$ the derivative readouts
of the mixing current, keep the two independent
integrations in each product,

$$
 \begin{aligned}
 W&=c_1\partial_0^c c_1-c_2\partial_0^c c_2>0,\\
 \widehat\delta/Z_N^2&=c_1\tau_2-c_2\tau_1,\qquad
 P/Z_N^2=(\partial_0^c c_1)\tau_1-(\partial_0^c c_2)\tau_2 .
 \end{aligned}
$$

For signed transfer energy $E$ write
$f_s(E)=e^{-sE}/(1+e^{-NE})$. Use $\mu,\mu_{\rm E}$
of Ward secants §2, the two-weight measures of the adjoint
full and electric rows summed in the positive $\gamma_0$
half. The rows include the field division by $g$ and the
constant spatial profile $N^{-3/2}$. The opposite half
has the reflected measures. Put $s=\lfloor N/6\rfloor$.
We obtain

$$
 \boxed{\begin{aligned}
 &\left(\frac{N\widehat\delta}{Z_N^2 g^4}\right)^2
    +\left(\frac{N^2P}{Z_N^2 g^4}\right)^2\\
 &\quad\le C\frac{NW}{g^4}
    \int [f_s(E)+f_s(-E)]\,d\mu_{\rm E}(E)
    \int [f_s(E)+f_s(-E)]\,d\mu(E).
 \end{aligned}}                                                     \tag{1}
$$

The two integrals are original diagonal signals at one
earlier separation. Both tend to zero uniformly on
the mass cap by [sheet limit (9)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**.
Thus, for example, on any cap sequence with
$|\widehat\delta|/(Z_N^2g^4)\ge\kappa N^{-9}$ at
fixed $\kappa>0$, necessarily $N^{17}W/g^4\to\infty$.
This gives a polynomial lower bound even without
an engineering-size upper estimate.

## 2. The two-energy calculation

Use $x=\sinh E$, $y=\sinh E'$ at the independent
energies and set

$$
 K=f_t(E)f_t(-E')-f_t(-E)f_t(E').
$$

Write $\omega$ for the real mixed full–electric measure
in the same positive half. Its density satisfies
$|d\omega/d\mu|^2d\mu\le d\mu_{\rm E}$. Indeed sum
the full and electric entries with their two weights
on each energy atom, taking the squared norms and
the real inner product in that same space. Apply
Cauchy–Schwarz, including atoms with zero full norm.
Both electric and magnetic terms are present in the
full vector. By the reflected formulas in Ward secants,

$$
 \begin{aligned}
 \frac{NW}{g^4}
    &=\iint N(x-y)K\,d\mu(E)d\mu(E'),\\
 \frac{N}{Z_N^2 g^4}
        \binom{\widehat\delta}{NP}
    &=2\iint Nx\binom{1}{Ny}K\,d\omega(E)d\mu(E').
 \end{aligned}                                                      \tag{2}
$$

For the second identity the full forms are
$F_\pm=\int f_t(\pm E)d\mu$ and their negative differences
$R_\pm=\pm\int x f_t(\pm E)d\mu$. The corresponding
mixed differences are $W_\pm=\pm\int x f_t(\pm E)d\omega$.
The two products in the original units divided by
$Z_N^2g^4$ are $2(F_- W_++F_+ W_-)$ and
$2(R_+ W_--R_- W_+)$, respectively. Expanding gives (2).

For $E\ne E'$,

$$
 0\le\frac K{N(x-y)}
 =\big[f_t(E)f_t(-E')+f_t(-E)f_t(E')\big]
       \frac{\tanh(N(E-E')/6)}{N(x-y)}
 \le\frac{f_t(E)f_t(-E')+f_t(-E)f_t(E')}{6}.
$$

Use the ratio of the two products and
$|\sinh E-\sinh E'|\ge|E-E'|$. Set the quotient to zero
on the diagonal where the original integrands vanish.
Cauchy–Schwarz on the vector in (2), with scalar factor
$\sqrt{N(x-y)K}$, bounds its squared norm by

$$
 4\frac{NW}{g^4}
   \iint (Nx)^2(1+(Ny)^2)\frac{K}{N(x-y)}
                                  \,d\mu_{\rm E}(E)d\mu(E').
$$

For either sign and $N\ge36$,

$$
 (1+N^2\sinh^2 E) f_t(\pm E)
 \le C e^{-N|E|/12}[f_s(E)+f_s(-E)] .                              \tag{3}
$$

Indeed $f_t(\pm E)\le e^{-(t-s)|E|}f_s(|E|)$ and
$|\sinh E|\le |E|e^{|E|}$. The remaining polynomial
times $e^{-N|E|/36}$ is bounded since
$t-s-2-N/12\ge N/36$. This proves (1).

## 3. Two separated intervals in physical energy

Now assume the two integrals on the right in (1) are
each at most $C_0 N^{-4}$ along a cap sequence.
The extra upper bound on all eight outputs in
[parity clock (6)](wilson_parity_clock_dec14.md)
**8575d52db047ec1696a67c9d4a96e16cda331acc**
implies these two diagonal estimates. Under just these
estimates the following are equivalent, with constants
uniform on the sequence for all sufficiently large $N$.

* $N^9 W/g^4\ge c$ for some $c>0$.
* There exist $L<\infty$ and $d,c'>0$ such that in
  $[-L,L]$ there are two intervals at distance at least
  $d$, each carrying mass at least $c' N^{-4}$ in
  $\mu$ measured in the variable $NE$. Their positions
  may depend on $N$.

In fact (2)–(3) give $N^9 W/g^4\le C C_0^2$. In this
bound the contribution of $\max(N|E|,N|E'|)>L$ is at most
$C C_0^2 e^{-L/12}$ by keeping the exponential in (3).
On the remaining square each measure has mass at most
$2e^{L/6} C_0 N^{-4}$, since $f_s(|E|)\ge e^{-L/6}/2$.
There $N|x-y|\le e^{L/N}|NE-NE'|$ and
$|K|\le C |NE-NE'|$. Hence the strip
$|NE-NE'|\le 3d$ costs at most $C_L C_0^2 d^2$.
Choose $L$ large and then $d$ small so that at least
half the lower bound remains outside both sets.
Partition $[-L,L]$ into a bounded number of disjoint
intervals of length at most $d$. Some pair meeting the
remaining set contributes at least a fixed positive
amount to $N^9 W/g^4$. They are separated by at least
$d$. The bounded integrand $N(x-y)K$ gives a product
mass lower bound $c_L N^{-8}$, and the individual
upper bounds give the two stated masses. Conversely,
on any such pair $N|x-y|\ge d$ and
$|K|\ge (e^{-2L/3}/2)^2\tanh(d/6)$, proving the lower
bound by positivity on the entire plane.

In particular either of the hypotheses

$$
       \frac{N^9|\widehat\delta|}{Z_N^2g^4}\ge\kappa,\qquad
       \frac{N^{10}|P|}{Z_N^2g^4}\ge\kappa                           \tag{4}
$$

with $\kappa>0$ suffices by (1). The interval conclusion
concerns the full diagonal physical row. No converse to
(4) follows from diagonal masses alone.

## 4. Both thermal sectors and the fitted mixing

Write $p_\pm$ for the two parity probabilities with
the plus sign for even. Under the diagonal assumptions
of §3 and either lower bound (4),

$$
                 \boxed{N^4\min(p_+,p_-)\longrightarrow\infty.}     \tag{5}
$$

For this step use [the second-current spectrum (2)–(3)](wilson_charged_spectrum_dec13.md)
**2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9**
with incoming parity column and successor order zero.
In its notation $\rho'=(T')^N/Z_N$ for the positive
potential-centered transfer $T'$. With $\Pi$ fermion
parity take $\Psi=(1\pm\Pi)(\rho')^{1/2}/2$,
$\|\Psi\|_2^2=p_\pm$, incoming energy zero.
Both probabilities are positive for large $N$ by
[charged orders §§2–3](wilson_charged_orders_dec13.md)
**c767084bce627318464c6d635c9e4ca95cdbe3b5**.
On each original full output $R$ the theorem applies
by linearity in the row before squaring and a fixed
norm factor. For $T'$ eigenvalues $\lambda_j>0$
put $w_j=\lambda_j^N/Z_N$ and $E_{ij}=-\log(\lambda_i/\lambda_j)$.
For either fixed input parity,

$$
 \frac1{p_\pm}
 \sum_{\substack{i,j\ {\rm states},\ j\ {\rm of\ chosen\ parity}\\
                    |NE_{ij}|\le L}}
        w_j(|R_{ij}|^2+|R_{ji}|^2)\longrightarrow0 .                 \tag{6}
$$

Indeed the direct and adjoint parts in that theorem
test $e^{E_{ij}}$ and $e^{-E_{ij}}$. Use a continuous
majorant in the compact variable $r/(1+r)$ equal to
one for $|\log r|\le u$ and zero for $|\log r|\ge2u$.
Its free integral is at most $C u^4$ by sheet limit §5.
Take the upper limit first with $L/N\le u$, then send
$u$ to zero. This argument uses both orders together.

Every contributing pair has opposite parities. On
$|NE_{ij}|\le L$ its two-weight sum is at most
$(1+e^L)$ times the weight at **either specified**
parity. Sum (6) over the two output positions, using
both terms for the possible orientations. The full
$\mu$ mass there is $o(p_\pm)$ separately for each
sign. Section 3 gives a lower bound $c' N^{-4}$ there.
This proves (5), improving the constant lower bound
in parity clock (6) under its extra upper hypothesis.

Finally take the determinant alternative in (4).
For the original mixing $A$ and Ward mass
$\mathfrak m$ in [the physical fit (2.1)–(2.3)](../team_20261124/b08/README.md)
**d816ea77ee0583dfcd8c400ff978b31adf7b27d1**,

$$
  2-A=\frac{Z_N^2 W}{\widehat\delta},\qquad
           \mathfrak m=P/\widehat\delta .
$$

Indeed substituting $s_1=\partial_0^c c_2-2\tau_1$,
$s_2=\partial_0^c c_1-2\tau_2$ into $s_1 c_2-s_2 c_1$
gives $2\widehat\delta/Z_N^2-W$. By (1)–(4),

$$
   c_{\kappa,C_0}\le |2-A|\le C_{\kappa,C_0},
              \qquad N|\mathfrak m|\le C_{\kappa,C_0}.              \tag{7}
$$

These estimates persist on a macroscopic interval of
clocks at the **same** bare parameters. For real $v$
with $|v-t|\le N/24$, take the spectral interpolation
using $f_v$ in (2), including its original unit difference
multiplier. The derivatives in $v/N$ of
$N^9W/g^4$, $N^9\widehat\delta/(Z_N^2g^4)$ and
$N^{10}P/(Z_N^2g^4)$ are bounded by $C C_0^2$.
To verify this, differentiating either product of
multipliers costs at most $N(|E|+|E'|)$. Now
$v-s\ge N/8$ and $N-v\ge v$. Thus for either sign

$$
 (1+N|E|)(1+N|\sinh E|) f_v(\pm E)
       \le C[f_s(E)+f_s(-E)] .
$$

This follows by bounding
$(1+N|E|)^2e^{-(N/8-1)|E|}$, and gives absolute
domination also for $\omega$ by
$2d|\omega|\le d\mu+d\mu_{\rm E}$.
The Wronskian and absolute determinant lower bounds
therefore persist with half their margins when
$|v-t|\le c_{\kappa,C_0} N$. Apply the quotient rule,
using the upper bounds at $t$ and the derivative
estimates. At the actual integer clocks in this interval,

$$
       |A_v-A_t|+N|\mathfrak m_v-\mathfrak m_t|
                      \le C_{\kappa,C_0}\frac{|v-t|}N .             \tag{8}
$$

Thus a vanishing physical residual at $t$ would survive
all displacements $o(N)$ under the stated bounds.
[Exact checks](check_wilson_ward_gram_dec14.py) test
the reflected products, signed mixed terms, diagonal
atoms, the squared bound, parity orientations and mixing.
The two diagonal upper bounds, either physical floor,
the numerator sign and a regular tuning trajectory
remain open.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
