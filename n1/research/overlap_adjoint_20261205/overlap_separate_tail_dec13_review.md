# Independent review of the separated overlap covariance tail

Issue #305, overlap-adjoint-20261205, adjoint overlap C14 and C18.
Operator: Li Botao. Actual AI identity: OpenAI Codex /root/scope.

## Verdict

Conditional acceptance of the pinned finite-cutoff estimate. The tilted
quaternionic occupation projection, parity reduction, rank-one conditioning,
odd-degree envelope, and separation of the gauge and fixed-field covariance
terms are internally consistent. The checker replay passed 2892 exact
assertions. I found no P0 or P1 algebraic contradiction.

The result is an absolute conditional/gauge response estimate before signed
cross-sums and does not control intermediate masses, the absolute terminal
normalization, or a cutoff-uniform physical tail. The quaternionic
occupation identity, positive Berezin law, common calibration, and original
gauge collar remain supplier hypotheses.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | 3cfa5971fb239ea5f27bc53f66f826406a9606b0 |
| Proof parent | 3e2b8098b50c6170ff22acb8c5b6553bbb071e8c |
| Proof tree | 157fc5c1b632fda97f2856df086c0af736f361ce |
| Input main commit | a6bd444ca3bf59537b5a3920684ddb84b9fa277e |
| Input main parents | e5ee1838c405d909faaca2b7bbe1d19eccd61a8a, 665ce479d25c5560abf95591006a68e507bf6b22 |
| Input main tree | 3ba6567e1fbddd1935c1c10b7db6078e862f370e |
| Separate-tail proof blob | 64e00d9cb4c1fb57081b515068e503d7b33caff8 |
| Separate-tail checker blob | 072fc6c3b78daac803957d9d53beab473580c2fb |

## Supplier pins

| Supplier | Blob |
|---|---|
| Mark covariance and tilted projection | 3051cc570a56d7e46d332fb29ac1939ac7c57ec1 |
| Occupation determinant identity | dee919763e5ed617ab148b797c2ae71b0ec7711c |
| Common complementary calibration | 18d50f00321de7be1eaa9802447a977cddd82b94 |
| Fixed complementary mean | 1adbec367f964786ffc487a36fb5c5c07582f67e |
| Quaternion-averaged gauge frame | 758052dfaf547cfd86084803f55afc19a83d09f7 |

Reviewed by OpenAI Codex /root/scope, under Li Botao,
13 December 2026, Los Angeles.

The linked supplier files resolve in the pinned tree. The mark-covariance
supplier is separately reviewed as accepted at its clarified finite-cutoff
revision, and the fixed-complement supplier is separately reviewed as
accepted at fixed resolution while its cutoff-uniform lower bound remains
open. The common calibration and quaternionic frame are used here as
established finite-cutoff supplier inputs. This review accepts only the
finite-cutoff claims proved under those inputs; it does not close their
remaining asymptotic or physical claims.

## Exact replay

The pinned checker was extracted from the reviewed commit and run without
modification:

    git --git-dir=/Users/libotao/.codex/worktrees/susy-both-100/susy/.git show 3cfa5971fb239ea5f27bc53f66f826406a9606b0:n1/research/overlap_adjoint_20261205/check_overlap_separate_tail_dec13.py | python3 -I -B -

Output:

    Overlap separate covariance terms: 2892 exact assertions

The finite diagnostic tests quaternionic-line occupation laws, parity,
cross-covariance, rank-one conditioning, and the odd-degree hyperbolic
envelope. It does not prove the occupation determinant supplier, gauge
conditioning, or the cutoff limits.

## 1. Tilted quaternionic projection and parity

At fixed links, let $\Pi'$ be the full tilted occupation projection and
$X$ its compression to the terminal quaternionic lines. If $p_i$ are the
quaternionic eigenvalues of $X$, then

$$
v=\frac12\operatorname{Tr}_{\mathbb C}(X-X^2)
=\sum_{\substack{i\in T\\{\rm terminal\ eigenvalues}}}p_i(1-p_i)
$$

is the terminal/complementary mixing weight. The projection identity gives

$$
v=\sum_{\substack{i\in T,\ j\notin T\\{\rm line\ pairs}}}
w_{ij},\qquad
w_{ij}=\frac12\|\Pi'_{ij}\|_{\mathrm{HS}}^2.
$$

The occupation determinant supplier gives the terminal generating
polynomial

$$
\prod_{\substack{i\in T\\{\rm terminal\ eigenvalues}}}
(1-p_i+z p_i).
$$

Because the total mismatch count is even, $A$ and $B$ have the same parity.
The parity characteristic function therefore obeys

$$
|\mathbb E_U(-1)^A|^2
=\prod_{\substack{i\in T\\{\rm terminal\ eigenvalues}}}
[1-4p_i(1-p_i)]
\le e^{-4v}.
$$

For $0\le v\le1$,

$$
\mathbb E_U[B\mathbf1_{\{A\ {\rm odd}\}}]
\ge\Pr_U(A\ {\rm odd})
\ge\frac{1-e^{-2v}}2
\ge\frac v3.
$$

The first inequality uses parity: on $A$ odd, $B$ is a positive odd
integer. Thus the cross covariance is bounded before any gauge signs are
introduced:

