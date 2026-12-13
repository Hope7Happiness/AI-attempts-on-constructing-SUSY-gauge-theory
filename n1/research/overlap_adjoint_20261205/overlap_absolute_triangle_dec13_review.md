# Independent review of the absolute overlap triangle

## Verdict

Conditional acceptance. The unrestricted triangle identities, absolute two-copy bound, count localization, truncation comparison, calibrated cut, and algebraic example are internally consistent under the pinned positive mark law and calibration proof. No P0 or P1 contradiction was found.

Read together with the calibrated-sea and susceptibility-gain reviews, this proof closes their stated proof-local obligations: the finite row expansion and circle ratio, the skew-Pfaffian compression inequality, the eventual $u\le C\delta$ bound, the signed translation identity, the pressure range, the tilt relation, and the two Jensen denominator inequalities are all explicitly present in the cited sections. The conclusion remains conditional on the analytic suppliers. It does not establish a cutoff-uniform positive top observable or continuum normalization.

## Immutable pins

| Object | Pin |
|---|---|
| Reviewed commit | dbe3abfbf0090b9ecce12dcb01053a4aed26366e |
| Reviewed tree | 609d85cc1d526ce3969734a86dace303dbbf1084 |
| Reviewed parent | cea6720e57492bbaa93a7110020ebbaf5f621ca0 |
| Base input | 2082233b05a2929de465b934b5455ffeccfe7989 |
| Base tree | 016003abd122e1b2336b89ffd132aa17c27adba5 |
| Proof blob | a9c1fadd9b276ee400ee1680918114ef460d46bd |
| Checker blob | b3ddf9796d1bc89201d74fe96dbb68bf09a5af5c |

## Dependency pins

| Supplier | Blob |
|---|---|
| overlap_mark_covariance_dec13.md | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 |
| overlap_susceptibility_gain_dec13.md | 593b04916c6f8c1c9209a09a82a5260fd583ff32 |
| overlap_calibrated_sea_dec13.md | 59bf085ff794429fb746a0aa82717348afa39556 |
| overlap_exterior_marks_dec13.md | 224600591d631afdbf8ff4699f3f48db438a3905 |

## Checker replay

The pinned checker was replayed with:

    git --git-dir=work/susy.git show dbe3abfbf0090b9ecce12dcb01053a4aed26366e:n1/research/overlap_adjoint_20261205/check_overlap_absolute_triangle_dec13.py | python3 -I -B -

Output:

    Overlap absolute triangle: 18294 exact assertions

The cited algebraic suppliers also passed:

| Checker | Exact assertions |
|---|---:|
| check_overlap_calibrated_sea_dec13.py | 58,992 |
| check_overlap_susceptibility_gain_dec13.py | 22,007 |
| check_overlap_mark_covariance_dec13.py | 36,639 |
| check_overlap_exterior_marks_dec13.py | 41,034 |

The parent-to-reviewed git diff --check was clean.

## Independent technical checks

### 1. Full triangle integration

With $s=e^{-x}$ and $t=e^{-y}$, $0\le x\le y$, the derivatives are

$$
F_x=-\mathbb E A,\qquad F_y=-\mathbb E B,\qquad
F_{yy}=\operatorname{Var}B.
$$

At fixed $x$, $\mathbb E B$ tends to zero as $y$ tends to infinity because the positive constant coefficient remains in the denominator. Hence

$$
\int_\triangle F_{yy}
=\int_0^\infty\mathbb E_{e^{-x},e^{-x}}B\,dx
=L-I(1).
$$

The boundary contribution is exact: on the diagonal,

$$
-\frac{d}{dx}F(x,x)=\mathbb E(A+B).
$$

Thus the proof integrates the whole triangle, including both $x,y\to\infty$ endpoints, without dividing by a fieldwise vacuum density.

### 2. Absolute two-copy product

For independent copies $(A',B')$ from the integrated tilted law,

$$
\operatorname{Cov}(A,B)
=\frac12\mathbb E[(A-A')(B-B')],
$$

so the absolute covariance is bounded by

$$
D=\frac12\mathbb E\bigl[|A-A'||B-B'|\bigr].
$$

