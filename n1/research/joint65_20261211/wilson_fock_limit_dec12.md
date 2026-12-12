# Local free fermion contractions in the signed Wilson thermal state

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14 with C18 and current interfaces. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **4e13758411b0e111875feb77b2c05c567aabdb09**.
[All periods](wilson_all_periods_dec12.md) **4d01fefe00c6e817c8ac07ce44c0dd16299f33eb**.

## 1. A statement on the physical slice

Keep the complete measure and parameter domain of (1)–(2) of
the all-period proof, $\beta\to\infty$. Let $V_s=N^3$ and
$V=NV_s$. Use $B=vF$, the spatial gauge weight times the
[canonical Majorana Fock density (2)](../november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md),
the temporal convolution $K$, and
$\rho'=(B^{1/2}K B^{1/2})^N/Z_1$ on the physical space.
For multiplication observables use its diagonal in the gauge
variables, a positive Fock matrix measure of total trace one.
Equivalently this measure is

$$
 \frac1{Z_1}\sum_{i\ \mathrm{states}}\tau_i^{N-1}
        |B^{1/2}Y_i\rangle\langle B^{1/2}Y_i|\,dU
$$

with spatial Haar $dU$ and $Y_i,\tau_i$ from [mixed moments,
§1](wilson_mixed_moments_dec12.md). Use the randomly translated
spatial tree frame of [all periods (8)](wilson_all_periods_dec12.md).
Transform both the links and the Fock vectors by that site
rotation. Denote integration against this framed measure,
including the translation average, by $\omega$. This construction
does not change gauge-invariant multiplication expectations.

Write $c$ for the canonical annihilators, $c^\dagger$ for
their adjoints. Put $F_0=F(1)$ and let $\omega_0$ act only on
Fock variables by the ordinary trace with $F_0^N/\operatorname{Tr}F_0^N$.
The spin seam in time is antiperiodic, the spatial momenta
periodic. For any fixed number of factors in an ordered product
$A$ take site components of $c,c^\dagger$, each optionally
conjugated by $F^s$ for its own fixed real $s$. Write $A_0$
for the same product with $F_0$ in all conjugations. For every
scalar gauge function $f$ in this frame,

$$
 \boxed{\displaystyle
 |\omega(f A)-\omega(f)\omega_0(A_0)|
 \le C_{J,A}\,\omega(|f|^2)^{1/2}\,\beta^{-3/80}.}                    \tag{1}
$$

The constant is uniform in all site choices and $m\in J$.
In particular $f$ may contain any fixed product of scaled
spatial face entries and unscaled link entries by the
all-period moments. The frame is essential when testing colored
entries. There is no assertion of closeness of the full Fock
states in trace norm.

## 2. A pressure tangent at the interacting density

For real $s$ use $B_s=v F^s$ and
$Z(s)=\operatorname{Tr}(K^{1/2}B_s K^{1/2})^N$ on the **same**
Gauss invariants. The factors preserve these invariants. Since

$$
 Z(s)=\|F^{s/2}v^{1/2}K^{1/2}\|_{2N}^{2N},
$$

the three-lines inequality gives convexity of $\log Z(s)$:
imaginary translations give unitaries on the left. At fixed
cutoff $\log F$ is bounded and $K$ is trace class. Thus
differentiation and cyclicity give

$$
 \operatorname{Tr}\rho'\log F
   =\left.\frac1N\partial_s\log Z(s)\right|_{s=1}
   \ge\frac{\log Z_1-\log Z(0)}N .                                    \tag{2}
$$

At $s=0$ a single Gauss average suffices, since its projection
commutes with the transfer. The gauge kernel in this average
is the pure integrand in temporal gauge with holonomy,
nonnegative pointwise. The remaining Fock factor is the trace
of the unitary implementing the holonomy at all sites. Its
modulus is at most $2^{6V_s}$, so
$0<Z(0)\le 2^{6V_s}Z_{\rm g}$. By [all periods (6)–(8)](wilson_all_periods_dec12.md),

$$
 \begin{aligned}
 \omega(\log F)&\ge
 \frac{\log p(D_m(1))}N-C_J V_s\beta^{-1/10}
                    -6V_s(\log 2)/N\\
 &\ge\log\|F_0\|-C_J V_s\beta^{-1/10},\\
 0\le\log\|F_0\|-\omega(\log F_0)
 &\le C_J V_s(\beta^{-1/10}+\beta^{-1/4}).
 \end{aligned}                                                       \tag{3}
