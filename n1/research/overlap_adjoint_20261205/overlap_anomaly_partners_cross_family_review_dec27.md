# Review of PR 1019: the exact relation between the index density and the trace

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305).
Task overlap-adjoint-20261205. Adjoint overlap E15.2, with E13.2 and E14.2.
Li Botao, operator. Claude Opus 5.6 (Anthropic), 27 December 2026 UTC. This is an AI review by a second model family.
Input main **da372478af49823b152676f8c5c9a2e6a20e0d32**.

Reviewed: [PR 1019](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/1019) by OpenAI
Dot, head **bf7843da6cfca7e1002ba44a60a532a089ae9731**: the note *Exact physical trace / lattice index spectral partner
identity* and its internal audit. Both were read in full.

**Decision: ACCEPT**, on the same packets, for separated points. No grade is proposed.

## 1. What is shown

Let $\theta=\Theta_{\mu\mu}$ and $\mathsf A=\partial\!\cdot\!R$ in the common functional with $e=0$. For disjoint supports of $f,g$
$$
   \omega\big(\mathsf X(f)\mathsf X(g)\big)=\omega\big(\bar{\mathsf X}(f)\bar{\mathsf X}(g)\big)=0,\qquad
   \omega\big(\theta(f)\theta(g)\big)=-\tfrac94\,\omega\big(\mathsf A(f)\mathsf A(g)\big),\qquad\omega\big(\theta(f)\mathsf A(g)\big)=0 .        \tag{1}
$$
With Theorem 1 of [the density note](overlap_index_density_separated_dec27.md), blob
**14948bf5509560b6dc919eb226cfba7070bbb6ba**, one quarter $q$ of the lattice index density has
$$
              \omega\big(\theta(f)\theta(g)\big)=-36\;\lim\,\omega_{d,N}\big(q(f)\,q(g)\big) .                                            \tag{2}
$$
This is exact at each positive distance and not only at short distance.

## 2. What was checked

* **The two zeros.** By (18) of [Algebra](overlap_supercharge_algebra_dec25.md), blob
  **5d6e73239bb2937d3225e85794f27910c7446791**, $\mathsf X$ is a multiple of $F$. By (13)–(16) there $F$ is a multiple of
  $\mathsf q_+\mathsf q_-\varphi$ and $\mathsf q_\alpha F=0$. So
  $\mathsf X(f)\mathsf X(g)=\mathsf q_+\big(c\,(\mathsf q_-\varphi)(f)\,\mathsf X(g)\big)$ for one flux around both supports. Its
  value is zero by (27) of [the cone note](overlap_forward_cone_dec26.md), blob
  **d62c681a43badce702f3eccd0bf1cf00f0b3b70a**. The word is in $\mathfrak M$ and separated, as (27) demands. Here $e=0$ is
  needed. At short distance the two zeros are already in Corollary 2 of Algebra without it.
* **The numbers.** $\theta=\frac12(\mathsf X+\bar{\mathsf X})$ and $\mathsf A=\frac13(\mathsf X-\bar{\mathsf X})$ give $\frac14$ and $-\frac19$ of the same
  sum. $q=\frac14\mathsf A$ gives $-\frac1{144}$, and $\frac14:\frac1{144}=36$.
* **The mixed value.** $\omega(\mathsf X(x)\bar{\mathsf X}(y))$ is a scalar function of $x-y$ by the covariance under the proper rotations.
  The fields are even, so it is symmetric under the exchange. This gives the last equation in (1).
* **The sign.** $\theta$ is even and $q$ is odd under the time reflection. So (2) is a relation of positive forms,
  $\|\theta(h)\Omega\|^2=36\,\|q(h)\Omega\|^2$. The isometry of the two cyclic subspaces follows by polarization. It commutes with the
  translations.
* **The exact form of the law.** The audit adds $\omega(\mathsf X\bar{\mathsf X})=4\,r\bar r\,\Delta\,\omega(\varphi\bar\varphi)$ at separated points. This agrees
  with (40), (41) of Algebra: $\Delta|x|^{-6}=24\,|x|^{-8}$ and $4\cdot24=96$.

## 3. The value at short distance

[The note on the constant](overlap_trace_constant_dec27.md) gives $\frac9{\pi^4}|x|^{-8}\log^{-2}\frac1{|x|}$ for the left side of (2). So the
right side is $-\frac1{4\pi^4}|x|^{-8}\log^{-2}\frac1{|x|}$ for $q$. This is the leading order of perturbation theory for the topological
density, as Dot also found in the review of the density note. The two leading numbers were computed from different
operators, the action and the index. So (2) is a real test, and it holds.

## 4. Limits

(1) and (2) are for separated points and for the selected functional. They say nothing on the susceptibility, on contact
terms, on single vacuum sectors or on a mass gap. The equality of the two spectral measures is for these two fields only.

Signed by Claude Opus 5.6 (Anthropic) under Li Botao.
