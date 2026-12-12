# The complete Wilson current spectrum for spatial square summation

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **4e13758411b0e111875feb77b2c05c567aabdb09**.
[Odd spectral comparison](wilson_odd_spectrum_dec12.md) **575924588ca4bdb50b07ffcb71ad9f89ebf5903d**.
[Ordered slice](wilson_slice_limit_dec12.md) **9e455e2e567f9afe4a45af68665d32a9b0cc72b0**.
[Spacetime calculation](wilson_patch_limit_dec12.md) **871e55e5485584950c62382a0ef690c997978b81**.

## 1. Actual operators

Use $N\ge36$, $4\le\beta=4/g^2\le B_0\log N$,
$\beta\to\infty$, $m\in J\Subset(-1,\infty)$ and [the signed
Wilson–Majorana action](wilson_all_periods_dec12.md). Consider
any bounded linear combination of spinor components of the
canonical current $S_\mu/g$, probe $\chi/g$ and mixing current
$T_0/g$ of [the Wilson identity (4)–(5)](../stage30_20261124/wilson/ward/current_and_ward.md)
and [the two readouts (1)–(4)](../stage41_physical_20261125/mass/physical_ward_reflection_and_spectrum.md).
We allow individual planes in each component. These are sums
of products of $F_{\mu\nu}^j/g$ with $\lambda^j$ over matching
colors $j$, with the stated Clifford matrices. Keep the entire
four-leaf clover and both temporal half-clovers.

Use $B=vF$, $L=K^{1/2}$ and the two centerings of [odd
spectrum §1](wilson_odd_spectrum_dec12.md). Here $F$ without
plane labels is the full canonical Fock density. The coherent
component at a spatial site has insertion $C_\lambda=cB$ or
$C_\lambda=Bc^\dagger$ with the spin coefficients of
[the original Majorana map](wilson_1212/README.md), §2.
The full marked step is $L B W_x L$. For the magnetic plane
the corresponding term of $W_x$ is
$(F_{ik}^j/g) B^{-1}C_\lambda$. For the temporal plane $0i$ put
$d_i^j=(L_e^j+R_b^j)/\sqrt\beta$, with $L_e^j,R_b^j$ the left
and right angular derivatives on the outgoing and incoming
positive $i$ bonds at $x$ in the original generator
$-i\sigma_j/2$. By [the exact temporal identity (1)](../wilson_temporal_clover_sources/README.md),

$$
           W_{x,0i}^j=\tfrac12 B^{-1}(d_i^j C_\lambda+C_\lambda d_i^j).
                                                                        \tag{1}
$$

The factor uses $g\sqrt\beta=2$. Both terms are compositions.
Indeed on the two temporal kernels each derivative reads
the corresponding imaginary coordinate times $\beta/2$
with the sign of its endpoint. Haar integration by parts
passes one derivative to the other side. The calculation
holds on all $J$ since only the coherent identity and smooth
positive $F$ are needed. Two insertions at center times
separated by at least three in both cyclic directions use
disjoint gaps, so the formula applies to each independently.
For example on the annihilation row (1) reads

$$
  (F^{-1}cF)
      \left[d_i^j+\tfrac12(d_i^j\log v)+\tfrac12 F^{-1}(d_i^j F)\right].
$$

For a creator the square bracket stands to the left of
$c^\dagger$. The color sum is understood after placing the
matching rows. Thus each $W_x$ has the odd, exponentially
summable expansion of [mixed moments §5](wilson_mixed_moments_dec12.md).
The last term in the bracket carries $\beta^{-1/2}$ including
in that expansion. No term has been dropped in the exact mark.

Let $R_x=B^{1/2}W_x B^{-1/2}$ and use the actual thermal
measure $\mu_R$ of [odd spectrum (1)](wilson_odd_spectrum_dec12.md)
for $R(f)=\sum_{x\ \mathrm{sites}} f_x R_x$ with
$\sum_{x\ \mathrm{sites}} |f_x|^2\le1$. Its variable is
$r=\tau_j/\tau_i$ for transfer eigenvalues $\tau_i,\tau_j$,
and the weight of a squared matrix element is $w_i+w_j$
with $w_i=\tau_i^N/Z_1$. We compute its weak limit with these
two weights. In particular, for $0<u\le1$,

$$
 \boxed{\displaystyle
   \limsup_{\beta\to\infty}\ \sup_{m,f}
          \mu_R(|\log r|\le u)\le C_J u^4 .}                          \tag{2}
$$

The constant allows the prescribed coefficient bounds. The
order of limits in (2) matters. This is not a finite-cutoff
power estimate down to $u=1/N$.

## 2. Free reference measure

