# Uniform two-sheet comparison at every Wilson time, including the contact

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **f05edd12652ce05f09b14cd6e60ed7b399e4714e**.
[Joint contact algebra](wilson_sheet_contacts_dec12.md)
**5ec54f28f853fb993318368092c85a306177ab19**.
[Sheet spectrum](wilson_sheet_limit_dec12.md)
blob `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26`.

## 1. Original and comparison coefficients

Use the [Wilson theory, currents and profiles](wilson_sheet_contacts_dec12.md)
of §1 there, $N\ge36$, $\beta=4/g^2\to\infty$,
$\beta\le B_0\log N$ and $m\in J\Subset(-1,\infty)$.
Let $O_1,O_2$ be any two of the specified components.
Keep the original trace order and antiperiodic continuation.
For the free answer use exactly the [spacetime rule (1)](wilson_patch_limit_dec12.md):
set unscaled links to identity, use the periodic four-dimensional
curl projection for each independent color, and contract the
gluinos with the free thermal Wilson inverse times $C^{-1}$,
where $C$ is the original charge matrix. In particular use the
same time and spatial arguments and the joint clover leaves.
Then

$$
 \boxed{\displaystyle
 \sup_{m,t,f,h}\left|
 \langle O_1(0,f)O_2(t,h)\rangle_m-
 \langle O_1(0,f)O_2(t,h)\rangle_{\rm free}\right|\longrightarrow0 .} \tag{1}
$$

Here $0\le t<N$ and both spatial squared norms are at most
one. The pair is uniformly bounded, including when $t=0$
and $f,h$ are constant $N^{-3/2}$. This includes the full
spatial sum at one end against the other end at the origin,
by translation. Equation (1) gives absolute error in these
units. It does not compare two quantities by division.

It suffices to compare the two spatial Fourier multipliers
uniformly. Use $f(x)=N^{-3/2}e^{-ip\cdot x}$,
$h(y)=N^{-3/2}e^{ip\cdot y}$ for spatial lattice momentum
$p=2\pi n/N$ on the three-torus. Indeed if $a_t(z)$ is the
pair at displacement $z=x-y$, its multiplier is
$\sum_{z\ \mathrm{displacements}}e^{-ip\cdot z}a_t(z)$.
Translation invariance diagonalizes the bilinear pairing
in opposite momenta and Cauchy–Schwarz gives the claimed
reduction. One can take $0\le t\le N/2$, interchanging
the rows for $t>N/2$. The permutation of the two odd rows
and continuation by one period each cost a minus sign.
Keep the initial order at time zero.

## 2. The spectral expression before contact corrections

For each point use the full centered marks $R_x,Y_y$ of
[sheet spectrum (1)](wilson_sheet_limit_dec12.md) for the
two components. Write $R(f),Y(h)$ for their spatial sums.
With $\tau_i$ the eigenvalues of the spatial-centered transfer
$T'=B^{1/2}KB^{1/2}$ and $w_i=\tau_i^N/Z_1$, denote the
following expression by $D_t(f,h)$, even for $t=0,1$:

$$
 D_t(f,h)=\sum_{i,j\ \mathrm{states}}(w_i+w_j)
       \frac{r^t}{1+r^N} R(f)_{ij}Y(h)_{ji},
                         \qquad r=\tau_j/\tau_i .                    \tag{2}
$$

The notation $D_t(x,y)$ means the two point profiles.
The spectral sum is absolutely bounded by the two masses
of [odd spectrum (1), (6)](wilson_odd_spectrum_dec12.md)
via Cauchy–Schwarz, since $r^t/(1+r^N)\le1$.
For $t\ge2$ up to half the period (2) is the original
pair. Indeed on different center slices the two ordered
one-step marks $K^{1/2} B W K^{1/2}$ multiply with
$t-1,N-t-1$ ordinary transfers in the gaps. Even at $t=2$
the two adjacent temporal kernels of each center are distinct
from the other's. Derivatives at either end use precisely
these separate kernels, with just the unmarked spatial
density at the common intermediate slice. The true ordered
trace is thus (7) of the sheet proof. For $t=1$ the same
verification holds if the point supports are spatially
disjoint by distance greater than ten. On the one common
transition the derivatives then act on distinct bonds of
the convolution. Hence
$a_1(x-y)-D_1(x,y)$ vanishes beyond that fixed distance.

