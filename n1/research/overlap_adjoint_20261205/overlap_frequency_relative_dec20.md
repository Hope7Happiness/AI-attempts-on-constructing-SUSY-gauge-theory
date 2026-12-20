# A relative determinant loss smaller than the area

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.
Use the [frequency conventions](overlap_frequency_gauge_dec20.md)
and [thermal bounds](overlap_frequency_pressure_dec20.md) at
**27f9e88f2236f5fc7bf08937c7319d79e1fe7f54**.

Use [comparison of ends (3)](overlap_frequency_ends_dec20.md)
at **3ff6aa56d6e824f312dd16bdb90b0873c8112d1c**.
Take any probability on halves $X$ of a common length with
every pair admitted across identity crossings, after pulling
the second half back by the thermal reflection. Work at a
single $0\le m\le1$, $A=N^3$, $\beta\le N$ large and
$\tau=\beta^{-1/15}$. Suppose, writing $W_X=W_{X,m}$, that
throughout the set
$$
 \begin{aligned}
 \|\Lambda W_X\|_1&\le L A,\qquad
      \|W_X-W_Y\|_1\le L A\tau,\\
 \sup_\theta\|P_X(\theta)-P_Y(\theta)\|_{\rm HS}
                                   &\le L\sqrt A\,\tau^{9/2} .
 \end{aligned}                                                       \tag{1}
$$
Here $L$ is fixed. Use finite slice costs and the unaltered
positive exponent. For independent $X,Y$ with this law put
$K_{XY}=p_{XY,m}/\sqrt{p_{XX,m}p_{YY,m}}$. Then
$$
 \boxed{\displaystyle
        K_{XY}\le e^{C_L A\tau},\qquad
        \mathbb E K_{XY}\ge
                     \exp[-C_L A\tau(1+\log(1/\tau))].}            \tag{2}
$$
The first inequality is pointwise. The lower bound is only
after integration. The exponent $1/2$ of the determinant is
kept even on mixed zeros.

## 1. A common unitary and a multiplier

Use $\widehat Z_X,\widehat R_{X,m},\Delta_X$ of
[thermal circle (2)](overlap_thermal_circle_dec20.md) with two
slabs. In the notation of [boundary sign §§1–3](overlap_boundary_sign_dec20.md)
the two $X_{X+}$ frames cancel on the right:
$$
  \Delta_X=\tfrac12(\widehat R_{X,m}-\widehat Z_X)
           =-\mathrm i X_{X+} W_X Z_X X_{X+}^\dagger
           =-2\mathrm i E_+ W_X Q_{\rm H}|_{E_+\mathcal H}.
$$
Indeed $Z_X=X_{X-}^\dagger Q_{\rm H} X_{X+}$,
$X_{X-}^\dagger=\sqrt2 P_X|_{E_-\mathcal H}$ and $W_X P_X=W_X$.
Consequently $\|\Delta_X-\Delta_Y\|_1\le2 L A\tau$ and
$\|\Lambda\Delta_X\|_1\le2 L A$. Also
$\|\Delta_X\|\le1$ by the unitaries. With
$Z=(\widehat Z_X+\widehat Z_Y)/2$ the full relative operator is
$$
          B_{XY}=1+Z^{-1}(\Delta_X+\Delta_Y),\qquad
                  K_{XY}=|\det B_{XY}|^{1/2}.
$$
We have $\|Z^{-1}\|\le 1+\sqrt2$ and
$B_{XX}=\widehat Z_X^\dagger\widehat R_{X,m}$ unitary.

On $E_+\mathcal H$ the map
$(\widehat Z_X-\widehat Z_Y)\widehat Z_X^\dagger$
is the restriction of multiplication by
$D=2(P_X-P_Y)(2P_X-1)$, since $Q_{\rm H}^2=1$.
For a symmetric Fourier shell $P$ with $j\le |v|<2j$
at dyadic $j\ge1$, or $|v|<1$ with $j=1$, (1) gives
$$
      \|D P\|_{\rm HS}\le C_L\sqrt{j A}\,\tau^{9/2},
       \qquad \|P\Delta_X\|_{\rm HS}
                             \le C_L\sqrt A\,j^{-1/16}.
