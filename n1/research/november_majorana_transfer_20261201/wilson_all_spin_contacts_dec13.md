# All Wilson spin components with a second-order single-equation contact

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana
C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao.
OpenAI Codex GPT-6 /root, proof and exact diagnostics.
13 December 2026, Los Angeles. Input main
**c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87**.

We prove the [two-equation proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7679534036).
We also lower the single-equation Taylor order from three
to two on the full mass interval. Order two is necessary
for this family.

## 1. The contacts retained

Use [one surplus §§1–5](wilson_one_surplus_dec13.md)
**af6ec5836db173aadb5cc58d42e7c0b24fa5f1c8**
with **all** equation and ordinary spin components. Keep
the complete defect $B$ of [the original formula (1)](../joint65_20261209/wilson/equation_surplus_defect_dec09.md)
**1562c0e1fdadac919f4fa5e91f5d79759179b694** first,
$k=l+1$ equations $D_W(m)\lambda$, $l$ ordinary fields
$\lambda$ and $h$ gauge spectators. Use the original
contact exponential before extraction, signed thermal
normalization, negative exponent and division by
$\operatorname{Pf}(C)$ with periodic gauge and spatial
spin and antiperiodic time spin. Take

$$
 a=(36\cdot3^n)^{-1},\quad N=36\cdot3^{2n},\quad
 g^2=1/\log N,\quad\beta=4/g^2,\quad |m|\le1/2592 .
$$

Use fixed smooth compact joint tests $\Phi$ and the
spatial polynomial rows of one surplus §1. The link
coefficients of each row are local on its own time
slice, with fixed lattice radius, degree and coefficient
bounds. Each row contracts to a gauge invariant at its
own anchor. The spectators are bounded local invariant
spatial polynomials with the same restrictions.

Use the original determinant signs of one surplus (3).
Number the cubic slots $0,1,2$ followed by the ordinary
tests. If $u<v$ survive, the sign before the paired
determinant is $(-1)^{3k+k(k-1)/2+u+v+1}$, and the
two fields remain in that order. For a linear term use
$(-1)^{k+k(k-1)/2}$ times the entire paired determinant
and the vacuum. The cubic classes count the surviving
original ordinary tests.

At the defect anchor $X=ax$, retain the following actual
integrated coefficients. In each case replace **only**
the indicated Taylor argument of the joint scalar test.

* In the five linear terms and class zero, one equation
  hits the defect. At its anchor $Y=X+az$, with $z$ zero
  or a signed nearest step, retain

$$
        \sum_{\substack{0\le j\le2\\{\rm Taylor\ orders}}}
          \frac{a^j}{j!}(z\cdot\partial_Y)^j\Phi\big|_{Y=X}.          \tag{1}
$$

* In class one on a temporal link, when both differentiated
  hopping slots are hit, one equation already has anchor
  $X$. In the other equation argument $Y=X+az$ with
  $z=\pm\hat 0$, retain

$$
                 (\Phi+a\,z\cdot\partial_Y\Phi)\big|_{Y=X}.         \tag{2}
$$

In particular the actual fields and coefficients at the
two neighboring slices are kept. The full physical
coefficient minus the sum of (1)–(2) is bounded in modulus
by

$$
                 C_\Phi g + C_{\Phi,\epsilon}g\beta^\epsilon a^{1/2}
                           \le C'_{\Phi,\epsilon}g                   \tag{3}
$$

for each fixed $\epsilon>0$, uniformly throughout the cap.
If the value and the axial derivatives through order two
in each single equation position vanish at its coincidence
with the defect, the whole reading tends to zero. In (2)
it already suffices that the value vanish identically
when the undisplaced equation is at $X$, since the
derivative is in the other argument.

## 2. Single-equation estimates in the signed integral

After contact deltas, the $l$ paired test–test anchors
and the $h$ spectator positions supply scalar spatial
polynomials of the kind in
[end intervals (3)–(4)](wilson_end_intervals_dec13.md)
**57c873074b58303eba2a8de5aa3353da35ee9611**.
Their times are arbitrary within a common window of
length $O(a^{-1})<N/2$ for large $n$. Keep the full
invariant color contractions for each fixed spin choice.

In a linear term the local cluster at $x$ after the
equation contact is a bounded-degree invariant link
polynomial vanishing on identity links. In fact the
contracting equation row transforms in the adjoint and
vanishes there. Also the five coefficients contain only
the bounded curvature expressions, shifts, real mass
and plaquette forces of [the original Ward formulas (6)–(10), (19)](../stage30_20261124/wilson/ward/current_and_ward.md)
**05529a8a27a14f7d99d927dc5f1daac5a51e85f5**.
This includes temporal links and both terms in the
transported endpoint force. In the normalized signed
integral end intervals (3) bounds the full word by
$C(g^2+g^4\beta^\epsilon)\le C'g^2$, choosing
$\epsilon<1$ in that estimate. In cubic class zero,
after removing the explicit $g^2$ the local cluster
contains two canonical rows and the hitting adjoint
polynomial row. End intervals §3 and (4) give $o(g)$
uniformly, in particular a bounded reading. This
step does not require a positive pointwise vacuum.

