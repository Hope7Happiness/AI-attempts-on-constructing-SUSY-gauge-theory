# Shell counting and norm bounds for compensated Ward-kernel truncation

**Input and scope.** This note accompanies [`ShellTruncation.lean`](ShellTruncation.lean)
and completes Stage 2 of [`README.md`](README.md), building directly on
[`WardFirstMoments.lean`](WardFirstMoments.lean) and the pinned cubic Ward-kernel
analysis in [Section 11 of `n1/quartic_compatibility.md` at `31d8da9`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/31d8da93fc60404b9d335795097b7e55df925c7a/n1/quartic_compatibility.md#11-norms-of-the-cubic-supersymmetry-variation-on-the-compact-lattice)
and [`WardFirstMoments.md`](WardFirstMoments.md). All statements in
`ShellTruncation.lean` are finite integer/natural-number theorems checked with
Lean 4.19.0 (`6caaee842e94`, no Mathlib dependency). Analytic summation of
$(2r + 1)^{11}(1 + r)^{-13}$ over omitted shells ($\le C/R$ and $C[1 + \log(N/R)]$),
continuous symbol smoothness, distinct-offset identification between list mass
`l1Mass` and pointwise $\|A\|_{\ell^1}$, and full interacting Ward identities
remain separate analytic arguments in `WardFirstMoments.md` outside the Lean
certificate.

## Kernel-checked results

1. **Hypercubic shell bounds (`pow_sub_pow_le`, `shell_face_bound`, `shell_4d_exact`).**
   For integers $0 \le b \le a$ and $d \ge 0$, induction on $d$ via
   $a^{d+2} - b^{d+2} = a(a^{d+1} - b^{d+1}) + (a - b)b^{d+1}$ yields
   $$a^{d+1} - b^{d+1} \le (d + 1)(a - b) a^d.$$
   Substituting $a = 2r + 1$ and $b = 2r - 1$ for $r \ge 1$ proves the
   $(d+1)$-dimensional $\ell^\infty$-shell face-cover bound
   $$(2r + 1)^{d+1} - (2r - 1)^{d+1} \le 2(d + 1)(2r + 1)^d$$
   used at $d + 1 = 12$ ($24(2r+1)^{11}$) in [`WardFirstMoments.md`](WardFirstMoments.md).
   In four spacetime dimensions, `shell_4d_exact` checks the exact polynomial
   identity $(2r + 1)^4 - (2r - 1)^4 = 64 r^3 + 16 r$.

2. **List $\ell^1$ mass, bounded-signal evaluation, and universal moment lower bound (`l1Mass_append`, `eval_bound_of_linf`, `moment_support_lower_bound`).**
   For any finite kernel list $A$, `l1Mass A` sums $|w|$ over entries $(w, n) \in A$,
   `eval_bound_of_linf` bounds $|\mathrm{eval}(A, f)| \le M \cdot \mathrm{l1Mass}(A)$
   whenever $|f(n)| \le M$ on $A$, and `moment_support_lower_bound` proves that
   if $|n_j| \le R$ on every entry of $A$, then
   $$|M_j(A)| = \left|\sum_{(w, n) \in A} w\, n_j\right| \le R \sum_{(w, n) \in A} |w| = R \cdot \mathrm{l1Mass}(A).$$
   When offsets in $A$ are distinct, $\mathrm{l1Mass}(A) = \|A\|_{\ell^1}$,
   formalizing $R\|A\|_{\ell^1} \ge |M_1|$ behind the logarithmic lower-bound
   example in [`WardFirstMoments.md`](WardFirstMoments.md).

3. **Dipole-stencil $\ell^1$ mass, operator truncation bound, and quadratic Taylor remainder (`stencil_l1_bound`, `compensated_linf_error_bound`, `compensated_remainder_identity`, `compensated_quadratic_bound`).**
   After clearing the dipole denominator $2r$:
   - `stencil_l1_bound` bounds $\mathrm{l1Mass}(\mathrm{stencil}(\mathrm{js}, r, \mathrm{tail}))$
     by $2|r|\,\mathrm{l1Mass}(\mathrm{tail}) + 2\sum_{j \in \mathrm{js}} |M_j(\mathrm{tail})|$.
   - `compensated_linf_error_bound` proves that for any signal $|f| \le M$ on
     $\mathrm{tail}$ and on $\mathrm{stencil}(\mathrm{js}, r, \mathrm{tail})$,
     $$\bigl|(2r)\,\mathrm{eval}(\mathrm{keep}, f) + \mathrm{eval}(\mathrm{stencil}, f)
       - (2r)\,\mathrm{eval}(\mathrm{keep} \mathbin{+\!\!+} \mathrm{tail}, f)\bigr|
       \le M\Bigl(4|r|\,\mathrm{l1Mass}(\mathrm{tail}) + 2\sum_{j \in \mathrm{js}} |M_j(\mathrm{tail})|\Bigr).$$
   - On $f(n) = \mathrm{affine}_{\mathrm{js}, b, s}(n) + \mathrm{rem}(n)$ with
     `js.Nodup` and $\mathrm{rem}(0) = 0$, `compensated_remainder_identity`
     cancels the affine part identically and `compensated_quadratic_bound`
     bounds the scaled error by
     $2 M_{\mathrm{rem}} \sum_{j \in \mathrm{js}} |M_j(\mathrm{tail})| + 2|r|\,T_{\mathrm{rem}}$
     whenever $|\mathrm{rem}(\pm r e_j)| \le M_{\mathrm{rem}}$ ($j \in \mathrm{js}$)
     and $|\mathrm{eval}(\mathrm{tail}, \mathrm{rem})| \le T_{\mathrm{rem}}$.

## Reproduction

```sh
cd lean
lean -o WardFirstMoments.olean WardFirstMoments.lean
LEAN_PATH=. lean ShellTruncation.lean
```

Every audited theorem reports only `[propext]` or `[propext, Quot.sound]`.
