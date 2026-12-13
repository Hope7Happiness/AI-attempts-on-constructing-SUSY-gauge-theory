# Wilson transports against the entire unselected gauge field

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), november-majorana-source-pressure-20261201, Wilson–Majorana.
C14, C18, D01 and D02. Li Botao, human operator.
OpenAI Codex GPT-6, /root, derivation. 12 December 2026.
Input main **d65fb0c241e1230ee64617846ee531ca4fd7ebfd**.
[All-period comparison (3)–(9)](wilson_subpole_every_period_dec12.md)
**1a46a3cc578d25f6d10469351ebf4d58108e17f5**.
[Weighted lift and pairing theorem](wilson_seam_sectors_dec12.md)
**68bc7fd98ca9eee81cfa4c6dea3024c4a17c0744**.
[Haar deformation (2)–(3)](wilson_weighted_lines_dec12.md)
**022b584bda8c01afe9a41f028151e2496a562d4b**.

## 1. An exterior estimate with the actual denominator

Use the original integral and the regime of the
pairing theorem on every integer period.
Thus $\beta=4\log N/K$, $-b/\beta\le m\le m_1$ for fixed
$0<b<b_{\rm pole}$ and $K,m_1>0$. Fix any spin $\eta$.
Let $W_1,\ldots,W_a$ be products as in the Haar deformation.
Select $L_j\ge1$ bonds in each, used exactly once,
in either orientation, disjoint across all words.
Bends, adjacent bonds and common faces are allowed.
Every intervening factor is an arbitrary $SU(2)$
function of the unselected links $U_{\rm out}$ alone.
The $2k$ ordered rows $H_i$ may be measurable functions
of $U_{\rm out}$ alone, with finite product budget
$R_H=\sup_{U_{\rm out}}\prod_i\rho(H_i)$ from the
pairing theorem. Use empty product one.

Let $\nu_H$ be the joint measure on $(U_{\rm out},W)$
induced by $I_m^\eta(H)d\mu_\beta/Z_\eta$, its exterior
marginal $\nu_{H,\rm out}$, and $dW$ product Haar of mass
one. Use the total variation **norm** of a complex measure.
For $L_j\ge C\beta$ and all sufficiently large $N$,

$$
 \boxed{\displaystyle
 \left\|\nu_H-\nu_{H,\rm out}\,dW\right\|_{\rm var}
 \le 2 C_1^k R_H
 \left[\prod_{j=1}^a(1+C e^{-c L_j/\beta})-1\right].}                \tag{1}
$$

In fact the difference has a continuous density in $W$
with values in exterior measures and the same bound
for the **supremum** of their variation norm. Equivalently
for each prescribed $W$ there is this bound against all
unit exterior tests. It is not a uniform estimate after
division by an arbitrary exterior marginal. The full
vacuum density in $W$ alone is positive when the bound
is below one, even at negative mass.

## 2. The cost of deforming only the selected bonds

Put $L=\sum_j L_j$. At fixed real links choose the
common lift of the pairing proof. Write $D$ for its
matrix at these links. Under the triangular change
of the selected bonds at $z=i\tau$ in (2) of the
Haar deformation write the new **lifted** matrix
$D+\Delta$, keeping the old real lift fixed. All
derivatives below are at fixed generators of norm
at most one, with inverse matrices on backward hops.
If $P_E$ projects on every component at the endpoints
of the selected bonds, then

$$
 \operatorname{rank}P_E\le24 L,\qquad
 \Delta=P_E\Delta P_E,\qquad
 \|\Delta\|\le C|\tau|,\qquad
 \|\Delta-i\tau\dot D\|\le C\tau^2 .                                \tag{2}
$$

Here $\dot D$ is the derivative in the **real**
parameter at zero. Each directional shift has norm
bounded by the largest block norm, the adjoint
generator has norm at most two, and there are only
eight shifts. These estimates apply for $|\tau|\le1$.
The real lift commutes with the charge form and
the shifted charge product remains skew by analyticity.

Set $B_1=W_{\rm Lap}+\beta^{-1}1$ with $W_{\rm Lap}$
the real Wilson half-Laplacian before the shift.
The weighted bounds in §2 of the pairing proof give

$$
 \begin{aligned}
 \|B_1^{1/2}D^{-1}B_1^{1/2}\| &\le C,\qquad
 \|D^{-1}B_1^{1/2}\|\le C\sqrt\beta,\\
 \|B_1^{-1/2}P_E\|_{\rm HS}^2
 &=\sum_{\substack{i\ \mathrm{site\ coordinates}\\
                      \mathrm{in}\ E}}
          \|B_1^{-1/2}e_i\|^2\le C L,\qquad
 \|D^{-1}P_E\|_{\rm HS}^2\le C\beta L .
 \end{aligned}                                                       \tag{3}
$$

The Hilbert–Schmidt estimate uses the cost one of
each unit site row. For $|\tau|\le\kappa/\beta$
with $\kappa>0$ small, $X=D^{-1}\Delta$ has norm
at most $1/2$ and squared Hilbert–Schmidt norm
at most $C\beta L\tau^2$. The real derivative
$\operatorname{Tr}(D^{-1}\dot D)$ is real since the
oriented lifted Pfaffian stays real and nonzero in
a real neighborhood. Consequently

