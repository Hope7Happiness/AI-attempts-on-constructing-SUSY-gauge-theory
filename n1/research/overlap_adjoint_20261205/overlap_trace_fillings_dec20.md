# Local action moments in the complete transported source integral

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14, C18 and E07 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **b15f5ac0f49251a24e19824042bd3b2dc19fc424**.

Use the original $N=32b$, $b=3^i\ge3$, $V=N^4$ and
$0\le\beta\le N$. Consider two choices of matrix $A$,
nonnegative density and probability.
For the thermal vacuum use $A=D_m$, $0\le m\le1$,
$p_m$ and $\mathbb E_m$ of [local action §3](overlap_local_action_dec20.md).
For the massless terminal reading use $A=D+tP$, $T_b$
and $\mathbb E_{\rm top}$ of
[terminal response (1)–(6)](overlap_terminal_response_dec20.md)
at **03babc53438cb1b01930e6be92f3593a027fb6df**.
Keep the transported projection inside the varied operator,
the original Majorana power, the spin signs and the
unmodified gauge factors. Write $p$ for the chosen density
and $\mathbb E$ for the corresponding probability.
On $p>0$ put
$$
     M=A^{-1},\qquad W=1+V^{-1}\|M\|_{\rm HS}^2,\qquad
     B=1+\beta,\qquad T_0=1+\log(2+\beta).
$$
The top law does not exclude massless zero modes of $D$.

## 1. All fixed powers

For the original action decrease $\Delta_f$ in any fixed
radius $R$ of [local action (1)](overlap_local_action_dec20.md),
and any fixed $a>0$, we have
$$
 \boxed{\displaystyle
   \mathbb E\left[\frac1V
     \sum_{\substack{f\\\mathrm{faces}}}
         \left(\frac{\Delta_f}{(1+\log W)^2}\right)^a\right]
                               \le C_{R,a} T_0^a .}                 \tag{1}
$$
In particular all these powers of $\Delta_f$ cost at most
$C_{R,a,L}B^a$ on the restriction
$$
                  1+\log W\le L\sqrt{B/T_0} .                      \tag{2}
$$
Here and below a restriction means multiplication by the
indicator inside the original integral. There is no
division by the probability of (2).

## 2. A local logarithmic determinant bound

Let $\mathcal M$ be any one of the masks $M_f$ at this
fixed radius. Write $B_e$ for the exponential endpoint
multiplier in terminal response (5). For the vacuum
interpret $n_e=0$. For the top density use the original
path descendant count $n_e$ of response (4). Define
$$
 L_e=1+\|B_e M\|_{\rm HS}^2+\frac{n_e}{N^2V}\|M\|^2,\qquad
 L_f'=1+\sum_{\substack{e\in M_f\\\mathrm{mask\ links}}}L_e .
$$
For both choices, response (4)–(5) give pointwise
$$
        \frac1V\sum_{\substack{f\\\mathrm{faces}}}L_f'\le C_R W .
                                                                    \tag{3}
$$
In the top case the sum of the last terms over all links is
at most $4b\|M\|^2/N^2\le C\|M\|_{\rm HS}^2$.
Each link enters only a bounded number of the masks.

