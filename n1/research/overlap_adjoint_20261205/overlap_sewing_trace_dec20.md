# Cancelling the two linear traces before expanding the thermal determinant

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **27eaaa111faf7d41896b3a1829f6a954f4b942ba**.

Use the original thermal law and [relative operator (2)](overlap_terminal_relative_dec20.md)
at **fb7bfa29768e9f4945a74abc3f9f39e34085e837**.
In particular $A=N^3$, $0\le m\le1$ and $p_{XY,m}=|\det D_m|^{1/2}$
at the original adjoint half overlap $D$, $D_m=m+(1-m)D$.
Keep antiperiodic time and periodic space. Take independent
identically distributed halves $X,Y$ with finite slice costs
and every pair admitted at the identity crossings. On the common
space $E_+\mathcal H$ of [boundary sign §§1–3](overlap_boundary_sign_dec20.md)
write
$$
 \begin{aligned}
 \widehat Z_X&=(2P_X-1)Q_{\rm H}|_{E_+\mathcal H},&
 \widehat R_X&=\widehat Z_X+2\Delta_X,&
 \Delta_X&=-2\mathrm i E_+W_{X,m}Q_{\rm H}|_{E_+\mathcal H},\\
 Z&=(\widehat Z_X+\widehat Z_Y)/2,&
 R&=(\widehat R_X+\widehat R_Y)/2,&
 K_{XY}&=\frac{p_{XY,m}}{\sqrt{p_{XX,m}p_{YY,m}}}
                       =|\det(R Z^{-1})|^{1/2}.
 \end{aligned}
$$
Both hatted operators are unitary, $\Delta_X$ has finite rank
and $\|Z^{-1}\|\le1+\sqrt2$. The determinant is taken only
after the indicated division. The symbol $P_X(\theta)$ acts
by multiplication. Use the symmetric half-integer frequency
projection $P_J$ at $|v|\le J$, and the spectral weight
$\Lambda(v)=(1+|v|)^{3/4}$. They commute with $Q_{\rm H},E_+$
by relative operator §1.

For $1\le H\le A$ put $T=1+\log(A/H)$. Suppose for a fixed
$C_0$ and $J=\lceil C_0 T\rceil$ that
$$
 \begin{aligned}
 \|\Lambda W_{X,m}\|_1&\le C_0 A,&
 \|(1-P_J)W_{X,m}\|_1&\le C_0 H,\\
 \|W_{X,m}-W_{Y,m}\|_{\rm HS}^2&\le C_0 H,&
 \sup_\theta\|P_X(\theta)-P_Y(\theta)\|_{\rm HS}^2
                                      &\le C_0 H T^{-14}.
 \end{aligned}                                                     \tag{1}
$$
Here $\|\cdot\|_1$ is the trace norm. Then
$$
 \boxed{\displaystyle
            K_{XY}\le e^{C H},\qquad
                  \mathbb E K_{XY}\ge e^{-C H T}.}                 \tag{2}
$$
The estimate permits a separate linear trace much larger
than $H$ in modulus. It includes mixed zeros.

## 1. Removing the trace of each row

Use [squared minors (1)–(5)](overlap_terminal_minors_dec20.md)
at **8807982c005cd4413fd25a67b4359af70b539e70**. Keep its
hypotheses **except** the last trace inequality in (1).
For this paragraph use its coordinate projection $P$, addition
$U_X$, holomorphic matrix $M$ and $B_X=P U_X M P$ with the
other variables in the second list. The second row uses $Y$
in the second position. Replace its determinant throughout
by
$$
          F(X,Y)=e^{-\operatorname{Tr}(B_X+B_Y)}
                   \det\nolimits_P(1+B_X+B_Y).                     \tag{3}
$$
Impose the diagonal lower bound $|F(X,X)|\ge e^{-C H}$
on this expression. Then its upper bound $e^{C H}$ and
integrated lower bound $\mathbb E|F(X,Y)|^{1/2}\ge e^{-C(1+p)H}$
still hold with the exponent $p$ of that lemma.

