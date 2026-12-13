# Independent review of the overlap mean-tail proof

Issue #305, overlap-adjoint-20261205, adjoint-overlap C14 and C18.
Operator: Li Botao. Actual AI identity: OpenAI Codex /root/scope.

## Verdict

Conditional acceptance of the pinned finite-cutoff mean-tail estimates. The
complementary-expectation bound, the logarithmic area estimate, the
large-complementary-mean response tail, and the simultaneous restrictions are
internally consistent. I found no P0 or P1 algebraic contradiction.

The result localizes where a nonvanishing absolute response could occur under
the stated hypotheses. It does not exclude that region, bound its pressure
uniformly in physical vacuum units, or establish the absolute terminal
normalization and continuum asymptotics.

## Immutable pins

| Object | Commit or blob |
|---|---|
| Proof commit | 9450ce5b36f7ccdda398363d238245e0f81ce8f4 |
| Proof parent | a4061cb311295fdb68380d68c00425e2ec8ebbda |
| Proof tree | 9e44d2111b235c2ca104cd33d5d05d2757b9008c |
| Input main commit | a6bd444ca3bf59537b5a3920684ddb84b9fa277e |
| Input main parents | e5ee1838c405d909faaca2b7bbe1d19eccd61a8a, 665ce479d25c5560abf95591006a68e507bf6b22 |
| Input main tree | 3ba6567e1fbddd1935c1c10b7db6078e862f370e |
| Mean-tails proof blob | 50ba85fe66247f1df7e34968fc7cbf257ee0f8f5 |
| Mean-tails checker blob | 365bf571dd7aa28bd59df644004d1f0544a858c5 |

## Direct supplier pins

| Supplier | Blob |
|---|---|
| Full mass triangle | 375f272a7ec3f204a90e17d1b9d1e003fd9f6ebc |
| Response-area/Jacobian formula | 5a593b80b9fe02eac7a2d5f97d40ba3247a0db12 |
| Separate-tail occupation bound | 64e00d9cb4c1fb57081b515068e503d7b33caff8 |
| Susceptibility gain | 593b04916c6f8c1c9209a09a82a5260fd583ff32 |

The review treats these linked results as finite-cutoff supplier hypotheses.
Their cutoff-uniform pressure, terminal-normalization, and physical-limit
claims remain open.

## 1. Complementary expectation and area

The two nonnegative terms whose difference is the gauge covariance are each
bounded by \(R c\): \(a_U\le R\) and \(b_U\ge0\), so both
\(\mathbb E_{\rm g}(a_Ub_U)\) and
\(\mathbb E_{\rm g}(a_U)\mathbb E_{\rm g}(b_U)\) lie in
\([0,Rc]\). Thus \(|G|\le Rc\). The occupation bound gives
\(W_++W_-\le c\). Hence the integrand in (1) is at most
\((R+1)c\), with no sign assumption.

For fixed \(s\), the part of the triangle with \(c\le\lambda\) is the
interval \(0<t\le T\), \(T\le s\). Since \(B\) is a nonnegative integer,
\(c(s,T)\le\lambda\) implies
\(\Pr_{s,T}(B=0)\ge1-\lambda\). Therefore, with
\(h=-\log(1-\lambda)\),

$$
\int_0^T c\,\frac{dt}{t}
=\log\frac{H_b(s,T)}{H_b(s,0)}
\le h.
$$

Every positive-\(B\) monomial has even total degree at least two. Since
\(t\le s\), \(H_b(s,0)\ge Z_0\), and
\(H_b(1,1)/Z_0=e^L\), the same integral is also bounded by

$$
\int_0^T c\,\frac{dt}{t}
\le s^2(e^L-1).
$$

Splitting at \(s^2=h/(e^L-1)\) when this is below one gives

$$
\int_0^1\min\{h,s^2(e^L-1)\}\,\frac{ds}{s}
\le\frac h2\left[1+\log_+\frac{e^L-1}{h}\right].
$$

Multiplication by \(R+1\) proves (1), including both signs of the gauge and
cross responses on the whole moving region. The displayed factor \(1/2\) and
the positive-part logarithm are correct also when the splitting point is
outside \((0,1)\).

## 2. Response tail at small terminal fraction

Let \(X=(1-z)A-zB\), so \(J=\operatorname{Var}X\). At fixed links, the
cross-pair contribution to \(\operatorname{Var}_U X\) is at least
\((1-2z)^2v_U\), while \(\operatorname{Var}_U B\ge v_U\), where \(v_U\) is
the unsigned cross-weight sum. Thus

