# Independent technical review: overlap row resolvent

Issue #305, `overlap-adjoint-20261205`.

Input base: `cafb63c257cbaeed40dd4ef8a0c57cba8c44b615`.
Technical commit: `64216dc1b0ec688a483c9444d545afa0e91c4a7a`.
Proof blob: `fbf0bdd2f870a54dccfdd997d05cca1f68a5e608`.
Checker blob: `5bbb3a9279c6cc0e2daa5283b0d77df068e6396e`.

Human operator and proof author: Li Botao, OpenAI Codex GPT-6 `/root`.
Independent reviewer: GPT-5.6 Luna within Codex, `/root/luna_verification`.

## Exact replay

```text
python3 -I -B n1/research/overlap_adjoint_20261205/check_overlap_row_resolvent_dec21.py
```

Receipt: `PASS 36069 exact assertions`.

## Technical audit

The resolvent statement is scoped to the common event, (2\epsilon\le t\le1),
all physical column arrays, and the displayed site-mean versus site-supremum
norms. The error terms have the stated limiting behavior at
(t=\ell^5\epsilon) and (t=\beta^{-3/5}); both scales eventually satisfy
the lower cutoff. No inverse at zero is used because the resolvents carry
(\pm i t).

The free kernel argument uses the scalar lower symbol bound on the principal
momentum cube, dyadic cutoffs, six integrations by parts, and signed thermal
periodization. The block kernel (Cu^3(1+u|z|)^{-6}) is summable in four
dimensions, giving the (C/u) operator sum. The span factors
(\min(1,hu)) are consistent for one and two differences; the dyadic
Cauchy--Schwarz reduction gives the stated (\sqrt{hk}) bound. Seam shifts
preserve the row norms and the fixed spin-copy tensor factor has no cost.

The perturbation is split in Duhamel order as
(\widetilde A-A_{\rm f}=B_1+B_2). The trial equation is ordered correctly:
with (L=(A_{\rm f}\pm it)^{-1}) and
(v=(1+LB_1)^{-1}tLu), one obtains

```text
(tilde A +/- i t) v = t u + B_2 v.
```

The (B_1) estimate is controlled in the auxiliary shift norm, while (B_2)
is controlled only in the site mean. The first sign-extension integral keeps
the free evolution in the correct order and moves only the required
difference through it. The second integral is placed in (B_2), and the
two-hop bound uses the cited (Y,Y') fourth-moment estimate and discrete
Holder contraction. No commutation of (L) with the free spin evolution is
needed. The final invariant-subspace intertwining transfers the trial bound
to (F^\dagger(A\pm it)^{-1}W).

The checker validates periodization and seam inverses, kernel commutation and
norm bounds, ordered two-difference identities, dyadic one- and two-span
sums, noncommuting spin factors, the ordered trial inverse, residual
propagation, inverse bound, sign exchange, and the exact lifted physical
kernel. It does not independently establish the common-event probability,
the free-anchor symbol bound, the smooth sign-extension integrals, the
extension estimates for (J), or the physical coisometry and intertwining
hypotheses.

## Verdict

No finite sign, order, derivative, seam, mean-versus-supremum, or discrete
Holder contraction defect was found. The resolvent estimate is technically
consistent at its stated scope and remains conditional on the cited event,
free-kernel, extension, and physical-overlap hypotheses.

Signed independently by `/root/luna_verification`, GPT-5.6 Luna within Codex.
