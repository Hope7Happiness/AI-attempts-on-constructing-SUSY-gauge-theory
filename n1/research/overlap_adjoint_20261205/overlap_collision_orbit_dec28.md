# The charged translation sum through overlapping even insertions

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E07.2, E08.2, E10.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 28 December 2026 UTC.
Input **e7db1f6d2b0de9b82d78787e7297ec7be25505a0**.

Keep the fitted massless SU(2) adjoint Majorana half-overlap, four
antiperiodic spin axes, periodic gauge links, fixed smooth collar and
orientation, zero angle, trivial imposed center, positive exponent,
all saturations and one original signed vacuum division. Use the
almost-every-coupling and zero-energy selections of the increasing
schedule. Take the cutoff limit at fixed selected period before the
period limit. Assume the hypotheses of the cited adjoint results,
including [November](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
blob **693327be07b624cd7c98344da10f6c6bab533fbb**, §§7–16 and
118–120, in particular Proposition 118.6 and Lemma 118.7, pp. 954–955.

* [Components (2)–(3)](overlap_collision_components_dec28.md)
  **c697c894154226ce3ce0fb7cf79ad6b6e4ef0ced**.
* [Parity (1)–(4)](overlap_collision_parity_dec28.md)
  **be7104b94ba2f0e395163d7a4281e9b13b0cdd86**.
* [Averages §1](overlap_collision_averages_dec28.md)
  **aa41eaf2c711b2c2e00d93df95cd6ac2a6d46d05**.
* [Orbit §§1–4](overlap_cubic_orbit_dec28.md)
  **b17b16feab336ea2023bc5fdf9f78f0fa0f3100e**.
* [Passage §§1–2](overlap_cubic_passage_dec28.md)
  **af52ab3b401a56e53af33e5457dde214489bd8ca**.
* [Odd §2](overlap_equation_odd_dec27.md)
  **eb2617f87a52fc28c5c80def4ffeed5c94dbc218**.
* [Force (5)](overlap_equation_probes_dec27.md)
  **2a14b6a39709291d7d5ad7706f4b17b7ab90ba9b**.
* [Columns §§1–3](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Block (2)–(5)](overlap_reconstruction_tied_dec27.md)
  **044669d66363ac6297c56219124327b2c4d32600**.
* [Cuts (1)–(4)](overlap_breaking_multiple_cuts_dec28.md)
  **b2eac653458dbc85b3ea132cec2440ecf4d03118**.
* [Step (3)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.

## 1. One letter and a list of even actions

We need the gain $M^{-3/2}$ for one prescribed
microscopic coordinate with a much smaller
loss than $M^\epsilon$. In Orbit (1) the other
actions and inspections have a fixed physical
margin to the translation region. Here we allow
their locations in that region and the record
of the search to depend on the translated
position. There is only **one** translated
coordinate and the other actions are even.

Use Components on the purely physical list of
bilinears, $u=0$, with one prescribed centered
coordinate at $v+w$ in fine units. The translation
$v$ is summed with divisor $V_N=(d/a)^4$.
Hold the offset $w$ fixed, within any of the
fixed polynomial bounds in $y$ of Passage.
An arbitrary subset of the translations is allowed
with this same divisor. Include any bounded
multipliers of the admissible extra windows at
the fixed positions of that argument. These
multipliers are charged by their envelopes in
the absolute estimate, with their positions
retained for eligibility. Windows in the moving
cluster are enclosed using its translation
center and one common polynomial radius,
independent of their internal geometry.
Use fixed remaining data, in particular the
other window positions.

In the estimates after Components write $s$
for the largest final level of a record,
taking $s=r_0$ for the empty list. Thus
$m_*=m_s$. For fixed choices of the levels
of inspection and termination, the sum of
absolute integrals of the released monomials,
including the indicated demands of failure,
their coefficient bounds and the count of
records, averaged over $v$, is at most
$$
   \boxed{\displaystyle
      C M^{-3/2}\exp(C y^{1/100})\,
       e^{-\mathcal S}\,m_s^{1/10}
                     \prod_{i\in B}m_{s_i}^{-1}.}                 \tag{1}
$$
Take the centered convention $e^{-C_B}$, as in
Components. The bound permits the degree reserve
of Cuts (4) and the additional fixed factors
$\exp(C_\delta y^\delta)$ for every $\delta>0$
of the physical coordinates in Averages §1.
It also permits a kernel envelope outside
the translation average when it is uniform over
translations. No signed estimate at a specified
placement with this particular loss is asserted.

In (1) use the short projected displacements.
All long-displacement and signed comparison
errors have the separate arbitrary-power estimates
of Components and Parity. A final leaf at $N$
can use the fixed-site Parity (2) directly with
an arbitrarily small loss since $m_s=M$.
For this case one may drop the residual
$e^{-\mathcal S}$ only on separate negligible
errors. We prove (1) for $s<N$ next.

## 2. A cell and the two positive readings

Fix the largest level $s$, then a level-$s$
cell of $v$. All earlier coarse window
decisions for the translated cluster depend
only on this cell. For this use the ancestor
of its center $v$ at each tested level,
thickened uniformly as in §1. For a fixed
record with this final level there are no
finer decisions. The grouped smooth test
and the inspection sites therefore stay fixed
on the cell. The number of records per cell
has bound (3) of Components. One may restrict
to records with the given levels after this
classification.

Fix the action monomials and apply the short
reductions of Parity §3. No projected
action contracts with the prescribed coordinate,
by eligibility at every successful cut.
Use the coefficient bounds of Components (2)
outside the absolute integrals. Moving
multipliers and any subset restrictions can
now be charged by their pointwise bounds.
The remaining ordered lists and the failure
functions are fixed on this cell apart from
the one coordinate. No assumption of
independence between failure and translation
is made in the integration.

Apply Block (2) with Cauchy–Schwarz over
histories and translations together. As in
Orbit §2 use the positive readings with the
prescribed colors enlarged. Majorize the
cell indicator in each positive reading by
a nonnegative smooth periodic weight $\varphi$
equal to one there, bounded by one, supported
in a fixed enlargement in units $a_s$ and
with derivatives bounded by $C_j a_s^{-j}$.
Here the bound is applied to the **centered
lists after the short reordering**. No
assertion about the validity of a reordering
on the enlarged set is necessary. The
monomials at the assigned levels are now
just prescribed coordinates with their
own fixed covers and positions.

One complementary reading contains the
pair of the prescribed letter, the other
none. Integrate first to arrival at $s$
before any of the actions at $s$. There
are no demanded failures on a finer
level. On the side without that pair,
the sum costs just $C m_s^{-4}$ with
the unmarked input, by the cell volume.
On the side with the pair, the *signed*
averaged increment on arrival at $s$
has total anchor cost, with the required
cover reserve,
$$
           C_\delta \exp(C_\delta y^\delta)
                     m_s^{-4} H_s^{-3},
                       \qquad H_s=M/m_s .                          \tag{2}
$$
We give the estimate since loss of either
the cell volume or the charge power in (2)
could prevent the subsequent summation.

## 3. Linear propagation to the common level

Use precisely the single pair in one positive
reading, with one square-zero variable of
charge two modulo four. There can be no
scalar and no product of two nonempty
increments in its coefficient. The map
through these levels is linear on it.
In particular no product of averaged
inputs needs to be propagated. The
unmarked integration is the original one.

At the first push $N\to b=N-1$ the total
over anchors at a prescribed placement
costs at most a scale polynomial by Cuts
(2) for a fixed pair, with its initial
cover and slot bounds. One may also use
the fixed-list push of Orbit §3. Split
the fine translations into $H_b^4$
residues $v_0$ modulo $H_b$. Within a
residue the input at $b$ shifts by $z$
sites there when $v=v_0+H_b z$, by the
covariance on the unmarked background
of Odd §2. The pair cancels the spin
transitions. For a fixed original anchor
$x$ at $b$ the shift gives $x'=x+z$ and
the weight becomes
$$
             \varphi(a_b x'+a v_0-a_b x).
$$
The relative position of the prescribed
letter, including $w$, is fixed in this
translation. The shift of the weight
is a translation of its test argument.
It creates no additional cover connecting
$x$ to the cell.

Apply the proof of Orbit (6) to this one
numerical source on the **entire** translated
lattice at $b$. Attach the test just displayed
at the translated anchor. The constant
profile is the only reading at weight three.
Force (5) with $w_{\rm wt}=3$ bounds the
per-anchor norm at $s$ by
$C_\delta\exp(C_\delta y^\delta)M_{s,b}$
times the original cost at $x$. Indeed
only the weight-three column and its zero
reading remainder occur, with the geometric
regeneration factor of Force §3. The position
norm is imposed before evaluation. On the
interval down to $s$ the derivative weights
$\rho_i=b_i^2 a_i$ obey
$\rho_i/a_s\le b_i^2$, a fixed polynomial
bound absorbed at the endpoint. In particular
we can evaluate on the indicated bump with
the same allowance. The argument does not
restrict a subset of children before applying
this column estimate.

For this fixed $x,v_0$, only a polynomial
anchor count remains after evaluation.
The actual translated test argument is
kept through the transfer. For a nonzero
evaluation it must be in the support of
the bump or its derivatives, a translate
of a region of diameter $C a_s$. The output
anchor is within the recorded hull distance
of that argument. For cover size $n$ this
allows at most $C(1+n)^4(1+b_s)^C$
placements, using also the bounded ancestor
error. The reserve for this sum is available
on the last step as in Orbit §3 and Columns §2.
Equivalently bound the tail of the output
anchor sum by the spare exponential in its
distance to the translated cell. This
argument concerns the **whole propagated
array**, with its actual test coordinates.
It does not assume that individual terms
in a column decomposition already have
this localization. If $s=b$ use the original
anchored placement directly.

Sum the initial costs over $x$, over the
residues, and divide by $V_N$. Apart from
the indicated slow factors the resulting
multiplier is
$$
       V_N^{-1} H_b^4 M_{s,b}
          \le C_d H_b^3\, m_s^{-4} H_s^{-3}.                       \tag{3}
$$
Here $H_b=L_N$ is at most a fixed power
of $y$ by Step. This proves (2). The
profile trick has averaged a signed array
inside a positive reading. Taking its norm
at each translation before this calculation
would lose the use of Force (5).

## 4. Transmission through the other actions

The rest of the positive reading is linear
in the increment of (2), with that one
pair variable. In the small-radius proof of
Parity §2 normalize its size by the bound
(2), using a further factor $y^{-C}$ for
the required small budget. This costs only
a polynomial after extraction. Even if a
new action occurs at $s$, its joint first
push has exactly the old-input bound of
Cuts (2). An omitted interval step can
cost one polynomial ratio. At $s=r_0$
no additional charge interval is required.

Apply Parity (2) below the cut using
the prefix which starts with this pair
in one reading. The same argument applies:
the coefficient introduced at $s$ has the
pair's charge, no earlier scalar was
extracted, and the norm proof below this
cut is on arbitrary small increments with
that charge. After each successive set of
even actions the combined count of centered
slots including the original letter is odd,
with any adjoint exits paid as in Parity §3.
Thus jointly after the square root one gains
$(m_{r_0}/m_s)^{3/2}$ at cost
$C_\epsilon(1+y)^C m_s^\epsilon$.
This uses no physical margin after arrival
at $s$. The inspection price is still
$e^{-2\mathcal S}$.

The two cell volumes after Cauchy–Schwarz
give $m_s^{-4}$. The charge factors give
$H_s^{-3/2}(m_{r_0}/m_s)^{3/2}$.
Sum over at most $C_d m_s^4$ cells,
then use (2)–(3) of Components for the
actions and record count in each cell.
Choose all the small losses there and in
Parity to total less than $1/10$, and take
$\delta<1/100$ in (2). The factor
$m_{r_0}^{3/2}$ fits $\exp(C y^{1/100})$.
This proves (1), including its use at
the empty physical list.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
