# Sharp Wilson thresholds for the odd thermal sector and the full current matrix

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 and C18 at the B08 interface. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **8861e770d53d9e487c427b0f4b0f36a67a853e77**.
[Unrestricted spin theorem](wilson_spin_winding_dec12.md)
**e706a1753f008ee693f661a6f9d6c4b2b38fd6b4**.
[Open paths](wilson_open_paths_dec12.md)
**bbfb4fa16c1a9b088ddce8c16d76f5ea154e2b01**.
[Current sheet measure](../joint65_20261211/wilson_sheet_limit_dec12.md)
and [Ward conventions](../joint65_20261211/wilson_ward_spectrum_dec12.md).

## 1. Rates on the actual thermal family

Use the original signed Wilson partition $Z_N$ with
periodic gauge links, periodic space and antiperiodic
gluino time on the torus of side $N$, with
$\beta=4/g^2$ and $\beta/\log N$ in a fixed compact
positive interval. For the full real cap $|m|\le1/2592$
put $E_*=|\log(1+m)|$. Let $T'$ be the potential-centered
positive canonical transfer on the physical space and
$\Pi$ the fermion parity. Let $p_-$ be the odd thermal
probability $\operatorname{Tr}[(1-\Pi)(T')^N]/(2 Z_N)$.
Uniformly over the entire cap, including zero,

$$
 \boxed{\displaystyle
                       \frac1N\log p_-+ E_*\longrightarrow0 .}        \tag{1}
$$

For the current use the eight components of the two
sheets $\chi^E/g,\chi^B/g$ of the original electric
and magnetic clover–gluino fields, each with spatial
profile $N^{-3/2}$. For a unit complex list $z$ on
these eight components write $R(z)$ for the corresponding
linear combination of the centered marks $R$ in
[§1 of the sheet measure](../joint65_20261211/wilson_sheet_limit_dec12.md).
Thus the two-step kernel with the two transfer steps
included is $T'R(z)T'$. This identity uses the full two
temporal placements and the order of the coherent
operators, as in [§2 of the Ward calculation](../joint65_20261211/wilson_ward_spectrum_dec12.md).
Let $\lambda_i>0$ be the transfer eigenvalues in a
simultaneous parity basis and $w_i=\lambda_i^N/Z_N$.
Define the Hermitian matrix $M(t)$ by its form

$$
           z^* M(t) z
            =\sum_{i,j\ \mathrm{states}} w_i
                (\lambda_j/\lambda_i)^t |R(z)_{ji}|^2 .              \tag{2}
$$

This is the actual two-sheet trace
$\operatorname{Tr}[R(z)^\dagger(T')^t R(z)(T')^{N-t}]/Z_N$
in the separated range. For any fixed $0<\rho<1/4$,
uniformly in unit $z$, $m$ in the cap and integers
$\rho N\le t\le N/2$,

$$
 \boxed{\displaystyle
         \frac1t\log(z^* M(t)z)+E_*\longrightarrow0 .}               \tag{3}
$$

For $\rho N\le t\le(1/2-\rho)N$ and each fixed
integer $j\ge1$, with $\partial_0^c$ the central
unit difference in $t$,

$$
 \boxed{\displaystyle
 \sup_{\|z\|=1}
 \left|\frac{z^*(\partial_0^c)^j M(t) z}{z^* M(t)z}
                         -(-\sinh E_*)^j\right|\longrightarrow0 .}    \tag{4}
$$

The uniformity includes cutoff-dependent polarizations.
At the prescribed $3\mid N$, $t=N/3$, $\beta=4\log N$,
these results give in the original readouts

$$
 \frac1t\log(c_2/g^2)+E_*\longrightarrow0,\qquad
 \frac{(\partial_0^c)^j c_i-(-\sinh E_*)^j c_i}{c_2}
                    \longrightarrow0\qquad(i=1,2).                 \tag{5}
$$

The control of (4) in the metric of $M(t)$ also applies to
the individual projected electric and magnetic components.
It is stronger than a bound on the time differences
of the full positive trace alone.

## 2. No null direction in a fixed threshold interval

For a row $R$ use the [two-weight measure (1)](../joint65_20261211/wilson_odd_spectrum_dec12.md)

$$
 \mu_R=\sum_{i,j\ \mathrm{states}}(w_i+w_j)|R_{ij}|^2
                                      \delta_{\lambda_j/\lambda_i},
$$

where the last factor is a unit point mass. Its total
mass is bounded uniformly by (6) there. For each
$\epsilon>0$ we claim that for all large $N$

$$
   \inf_{m,\|z\|=1}
    \mu_{R(z)}(0<-\log r<E_*+\epsilon)\ge c_\epsilon>0,             \tag{6}
$$

where $r$ is the eigenvalue ratio in this measure.
The same holds for $R(z)^\dagger$. In the temporal
diagonal basis the adjoint column for each of the
two fields is $-C\gamma_0$ times the column by the
[coherent and clover reflection formulas](../joint65_20261211/wilson_1212/README.md).
Indeed each temporal derivative changes sign and
each magnetic multiplier retains its sign. The
Clifford products give the compensating signs
separately in the two plane types. Thus the adjoint
is an antiunitary map on the list of coefficients.
The statement for direct rows implies the adjoint one.

Use the actual zero spatial momentum in the
[reference measure (3) and convergence (4)](../joint65_20261211/wilson_sheet_limit_dec12.md).
Its first branch has $-\log r=\omega(k)+E_m(-k)$,
with $\omega(0)=0$, $E_m(0)=E_*$ and these energies
jointly continuous. We show that no nonzero row is
zero on the entire punctured momentum ball around
the origin in this branch.

Use one color, momentum $k=(0,0,q)$, $0<|q|<\pi$,
and transverse oscillator polarization one. Write

$$
 a_q=2(1-\cos q),\quad h=\sqrt{a_q(a_q+4)},\quad
 H=1+m+1-\cos q,\quad E=E_m(-k).
$$

The two clover amplitudes are $\sqrt h/2$ on
$01$ and $i\sin q/\sqrt h$ on $31$, with both
offsets as computed in [the Ward threshold proof §3](../joint65_20261211/wilson_ward_spectrum_dec12.md).
By [the free conjugation matrix (4)](../joint65_20261211/wilson_fock_limit_dec12.md),
at gluino momentum $-k$ its lower left block is
$\epsilon_{\rm s}\sigma_3\sin q/H$, where
$\epsilon_{\rm s}$ is the two-spinor matrix with
upper right entry one and lower left entry minus one.
For every two-component column $v$ the annihilation
eigenspace at eigenvalue $e^E$ contains

$$
            \binom{v}{\epsilon_{\rm s}\sigma_3 v\sin q/(H e^E-1)} .
$$

Indeed the second equation gives the lower component
and the first follows from
$2H\cosh E=H^2+1+\sin^2 q$. Since $\sin q\ne0$,
$E>|\log H|$ and the denominator is positive.
The coherent gluino column read on this vector is

$$
    e^{-E/2}\binom{-u\sigma_3 v}{v},
                    \qquad u=\frac{e^E\sin q}{H e^E-1}.
$$

Here the top uses $\epsilon_{\rm s}$ on the last two
rows of $S_0(-k)^{1/2}$, the bottom the first two
rows of $S_0(-k)^{-1/2}$. The test vector need not
be normalized to check whether a row vanishes.

In the [Clifford frame (2)](../continuum_20261124/all_slab_majorana_transfer.md),
$\gamma_0\gamma_1$ has off-diagonal blocks
$i\sigma_1$ and $\gamma_3\gamma_1$ has diagonal
blocks $\sigma_3\sigma_1$. Suppressing the common
$i e^{-E/2}\sqrt h/2$, the two columns are

$$
 \begin{array}{c|cc}
       &\chi^E &\chi^B\\ \hline
 \gamma_0=+1&\sigma_1 v&
                      (2 u\sin q/h)\sigma_1 v\\
 \gamma_0=-1&-u\sigma_1\sigma_3 v&
                      -(2\sin q/h)\sigma_1\sigma_3 v .
 \end{array}                                                        \tag{7}
$$

The top contributions are even and the bottom ones
odd in $q$. Testing both signs separates them.
Since the spin matrices are invertible, a vanishing
combination for all small $q>0$ requires its two
coefficient rows in each half to cancel in the
respective ratio

$$
                    \frac{2u\sin q}{h},\qquad
                    \frac{2\sin q}{u h}.
$$

Neither ratio is constant on any open subinterval.
Both are real analytic on $(0,\pi)$. The first is
positive there and tends to zero at $\pi$.
At zero the second tends to zero for $m<0$, to
infinity for $m>0$, and to one for $m=0$.
Indeed $h/q\to2$ and, writing $d=1+m$, one has
$H e^E-1\to d^2-1$ for $m>0$ while for $m<0$

$$
 (H e^E-1)(1-H e^{-E})=\sin^2 q,\qquad
                         1-H e^{-E}\longrightarrow1-d^2.
$$

At $m=0$ use $2H(\cosh E-1)=(H-1)^2+\sin^2 q$
to get $E/q\to1$. At $\pi$ the second ratio tends
to $2(H_\pi-1/H_\pi)/\sqrt{32}$ with $H_\pi=d+2$,
finite positive and equal to $2\sqrt2/3$ at $m=0$.
This proves the claimed independence.

Take a continuous nonnegative test in $-\log r$,
positive throughout $(0,E_*+\epsilon)$ and zero
elsewhere, for example the product of the distances
to the two ends on that interval. For every mass
and unit list the reference integral is strictly
positive. Indeed there is a point of (7) at small
nonzero $q$ with nonzero amplitude and energy in
the interval. A continuous choice of transverse
polarization near that point, by projecting the
first axis and normalizing, gives positivity on
an open set of momenta. The reference integral
depends continuously on mass and the list by
dominated convergence, since the free rows are
bounded and continuous away from zero momentum.
Compactness gives a positive minimum. As functions
of $r/(1+r)$ the tests form a compact family in
uniform norm. A finite net and the uniform bound
on total mass therefore give (6) by the sheet
convergence theorem. Dependence on the eight
coefficients also follows by finite polarization.

## 3. Matching bounds

For (1) apply (6) to a single magnetic component $R$.
It is bounded on the physical space with

$$
                   \|R\|\le C\sqrt\beta\,N^{3/2}.
$$

Indeed it is a spatial multiplier with bounded clover
divided by $g$ times the centered coherent row, which
is bounded by the [canonical metric (4)–(6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md).
Take the absolute sum of the spatial profile.
Each nonzero matrix element of $R$ has exactly one
odd state because $R$ reverses parity. On the interval
in (6), the sum of the two weights is at most
$(1+e^{N(E_*+\epsilon)})$ times the odd weight.
Completeness in each of the two orders gives

$$
          c_\epsilon\le
             2(1+e^{N(E_*+\epsilon)})\|R\|^2 p_- .
$$

This proves the uniform lower rate. For the upper
rate on $|m|\ge b_0>0$ use [the odd bound (3)](wilson_spin_winding_dec12.md)
with arbitrarily small fixed $\delta$. When
$|m|<b_0$ use $p_-\le1$ and then decrease $b_0$
to zero. This proves (1).

For (3) the exact positive form is

$$
               z^*M(t)z=\int\frac{r^t}{1+r^N}\,
                                             d\mu_{R(z)^\dagger}(r).
$$

Equations (2) and (6) give the uniform lower bound
$c_\epsilon e^{-t(E_*+\epsilon)}/2$.
For the upper bound on $|m|\ge b_0$, realize the
adjoint and direct marks by the two original
polynomials on their separated two-step strips.
The adjoint uses the reflection above. The two
transfer factors in each mark restore exactly (2)
after filling the two gaps of lengths $t-2,N-t-2$.
In the Berezin product the scalar clover entries
are fixed-degree local polynomials with bounded
suprema, including the electric leaves. Each term
has precisely two site rows. Applying [the open
path estimate (1)](wilson_open_paths_dec12.md) and
summing both profiles gives

$$
 \begin{aligned}
 z^*M(t)z&\le C\beta e^{-t(E_*-\delta)}
       N^{-3}\sum_{x,y\ \mathrm{spatial\ sites}}
           \exp\left[-\zeta
                   \sum_{i\ \mathrm{spatial\ axes}}
                             \operatorname{dist}_N(x_i,y_i)\right]\\
          &\le C'\beta e^{-t(E_*-\delta)} .
 \end{aligned}
$$

Here the rows are at the two centers and $1/g^2$
comes only from the declared current scaling.
For $|m|<b_0$ the total spectral mass bounds (2)
uniformly since $r^t/(1+r^N)\le1$. First fixing
$b_0$ and then sending it to zero gives (3) on
the whole cap, with no claim of uniform constants
in the open path estimate as $b_0\downarrow0$.

## 4. Concentration and the original mixed determinant

Normalize the positive weights in (2) by the full
form and put $X=\log r+E_*$. Use
$u=\lfloor\rho N/2\rfloor$. Then, uniformly on
the shorter interval in (4), (3) at the three
clocks with a smaller positive lower fraction gives

$$
 \mathbb E e^{\pm u X}
       =e^{\pm u E_*}\frac{z^*M(t\pm u)z}{z^*M(t)z}
       =\exp(o(N)).
$$

For each $\epsilon>0$,
$\mathbb E[e^{j|X|}\mathbf1_{\{|X|>\epsilon\}}]
\le 2\exp(o(N)-(u-j)\epsilon)$.
On the remaining interval the difference between
$\sinh(X-E_*)^j$ and $(-\sinh E_*)^j$ is bounded
by $C_j\epsilon$ for $\epsilon\le1$. Taking the
centered difference multiplies each summand by
$\sinh(\log r)$. This proves (4).

For the precise readouts use $s=\pm1$ to select
the two output indices with $\gamma_0=s$.
Let $F_s$ be the sum of the two diagonal forms
of (2) on $\chi/g=(\chi^E+\chi^B)/g$ in this
half. Write $B_s$ for the sum of the mixed
forms, with the full row in the adjointed position
and electric row in the other. Thus these are
matrix elements of (2) on the indicated fixed
lists, without normalizing their coefficient
lengths. Write $R_s=-\partial_0^c F_s$ and
$W_s=-\partial_0^c B_s$.

We verify the order of the two fermions. Increasing
time in the [coherent product (6)–(7)](../continuum_20261124/all_slab_majorana_transfer.md)
has the probe first, since the neighboring overlap
is $\bar\psi_t\psi_{t+1}$ in canonical units.
Moving the probe in front of the original
sink–probe product costs one minus sign.
The factor $C\gamma_0$ in the second readout
is symmetric and the probe adjoint is
$-C\gamma_0$ times the probe. Thus this minus
sign cancels. For the first readout
$C=(C\gamma_0)\gamma_0$ contributes the sink
eigenvalue $s$. Spatial translation gives the
two profile factors of (2) exactly in place of
a summed sink and a point probe. Hence with the
[original rows (1)–(5)](../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md),

$$
 \begin{aligned}
 c_2/g^2&=F_++F_-,& c_1/g^2&=F_+-F_-,\\
 \tau_1/g^2&=-W_+-W_-,&\tau_2/g^2&=-W_++W_-,\\
 \frac{P}{Z_N^2g^4}&=2(R_+W_--R_-W_+),&
 \frac{\widehat\delta}{Z_N^2g^4}&=2(F_+W_-+F_-W_+).
 \end{aligned}                                                       \tag{8}
$$

The last line uses $S_0=\gamma_0\chi-2T_0$
and the two independent complete integrated products.
In particular $P/Z_N^2=(\partial_0^c c_1)\tau_1-
(\partial_0^c c_2)\tau_2$ with no electric-square
remainder. These real readings can also be checked
by conjugating the Grassmann coordinates in the
temporal diagonal frame. The real matrix
$J=C\gamma_5$ commutes with $C,\gamma_0$, has
$J^T J=1$, determinant one, and satisfies
$\overline{\gamma_\mu}J=J\gamma_\mu$. The substitution
$\lambda=J\lambda'$ in the conjugated coefficients
restores the action and both readouts, since the
adjoint gauge transports and curvatures are real.

Equations (3)–(4) applied to the four diagonal
forms give (5). For any fixed $b_0>0$ and
$|m|\ge b_0$, $-\partial_0^c M(t)$ is positive
definite for sufficiently large $N$ by (4), and
$R_s/F_s=\sinh E_*+o(1)$ uniformly. In particular
at the negative endpoint the exact sign comparison
and its scale are

$$
 \boxed{\displaystyle
 \frac{P}{2Z_N^2g^4 R_+ R_-}
                   =\frac{W_-}{R_-}-\frac{W_+}{R_+},\qquad
           \frac1t\log(R_+ R_-)\longrightarrow-2E_* .}             \tag{9}
$$

Positivity of the two derivative forms does not
order the mixed fractions in (9). Nor does the
smallest eigenvalue rate in (3) bound the condition
number by a cutoff-independent constant. The
strict sign for the complete mixed numerator and
the physical mass selection remain open.

[Finite checks](check_wilson_current_threshold_dec12.py)
test the polarization calculation, both charge
readouts, the thermal weights and the original
determinants.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
