# Two end intervals in a Wilson thermal trace with many insertions

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87**.

## 1. Thermal estimate

Use the [ordered patch theorem (1)–(2)](../joint65_20261211/wilson_patch_limit_dec12.md)
**626607a1cbf3dc60934ca61aba658e8ec6a4ce16**
and [the interval adjoint in §2](../joint65_20261211/wilson_two_interval_limit_dec12.md)
**d50a387d31d5d97ee7acae78a7f1fea702ab5124**.
Take the physical
$a=(36\cdot3^n)^{-1}$, $N=36\cdot3^{2n}$,
$\beta=4/g^2=4\log N$, $|m|\le1/2592$.
The expectation $\langle\cdot\rangle_m$ uses the complete
signed Wilson–Majorana law, negative exponent, division by
$\operatorname{Pf}(C)$, periodic gauge and spatial spin,
antiperiodic time spin. Put the seam outside the marked
window with its prescribed signs.

In the notation of the patch theorem, $T=K^{1/2}BK^{1/2}$
is the neutral transfer with kinetic convolution $K$ and
spatial weight times Fock density $B$. Let
$Z_1=\operatorname{Tr}T^N$ in these transfer units.
For a bounded-width interval of $s$ slices write $A$
for its marked operator between kinetic half factors.
Allow a fixed number of local invariant polynomials of
bounded degrees and coefficients in links, their conjugates,
canonical gluinos and $\sqrt\beta(U_f-1)$ on elementary
faces and its conjugate. Spatial placements are arbitrary.
Use the joint map on each slice, all crossing colors and
the original order. Then, for the Schatten fourth norm,

$$
 \boxed{\displaystyle
 \|T^{N/4-s} A\|_4+\|A T^{N/4-s}\|_4\le C Z_1^{1/4}.}               \tag{1}
$$

Indeed, take $D=T^{N/2-2s}$ and $Q=A A^\dagger$.
For large $N$, $D,Q$ are bounded, $D$ is trace class
and $N/4-s$ is a nonnegative integer. Then

$$
 \begin{aligned}
 \|T^{N/4-s} A\|_4^4
 &=\operatorname{Tr}(D Q D Q)
 \le\operatorname{Tr}(D^2 Q^2)
 =\operatorname{Tr}\left[T^{N-4s}
                       A A^\dagger A A^\dagger\right]\le C Z_1 .
 \end{aligned}
$$

The difference in the inequality is
$\|D Q-Q D\|_{\rm HS}^2/2$. For the last bound all four
copies occupy just $4s$ consecutive slices. The adjoint
reverses the ordered rows, exchanges creation and
annihilation, conjugates coefficients and reverses
crossing arguments. By the interval adjoint proof these
are allowed patch insertions, with dual color contractions
and the actual spin continuation. Adjacent intervals
compose with a full $K$, leaving their original two
distinct endpoint slices. Patch (1) bounds the resulting
trace in units of $Z_1$, since all free covariances of
fixed blocks there are bounded. Apply the same argument to
$A^\dagger$ to finish (1).

Suppose now the whole list lies in a window of at most
$N/2$ consecutive slices. At its two ends place disjoint
intervals of the above type, with widths $s_1,s_2$.
In the middle allow a fixed number of unscaled insertions
on individual slices, spatially local and invariant, with
bounded degrees and coefficients. Also allow a fixed number
of disjoint bounded-width groups of such local polynomials
with **unscaled** temporal links and arbitrary shared
gaps inside a group. Each group's crossing colors have
bounded spin and form bounded spatial clusters of even
total doubled spin. Keep their invariant ends.
A bounded number of other unscaled spatial factors on any
marked slice can be included in its joint map. Then

$$
 \boxed{\displaystyle
 |\langle O\rangle_m|\le C_\epsilon\beta^\epsilon
             \quad(\epsilon>0),}                                    \tag{2}
$$

with constant cost if the middle uses single spatial
slices only. Explicit scalar prefactors on the end
intervals multiply the right side unchanged.

To check (2), spend $N/4-s_1$ blank slices on the left
and $N/4-s_2$ on the right out of the long empty gap.
Each end thus costs (1), and exactly $N/2$ slices
remain. In these slices use
[the uncollapsed trace (3)](../joint65_20261211/wilson_pointwise_contacts_dec12.md)
**331a0442da9136c7ff1f396ff487ad2bb89d8a99**
for its algebraic placement and
[the joint row bound (5)–(6)](../joint65_20261211/wilson_sheet_contacts_dec12.md)
**dd8f6241c361890f95cbfe325402554f88dc5fd8**.
In temporal gauge on marked gaps the holonomy stays
outside. Each slice has two factors of the form
$G=B^{1/2}K^{1/2}$ and its adjoint with the appropriate
static indices, separated by a bounded normalized
multiplication. On the neutral space
$\|G\|_{2N}=Z_1^{1/(2N)}$. On the bounded number of
charged gaps use [static iteration (2)](../joint65_20261211/wilson_static_iteration_dec12.md)
**13695565944a7c3bd656ff0c3a56404f2e8fcb4a**
with total loss at most $C_\epsilon\beta^\epsilon$.
For spatial marks alone every gap is neutral.
Schatten Hölder now uses
$1/4+1/4+N/(2N)=1$, yielding (2) after division.
We did not use an eight-divisibility condition for the
pointwise contact theorem. The trace rule is algebraic
and the patch and static estimates hold at these periods.