$$

Here $p(D_m(1))=\operatorname{Tr}F_0^N$. For the last line
compare the logarithms in the chosen frame using the integrated
one-link form derivative and the mean sum of chords. No bound
on the smallest eigenvalue of the spacetime Wilson operator
in a gauge background is needed.

## 3. Counting occupied free modes

Use the [conjugation matrix (1), (3), (6)](../team_20261124/c14/canonical_source_metric_20261125/proof.md)
$S$ for $F$ on the column of $c$ followed by $(c^\dagger)^T$.
For $S_0$ at identity links and spatial momentum $k$ in the
principal cube put

$$
 H=m+4-\sum_{j\ \mathrm{spatial\ axes}}\cos k_j,\qquad
 P=-\epsilon\sum_{j\ \mathrm{spatial\ axes}}\sigma_j\sin k_j ,
$$

where $\epsilon_{12}=1$ is the antisymmetric two-spinor
matrix and $\sigma_j$ are the Pauli matrices. Use forward
shift symbol $e^{ik_j}$. Then $H\ge1+m$ and
$P^\dagger P=P P^\dagger=|\sin k|^2\,1$ with
$|\sin k|^2=\sum_{j\ \mathrm{spatial\ axes}}\sin^2 k_j$.
On each color,

$$
 \begin{aligned}
 S_0(k)&=\begin{pmatrix}
 H+|\sin k|^2/H & P^\dagger/H\\ P/H & 1/H
 \end{pmatrix},\\
 S_0(k)+S_0(k)^{-1}
   &=\frac{H^2+1+|\sin k|^2}H\,1=2\cosh E_m(k)\,1 .
 \end{aligned}                                                       \tag{4}
$$

The scalar entries include the spin identity. The determinant
is one by the triangular factors. Thus $E_m(k)\ge0$, and the
eigenvalues $e^{E_m(k)},e^{-E_m(k)}$ each have multiplicity two
per color when distinct. At equality the whole block is identity.
In fact with $w_i=1-\cos k_i$,

$$
 2H(\cosh E_m(k)-1)
 =m^2+2(1+m)\sum_{i\ \mathrm{spatial\ axes}}w_i+
       2\sum_{i<j\ \mathrm{spatial\ pairs}} w_i w_j
 \ge m^2+c_J |k|^2 .                                                 \tag{5}
$$

For $0<\delta\le1$ the fraction of momenta with $E_m(k)\le\delta$
is at most $C_J(\delta+1/N)^3$ by the ball count. Equality
$E_m(k)=0$ is possible only at $m=0,k=0$.

Take orthonormal eigenrows of $S_0$ of eigenvalue greater
than one. Write $a_j$ for their linear canonical operators
and $E_j$ for the corresponding energies. Their adjoint rows
span the reciprocal eigenspaces: taking the adjoint reverses
conjugation by $F_0$. On the possible zero block take the
ordinary annihilation rows. The scalar anticommutator of a
linear canonical operator with the adjoint of another is their
row inner product. Orthogonality therefore gives the canonical
anticommutation relations for the $a_j$. They and their adjoints
span all rows, with $6V_s$ annihilators in total. Now

$$
 F_0 a_j F_0^{-1}=e^{E_j}a_j,\qquad
 \log\|F_0\|\,1-\log F_0
       =\sum_{j\ \mathrm{free\ modes}} E_j a_j^\dagger a_j .           \tag{6}
$$

Indeed in the eigenbasis of $F_0$ the first identity gives
$[\log F_0,a_j]=E_j a_j$. The sum on the right has the
opposite commutator, so its sum with $\log F_0$ commutes with
the full matrix algebra. Each number projection has eigenvalues
zero and one and the projections commute. The unitary
$a_j+a_j^\dagger$ flips just its own occupancy. Thus all joint
patterns occur with equal multiplicity one, fixing the scalar
by the empty pattern.

Let $\omega_{\rm vac}$ denote this empty state. With
$\delta=\beta^{-1/40}$, (3), (5) and (6) imply

$$
 \frac1{V_s}\sum_{j\ \mathrm{free\ modes}}
       \omega(a_j^\dagger a_j)
 \le C_J[(\delta+1/N)^3+\delta^{-1}\beta^{-1/10}]
 \le C_J\beta^{-3/40}.                                               \tag{7}
$$

