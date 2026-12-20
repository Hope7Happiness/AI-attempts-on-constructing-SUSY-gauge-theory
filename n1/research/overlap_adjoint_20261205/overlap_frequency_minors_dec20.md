# A determinant estimate independent of the common Fourier dimension

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **636eb0ba69d9adade88a89735a2345bf0ca535f5**.

Use [relative circle §§1–3](overlap_relative_circle_dec20.md)
and [relative volume §2](overlap_relative_volume_dec20.md) at
the input main. The loss from the ambient number of columns
can be removed by weighting **only the output** of each addition.

## 1. The estimate

Keep the notation of relative circle. Use $q\ge2$ fixed,
independent samples $A_i$ with the same law and
$$
 F(A_1,\ldots,A_q)
   =\det\nolimits_P\left(1+
      \sum_{\substack{1\le i\le q\\\mathrm{slabs}}}
                          P\Delta_i(A_i) M P\right).
$$
Here $P$ is a common finite orthogonal projection, $M$ is
evaluated at the $q$ sample lists and has the bounded
holomorphic extension there, of norm at most $C_0$ on the
unit polydiscs, with the stated norm convergence for
countable lists. The coordinates have radii $r_j\le1/2$
with $\sum_{j\ {\rm variables}}r_j^{1/q}\le L$.
On the projected space take a positive diagonal weight
$\Lambda$ in the chosen basis, with entries $\lambda_v\ge1$.
Assume for some fixed $p>0$ that
$$
 \begin{aligned}
 \operatorname{Tr}\Lambda^{-p}&\le B,\qquad
       \|\Lambda P\Delta_i(A)\|_1\le K,\\
 H&=1+B+K+L,\qquad
               |F(A,\ldots,A)|\ge e^{-C_1 H}.
 \end{aligned}
$$
The norm is trace norm. All data are measurable. Then
$$
           \boxed{\displaystyle
       \mathbb E|F(A_1,\ldots,A_q)|^{1/2}\ge e^{-C H}.}             \tag{1}
$$
Only $p,q,C_0,C_1$ enter $C$. No weighted inverse estimate
for $M$ is required.

## 2. Which columns pay the weight

Cycle as in relative circle §2. In the $i$th group of rows
the blocks all equal $X_i=P\Delta_i M P$ with identity added
in position $i$. For a maximal minor write $k_i$ for its
number of outside columns. Exactly $k_i$ columns of its own
group are missing. Sort the list also by the integer
$$
       s_i=\left\lfloor
        \sum_{\substack{v\\\mathrm{missing\ own\ columns}}}
                         \log\lambda_v\right\rfloor .
$$
Multiply the rows on the left by $\Lambda$, their own block
on the right by $\Lambda^{-1}$, and every other block by
$b=2\sqrt{q-1}$. Each minor is multiplied by exactly
$$
            b^{k_i}\prod_{\substack{v\\\mathrm{missing\
                                   own\ columns}}}\lambda_v .
$$
The identity part stays isometric. The addition has trace norm
at most $C_0 K\sqrt{1+(q-1)b^2}$ by right multiplication
of $\Lambda X_i$ by the block row with entries
$\Lambda^{-1},b1,\ldots,b1$ in the appropriate order.
By the row volume estimate of relative volume (3), the
unscaled list at $k_i,s_i$ thus has Euclidean norm at most
$$
                        e^{C_q K}b^{-k_i}e^{-s_i} .                 \tag{2}
$$
The same estimate holds for each Taylor coefficient in all
the other sample variables. This follows on finite polydiscs
by Cauchy's formula, with the limit justified as in relative
volume §2. Here and below $C_q$ can include $C_0$.

Expand in the lists and move every monomial to its own sample
as in relative circle §2. For a tuple of the $k_i,s_i$ and
multi-indices $\alpha_{ij}$ with $i\ne j$, let
$$
 w=\prod_{\substack{i\\\mathrm{slabs}}}2^{-k_i}e^{-s_i}
              \prod_{\substack{i\ne j\\\mathrm{ordered\ pairs}}}
                                  r^{\alpha_{ij}} .
