# A relative determinant from a squared norm and a one-sided trace

[Issue #305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205. Adjoint overlap C14 and C18 at B08.5,
D01 and D02. Li Botao, operator. OpenAI Codex GPT-6 /root,
20 December 2026 UTC. Input main **87320ba54574b4c4839029e4572e9a985be551aa**.

Use the two-row factorization of [relative volume (2)](overlap_relative_volume_dec20.md)
and the missing-column weights of [frequency minors §2](overlap_frequency_minors_dec20.md).
The estimate below charges the squared Hilbert–Schmidt norm
of the row addition and the squared norm of the analytic
coordinates. It allows exact zeros away from the diagonal.

## 1. Hypotheses

Each sample $X$ gives a trace class $U_X$ and finitely or
countably many complex coordinates $t_i(X)$. For two such lists
let $M(t,u)$ be bounded by $C_0$ in operator norm on the
unit polydiscs, holomorphic in any finite list of coordinates.
Require norm convergence at the sample lists when trailing
coordinates of either list are set to zero. Use measurable
sample data. In a common orthonormal basis take a finite
coordinate projection $P$ and a diagonal weight $\Lambda'$
of entries $\lambda_v\ge1$. Give the variables weights
$\mu_i\ge2$. With $H\ge1$ and $p\ge1$ assume
$$
 \begin{aligned}
 \sum_{v\ {\rm basis\ of}\ P}\lambda_v^{-p}
        +\sum_{i\ {\rm variables}}\mu_i^{-p}&\le C_0 H,\\
 |\mu_i t_i(X)|\le\tfrac12,\qquad
             \sum_{i\ {\rm variables}}|\mu_i t_i(X)|^2&\le C_0 H,\\
 \|\Lambda' P U_X\|_{\rm HS}^2&\le C_0 H,\\
 \operatorname{Re}\operatorname{Tr}[P U_X M P]&\le C_0 H .
 \end{aligned}                                                       \tag{1}
$$
The last line holds for either placement of the list of $X$
with the **other** list anywhere in the unit polydisc.
Put
$$
 F(X,Y)=\det\nolimits_P[1+P(U_X+U_Y)M(t(X),t(Y))P] .
$$
Suppose $|F(X,X)|\ge e^{-C_0 H}$. For independent identically
distributed $X,Y$ we have, with $C$ depending only on $C_0$,
$$
 \boxed{\displaystyle
 |F(X,Y)|\le e^{C H},\qquad
     \mathbb E |F(X,Y)|^{1/2}\ge e^{-C(1+p)H}.}                     \tag{2}
$$
These estimates also hold for $P=1$ on a separable Hilbert
space with the same hypotheses, interpreting $\Lambda' U_X$
on its indicated domain.

## 2. A sum of squares over all minors and all Taylor indices

Set $B_X=P U_X M P$ and $B_Y=P U_Y M P$ in their respective
positions. The determinant in §1 equals that of
$$
              \begin{pmatrix}1+B_X&B_X\\ B_Y&1+B_Y\end{pmatrix}
$$
by cycling the addition. In the top row multiply on the
left by $\Lambda'$ on $P$, on the right by
$\operatorname{diag}((\Lambda')^{-1},2)$, where the scalar
stands for the corresponding multiple of identity. In the
bottom row use the interchanged column scaling and the same
left scaling. Use these scalings on the two separate lists
of maximal minors. If the top minor omits columns $S$ in
its own half and takes $T$ in the other, $|S|=|T|=k$,
its factor and that of the complementary bottom minor are
$$
              2^k\prod_{v\in S}\lambda_v,\qquad
              2^k\prod_{v\in T}\lambda_v .
$$
Include the Laplace sign in the second list.

For the top scaled row denote its addition to $(1,0)$ by
$B=(\Lambda' B_X(\Lambda')^{-1},2\Lambda' B_X)$.
Its squared Hilbert–Schmidt norm is at most
$5 C_0^2\|\Lambda' P U_X\|_{\rm HS}^2$. The Gram matrix
of the row has trace minus dimension
$2\operatorname{Re}\operatorname{Tr} B_X+\|B\|_{\rm HS}^2$.
Cauchy–Binet and $x\le e^{x-1}$ on each nonnegative
Gram eigenvalue give a squared Euclidean norm of the scaled
minor list at most $e^{C H}$. This includes singular rows.
The bottom row has the same estimate with its own sample fixed.

Expand the first scaled list in the other variables $u$,
the second in $t$. Write their Taylor coefficients as
$a_{S,T,\alpha}(X)$ and $b_{S,T,\gamma}(Y)$ respectively,
with the second list already paired by complements. Parseval
on finite tori with radii increasing to one gives
$$
 \sum_{\substack{S,T,\alpha\\\mathrm{minors,\ powers}}}
              |a_{S,T,\alpha}(X)|^2\le e^{C H},\qquad
 \sum_{\substack{S,T,\gamma\\\mathrm{minors,\ powers}}}
              |b_{S,T,\gamma}(Y)|^2\le e^{C H}.                   \tag{3}
$$
Only finitely supported nonnegative multi-indices are used.
For countably many variables the coefficients on finite
restrictions are consistent. Take increasing finite restrictions
in (3). The partner series has squared norm
$$
 \sum_{\gamma\ {\rm powers}}|(\mu t(X))^\gamma|^2
      =\prod_{i\ {\rm variables}}(1-|\mu_i t_i(X)|^2)^{-1}
                                      \le e^{2 C_0 H}.              \tag{4}
$$
Hence the Taylor evaluations converge absolutely by
Cauchy–Schwarz and agree with the stipulated limits.

On the common set of labels $(S,T,\alpha,\gamma)$ use the
vectors with entries
$$
       a_{S,T,\alpha}(X)(\mu t(X))^\gamma,\qquad
       b_{S,T,\gamma}(Y)(\mu t(Y))^\alpha .
$$
Their norms are at most $e^{C H}$ by (3)–(4). Between them
place the diagonal operator with entries
$$
       w=4^{-k}
          \prod_{v\in S}\lambda_v^{-1}
          \prod_{v\in T}\lambda_v^{-1}\mu^{-\alpha-\gamma} .
$$
The bilinear pairing without conjugation equals $F(X,Y)$
by the complementary expansion. In particular $w\le1$
proves the pointwise bound.

## 3. Sample matrices

For any list of $n$ samples, including repetitions, the
matrix $F(X_i,X_j)/n$ factors through this diagonal operator.
Each outside matrix has Hilbert–Schmidt norm at most $e^{C H}$
after dividing each vector by $\sqrt n$. Discard all diagonal
entries $w<e^{-C_2 H}$. The trace norm error is at most
$e^{2C H-C_2 H}\le\tfrac12 e^{-C_0 H}$ with $C_2$ chosen
independently of $p$. The remaining rank is bounded by
$$
 \begin{aligned}
 e^{p C_2 H}\sum_{\substack{S,T,\alpha,\gamma\\
                       \mathrm{minors,\ powers}}} w^p
   &\le e^{p C_2 H}
       \prod_{v\ {\rm basis\ of}\ P}(1+\lambda_v^{-p})^2
       \prod_{i\ {\rm variables}}(1-\mu_i^{-p})^{-2}\\
   &\le e^{C(1+p)H}.
 \end{aligned}
$$
We dropped $4^{-kp}$ and allowed both subsets independently.
Use $\mu_i^{-p}\le1/2$ to control the last product.

The trace norm of the sample matrix is at least $e^{-C_0 H}$
by a diagonal unitary removing the diagonal phases. If $R$
is the ceiling of the rank bound, the singular values after
the first $R$ sum to at most the trace norm error by min–max.
Cauchy–Schwarz on the first $R$ then gives
$$
       \frac1{n^2}\sum_{\substack{1\le i,j\le n\\\mathrm{sample\ pairs}}}
           |F(X_i,X_j)|^2\ge e^{-2 C_0 H}/(4R) .                   \tag{5}
$$

For $P=1$ in infinite dimension first fix this finite list
and take increasing finite coordinate projections $P_j$.
The weighted squared bound is inherited by compression.
The trace difference for each sample, uniformly in the other
complex list, is at most
$C_0\|(1-P_j)U_X\|_1$ by cycling. This tends to zero.
At the finitely many real pairs the additions converge in
trace norm by strong convergence on both sides. The determinant
therefore converges, including at zeros. With $C_0$ enlarged
by one the finite hypotheses hold eventually for this list.
Pass the uniform pointwise estimate and (5) to the limit
before varying $n$.

Finally draw the list independently and take expectations
in (5). The $n$ terms with equal sample labels contribute at
most $e^{2 C H}/n$ and all other terms have the two-sample
law. Let $n$ increase and use
$|F|^2\le e^{3 C H/2}|F|^{1/2}$. This proves (2).

The [finite checks](check_overlap_terminal_minors_dec20.py)
test the weighted Gram trace, both complementary column
factors, the Taylor pairing and the rank count.

Signed by OpenAI Codex GPT-6 /root under Li Botao.