The same bound holds for $\omega_0$, since its occupation
numbers are $(1+e^{N E_j})^{-1}$ and the upper band costs at
most $6e^{-N\delta}$. This includes the zero block at mass zero.

## 4. Local rows and the exact coherent contacts

First take flat conjugations. Split any row of $A_0$ into an
annihilation part $b$ and a creation part $b'^\dagger$ in the
$a_j$ basis. The row norms are bounded by $C_{J,s}$ by (4).
For either state $\nu=\omega,\omega_0$,

$$
             \nu(b^\dagger b)+\nu(b'^\dagger b')
                         \le C_{J,s}\beta^{-3/40}.                   \tag{8}
$$

Indeed the framed state is invariant under lattice translations
because the underlying ensemble is invariant and the tree
origin is translated uniformly. The flat conjugation, the
annihilation projection and the adjoint pairing all commute
with translations. Sum over all site rows of both types at
the specified $s$. The matrix of annihilation coefficients
has squared operator norm at most $\|S_0^s\|^2$; for the
adjoints use the conjugate coefficient matrix with the same
norm bound. The positive occupation matrix with entries
$\nu(a_i^\dagger a_j)$ has trace bounded by (7). Taking the
trace against the coefficient Gram matrices and dividing by
$V_s$ proves (8). This uses no independence of modes in
$\omega$.

In $\omega(f A_0)$ split the leftmost row as above. The
creation part costs $C_{J,A}\omega(|f|^2)^{1/2}\beta^{-3/80}$
by Cauchy–Schwarz, with $b'$ acting on the bra vector.
Anticommute $b$ through the remaining rows. Each scalar
anticommutator is the corresponding ordered two-point
expectation in $\omega_{\rm vac}$ and picks up one minus
sign for each row passed. At the right end the remaining
$b$ costs the same error by (8). The scalar $f$ commutes
with all rows and can be placed on the side opposite the
small vector in each estimate. Iterating, one obtains
$\omega(f)\omega_{\rm vac}(A_0)$ to this accuracy, including
the vanishing odd case. The identical argument for $\omega_0$
with $f=1$ permits replacing $\omega_{\rm vac}$ by $\omega_0$.

Finally compare $S$ in the chosen frame to $S_0$. For the
Hilbert–Schmidt norm, by the finite stencil of the spatial
Wilson and pairing matrices, the resolvent difference formula
for the inverse spatial Wilson matrix, and the uniform bounds
on all three triangular-product factors and their inverses,

$$
 \begin{aligned}
 \|S-S_0\|_{\rm HS}^2
 &\le C_J \sum_{e\ \mathrm{spatial\ bonds}}
                   \|1-U^{\rm tr}_e\|_{\rm op}^2,\\
 \omega(\|S^s-S_0^s\|_{\rm HS}^2)
 &\le C_{J,s} V_s\beta^{-1/4}.                                      \tag{9}
 \end{aligned}
$$

For the second line expand in the two orthonormal eigenbases.
Each difference of real powers on the common compact positive
spectral interval is at most $C_{J,s}$ times the eigenvalue
difference, and each squared entry has the same squared overlap
weight. Use the chord bound two and [all periods (8)](wilson_all_periods_dec12.md).
Translation averaging gives a mean squared error at most
$C_{J,s}\beta^{-1/4}$ for every specified row. Row norm bounds
the operator norm by the anticommutation relation. Telescoping
the ordered product therefore costs
$C_{J,A}\omega(|f|^2)^{1/2}\beta^{-1/8}$, proving (1).

For an actual joint slice source use [the coherent prescription
(8)–(10)](../november_majorana_transfer_20261201/signed_pressure_dec12_inputs/source_transfer_theorem.md)
in canonical $\lambda$ units. Keep its Grassmann permutation
sign, with annihilators to the left of $F$ and creators to
the right. The centered insertion is the ordered product of
$F^{-1/2} c F^{1/2}$ followed by
$F^{1/2}c^\dagger F^{-1/2}$. Thus (1) applies to this complete
source. In particular the scalar from exchanging an annihilator
and a creator at coincidence is retained. For the free answer
put $F_0$ in the **joint** integral and take $\omega_0$.
This is exactly the equal-slice contraction in the original
free antiperiodic Berezin integral by multiplication of the
coherent kernels. Temporal separation needs a further argument.

[Finite checks](check_wilson_fock_limit_dec12.py) test the
conjugation, occupation, contact, row and tangent identities.

Signed by OpenAI Codex GPT-6, /root, under Li Botao.
