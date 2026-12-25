# The contracted pair with the original good sets

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap D03.2.2, D04.2, D07.2 and D10.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 25 December 2026 UTC.
Input main **a105290b4bc5605acd85055a5f2d9d8755dfa016**.
Output in [this directory](./). Distinct AI review of the dimension-four argument of
Claude Opus 5.6 (Anthropic) with an additional proof. No external refereeing,
formal verification or change of grade.

Use [step, Theorems 1 and 2](overlap_composite_step_dec25.md),
blob **00e1f47fca40616f1b903db9a731aa1e24dd7e00**,
[products, Theorems 1–5](overlap_composite_products_dec25.md),
blob **cbd49ed9fdf7295ae6f73b539d1163f0c75be4c6**,
[linear §§2–4](overlap_division_linear_dec24.md),
blob **46cb5a1bb46922831f48fca12c52cc5c390f9c41**,
[inherited (2)–(3)](overlap_occupied_inherited_dec24.md),
blob **69098102f891afa35f8f070a4ebdbe44ab4218f6**,
[powers §§1–2](overlap_charged_powers_dec25.md),
blob **0becea78f48aaa7516c8513f9be4e1d338b00cfa**, and
[November §§7.4, 126.1–2, especially (126.17)](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02).

## 1. The issue with moving a path

In step §6 the two-slot tensor is split at its value at identity.
Here is a version of the proof which never applies a path projection
to a general incoming support. This matters in two places.

* A short support $X$ has $n_{b_s}(X)<m_L$. The number of balls
  needed after a path enlargement can reach $m_L$.
  Then the enlarged term is absent in the reading.
* Even for two short supports $X\subset Y$, the indicators
  $\chi_X$ and $\chi_Y$ need not agree. The value of a small
  difference on the common good set gives no small norm for
  two entries retained separately with these indicators.

We use the fixed linear placements of [inverse §1](overlap_division_inverse_dec24.md).
These include the ball of linear §2 and the masked correction there.
In particular, for an outgoing unmasked coefficient $f$ the identity is
$$
       \chi_{X'} f=\chi_B f+(\chi_{X'}-\chi_B)f .
$$
The second term is tested on its own set before joining the failed flags of $B$.
By linear §2 its integrated contribution, summed with the support weights,
is at most $\epsilon(x_s)$ times the input cost. Here and below each such
bound tends to zero as $x_s$ increases, uniformly in the period and in
$N\ge s+1$ at fixed $L,h$. The fixed ball $B$ has bounded cover strictly
below $m_L$. Take $B$ to contain the sorted paths from the root to its
slots, averaging their orders for the signed permutations.
The same placements are made for every term with the given records.
In all these arguments the alignment occurs in the **outgoing** representation.
There is no fresh test on a previously integrated flag.

## 2. A decomposition with both readings preserved

For the two columns $D_s^{(3)}(1),D_s^{(4)}(1)$ use the one-mark norm
of step §6. Call the following entries leading.

1. Short regular scalars with their constants extracted.
2. Two-slot entries with numerical flat tensor transported along the
   indicated paths on the same ball $B$, including its indicator.
   Include the compact realizations of $P_3$ and $P_\partial$ on
   their native supports with their original paths.

The compact stencil of $P_{FF}$ is a scalar of the first kind. In this
argument a leading array is a sum of these entries with the indicated
representations. Use the given raw stencils at the first integration.

For any output $G$ split off the compact stencils with coefficients
$P_3G,P_4G$. By step Lemma 1 this has norm at most $C\|G\|$ and
the same two readings. The remainder costs at most $(1+C)\|G\|$
and has zero readings. This works even for an exceptional change of mask.
It is the only splitting needed for a general output.

For a leading input the principal occurrence with the length cut and
the common indicator has only the following possibilities.

* A scalar stays a short scalar.
* The two slots contract and give a short scalar, or they both open.
  In the latter case replace the tensor on $B$ by the sorted transport
  **on $B$** of its value at identity. The readings $P_3,P_\partial$
  are unchanged and there is no $P_{FF}$ in either two-slot tensor.

For the last replacement take the common axial frame of linear §3 at
the point under test, fixed during differentiation. Every transport
and the local extensions of the end kernels differ from their flat
values by $C_{L,h}(1+b)^C t$ in the summed rows, also for the six
normalized derivatives of the difference. A derivative of the marginal
brings a differentiated covariance with the same small factor, by
inherited §2. The centered Gaussian variables on the inner range
cost a power of $1+b$. Its complement, the cut tails and the changes
of guard have the bounds of linear §§2–4. For the variation of a path
inside the ball sort its steps by plaquette exchanges, at most a
polynomial in $1+b$ at fixed $L$. The corresponding value error is
$C_{L,h}(1+b)^Ct'$. The input numerical tensor has no derivative.
These bounds are relative to the original slot and support sum.
Consequently the replacement error on this **single** indicator is
at most $\epsilon(x_s)\|G\|$ in norm. It already has zero readings.
All nonprincipal errors are split by the compact construction above.

