# Strict positivity of a separated pair at fixed magnetic period, uniformly in depth

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Li Botao, operator. OpenAI Codex GPT-6.
Input main **6014833c8c867d2ed4291d3f3c4c06a9a8e8d0c1**, with
[Band](gap_twisted_band_dec27.md) at **9a5019e6b57899ed71c4dcb7ea9c1c262b399654**.
Use the original trajectory of [Common §1](../overlap_adjoint_20261205/overlap_antiperiodic_common_dec25.md).
The question is [Sector (1)](gap_sector_dec27.md), beyond D08, D09 and F05.
This calculation is conditional on the cited integration estimates, including
their November hypotheses. It uses a second torus only as an auxiliary test.

## 1. Two periods and one set of fields

In ensemble A the physical side is a selected power of three, spin is
antiperiodic in all directions and links are periodic. Use the original
bare coupling at this period and depth $N$, including the collar, $m=0$.
Retain its full numbers including the compensated scalar $u_0$, the
matrices $M_s$ of [Inverse (1)](../overlap_adjoint_20261205/overlap_division_inverse_dec24.md)
and $C_{t,s}=M_{t-1}^{-1}\cdots M_s^{-1}$. The spacing is
$a_s=a_0 L^{-s}$, $a_0=1/n_0$. Use the choices of
[First boxes §1](../overlap_adjoint_20261205/overlap_division_small_dec24.md)
including $n_0\le 3C_L b(x)$ and the all-axis prescription of
[Hierarchy §4](../overlap_adjoint_20261205/overlap_antiperiodic_hierarchy_dec25.md).
All extra fixed reserves on the support exponent precede $L$ and the
letter weight $h$ includes Band §5. Take $x$ sufficiently large after
these choices.

Use P of [Vacuum energy §1](../overlap_adjoint_20261205/overlap_vacuum_energy_zero_dec26.md)
with just the flux in plane 12, at the very same spacings, bare mass and
bare coupling as A. Choose its side $d$ to be the least power of three
such that with $S_x=\exp((\log\log x)^2)$,
$$
              n=n_0d\ \ge x^{1/4}S_x^{-3/8}.
 \tag{1}
$$
For sufficiently large $x$ this gives $n<3x^{1/4}S_x^{-3/8}$ and
$d\to\infty$ as $x\to\infty$. **Fix this one period** once $x$ is fixed.
Use A with physical side at least $d$, which omits only a finite initial
segment of its period selection. Write $n_s=nL^s$ on P and $V_s=n_s^4$.
Use the scalar $u_0^P$ obtained by using the A scalar per site on the
P volume, including the common bare constant. The same rule applies to
$u_s^P$ at higher levels. Numerical per-site differences stay in the
integrand. Write $\mathcal Z_P$ for the original P partition function.

For the two bilinears take $v_+$ the coordinate of
$\mathsf M_+=X^T C P_+ X/2$ at the bare end of
[Witness (1)](../overlap_adjoint_20261205/overlap_running_witness_dec25.md).
Here $X$ is the centered letter of Words and $C$ the charge matrix.
In the signed basis of [Action (2)](../overlap_adjoint_20261205/overlap_charged_action_dec25.md)
this is minus the plus coordinate. Use the **finite** matrix
$\mathsf G_N$ of Witness (15) with the A coefficients, and insert its
vector $\mathsf G_N v_+$ at the reference. The exact identity is
$$
 C_{N,0}\mathsf G_N v_+
      =\frac{L^{3N}}{\prod_{\substack{0\le j<N\\\mathrm{levels}}}\lambda_j}
           v_+ .
 \tag{2}
$$
The eigenvalues $L^{-3}\lambda_j$ on the scalar line are positive.
Thus the bare insertion per site is precisely $a_N^4 h^{-2}$ times
the right hand coefficient of (2) on the bare bilinear, with its
prescribed sign. By Witness (15) these reference vectors tend to
$\mathsf G_\infty v_+$ on the selected sequence. This proves the
connection to Algebra (13) without identifying a pure reference
coordinate with a pure microscopic chirality.

Take smooth nonnegative real functions $f,g$ on the unit torus,
each positive on an open set, supported in disjoint balls inside the
same short chart. Use $f(\cdot/d),g(\cdot/d)$ in physical coordinates.
Write $\mathcal Z_P(f,g)$ for the undivided integral of the two
insertions (2) with these profiles. No coincidence prescription enters
by [Measures §2](../overlap_adjoint_20261205/overlap_charged_measures_dec25.md).
At every microscopic configuration the coefficient is nonnegative. Indeed
the real seams preserve the quaternionic pairing. On the pure four
plus kernel its value without the squared source weight is the reduced
Pfaffian times
$$
       (\tau H_f)(\tau H_g)-\tau(H_fH_g),
       \qquad H_f=E^* f E,\qquad \tau B=\tfrac12\operatorname{Tr}_{\mathbb C}B ,
 \tag{3}
