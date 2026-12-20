# Keeping the moving denominator at the squared cost of the two ends

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **87320ba54574b4c4839029e4572e9a985be551aa**.

Take any probability on halves satisfying
[the two-end bounds (1)](overlap_terminal_ends_dec20.md) at
**2a3551dab8fedf7b498fdadf14bc790f44def3c8** with finite
slice costs and all pairs admitted at identity crossings.
Take independent samples $X,Y$ with this probability, one
$0\le m\le1$ and the same thermal orientation.
Use $\tau=\beta^{-1/8}$, $A=N^3$, $H=A\tau^3\ge1$,
and the spectral weight $\Lambda(v)=(1+|v|)^{3/4}$.
For the original Majorana weights put
$K_{XY}=p_{XY,m}/\sqrt{p_{XX,m}p_{YY,m}}$. We prove
$$
 \boxed{\displaystyle
 K_{XY}\le e^{C H},\qquad
 \mathbb E K_{XY}\ge e^{-C H(1+\log(1/\tau))}.}                     \tag{1}
$$
The first inequality holds for every pair. Mixed zeros
are permitted in the second.

## 1. Products with a difference of the backgrounds

Work in $E_+\mathcal H$ of [boundary sign §§1–3](overlap_boundary_sign_dec20.md).
Use the unitaries $\widehat R_{X,m},\widehat Z_X$ in
[thermal circle §1](overlap_thermal_circle_dec20.md).
Suppress $m$ on the response and unitaries. We have
$$
 \begin{aligned}
 \widehat Z_X&=(2P_X-1)Q_{\rm H}|_{E_+\mathcal H},\\
 \Delta_X&=(\widehat R_X-\widehat Z_X)/2
            =-2\mathrm i E_+ W_X Q_{\rm H}|_{E_+\mathcal H},\\
 Z&=(\widehat Z_X+\widehat Z_Y)/2,\qquad
 R=(\widehat R_X+\widehat R_Y)/2,\\
 K_{XY}&=|\det(R Z^{-1})|^{1/2},\qquad \|Z^{-1}\|\le1+\sqrt2 .
 \end{aligned}                                                       \tag{2}
$$
The middle frame cancellation is [frequency relative §1](overlap_frequency_relative_dec20.md).
Here $P_X$ is multiplication by the matrix symbol.
The determinant in (2) is of identity plus finite rank.

Symmetric absolute-frequency projections commute with $E_+$
and $Q_{\rm H}$. Indeed spectral reflection interchanges
$v$ with $-v$ in [mixed (4)](overlap_cut_mixed_dec19.md).
Under that same unitary change of variables the kernel
of $Q_{\rm H}$ becomes $-\mathrm i\,\mathrm{pv}/
\sin((\theta-\phi)/2)$ against $d\phi/(2\pi)$.
It acts diagonally on half-integer modes because after
factoring out $e^{\mathrm i v\theta}$ the integrand in
$\theta-\phi$ is periodic. The symmetric principal values
agree by smooth substitution at each interior pole.
Also $W_X$ is normal since $1-2\mathrm i W_X$ is unitary.
Thus $\|\Lambda W_X^\dagger\|_1=\|\Lambda W_X\|_1$
by right multiplication by a unitary on the finite response
range, extended on its complement. The two-end bounds imply
$$
 \begin{aligned}
 \|\Lambda\Delta_X\|_1+\|\Lambda\Delta_X^\dagger\|_1&\le C A,
                  &\|\Delta_X\|&\le1,\\
 \|\Delta_X-\Delta_Y\|_{\rm HS}^2&\le C H,
                  &\|\Delta_X-\Delta_Y\|_1&\le C A\tau^{9/10}.
 \end{aligned}                                                       \tag{3}
$$
For the last estimate split output frequencies at
$J=\tau^{-6/5}$. Below the cutoff use rank at most $C A J$
times the squared norm under a square root. The rest costs
$C A J^{-3/4}$ in trace norm.