## 2. Scalar marks at arbitrary physical separations

Let $R$ be one local invariant polynomial in **unscaled**
links and conjugates in a bounded spacetime box, with
$R(1)=0$ at identity links. Take any fixed number of
unscaled local invariant scalar spatial polynomials $M_i$
on single slices. Coefficients, degrees and lattice radii
are bounded. Keep all positions inside a common window of
at most $N/2$ slices. In particular this includes a fixed
compact physical support with its lattice collars for all
large $n$. Uniformly in every placement,

$$
 \boxed{\begin{aligned}
 |\langle R\rangle_m|&\le C g^2,\\
 \left|\left\langle R\prod_{i\ {\rm marks}} M_i\right\rangle_m
       -\langle R\rangle_m\prod_{i\ {\rm marks}} M_i(1)\right|
     &\le C_\epsilon g^4\beta^\epsilon .
 \end{aligned}}                                                      \tag{3}
$$

Here each coefficient can be chosen after fixing all
positions, independently of the gauge configuration.

First, $R$ is $g^2$ times a polynomial allowed in (1)
with bounded coefficients. To see the full second power,
fix a tree in the box. Each remaining link is represented
by a based loop, a product of boundedly many transported
faces or their inverses by commuting neighboring axis
steps and cancelling backtracks. Write the polynomial
in these loop variables and subtract its constant term.
One may first average the coefficients over simultaneous
conjugation, leaving the restricted polynomial unchanged.
The term linear in any loop difference is a multiple
of its trace since the adjoint has no invariant covector.
For a loop $U$ in the fundamental representation of $SU(2)$,

$$
 \operatorname{tr}(U-1)=-\tfrac12
                 \operatorname{tr}[(U-1)^\dagger(U-1)] .
$$

The conjugate difference obeys the same identity.
All terms therefore have at least two loop differences.
Telescope the products of faces and undo the tree gauge.
Each difference contributes one factor $1/\sqrt\beta=g/2$
and a transported scaled face, reversing and conjugating
for inverse orientation. All paths and the resulting
coefficient sums remain bounded. These are identities of
invariant polynomials, allowing the invariant sums of
terms to be kept together. This proves the first line of
(3) by the patch theorem. The same argument applies to
$M_i-M_i(1)$.

Expand each $M_i$ in its constant and this remainder.
In a term with at least one remainder, first include
all marks in the time interval of $R$ in that same
interval. If all remaining positions are there, patch
(1) gives $C g^4$, dividing $R$ and one remainder
by $g^2$ each. Otherwise use the two outermost occupied
groups as ends, collecting all marks at a common time.
Each end contains $R$ or a remainder, so (1)–(2) give
$C_\epsilon g^4\beta^\epsilon$ by extracting $g^2$ at
each end. If $R$ lies between two remote ends, its
temporal colors satisfy (2) by invariance under the center
on one side of each gap, within its fixed box. This
proves (3) including arbitrary time coincidences.

## 3. The two local fermions

Alternatively take $R$ to be a local invariant word
with two canonical gluinos and link factors including
one covariant spatial polynomial color row, transforming
in the adjoint at its base. Other factors are unscaled
and bounded in degree and coefficient. As above the
polynomial row vanishes at identity links, by constant
color rotations. One telescoping difference suffices to
write it as $g$ times a sum of terms with **one** scaled
face and unscaled links. The free result of the patch
theorem after division by $g$ vanishes, since the
Gaussian insertion is linear and centered, independently
of the two Wick slots. Thus $\langle R\rangle_m=o(g)$.
Moreover

$$
 \boxed{\displaystyle
 \left|\left\langle R\prod_{i\ {\rm marks}}M_i\right\rangle_m
       -\langle R\rangle_m\prod_{i\ {\rm marks}}M_i(1)\right|
                   \le C g^3 .}                                     \tag{4}
$$

If a nonconstant mark and $R$ occupy the same bounded
interval take $g$ and $g^2$ out there when all other
marks are absent or constant. At two distinct outer
ends use (2) with cost one when $R$ is at an end, and
$g^4\beta^\epsilon$ when it is internal. Choose
$0<\epsilon<1/2$ in the latter case. This proves (4).
The two gluinos together have even center character
in the adjoint and the same fixed cluster condition
holds. No division by a configuration Pfaffian occurs.

These bounds use two short end intervals and unscaled
middle factors. They do not estimate arbitrary products
of scaled fields in many separated intervals.

[Exact checks](check_wilson_end_intervals_dec13.py)
test the fourth trace inequality with noncommuting
operators, the unused lengths and the scalar cancellation.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