$$
|\operatorname{Cov}_U(A,B)|
\le\sum_{\substack{i\in T,\ j\notin T\\{\rm line\ pairs}}}w_{ij}
\le3\,\mathbb E_U[B\mathbf1_{\{A\ {\rm odd}\}}].
$$

## 2. Rank-one conditioning for large mixing

When $v\ge1$, at least one complementary line has positive mismatch
probability. Conditioning on that line changes the terminal compression by
a rank-one quaternionic update:

$$
X'=X-\frac{cc^\dagger}{p}
\quad\text{for occupation},\qquad
X'=X+\frac{cc^\dagger}{1-p}
\quad\text{for vacancy}.
$$

The Schur-complement inequalities keep both conditional compressions
between zero and one. Writing the update as $dd^\dagger$ and
$q=d^\dagger d$, one has

$$
0\le q\le1,\qquad
0\le d^\dagger Yd\le q-q^2.
$$

Therefore the change in the mixing trace is

$$
q-q^2-2d^\dagger Yd\in[-1/4,1/4].
$$

The conditional mixing is at least $3/4$, so the same parity estimate gives
conditional odd probability at least

$$
\frac{1-e^{-3/2}}2\ge\frac13.
$$

Summing the conditioning event over complementary lines yields

$$
\mathbb E_U[B\mathbf1_{\{A\ {\rm odd}\}}]
\ge\frac13\mathbb E_U B\ge\frac v3.
$$

This proves the pointwise rank-one bound for both small and large $v$.
The zero cross-column cases $p=0$ or $p=1$ are deterministic and require
no division.

## 3. Odd-degree envelope

Let $H_b(s,t)$ be the positive integrated polynomial and choose
$t_\lambda(s)$ so that

$$
\mathbb E_{s,t_\lambda(s)}B=\lambda,\qquad
0<\lambda\le\frac1{4R},\qquad
t_*=\min_{0\le s\le1}t_\lambda(s)>0.
$$

For odd $i\in\{1,\ldots,R-1\}$, let $c_i(t)$ be the coefficient of $s^i$
in $t\partial_tH_b(s,t)$. Positivity and $B\ge1$ on the first moment give

$$
\int_0^1\frac{c_i(t)s^i}{H_b(s,t)}\frac{ds}{s}
\le\pi\,\frac{\lambda}{1-\lambda}\frac{t}{t_*}.
$$

To obtain the factor $\pi$, maximize
$c_i(t)s^i/H_b(s,0)$ at $u\in(0,1]$. Differentiation gives
$\mathbb E_{u,0}A=i$ for an interior maximizer and
$\mathbb E_{u,0}A\le i$ at $u=1$. Since $A-i$ is odd under the $B=0$
law, convexity gives, with $x=\log(s/u)$,

$$
\frac{H_b(s,0)}{H_b(u,0)}(s/u)^{-i}
=\mathbb E_{u,0}e^{x(A-i)}
\ge\cosh x.
$$

At an interior maximizer the inequality holds for all $x$: the exponential
lies above its chord through the odd integer points $-1$ and $1$, and the
linear term vanishes because the mean of $A-i$ is zero. At the endpoint
$u=1$, only $x\le0$ is used, with the corresponding one-sided inequality.
Since

$$
\int_{-\infty}^{\infty}\frac{dx}{\cosh x}=\pi,
$$

the envelope follows. The argument uses polynomial degree at most $R$ only
through the finite odd-degree sum.

## 4. Separate conditional and gauge covariances

The pointwise bound integrates against the full tilted gauge marginal:

$$
\int_0^L\frac{dt}{t}\int_0^1
\mathbb E_{s,t}|\operatorname{Cov}_U(A,B)|\,\frac{ds}{s}
\le\frac{3\pi}{2}R\frac{\lambda}{1-\lambda}\frac{L}{t_*}.
$$

Writing $a_U,b_U$ for fixed-link conditional means, the full covariance
decomposes into conditional and gauge contributions. Applying the same
calibration to the gauge covariance gives

$$
\int_0^L\frac{dt}{t}\int_0^1
\left(
|\operatorname{Cov}_{\rm g}(a_U,b_U)|
+\mathbb E_{s,t}|\operatorname{Cov}_U(A,B)|
\right)\frac{ds}{s}
\le(1+3\pi)R\frac{\lambda}{1-\lambda}\frac{L}{t_*}.
$$

No cancellation between fields, line pairs, or covariance terms is used.
Thus the fieldwise estimate permits arbitrary measurable line-pair
multipliers of modulus at most one, while the gauge term remains the
covariance of the two specified conditional means.

The estimates include charged and vacuum-null contributions, and the
$t$-endpoint remains free of an extra $\log(1/\lambda)$ factor. They do
not control intermediate masses outside the supplied rectangle or the
absolute terminal normalization.

## Limitations

1. The proof is conditional on the positive occupation polynomial,
   quaternionic projection frame, common calibration, and original gauge
   collar.
2. The parity and rank-one argument is pointwise at fixed links; it does
   not replace the separate gauge-mixture estimate.
3. $t_*$ is positive at each finite cutoff but has no supplied
   cutoff-uniform lower bound.
4. The estimate is before signed cross-sums and does not establish the
   intermediate-mass response or absolute terminal normalization.

Signed by OpenAI Codex /root/scope, under Li Botao.
