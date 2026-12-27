# Local numerical subtractions with simultaneous point separation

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
* [Tuning (1)–(9)](overlap_dimension_four_tuning_dec27.md)
  **1b545525fcc98ddd1f6e21da4fd9fce570d5c25b**.
* [Reflection §§4–5, (12)–(14)](overlap_schedule_reflection_dec26.md)
  **beb174559c379ad9e4ffc9b8e89671e49aeee1ba**.

## 1. Two scalar exponents

Use the group of Tuning with the field coefficients (9)
there. Write $\widehat Z$ for its normalized source
functional with the pair multipliers (1) of Separation
on every set of surviving fields. It includes their
original averaged singleton scalars. It has no further
numerical counterterm. Write $Z$ for the target product
**before** the change of Translations (5). Write $C$
for its positive subtraction convention, so that
$Z=e^{-C}Z^{\rm ns}$ as in Translations (2).
These are at depth $N$ and period $d$. Use
$M=M_{0,q}$.

For a scalar support at level $s$ write $W_s^{\rm loc}$
for the Taylor part in Products (8) on the *original*
arguments. Use the same operation on $W'_s$ of Tuning
below the separation scale, and on $U_q$ of Packing at
that scale. At each level the Taylor center is the
central site of the recorded root. Use the short lift
predicate of Products §4, with zero Taylor part off it.
For pairs of aligned records the predicate and the center
are the same in both expressions, including when one
coefficient is zero. Use no Taylor part at negative
weight or in odd parity.

Define $C'$ on a multiple set $I$ and on a singleton $i$
by
$$
 \begin{aligned}
     C'(I)&= U_q^{\rm loc}(I)+
             \sum_{\substack{0\le s<q\\\mathrm{steps}}}
                                      (W'_s)^{\rm loc}(I)
                                           &&(|I|\ge2),\\
     C'(i)&= U_q(i)+\sum_{\substack{0\le s<q\\\mathrm{steps}}}
                                      W_s(i)
              = (1-P_N)C(i).
 \end{aligned}                                                       \tag{1}
$$
In the last line use Separation (2). These numbers are
external to all pair multipliers. In particular the
singletons there temporarily cancel the change of mesh
on the singleton coefficient. This does not remove the
averaged scalar on a field *inside* a pair multiplier.
The provisional functional is
$$
                         Z'=e^{-C'}\widehat Z .                      \tag{2}
$$
All scalar entries are even in source variables.
The constant terms of $Z,\widehat Z,Z'$ are one.
At this stage we compare the scalar exponents left
after all steps, before applying the final unmarked
integration and vacuum denominator.

## 2. Size of the remaining numbers