$$
For the first, sum the squared norms on the Fourier basis,
each frequency using the normalized angular integral of
the squared matrix Hilbert–Schmidt norm. For the second
multiply the operator norm bound one by the trace norm bound
$C_L A j^{-1/8}$ before taking the square root.
Sum the product up to the first dyadic cutoff at least
$\tau^{-8}$. Its cost is
$C_L A\tau^{9/2}(\tau^{-8})^{7/16}=C_L A\tau$.
For the remaining projection $P_{\rm tail}$ on
$|v|\ge\tau^{-8}$ beyond these shells, use
$\|P_{\rm tail}\Delta_X\|_1\le
\|P_{\rm tail}\Lambda^{-1}\|\|\Lambda\Delta_X\|_1\le2LA\tau$
and $\|D\|\le2$.
The inverse identity therefore gives
$$
 \begin{aligned}
 B_{XY}-B_{XX}
    &= Z^{-1}(\Delta_Y-\Delta_X)+Z^{-1}D\Delta_X,\\
            \|B_{XY}-B_{XX}\|_1&\le C_L A\tau .
 \end{aligned}
$$
Take the determinant after multiplication by $B_{XX}^\dagger$.
The unitary equals identity up to finite rank. The trace
norm product bound proves the first line of (2).

## 2. Few classes for small analytic perturbations

Use the Fourier coefficients of the multiplication symbols
as in [crossing (2)–(4)](overlap_crossing_weight_dec20.md).
Index them by frequency difference and the two fiber labels,
including spatial sites. Let $h_i$ be absolute frequency
difference plus spatial distance. Each coefficient is at most
$C e^{-c h_i}$ in modulus. At a fixed row or column site
and fiber type the shell of height $h$ has at most
$C(1+h)^3$ entries. Use scales
$\eta_i=\eta_0(1+h_i)^{-6}$, where $\eta_0>0$ is a sufficiently
small absolute constant. The sum of moduli in every row
and column of the multiplication symbol perturbation
$\eta_i t_i$, $|t_i|<1$, is at most $C\eta_0$.

We partition into at most $\exp(C_L A\tau)$ classes with
the following property. Center at any sample $X_*$ in a
class. Every symbol in it is the center plus $\eta_i t_i$
with
$$
         |t_i|\le r_i\le \tau^3,\qquad
         \sum_{i\ {\rm coefficients}}\sqrt{r_i}\le C_L A\tau .     \tag{3}
$$
To see this, choose $J=\lceil C_2(1+\log(1/\tau))\rceil$.
For $h_i>J$ use $r_i=2C e^{-c h_i}/\eta_i$, satisfying
both bounds on that tail for large $C_2$. For $h_i\le J$
use $r_i=\tau^3$, giving total square-root sum at most
$C A(1+J)^4\tau^{3/2}\le C A\tau$ there.

Fix first one common sample before any partition. Mark each
low coefficient differing from its value there by more than
$\eta_i \tau^3/2$. By Parseval and (1) the number marked
per sample is at most $C_L A\tau^3(1+J)^{12}$.
Record the marked set and quantize each marked value to
cells of diameter at most $\eta_i\tau^3$, with at most
$C(1+J)^{12}\tau^{-6}$ cells each. This ensures (3)
relative to any member of the recorded class, including
unmarked entries by the triangle inequality. For the count,
a subset of size at most $u=C_L A\tau^3(1+J)^{12}$ in
$D_0\le C A(1+J)^4$ positions has at most
$\exp[C u(1+\log(1+D_0/u))]$ choices, by the binomial
bound (only the empty subset for $u<1$). Including the
values gives log count at most
$C_L A\tau^3(1+J)^{13}\le C_L A\tau$.
All tilings and tie rules can be chosen measurable.

## 3. Subtract the same response on the two legs

Write $\Delta_*=\Delta_{X_*}$,
$\widehat Z_*=\widehat Z_{X_*}$ and
$\widehat R_*=\widehat R_{X_*,m}$. On one class (3)
gives $\|Z-\widehat Z_*\|\le C\tau^3$. Factor
$$
 B_{XY}=(1+Z^{-1}2\Delta_*)
   \left[1+(Z+2\Delta_*)^{-1}
                  (\Delta_X-\Delta_*+\Delta_Y-\Delta_*)\right] .     \tag{4}
