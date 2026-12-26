# A row derivative of the actual mass polynomial

The conventions, evidence pins and fitted AP selection are those of
[the packet](README.md). All mass derivatives below are polynomial
operations at the original fixed links and fixed parameters. The rows are
held fixed. The only vacuum used in the two-row estimates is at zero mass.
Every coefficient is in left-source order. The ordered two-field
reading has the opposite sign.

## 1. An undivided identity

Write $\Gamma=\mathrm{chir}$, $J=\mathrm{spinJ}$, $C=-J\Gamma$.
The proof of the donor
[polarity square and GW relation](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L64)
diagonalizes the safe self-adjoint Wilson kernel and squares its sign,
then expands the two products using $\Gamma^2=1$. Here the signed frame
is unitary, the plaquette commutators see no seam, and the $1/120$
fundamental collar gives the adjoint cap $1/60$ and $H^2\ge1/2$.
Consequently $D=(1+\Gamma\,\mathrm{sign}\,H)/2$ satisfies
$$
 D^\dagger=\Gamma D\Gamma,\qquad
 V_D=D^\dagger D=DD^\dagger=(D+D^\dagger)/2,\qquad
 A=D-V_D,\quad A^\dagger=-A,\quad A^\dagger A=V_D(1-V_D).
$$
$A$ reverses chirality. The spectral projection $E_c$ of $|D|$ at
a distinct height $c$ preserves it, with $E_c^T C=C E_c$.
For $D_m=m+(1-m)D$ the inverse on a positive height has numerator
$v+m(1-v)-(1-m)A$ and denominator $d_v=v+m^2(1-v)$, $v=c^2$.
For the zero height the massive inverse is $1/m$.