$$
where $E$ is a paired isometry onto that kernel and $f$ acts by the
stated site values, and likewise for $g$. This is
[Separation (1)](../overlap_adjoint_20261205/chiral_bilinear_separation_law.md).
It is zero on the other ranks, by the ordered exterior expansion.
Both signs of the individual insertions in (2) cancel in the pair.
In (3) the eigenvalues of $(\tau H_f)1-H_f$ are those of $H_f$
interchanged on the two quaternionic lines. This proves the sign.
By [Readings (1)–(2)](../overlap_adjoint_20261205/overlap_occupied_readings_dec24.md)
the empty auxiliary word gives the original value at each history.
Consequently both the vacuum and this **pair** have nonnegative
marginals in the held terminal links after tag integration.

**Claim.** For sufficiently large fixed $x$, uniformly in $N\ge1$
and the retained A periods, there are finite positive constants with
$$
 c_x\le e^{-u_0^P}\mathcal Z_P\le C_x,\qquad
 c_{x,f,g}\le e^{-u_0^P}\mathcal Z_P(f,g)\le C_{x,f,g}.
 \tag{4}
$$
The choice of how large to take $x$ can depend on one fixed pair of
profiles. The proof needs no lower bound as $x$ tends to infinity.

## 2. Local comparison with the larger box

Use [Fixed comparison (2)–(4)](../overlap_adjoint_20261205/overlap_order_common_dec26.md)
and Vacuum energy, Lemma 1. Here the smaller lattice has
$n_s/b_s\ge B b_s$, $b_s=\lceil(\log x_s)^2\rceil$,
$x_s=x+s\ell$, $\ell=11\log L/(3\pi^2)$.
We spell out the comparison needed when all fits, even those of
the marked columns, are taken from the **larger** A lattice.

Keep the support lists with the decisions, exclusion lists,
priorities, kernel paths and guards of Fixed comparison §2.
Lift lists of connected cover below $\kappa n_s/b_s$ for its small
$\kappa$. On them a change from the large to the small torus does
not identify different sites. A spin sign or the constant color
rotations at a seam are removed on the lift, including on the
inserted columns and real tests. Use the smaller ordinary A box as
an intermediate geometry for the comparison of kernels. At fixed
trial inputs, the change of period before fitting costs
$C x_s^C\exp(-c n_s/b_s)$ by Fixed comparison (3), including the
stationary rows, gauge and occupied scalar per root. With the period
fixed, passing to P has the same bound by Vacuum energy, Lemma 1.
In the latter comparison the seam is a change of color frame on every
short lift. Relative to the flat cover its long translates in an
absolutely convergent kernel cost the same bound, since the changes
are isometric. In particular the plaquette and not the value of an
individual link in a global frame is the weak test. No wave reading
on the P momentum mesh is taken.

For the downward induction subtract the same constants, use the
same wave and shift the classical action by the same amount. Leave
the small differences of the zero and kinetic readings in the
output on P. In the principal term without a short zero the bound
is $C L^4$ including the preimages. The terms with another occurrence
and those incident on an exceptional input have the estimates in
Vacuum energy, Lemma 1 and
[Components §§1–5](../overlap_adjoint_20261205/overlap_occupied_components_dec24.md).
More explicitly, use the lifted A input with its short zeros to
evaluate the first difference of steps. For the second difference
expand in occurrences of the input difference on the same support
lists. A principal replacement uses the estimate without taking any
moment cancellation. Further occurrences use the small hit bounds.
The replacements of the unmarked parameters are zero. This gives
(4) of Fixed comparison with a polynomial $C x_s^C$ also if a short
reading of the input **difference** is nonzero. Equivalently keep
such a reading as a regular row with its good indicator rather than
fitting it. Its hit is exponentially small in $n_s/b_s$. In a
one-step expansion with one or more such occurrences the absolute
bounds before the principal cancellation apply, including to a
degree-zero entry. At the next level the entire difference is again
estimated before any cancellation. No extensive constant is iterated
as a per-root error.

Put $T_s=n_s/b_s$ in this paragraph. Since $T_{s+1}\ge(L/2)T_s$,
the accumulated cost from all finer levels is at most
$$
  \sum_{\substack{s\le j\le N\\\mathrm{levels}}}
       \left(\prod_{\substack{s\le i\le j\\\mathrm{levels}}}
                           C x_i^C\right)e^{-c T_j}
                  \le C' e^{-c'T_s}.
 \tag{5}