For the plane waves of §1 and any fixed $t\ge0$, (2) converges
uniformly to a continuous function of $(p,m)$ sampled at the
allowed lattice momenta. To see this, use polarization of
[sheet spectrum (3)–(4)](wilson_sheet_limit_dec12.md) on
$R(f)$ and $Y(h)^\dagger$. Both carry the wave $f$.
Adjunction exchanges the two coherent rows and changes the
sign of the centered temporal derivative, with conjugated
coefficients. These are precisely the allowed linear
combinations of individual planes, including the indicated
spinor components. The polarized spectral measure has
densities obtained by polarization of the two squared
norms in (3) there. The test $r^t/(1+r^N)$ tends to
$r^t\mathbf1_{\{r<1\}}$ uniformly outside
$|\log r|\le u$ for each fixed $u>0$, interpreting $r^0=1$
at zero. Extend continuously through the omitted band with
modulus at most one and use the compactified spectral
convergence. By the low-energy estimate (2) of that proof
both omitted contributions have limit superior at most
$C_J u^4$, by polarization or Cauchy–Schwarz.
The limiting function is continuous: for the surviving
vacuum-to-pair term the integrand contains
$e^{-t(\omega(k)+E_m(p-k))}$ and the two bounded row
amplitudes of the sheet proof. The exceptional sets
$k=0$ and $p-k=0$ have measure zero for each limiting
momentum, so bounded convergence applies. This includes
$t=0$. For times tending to infinity with $t\le N/2$ the
same low-band estimate and the factor $e^{-tu}$ off it
give uniform convergence of (2) to zero.

## 3. The equal-time remainder

For $t=0$ we prove

$$
                  |a_0(x-y)-D_0(x,y)|
                      \le C_J e^{-c_J\,{\rm dist}(x,y)},             \tag{3}
$$

where distance is in the periodic spatial graph.
For bounded distance use the two spectral mass bounds and
[pointwise convergence on all periods](wilson_patch_limit_dec12.md),
or its uniform boundedness consequence. For distance greater
than ten expand each complete mark in finitely many terms

$$
               B W_x=L_x B H_x,\qquad B W_y=L_y B H_y .
$$

The $L,H$ here are left and right factors of these terms.
Each row $c$ is on the left, each $c^\dagger$ on the right.
For a spatial leaf place its scaled multiplication on the
left. For a temporal leaf use its scaled angular derivative
on either the left or the right as in (1) of the sheet
proof, including the scalar and color contractions. These
are ordered differential products before the power trace.
Let $|L|,|H|\in\{0,1\}$ denote fermion parity.

The exact joint term in order $x,y$ is

$$
       (-1)^{|H_x||L_y|} L_x L_y B H_x H_y .                          \tag{4}
$$

Indeed the [coherent identity (8)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md)
preserves the order within each of the two lists. Only the
creator at $x$ crossing the annihilator at $y$ gives a
minus sign. Derivatives use distinct links and the
[private-leaf calculation, §4](wilson_sheet_contacts_dec12.md)
applies with both rows in the same coherent integral. No
projection intervenes between the individual color factors.

In contrast, (2) at zero uses $w_i$ alone. With
$\Phi$ the normalized spatial reading of
[ordered slice §1](wilson_slice_limit_dec12.md) it gives
$\Phi(W_x W_y)$ after summation over the terms, by completeness
in the two-point product of the centered rows. Thus the
difference between (2) and the actual term (4), in that
direction, is

$$
 \Phi\!\left((B^{-1} L_x B)
  \left[H_x(B^{-1} L_y B)-
       (-1)^{|H_x||L_y|}(B^{-1} L_y B)H_x\right]H_y\right).           \tag{5}
$$

Products here are understood after all invariant contractions.
In particular the intermediate physical projection in (2)
is removed only between the full invariant marks. To justify
(5) on the thermal vectors, use [mixed moments (7)–(10)](wilson_mixed_moments_dec12.md):
the scaled derivatives and the conjugations have bounded
quadratic readings in both adjoint orders. The label
and spatial moments needed in that proof hold for all the
present periods by [all periods (1)](wilson_all_periods_dec12.md).

