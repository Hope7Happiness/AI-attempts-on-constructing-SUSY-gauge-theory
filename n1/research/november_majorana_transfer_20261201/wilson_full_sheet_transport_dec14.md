# Full Wilson current transport and the cost of fitting several time shifts

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at B08 and E07. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
14 December 2026, Los Angeles.
Input main **f073dbaf3f3caefe03f11efa0e5420c6e93fbf92**.

## 1. Transport by the full interacting transfer

Keep [the actual energy and columns (1)](wilson_full_energy_tail_dec14.md)
**77601e585c7548a6acdf04d46b2c5248bb05eed2**
with the incoming restrictions of
[charged orders §1](wilson_charged_orders_dec13.md)
**c767084bce627318464c6d635c9e4ca95cdbe3b5**.
Thus $T'=B^{1/2}K B^{1/2}$ includes the full spatial
Wilson weight, Fock density and temporal convolution.
Use periodic gauge and spatial spin, antiperiodic spin
time, full Gauss space, negative Majorana exponent and
original signed partition. Take $\beta=4/g^2$ with
$\beta/\log N$ in a fixed compact positive interval
and $|m|\le1/2592$. Set $E_*=|\log(1+m)|$.

Take the original potential column $\Psi$ on either
separated arc with incoming energy $c=E_*$ or $-E_*$
respectively, or either parity column with $c=0$.
For interval columns use $c=\pm E_*$, support in
$|E_{ij}-c|\le h$ with $h\to0$ and
$\log\|\Psi\|_2^2=o(N)$ in the two weights, including
the allowed direct sums with one common $c$. Use the
bounded real shifts there. The separation $N/3$ and
its fixed shifts on $3\mid N$ are included.

Write $A(z)$ for the additional centered current with
coefficient list $z$ on the eight original electric and
magnetic outputs, spatial factor $N^{-3/2}$, coupling
factor $1/g$ and all four leaves. With $Y^{[s]}_{ij}
=e^{-sE_{ij}}Y_{ij}$, $E_{ij}=-\log(\lambda_i/\lambda_j)$
at transfer eigenvalues $\lambda_i,\lambda_j$, put

$$
  \mathcal A(s)z=(A(z)\Psi^{[-s]})^{[s]}
               =(T')^s A(z)(T')^{-s}\Psi ,\qquad 0\le s\le D .
$$

Here $D>0$ is fixed. The equality is columnwise,
as specified below. The norm on lists is Euclidean,
the output norm Hilbert–Schmidt with all spectators.

Fix an integer $q\ge1$. For any pairwise distinct
$s_0,\ldots,s_{q-1}$ in this interval and any
$s\in[0,D]$ we prove, with $0<c_q<C_q$ uniform
for all large $N$,

$$
 \boxed{\begin{aligned}
 c_q\|z\|\prod_{\substack{0\le j<q\\{\rm time\ nodes}}}|s-s_j|
 &\le
 \inf_{z_0,\dots,z_{q-1}}
 \frac{\left\|\mathcal A(s)z-
    \sum_{\substack{0\le j<q\\{\rm time\ nodes}}}
              \mathcal A(s_j)z_j\right\|_2}{\|\Psi\|_2}\\
 &\le C_q\|z\|\prod_{\substack{0\le j<q\\{\rm time\ nodes}}}|s-s_j| .
 \end{aligned}}                                                       \tag{1}
$$

The fitting lists are arbitrary complex eight-component
lists. The constants do not depend on the separations
of the nodes. For one node at zero, even refitting
**all eight** original coefficients leaves an error
at least $c_1s\|z\|\|\Psi\|_2$. Subtracting just $A(z)\Psi$
also costs at most $C s\|z\|\|\Psi\|_2$.

## 2. All fixed time derivatives in the signal norm

With $\nu_z$ the free reference in
[sheet limit (3)](../joint65_20261211/wilson_sheet_limit_dec12.md)
**4a02a828eed4a2d5f9a73ab9516ac700cc98cc26**
at zero spatial momentum, we first show for every
fixed nonnegative integer $p$,

$$
 \boxed{\displaystyle
   \frac{\|(\partial_s^p\mathcal A(s))z\|_2^2}{\|\Psi\|_2^2}
     =\int_{r>1}(\log r)^{2p}r^{-2s}\,d\nu_z(r)+o(1) .}              \tag{2}
$$

The error is uniform for $\|z\|\le1$, $s\in[0,D]$.
Mixed scalar products at different orders, times and
lists have the corresponding polarized integral, with
one factor $(-\log r)^p r^{-s}$ from each side. In
particular this evaluates the iterated commutators with
$\log T'$ at zero, using right derivatives.