$$
Each factor is identity plus finite rank. The first differs
in trace norm by at most $C_L A\tau^3$ from the unitary
$\widehat Z_*^\dagger\widehat R_*$. Its inverse has the
same error bound relative to the inverse unitary since
$Z+2\Delta_*$ is within $C\tau^3$ of $\widehat R_*$.
Its log determinant modulus is consequently bounded in
absolute value by $C_L A\tau^3$. The inverse in the second
factor has a holomorphic extension bounded by two on the
unit polydiscs: use $E_+(2P-1)Q_{\rm H}|_{E_+\mathcal H}$
for each perturbed background, leaving $\Delta_*$ fixed.
The row and column sums of §2 keep the change from the
unitary $\widehat R_*$ below $1/2$ there. Finite coefficient
restrictions converge in norm by the summable shell estimate.

For the second factor use [frequency minors (1)](overlap_frequency_minors_dec20.md)
after cycling. Take the new weight
$\Lambda'=2(1+\tau\Lambda)$ and
$p=16+\lceil 10\log_2(1/\tau)\rceil$. Then
$$
 \begin{aligned}
 \|\Lambda'(\Delta_X-\Delta_*)\|_1&\le C_L A\tau,\\
 \operatorname{Tr}(\Lambda')^{-p}
       &\le C A\,2^{-p}\tau^{-8}.
 \end{aligned}
$$
For the trace, sum $(1+\tau(1+|v|)^{1/8})^{-16}$
by an integral with substitution $y=\tau x^{1/8}$.
The chosen exponent makes this trace at most $C A\tau^2$.
The diagonal determinant modulus in the second
factor is at least $e^{-C_L A\tau^3}$ by (4) and unitarity
of $B_{XX}$. Take the budgets in frequency minors §1 large
enough that $A\tau\le H\le C_L A\tau$, using $A\tau\ge1$.
Here is the parameter dependence explicitly. In frequency
minors (2)–(3) no estimate involves $p$. Write $C_3$ for a
common upper constant on the exponent multiplying $H$ in
the discarded diagonal estimate before the negative threshold
term, also covering the loss from halving the input diagonal.
It depends only on the holomorphic inverse bound, the
diagonal exponent and $q=2$. Choose $C_2$ large enough that
$2\exp(C_3 H-C_2 H/q)\le\frac12 e^{-2C_1 H/q}$, with $C_1$
the diagonal constant including that halving. This choice is
independent of $p$. For the normalized list projection of
frequency minors §3 the retained tuple count is at most
$e^{C_4 H}$ independently of $p$. Each component uses two
subsets of weight at most $C_2 H+q$, so its rank budget
including all components satisfies
$$
 R\le 1+q\exp\left[C_4 H+2p(C_2 H+q)+2qB\right]
                         \le e^{C_5(1+p)H}.
$$
Here $B=\operatorname{Tr}(\Lambda')^{-p}\le H$ or any
upper budget up to $H$. The diagonal evaluation inequality
gives the squared norm at least $2^{-q} e^{-2 C_1 H} R^{-q}$.
Passing to independent draws and then the square-root power
loses at most the factor $e^{3 q C_0 K/2}$ in the denominator,
with $C_0\le2$ and $K\le H$. For each fixed lattice take
the Fourier projections to identity at this same $p$.
The ranges lie in the domain by frequency gauge §1, and
the full diagonal has the bound just proved via (4).
Restricting to the halved diagonal costs probability tending
to one as in frequency minors §3. All constants $C_3,C_4,C_5$
are independent of $p$. This proves the lower bound
$\exp[-C_L(1+p)H]$ for the second factor. The first costs
$e^{-C_L A\tau^3}$ or better after taking the square root.

Apply this to the probability conditioned on each class
of positive mass. The sum of the squares of class probabilities
is at least the inverse class count. Retaining these nonnegative
contributions proves (2). The estimate has used only the
determinants of relative operators, even for a pair of
different infinite backgrounds.

The [exact checks](check_overlap_frequency_relative_dec20.py)
verify the order in (4), mixed zeros, the trace estimates
on frequency shells and the dependence on the subset exponent.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
