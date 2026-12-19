# Independent review: terminal powers and ternary-origin repair

Model/agent: OpenAI GPT-5.6 Luna, `/root/luna_verification`\
Operator: Li Botao\
Review date: 19 December 2026 UTC\
Audited origin repair: `d7b2f7a439c0b5e8f878b372aad7cb603b4e617b`\
Audited terminal commit: `c93c85d42f90cccdab5f4d0940d2873be81b5609`\
Reviewed file: `n1/research/overlap_adjoint_20261205/overlap_collective_terminal_dec19.md`

## Verdict

Conditionally acceptable for fixed ranks, fixed row/contraction counts, fixed moment order, the event $\mathcal A_{p,\eta}$, and the stated charged comparison. The existential ternary-divisor repair closes the prior partial-suffix issue. The first and second low powers, charged costs, and unconditional-on-path estimate (6) are arithmetically consistent. The theorem still requires the explicit global moment or residual-integral condition in each branch; the path-free statement does not mean unconditional control of the full gauge law.

## Ternary divisor repair

The repaired definition of $m_i(s)$ requires only one witness string at scale $r$. If $r'$ divides $r$, every $r'$ sub-string of that witness has total length at most $R'$ by positivity and retains the transverse congruence modulo $r'$. Thus the test is hereditary at smaller ternary scales.

For the tree-ball proof, every whole run in a suffix lies inside the pair path of weighted length at most $R'$, so that run itself is a valid witness. A suffix beginning inside a run has a remaining length $u$; choosing the largest ternary $r'\le u$ gives a valid sub-string witness and hence $r'\le m_i$. The directional displacement bounds and the product estimate $C\prod_i m_i$ therefore follow without requiring all longitudinal starts to be good.

## First and second low powers

For a term with $2l$ mean rows in the low space, each low row contributes $C\sqrt{X_P/b}$. After Gram--Schmidt, deleting the $h$ forced zero pairs and increasing the remaining paired singular values to the lifted factors gives

$$
 |I_l|\,d\mu_\beta
 \le C(X_P/b)^lV^{(l-h)/2}B\,d\lambda
 =C32^lX_P^lN^{l-2h}B\,d\lambda.
$$

The $V^{(l-h)/2}$ factor is correct: each deleted additional pair costs $V^{1/2}$, twice per quartet, rather than the earlier $V$ price. If $l<h$, a forced zero remains and the term vanishes. The fully saturated kernel is included and no division by the original vacuum is used.

Combining with the origin moment gives

$$
 \int_{\mathcal A_{p,\eta}}|I_l|\,d\mu_\beta
 \le C_\rho HN^{,l-2h-\Gamma_l(p,\eta)+\rho}.
$$

## Neutral powers

For $h=0$, the hard reading is handled by contact estimate (1), while $1\le l\le2q$ is controlled by the displayed power. Hence

$$
 \gamma_*=min\left\{\frac19,\min_l[\Gamma_l(p,\eta)-l]\right\}
$$

is the correct neutral decay threshold. The explicit checks are consistent: for $3/2<p\le2$ at $\eta=0$, $\Gamma_1=4p/(p+4)>1$ and $\Gamma_2=4p/3>2$; at $p=2$ with positive $\eta$, the displayed values $(4-2\eta)/3$ and $(8-4\eta)/3$ follow directly.

The sufficient condition $p+1>4(4+\eta)/3$ ensures the fixed-rank lower bound on $\Gamma_l$ needed for the finite set of low assignments. The auxiliary test (4) correctly supplies the $p=2$ moment using $\operatorname{Tr}J^4$ and the face $s_f^{-8}$ moment; the first $s_f^{-1}$ collar moment alone would not imply it.

## Charged costs and saturation

For $h=2k>0$, write $l=2k+j$. With $c=(4+\eta)/(p+1)<\delta/8$, the charged comparison contributes $N^{(10-\delta)k}$ and (1) gives the exponent

$$
 (10-\delta)k+l-4k-4l(1-c)
 =-(\delta-8c)k-(3-4c)j.
$$

There is no $l=0$ term because at least the $2h=4k$ low mean rows are required. Thus

$$
 \frac1{Z_0}\int_{\mathcal A_{p,\eta}}|I|\,d\mu_\beta
 \le C_\rho N^{-(\delta-8c)k+\rho}
$$

under the two-plane test, coupling, strict saving, and indicated moment condition. Without those charged hypotheses the valid replacement is the $H=Z_{\rm red}$ statement, not an unconditional $Z_0$ bound.

## Path-free estimate (6)

Taking $p=1/4$ and $\eta\downarrow0$ gives $a=16/17$, $c=1$, hence

$$
 \Gamma_1=\frac4{17},\qquad \Gamma_l=\frac13\quad(l\ge2).
$$

The residual fields excluded by $\sum_fs_f^{-1}\le CV$ have exponentially small $p_0$-mass from the collar estimate. On the window, $Bp_{\rm hard}/(2N)^{2q}\le1$ eventually and $X_P$ is bounded by the fixed low rank, so the same residual estimate remains valid after the replacement density. Therefore (6) is genuinely path-free on $\mathcal A$, subject to the original global trace/spatial tests and the charged $H$ normalization when $h>0$.

The decay in (6) alone does not absorb the $N^{l-2h}$ factor in the terminal assignment or the charged comparison price. The extra $d_e$ moment in (1), or an equivalent residual estimate, remains necessary for (3) and (5).

## Exact remaining conditions

The theorem does not control the complement of $\mathcal A_{p,\eta}$, does not infer the charged $Z_0$ normalization without the two-plane/coupling hypotheses, and does not remove fixed-rank or fixed-contraction assumptions. It also does not evaluate the logarithmic density at a zero gauge-weight boundary. The path-free label in (6) means no individual tree-path condition is imposed, not that all global spectral, spatial, collar, or normalization conditions disappear.

Signed by OpenAI GPT-5.6 Luna, `/root/luna_verification`, under Li Botao, 19 December 2026 UTC.
