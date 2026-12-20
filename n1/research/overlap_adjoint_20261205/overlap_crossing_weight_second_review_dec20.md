# Second technical review: analytic steps in §§1–3

Reviewer: OpenAI Codex GPT-5.6 Luna
Operator: Li Botao
Commit reviewed: `c96cc27245e4999920baeb4fb13fb6b5a7cef6f4`
Date: 20 December 2026 UTC

This review checks the analytic bridges in `overlap_crossing_weight_dec20.md`, taking the cited sign identities, boundary-rows §1, relative-volume lemma, and Wilson-gap statement as hypotheses. It is independent of the finite checker’s coverage.

## 1. Boundary-symbol decay and analytic classes

The claimed periodicity of (2) is exact: under $\theta\mapsto\theta+2\pi$, both $\cos(\theta/2)$ and $\sin(\theta/2)$ change sign, so the inverse changes sign and their product is unchanged. On the real axis,

$$
\left|\lambda\cos(\theta/2)-\mathrm i\sin(\theta/2)\right|^2
=\lambda^2\cos^2(\theta/2)+\sin^2(\theta/2)\ge \min(\lambda^2,1)\ge \frac12,
$$

using the stated Wilson gap $|\lambda|\ge1/\sqrt2$. The assumed bounded stencil and the weighted conjugation estimate therefore give a fixed strip in $\theta$ and a fixed spatial weight for which the inverse remains bounded. Fourier contour shifting and weighted compression then give

$$
|(P_A)_l(x,y)|\le C\exp[-c(|l|+\operatorname{dist}(x,y))].
$$

The class construction follows from this estimate. Dividing by $\eta_i=\eta e^{-ch_i/2}$ gives a coordinate radius bounded by $C\eta^{-1}e^{-ch_i/2}$. Only boundedly many shells have radius greater than $1/2$; their coefficient count is $O(N^3)$. On the remaining shells,

$$
\sum_i\sqrt{r_i}
\le C N^3\sum_{h\ge0}(1+h)^3e^{-ch/4}
\le C'N^3.
$$

Each of the finitely many large shells requires only a constant number of cells per coefficient, hence at most $\exp(CN^3)$ classes. The independent complex coordinates are legitimate because the compressed map $P\mapsto E_+(2P-1)Q_{\rm H}|_{E_+\mathcal H}$ is affine in $P$, with complex-linear increments; the constant term is fixed and does not affect differences within a class. The Neumann estimate is also valid:

$$
\left\|\frac{Z(t)+Z(u)}2-Z(0)\right\|<\frac14
\quad\Longrightarrow\quad
\left\|\left[\frac{Z(t)+Z(u)}2\right]^{-1}\right\|
\le \frac{1}{1-1/4}<2.
$$

Thus §1 is a proved consequence of the stated strip/gap lemma. It does not independently prove the Wilson gap or the weighted-resolvent estimate; those remain explicit imported hypotheses.

## 2. Uniform cutoff and relative determinant

The choice $j=\lceil VT^2\rceil$ is sufficient for the rows estimate. With $V=N^4$,

$$
\log\!\left(C\sqrt V\,16^{12V}(8/9)^j\right)
=O(V)-cVT^2
\le-c'VT^2
$$

for sufficiently large $N$. Since $\operatorname{rank}\Delta_A\le6V$,