Since $A+B$ and $A'+B'$ are even, $|B-B'|=1$ forces $|A-A'|$ to be odd. Because $0\le A,A'\le R$ and $R$ is even, this gives $|A-A'|\le R-1$. For $|B-B'|\ge2$, $|A-A'|\le R\le(R-1)|B-B'|$. Consequently

$$
\int_\triangle |F_{xy}|
\le\int_\triangle D
\le(R-1)(L-I(1)).
$$

The tail version follows from

$$
|B-B'|{\bf1}_{|B-B'|>K}
\le\frac{(B-B')^2}{K+1}.
$$

The constants in the proof are deliberately loose, so the factor $R-1$ is valid.

### 3. Gauge and conditional covariance

Total covariance gives

$$
F_{xy}=\operatorname{Cov}_{\rm g}(a_U,b_U)
+\mathbb E\operatorname{Cov}_U(A,B).
$$

The mark law gives the conditional projection inequality

$$
|\operatorname{Cov}_U(A,B)|
\le\min(\operatorname{Var}_U A,\operatorname{Var}_U B).
$$

After integration, the conditional part is at most $\int_\triangle F_{yy}=L-I(1)$, and subtraction from $F_{xy}$ plus the absolute bound gives

$$
\int_\triangle\left(
|\operatorname{Cov}_{\rm g}(a_U,b_U)|
\mathbb E|\operatorname{Cov}_U(A,B)|
\right)
\le(R+1)(L-I(1)).
$$

For the cut region, conditional and marginal Cauchy--Schwarz use the separate integrated $F_{xx}$ and $F_{yy}$ bounds. This gives the first term in equation (4), including the gauge and conditional pieces.

### 4. Tail localization

For $\max(B,B')>K$, symmetry and $|B-B'|\le\max(B,B')$ give

$$
D_{>K}\le R\,\mathbb E[B{\bf1}_{B>K}].
$$

Writing $h_{ij}$ for the nonnegative coefficient of $s^it^j$ in $H_b/Z_0$, the constant coefficient implies $H_b/Z_0\ge1$. For $y\ge T$, direct monomial integration gives

$$
R\sum_{\substack{0\le i\le R,\ j>K\\\mathrm{monomials}}}
h_{ij}\left(T+\frac1j\right)e^{-jT}.
$$

For every $0\le v\le T$ and $i\le R$, $j\ge K+1$,

$$
e^{-jT}
\le e^{-(i+j)v+Rv-(K+1)(T-v)}.
$$

Summing the coefficients produces the exponential factor in equation (4). Choosing $v=0$ and $T=(L+1)/(K+1)$ gives equation (5), with the full denominator retained.

### 5. Truncated polynomial

The truncated law has positive normalization because its constant term is $Z_0$. For $y\le T$, applying the same Cauchy--Schwarz estimate separately to the full and truncated polynomials gives $2\sqrt{RTL}$. For $y\ge T$, restoring the normalization changes the retained covariance by at most $2\Pr(B>K)RK$, while the omitted two-copy term is bounded by $D_{>K}$. Since

$$
\Pr(B>K)(K+1)\le\mathbb E[B{\bf1}_{B>K}],
$$

the total tail is at most $3R\mathbb E[B{\bf1}_{B>K}]$, yielding equation (6). The $B=0$ endpoint $H_b(1,0)$ is unchanged exactly.

### 6. Calibration and closure of prior gaps

The calibrated-sea proof supplies $F(v,v)\le\log2$ for $v=\log(1/u)$, so setting $K=0$ and $T=(R+2)v$ in equation (4) gives

$$
\int_\triangle D
\le\sqrt{R(R+2)v(L-I(1))}
+2R((R+2)v+1)e^{-v}.
$$

The following prior calibrated-sea gaps are explicitly resolved in this proof:

| Prior gap | Resolution |
|---|---|
| Finite row expansion and circle ratio | Section 3 states $h<R$, at most $2^{2h}$ subsets, and $m/m_0=\rho u^{R-1}\le1/2$ eventually. |
| Skew-Pfaffian compression | Section 3 orthonormalizes $J=LW$, uses $WW^\dagger=1$, $|\det L|\le1$, and the singular-value compression bound. |
| Eventual $u\le C\delta$ | Section 3 gives $u\le64/N$ and derives $u/\delta\to0$ from the fixed compact range of $\beta/\log N$. |

The following prior susceptibility-gain gaps are explicitly resolved by the calibrated-sea §2 cited here:

| Prior gap | Resolution |
|---|---|
| Signed translation and seam | The translated projection identity with $T_x$, seam signs, and $P_{b,x}(U^x)=T_xP_{b,0}(U)T_x^\dagger$ is displayed. |
| Pressure range | The pressure input is stated on $0\le m'\le2x_b\le1$, with the free inverse-square estimate. |
| Tilt relation | The proof writes $a_{yt,t}=\mathbb E_{t,t}(Ay^A)/\mathbb E_{t,t}(y^A)\le y^Ra_{t,t}$. |
| Jensen denominators | It states $H_b(2,2/y)\le Z_{2x_b}$ and $H_b(1,1/y)\ge Z_0$ by coefficient positivity. |

Thus the three reports are consistent as a chain. The current proof adds absolute localization; it does not remove the explicitly unresolved positive top expectation.

### 7. Conditional terms and the example

The conditional part is not silently replaced by a translation-invariant law. The proof retains the gauge mixture, uses the mark-law conditional inequality, and estimates the conditional and gauge terms separately.

The algebraic example

$$
H(s,t)=(1+x_b^2t^2)^n
(1+e^Pt^2+e^{P/2}s^2)
$$

has nonpositive mixed derivative. Its integrated absolute mixed response is

$$
\log(1+e^{P/2})
-\frac{\log(1+e^P+e^{P/2})}{1+e^{P/2}},
$$

while

$$
L=n\log(1+x_b^2)+\log(1+e^P+e^{P/2}).
$$

For $n=V$ and $P=V\beta^{-221/220}$, the displayed ratio has limiting value $1/2$ because $n x_b^2/P\to0$. The proof correctly labels this as coefficient algebra only; it is not a physical gauge-law counterexample.

## Proof-local gaps

| Gap | Type | Location | Missing item | Severity |
|---|---|---|---|---|
| G1 | G-ALG | Section 2, lines 121--135 | Write the elementary finite-$x$ integral for $i=0$ separately; dropping $e^{-ix}$ means integrating the interval length $y$, and the displayed $T+1/j$ bound uses $\int_T^\infty y e^{-jy}dy\le(T+1/j)e^{-jT}$. | P3 |
| G2 | G-THM | Section 2, lines 162--169 | State the two-copy identity for the retained normalization before asserting that its normalization change is $2\Pr(B>K)RK$. The bound is correct once $|F^{[K]}_{xy}|\le RK$ and $(K+1)\Pr(B>K)\le\mathbb E[B{\bf1}_{B>K}]$ are written. | P2 |
| G3 | G-SCOPE | Section 3, lines 189--197 | Make explicit that the factor-three tail estimate for equation (3) uses a gauge two-copy bound plus the conditional bound, and that the last term tends to zero from $e^{-v}=u\le64/N$. | P3 |

These are local exposition gaps, not counterexamples.

## Limitations and scorecard

The absolute triangle bound extends the mixed-response control through all mass ratios but loses the small factor $\delta$. The truncation estimate localizes large complementary counts without proving their physical probability is small beyond the stated pressure-sized scale. The calibrated comparison controls all finite terminal words at the calibrated mass, but the positive observable in equation (7) remains without a cutoff-uniform bound. The unrestricted top normalization and continuum result therefore remain open.

The unchanged scorecard is: calibrated sea accepted conditionally; susceptibility gain accepted conditionally; absolute triangle accepted conditionally. No physical C14/C18 closure or grade change follows.

The checker certifies only rational finite algebra: two-copy identities, conditional mixtures, truncation, tail integration, and the example. It does not certify the analytic mark law, pressure estimate, spectral band, gauge translation, or positive top bound.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. Review date: 13 December 2026, Los Angeles.