Let $H,H'$ be the sums of the scalar terms still in
the exponents of $Z,Z'$ at level zero, including
the initial numerical terms and scalar extractions.
Then $H(i)=H'(i)=0$. On a multiple set $I$ the
difference is
$$
 \begin{aligned}
 (H'-H)(I)
    ={}& (U_q-U_q^{\rm loc})(I)
        -\sum_{\substack{q\le s<N\\\mathrm{steps}}}
                            (W_s-W_s^{\rm loc})(I)\\
      &+\sum_{\substack{0\le s<q\\\mathrm{steps}}}
            \left(\Delta W_s-(\Delta W_s)^{\rm loc}\right)(I) .
 \end{aligned}                                                       \tag{3}
$$
The sign of the second term comes from the uncut product.
The term in the first line with $U_q$ includes scalar
classes created when a pair factor connects two original
occurrences. Even the signs of products of scalar entries
in such a class are fixed before (3) is used.

**Proposition.** Uniformly in eligible periods and depths,
on a fixed compact box in physical units with a sufficiently
high fixed test norm,
$$
               |H(I)|+|H'(I)|\le C_I,\qquad
               |(H'-H)(I)|\le C_I M^{-1/8}.                         \tag{4}
$$

**Proof.** Only even sets matter. If $w_I\ge0$ it is an
integer. On a support of cover $n$ with the short lift,
Taylor's remainder in the norm at length $\rho_s$
costs at most
$C(1+n)^{w_I+1}\rho_s^{w_I+1}$ by Products §4.
For each derivative of order at most $w_I$, Taylor
expand that derivative and include its norm weight.
For every higher allowed derivative use its own
weight and the fixed physical profile norm, enlarging
the constant on finitely many initial levels. Off the
lift $(1+n)\rho_s$ has a positive lower bound, so
the same estimate follows from the direct bound.
The regrouped supports at $q$ obey this diameter
condition by Packing §3. The number of contributing
roots, including possible Taylor centers, is at
most $C(1+n)^4 a_s^{-4}$. Use spare cover on these
powers. Thus an array with bound
$C M_{0,s}^{w_I-4+\epsilon}$ per root costs
after subtraction at most
$$
         C M_{0,s}^{4+w_I-4+\epsilon-(w_I+1)}
                b_s^{2(w_I+1)}
                          \le C' M_{0,s}^{-9/10}
$$
for sufficiently small $\epsilon$. If $w_I<0$,
$w_I\le-1$, so the bound without a Taylor gain
has exponent $w_I+\epsilon\le-9/10$. This proves
the uniform bound for $H$ and a bound $C M^{-9/10}$
for the first line of (3), by Packing (2) and
Products (6). For the last line Tuning (1) gives
the additional factor $M_{s,q}^{-1/8}$. Hence
$$
  \sum_{\substack{0\le s<q\\\mathrm{steps}}}
       M_{0,s}^{-9/10} M_{s,q}^{-1/8}
      =M^{-1/8}
        \sum_{\substack{0\le s<q\\\mathrm{steps}}}M_{0,s}^{-31/40}
      \le\frac{M^{-1/8}}{1-3^{-31/40}} .
$$
This proves (4). The argument estimates the numerical
difference *before* multiplying by any of the large
individual unrenormalized coefficients. $\square$

## 3. The actual local prescription

The nonscalar starting coefficients used in $\widehat Z$
are translation invariant in their own root frames
by Tuning §3. Each averaged singleton insertion there
is covariant on the microscopic mesh. All pair factors
are functions of differences, including when a test
on a collapsed position is differentiated in that
singleton. Thus $\widehat Z(T_v f)=\widehat Z(f)$ for
a common microscopic translation $v$, by the same
change of variables as in Translations (3). On a
translation by the level-zero lattice $C'$ is
unchanged, since shifts preserve all root frames
and (1). The finite polynomial argument of
Translations (5) gives
$$
 \begin{aligned}
       \overline Z' &= e^{-P_N C'}\widehat Z
                           =\exp(P_N\log Z'),\\
       \overline Z  &= e^{-P_N C }Z^{\rm ns}
                           =\exp(P_N\log Z).
 \end{aligned}                                                       \tag{5}
$$
Here the logarithms and the average act coefficient
by coefficient before exponentiation. No new vacuum
is introduced. In particular $P_N C'(i)=0$ since
$P_N^2=P_N$ on level-zero periodic functionals.
The physical singletons are precisely the original
ones. Both sides of (5) respect restriction to
every sublist.

For $|I|\ge2$, on a joint test $\Phi$ the exponent
on the first line has the additional numerical term
$$
 -P_N C'(I)(\Phi)=
   \sum_{\substack{|\alpha|\le w_I\\\mathrm{profile\ derivatives}}}
           n_{q,I,\alpha}\,a_N^4
        \sum_{\substack{z\in\Lambda_N\\\mathrm{lattice\ sites}}}
                 (\partial^\alpha\Phi)(z,\ldots,z),\qquad
      |n_{q,I,\alpha}|\le C_{\epsilon,I}
                         M^{w_I-|\alpha|+\epsilon}.                 \tag{6}
$$
Here $z$ is written in physical coordinates. A term
is absent unless $I$ is even and $w_I\ge0$.
Indeed each Taylor coefficient at a root is bounded
by $C_\delta M_{0,s}^{w_I-4+\delta}\rho_s^{|\alpha|}$
after summing its covers, by (2) of Packing at $q$
and (1) of Tuning with Products (6) below it.
The derivative is that of the original test on the
whole block. The coefficient is common in the translated
root frames. On an even list the signs of a common
change of sheet cancel. Averaging translates of
the sum on the level-$s$ grid gives the microscopic
sum times $(a_N/a_s)^4$, exactly. This gives the
bound on (6) by summing
$C_\delta M_{0,s}^{w_I-|\alpha|+\delta} b_s^{2|\alpha|}$
through $q$. Take $0<2\delta<\epsilon$ to cover the
borderline $|\alpha|=w_I$ as well. The sign in
$n_{q,I,\alpha}$ includes the minus in (5).
No bound on an unaveraged singleton subtraction
is needed in (6).

For clarity on the cutoff limit of the provisional
terms at fixed $q$, the multi-label coefficients
in (1) before the average have just the finitely
many grids $s\le q$ with the same bounds per root.
One may pass to a further subsequence of the
bounded numerical coordinates at each fixed
$q,d$. Its singletons are the original $D(i)$
of Translations (5), already convergent there.
The bounded field coefficients at fixed $q$ are
those of Tuning. The expression $\widehat Z$ is
a finite sum of original separated products
on smooth joint tests of fixed scale and their
derivatives. By Limits and Translations it has
limits along these choices, also on separated
reflected copies. All choices can be taken together
on the countable set of integral levels, selected
periods and finite basis lists. They alter none
of the already fixed target limits. The bounds
are uniform over translates of a fixed box by
the closed level-zero cell.

## 4. Fixed-period consequence

At level zero the nonscalar array difference is
bounded by $C_I M^{-1/8}$ by Tuning (1).
On a fixed period take the full exterior density
as in Limits (1). The unmarked factor and inverse
vacuum bound cost at most $C_d$. The coefficient
at this fixed degree is a sum over products of
marked entries, with the unmarked exponential
and all allowed packings retained. Align all
records before subtraction including entries
of zero cost on one side. Telescope a product
of marked occurrences once. Each term has a
difference bounded by Tuning (1) or (4), and
all other factors are bounded in absolute sums
by the same estimates and Products. The site
count at level zero is fixed here. Thus
$$
           |(Z'-Z)_I|\le C_{d,I} M^{-1/8}.                          \tag{7}
$$
The same estimate holds for $\overline Z'-\overline Z$
by (5) and the fixed-degree logarithm and exponential
on bounded coefficients. This is convergence at
fixed period with all pair cutoffs removed at
one radius. The constant in (7) still contains
an extensive bound. Removing that dependence
requires a separate argument on reflected cells.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