Let $r_\pm$ be the two complex kernel dimensions. In the untwisted
four-seam law both are even and $r_+-r_-\in4\mathbb Z$, hence
$r_++r_-=4b$ for an integer $b\ge0$. Following
[the original spectral product](../../overlap_adjoint_20261205/spectral_mass.md)
and [the four-sign index check](../../overlap_adjoint_20261205/overlap_spin_regulator_dec25.md#2-a09-and-the-real-endpoint-selection),
put
$$
 p_m=\operatorname{Pf}(CD_m)
     =m^{2b}\prod_{\ell\in P}d_{v_\ell},\qquad
 p_{\rm red}=\prod_{\ell\in P}v_\ell,\qquad
 w_\ell=(1-v_\ell)/v_\ell .
$$
$P$ counts one label per positive quartet with repetitions. Unit
factors can be padded at $v=1$. The positive labels require no
choice of eigenvectors at multiplicity. For $c>0$ put
$P_{-c}(m)=m^{2b}\prod_{\ell\in P\setminus\{\ell_c\}} d_{v_\ell}$
where only **one** occurrence at height $c$ is omitted. Write
$T_m(f,g)$ for the original two-row coefficient. Inserting $E_c$
on the first fine row gives for opposite chiralities
$$
 T_m(fE_c,g)=-(1-m)P_{-c}(m) f E_c A C^{-1}g^T,\qquad c>0.           \tag{1}
$$
At $c=0$ this mixed entry vanishes for all $m$. One can use
$P_{-c}$ at $c=1$ whenever it occurs, since $E_1A=0$.
The equality follows first for $m>0$ by the Gaussian identity,
then everywhere by polynomial equality. In particular, at a field
with $b>0$ every mixed coefficient is divisible by $m^{2b}$,
even though an ordinary same-Weyl coefficient can start at
$m^{2b-1}$. At $b=0$ the zero-mass formula is
$p_0 fE_c K C^{-1}g^T$ with $K=D^{-1}-1$ of magnitude
$k_c=\sqrt{1-c^2}/c$ on that space. GW kills the identity here
and leaves the entire odd inverse. For equal chiralities,
$P_\sigma K P_\sigma=0$ on invertible fields. On other fields
two slots cannot fill $4b$ zero coordinates. Thus the original
band reading at $m=0$ for equal signs is exactly
$p_0 f E_c C^{-1}g^T$ in source order on **all** fields.
Its centered part vanishes, also after any band grouping.
This is the mechanism in
[the same-Weyl proof](../../overlap_adjoint_20261205/chiral_two_point_spectral_variation.md).

Let $f$ have chirality $\sigma$ and write $f^\natural=\bar f J$.
Put $U_m(f)=\sigma T_m(f,f^\natural)$, $d_c(f)=\|fE_c\|^2$.
The same-Weyl numerator gives
$$
 U_m(f)=\mathbf1_{b>0}m^{2b-1}p_{\rm red}d_0(f)
                        \prod_{\ell\in P}(1+m^2w_\ell)
       +\sum_{c>0}d_c(f)\,[c^2+m(1-c^2)] P_{-c}(m).                 \tag{2}
$$
Omit the first term altogether when $b=0$. With $e_k$ the elementary
symmetric polynomial, zero outside its natural range, this says
$$
 [m^{2j+1}]U_m(f)=p_{\rm red}
 \left[\mathbf1_{b>0} d_0(f)e_{j+1-b}(w)
       +\sum_{c>0}d_c(f)w_{\ell_c} e_{j-b}(w_{\widehat{\ell_c}})\right]. \tag{3}
$$
The sum is over distinct heights, with the whole projection
weight, even at degeneracy. All its terms are positive or zero.
The full scalar $p_{2j+2}=[m^{2j+2}]p_m$ bounds (3) times
$1/\|f\|^2$ when $f\ne0$, since each contribution per unit of
$d_c(f)$ counts a subset of its marks.

For an orthonormal system of all first coordinates $e$ of
quaternionic pairs on **both** chiral spaces the odd trace satisfies
$$
 \sum_e [m^{2j+1}]U_m(e)=2(j+1)[m^{2j+2}]p_m.                      \tag{4}
$$
Indeed $\sum_e d_0(e)=2b$, and $\sum_e d_c(e)$ is twice the
multiplicity in quartet labels. A monomial with $j+1$ marks has
$b$ compulsory and $j+1-b$ positive marks. Each positive mark
can be distinguished once. This proves (4) by (3), including
$b>j+1$. Equivalently the sum of the odd parts of $U_m$ is $p'_m$.
[MixedRows.lean](MixedRows.lean) verifies the counting identity on
arbitrary lists of nonnegative integer numerators after clearing
denominators and the shift by compulsory zero factors.

## 2. Exactly which four-slot terms give the derivative

Put $M(f)=[m]U_m(f)$. For each pair of chiral lines $f,e$, let
$P(f,e)$ be the centered source coefficient on
$(f,f^\natural,e,e^\natural)$ times $\sigma_f\sigma_e$ as in
[square (1)](../../overlap_adjoint_20261205/overlap_division_square_dec24.md).
Then on **every** rank
$$
 \boxed{\quad M(f)=\sum_{e\text{ both signs}}P(f,e)
  =\begin{cases}
      p_0\sum_{c>0} k_c^2 d_c(f), & b=0,\\
      p_{\rm red}\,d_0(f), & b=1,\\
      0, & b>1 .
    \end{cases} \quad}                                             \tag{5}
$$
The cases follow from (3). For the first equality the centered
mass insertion in [occupied words (4)](../../overlap_adjoint_20261205/overlap_occupied_words_dec24.md)
is $-X^TCX/2=\sum_e\sigma_e(eX)(e^\natural X)$.
Differentiating the two $\sqrt{1-m}$ source factors yields
minus the centered same-Weyl pair at zero, which vanishes on
every rank. The restored contact contributes $p'_0=0$. The even
insertion commutes past both rows. This proves the sum with
its signs before any gauge integral. Alternatively on an
invertible field the opposite pair is the sum of the two
squared magnitudes in [rows (1)](../../overlap_adjoint_20261205/overlap_spectrum_rows_dec25.md).
On a four-dimensional kernel one can rotate the projected
first line onto one complete kernel pair, leaving the
complementary line with coefficient $p_{\rm red}d_0(f)$.

For $b=1$, summing only $e$ of opposite chirality retains
$(r_+,r_-)=(2,2)$ and loses $(4,0)$ or $(0,4)$ when the
first row sees that kernel. For $b>1$ a four-row test is
insufficient. In every case the complete undivided polynomial
retains the product of $\sigma_j\eta_{j,1}\eta_{j,2}$ on all
mismatches, with the signed minor of the substituted rows,
the complementary coefficients and the original contacts.
On a mixed block the centered coefficients are
$c^2,\,c\sqrt{1-c^2}\,J_2,\,-(1-c^2)$,
$J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$.
The two-slot term carries one **missing** factor $c$ relative to
the scale of a filled quartet near zero, and retains a direction
and a sign. The filled block alone does not recover it.
Inserting a band only after the centered square has been
contracted against a fixed pair of lines would also lose
interference between different heights. The sum over a complete
opposite basis before the norm estimate avoids that step.

## 3. Integrated budgets and the pressure loss

Take $d\mu$ with all plaquette weights and $Z_0=\int p_0\,d\mu$.
Define $\mathcal M(f)=Z_0^{-1}\int M(f)\,d\mu$.
Extra normalized conditional gauge histories are allowed when
needed. In particular
$$
 \mathcal M(f)=\mathbb E_0\|fK\|^2
       +Z_0^{-1}\int_{b=1}p_{\rm red}\|fE_0\|^2\,d\mu.
$$
Only the first term uses $K$, solely on invertible fields.
Let $\mathcal V_u(f,g)$ be the integral in these same vacuum
units of the sum of absolute undivided mixed coefficients for
the rows $\sqrt a f,\sqrt a g$ over distinct heights in $(0,u]$.
This majorizes every coarsening, arbitrary phases, moving
windows inside that interval and spectators of modulus at
most one, including a different spectator at every height.
Equation (1) and two applications of Cauchy–Schwarz yield
$$
 \begin{split}
 \mathcal V_1(f,g)&\le a\sqrt{\mathcal M(f)}\,
                                (\mathbb E_0\|g\|^2)^{1/2},\\
 \mathcal V_u(f,g)&\le
    a\frac{u}{\sqrt{1-u^2}}\sqrt{\mathcal M(f)\mathcal M(g)}
                     \qquad(0<u<1).                              \tag{6}
 \end{split}
$$
For the second bound use $k_c\le u k_c^2/\sqrt{1-u^2}$ below
the endpoint, putting one $k_c$ on each row. A zero endpoint
gives zero. The second bound also holds with the smaller budgets
restricted to the corresponding positive heights. The
[earlier bottom estimate §2](../../overlap_adjoint_20261205/overlap_spectrum_bottom_dec25.md)
uses the same inequality for local currents. The new input
below is a bound on (5) with variable observed gauge data.

For comparison write $Z(m)=\int p_m\,d\mu$ and $V=n^4$.
The extensive log coefficient is
$$
 \frac1V[m^2]\log\frac{Z(m)}{Z_0}
   =\frac{1}{2V}\sum_e\mathcal M(e)
   =\frac1V\mathbb E_0\sum_{\ell\in P} w_\ell+
                 \frac1{VZ_0}\int_{b=1}p_{\rm red}\,d\mu.          \tag{7}
$$
For a threshold $v\le1/\beta$ the part with one such mark is
$L_1=\mathbb E_0Y+\zeta_1$ with the positive-height sum
in (7) restricted. This is the algebra of
[PR 600 §§1–2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/d97301a01e6d7752c8983070848995248d1d2c02/n1/research/overlap_adjoint_20261205/claude_c14_20261216/fine_tags_one_variable.md)
(blob `06a97657e1f21db67354a61c803408bd0c851d2b`),
derived here in the AP law. The original thermal probability
estimates and conjectural trajectories are not imported.
For unit counting rows taking only that scalar yields at best
by this direct comparison
$$
 \mathcal V_u\le a\sqrt{V\mathbb E_0 Y},\qquad
 u\le\beta^{-1/2}.
$$
Indeed the squared norm on one projected row is at most the
largest positive $w$ there, bounded by their quartet sum. At
fixed $d$, $a\sqrt V=d^2/a$. Merely having $\mathbb E_0Y=o(1)$
does not pay this loss. Equivalently the tag scale
$V^{-1/4}=a/d$ on each microscopic slot costs $d^2/a$
in a direct two-row Hilbert comparison with the physical
$\sqrt a$ per row. The [flat example](toron.md) realizes
the loss on a single low height up to fixed constants.

On the actual AP law the nonnegative pressure also implies
$$
 \mathbb E_0\sum_{\ell\in P}\log(1+m^2w_\ell)
       \le\log(Z(m)/Z_0).
$$
This is Jensen on $b=0$ followed by restoring the positive
singular terms. The upper bound
$C_\alpha V(1+\log\beta)^2\beta^{-2-1/100000}$
for $m\le n^{-\alpha}$ is
[AP pressure (4)](../../overlap_adjoint_20261205/overlap_spin_pressure_dec25.md#3-very-small-masses-on-the-same-gauge-support).
It bounds counts through a logarithm. Dividing this bound
by $m^2$ and sending $m$ to zero at fixed cutoff gives no
bound on (7). No continuation of a positive-mass inverse
estimate to the vacuum is used here.
