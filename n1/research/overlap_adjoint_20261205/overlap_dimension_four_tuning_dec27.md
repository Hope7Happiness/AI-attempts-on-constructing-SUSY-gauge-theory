# Recovering the field coefficients with all pair cutoffs at one radius

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E13.2, E12.2 and E16.2.
Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
Input **564a8be933111efec1b982c7d5bea5c4a016a37f**.

Use the [November manuscript](https://github.com/yang-mills-group/OpenAI-informal-20261115/tree/6ca21d98b4022263fd7f2a3de5b5913b8495ee02),
PDF blob **693327be07b624cd7c98344da10f6c6bab533fbb**.
Assume the November estimates of §§7–16 and 118–120 used
in the common schedule, in particular Proposition 118.6
and Lemma 118.7 on pp. 954–955, and the cited adjoint
inputs. Use the massless SU(2) adjoint Majorana overlap,
periodic fundamental links, antiperiodic spin in all four
directions, zero angle with trivial imposed center, all
saturated terms and the original single vacuum denominator.
Take the cutoff limit at fixed period before the selected
period limit at the same physical scale.

* [Common §§1–2 and (1)–(3)](overlap_schedule_common_dec26.md)
  **c07cdcd69795530093b3566ba10ce8640ca61923**.
* [Step (1)–(4)](overlap_schedule_step_dec26.md)
  **6733e4b85872a5f19ef58c725d7b51242c4d2bd8**.
* [Columns §§1–4, (1)–(8)](overlap_schedule_columns_dec26.md)
  **0af3494e8e99bbc22130965f8848da43fbe0af50**.
* [Products §§1–5, (1)–(12)](overlap_schedule_products_dec26.md)
  **6e9b4c707fe61b3e652d119cd70eb058fc749b41**.
* [Translations §§1–4, (1)–(6)](overlap_schedule_translations_dec26.md)
  **5f988c639db34254db83b538ce41e709b3d2a66e**.
* [Limits §§1–4, (1)–(8)](overlap_schedule_limits_dec26.md)
  **6cb1cb6755310124994ad9b99596bf95b2c66336**.
* [Separation (1)–(6)](overlap_dimension_four_separation_dec27.md)
  **cacbe29b11589ba46b46b6a466c998cac785a9ef**.
* [Packing (1)–(5)](overlap_dimension_four_packing_dec27.md)
  **b0c7ae6605ab2910323cfb94ea11509d58cb1a3a**.
* [Return §1, (1)](overlap_full_action_return_dec26.md)
  **b6feb990635d49475411435d7399f062e56ea721**.
* [Breaking (1)](overlap_schedule_breaking_dec26.md)
  **0992360b2935d173f30409d694a615f25f76e188**.
* [Field equations §4, paragraph after (15b)](overlap_schedule_field_equations_dec26.md)
  **674823e519b703f01a1f50f78ac91f3258a65b38**.
* [Derivatives (7)–(8)](overlap_schedule_derivatives_dec26.md)
  **fbdcb76d2c635202ced943ba9b9ca62f88abf29e**.

## 1. The two inputs to a coarse step

Take the group and the radius $a_q$ of Packing. Write
$M=M_{0,q}$ and $w_I$ as in Products (2). Use all the
independent columns $V_w$ before the choice of a
complement as permitted in Field equations after (15b).
Thus every column used below has its own *single*
prescription of Products (3), including its signed
profile and numerical terms. This use of the larger
list does not separately identify an independently
fitted column with the derivative of a lower field.
Derivatives (8) can be used on the original input by
acting on its test first.

Use $G_s,W_s$ for Products, and $G'_q,U_q$ for the
regrouped expression of Packing §4, including the
prescribed singletons. At levels $s<q$ integrate
$G'_q$ by the **same** actual unmarked step, with
arrays $G'_s$ and extracted numbers $W'_s$. This
is just the polynomial identity (5) of Products
without yet adding any new numbers. Put
$\Delta G_s=G'_s-G_s$ and likewise for the extracted
scalar below $q$. At a singleton one has
$\Delta G_s=0$ and $\Delta W_s=0$ for $s<q$,
and $\Delta G_q=0$. There is no pair multiplier,
and the scalar (2) of Separation is outside the
nonscalar recursion.

**Proposition.** One can choose the field coefficients
$u_{q,I}^{w,\alpha}$ in (5) of Packing independently of
the profiles, other groups and all labels outside $I$,
with that bound and with the following estimates at
every root, for every sufficiently small $\epsilon>0$:
$$
 \begin{aligned}
 |\Delta G_s(I)| &\le C_{\epsilon,I}
          M_{0,s}^{w_I-4+\epsilon} M_{s,q}^{-1/8}
                                 && (0\le s\le q),\\
 |\Delta W_s(I)| &\le C_{\epsilon,I}
          M_{0,s}^{w_I-4+\epsilon} M_{s,q}^{-1/8}
                                 && (0\le s<q).
 \end{aligned}                                                       \tag{1}
$$
The constants are uniform in period and sufficiently
fine depth, with the onset for $q$ allowed to depend
on the fixed labels. Keep the power $-1/8$ at every
subset. One may use an additional fixed output cover
reserve in (1), as in Limits §3. The test norm uses
$\rho_s$ with a sufficiently high fixed profile order
per position, including the orders of Separation
and Packing. This is an estimate on the arrays. No
limit of the physical volume is used here.

## 2. The linear freedom at the separation scale

For $|I|\ge2$ take the fixed reference $r_I$ of Products
(2) and the diagonal lift $\mathcal D_s$ of Columns §4
through $\bar w=w_I$. If $\bar w$ is below $w_0$, the
least positive weight of its parity, use the zero space.
For a vector $v$ of coefficients in the units of this
lift there is a unique one-block insertion giving
$\mathcal D_q v$ as its nonscalar array at $q$.
Its physical coefficients satisfy
$$
        |u_{q,I}^{w,\alpha}|
           \le C_{\delta,I} M^{4-w-|\alpha|+\delta}|v|
                       \qquad(\delta>0).                           \tag{2}
$$

Indeed at a fixed common reference take every single
column on the differentiated diagonal test. By Products
(3) its coordinates there have an invertible leading
block for the same $w$ and derivative order. The
factor on the profile derivatives is $\rho_{r_I}^{-|\alpha|}$
in passing to the lift's units. The lower terms are
those of Columns (6), by the product rule, including
all derivatives on all arguments in the diagonal.
More precisely the change from the field's individual
$r_w$ to $r_I$ is the ordered inverse in (7) there.
It cannot raise total dimension. At equal total
dimension a nondiagonal entry must decrease the field
weight and increase derivative order. Ordering these
entries by field weight gives a triangular invertible
block. All operations at fixed references and their
inverses have uniform bounds by Columns (5)–(8)
and the fixed conversion of Products (1).

From $r_I$ to $q$ the transformation is exactly
$\mathcal L_{q,r_I}$ of Columns (7). In its inverse
the component of total dimension at least $b$ has
norm at most $C_{\delta,I}M^{4-b+\delta}$ by the
proof of Return (1). In detail, in Columns (6) with
multi-indices on *all* positions, a column $(w,\gamma)$
can only feed $(w',\alpha)$ with
$\gamma\le\alpha$ and $w'+|\alpha-\gamma|\le w$.
In the forward product one can project to total
dimension at least $b$ at each step when reading
such an output. The per-step bound is $C_I L^{4-b}$
using $\rho_{s+1}/\rho_s\le4/L$, including the
finite multinomial factors. Here $L=L_{s+1}$.
The extra $C_I^{q-r_I}$ costs at most
$C_{\delta,I}M^\delta$ since $L(J_s)\to\infty$
by Breaking (1). The fixed changes of reference
preserve this filtration. This proves (2) at
finite depth, without inversion of an operator
on the profile functions. We use only a single
position after taking the indicated derivative.
There is no cutoff to differentiate in this
one-block contribution.

## 3. Induction on the incident list

Assume (1) and Packing (5) for every proper nonempty
subset. Use all sufficiently small positive losses
there. Compute the difference at $q$ on $I$ with
the one-block insertion omitted, denoting it by $A_q$.
By Packing (2) and Products (6),
$$
                         |A_q|\le C_{\delta,I} M^{w_I-4+\delta}.
                                                                    \tag{3}
$$
Decompose at $q$ by
$z_q=(\mathcal P\mathcal D_q)^{-1}\mathcal P A_q$,
$Q_q=A_q-\mathcal D_q z_q$, using the readings of
Columns. Use the corresponding zero operations on
the empty space. At the lower steps put
$$
 \begin{aligned}
 B_s&=[\mathcal N_s(G'_{s+1})-\mathcal N_s(G_{s+1})]_I,\\
 A_s&=\mathcal T_s Q_{s+1}+B_s,\qquad
 z_s=(\mathcal P\mathcal D_s)^{-1}\mathcal P A_s,\qquad
 Q_s=A_s-\mathcal D_s z_s\qquad(q>s\ge r_I).
 \end{aligned}                                                       \tag{4}
$$
Here $Q_s,z_s$ are **difference** data. The linear
step $\mathcal T_s$ sums all children. The operation
$\mathcal N_s$ starts on products of at least two
nonempty sets. It therefore uses only proper sets
on this list. In particular $B_s$ is known without
any one-block coefficient on $I$.

Now set $v_{r_I}=0$ and solve upwards as in Products (4),
$$
              v_{s+1}=L^{-4}\mathcal M_s^{-1}(v_s-z_s)
                       \qquad(r_I\le s<q).                          \tag{5}
$$
At each level the numerical coordinates are the same
in all translated root frames. This follows inductively
as in Products §2. At $q$ use translations by its
lattice, the homogeneous singleton average of Separation
(2), and the covariant placements in Packing. Translating
a parent takes all the child offsets along and preserves
the pair factors and the prescribed seam lifts. Read
the Taylor polynomials on these lifts as in Columns.
No as yet unknown boundary condition at level zero
is being used.

Choose the physical one-block coefficient by (2)
on the vector **$v_q-z_q$**. Its sign is fixed by
$$
 \begin{split}
       \Delta G_q &= A_q+\mathcal D_q(v_q-z_q)
                        = Q_q+\mathcal D_q v_q,\\
       \Delta G_s &= Q_s+\mathcal D_s v_s
                              \qquad(r_I\le s\le q).               \tag{6}
 \end{split}
$$
The second equality down the interval follows by
induction since $\mathcal T_s\mathcal D_{s+1}v_{s+1}=
\mathcal D_s(v_s-z_s)$ from Columns (6). Formula (4)
then supplies the missing $+\mathcal D_s z_s$.
On the full set the inserted term enters only linearly
by Packing §4. No change is made to any smaller set.
The readings of the difference at $r_I$ are zero.

## 4. Scale estimates

Write $\omega_s=M_{s,q}^{-1/8}$ only in this calculation.
Take $0<\epsilon<1/20$. By the induction hypothesis,
telescope each multilinear product of proper sets in
$B_s$. One factor bears $\omega_{s+1}$ and all other
factors have the bound of Products (6) enlarged by
the same estimate of (1) without that gain.
In Products (7) take loss $\epsilon/(8|I|)$ on
each input. Since the exponents add exactly as in
Packing (4), this gives
$$
                  |B_s|\le C_{\epsilon,I}
                     M_{0,s}^{w_I-4+\epsilon/4}\omega_s .          \tag{7}
$$
Indeed $\omega_{s+1}=L^{1/8}\omega_s$ and Step
(3)–(4) pays this one ratio, the fixed powers
of $L$ and the scale polynomial in the remaining
$\epsilon/8$. The same argument works for the
nonlinear scalar difference.

Every $Q_{s+1}$ has zero readings. Use Columns (3)
followed by the bounded projections of its §4.
In units $M_{0,s}^{w_I-4+\epsilon/2}\omega_s$
the linear multiplier in (4) is bounded by
$$
       C_j L^{4-\max(w_I+1,w_0)+w_I-4+\epsilon/2+1/8}
                       \le C_j L^{-7/8+\epsilon/2}.
$$
Here $j=J_{s+1}$. The linear multiplier uses exactly
the projection of Products §3, acting on a difference
in the same norm. Since $1/8+\epsilon/2\le3/20$,
its bound is at most $1/4$ by the original
$C_j L^{-1+1/10+1/20}\le1/4$ of that proof. One
does not need to increase an already chosen ratio.
In particular the empty reading
space uses the parity gap $w_0-w_I\ge1$.
Take a smaller loss at (3) for the initial
projection. Sum the geometric series from $q$
and absorb the finitely many earlier multipliers.
This proves the bound in these units for $Q_s,z_s$
including the output projection costs in (7).

Iterating (5) gives $v_s=-\sum_{\substack{r_I\le i<s\\
\mathrm{ancestor\ levels}}}\mathcal L_{s,i}z_i$.
By Columns (8) with loss $\epsilon/4$, relative
to the same units the sum is bounded by
$$
     C_{\epsilon,I}\!
        \sum_{\substack{r_I\le i<s\\\mathrm{ancestor\ levels}}}
                    M_{i,s}^{-\epsilon/4} \frac{\omega_i}{\omega_s}
       \le C_{\epsilon,I}
        \sum_{\substack{l\ge1\\\mathrm{geometric\ series}}}
                              3^{-l(\epsilon/4+1/8)} .             \tag{8}
$$
In (6) the endpoint lift is paid by the remaining
loss. For the linear scalar operation on the
difference use Columns (2) at $w_0$ and the
one-step ratio cost as in (7), using the already
obtained field estimate with a smaller positive
loss. Below $r_I$ only finitely many unprojected
steps of Products (5) remain. The ratios of all
weights on those steps are fixed. This proves
(1). With any desired positive loss take smaller
losses for $v_q,z_q$ and (2). For $w+|\alpha|\le w_I$
we obtain
$$
                 |u_{q,I}^{w,\alpha}|
                          \le C_{\epsilon,I} M^{w_I-w-|\alpha|+\epsilon}.
                                                                    \tag{9}
$$
This is exactly the induction hypothesis used at (3).
The numerical solution does not depend on the loss used
in an estimate. The higher test order of Packing
decreases the unit test ball in the linear estimate.
For derivatives beyond the Taylor order in Columns
(3) one uses their own additional factors
$\rho_{s+1}/\rho_s$ as in Products §1. No per-step
constant depending on that extra choice must be paid
as a power of $M$.

## 5. The field part for currents

For $j_0$ odd low fields and $b$ bilinears with no
other fields in $I$, $w_I=4-j_0/2-b$. For at least
two positions the only allowed field is the
undifferentiated bilinear on an odd pair. Thus
this one coefficient, computed on the pair alone
by (3)–(6), works at the same radius in every
larger product. At three currents $w_I=5/2$,
$w_0=7/2$, and at four $w_I=2$, $w_0=3$.
These are the first two empty-reading cases in
the estimate above. With any number of dimension
four labels $w_I$ is unchanged. Now there can
also be field outputs on sets consisting solely
of these labels, or with only one low label.
They are included in (6). We have not set the
numbers on any of these lists to zero.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