$$
Indeed $\log(C x_i^C)\le c T_i/8$ after the delay and
$\sum_{\substack{s\le i\le j\\\mathrm{levels}}}T_i\le2T_j$
by the level ratio. Thus in P the unmarked regular and exceptional costs
are at most $Cw(x_s)$, where
$w(x_s)=x_{s+1}^{-1/2}x_s^{-1/2}S_{x_s}$, with a per-site
difference of scalars satisfying (5). Its entire sum at and above
level zero is at most $C n^4e^{-c'n/b_0}$ after decreasing the rate.
All these estimates are uniform in the larger period.

For a single marked direction use the input
$a_N^4 C_{N,0}$ on the raw stencil, with reference vector of
bounded norm. There is no scalar by charge two modulo four in
both geometries. On the large box the array at a root is
$a_s^4 D_s^o C_{s,0}$ in the notation of
[Tests (4)–(5)](../overlap_adjoint_20261205/overlap_division_tests_dec24.md).
Its bound is $C a_0^4 L^{-99s/100}$ by Inverse (2).
Profiles on the small torus are read on the lift of the descendants
of each root. They can also be extended periodically to A since its
side is a multiple of $d$. In the difference recursion the single
input term uses the previous difference or a long list, and a
replacement of an unmarked factor costs (5) at that step.
The first line of [Connected (2)](../overlap_adjoint_20261205/overlap_division_connected_dec24.md)
bounds linear propagation at one parent after counting children.
For a difference in an unmarked entry use the same expansion with
the entry distinguished, as in (3) there. This costs a fixed
polynomial in $x_s$ multiplying the difference and the input
column bound. The support tails have a spare exponent in Connected
§2. Applying (5) to the resulting recurrence, in units
$a_0^4 L^{-99s/100}$, proves the same column bound on P and
difference at most $C a_0^4 L^{-99s/100}e^{-c'T_s}$ on common lists.
The factor for passing from one level unit to the next is bounded.
The argument starts with the identical raw coefficient, and never
divides by a P partition function.

## 3. The two-label remainder and the weak charts

Consider the connected terms with both labels in the regular
exponent, in the packing, or in an extracted scalar. No pair
coordinate is inserted at the top. A newly generated joint term
at level $s$ uses two degree-one inputs at $s+1$, since each label
squares to zero. By Connected (2)–(3), its cost per root is at most
$C x_s^C a_0^8 L^{-198(s+1)/100}$ before using separation.
The connected support contains the parents of both original
arguments. For profiles with the fixed separation on the unit torus
it has cover at least $c_{f,g} n_s/b_s$, after allowing two cell
diameters. Use the additional output exponent on the support, before
erasing it for a scalar. Thus the cost has the additional factor
$e^{-c_{f,g}T_s}$. An already joint term is passed linearly, with
at most $C x_s^C$ per step, allowing degrees zero and two. This
last estimate follows from Local §2 of
[the marked step](../overlap_adjoint_20261205/overlap_division_local_dec24.md)
before the short scalar gain. Extract a short scalar as there and
keep its support when charging the separation. Alternatively the
short support cannot contain both labels for the present profiles.
A scalar extracted at level $s$ is summed over $V_s$ before being
taken outside the integral. By (5) this proves the bound
$$
     C a_0^8 n^4 e^{-c_{f,g}' n/b_0}
 \tag{6}
$$
on the sum of all terminal joint increments in absolute excitation
norm and all joint scalar contributions. The scalar has degree
two in the external labels, so multiplication by another marked
input cannot amplify it in the desired coefficient.

Use Band §1 at the terminal spacing on P, including the perturbation
of at most $n^{-4}$ per link. The thresholds are
$t=\tau(x)=x^{-1/2}S_x$ and the constant repair threshold of
[Repair §1](../overlap_adjoint_20261205/overlap_occupied_repair_dec24.md).
The two inequalities for this choice of side are
$$
 \frac{n^{-2}}{t}\le S_x^{-1/4},\qquad
        n^4 w(x)\le81 S_x^{-1/2}.
 \tag{7}
$$
The first still tends to zero after multiplication by any fixed
power of $b_0$. Thus all terminal plaquettes are strictly good,
repair is inactive and the packing equals one. On these links
the unmarked regular exponent $R_0$ has total excitation cost
at most $C n^4 w(x)$, with the possible scalar difference of
§2 absorbed. Use the fixed-dimension gauge weight and stationary
scalar as in First boxes (1), outside $R_0$. Their product after
compensation lies between $e^{-C(1+x)n^4}$ and $e^{C(1+x)n^4}$.
This follows from the absolute gauge and stationary bounds there,
also on the present patch. In particular no inverse of this
gauge weight is used in a marked estimate.

For the vacuum alone, take instead the terminal chord ball of
radius $x^{-1}$ at the flat links on P. Each color has a momentum
component of modulus at least $\pi/n$. First boxes (2)–(4) applies
by the same mode count as Vacuum energy, Lemma 3, with the
following checks replacing the upper side restriction in that proof:
$$
      n^2/x\le9 x^{-1/2}S_x^{-3/4},\qquad
      n^4/x\le81 S_x^{-3/2},\qquad n^4 w(x)\le81 S_x^{-1/2}.
$$
For the projection the change costs at most $C_L/x$.
For the stationary displacement its sum costs at most
$C_L n^4(x^{-1}+e^{-c_L n})$, allowing the winding labels of
Band (1). The flat projection in this argument is the one with
the color seams. The estimate of the matrix element relative
to its filled overlap tends to zero in error. The sign of the
vacuum marginal on the complement, the positive Haar volume and
First boxes (1) prove both vacuum bounds in (4). None of these
bounds compares a vacuum amplitude at a charged field to its
zero vacuum overlap.

## 4. A constant reading on the four missing columns

On the patch of Band take a single terminal marked coefficient for
the profile $f$ and the reference vector $\mathsf G_N v_+$. Discard
an error of excitation norm at most $\varepsilon_x a_0^4$ per root,
where $\varepsilon_x\to0$ uniformly in depth and the large period.
Then this coefficient at root $o$ consists of
$$
         a_0^4 f(o/n)\,U_0^o v_+
          \quad\text{on its short, regular two-slot terms}.
 \tag{8}
$$
Here $U_0^o$ is the normalized A column on the common lift.
Indeed use §2, then Witness (15) for the difference of the vector
from $v_+$. In Tests (4) each argument lies in the cell below $o$.
After subtracting the root value the supremum is $C/n$ and the
Lipschitz constant in physical units is at most $C/d$, both tending
to zero by (1). Tests (5) gives the claim on profiles. Finally
[Powers §1](../overlap_adjoint_20261205/overlap_charged_powers_dec25.md)
gives at level zero a bound
$C_{L,h}\sup_{y\ge x}\epsilon(y)/(1-2C_A/L)$
on the omitted terms, by iterating its recursion from $q_N=0$.
A zero-slot term is excluded by charge. These estimates also hold
for $g$.

The remaining short lists fit within radius $C_L b_0$ at the
root. Choose radial site frames there. Changes of frame of a
constant color contraction will cancel, so one may choose them
at each root separately. The chord of a link in these frames is
at most $C_L(1+b_0)^2n^{-2}$ by plaquette exchanges. Connecting
their logarithms linearly to zero stays strictly inside the good
domain by (7), even using the sum of the four link bounds for a
plaquette. Equivalently extend the small logarithms to zero just
outside a slightly larger ball. By the first derivative norm of
Components §1 the change of the summed coefficients in (8)
on replacing the links by identity is at most
$C_{L,h}(1+b_0)^2 n^{-2}/t$ in normalized units.
The good indicators all equal one. On this step one changes
the coefficients in the **formal slots**, leaving their actual
terminal evaluation unchanged.

By Band (10), summing any one of the discarded errors against
the other single column, with either order, costs at most
$C_L\varepsilon_x a_0^8$ relative to $A(U)$ after summing the two
roots. The same bound with a vanishing coefficient holds for
inserting $e^{R_0}-1$ by (7), since the sum of the absolute
exponential series without its constant is at most
$\exp(C n^4 w(x))-1$. The joint terms (6) are smaller still.
In particular this controls terms with more slots than are needed
for the minimum kernel. The factor $A(U)$ is the positive determinant
of Band (9). The common compensated gauge and stationary factor
is kept outside all these comparisons.

It remains to evaluate two copies of the flat coefficients in (8).
Exactly four particle slots are necessary by Band (10).
The following details justify replacing each sampled output slot
by a constant test at its own root. The row of a projected slot
on the missing columns uses $E_n^*(1-H)$. By Band (1), (7) and §5,
for each of the four columns this projected vector differs in
$\ell^2$ from the sampled continuum section by at most $C_L/n$.
Here one can use the $O(1/n)$ Riemann sum error for the smooth Gram
matrix in Band §4. Its sup norm is at most $C_L n^{-2}$
by the absolute bound on $H$. Thus, for a fixed displacement of a
slot, the sum over all roots of the error in absolute value is at
most $C_L n^2/n$ by Cauchy–Schwarz. Allow all the at most
$C_L(1+b_0)^4$ displacements on short lists. The other three slots
cost at most $C_L n^{-6}$ and the remaining root sum costs $n^4$.
The total error is therefore at most $C_L(1+b_0)^4/n$ in units
$a_0^8 A(U)$. Local changes of frame are isometric in this estimate.
For a smooth continuum section, transport from the slot to the
root differs from the root value by at most
$C_L(1+b_0)n^{-3}$ in sampled units. The perturbation of the
edge transports adds at most $C_L(1+b_0)n^{-6}$. Here one uses
a root path of length at most $C_L(1+b_0)$ in the radial gauge.
These replacements cost a further vanishing error. Slot signs
are those of the common lift. This argument only needs an
$\ell^2$ error and a bounded rescaled sup norm.

All slots of one insertion now see the same constant plus test.
For the formal particle and hole coordinates this is precisely
$P_3$ in [Insertions §2](../overlap_adjoint_20261205/overlap_division_insertions_dec24.md),
since the flat occupied projection at zero is $P_-$. The sum of
the short two-slot readings is $P_3U_0^o v_+=v_+$ by Inverse (2).
Undo the $h^2$ built into this reading once per insertion.
In the orientation of Words the two creation columns in a plus
pair are rotated by $J_{\rm spin}$ with determinant one.
In a paired basis of the four columns, filling the two missing
pairs in either order has sign plus. More explicitly for a paired
frame $E$, let $J$ be the two copies of the skew pair matrix in Words.
With $J_{\rm spin}\overline E=EJ$ the projected creation bivector and
the pullback form are, up to the common sign of $v_+$,
$$
 E^* f J_{\rm spin}\overline E=H_fJ,\qquad
 E^T f J_{\rm spin}E=JH_f,\qquad H_fJ=J(JH_f)J^T .
$$
Since $\det J=1$ the two Pfaffians agree. For a real nonnegative
profile the Pfaffian is the product of the two quaternionic eigenvalues. The
polarization on two profiles is exactly (3). This also follows
by expanding the two ordered pairs as in Separation (1).

Let $v$ be the normalized paired frame of smooth zero sections
from Band and put
$$
     H_f=\int_{[0,1]^4} v(y)^* f(y)v(y)\,d^4y
$$
in this continuum calculation, and likewise for $g$.
Each compression is positive definite by weak unique continuation
of the Dirac equation, as in Separation §3. The two site sums
are Riemann sums with the factor $n^{-4}$ coming from the two
slots at each root. Combining the preceding estimates, the
terminal pair matrix element, after removing the common gauge
and stationary scalar and dividing by $A(U)$ **once**, is
$$
 a_0^8 h^{-4}
   \left((\tau H_f)(\tau H_g)-\tau(H_f H_g)+e_{x,N,U}\right),
       \qquad \sup_{N,U,\mathrm{A\ periods}} |e_{x,N,U}|\longrightarrow0 .
 \tag{9}
$$
Here the supremum in $U$ is on the specified patch.
If the smaller eigenvalues of the two compressions are
$\lambda_f,\lambda_g>0$, the leading expression in parentheses
is at least $2\lambda_f\lambda_g$.
Take $x$ large enough for the error to have modulus at most
$\lambda_f\lambda_g$.

## 5. Returning to the unrestricted integral

By the chart on $SU(2)$ and independent probability Haar coordinates,
the patch of radius $n^{-4}$ has measure at least
$(c n^{-12})^{4n^4}$. The sign outside this patch was proved
before any auxiliary integration in §1. Consequently
$$
 e^{-u_0^P}\mathcal Z_P(f,g)\ge
   e^{-C(1+x)n^4}(c n^{-12})^{4n^4}
          (c/n)^{6n^4-4}a_0^8 h^{-4}\lambda_f\lambda_g>0 .
 \tag{10}
$$
Only the fixed reference choices and the two functions occur here.
The upper estimate follows by First boxes (1) with the two marked
increments. In the regular exponential take the absolute series, in
the gas the unrestricted sum over disjoint choices bounded by the
exponential of the hit sum. The two labels can occur in two single
increments of total cost $C a_0^4 n^4$ each or in one joint increment
bounded in (6). Previous marked scalars have the same bound.
This proves (4).

The result is a positive separated coefficient in P at the bare
couplings and source normalizations of A. Transferring the chiral
relation of the large-volume vacuum to this functional is a
separate step.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