Indeed multiply the **list** of scaled maximal minors of
the first row by $e^{-\operatorname{Tr} B_X}$, that of
the second by $e^{-\operatorname{Tr} B_Y}$. In the first
Gram estimate of squared minors §2 the logarithm of the
squared norm is bounded above by
$$
 -2\operatorname{Re}\operatorname{Tr} B_X
       +2\operatorname{Re}\operatorname{Tr} B_X
       +\|(\Lambda' B_X(\Lambda')^{-1},2\Lambda' B_X)\|_{\rm HS}^2
 \le C H .
$$
The corresponding squared norm inequality holds also for
zero lists. Each scalar multiplier is holomorphic in the
other variables. The Parseval bounds on both new lists
therefore hold on the same tori and the factors for missing
columns are unchanged. Complementary expansion gives (3)
with exactly the same diagonal weights and hence the same
rank and sample estimates of §§2–3 there. On increasing
coordinate projections at a fixed finite sample list,
$U_X M$ is trace class and its compressions converge in
trace norm at all sample pairs. Explicitly, for trace class
$L$ and increasing coordinate projections $P_j$ with strong
limit one, approximate $L$ in trace norm by a finite sum
of rank-one products. On each product both projected vectors
converge in norm. Since two-sided compression contracts
trace norm, $\|P_j L P_j-L\|_1\to0$. The determinant series
in exterior powers converges uniformly on bounded trace
norm balls by the bound $\|L\|_1^k/k!$ on degree $k$,
from the elementary symmetric sums of singular values.
Every fixed term is continuous by telescoping tensor powers.
Thus both factors in (3) converge even at mixed zeros.
For each finite list the diagonal lower bound holds eventually
with an enlarged constant, and the weighted squared norm is
inherited since the weights commute with these projections. This
proves the assertion also at $P=1$.

## 2. Estimates on a fixed frequency interval

In what follows use $P=P_J$ on $E_+\mathcal H$ and suppress
the mass. Normality of $W_X$ gives the same left trace
bounds on $W_X^\dagger$ as on $W_X$, by a unitary multiplier
on the right. In detail $1-2\mathrm i W_X$ is unitary,
so $W_X$ has an orthonormal eigenbasis on its finite
nonzero range. Multiply by the ratios of conjugate to
original eigenvalues there and by identity on the kernel.
The resulting right unitary gives $W_X^\dagger$ from
$W_X$ without changing its image in the domain of
$\Lambda$. Thus
$$
 \|\Delta_X-P\Delta_XP\|_1\le C H,\qquad
 \|\Delta_X-\Delta_Y\|_{\rm HS}^2\le C H,\qquad
 \|\Lambda\Delta_X\|_1\le C A .                                     \tag{4}
$$
For $D=\widehat Z_X-\widehat Z_Y$ the Fourier column sum
as in relative operator §1 gives
$$
 \|D P_{2J}\|_{\rm HS}^2+\|D^\dagger P_{2J}\|_{\rm HS}^2\le C H .
$$
Indeed there are $O(J)$ frequencies, each costing at most
$C H T^{-14}$ by (1). With $U=\Delta_X-\Delta_Y$, (4)
and the Hilbert–Schmidt product inequality now give
$\|D^\dagger U\|_1\le C H$. Expand the difference using
unitarity of all four hatted matrices,
$$
 R^\dagger R-Z^\dagger Z
     =-\tfrac12(D^\dagger U+U^\dagger D)-U^\dagger U .
$$
Its trace norm is at most $C H$. Conjugation by $Z^{-1}$
and its adjoint proves the pointwise part of (2) since the
resulting Gram determinant is $K_{XY}^4$.

Fix a reference $*$ from the same set. In the following
bounds increase $J$ by a fixed factor if necessary. The
first two bounds of (4) persist. For $B=Z-\widehat Z_*$
we have
$$
 \begin{aligned}
 \|B L^\dagger P\|_{\rm HS}^2+\|P L^\dagger B\|_{\rm HS}^2
         &\le C H
             &&(L=\widehat Z_*,\widehat R_*).
 \end{aligned}                                                      \tag{5}