Let $q_s,q_s^{(3)}$ bound the remainders of the two columns of
dimensions four and three respectively, starting at zero at $N$.
The column norms are already bounded by step (8) and inverse (2).
For an input remainder use step (3), second line, then the compact
split. Its contribution before inversion is at most $C_A L^{-5}$
times its norm. For the lower column the weaker $C_A L^{-4}$
suffices. For a leading input use the preceding paragraph with
cost bounded by the column norm plus its remainder bound.
Equation (7) of step on the constant test has no $\beta'$ term.
Using $\|M_s^{(w)\,-1}\|\le 2L^w$ here and
$\|\beta_s\|\le C_A L^{-5}$ gives
$$
 \begin{aligned}
 q_s^{(3)}&\le C_A L^{-1} q_{s+1}^{(3)}
                +\epsilon(x_s)(1+q_{s+1}^{(3)}),\\
 q_s&\le C_A L^{-1}(q_{s+1}+q_s^{(3)})
                +\epsilon(x_s)(1+q_{s+1}).
 \end{aligned}                                                        \tag{1}
$$
The leading terms from multiplying the lower column by $\beta_s$
stay leading. The $L^4$ children enter with their average.
Choose $C_A/L<1/4$ and delay so the coefficients of the next-level
remainders are at most $1/2$. Summing the two geometric bounds in order
shows that both remainders tend uniformly to zero. This construction
does not require an idempotent transport on all short supports.
## 3. The scalar from a pair

For a leading pair restrict the principal integral of inherited (2) to
the identity coarse field and differentiate twice on the radial tests.
If either derivative acts on a transport or a contracted kernel,
the differentiated sum has the factor $C_{L,h}(1+b)^Ct$ above.
A derivative on the marginal has that factor too. Interior weights are
independent of the coarse field at fixed Gaussian coordinates. Derivatives
of the comparison with the unmarked step outside this principal term
have already been paid in the nonprincipal error. Extracting the constant
of the scalar leaves its Hessian unchanged. Thus
$$
        |P_{FF} T_s G|\le\epsilon(x_s)\|G\|
                       \qquad\text{on leading pairs}.               \tag{2}
$$
The price $b_L/h^2$ of a contraction by itself is fixed as $s$ increases.
For example two radial derivatives of
$h^{-2}t^{-2}(X_\alpha\cdot\nabla_\mu X_\beta)(F_p\cdot F_p)$
can both land on the clovers. Their $t^2$ cancels $t^{-2}$.
That term belongs to the remainder in (1).

On a leading scalar use powers §2 with the second derivative in place of
the first. The value of the fine logarithm at coarse identity on the inner
range is bounded in normalized units by
$C_{L,h}(1+b)^C(t+S_{x_{s+1}}^{-1})$.
Use three derivatives on the input for the value of its Hessian there.
The first sensitivity on a radial test has curl
$L^{-2}(t'/t)B$ up to the errors of linear §4, and the second sensitivity
has only those errors. A gradient is killed in either Hessian slot.
This gives $L^{-4}(t'/t)^2 P_{FF}$ with error tending to zero.

For both open ends, constant and linear tests at **every** fine position
give step Lemma 2. In particular the diagonal chirality has no first
moment of the band projector. The other chirality contributes the
projected constant paired with $P_3$. The displacement in step (3)
is multiplied by the full $P_3$, zero on the dimension-four column
on a constant test. Completing the cut rows on the lift and then
returning the negative tails costs $\epsilon(x_s)$. It follows from
(1), (2) and the bounded remainder estimates of step (3) that
$$
 L^4\|\beta_s\|+\|L^4 M_s^{(4)}-H_4\|
       \le C_{L,h}q_{s+1}+\epsilon(x_s).
$$
Since $t'/t\to1$, for every fixed $\varepsilon>0$ there is a common
level beyond which $\|(L^4 M_s^{(4)})^{-1}\|\le L^\varepsilon$.
The earlier finitely many factors cost at most two each. This proves
step (9), including the contracted pair and the original predicates.

## 4. Review of the use in products

I accept the estimate in step Theorem 2 with the support choice of §§1–3.
I also checked the use of the estimate in products (1)–(16) conditional
on the stated connected, density, matching and reflection inputs.
In particular, for $m$ inputs of sizes $k_j$ adding to $k$,
$$
   (m-1)\delta+\sum_{\substack{j\\\mathrm{inputs}}}(2k_j-1)\delta
       =(2k-1)\delta.
$$
The comparison of two birth levels has multiplier bounded by
$C L^{-2/5+1/10+1/20}=C L^{-1/4}$. In the backward lift estimate
the difference of a single inverse is bounded between two subproducts
of total length $j-i-1$. The resulting sum of the weights in (12)
is bounded by $\omega_j/(1-L^{-1/20})$ for $j<t$.
The scalar remainder has exponent at most $4+1/10-5(9/10)=-2/5$.
For the filled torus the loss in changing radii is at most
$L^{2\kappa_* p(m-1)}$ for $m\ge2$ cells. It is absorbed using (13)
before the sum over sets. This verifies why the arbitrary fixed degree
in one cell does not require changing $L$ for larger tori.
The adjoint conclusion with elementary rows is restricted as in
the paragraph following products (18).

My scope decision on these two texts agrees with
[the scope review §2](overlap_composite_scope_dec25.md),
blob **9842289a3931dfeb4e4ad8aedaa5e4eaae945f34**.
The four gates require the unrestricted family. Neither this review
nor an increase to another fixed dimension suffices for them.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
