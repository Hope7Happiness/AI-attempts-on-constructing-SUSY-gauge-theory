# Conditional Wilson fermion contractions at the center of either thermal arc

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the B08 interface. Human operator Li Botao.
OpenAI Codex GPT-6 /root, analysis and exact diagnostics.
13 December 2026, Los Angeles. Input main
**0fcea1e2dcdfdd19aaba52eee95c82e4d0a55727**.

## 1. Original current columns

Use [charged tails §§1–4](wilson_charged_tails_dec13.md)
**a21f8cd5944653f9018231b703d0e6493feaf300**.
Thus $V_s=N^3$, $V=N^4$, $|m|\le1/2592$,
$\beta=4/g^2$ with $\beta/\log N$ in a compact positive
interval. Retain periodic spatial spin and gauge links,
antiperiodic spin time, the full signed measure with
partition $Z_N$, both halves of each thermal weight,
all clovers, spin and color outputs and the physical
Gauss constraint.

Take any potential column $\Psi$ of that theorem,
including the allowed shifts and interval columns.
For multiplication observables let $\omega_\Psi$ be
the state from the Fock matrix
$\Psi(U)\Psi(U)^\dagger dU/\|\Psi\|_2^2$ with product
Haar and all right indices contracted. Use the spatial
tree frame of [the thermal Fock calculation (1)–(9)](../joint65_20261211/wilson_fock_limit_dec12.md)
**f16b0bda11775e81fbec2a49f78dcd4f758888c7**
including the uniform translation average of the tree
partition. Apply its site rotations to both gauge links
and Fock vectors. This leaves every gauge-invariant
reading unchanged.

Write $F=F_m^{\rm can}$ for the original canonical
Fock density and $F_0=F(1)$ for its identity-link
value. Let $\omega_0$ be the ordinary Fock trace with
$F_0^N/\operatorname{Tr}F_0^N$. In $A$ take any fixed
ordered product of site components of the annihilators $c$
and creators $c^\dagger$, each optionally conjugated by
$F^s$ with its own fixed real $s$. Replace these factors
by the flat conjugations to obtain $A_0$. For every
square-integrable scalar gauge spectator $f$ in the
tree frame,

$$
 \boxed{\displaystyle
 |\omega_\Psi(f A)-\omega_\Psi(f)\omega_0(A_0)|
    \le C_A\,\omega_\Psi(|f|^2)^{1/2}\,\beta^{-3/32}.}               \tag{1}
$$

The bound is uniform in site placements, including
collisions, and at every mass in the cap. On $|m|\ge m_0>0$
one can replace the last factor by $C_{m_0}\beta^{-1/8}$.
The estimate is in units of the charged signal itself.

## 2. The full Fock energy on a charged column

Apply (4) of charged tails with $D=T'=B^{1/2}KB^{1/2}$
and $W=F^{-1}$. This is bounded at each fixed cutoff,
commutes with the spatial multiplication $B=vF$, and
preserves gauge invariants. The transfer inside the
power reduces exactly to $v^{1/2}K v^{1/2}$ tensored
with the Fock identity on the invariant space. As in
§2 of the thermal Fock calculation its trace power is
bounded above by $2^{6V_s}Z_{\rm g}$, for $Z_{\rm g}$
the original pure integral. This follows by retaining
one Gauss average at the temporal seam and bounding the
Fock trace of its unitary by the whole dimension. Thus

$$
 \begin{aligned}
 -\omega_\Psi(\log F)
 &\le\log\omega_\Psi(F^{-1})
 \le C+\frac1N\log\frac{2^{6V_s}Z_{\rm g}}{Z_N},\\
 \omega_\Psi(\log F)&\ge\log\|F_0\|-C V_s/\beta .                    \tag{2}
 \end{aligned}
$$

The first inequality is scalar Jensen in the spectral
law of $F$. For the second line use [compact signed
pressure (1)](wilson_compact_pressure_dec12.md)
**040aac2f82b0fb505e4b23cd6bafa513cf13ef2d**
and boundedness of the Wilson integral by [its Lipschitz
estimate (6)](../joint65_20261211/joint_pressure_integral_dec12.md)
**06912f0508a715ed4c2645317eab7a615b5f79be**.
In particular
$\log Z_N\ge\log Z_{\rm g}+\log\operatorname{Tr}F_0^N-CV/\beta$
and $\operatorname{Tr}F_0^N\ge\|F_0\|^N$. No modified
vacuum denominator occurs in (1).

Use [the tree bound and logarithm (7)–(8)](../joint65_20261211/wilson_all_periods_dec12.md)
**8440d56b7047d69a404e39a63de49972ff562650**
at tree side $\lfloor\beta^{1/4}\rfloor$. In this
frame the mean sum of all spatial bond chords is at most

$$
 C V_s\beta^{-1/4}
   +C\beta^{1/4}\sum_{f\ {\rm spatial\ faces}}
                        \omega_\Psi(\sqrt{2E_f})
 \le C V_s\beta^{-1/4} .
$$

Here $E_f$ denotes the face deficit and the last bound
uses charged tails (1). Pointwise the operator norm of
the difference of the logarithms is bounded by a fixed
multiple of this chord sum. Consequently

$$
    0\le\log\|F_0\|-\omega_\Psi(\log F_0)\le C V_s\beta^{-1/4}.
                                                                         \tag{3}
$$

The frame average is important for this comparison.

## 3. All local rows in the measured state