$$
For $L=\widehat Z_*$ insert $P_{2J}$ between the two factors.
The omitted term uses
$\|(1-P_{2J})L^{\pm1}P\|_{\rm HS}^2\le C A J e^{-cJ}\le C H$
by the exponentially decreasing Fourier and spatial coefficients
of [crossing (3)](overlap_crossing_weight_dec20.md)
at **c96cc27245e4999920baeb4fb13fb6b5a7cef6f4**.
Indeed each omitted column entry crosses a frequency distance
at least $J$ and $Q_{\rm H}$ is diagonal in frequency. For
$L=\widehat R_*$ use in addition (4) and $\|\Delta_*\|\le1$.
If $\|B\|\le1/4$, both bounds in (5) persist with
$L^\dagger$ replaced by $(L+sB)^{-1}$ for $0\le s\le1$.
For the first use
$B(L+sB)^{-1}=(1+sBL^\dagger)^{-1}B L^\dagger$,
for the second its right-sided counterpart.

## 3. The actual scalar factor

Restrict temporarily to one class where $\|B\|\le1/4$
also on both diagonals. Take $U_X=\Delta_X-\Delta_*$,
$M=(\widehat R_*+B)^{-1}$, $P=1$ in (3). Then
$$
 \begin{aligned}
 R Z^{-1}
    &=[1+(U_X+U_Y)M]\,(\widehat R_*+B)(\widehat Z_*+B)^{-1},\\
 K_{XY}^2&=|F(X,Y)|e^{g(X,Y)},\\
 g(X,Y)
    &=\operatorname{Re}\operatorname{Tr}[(U_X+U_Y)M]
      +\log|\det[(\widehat R_*+B)(\widehat Z_*+B)^{-1}]| .
 \end{aligned}                                                      \tag{6}