Write $D=\widehat Z_X-\widehat Z_Y$ for the background
difference in the following calculation. For any third
member $X'$ of the set,
$$
        \|D\Delta_{X'}\|_1+\|D^\dagger\Delta_{X'}\|_1
            +\|D\Delta_{X'}^\dagger\|_1
            +\|D^\dagger\Delta_{X'}^\dagger\|_1\le C H .            \tag{4}
$$
To see this, for the symmetric projection $P$ on
$j\le|v|<2j$ at dyadic $j\ge1$, or $|v|<1$ at $j=1$,
$$
 \|D P\|_{\rm HS}^2+\|D^\dagger P\|_{\rm HS}^2\le C j A\tau^8,
 \qquad
 \|P\Delta_{X'}\|_{\rm HS}^2+\|P\Delta_{X'}^\dagger\|_{\rm HS}^2
                                               \le C A j^{-3/4}.
$$
For the first apply (2) or its adjoint on the full Fourier
shell, using contractivity of the compressions. On each
frequency the sum over fiber basis vectors for multiplication
is the normalized angular integral of the matrix squared
norm, with the same value for the adjoint. For the second
use (3) and the operator norm bound. Multiply the two
Hilbert–Schmidt estimates and sum up to the first dyadic
cutoff at least $\tau^{-4}$. Above that cutoff use the
weighted trace bound (3) and $\|D\|\le2$. The total is at most
$$
                  C A[\tau^4(\tau^{-4})^{1/8}+\tau^3]\le C H .
$$

Unitarity gives
$$
 R^\dagger R-Z^\dagger Z
  =-\tfrac14[(\widehat R_X-\widehat R_Y)^\dagger
                         (\widehat R_X-\widehat R_Y)-D^\dagger D] .
$$
Expand $\widehat R_X-\widehat R_Y=D+2(\Delta_X-\Delta_Y)$.
The two cross products cost $C H$ in trace norm by (4)
and the square costs $C H$ by (3). Conjugate the difference
by $Z^{-1}$ and its adjoint to get the Gram matrix of
$R Z^{-1}$ minus identity. Its determinant is $K_{XY}^4$,
so the trace norm product bound proves the upper part of (1).

## 2. Classes of analytic coordinates

Use the coefficients of [crossing (2)–(3)](overlap_crossing_weight_dec20.md).
For a coefficient $i$, write $h_i$ for absolute frequency
difference plus spatial distance of the two fiber sites.
Each coefficient has modulus at most $C e^{-c h_i}$.
At fixed row or column site and fiber type there are at most
$C(1+h)^3$ entries at height $h$. Use the radii and weights
$$
          \eta_i=c_0\tau^{9/4}(1+h_i)^{-6},\qquad
          \mu_i=2(1+h_i)
$$
for small absolute $c_0$. We partition into at most
$\exp[C H(1+\log(1/\tau))]$ classes. Relative to any
member $X_*$ of one class, the coordinates defined by
$(P_X)_i=(P_{X_*})_i+\eta_i t_i(X)$ satisfy
$$
         |\mu_i t_i(X)|\le\tfrac12,\qquad
                \sum_{i\ {\rm variables}}|\mu_i t_i(X)|^2\le C H . \tag{5}
$$

Indeed set $J=\lceil C_3(1+\log(1/\tau))\rceil$.
On $h_i>J$ the exponential tail gives both bounds for
any pair for sufficiently large $C_3$, by summing
$C A\tau^{-9/2}(1+h)^{17}e^{-2ch}$ over these heights.
On $h_i\le J$ the squared sum for any pair is at most
$$
       C A\tau^{8-9/2}(1+J)^{14}\le C H
$$
by Parseval and the two-end bound on the symbol. This uses
the spare factor $\tau^{1/2}$. Before partitioning, choose
one common sample. Mark the low coefficients differing from
it by more than $\eta_i/(4\mu_i)$ and record their positions.
There are at most $C H$ marked, out of $C A(1+J)^4$
positions. Record each marked value in a cell of diameter
at most $\eta_i/(2\mu_i)$. The cell count per coordinate
is at most $C\tau^{-9/2}(1+J)^{14}$. The triangle inequality
on unmarked entries and the diameters on marked entries give
(5). The log of the number of position sets is at most
$C H[1+\log(1+A(1+J)^4/H)]$ by the binomial bound.
Including the cell counts proves the asserted estimate.
The choices can be made measurable for this probability.

## 3. A finite-rank factor and its trace

Within one class use $*$ for its reference. Form the complex
perturbations
$$
 Z(t)=E_+(2P(t)-1)Q_{\rm H}|_{E_+\mathcal H},
 \qquad M(t,u)=[(Z(t)+Z(u))/2+2\Delta_*]^{-1}
$$
by adding $\eta_i t_i$ independently to the reference
symbol. On the unit polydiscs the absolute row and column
sums of the perturbations are at most $C c_0\tau^{9/4}$.
Consequently $M$ exists, is holomorphic on finite restrictions,
has norm at most two and differs from $\widehat R_*^\dagger$
by at most $C\tau^{9/4}$. Finite restrictions converge
in norm by the summable shell bound.

At the sample lists put $U_X=\Delta_X-\Delta_*$.
The exact product in (2) is
$$
   R Z^{-1}
       =[1+(U_X+U_Y)M(t(X),t(Y))]\,
                             (Z+2\Delta_*)Z^{-1}.                  \tag{6}
$$
For the last factor the log determinant modulus is bounded
in absolute value by $C H$. In detail let $B=Z-\widehat Z_*$
and vary $Z_s=\widehat Z_*+sB$ on $0\le s\le1$.
Both $Z_s$ and $Z_s+2\Delta_*$ have inverse norms at most
two. The initial relative factor is unitary. The derivative
of the log modulus of its determinant is
$$
    \operatorname{Re}\operatorname{Tr}
                  [((Z_s+2\Delta_*)^{-1}-Z_s^{-1})B] .
$$
This follows by differentiating $1+2\Delta_* Z_s^{-1}$
on its fixed finite range of additions and cycling.
At zero the trace uses $2\Delta_*^\dagger B$, of trace
norm at most $C H$ by (4). The inverse difference equals
$-(Z_s+2\Delta_*)^{-1}2\Delta_* Z_s^{-1}$.
By the inverse identity its change from zero costs at most
$C A\|B\|$ in trace norm. The integrated remainder thus
costs at most $C A\|B\|^2\le C A\tau^{9/2}\le C H$.
In particular the first factor in (6) has determinant modulus
at least $e^{-C H}$ on the diagonal, by (2).

To check the one-sided trace for the first factor, the
unitary $\widehat R_X\widehat Z_X^\dagger
(\widehat R_*\widehat Z_*^\dagger)^\dagger$ differs from
identity by exactly
$$
       2U_X\widehat R_*^\dagger+
       2\Delta_X(\widehat Z_X^\dagger-\widehat Z_*^\dagger)
                       (\widehat R_*\widehat Z_*^\dagger)^\dagger .
$$
The real trace of the difference is nonpositive, and the
second term costs $C H$ by (4) and adjunction. Hence
$\operatorname{Re}\operatorname{Tr}(U_X\widehat R_*^\dagger)
\le C H$. Replacing $\widehat R_*^\dagger$ by $M$ anywhere
in the complex domain costs at most
$C A\tau^{9/10+9/4}\le C H$ by (3). This gives the trace
hypothesis also when the other list is complex.

## 4. The weights of the two series

Apply [squared minor estimate (1)–(2)](overlap_terminal_minors_dec20.md)
at **8807982c005cd4413fd25a67b4359af70b539e70** with
$$
      \Lambda'=2(1+\tau^{3/2}\Lambda^{1/2}),
             \qquad p=8+\lceil8\log_2(1/\tau)\rceil .
$$
In view of (3),
$\|\Lambda^{1/2}\Delta_X\|_{\rm HS}^2
\le\|\Lambda\Delta_X\|_1\|\Delta_X\|\le C A$ by trace
duality, and $\|\Lambda' U_X\|_{\rm HS}^2\le C H$.
The ranges are in the weighted domain by the Fourier rows.
Furthermore
$$
 \operatorname{Tr}(\Lambda')^{-p}\le C A\,2^{-p}\tau^{-4},
 \qquad
 \sum_{i\ {\rm variables}}\mu_i^{-p}\le C A\,2^{-p}.
$$
The first uses the convergent integral of $(1+x^{3/8})^{-8}$
after rescaling frequency by $\tau^4$, the second the shell
count of §2. Both are at most $C H$. All other hypotheses
were checked in (5)–(6) and §3. The integrated square root
of the first determinant modulus in (6), for two independent
samples conditional on this class, is at least
$e^{-C(1+p)H}$. Restore the last factor by §3. The sum
of the squares of the class probabilities is at least the
reciprocal class count. Keeping these contributions gives
the second part of (1). No separate determinant of $R$ or
$Z$ was used.

The [finite checks](check_overlap_terminal_relative_dec20.py)
include noncommuting background changes, a mixed zero,
the sign of the trace and the four different exponent bounds.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