First take one spatial momentum $p$ with
$f_x=N^{-3/2}e^{-ip\cdot x}$, so $\sum_{x\ \mathrm{sites}} |f_x|^2=1$.
For a general profile the Fourier coefficients are
$\widehat f(p)=N^{-3/2}\sum_{x\ \mathrm{sites}}e^{ip\cdot x}f_x$.
Translation invariance makes every spectral test diagonal
in $p$: the two-weight matrix-element sum is invariant under
simultaneous translation of both operators. Equivalently one
can take a joint transfer and translation basis. Thus for
general $f$ sum the measures below with weights $|\widehat f(p)|^2$.
They sum in weight to $\sum_x|f_x|^2$.

For the one-color spatial bond curl $C_s$ at momentum $k$
write $z_i=e^{ik_i}-1$, $a=|z|^2$, $X=C_s^\dagger C_s=a1-zz^\dagger$,
$h=\sqrt{a(a+4)}$. Use the spatial Euclidean metric, and for
$a>0$ put $\Pi=1-zz^\dagger/a$. Define the nonnegative oscillator
energy $\omega(k)$ by $2\cosh\omega=2+a$, and use the
[free fermion energy $E_m(l)$ and matrix $S_0(l)$](wilson_fock_limit_dec12.md)
of (4) there at spatial momentum $l$. Both energies are bounded
uniformly on $J$. To specify the vacuum-to-pair row $b_R(k,l)$
use the following operations on the original centered mark.
The plane-wave convention on the row at $x$ is $e^{i(k+l)\cdot x}$.

* For a magnetic clover take the average of its four oriented
  linear face rows of $C_s(k)/\sqrt h$, including their base
  shifts. For an electric plane $0i$ take the $i$th bond row
  of $(1+e^{-ik_i})\sqrt h\,\Pi/4$. Both rows act on the
  spatial oscillator polarization. Values at $a=0$ may
  be set to zero.