Here is the domain argument. For each fixed bounded
complex disk in $w$, write $Y(w)=A(z)\Psi^{[w]}$.
An individual entry is holomorphic since each transfer
eigenvector is smooth and one can put $A(z)^\dagger$
on the left vector. The right column of $\Psi^{[w]}$
has locally convergent power series by square summability
at the two bounding real parts, using a slightly larger
disk. At fixed cutoff the columns are in the smooth
domain of the row by the shifted positive power in
[charged slice §2](wilson_charged_slice_dec13.md)
**e65b5da4bf61f47c6f7d603de25c3ee90eea92cd**.
In particular $(T')^{-s}\Psi$ at each fixed right
index $j$ equals $\lambda_j^{-s}\Psi^{[-s]}$ there.
After application of $A(z)$ and $(T')^s$ its complete
squared sum is finite by the negative tail in (1) of
the energy estimate. No inverse is applied to arbitrary
final states.

For any fixed $M>0$, with $E$ acting entrywise by
$E_{ij}$ and $E_-=\max(-E,0)$, that same estimate
gives uniformly on the disk

$$
 \|(1+|E|)^M e^{M E_-}Y(w)\|_2\le C_M\|\Psi\|_2 .
$$

Sum the two tails over integer strips. For the negative
tail take $N$ sufficiently large depending on $M$.
This bound holds for each fixed derivative in $w$
on a smaller disk, by Cauchy's formula first on finite
compressions, then by increasing the compressions.
The same estimates permit differentiation in norm,
by the Taylor remainder on those compressions.

For real bounded $w$, [second current (1), §3](wilson_charged_spectrum_dec13.md)
**2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9**
gives
$$
           \|Y(w)-e^{-cw}Y(0)\|_2=o(\|\Psi\|_2).
$$
Indeed on $X=\Psi^{[w]}-e^{-cw}\Psi$ the squared
action is bounded by
$\|X\|_2\|\{A(z),A(z)^\dagger\}X\|_2$.
The second factor is bounded in the original norm units
by the two separate [contact bounds (2)](wilson_charged_contacts_dec13.md)
**bee2ba1c24735add79de90f99d7d72edadd5c864**.
This convergence holds with every fixed weight
$(1+|E|)^M e^{M E_-}$, first restricting $E$ to
a compact interval, then using the bound with $M+1$.
It also holds for all fixed real derivatives in $w$.
For example use a forward difference of order $j$
with fixed step $a>0$, divided by $a^j$. Its error
from the derivative is bounded by $j a$ times the
supremum norm of the next derivative on the enlarged
interval by repeated integration. Take $N$ then $a$
to their limits.

Differentiate $e^{-sE}Y(-s)$ using these bounds.
For each fixed $p$ this gives
$$
  (\partial_s^p\mathcal A(s))z
   =[-(E-c)]^p e^{-s(E-c)} A(z)\Psi+o(\|\Psi\|_2).                  \tag{3}
$$

These derivatives agree at zero with the commutator
expansion on each column. Indeed the smooth row,
a first-order differential operator with smooth
coefficients at fixed cutoff, has a closed extension
by its adjoint on smooth vectors. Difference quotients
of the incoming column and its image converge in norm
by the preceding bounds, so this extension acts on
the column derivatives. Powers of $\log T'$ on the
image at fixed $j$ use $\log\lambda_j-E_{ij}$, which
is integrable to every required power by the same
bounds. This also justifies the ordered binomial
expansion with no commutation of $A$ and $B$.

Use charged orders (1) on the direct action with
$r=e^{E_{ij}-c}$. On bounded $E_{ij}$ use continuous
cutoffs and a finite net of the multipliers in (3).
The omitted tails are small by the weighted bounds,
and the free reference has common compact support in
$(0,\infty)$. This proves (2). Polarize first on the
lists with a common spectral multiplier, taking the
product of the two real factors in (3) as multiplier.
It follows in particular that

$$
 \frac{\|(\mathcal A(s)-\mathcal A(0))z\|_2^2}
                 {s^2\|\Psi\|_2^2}
  =\int_{r>1}\left(\frac{1-r^{-s}}s\right)^2 d\nu_z(r)+o(1)          \tag{4}
$$

uniformly down to zero by integrating the two first
derivatives on the unit square after rescaling the
time intervals. At zero use the derivative and
$\log r$ respectively.

## 3. Independence of energy-dependent output lists

We need positivity even after mixing different time
derivatives. Put $y=\omega(k)+E_m(-k)$ in the free
upper branch of the sheet limit. Here $k$ is spatial
momentum on the principal cube, $2\cosh\omega=2+a$,
$a=\sum_{i\ {\rm axes}}|e^{ik_i}-1|^2$.
Suppose the eight coefficients in the vacuum-bra
amplitude of the **adjoint** current depend real
analytically on $y$ on the real line, and its integrated
square vanishes. We claim every coefficient is identically
zero. Passing to the vacuum-bra rule for the original
sheets just applies the fixed invertible antilinear map
$-C\gamma_0$ to each four-list by
[physical threshold §2](wilson_current_threshold_dec12.md)
**1ce6e6d6e329665bb05a957bcf472e38bcc830e2**.
We work with the transformed lists. Continuity away
from zero momentum makes the amplitude zero for every
polarization there, including the periodic cube faces.

First take $k=(\pi,q',0)$ with $0<|q'|<\pi$.
Put $z_i=e^{ik_i}-1$ **in this momentum calculation**.
Choose transverse polarization
$(\overline z_2,-\overline z_1,0)$, orthogonal to
the longitudinal vector $(z_1,z_2,0)$.
The magnetic $12$ clover vanishes by the factor
$1+e^{-ik_1}=0$, and the other magnetic curls vanish
on this polarization. The electric $01$ and $03$
components vanish. Only $02$ remains and it is
nonzero since $1+e^{-iq'}\ne0$.

In [Fock limit (4)](../joint65_20261211/wilson_fock_limit_dec12.md)
**f16b0bda11775e81fbec2a49f78dcd4f758888c7**
put $H=4+m-\sum_{i\ {\rm axes}}\cos k_i$,
$E_f=E_m(-k)$ and
$u=e^{E_f}\sin q'/(He^{E_f}-1)$. As in physical
threshold (7), a free fermion column for any two-spinor
$v$ is, after the two half similarities,

$$
          e^{-E_f/2}\binom{-u\sigma_2v}{v}.
$$

Indeed the lower-left block is
$\epsilon_{\rm s}\sigma_2\sin q'/H$ with
$(\epsilon_{\rm s})_{12}=1$ the antisymmetric
two-spinor matrix. The eigencolumn before the
similarities has lower part
$\epsilon_{\rm s}\sigma_2v\sin q'/(He^{E_f}-1)$.
By [the Clifford frame (2)](../continuum_20261124/all_slab_majorana_transfer.md)
**e43f6139774cd87ca54f764fa8f9705667c8726c**
the electric outputs after division by the common
nonzero scalar are $\sigma_2 v,-u v$ in the two
halves. At opposite $q'$ the energy is unchanged
and $u$ changes sign. Testing both signs kills both
electric coefficient rows for every such $y$.
These energies contain an interval. At the endpoints
$q'=0,\pi$ the values of $H$ are $3+m,5+m$,
$E_f=\log H$ there and $\omega$ also increases
between the endpoints. Analyticity kills the electric
lists everywhere.

It remains to use $k=(0,0,q')$ with polarization one
along the first axis in physical threshold (7).
Only the magnetic $31$ contribution needs testing.
After the common factors the two halves give
$u\sigma_1 v,-\sigma_1\sigma_3 v$ with $u$ now
computed at this $k$. Both spin matrices are invertible.
Again opposite signs kill both rows. The energies
range over an interval since at zero $y=E_*$
and at $\pi$ both the gluino and oscillator energies
exceed $E_*$ in the mass cap. This proves the claim.

## 4. Uniform bounds at coinciding times

For an ordered list of nodes write $[s_0,\ldots,s_j]$
for the divided difference of order $j$ in the time
variable. Its continuous extension is
$$
 [s_0,\ldots,s_j]F=
 \int_{\substack{\theta_i\ge0,\ \sum_{1\le i\le j,\ {\rm nodes}}\theta_i\le1}}
 F^{(j)}\!\left(s_0+\sum_{\substack{1\le i\le j\\{\rm nodes}}}
                        \theta_i(s_i-s_0)\right)d^j\theta .
$$

For $j=0$ use evaluation. For distinct nodes integrate
along the coordinate joining nodes zero and $j$, holding
the middle weights fixed. The two boundary integrals
are the divided differences omitting respectively the
first and last nodes, divided in their difference by
$s_j-s_0$. This proves the formula by induction, and
continuity includes every collision.

Take all prefixes through order $q$, now including
$s_q=s$. The Gram matrix of these $8(q+1)$ columns
of $\mathcal A$ divided by $\|\Psi\|_2$ differs in
operator norm by $o(1)$ from the free upper-branch
Gram matrix with scalar functions
$$
             d_j(y)=[s_0,\ldots,s_j]e^{-s y} .
$$
Here the divided difference acts on the variable $s$.
This follows from the mixed form of (2) by integration
over the two simplices. At every node list,
$d_j(y)=(-y)^j/j!+O(y^{j+1})$ at zero by the formula.
They are analytic and linearly independent by increasing
vanishing order. Thus a free null combination would
give eight analytic lists in §3 with identically zero
coefficients, forcing every input list to vanish.
By dominated convergence the Gram matrix depends
continuously on the entire compact set of masses and
nodes, since the free energies and the projected
row amplitudes are bounded, with possible exceptions
to continuity only on sets of momentum measure zero.
Its eigenvalues are therefore bounded above and bounded
away from zero uniformly. These bounds pass to the
actual Gram matrix for all large $N$.

Finally the first $q$ prefixes span exactly the
original first $q$ blocks by the triangular change
of basis. For $s$ distinct from them the last prefix
equals $\mathcal A(s)$ divided by
$\prod_{j\ {\rm earlier\ nodes}}(s-s_j)$ modulo their
span, by the recurrence. Its distance on a list $z$
from this span in signal units is bounded above and
below by constants times $\|z\|$ by the Gram bounds.
At a repeated target node both sides of (1) vanish.
This proves (1). Only fixed bounded times have been
transported. This does not compare the original
electric and magnetic signal strengths at the
macroscopic separation or determine the Ward sign.

[Exact checks](check_wilson_full_sheet_transport_dec14.py)
cover the two special polarizations, confluent time
derivatives, spectator cancellation and the fitting error.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
