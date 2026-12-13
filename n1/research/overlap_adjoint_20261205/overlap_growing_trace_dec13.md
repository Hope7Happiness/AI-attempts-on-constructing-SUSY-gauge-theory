# Growing sums of leading eigenvalues of the physical translated overlap projection

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18.
Human operator Li Botao. OpenAI Codex GPT-6 /root,
proof and exact diagnostics. 13 December 2026, Los Angeles.
Input main **d835acd92f2a99c03047687a6575687e7d0065c0**.

## 1. Estimate at fixed physical resolution

Use [the translated frames §§1–2](overlap_translated_frames_dec13.md)
**b148ebff2e2eaeef515ed56939e415a8c227c4b7**,
[the translated slices §§2–4](overlap_translated_slices_dec13.md)
**657578a2cabe486a8636ac620ef87b9526c7b781**
and [the sign trace bound (1)](overlap_trace_signs_dec13.md)
**1e03771a36a76d845320f71224e99c9e764d6a64**.
Keep the entire thermal half overlap with positive
Majorana exponent, periodic links and spatial spin,
antiperiodic time spin, original gauge collar and
$\beta/\log N$ in a fixed compact positive interval.
Let $N=32b$, $b=3^i$, $V=N^4$, $\eta=\beta^{-1/220}$
and $r_b=\lceil V\eta/b\rceil$.

Take any one of the three probability classes of
translated frames §1, namely the physical gauge marginal
at $0\le m\le1$, the homogeneous coefficient laws in
the stated range, or the zero-mass terminal top in its
own normalization. For ternary width $a\le b$ put
$n=N/a$ and use all fine origins $x$ of the original
transported coisometry $Q_{a,x}$. Denote

$$
  P_{a,x}=Q_{a,x}^T Q_{a,x},\qquad
  \overline P_a=\frac1V\sum_{x\ {\rm fine\ origins}} P_{a,x}.
$$

Let $\lambda_j(\overline P_a)$ be its eigenvalues in
decreasing order with complex multiplicities. For every
integer $1\le K\le12V$,

$$
 \boxed{\displaystyle
  \left\|\frac{1}{12\cdot32^4}
       \sum_{\substack{1\le j\le K\\{\rm leading\ eigenvalues}}}
         \lambda_j(\overline P_b)\right\|_{L^{r_b}}
     \le \min\!\left(1,\ C\eta (\log\beta)^2
                            [\log\beta+\log(1+K)]^2\right).}       \tag{1}
$$

Here $L^{r_b}$ is the scalar moment norm under the chosen
law. Thus the **sum** vanishes even for
$K=\lfloor\exp(\beta^\alpha)\rfloor$ with fixed
$0<\alpha<1/440$. The singular subspace can be selected
after the links are known. Multiplying the previous
single-eigenvalue estimate by this $K$ would lose the
conclusion.

## 2. A one-step estimate of the trace

For each width let

$$
 X_a=\frac{1}{12 n^4}
        \sup_{\substack{0\le F\le1\\\operatorname{Tr}F\le K}}
                     \operatorname{Tr}(F\overline P_a),\qquad
               M_a=\|X_a\|_{L^{r_b}} .
$$

In the eigenbasis only diagonal entries of $F$
matter, with values in $[0,1]$ and sum at most $K$.
Filling the largest $K$ realizes the sum of the leading
eigenvalues. Thus $X_a\le\min(1,K/(12 n^4))$ since each
projection has trace $12 n^4$. The probability exponent
stays fixed at the terminal $r_b$ throughout.

It suffices to work when
$\sqrt\eta\log\beta[\log\beta+\log(1+K)]<1$.
Then $\log(1+K)=o(\log N)$ uniformly. In the iteration
we will need only widths $a=3\ell$ with
$\log n=o(\log N)$. In particular $\ell$ exceeds
every fixed power of $\beta$.

At one such step split each parent into its 81 children.
Each term in the averaged square has factor $1/81$.
The child diagonal sum is exactly $\overline P_\ell/81$.
After division by $12n^4$ the resulting trace is bounded
by $X_\ell$, since the finer grid has $(3n)^4$ cells.
Fix one distinct child pair $Y,Z$ in each parent, using
the same offsets everywhere. As in translated frames §2
choose an axis with $Y_\mu<Z_\mu$ in child coordinates,
interchanging the children if necessary. Write $Q_Y,Q_Z$
for the two twelve-row child maps. For the earlier child
let $g=\ell-1-z_\mu$ be the gap of a site of coordinate
$z_\mu$ within the child. Take $L_0$ the smallest ternary
power at least $\eta\ell$ and use the strips

$$
    L\le g<3L,\qquad L=L_0,3L_0,\ldots,\ell/3,\qquad
                           \tau=L/\ell .
$$

The remaining end $g<L_0$ will be included separately.
Let $Q_{Y,L}$ restrict just the input columns of $Q_Y$
to the strip. Then $\|Q_{Y,L}\|^2=2\tau$.

At any base origin average over the $p=(\ell/3)^3$
transverse shifts of translated slices §3, longitudinal
component zero and transverse components multiples of
three from zero to $\ell-3$. For each shift and parent
take the word in the upper path to $Z$ that crosses the
longitudinal coordinate of $Y$, selecting the last $L$
links of that length-$\ell$ edge. The total number of
words is

$$
                 M=p n^4=V/(2187\ell).
$$

