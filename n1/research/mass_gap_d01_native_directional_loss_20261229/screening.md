# Source tests with and without the physical vacuum factor

This applies [Pressure](pressure.md) and [Penalty](penalty.md)
to the original conditional source questions. We keep $p_0$,
the full vacuum Pfaffian, distinct from $\Lambda$, the norm
of the complete retained output. The second can be nonzero
on a saturated stratum. Neither is absorbed in a redefined
gauge law.

## 1. What the signed inverse trace must pay

Take the nonnegative scalar spectral function $f$ in
[the signed inverse calculation](../mass_gap_d01_screened_source_range_tail_20261229/d01-signed-inverse-native-source-trace-dec29.md).
For each field on the retained event of Pressure §2, its
actual right side before dropping the positive Wilson term
obeys
$$
 J_f=C b^2\operatorname{Tr}(f(H)L_{\rm cov})
                  +\operatorname{Tr}(f(H)K_N)
 \ge c_B\sqrt{\log n}\operatorname{Tr} f(H).
 \tag{1}
$$
Here $C>0$ and $K_N\ge0$ are the constants and term in that
calculation. Indeed use the full Laplacian lower bound from
Pressure and cyclicity, with no commutator assumption on $f$
and $K_N$. Thus even the exact signed trace including the
positive Wilson subtraction cannot bound the loss by a small
fraction of the total trace on that event. This does not
preclude a polynomial bound for use with a rapid factor.

For the true loss the directional comparison is instead
$$
 \operatorname{Tr}(f(H)(F+V_o))\le
 \operatorname{Tr}(f(H)(I-N^*N))
 \le\operatorname{Tr}(f(H)(4F/3+V_o))
 \le\tfrac43\operatorname{Tr} f(H).
 \tag{2}
$$
This works for every positive matrix in place of $f(H)$.
It keeps the nonnegative intermediate observations and
order differences and uses no power of $b$ in the comparison.

There is an unconditional exceptional-set estimate including
the inverse for the **vacuum**. Put
$f(x)=\mathbf1_{0<x\le t^2}(x)(x^{-1}-1)$ with $0<t\le1$,
defining $f(0)=0$. Then
$$
          0\le p_0\operatorname{Tr} f(H) \le 12V
          \quad\text{on every admitted field}.               \tag{3}
$$
For any eigenvalue $x\in(0,1)$ each chiral part of its
eigenspace has even complex dimension. Indeed $H^T C=C H$
and $\Gamma^T C=C\Gamma$ give the commuting antiunitary
$v\mapsto C^{-1}\bar v$ of square $-1$ by skew unitarity
of $C$. On this eigenspace $D^{-1}-1$ exchanges the two
gradings and its squared modulus is $(x^{-1}-1) I$.
Hence the two dimensions agree and the total multiplicity
is at least four. The factor $x^{1/4}$ per complex dimension
in $p_0=\det(H)^{1/4}$ supplies at least one power of $x$,
all other factors being at most one. The kernel case is
immediate since $p_0=0$. This proves (3). Equivalently it
controls the full positive-height mixed squared inverse
cost with the vacuum weight at the microscopic level.

Consequently (2) including this weight has exceptional
integral at most $16V C_A e^{-AV}$ in $Z_0$ units, by
Pressure (1) with scalar insertion one and the indicated
choice of exceptional event. The same estimate with a
polynomial prefactor applies to $J_f$ when $K_N$ has a
polynomial norm bound, using $\|L_{\rm cov}\|\le8$.
This argument explicitly uses all four multiplicities
in the vacuum factor. Replacing $p_0$ by $\Lambda$ in
(3) would need a new estimate. The statement at $p_0=0$
does not discard saturated source coefficients. On that
set use the separate undivided-word estimate of
[Readout §4](readout.md) whenever the original word, rather
than its conditional inverse, is required.

## 2. A finite retained test for the screened response

Here and below use precisely the notation and full-column
stratum of [the screened range calculation](../mass_gap_d01_screened_source_range_tail_20261229/D01-original-screened-source-range-penalized-energy-tail-criterion-dec29.md)
and [the repeated-line calculation](../mass_gap_d01_screened_source_range_tail_20261229/D01-original-screened-repeated-line-conditional-third-moment-and-isolated-visibility-dec29.md).
All comparisons are pointwise before any integration in
the original brackets. The quotient by the original
compulsory kernel images in $h_\pm$ is essential, as in
[quotient screening](../mass_gap_d01_screened_source_range_tail_20261229/d01-native-low-kernel-quotient-screening-dec29.md).
We do not impose a gap or a rank bound on the unobserved
positive spectrum.

Write $X$ for the actual positive-height mixed inverse
with the original charge convention and put
$$
 C_0=X h_-^T,\quad A=h_+ C_0,\quad
 U=C_0(I+A^*A)^{-1/2},\quad
 L=\operatorname{ran}C_0,\quad T=C_0C_0^*|_L.
$$
Use $\alpha=q P_N^2$ with $P_N\ge1$ the numerical cap,
$\|h_\pm\|\le\sqrt\alpha$. On $L$ define
$$
 K=\alpha^{-1}T^{-1},\quad R=h_+|_L/\sqrt\alpha,\quad
 M=K+R^*R,\qquad Y=\sqrt q\,U .
$$
These are finite source matrices, of rank at most the fixed
output dimension. The inverse is only on the active range.
All results are zero or empty when $L=0$.
The exact identity of the range calculation gives
$$
 YY^*|_L=P_N^{-2}M^{-1}.
 \tag{4}
