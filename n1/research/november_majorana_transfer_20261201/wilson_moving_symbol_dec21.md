# A finite Wilson curvature primitive with a power error

[Issue #270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270),
november-majorana-source-pressure-20261201, Wilson–Majorana C14, C18 at
B08.5, D01 and E07. Li Botao, operator. OpenAI Codex GPT-6 /root,
21 December 2026 UTC. Input main **3f27618e2d8f1de1a9e457dcd4ff264ff351fea7**.

Use [spatial symbol §§1–5](wilson_spatial_symbol_dec19.md),
[contacts §§1–3](wilson_spatial_contacts_dec19.md) and
[features §§2–3](wilson_spatial_features_dec19.md) at this input.
Keep $D_0=D_W(0)$, $K=\operatorname{Re}D_0$, $H_0=\mathrm{chir}\,D_0$,
the adjoint shifts and the original periodic gauge fields with flat spin
seams. In the Maxwell calculations remove the flat phases locally.
The coefficient is still $\alpha_*=2G_0+4I_W$. The scale choices below
concern the proof of a form bound.

## 1. Error in the free calculation

For small $\epsilon>0$ take
$$
 \lambda=1+\frac{\epsilon}{16(1+\alpha_*)},\qquad
 \rho=\epsilon^{-2},\qquad M=1024\rho,\qquad
 n=\lceil\epsilon^{-11}\rceil,\qquad L=\lceil\epsilon^{-24}\rceil .
$$
Use $\mathcal L=\rho H_0^2-\lambda K$, the positive $A$ of contacts (6),
$p(y)=(1-y/M)^n$, $f(y)=y p(y)^2$, and $B=f(\mathcal L)-f(A)$.
The bound $\|D_0\|\le8$ follows by writing each direction as identity
minus the two complementary spin projections times opposite shifts.
Thus $M$ dominates both norms by contacts (6) and $\|T_\mu-1\|\le2$.
Use the free symbols $l=\rho F-\lambda W$, $W=\hat q^2/2$ and $F$ there.
Then $c|\hat q|^2\le l/M\le1$ by $F\ge2W$.

For the two Maxwell means $a_A,b_B$ of spatial symbol (4)–(6),
$$
 \boxed{\quad |a_A+b_B+\lambda\alpha_*|
                  \le C(\rho^{-1}+\rho/n).\quad}                    \tag{1}
$$
Indeed both first variations on a constant have norm at most
$C\rho|\hat q|$ times the angle norm by the fixed stencils in (4).
The covariance has norm at most $1/\hat q^2$. The residual in that
formula for each operator is bounded by
$$
 C\rho\int_{[-\pi,\pi]^4}\frac{e^{-c n|\hat q|^2}}{\hat q^2}
                                  \frac{d^4 q}{(2\pi)^4}\le C'\rho/n
$$
by $|\hat q|\ge 2|q|/\pi$ and radial integration. In (5) the
difference of $\rho W/(\rho F-\lambda W)$ from $W/F$ is
$\lambda W^2/[F(\rho F-\lambda W)]\le C/\rho$. This gives (1).

## 2. Divergence on each individual face

Use the independent face row $C_t$ of spatial symbol (7), its sum $H$,
and (8) with the smallest spatial box $I_y$ of sides $L$ through
$2L$ at the time of the lower corner $y$. Keep both parities.
Here $C^0$ has fixed support and coefficient norm at most $C\rho$
since it comes from $V_0=\mathcal L-A$. In particular $\|H\|\le C\rho$
as a linear function of the face vector. By (7) and Parseval the
array $C_t$ has square-sum norm at most $C\rho$ and radius $C n$.
Its absolute sum is at most $C\rho n^2$ by Cauchy–Schwarz.
For the zero-sum row $C_{y,t}$ in (8) we claim a simultaneous
choice in spatial symbol (9) with
$$
 \boxed{\begin{gathered}
   \delta=\epsilon^3,\qquad
   J_{y,t,\mu}=0\quad\text{if } |t|_\infty>C\epsilon^{-60},\\
   \sum_{\substack{t,\mu\\\mathrm{displacements,\ axes}}}
                  \|J_{y,t,\mu}\|_{\rm HS}\le C\epsilon^{-117}.
 \end{gathered}}                                                     \tag{2}
$$
The Hilbert–Schmidt norm counts the face components too, as there.

In Fourier variables let $d$ be the divergence row, so $dd^\dagger=\hat q^2$.
The squared norm of the longitudinal part is bounded by
$$
 \int\frac{\|\widehat C_y\|_{\rm HS}^2}{\hat q^2}\frac{d^4q}{(2\pi)^4}
 \le C\rho^2(n^{-1}+L^{-1}).
$$
The first term uses (1)'s Gaussian integral. For the other term
retain the Fourier average on just one spatial interval and bound
the other averages by one. The other three directions have bounded
integral of the reciprocal of their own squared lattice momentum.
The squared average on the retained interval integrates to at most
$1/L$ by orthogonality.

First transport each row entry to the origin by any coordinate path
in its box, with signs giving divergence $C_y$. The sum of norms
of this initial array is at most $C(L+n)\rho(1+n^2)\le C'\epsilon^{-48}$.
Apply the following multiplier $\lceil\epsilon^{-60}\rceil$ times:
$$
                1-\frac{\hat q^2 1-d^\dagger d}{16}.
$$
It has range two or less in each application, preserves the divergence
and the longitudinal part, and multiplies the transverse part by
$1-\hat q^2/16$. After $k$ applications the transverse squared norm
is bounded by
$$
 C\epsilon^{-96}\int e^{-k\hat q^2/8}\frac{d^4q}{(2\pi)^4}
                         \le C'\epsilon^{-96} k^{-2}.
$$
The full squared bound is $C(\epsilon^7+\epsilon^{20}+\epsilon^{24})$.
This is at most
$\epsilon^6$ for small $\epsilon$. The absolute sum in (2) follows
by Cauchy–Schwarz on the support. All multipliers have real spatial
coefficients. No periodic inverse is used to define $J$.

## 3. Ordered products with one curvature insertion

Write $R_S=1-S/M$ for $S=\mathcal L,A$. Use the exact identity
$$
 B=V_0 R_{\mathcal L}^{2n}
   -\frac A M\sum_{\substack{i+j=2n-1\\\mathrm{nonnegative\ powers}}}
                      R_A^i V_0 R_{\mathcal L}^{j} .                 \tag{3}
$$
Average with its adjoint only after inserting the symmetrized
elementary face differences of spatial symbol §3 for $V_0$.
At the free field the face row of (3) on a constant has multiplier
$1-(l/M)\sum_{\substack{0\le i\le 2n-1\\\mathrm{powers}}}(1-l/M)^i=(1-l/M)^{2n}$.
In the adjoint the first term alone survives on the constant
and gives the same multiplier. Thus (7) of that proof holds
for these grouped products, before any curl restriction.

Here and below take $\epsilon^{-64}$ as an upper bound on the radius
of every local construction at a site, for small $\epsilon$.
A constant number of enlargements of the ranges $C\epsilon^{-60}$
fit strictly inside it. Work on local lifts much smaller than the
period. Let $e_y$ be the maximum face chord in a box of radius
$\lceil\epsilon^{-62}\rceil$ about $y$, so an output using several
input boxes still fits in the stated larger radius.
We specify the bounds for the exact decomposition (11) of spatial
symbol, including its remainder. The matrices $R_y$ there are
onsite contacts, distinct from the two operators $R_S$ in (3).

Take one face start and axis pair in (3), and keep the whole matrix
on the two endpoint variables together. At links of maximum chord
$\epsilon^{21}$ from identity on its support, extend by identity
outside. Either $R_S$ has norm at most $1+C\epsilon^{21}$, by
the free norm and bounded stencil incidence. Every differentiated
$R_S$ through order three has norm at most $C$ in link directions
of maximum norm one, in exponential coordinates. This follows by
differentiating the fixed first and ordered second differences,
including both factors of $H_0^2$. Similarly the single tagged
face summand of $V_0$ costs $C\rho$ for each such derivative.
Thus the norm and derivatives through order three of the grouped
face matrix cost at most
$$
              C\rho(1+n)^4(1+C\epsilon^{21})^{2n+1}
                                                   \le C'\epsilon^{-46}.    \tag{4}
$$
Extension leaves every required entry unchanged by finite propagation.
In particular (4) never sums the absolute coefficients of the
individual words of a high power.

Transport both endpoints to $y$ by the coordinate paths of spatial
symbol §3. Use the actual normalized midpoint subtraction there
with matrix $H$. For the term indexed by $y$ insert the projection
onto the box $I_y$ with density $|I_y|^{-1}$ on its diagonal,
transporting the face to each anchor by the prescribed midpoint path.
This describes exactly the average of that target in the onsite
subtraction. At a fixed face the endpoint count for (3) is at most
$C n^8$, counting ordered pairs. The midpoint average costs at most
one times a maximum over paths. Endpoint paths of length at most
$C\epsilon^{-64}$ and the midpoint paths have derivatives at most
$C\epsilon^{-192}$ through order three by the product rule and the
unit norms. Near identity the midpoint denominator is at least one.
The sum of the endpoint entry bounds through order three is therefore
at most $C\epsilon^{-326}$ by (4). The differentiated products in
the $J$ correction of spatial symbol (11), per input face, cost at
most $C\epsilon^{-309}$ by (2) and the same product rule. These
estimates apply to derivatives tested on arbitrary unit directions
in the maximum link norm.

## 4. Rough links and the quadratic part

In a coordinate tree at $y$ the largest link chord is bounded by
$C\epsilon^{-128}e_y$, by interchanging at most a constant times
the square of the radius in steps. For $e_y\le\epsilon^{200}$
the preceding estimates apply in this frame. In bounding the
linear part retain the **actual** $F_y=\operatorname{Im}U_f$.
Replacing its linear Taylor value by $F_y$ costs at most a constant
times the squared maximum tree angle, with the same row bounds.
The two transported endpoints now have the form $v(y)$ plus a
difference of norm at most $C\epsilon^{-32}d_y(v)$ by path
Cauchy–Schwarz, with $d_y(v)$ the local square-sum norm of first
differences in spatial symbol §4.

Keep the entire onsite contribution, combine the one-difference
terms with (8)–(9) of spatial symbol, then telescope across one
edge exactly as in (11) there. In that telescoping keep the onsite
transport mismatch times the face in $R_y$. For the remaining
two-difference terms only one power of the maximum tree angle
is needed. For the remaining one-difference terms use two powers.
The costs per input face in (10) there are thus at most
$$
 C\epsilon^{-800}\left(e_y d_y(v)^2+e_y^2 |v(y)| d_y(v)\right).      \tag{5}
$$
Indeed $326+2\cdot128+2\cdot32<800$, also covering the $J$
correction. The onsite matrix has zero constant and linear parts
by (8). Neither the onsite term of order two nor the original
noncommuting order was discarded.

Define $R_y$ by these formulas when $e_y\le\epsilon^{200}$ and
set it to zero otherwise. Use the same test on the input face
summands of $G_\mu$ in (11). The latter costs at most
$C\epsilon^{-309-256}$ in derivatives through order three near
identity at an output site, since there are at most
$C\epsilon^{-256}$ possible inputs. The same bounds at order
zero hold everywhere by changing frame at the input and using
unitarity. At a site combine $R_y$ over axis pairs and subtract
$\epsilon^{-2}\sum_{\mu\ \mathrm{axes}}G_\mu^\dagger G_\mu$ there.
Call this Hermitian matrix $M_x$ as in spatial contacts. Then
$$
 \begin{aligned}
  \|M_x\|&\le C\epsilon^{-1300},\qquad
  \|M_x\|\le C\epsilon^{-1800}
           \sum_{\substack{f\\\mathrm{faces\ of\ the\ local\ box}}}E_f,\\
  \|D^jM_x\|&\le C\epsilon^{-1300}\quad(1\le j\le3)
        \quad\text{on link angles of maximum norm at most }\epsilon^{202}.
 \end{aligned}                                                       \tag{6}
$$
For the second estimate use Taylor in the tree for maximum
chord at most $\epsilon^{200}$ in the enlarged support, and
$2E_f=|1-U_f|^2$ on a witness otherwise. The derivatives in (6)
are in the same directions as in (4). The cutoff is constant
near identity. All onsite functions transform at their site.

To use (5) on arbitrary fields, first set $v$ to zero within
$10\lceil\epsilon^{-65}\rceil$ of every face of chord exceeding
$\epsilon^{2000}$. For every term with a nonzero endpoint the
full associated boxes are now good. All other paired terms are
zero, including the differences used in the telescoping whenever
a box fails. Thus (3) is used only on good supports in the form
$\langle v,Bv\rangle$. In (5) the summed $d_y(v)^2$ has multiplicity
at most $C\epsilon^{-256}$. Young's inequality gives total cost
$$
  C\epsilon^2\langle v,Kv\rangle+
    C\epsilon^{-1900}\sum_{\substack{y\\\mathrm{face\ starts}}}
                                             e_y^4|v(y)|^2 .        \tag{7}
$$
Restore general columns **after** deducing a bound for
$\mathcal L$ using $\mathcal L\ge f(\mathcal L)$.
The difference of its form and the restricted form is supported
within two extra steps of the deleted sites and bounded by
$C\rho$ times the squared column norm there, by its range two.
The same argument works for the kinetic and mass terms.
Nonnegative onsite errors only increase on restoration.
The extra coordinate projections can be assigned to cells
containing the witness faces. Their rank sum per cell is at most
$$
 C\epsilon^{-4260}\sum_{\substack{f\subset B_{\rm cell}\\
                \mathrm{faces},\ 2E_f>\epsilon^{4000}}} E_f
$$
by the fourth power of the radius. This restriction is only a
form argument. It imposes no condition on the gauge integration.
A uniform bound on $R_{\mathcal L}^{2n}$ on rough links would
not follow from the free symbol.

## 5. Mean of the contact

For tiles $R$ of $r$ through $2r$ sites in each direction with
$r\ge\epsilon^{-6000}$, the means of (6) obey
$$
 \boxed{\qquad |R|^{-1}\sum_{\substack{x\in R\\\mathrm{sites}}}
                \overline M_x\ \ge\ (b_B-C\epsilon^3)1 .\qquad}    \tag{8}
$$
Here one may omit terms whose supports escape their assigned
cell, on a tile inside that cell. In computing Taylor coefficients
use a constant unit column with periodic Maxwell angles.
As in spatial symbol (12), curl covariance is a contraction.
Summing squared coefficients of $G_{\mu,1}$ by **input** and
using (2) gives at most $C\epsilon^6$ per site on the tile,
since the enlarged tile has at most twice its size.
The mean of the one-gradient term is then bounded by
$C\epsilon^3$ by the finite one-link variance, and the subtracted
square costs $C\epsilon^4$. The midpoint means vanish by global
color rotations. The remainder (5) has zero quadratic coefficient
on a constant column.

For the boundary accounting, assign each original row of (3)
to its output site before the regrouping. The quadratic coefficients
of the expanded identities for a given input face have sum of
absolute means at most $C\epsilon^{-1600}$, also for its regrouped
one-gradient terms. Indeed the endpoint derivative sums in §3
and (6) cost at most $C\epsilon^{-1300}$, and the expected
squared maximum of angles on the box is at most
$C\epsilon^{-256}$ by summing variances. The same bound applies
to an omitted contact at its own site. A change in the tile sum
requires an input in a boundary strip of width $C\epsilon^{-65}$.
The average loss is at most $C\epsilon^{-1665}/r=o(\epsilon^3)$.
This proves (8) with the original $b_B$ of (1), uniformly in
the relative positions of the boxes.

[Exact checks](check_wilson_moving_symbol_dec21.py) test the
ordered telescoping, divergence, transverse iteration and rough
coordinate restriction.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