The spacing separates all selected lines between shifts.
Parent interiors separate the segments within one shift.
The upper path to $Y$ does not use the selected edge,
and the lower paths in the strip and in $Z$ avoid the
selected links for all shifts by the common longitudinal
grid. Thus the disjointness, no shared plaquette and
exterior conditions of the sign bound hold, exactly
as in translated slices §3, also across the torus seam.
Its geometry uses only these grid facts. It does not
need $n^4\eta<1$ here. Each real entry $G_j$ of the
adjoint rotation of the designated word is bounded
by one and centered under Haar measure.

For this single entry of the upper transport, the
matrix multiplying $G_j$ in the pair plus its transpose,
before the common $1/81$, is

$$
          A_j=Q_{Y,L}^T U_j Q_Z+Q_Z^T U_j^T Q_{Y,L}.
$$

Here $U_j$ is a color matrix unit acting trivially on
spin, between the remaining exterior orthogonal matrices.
Thus $A_j$ has rank at most 24 and trace norm at most
$C\sqrt{\tau}$. For every permitted $F$ its real trace
$a_j(F)=\operatorname{Tr}(FA_j)$ satisfies

$$
 \begin{aligned}
 |a_j(F)|^2
 &\le4\operatorname{Tr}(F Q_{Y,L}^T Q_{Y,L})
                        \operatorname{Tr}(F Q_Z^T Q_Z)\\
 &\le96\tau\operatorname{Tr}(F Q_Z^T Q_Z).
 \end{aligned}                                                       \tag{2}
$$

Use Hilbert–Schmidt Cauchy with $F^{1/2}$ on the
two maps and $Q_{Y,L}Q_{Y,L}^T=2\tau\,1_{12}$.
For a quantity indexed by base origin let angle brackets
denote its average over the $V$ choices. Each of the
$p$ shifts just permutes that average. Each offset
has one of the 81 equally counted ways to be a finer
root after summing parents. Thus, for $F$ fixed across
origins but arbitrary on the given field,

$$
 \left\langle\frac1M\sum_{j\ {\rm words}}
                   \operatorname{Tr}(F Q_Z^T Q_Z)\right\rangle
     =\frac{\operatorname{Tr}(F\overline P_\ell)}{81n^4}
     \le12 X_\ell .                                                   \tag{3}
$$

## 3. Averaging with the same test subspace

The number $M$ is at most $V\eta/\beta$ and $L$ exceeds
$C\beta$. With $k_0$ of the sign trace bound,

$$
        \frac{k_0+r_b}{M}\le C\eta/\tau,\qquad
               \frac{V\eta}{\beta r_b}\ge b/(2\beta)
$$

eventually, since $a\le b$ and $V\eta/b\to\infty$.
Use (1) of that bound with $q=r_b$ in both signs at each
base origin. Before taking the supremum over $F$ bound
the trace by the sum of the nonnegative error there
and $\theta\sum_{j\ {\rm words}}a_j(F)^2$. Divide by
$M$, average over base origins and apply (2)–(3).
The supremum of the absolute averaged trace then obeys

$$
 \begin{aligned}
 \left\|
   \sup_F\left|\left\langle\frac1M
            \sum_{j\ {\rm words}}G_j a_j(F)\right\rangle\right|
                                              \right\|_{L^{r_b}}
 \le C\left(
       \theta\tau M_\ell+\sqrt{\frac{K\tau}{M}}
          +\frac{\eta}{\theta\tau}
          +\sqrt{\tau}\,e^{-b/(2\beta)}\right).
 \end{aligned}                                                       \tag{4}
$$

Indeed the two error suprema are already uniform in
$F$, so triangle inequality suffices on them. In the
penalty it is essential that one and the same $F$
is tested at every origin. No translation invariance
of the law is needed.

Take the infimum over deterministic $\theta>0$.
The first and third terms give $2\sqrt{\eta M_\ell}$.
Since $K=\exp(o(\log N))$ and $M\ge cN^3$, the other
terms sum to at most $C\eta$ even after summing the
$O(\log\beta)$ strips. The nine rotation entries only
cost a constant. The uniform shift average of the sum
is exactly the desired average in the original problem.
The normalization $M^{-1}$ already includes division
by the number of parents.

For $g<L_0$ use the full remaining transport without
centering. The squared map norm on the earlier side is
$L_0/\ell\le3\eta$. Thus (2) with this fraction and
Cauchy over origins and parents, using (3), bound the
end contribution by $C\sqrt{\eta X_\ell}$ pointwise.
Its moment is bounded by $C\sqrt{\eta M_\ell}$.
Restoring $1/81$, the twelve coordinates per parent
in the denominator and every unordered pair yields

$$
         M_a\le M_\ell+
              C\log\beta\,\sqrt{\eta M_\ell}+C\eta .                 \tag{5}
$$

## 4. Number of widths

Let $J$ be the smallest nonnegative integer with
$K/[12(32\cdot3^J)^4]\le\eta$. Then
$J\le C[\log\beta+\log(1+K)]$ and
$\log(32\cdot3^J)=o(\log N)$ in the nontrivial
range of §2. Hence $J\le i$ eventually, and all
steps above use precisely the indicated width range.
The elementary trace bound gives $M_{b/3^J}\le\eta$.
Completing the square in (5),

$$
     \sqrt{M_b}\le\sqrt{M_{b/3^J}}
                 + C J\sqrt\eta\log\beta .
$$

This proves (1), including the trivial remaining
range by increasing the constant.

[Exact checks](check_overlap_growing_trace_dec13.py)
test the trace variational bound, translated root count,
the strip factors, the squared trace and the iteration.
The averaged projection is taken before the eigenvalue
sum. A fixed origin needs a covariant test and a
translation-invariant probability for the expected
trace comparison. No massless inverse was integrated.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