Take any of the complex rays on $\mathcal M$ of
[local fillings §1](overlap_local_fillings_dec20.md)
at **0b888c9665fd4f46733626556989c255e3ccf926**, with raw link
generators of norm at most $1/55$ and $|z|\le3/2$.
In the top case use $Q(z)^T$ for the continued transpose.
The normalized determinant equals one at zero and
$$
 \boxed{\displaystyle
      \log|\det(A(z)M)|
                          \le C_R(1+\log L_f')^2 .}                 \tag{4}
$$

For the fine part, consider the two resolvents in
the contour difference for $D(z)-D$ or $D_m(z)-D_m$.
On the enlarged contour neighborhood of local comparison
(2)–(3) the changed resolvent on the left is bounded
in norm. For the input resolvent on the right, with
$P_e$ the projection on the endpoints of the changed
stencil, one has
$$
    \|P_e(\zeta-H)^{-1}M\|
          \le C\|B_e M\|_{\rm HS}.
$$
Indeed $P_e(\zeta-H)^{-1}B_e^{-1}$ is uniformly bounded
by the conjugation in terminal response §2, decreasing
the exponential rate if needed. The stencil difference
is a sum of bounded pieces supported on these endpoints.
The integrand after right multiplication by $M$ therefore
has norm at most $C_R\sqrt{L_f'}$ and rank at most
$24|\mathcal M|$. The same holds on a fixed complex
neighborhood of the contour. Use the edge subdivision
and positive Gauss quadrature of
[local comparison (3)](overlap_collar_comparison_dec19.md).
With $j$ nodes on each subinterval it gives a rank
$\le C_R j$ approximation of error
$C_R 2^{-j}\sqrt{L_f'}$. This step uses the localized
analytic norm for the error, not the global norm of $M$.

In the top case each path crosses at most $|\mathcal M|$
changed links and crosses each at most once. Each changed
complex adjoint hop is bounded in norm by $e^{3/55}$.
The difference $Q(z)-Q$ has nonzero site columns only
among the descendants of $\mathcal M$. Consequently
$$
 \begin{aligned}
 \|Q(z)-Q\|_{\rm HS}
 &\le C_R\left(\sum_{\substack{e\in\mathcal M\\\mathrm{mask\ links}}}
                                            n_e/V\right)^{1/2},\\
 t\|(Q(z)^TQ(z)-P)M\|&\le C_R\sqrt{L_f'} .
 \end{aligned}
$$
Here $t\le C/N$, $\|Q(z)\|\le C_R$ and transpose preserves
operator norm. This additional perturbation has rank
at most $2r$ where $r=12\cdot32^4$ is fixed. The singular
values of $(A(z)-A)M$ in decreasing order therefore cost
$C_R\sqrt{L_f'}\exp[-c_R(j-1)]$ in slot $j$. Sum the logs
of one plus these bounds as in local fillings (2) to
obtain (4). All constants allow the original full terminal
dimension. The comparison uses no inverse of an image
operator.

## 3. Exterior integration and averaging

Let $J_f=\max_{g:\,\partial g\cap M_f\ne\varnothing}s_g^{-1}$
over the faces incident on the mask. The minimizer of
$S_{M_f}$ in the $1/58$ chart has margin at least
$c_R/(B+J_f)$ on these faces, by
[junctions (3)](overlap_collar_junctions_dec19.md) and
comparison to the input. For the same unchanged exterior
write
$$
               I_f=\int p(Y)e^{-S_{M_f}(Y)}\,dY_{M_f}
$$
with probability Haar on the mask. At every input of
positive density the pointwise ray argument of
[local fillings (4)](overlap_local_fillings_dec20.md)
and (4) here give
$$
 p(U)e^{-L_{M_f}^*(U)}
    \le I_f\exp\{C_R(1+\log L_f')^2[1+\log(B+J_f)]\}.               \tag{5}
$$
Indeed take the final real interval and endpoint balls
of radius $c'_R/[(1+\beta)(B+J_f)^2]$. The determinant
inside (4) equals one at zero, and its absolute square
root on the real support interval is the ratio of the
chosen densities. The constant $c_b^{r/2}$ cancels.
The interval estimate uses only its analytic determinant,
including possible real zeros. Haar Jacobians, endpoint
volumes and the gauge action change cost no more than
the stated exponent. In particular no estimate for
$L_f'$ at any endpoint is needed.

For the positive part
$$
       Z_f=\big(\Delta_f-
            C_R(1+\log L_f')^2[1+\log(B+J_f)]\big)_+
$$
one thus has $\mathbb E e^{Z_f}\le2$. To check it, bound
the positive-part exponential by one plus the exponential
without positive part. After (5) the incident density
in the second integral is at most $I_f$. Integration
over the mask with unit Haar mass and over its true
exterior gives the same normalization once.

In spatial mean, $(1+\log L_f')/(1+\log W)$ has all
positive moments bounded uniformly. Indeed it is at most
$1+\log^+(L_f'/W)$ and (3) bounds the spatial mean of
$L_f'/W$. For every fixed $l>0$, $(\log^+ x)^l\le C_l x$.
Also $1+\log(B+J_f)\le C T_0+\log(1+J_f)$, and the
spatial and probability mean of $J_f$ is bounded by
[collar force (2)](overlap_collar_force_dec20.md)
at **63b3b045b3248a53ca1dfe60646dd2ca7062c6cd** and bounded incidence,
including the central cap. Apply Cauchy–Schwarz to the
two logarithmic factors after raising to power $a$.
The $Z_f$ contribution has all moments bounded. This
proves (1).

## 4. First absolute force on the selected faces

Use $A_e$ for the magnitude of the **sum** of the six
collar derivatives and $J_e$ for the largest incident
inverse margin as in collar force §1. This $A_e$ is a
scalar, distinct from the matrix $A$. Take
$\beta\ge1$ and $g^2=4/\beta$. Fix the selection rule of
[simultaneous pieces §1](overlap_collar_pieces_dec20.md)
and use $\mathcal R_e$ of collar force §4, meaning that
the realizing face of $J_e$ is removed by the specified
round. With the joint link average of collar force §1,
put
$$
             H=1+(T_0/B)(1+\log W)^2 .
$$
Then the following holds on the whole chosen law:
$$
 \boxed{\displaystyle
      g^2\left\langle \mathbf1_{\mathcal R_e}
                                 \frac{A_e}{H^2}\right\rangle
                \le C B^{-1/12} T_0^{13/6}.}                         \tag{6}
$$
In particular one may **omit** $H^{-2}$ on (2) for
a fixed factor $(1+L^2)^2$ in the bound. There is then
no inverse-margin weight on the test rows.

In fact (1) implies that the spatial and gauge mean
of $(\Delta_f/H)^{28}$ is at most $C B^{28}$ because
$H\ge(T_0/B)(1+\log W)^2$. In (5) of collar force, take
$R$ sufficiently large for the fixed selection parameters.
The realizing face $f$ occurs for at most four links.
Thus
$$
 \left\langle\mathbf1_{\mathcal R_e}(J_e/H)^{28}\right\rangle
                     \le C B^{28}.
$$
On the central cap the first moment of $A_e$ costs
$C B^{-1/2}$. Else use $A_e\le C J_e^2$ and the
probability of $\mathcal C_e$ from collar force (2).
Hölder gives, including $g^2$,
$$
       C B^{-3/2}
        +C B^{-1} B^2(B^{-7/6}T_0^{7/3})^{13/14}
               \le C' B^{-1/12}T_0^{13/6}.
$$
For any prescribed power strictly below $1/6$ in place of
$1/12$, increase 28 sufficiently and allow $T_0^{7/3}$ on
the right. In the ordinary vacuum (2) holds automatically
if $m>0$ and $1+\log(1+12/m^2)\le L\sqrt{B/T_0}$.
Indeed $\|D_m^{-1}\|\le1/m$ on $12V$ complex slots gives
$W\le1+12/m^2$.

## 5. All faces including the residual list

For every fixed $1/3<\rho\le1$ there is $\epsilon>0$ with
$$
 \boxed{\displaystyle
 \left\langle\frac{J_e^{-\rho} A_e}{1+\log W}\right\rangle
                            \le C_\rho B^{-\epsilon}.}              \tag{7}
$$
Use (1) and repeat collar force §3 with $q=1$ and
arbitrarily large $p$ in the moment of
$\Delta_f/(1+\log W)^2$. On the central cap and the
part $A_e\le C_1 B$ the old proof gives
$C[B^{-1/2}+B^{-1/6-\rho/2}T_0^{7/3}]$. On the remaining
collar the pointwise bound (1) of that calculation gives
the product of $C J_e^{3/2-\rho}$ and
$\sqrt{\Delta_f}/(1+\log W)$. Hölder gives
$$
       C_{p,\rho} T_0^{1/2+7/3}
                B^{3/2-\rho-(7/6)(1-1/(2p))}
$$
for sufficiently large fixed $p$ such that
$(3/2-\rho)/(1-1/(2p))<7/6$. The exponent is then
negative, proving (7) by decreasing $\epsilon$ to
absorb the logarithms. In particular this holds without
the log weight on any fixed upper bound for $W$ in
the original measure.

The force of [the original Ward identity (3)](ward20_current_and_defect.md)
is the sum of two link terms with a unitary transport
and a factor $g^2/2$. Each link occurs twice. Thus (6)
controls the first absolute pairing after restricting
each term separately as specified. In the top case
any bounded terminal coefficient can be inserted in the
unnormalized integral, at cost $C_r$ and with denominator
$\int T_b\,d\mu_\beta$, using the pointwise domination of
[the complete terminal algebra](terminal_normalization_equivalence.md).
For the derivatives of those coefficients, on (2) the
first estimate in [terminal response (2)](overlap_terminal_response_dec20.md)
is bounded by $C N^{-2}\exp[(L/2)\sqrt{B/T_0}]$, which
tends to zero for $\beta/\log N$ in a fixed compact
positive interval. The derivative of the full density
also has the separate term from the second estimate
there.

The unweighted trace tail, force on unremoved faces,
normalization by $Z_0$ of all terminal coefficients
and the physical sums with growing scale factors
remain open. No claim that the restriction (2) has
large probability is made. The
[exact checks](check_overlap_trace_fillings_dec20.py)
test the localized costs, moment powers, and the
matrix rank of the continued terminal variation.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