Equation (6) of the thermal Fock calculation expresses the
nonnegative operator on the left of (3) before expectation as
$\sum_{j\ {\rm free\ modes}} E_j a_j^\dagger a_j$,
with $a_j$ the flat canonical annihilators in energy
coordinates and $E_j\ge0$. There are $6V_s$ such modes.
The count at energies below $r=\beta^{-1/16}$ is at most
$C V_s(r+1/N)^3$ by its (5). The remainder costs at
most $1/r$ times (3) in expected occupation. Thus

$$
    \frac1{V_s}\sum_{j\ {\rm free\ modes}}
       \omega_\Psi(a_j^\dagger a_j)\le C\beta^{-3/16}.              \tag{4}
$$

This retains the possible zero block. For $|m|\ge m_0$
the free dispersion has a uniform positive lower bound,
so (3) gives $C_{m_0}\beta^{-1/4}$ instead. Both estimates
hold for $\omega_0$ by its occupation numbers
$(1+e^{NE_j})^{-1}$.

The charged state is translation invariant after frame
averaging by charged tails §3. For one flat conjugated row
write $b+b'^\dagger$ for its annihilation and creation
parts. The Gram matrices of the two coefficient lists
summed over all site rows have bounded operator norm by
the bounded spectrum of the flat one-body conjugation
matrix and orthogonal compression onto the two parts.
Contract with the positive occupation matrix, use its
trace in (4) and divide by $V_s$. This gives
$\omega_\Psi(b^\dagger b)+\omega_\Psi(b'^\dagger b')
\le C\beta^{-3/16}$ for each row, also in $\omega_0$.
Move the first annihilation part to the far right with
the canonical anticommutators, preserving every crossing
sign. Both end errors cost at most
$C_A\omega_\Psi(|f|^2)^{1/2}\beta^{-3/32}$ by Cauchy
with $f$ on the other vector. The remaining scalar
contractions are the flat empty-state contractions.
Induct over the number of rows, then use the same
calculation in $\omega_0$ to restore the free thermal
answer. In the gapped case use the stronger occupation
bound above.

For the actual powers of $F$ use the one-body matrix $S$
of its conjugation on annihilators and creators and $S_0$
for $F_0$. The pointwise finite-stencil comparison of
(9) in the thermal Fock calculation bounds
$\|S^s-S_0^s\|_{\rm HS}^2$ by $C_s$ times the sum of
squared spatial chords. Each chord is at most two.
The tree estimate and translations then bound the
mean squared row difference by $C_s\beta^{-1/4}$.
The canonical anticommutation relations bound each row
operator by its coefficient norm. The other rows have
bounded norm, so telescoping costs
$C_A\omega_\Psi(|f|^2)^{1/2}\beta^{-1/8}$.
This proves (1).

## 4. A physical three-insertion consequence

Take a fixed gauge-invariant onsite fermion polynomial
without gauge coefficients on a slice, and let $A$ denote
its **joint** centered insertion as in the [coherent map
(8)–(10)](signed_pressure_dec12_inputs/source_transfer_theorem.md)
**75324f1cb1179284b54652d2eb2dc8f16e2087a5**.
In each ordered term put all annihilators on the left
of $F$ and creators on the right with the original
Grassmann sign. After centering these are factors
$F^{-1/2}c F^{1/2}$ followed by
$F^{1/2}c^\dagger F^{-1/2}$. Thus (1) keeps the
coincident scalar from exchanging the two orders.

For the first class of columns let $\Psi_z$ display its
polarization and $M(v)$ the physical current matrix on
the corresponding arc. For the adjoint class take the
adjoint row list as the varying linear list and use
its corresponding squared norms. For a bounded
gauge-invariant spatial spectator $f$, polarization gives

$$
 \boxed{\begin{aligned}
 &|\operatorname{Tr}[\Psi_y^\dagger f A\Psi_z]
   -\omega_0(A_0)\operatorname{Tr}[\Psi_y^\dagger f\Psi_z]|\\
 &\qquad\le C_A\beta^{-3/32}\|f\|_\infty
                 \|\Psi_y\|_2\|\Psi_z\|_2 .
 \end{aligned}}                                                       \tag{5}
$$

Indeed normalize each column by its own positive norm
and apply (1) to the four sums with phases $1,i,-1,-i$.
A nonzero linear combination is a scalar times an allowed
unit-list column. This argument also works for a
non-Hermitian insertion by the complex polarization
identity. In particular
$\|\Psi_z\|_2^2=z^*M(v)z$ for the direct column.
No uniform lower bound on a mixed entry was used.

When $v$ is an even integer, the first trace in (5)
for the direct columns equals

$$
 Z_N^{-1}\operatorname{Tr}\left[
    R(y)^\dagger (T')^{v/2} f A (T')^{v/2} R(z)(T')^{N-v}\right].
$$

For the adjoint columns the midpoint is on the other
arc and one needs $N-v$ even there. At these placements
the insertion uses the original signed histories with
the separated two-step current marks, since both gaps
from the midpoint exceed their supports. The spatial
profiles on the two marks remain the two constant sheets.
A local spectator can break translations, so an anchored
point probe cannot be substituted for a sheet in this
last identity unless the spectator is translated too.
The result leaves the two-current sign and physical
tuning problem open.

[Exact checks](check_wilson_charged_fermions_dec13.py)
cover the mode counts, full canonical permutations,
polarization and both midpoint placements.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