$$
The signed complementary sum is bounded by the product of
the Euclidean norms times $\prod_i(q-1)^{k_i/2}$ by relative
circle (2), setting unused entries to zero. Hence the term
is bounded by $e^{C_q K}w$, and
$$
 \sum_{\substack{\mathrm{tuples}}} w^{1/q}
  \le [(1-2^{-1/q})(1-e^{-1/q})]^{-q}
             \prod_{\substack{j\\\mathrm{variables}}}
                          (1-r_j^{1/q})^{-q(q-1)}
  \le e^{C_q(1+L)} .                                                 \tag{3}
$$

## 3. Dimension after projection in the sample variable

For retained tuples $w\ge e^{-C_2 H}$ the sum of the $s_i$
is at most $C_2 H$. In a contributing column partition every
missing own column occurs once in another group. Thus the
sum of $\log\lambda_v$ on **all incoming columns** of any
one list is at most $C_2 H+q$. This bound also holds for
its missing own columns. Set components violating either
bound identically to zero for the retained terms. No
contributing product changes.

For the $q$ copies of the column labels the number of subsets
of total log weight at most $a$ is bounded by
$$
 e^{pa}\prod_{\substack{v\\\mathrm{columns\ of\ one\ copy}}}
                (1+\lambda_v^{-p})^q
                     \le e^{pa+qB}.
$$
A component is determined by its missing and incoming sets.
The number of retained tuples is at most
$e^{C_2 H/q+C_q(1+L)}$ by (3). Consequently on any finite
sample list, projection in normalized counting $L^2$ on the
constant and every retained single-sample component has rank
at most $e^{C H}$, where $C$ may now depend on $C_2$.

For clarity, denote the projection by $P_0$, the normalized
counting measure by $\nu$ and $F_0=P_0^{\otimes q} F$. The
retained tensors are fixed. For every discarded tuple the
diagonal integral of the $2/q$ power of its modulus is at
most $e^{2C_q K/q} w^{2/q}$ before and after projection.
Indeed apply the signed-sum bound to the vectors of components,
then Hölder with $q$ equal exponents, using (2) with the
monomials and $L^2$ contractivity on each vector.
By (3) the diagonal integral of $|F-F_0|^{2/q}$ is at most
$$
          2e^{2C_q K/q+C_q(1+L)-C_2 H/q}
                        \le \tfrac12 e^{-2 C_1 H/q}
$$
for large fixed $C_2$. The basis evaluation bound of relative
circle §3 gives
$$
 \tfrac12 e^{-2C_1 H/q}
       \le \int |F_0(A,\ldots,A)|^{2/q}\,d\nu(A)
       \le (\operatorname{rank}P_0)\|F\|_{L^2(\nu^{\otimes q})}^{2/q}.
$$
On drawing the list independently and increasing its length,
the proportion of tuples with repeated labels tends to zero.
Since $|F|\le e^{q C_0 K}$, taking expectations and then using
$|F|^2\le e^{3q C_0 K/2}|F|^{1/2}$ proves (1).

For increasing common Fourier projections converging strongly
to identity, take $\Lambda$ from one diagonal operator reducing
the projections and assume the same uniform budgets. If the
$\Delta_i$ have finite rank and their ranges are in its domain,
the determinants converge by trace norm convergence of the
compressed additions. A full diagonal bound therefore suffices
when the error on the diagonal tends uniformly to zero, by
decreasing that bound by a factor two before applying (1).
In fact uniform convergence is unnecessary. Restrict to the
samples satisfying the halved bound for this projection.
Their probability tends to one by bounded convergence. Apply
(1) on the restricted probability and retain that positive
contribution on all $q$ legs. Dominated convergence gives the
same conclusion for the full relative determinant.

The [finite checks](check_overlap_frequency_minors_dec20.py)
test the exact row scaling, signed complements, repeated
weights and the subset bound, including a singular sum.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