$$
 \begin{aligned}
 |\operatorname{Re}\operatorname{Tr}X|
  &\le\operatorname{rank}(P_E)\|D^{-1}\|\,C\tau^2
      \le C\beta L\tau^2 ,\\
 \sum_{\substack{j\ge2\\\mathrm{logarithm\ series}}}
       \frac{|\operatorname{Tr}X^j|}{j}
  &\le\|X\|_{\rm HS}^2
     \sum_{\substack{j\ge2\\\mathrm{geometric\ series}}}
              \|X\|^{j-2}\le C\beta L\tau^2.
 \end{aligned}
$$

Thus the shifted Pfaffian has modulus at most
$P_{\rm lift}^\eta e^{C\beta L\tau^2}$ by the determinant
identity. The power of $\beta$ in (3) matters.
An operator norm bound alone for both inverses would
have spent $\beta^2 L\tau^2$.

## 3. Arbitrary rows, restoration and spin factors

The weighted inverse of $D+\Delta$ remains bounded
since $\|B_1^{-1/2}\Delta B_1^{-1/2}\|\le C\kappa$
and the first norm in (3) is bounded. Indeed factor
$D+\Delta$ on the two outside factors $B_1^{1/2}$ and
apply the inverse series in the middle, decreasing
$\kappa$ if needed. The real $B_1$ commutes with $C$.
Therefore the Gram bound on the shifted covariance
$(D+\Delta)^{-1}C^{-1}$ gives $C_1^{k+l}R_H$ with $l$
additional site pairs. Expand all original mass
restoration factors as in §3 of the pairing proof.
Since $0\le h_x\le a_0/\beta$ on $M$ marked sites,
the shifted **original** undivided minor satisfies

$$
 |I_m^\eta(H;U(i\tau))|
 \le C_1^k R_H\, P_{\rm lift}^\eta
          \exp(C\beta L\tau^2+6C_1 a_0 M/\beta).                    \tag{4}
$$

The exterior rows stay fixed. The contour argument
applies to the original finite integral only. The
selection and its probabilities enter (4) at the old
real links after the contour change. No analytic
continuation of a mark is needed. Apply (3) of the
pairing theorem to average (4) including every
exceptional selection.

Take an arbitrary nonempty set of nonzero representation
labels $l_j\ge1$, with $l_j=0$ elsewhere. Use $L$ in
(2)–(4) just for bonds of the nontrivial words. The
angular resolution and (2) of the Haar deformation
give a factor $(l_j+1)e^{-\tau l_j L_j}$ per nontrivial
matrix entry, and its face estimate (3) adds
$C\beta L\tau^2$ in the exponent. For conjugate entries
one may use the dual unitary representation, equivalent
to the same symmetric power by the invariant alternating
form on the fundamental columns. With $\tau=\kappa/\beta$
and $\kappa$ sufficiently small, then $L_j/\beta$
sufficiently large to absorb $\log(l_j+1)\le l_j$,

$$
 \left\|\int
   \prod_{j=1}^a\overline{D_{l_j}(W_j)_{p_j q_j}}\,
           \nu_H(dU_{\rm out},dW)\right\|_{\rm var,\ out}
 \le 2 C_1^k R_H\exp\left(-\frac{c}{\beta}
                         \sum_{j=1}^a l_j L_j\right).                \tag{5}
$$

The integral in (5) leaves the exterior variable free.
Indeed any unit Borel function of all those links may
multiply the integrand, including before the contour
change. The estimate includes originally singular fields.

## 4. Fourier inversion and prescribed transports

Each label in Fourier inversion costs at most
$(l+1)^3$, one dimension from orthogonality and
two from the number of entries. For $0\le x\le1/2$,

$$
 1+\sum_{l\ge1\ \mathrm{spin\ labels}}(l+1)^3x^l
       =\frac{1+4x+x^2}{(1-x)^4}\le1+C x .
$$

Sum (5) for $x=e^{-c L_j/\beta}$, with the all-zero
coefficient removed. The series converges in exterior
variation uniformly in $W$ and gives (1). It represents
the original measure by orthogonality and density of
the matrix polynomials. At each fixed cutoff the
direct density obtained by solving for the last
selected Haar variable of each word is also continuous
in $W$ in exterior variation. Indeed the Haar substitution
has unit Jacobian by bi-invariance and inversion, the
remaining matrices vary continuously at fixed exterior,
and the finite coefficient is bounded by a cutoff-dependent
constant times $R_H$ by multilinearity. Dominated
convergence gives continuity. Thus the two versions
agree at **every** prescribed $W$.

For example, on $N=nb'$ use all $4n^4$ straight products
of length $b'$ at one fixed origin. The vacuum density
differs from one in supremum by at most

$$
                   2\left[(1+C e^{-c b'/\beta})^{4n^4}-1\right].
                                                                        \tag{6}
$$

This tends to zero even for growing grids with
$4 n^4 e^{-c b'/\beta}\to0$. When it is at most
$1/2$, division by the exact vacuum density at that
$W$ is allowed. In (1), if $E$ denotes the bracket
on the right, the resulting normalized exterior
source measure at fixed $W$ differs from $\nu_{H,\rm out}$
by at most $C C_1^k R_H E$. Use the single-minor bound
$\|\nu_{H,\rm out}\|_{\rm var}\le4 C_1^k R_H$ and
increase $C_1$ to cover both estimates. Products with
external functions of $W$ may be read by multiplication
after taking these densities. An exact block kernel or
an arbitrary row probing the selected fine links inside
a product requires its own estimate.

[Finite tests](check_wilson_exterior_haar_dec12.py)
cover the selected support bounds, charge skewness
under complex shifts, singular restoration and harmonic
sums. There is no uniform lower bound at the pole and
no critical-domain or full conditional induction claim.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