$$
On the diagonal $1+2U_X M=\widehat R_X M$ has bounded norm
and inverse norm, and $\|2U_X M\|_{\rm HS}^2\le C H$.
For a finite-rank $C'$ with these bounds on $1+C'$ put
$Q=(1+C')^\dagger(1+C')$. Summing over its nonidentity
finite part gives
$$
 \begin{aligned}
 2\log|\det(1+C')|-2\operatorname{Re}\operatorname{Tr} C'
    &=\operatorname{Tr}(\log Q-Q+1)+\|C'\|_{\rm HS}^2,\\
 |\operatorname{Tr}(\log Q-Q+1)|&\le C\|Q-1\|_{\rm HS}^2
                                      \le C\|C'\|_{\rm HS}^2 .
 \end{aligned}
$$
The bounds follow from Taylor's inequality on a fixed compact
positive interval and the expansion of $Q-1$. Thus $|\log|F(X,X)||\le C H$. Since
$K_{XX}=1$, we have $|g(X,X)|\le C H$.

We prove that $|g(X,Y)|\le C H$ also for different samples.
For the first trace in (6), replacing $M$ by $\widehat R_*^\dagger$
costs at most $C H$. Indeed
$M-\widehat R_*^\dagger=-M B\widehat R_*^\dagger$.
Use (4) to restrict $U_X+U_Y$ to $P_J$ on both sides,
then (5) and the Hilbert–Schmidt inequality. For the last
term of (6) let $h(s)$ be its value with $sB$ in place of $B$
and write $L_s=(\widehat R_*+sB)^{-1}$, $M_s=(\widehat Z_*+sB)^{-1}$.
The finite addition to identity has range in that of $\Delta_*$,
so differentiation there and cycling give
$$
 \begin{aligned}
 h(0)&=0,&
 h'(s)&=\operatorname{Re}\operatorname{Tr}[(L_s-M_s)B],\\
 h''(s)&=-\operatorname{Re}\operatorname{Tr}
            [(L_s-M_s)B(L_s+M_s)B],&
 L_s-M_s&=-2 L_s\Delta_* M_s .
 \end{aligned}
$$
For the second derivative take the difference of the two
squares before cycling the term containing their difference.
Inside the trace write $\Delta_*=P_J\Delta_*P_J$ up to the
$C H$ trace error of (4). The two factors
$P_J M_s B$ and $B L_s P_J$ have Hilbert–Schmidt norms
at most $C\sqrt H$ by (5). Hence $|h''(s)|\le C H$.
The remaining linear terms are
$$
 \operatorname{Re}\operatorname{Tr}
 \left[(U_X+U_Y)\widehat R_*^\dagger+
             (\widehat R_*^\dagger-\widehat Z_*^\dagger) B\right] .
$$
Their value is the arithmetic mean of their two diagonal
values. Therefore $|g(X,Y)-(g(X,X)+g(Y,Y))/2|\le C H$,
proving the claim. No logarithm of a mixed $K_{XY}$ is used.

## 4. Counting the analytic coordinates

Use the variables of relative operator §2, indexed by
frequency difference and spatial matrix entries, with
$h_i$ the sum of absolute frequency difference and spatial
distance. Choose
$$
 \eta_i=c_0(1+h_i)^{-6},\qquad \mu_i=2(1+h_i),
 \qquad (P_X)_i=(P_*)_i+\eta_i t_i(X)
$$
with $c_0$ small and $*$ in each class. There are at most
$C A(1+h)^3$ entries at height $h$. For any two samples the
sum of squared differences with multipliers $\mu_i/\eta_i$
is at most $C H$. Below height $C_1T$ use Parseval,
(1) and $(1+C_1T)^{14}\le C T^{14}$. Above it sum
$C A(1+h)^{17}e^{-2ch}$ using crossing (3), choosing $C_1$
large enough that the pointwise weighted differences are also
at most $1/2$ there. Relative to one initial member mark
the low entries with weighted difference above $1/4$.
There are at most $C H$ marks among at most $C A T^4$
positions. Record the positions and the marked values in
cells of weighted diameter $1/2$, of count at most $C T^{14}$
per entry. By the binomial bound as in relative operator §2
this gives at most $\exp(C H T)$ measurable classes.
Within each class
$$
       |\mu_i t_i(X)|\le1/2,\qquad
                  \sum_{i\ {\rm variables}}|\mu_i t_i(X)|^2\le C H .
$$

Use $\widehat Z(t)=E_+(2P(t)-1)Q_{\rm H}|_{E_+\mathcal H}$
and form $M$ in (6) with
$B=(\widehat Z(t)+\widehat Z(u))/2-\widehat Z_*$.
For unit polydiscs in both lists the row and column sums of
the perturbation are at most $C c_0$ since
$\sum_{h\ge0\ {\rm heights}}(1+h)^{-3}<\infty$.
Choose $c_0$ for $\|B\|\le1/4$. The inverse is uniformly
bounded and holomorphic on finite restrictions. The shell
sum gives convergence in operator norm.

For §1 take $\Lambda'=2(1+\sqrt{H/A}\,\Lambda^{1/2})$,
$p=8+4\lceil\log_2(A/H)\rceil$. By (4) and trace duality
$\|\Lambda^{1/2}\Delta_X\|_{\rm HS}^2\le C A$.
Thus $\|\Lambda' U_X\|_{\rm HS}^2\le C H$. Moreover
$$
 \operatorname{Tr}(\Lambda')^{-p}\le
       C A\,2^{-p}(A/H)^{4/3}\le C H,\qquad
 \sum_{i\ {\rm variables}}\mu_i^{-p}\le C A\,2^{-p}\le C H .
$$
The first sum uses the integral of $(1+x^{3/8})^{-8}$
after rescaling frequency by $(A/H)^{4/3}$.
Apply §1 conditionally in each class, then (6) with
$|g|\le C H$. The sum of squared class probabilities
is at least $\exp(-C H T)$. Retaining these terms proves
the lower bound in (2).

The [exact checks](check_overlap_sewing_trace_dec20.py) test
the complementary-row cancellation, noncommuting second
derivatives, diagonal arithmetic mean and mixed zeros.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