The physical prefactors in the linear and cubic cases
are respectively

$$
      \frac{a^{-1/2}}{g}
         a^{3(l+1)/2}a^{5l/2}a^{4h}
          =\frac{a^{4(l+h)+1}}{g},\qquad g a^{4(l+h)+1}.
$$

The Taylor remainder in (1) costs $C_\Phi a^3$.
With $l+h+1$ free anchors the total bound is

$$
 C_\Phi a^{4(l+h)+1}a^{-4(l+h+1)}a^3
                        (g^2/g+g)\le C'_\Phi g .
$$

Thus (1) suffices. Restoring the omitted third order
would give the proposal's single-equation estimate as
well, with the stronger bound $C_\Phi g a$ on that
remainder.

## 3. The two temporal hits

In class one on a temporal hop, if the central
$\gamma_0\lambda$ is hit, the surviving hopping slot
is the earlier upper creator or later lower annihilator
next to the gap. One surplus (5)–(6) then apply directly.
The common spin half there was used only to force this
placement. Spatial class one and class two use the
unrestricted proof there. All these terms together cost
$C_\Phi g$.

When the central row survives, fix the defect position,
the $l-1$ other paired test anchors, all spectator
positions and all times. There remains one ordinary
test row to sum in space against a profile $f$.
The two contacted endpoints and the central row form
a single fixed cluster on two adjacent time slices.
In temporal gauge on that gap, the uncollapsed
[trace rule (3)](../joint65_20261211/wilson_pointwise_contacts_dec12.md)
**331a0442da9136c7ff1f396ff487ad2bb89d8a99**
keeps the external holonomy and the invariant contraction
through the gap. Its bounded static colors have even
total doubled spin, since adjoint transport has trivial
center character. No neutral projection is inserted
within this cluster.

The joint slice containing the summed row costs
$C\|f\|_{\ell^2}$ in relative operator norm by
[sheet contacts (5)–(6)](../joint65_20261211/wilson_sheet_contacts_dec12.md)
**dd8f6241c361890f95cbfe325402554f88dc5fd8**.
Indeed on the full space the single transformed odd
row has its adjoint anticommutator bounded by the
summable spatial kernel there. If the fixed row is
also present, sorting back into block order gives a
product and possibly one scalar anticommutator. Its
summed modulus is at most
$C\sum_{y\ {\rm spatial\ sites}}|f(y)|e^{-c\,{\rm dist}(x,y)}
\le C'\|f\|_{\ell^2}$. The static tensors have bounded
dimension. Restriction of this joint map to the actual
intertwining spaces cannot increase its norm. Other
fixed slices have bounded relative norms. Taking
Schatten Hölder on the $2N$ transfer half factors
and using [static iteration (2)](../joint65_20261211/wilson_static_iteration_dec12.md)
**13695565944a7c3bd656ff0c3a56404f2e8fcb4a**
therefore costs $C_\epsilon\beta^\epsilon\|f\|_{\ell^2}$
in the normalized expectation. We have not moved the
surviving central row through its density.

The exact remainder in (2) is

$$
 a^2\int_0^1(1-\theta)
 (z\cdot\partial_Y)^2\Phi\big|_{Y=X+\theta az}\,d\theta .
$$

At the fixed other anchors this divided by $a^2$
gives a uniformly bounded scalar spatial profile for
the ordinary row, supported on at most $C_\Phi a^{-3}$
sites. The sum over its times thus costs $C_\Phi a^{-5/2}$
besides the static factor. Summing the defect and all
remaining free anchors absolutely gives

$$
 C_{\Phi,\epsilon} g\beta^\epsilon
 a^{4(l+h)+1} a^{-4}a^{-4(l+h-1)}a^{-5/2}a^2
        =C_{\Phi,\epsilon}g\beta^\epsilon a^{1/2}.
$$

This proves (3) without a half restriction, including
coincident rows and both temporal orientations.

## 4. Necessity of the single-equation order

Take $l=h=0$ and use a **spatial** plane $p$ in the
[clover equation test (1)](wilson_clover_equation_dec13.md)
**61a5244b3ed8b7378bc85d9a8ddd8f3a819aa791**.
For that test's spin projection $\mathcal B_p$ and
its clover variance $\kappa$, take
$\int_{\mathbb R^4}\Phi(X,X)d^4X=1$. Then uniformly

$$
 \frac{a}{g}\mathcal B_p(|Y-X|^2\Phi)
                    \longrightarrow -(4\kappa-3/4)\ne0 .
$$

The value and all first derivatives vanish on the
diagonal, and there is no two-equation term. Thus
order one cannot suffice. We make no necessity claim
for (2). No common renormalized mixing or induced
source variations have been fixed by these estimates.

[Exact checks](check_wilson_all_spin_contacts_dec13.py)
test placement, signs, both Taylor orders and the
physical anchor counts.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