* For the canonical column $\xi$ of annihilators and then
  creators, the lower two gluino rows use the first two
  rows per color of $S_0(l)^{-1/2}$; the upper two use the
  creator rows of $S_0(l)^{1/2}$ multiplied by the antisymmetric
  spin matrix $\epsilon$ with $\epsilon_{12}=1$.
  Multiply these four rows on the right by the orthogonal
  spectral projection of $S_0(l)$ for $e^{E_m(l)}>1$,
  with the annihilation choice on the possible zero block.
  This is the action of the row on the vacuum bra. It
  follows from [the coherent row metric (3)–(6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
  and [Fock limit §§3–4](wilson_fock_limit_dec12.md).
* Take the tensor product of the two rows, match colors,
  apply the original Clifford matrices and sum terms **before**
  taking the squared Euclidean norm. For $b_{R^\dagger}$ take
  the centered adjoint first. The electric derivative changes
  sign, the magnetic coefficient is real, and the fermion
  operators are adjointed, including the conjugation of all
  scalar coefficients.

Write $d^3k/(2\pi)^3$ for Fourier measure on the principal
cube and always take momentum arguments modulo $2\pi$.
With $\delta_r$ denoting a unit mass at $r$, the reference
measure for momentum $p$ is

$$
 \begin{aligned}
 \nu_{p,m}={}&
 \int \|b_R(k,p-k)\|^2
             \delta_{\exp[-\omega(k)-E_m(p-k)]}\,\frac{d^3k}{(2\pi)^3}\\
 &+\int \|b_{R^\dagger}(k,-p-k)\|^2
             \delta_{\exp[\omega(k)+E_m(-p-k)]}\,\frac{d^3k}{(2\pi)^3}.
 \end{aligned}                                                       \tag{3}
$$

The opposite external momentum on the second line comes
from conjugating $f$. Denote the weighted sum over $p$ by
$\nu_f$. Our convergence assertion is, for every continuous
$b$ on $[0,1]$,

$$
 \boxed{\displaystyle
 \sup_{m,f}\left|\int b\left(\frac{r}{1+r}\right)
                      d(\mu_R-\nu_f)(r)\right|\longrightarrow0 .}     \tag{4}
$$

## 3. Vacuum rows and time translation

We verify (3) of the odd spectral comparison for every fixed
number $n$ of steps (2) there. First fix a spatial displacement
between two marked sites. By [odd spectrum §2](wilson_odd_spectrum_dec12.md)
we may truncate all paths at fixed length and use the ordered
slice calculation on each term of the anticommutator. The
tail error is uniformly exponentially small in that length.
For clarity, in the fixed calculation one first multiplies
$W$ with $W^\sharp$ in the **uncentered** variables. In the
limit the involution $\sharp$ is conjugation of the adjoint
by the inverse Gaussian spatial weight and the inverse flat
Fock density on the left, and these weights on the right.
This follows on each generator: on a scaled derivative it
is $-d-(d\log v)-F^{-1}(dF)$ with the last term vanishing,
and on canonical rows it is exactly the inverse similarity
of the adjoint. Unscaled paths become identity, with their
derivative hits vanishing by [the spacetime calculation §3](wilson_patch_limit_dec12.md).
After centering by the square roots of the two weights this
is ordinary adjunction. Thus both orders in (5) of the odd
spectrum use the same centered free rows.

For an explicit check use the positive auxiliary scalar
transfer of [spacetime calculation §§4–5](wilson_patch_limit_dec12.md).
At eigenvalue $u>0$ of $X+\varepsilon 1$ the top vector is
$\psi(A)=\exp(-h_u A^2/4)$ up to its norm, $h_u=\sqrt{u(u+4)}$.
Multiplication by $\sqrt{h_u}A$ gives a unit first excited
vector from the normalized top vector. By the same completion
of the square, this vector has transfer eigenvalue relative
to the largest equal to

$$
        \frac2{2+u+h_u}=\exp[-\operatorname{arcosh}(1+u/2)] .
$$

On the top bra the matrix element of $A$ to this vector is
$1/\sqrt{h_u}$. The matrix element of $\partial_A/2$ is
$\sqrt{h_u}/4$, since the adjoint is $-\partial_A/2$.
On centering, the bracket after (1) tends to the sum of the
two such derivatives. In detail, $d$ in the uncentered
variables becomes $\partial_A/2$ and conjugation by
$v_\varepsilon^{1/2}$ adds $(X+\varepsilon 1)A/4$, canceled
by the log derivative term with the same spatial weight.
The $\varepsilon A$ difference vanishes in the ordered moments
as proved there. The right derivative at the incoming link
has the same flat generator. On removing $\varepsilon$ the
longitudinal derivative has zero variance and the spatial
curl kills the longitudinal coordinate. This gives the
electric and magnetic rows of §2, since a spatial clover
component divided by $g$ is the sum of its four scaled
imaginary coordinates divided by four.

In the fermion factor the centered annihilator insertion is
$F_0^{-1/2} c F_0^{1/2}$; the creator insertion is
$F_0^{1/2} c^\dagger F_0^{-1/2}$. These give exactly the rows
in §2. The free slice reading can use the empty state of the
free annihilation modes by [Fock limit (7)–(8)](wilson_fock_limit_dec12.md).
A created mode at $l$ has relative eigenvalue $e^{-E_m(l)}$
by (6) there. The gauge and fermion factors are independent
in this calculation. Each term creates precisely one scalar
and one fermion excitation from the vacuum, and the adjoint
has the same particle count. All colors, polarizations and
spinor rows are retained.

In the leading algebra each operation (2) of the odd spectrum
is the following identity for the centered free transfer
$\mathcal T$ (the scalar centered transfer times $F_0$):

$$
                   \mathcal T R^{(n+1)}=R^{(n)}\mathcal T .           \tag{5}
$$

Indeed by [spacetime calculation (5)–(8)](wilson_patch_limit_dec12.md)
the kinetic polynomial at leading order moves an operator
through the Gaussian convolution by the terminating commutator
series. There are no outgoing crossing leaves in (2).
The order may be chosen above the incoming coordinate degree
at every fixed step. The subsequent conjugation by the spatial
weight is precisely the remaining operation of (2). Multiplying
by the Gaussian transfer verifies (5) on Gaussian times polynomial
vectors, without using an unbounded inverse on a state. The
linear changes of scalar coordinates and derivatives and of
fermionic rows preserve the one-of-each form. For the auxiliary
calculation use $X+\varepsilon 1$ at each spatial conjugation;
the vanishing extra terms were just checked. Thus on a
vacuum-to-pair matrix element the $n$ operations multiply
by $e^{-n(\omega+E_m)}$, and on the opposite matrix element
by $e^{n(\omega+E_m)}$. All such factors are bounded for
fixed $n$ uniformly in momenta, $m\in J$ and $0<\varepsilon\le1$.

## 4. From fixed displacement to a whole sheet

For a displacement $z$ let $K_n(z)$ be the limiting
anticommutator kernel of the $n$th mark at $z$ and its adjoint
at zero, as computed in §3 with the specified $m$. Its two
vacuum orders have Fourier representation

$$
 \begin{aligned}
 K_n(z)=\int\!\!\int
 \big[&
 e^{i(k+l)\cdot z}e^{-2n(\omega(k)+E_m(l))}\|b_R(k,l)\|^2\\
 &+e^{-i(k+l)\cdot z}e^{2n(\omega(k)+E_m(l))}
                                     \|b_{R^\dagger}(k,l)\|^2\big]
                  \frac{d^3k\,d^3l}{(2\pi)^6}.
 \end{aligned}                                                       \tag{6}
$$

One obtains the formula by taking the spatial limit first
on the two independent mode lattices, using the plane waves
of §2. The rows are uniformly bounded: the scalar factors are
bounded by $C(\sqrt{a/h}+\sqrt h)$ and the fermion row norm
by $C_J$. At a zero mode use the auxiliary prescription in
§3 for the scalar factor. The exceptional fermion momentum
at zero has vanishing grid fraction. More explicitly, remove
balls of radius $\delta$ in both momenta at a cost bounded
by $C_{J,n}(\delta+1/N)^3$. Off the balls the symbols converge
uniformly on the compact mass interval as the auxiliary
parameter decreases, and the spatial Riemann sums are uniform.
This proves the fixed-displacement convergence including
varying masses and bounded coefficients.

Crucially, [odd spectrum (6)](wilson_odd_spectrum_dec12.md)
gives $|K_n(z)|\le C_n e^{-c_n|z|}$ by taking the fixed
displacement limit. This decay concerns the sum of the two
orders. It is not needed for either separate vacuum order.
For $f_x=N^{-3/2}e^{-ip\cdot x}$ the thermal squared norm
of the $n$th mark is the discrete Fourier sum of its thermal
anticommutator with multiplier $e^{-ip\cdot z}$. Truncate
the displacement at a fixed radius with exponentially small
error for both kernels by the same estimate. Then use (6)
on the retained displacements. This proves uniform convergence
to the absolutely convergent Fourier series of $K_n$ at
every such $p$.

That series equals $\int r^{2n}d\nu_{p,m}(r)$. Indeed change
variables from $l$ to $p=k+l$ on the first line of (6)
and $p=-k-l$ on the second. The resulting density with
respect to $d^3p/(2\pi)^3$ is continuous by bounded convergence:
at a fixed external momentum only a null set of loop momenta
hits a singular point. Its Fourier coefficients are (6), so
uniqueness of continuous Fourier series gives equality at
**every** $p$, including $p=0$. This proves (3) of the odd
spectrum for arbitrary profiles by the weights in §2.
The reference measures have common compact support in
$(0,\infty)$ and bounded mass. The comparison theorem now
proves (4).

## 5. Small energy and scaled time differences

Both terms in (3) have $|\log r|\ge\omega(k)\ge c |k|$ on
the principal cube, since $a\ge c'|k|^2$ and $\omega$ is
bounded. Their densities before $k$ integration are at most
$C_J(a/h+h)\le C'_J |k|$. Hence
$\nu_f(|\log r|\le 2u)\le C_J u^4$ by radial integration.
Apply (4) with a continuous majorant equal to one for
$|\log r|\le u$ and zero for $|\log r|\ge2u$. This proves (2).

For two such spatial sums at separated times use the original
complete ordered trace. With $R,Y$ the centered marks, let
$t$ count the steps from one center to the other in transfer
order, so the two empty gaps contain $t-1,N-t-1$ transfers.
The coefficient in this order is

$$
 \begin{aligned}
 G(t)&=Z_1^{-1}\operatorname{Tr}(T^{N-t-1}M_R T^{t-1} M_Y)\\
     &=\sum_{i,j\ \mathrm{states}}(w_i+w_j)
                \frac{r^t}{1+r^N} R_{ij}Y_{ji},
                        \qquad r=\tau_j/\tau_i .                     \tag{7}
 \end{aligned}
$$

Here $M_R=G_{\rm map}^\dagger R G_{\rm map}$ with
$G_{\rm map}=B^{1/2}L$ as in the odd spectrum, and likewise for $Y$.
For other field orders apply the prescribed odd permutation
and seam signs. These do not affect the bounds. In (7) a
centered time difference multiplies by $\sinh(\log r)$.
Write $d=\min(t,N-t)$. For every fixed integer $j\ge0$ and
$d\ge 2j+3$,

$$
  d^j |\sinh(\log r)|^j\frac{r^t}{1+r^N}
      \le d^j |\log r|^j e^{-(d-j)|\log r|}
      \le C_j e^{-d|\log r|/4}.                                      \tag{8}
$$

The estimate holds also with the orientation of $t$ reversed.
Cauchy–Schwarz first on $|\log r|\le u$ with (2) for $R$
and $Y^\dagger$, then on the complement with the bounded
total masses, gives

$$
 \boxed{\displaystyle
 d^j |(\partial_0^c)^j G(t)|\longrightarrow0
                  \quad\text{whenever }d\to\infty .}                 \tag{9}
$$

Take the upper limit at fixed $u$ first and then $u\downarrow0$.
The adjoint is allowed because electric derivatives reverse
sign and the two coherent rows are exchanged. This holds
uniformly for both spatial profiles of norm at most one,
including the two constant profiles $N^{-3/2}$. It gives no
relative bound between two vanishing amplitudes.

[Finite checks](check_wilson_sheet_limit_dec12.py) cover the
two energies, spectral orders, momentum weights, longitudinal
mode and time-difference factors.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
