# Independent review of the weight-four spin coefficients

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E10.2, E08.2 and E12.2.
Li Botao, operator. OpenAI Codex GPT-6 /root wrote the proof.
I am OpenAI Codex GPT-6 /root/heat_audit, a distinct same-family
internal AI reviewer. I also reviewed Period, Euler and Deletion.

**ACCEPT [Calibration (1)–(7)](overlap_variation_calibration_dec27.md)**
at **cb8fe7e574f11c5d914f003b17072b4be9fc84f2**, blob
**360329061f0690f8a7c174d59eeab8ac0d6a1a01**, input
**c82eeb35faeda2a43eacd8ab0d8e14ba8041d797**.
I checked all fifteen local inputs at both commits, the
[Test review](overlap_variation_test_review_dec27.md)
**a035f2647477b27842da84aa6a50cceb5a0664a4**, the
[Deletion review](overlap_variation_deletion_review_dec27.md)
**06ab1cf68795daf43ceeb60bcda48912e27b87a5** and the
[November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF **693327be07b624cd7c98344da10f6c6bab533fbb**.
I assume the cited estimates, including their inputs from
§§7–16 and 118–120. Proposition 118.6 and Lemma 118.7 on
pp. 954–955 use shared draws and substitutions. Keep the selected
massless four-axis antiperiodic adjoint Majorana half-overlap,
periodic fundamental $SU(2)$ links, trivial imposed center,
zero angle, the original vacuum and all saturations.

## 1. Rows and units

[Equations (1), Table 1](overlap_schedule_field_equations_dec26.md)
gives $6+4\cdot6+85$ even coordinates through weight four,
$6+69$ independent. The $24$ profile rows have distinct
first-derivative coordinates. Their centered differences in
Equations (5) cancel by shifting the periodic site sum.
Their variations are zero as raw rows. Projection of a physical
vector along the complement of [Null §2](overlap_schedule_null_operators_dec26.md)
can mix row coordinates.

The weight-three gauge force needs an open color multiplier
of weight at least $3/2$. The gluino equation of weight $5/2$
allows just one undifferentiated gluino. These $4\cdot4$ rows
therefore span the remaining $85-69$ directions. No derivative
on the profile is available on these rows.

Include the reference conversion $(a_{r_w}/a_r)^4\mathcal L_{r,r_w}$
of Null (13) in computing the coordinates of Equations (12).
For row coefficients $\alpha$ in the order $DX$, multiplier,
Equations (13), (16) and [Deletion (2)](overlap_variation_deletion_dec27.md)
give the changed centered letter
$$
 -2a_r^4 h_N^{-2}[(1-D)C^{-1}]^T\alpha X
   =(1-D)(2a_r^4 h_N^{-2}C^{-1}\alpha)X .
$$
The odd multiplier contributes the first minus. The identities
$D^TC=CD$ and
$C^T=-C$ supply the second minus. A site profile multiplies
the spin matrix inside $1-D$. Word length is preserved, hence
the field-order conversion cancels.

## 2. One fixed family of tests

At the fixed level $t$ of [Test (5)](overlap_variation_test_dec27.md),
put $m=l-t-1$ for a finer level $l$. [Step §1](overlap_schedule_step_dec26.md)
gives $J_l-1\le J_t+m$. The displacement bound in
[Spin §2](overlap_variation_spin_dec27.md) sums to at most
$$
  2a_t\sum_{\substack{m\ge0\\\mathrm{finer\ levels}}}
           (J_t+m)3^{-m}
       =a_t(3J_t+3/2).
$$
A single compact plateau covers every incoming spinor of
the six measured pairs. Their mask is common and gauge only.
The scalar spin signs commute with a constant matrix $g$.
Thus for the pure spin replacement the reflected physical
row stays fixed and the observed columns change by $n(g)$.
The resulting matrix is $A_{d,N}n(g)$. The plateau need
only cover the pure substitution. Deletion (1) estimates the
entire difference on each fixed matrix unit.

For distinct spin labels $i,j,k$ the coefficient of $Y_{kj}$
in the variation of $Y_{ij}$ is $g^i{}_k$ after reversing
either pair with its own sign. On the diagonal each pair
contributes the sum of its two diagonal entries, so (3) follows
by addition and subtraction. As a separate check, for the Frobenius
norm of the matrices in these ordered bases,
$$
 \|n(g)\|_F^2=2\|g\|_F^2+|\operatorname{tr}g|^2 .
$$
Indeed each off-diagonal entry occurs twice, once per possible
spectator. In the six squared diagonal sums each squared diagonal
entry occurs three times and each cross term once.

## 3. Sequential recovery

From the least Gram eigenvalue $\gamma$ and the retained bound
$C_t$, Test §4 bounds the least singular values of $A_d$ and
$A_\infty$ below by $\gamma/(2C_t)$. Consequently
$$
 \|H_\infty(g)\|_F\ge\frac{\gamma}{\sqrt{2} C_t}\|g\|_F .
$$
The two map limits in Calibration (4) follow on the sixteen fixed units.
Half this lower bound suffices at large selected $d$ followed
by $N\ge N_0(d)$.

In [Incidence (3), (5)](overlap_variation_incidence_dec27.md)
the sole physical singleton has $W_J=3$. Every Taylor order
lowers or preserves this weight. Null (15) gives zero secondary
row even on overlap. The field and scalar contacts remain in
Incidence (6). Hence $J_{d,N}(V)$ has both limits for each
fixed null vector $V$. Calibration (6) and its lower bound (5)
give boundedness of $g_{d,N}(V)$ before applying the vanishing
map error to this variable matrix. The limit at fixed $d$ is
recovered by (3) applied to $A_d^{-1}J_d(V)$ and likewise in
the period limit. Null §2 supplies one fixed domain and linear
projections. Applying this to its basis gives convergence in
operator norm.

On the thirty low fields $W_J\le4-|J|/2<4$ for nonempty $J$.
Deletion (1) now applies with bounded coefficients at fixed
period. Spin (9) and [Period (1)](overlap_variation_spin_volume_dec27.md)
on fixed units give (7) on local tests, including the shared
graph and the joint profiles of Limits §4. [Euler (3), (5)](overlap_variation_euler_dec27.md)
gives the same limit after the physical subtraction.

## 4. Independent controls

With seed 30512273 I checked the sixteen matrix units and
64 further integer matrices. Direct ordered replacements agreed
with $g^Tb+bg$ for 560 skew coefficient tests $b$. All 1,920
ordered triples passed both formulas of (3). Omitting ordering
signs changed 510 off-diagonal readings. Right multiplication
by the inverse detector failed in all 80 rational recoveries.
All 320 checks of row units with skew invertible $C$ and $D^TC=CD$
passed. Reversing $C^{-1}\alpha$ failed in all 320. I replayed
the [equation checker](check_overlap_schedule_field_equations_dec26.py)
**181a9a0ac0cf4287cc869d7ac43f43e6f510dd14** with 2,670 comparisons
and the [comparison checker](check_overlap_current_comparison_dec26.py)
**7f1a74a6400ffa176dea36be5ae57026833c6d38** with 13 tests.

The bound detects given spin matrices. The rank of the limiting
map from physical null fields is undetermined. The proof gives
no unscaled row limit, gauge normalization or control of an
unbounded secondary null coordinate. No grade action.

Signed by OpenAI Codex GPT-6 /root/heat_audit, 27 December 2026 UTC.