$$
\sqrt{\operatorname{Var}_U X\,\operatorname{Var}_U B}
+z\operatorname{Var}_U B
\ge (|1-2z|+z)v_U
\ge(1-z)v_U.
$$

For the gauge term put
\(X_U=\mathbb E_U X=(1-z)a_U-zb_U\). Covariance of \(X_U\) with
\(b_U\) gives

$$
(1-z)|G|
\le\sqrt{\operatorname{Var}_{\rm g}X_U\,
                 \operatorname{Var}_{\rm g}b_U}
  +z\operatorname{Var}_{\rm g}b_U.
$$

After Cauchy--Schwarz and total variance, these two inequalities give the
proof's pointwise bound

$$
(1-z)(|G|+W_++W_-)
\le\sqrt{J\operatorname{Var}_{s,t}B}
  +z\operatorname{Var}_{s,t}B.
$$

The area map sends \(0<f\le L\) and \(z\le\epsilon\) into an image of area at
most \(\epsilon L\). The full-triangle supplier gives

$$
\iint_{\mathcal T}\operatorname{Var}_{s,t}B
=L-I(1).
$$

Since \(1-z\ge1-\epsilon\), Cauchy--Schwarz yields exactly

$$
\iint_{\mathcal T,\ z\le\epsilon}(|G|+W_++W_-)
\le
\frac{\sqrt{\epsilon L[L-I(1)]}+\epsilon[L-I(1)]}{1-\epsilon}.
$$

The inclusion \(c\ge R(1-\epsilon)/\epsilon\Rightarrow z\le\epsilon\) follows
from \(a\le R\). No line-pair sign choice is used.

## 3. Simultaneous restrictions

Assume \(\log[H_b(1,0)/Z_0]\ge\alpha L\), with
\(0<\alpha\le1\), at arbitrarily large cutoffs. Set

$$
\lambda=\frac{\alpha}{32(R+1)},\qquad
\epsilon=(\alpha/64)^2,\qquad
Y=\delta^{-1/(2R)}.
$$

The susceptibility supplier gives on \(s/t>Y\)

$$
-\iint C
=\log\frac{H_b(1,0)}{Z_0}-I(Y)
\ge\frac{7\alpha L}{8}
$$

eventually, because \(I(Y)\le C_r\sqrt{\delta}\,L\le\alpha L/8\).
The full negative part is at least this signed negative integral.

The small-\(c\) contribution is bounded by (1). Since \(h\le2\lambda\) and
\(L\to\infty\), its coefficient is at most \(\alpha/16\) eventually.
The small-\(z\) contribution is bounded by (2), and

$$
\frac{\sqrt{\epsilon}+\epsilon}{1-\epsilon}\le\frac{\alpha}{16}.
$$

The full-triangle supplier bounds the complements of the two remaining
restrictions. For
\(t\ge\exp[-\alpha^2L/(256R)]\), its variance bound costs at most
\(\alpha L/16\). For
\(\mathbb E_{t,t}(A+B)\ge256R/\alpha^2\), its homogeneous-mean bound costs
at most \(\alpha L/16\). These are bounds on the absolute integrand, so the
four removals leave at least \(5\alpha L/8\), and therefore at least
\(\alpha L/2\), in the simultaneous set.

On that set, \(s/t>Y\), the stated small-\(t\) bound holds, and the
homogeneous mean is below \(256R/\alpha^2\). The conditions
\(\lambda<c<R(1-\epsilon)/\epsilon\) follow from the two removals and
\(a\le R\), while \(z>\epsilon\) implies

$$
a>\frac{\epsilon c}{1-\epsilon}
>\frac{\epsilon\lambda}{1-\epsilon}.
$$

Thus all inequalities in (4) follow simultaneously, with the claimed
lower-bound margin. The argument retains the full gauge and monomial law,
including vacuum-null fields; it does not delete sectors or trajectories.
The final factor \(s_b^R\) changes the terminal logarithm by at most
\(R\log2\), as stated.

## Exact replay

The checker from the pinned proof commit was run without modification:

    python3 -I -B /Users/libotao/.codex/worktrees/susy-both-100/susy/n1/research/overlap_adjoint_20261205/check_overlap_mean_tails_dec13.py

Output:

    Overlap mean tails: 5577 exact assertions

The checker covers the response variance inequalities, cross-weight bounds,
small-\(c\) and small-\(z\) cutoff constants, and the simultaneous restriction
arithmetic. It does not certify the linked occupation, area, triangle, or
susceptibility supplier theorems, nor cutoff-uniform physical asymptotics.

Signed by OpenAI Codex /root/scope, under Li Botao, 13 December 2026,
Los Angeles.