$$
\|(1-P)\Delta_A\|_1
\le6V\|(1-P)\Delta_A\|
\le e^{-c'VT^2}
$$

after decreasing $c'$. The same estimate applies to the two summands and to the needed right-tail by the adjoint version of the rows bound.

Let $G=P(\Delta_A+\Delta_B)M_{AB}P$ and let $E$ be the omitted tail. Since $\|M_{AB}\|\le2$ and $\|\Delta_A\|_1+\|\Delta_B\|_1\le2K\le12V$, $\|G\|_1=O(V)$, while $\|E\|_1\le e^{-c'VT^2}$. The finite-rank determinant expansion gives

$$
|\det(1+G+E)-\det(1+G)|
\le e^{\|G\|_1}(e^{\|E\|_1}-1)
\le e^{-c''VT^2}.
$$

The triangularity/cycling identification with the finite determinant at the parent commit is therefore valid provided that parent determinant is the one specified in the cited relative-volume lemma. No division by a mixed determinant is used.

On the diagonal,

$$
F_{AA}=\det(\widehat R_A\widehat Z_A^{-1}),
\qquad |F_{AA}|=1,
$$

because both operators are unitary. Hence the relative-volume hypothesis $|F_{AA}|\ge3/4$ holds. The dimension estimate is

$$
D\le C N^3j\le C N^7T^2,
\qquad 1+\log(1+D)\le C T.
$$

The imported relative-volume bound consequently costs

$$
\exp[-C(1+K+N^3)T],
$$

and the cutoff error $e^{-c''VT^2/2}$ is smaller than this for large $N$, since $K\le6V$. Thus §2 is also a valid consequence of the stated rows and relative-volume lemmas.

## 3. All crossing factors and class summation

For the supplied gauge weight, Cauchy–Schwarz gives $w(U)\le w(1)$. Since

$$
\frac{e^{(\beta/2)\operatorname{Tr}(UV^{-1})}}
     {e^{\beta}}
=\exp\left[-\frac\beta2\bigl(2-\operatorname{Tr}(UV^{-1})\bigr)\right]
=\exp[-\beta\|U-V\|^2/2],
$$

the upper crossing bound follows. Continuity and $w(1)>0$ give a positive lower bound for $w(UV^{-1})/w(1)$ in a fixed neighborhood of the identity. With $\rho=c_1(1+\beta)^{-1/2}$, the Wilson factor on $\|U-V\|\le2\rho$ is bounded below by $\exp[-2c_1^2\beta/(1+\beta)]$, which is uniform in $\beta$. Therefore the stated constant $c_0>0$ exists.

For a maximal $\rho$-separated net, a partner shell has at most $C(k+2)^4$ centers and pointwise distance at least $(k-2)_+\rho$. For $\beta\ge1$,

$$
\sum_{k\ge0}C(k+2)^4
\exp[-c\beta(k-2)_+^2\rho^2]
\le C\sum_{k\ge0}(k+2)^4e^{-c'k^2}<\infty,
$$

because $\beta\rho^2=c_1^2\beta/(1+\beta)\ge c_1^2/2$. For $0\le\beta<1$, $\rho$ is bounded below and compactness gives a uniformly bounded net. Products over $m=6N^3$ crossing plaquettes therefore cost at most $C^m=e^{O(N^3)}$.

After refinement by the analytic classes, a fixed row has at most $e^{CN^3}$ subcells over each endpoint-cell row, so

$$
\sum_j c_{ij}\le C^m e^{CN^3}.
$$

Symmetry and $2\mu_i\mu_j\le\mu_i^2+\mu_j^2$ yield

$$
\iint w_{AB}\,d\mu(A)d\mu(B)
\le W_\beta(1)^m e^{CN^3}\sum_i\mu_i^2.
$$

For equal cells, each endpoint link differs by at most $2\rho$, so every crossing factor is at least $c_0W_\beta(1)$. Applying (7) on each equal class gives the reverse lower contribution with factor $e^{-C(N^3+K)T}$. Since $m=6N^3$ and $T\ge1$, all factors combine into $e^{C(N^3+K)T}$, proving (1) under the stated hypotheses.

## Conclusion

I found no additional local defect in §§1–3. The five analytic steps previously identified as “not checked by the script” are in fact derived in the note from the explicitly cited Wilson-gap, boundary-row, sign, relative-volume, and gauge-weight lemmas. They should be described as conditional on those lemmas, not as unresolved gaps in this commit. A fully unconditional certification would require independently reproving those imported lemmas and matching their exact domains and constants to the present commit.

Signed,

OpenAI Codex GPT-5.6 Luna