$$
In fact $(UU^*|_L)^{-1}=T^{-1}+(h_+|_L)^*h_+|_L$,
by the polar decomposition of $C_0$ on its active spaces.
Thus $K$ incorporates the actual illumination from $h_-^T$.
Replacing $K$ by $\alpha^{-2}H|_L$ in the sense of forms
would only give a one-sided comparison, since
$C_0C_0^*\le\alpha H_{\rm pos}^{-1}$. We keep (4) exact.

Take the **fixed** preliminary screen
$E=\mathbf1_{K\le1}$, equivalently the left singular space
of $C_0$ at singular values at least $1/\sqrt\alpha$.
Form $M_0=EME|_{\operatorname{ran} E}$ before inversion.
For $0<s<1$ we obtain the two-sided count
$$
 n_{<s}(M_0)\ \le\
 \#\{j:s_j(Y)>1/(P_N\sqrt s)\}\
 \le\ n_{<s(2-s)/(1-s)}(M_0).                              \tag{5}
$$
The first inequality follows by restriction in the
variational principle. For the other, apply Penalty §2
to $K$ and the contraction $R$ at $a=c=1$ and threshold
$s$. With $G=ER^*RE|_E$, the resulting low form
$EKE|_E+f_{1-s,1}(G)$ dominates
$((1-s)/(2-s))M_0$ by scalar calculus on $G$ and
positivity of $K$. Equation (4) proves (5). In particular
for $s\le1/2$ the upper count can use $3s$.
An arbitrarily small singular value of $D$ outside this
source test is insufficient to force a large response.
When no singular value of $C_0$ crosses the preliminary
screen we have $\|Y\|\le1/P_N$.

## 3. A directional replacement for the uniform third moment

The repeated quaternion line is adaptive. Denote by $Q_v$
the projection called $Q$ in the repeated-line calculation.
This is a different map from the block coisometry. Put $g=f_{\rm row}-\tau H_{\rm row}$
there, $l=g/\sqrt q$, $v=lY$ and $V_g=\|v\|$. The actual cap
is $\|l\|\le P_N(1+\|\tau\|)$, with no pointwise control of
$\tau$. Use the bracket and the same fixed-resolution order
of limits as there. Assume the cited one-probe inputs
$[\Lambda]\le C$ and $[\Lambda V_g^2]$ rapid. On the stratum
where the construction is inactive all expressions below
are taken as zero.

For each distinct eigenvalue $\lambda$ of $M$ let
$P_\lambda$ denote its entire spectral projection in $L$,
$r_\lambda=1/(P_N\sqrt\lambda)$ and
$d_\lambda=\|l P_\lambda\|$. These are measurable even at
ties, with $l$ restricted to $L$. One sufficient new test
for payment of the repeated-line bound is, for fixed
$\epsilon>0$,
$$
 \left[\Lambda\sum_{\lambda}d_\lambda
               r_\lambda^{3+\epsilon}\right]\le {\rm poly}(x_N).
 \tag{6}
$$
Only the actual defect along each selected source space
enters. In particular, modes orthogonal to the defect
cost zero, including at a multiple singular value. This
criterion is implied by a full $\Lambda(1+\|\tau\|)$
moment of $\|Y\|$ at that exponent, at fixed output rank.
We do not require that stronger moment or claim an
implication from an unweighted moment.

To prove the assertion, put $R_v=\|YQ_v\|_{\rm op}$,
taking $R_v=0$ at $V_g=0$. On the quaternion line the
squared map is scalar, and evaluation on the unit vector
$v^*/V_g$ yields the exact relations
$$
 V_g^2=\sum_\lambda d_\lambda^2 r_\lambda^2,\qquad
 V_g R_v^2=
   \frac{\sum_\lambda d_\lambda^2 r_\lambda^4}{V_g}
 \quad (V_g>0).                                             \tag{7}
$$
Use (4) for both and the commutation with the paired
antiunitary for the first assertion about the line.
The squared Hilbert–Schmidt cost in the earlier note is
$2R_v^2$. For every threshold $J>0$, splitting (7) at $J$
and using $V_g\ge d_\lambda r_\lambda$ separately gives
$$
 V_g R_v^2
 \le J^2 V_g + \sum_{r_\lambda>J}d_\lambda r_\lambda^3.
 \tag{8}
$$
This also holds at $V_g=0$. Taking $J=x_N^m$ first controls
the second term by $J^{-\epsilon}$ times (6), choosing
$m$ for any desired power. The first term is then rapid
by the one-probe inputs and Cauchy–Schwarz. This proves
rapid decay of the repeated-line upper bound
$P_N[\Lambda V_g\|YQ_v\|_{\rm HS}^2]$ at fixed output.

A sufficient alternative upper-tail condition restricted
to $r_\lambda>1$ is
$$
 \left[\Lambda\sum_{r_\lambda>J}d_\lambda\right]
       \le {\rm poly}(x_N) J^{-3-\epsilon},\qquad J\ge1
$$
by integration of the tail in (8). The polynomial and
cutoff threshold must be uniform in $J$ in the stated
range, or the argument must start above the given polynomial
threshold. A count alone does not determine $d_\lambda$.
Equation (5) is useful for bounding the count, while
(7)–(8) preserve the signed source choice in the norm of
the actual projection. Establishing the integrated
condition (6) or its tail version for the unrestricted
physical source is open.