The inverse conjugation in (5) consists of the original
derivatives, the spatial Wilson log derivative, and the
canonical fermion conjugations and derivative pairs.
The last ones have the inverse spatial Wilson walks in
(9) of the mixed moment proof. In particular the expansion
of $B^{-1} L_y B$ has terms of total walk length $b$
supported within distance $C(1+b)$ of $y$ and of summed
coefficient norm at most $C e^{-c b}$, with uniform
constants on $J$. Each term has the original parity.
If this support misses that of $H_x$, the square bracket
vanishes termwise: derivatives then miss the opposite
multipliers and the two canonical lists graded-commute.
All surviving terms require $b\ge c'\,{\rm dist}(x,y)-C'$.
The mixed moment bound for products absorbs a polynomial
in the path lengths, still leaving exponential decay after
summing, including the independent walk expansion at $x$.
This proves (3). In particular a coincident contact has
not been discarded by multiplying two centered fields.

## 4. Identification on the full momentum grid

We give details of the Fourier limit to avoid summing
pointwise errors over the sheet. For the free answer at
fixed $t$ the spatial multiplier converges uniformly to
a continuous function of $(p,m)$. Indeed in each contraction
sum over an independent spatial loop momentum $k$ and the
two independent temporal momenta $u,v$ of the two lines,
with normalized factors $N^{-3},N^{-1},N^{-1}$.
The gauge factor is the bounded symbol of the periodic
curl projection at $(k,u)$ including the bounded clover
phases. The fermionic factor uses the antiperiodic grid at
$(p-k,v)$ and has norm at most $C_J/|(p-k,v)|$ by
[the Wilson symbol (2)](thermal_mass_response_dec12.md).
Here momenta are reduced to the principal torus. The sign
of both time phases is fixed by the ordering, with one
factor $e^{\pm iut}$ and one $e^{\pm ivt}$. A simultaneous
reflection of loop momenta is immaterial to the estimates.

The region $|(p-k,v)|<\eta$ costs at most $C_J\eta^3$
by four-dimensional shells on the shifted grid, uniformly
in $p$ since $p-k$ runs over the full spatial grid.
Off this region the other ball $|(k,u)|<2\eta$ costs
at most $C_J\eta^{-1}(\eta+1/N)^4$. The corresponding
integral bounds hold as well. With continuous cutoffs
between $\eta$ and $2\eta$ at each pole the remaining
symbols are uniformly continuous on the compact parameters.
Hence the Riemann sums converge uniformly for fixed time.
For $t\to\infty$, $t\le N/2$, uniformly approximate the
cut symbol **before** the time phases by a fixed trigonometric
polynomial in the loop variables, uniformly in the other
parameters. For instance use product Fejér convolution
and the common modulus of continuity. The time coefficient
then vanishes exactly on either grid once the time and
its distance to the period exceed the degree. This proves
vanishing of the free multiplier in the diverging-time
case by first fixing $\eta$, then sending it to zero.

For fixed $t$, §2 gives a continuous limiting multiplier
for the spectral expression. Its fixed-displacement
coefficients therefore converge by spatial Riemann sums,
uniformly in $m$. By the [spacetime comparison (1)](wilson_patch_limit_dec12.md)
the actual coefficient at each fixed displacement converges
to the corresponding coefficient of the free multiplier.
It follows that each fixed-displacement contact difference
also has a continuous limit in $m$. At $t=0$ truncate the
contact Fourier sum at a fixed spatial radius with uniform
exponentially small error by (3); at $t=1$ its support is
already fixed. Thus the actual multiplier has a continuous
limit at every fixed time, uniformly on the sampled grid.
For each $m$ all Fourier coefficients of this continuous
function agree with the free ones. Uniqueness by Fejér
convolution gives equality at every $p$. This argument
puts no spatial summability hypothesis on either separate
vacuum order in (2).

Along any failing sequence take a subsequence with time
fixed or diverging in the chosen half period. The preceding
calculation and §2 rule out both possibilities. This proves
(1). In particular the entire two-sheet functional is
bounded at every time, and its difference from the free
one tends to zero even at a common time. No estimate is
given on the relative error of a vanishing long-time
coefficient or on the inverse of the Ward mixing matrix.

[Finite checks](check_wilson_sheet_pair_dec12.py)
test the coherent sign, the joint remainder, polarization
and thermal Fourier counting.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
