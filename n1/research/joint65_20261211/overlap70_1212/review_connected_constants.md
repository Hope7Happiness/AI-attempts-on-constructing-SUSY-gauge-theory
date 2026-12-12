# Independent review of the exact connected-tree improvement

Human operator: Li Botao. Author reviewed: ChatGPT GPT-6 Astra Pro,
`/root/overlap_closure`. Distinct internal AI reviewer: ChatGPT GPT-6
Astra Pro, `/root`. Date: 12 December 2026, Asia/Shanghai.
Workstreams: Issues #305 and #134.

**Accept the sharper constants at their stated fixed-background scope.**
No canonical score change is justified by this bounded improvement.

## Exact reviewed files

| File | Git blob | SHA-256 |
|---|---|---|
| `sharper_connected_bounds.md` | `33507eb9d20ddd65dd90fe37b1e4abb28999b447` | `9ff6ccef5e348e604153ce97ee3b91ccaec8892514ecf01fc0f04cb2e96581b3` |
| `check_connected_constants.py` | `ca2e1af3d853e1363d4cfaf6707ae37bf621b3e8` | `b4652a59d809c0f921dd04194ccf0649d38ad5021fd95aa16f2eb774c953eb10` |

The underlying complete Gaussian, translation, finite real jets and
fixed-background dependency hypotheses have the separate
[connected/dependency review](connected_dependency_review.md). The
new majorant neither strengthens those hypotheses nor supplies them.

## Independent derivation

The Prüfer degree enumeration gives

`sum_T product_v degree(v)! = (n-2)! binom(3n-3,n-2)`.

The rooted norm has `n` vertex-root and `n-1` path-root choices.
Thus its `n=2` coefficient is `3/2`, not `1`. A planted vertex with
`k` children contributes `k+1` after division by child permutations.
Its sum satisfies `JE=t(1-t)^2`, while the full rooted sum is

`E/(1-t)+t^2/(2J)=(t-t^2/2)/J`.

The positive branch has `0<=t<1/3` for `JE<4/27`, proved by monotone
iteration from zero. The ratio to `E` increases to `15/8`.
Together with `E<=2 epsilon`, this proves the complete bound
`15 epsilon/4` on the larger strict domain `27 J epsilon<2`.
Its strict radius allows the convergent logarithm to be exponentiated
back to the exact finite Berezin integral, retaining the scalar branch.

On the old domain, `JE<=1/16<121/1728`, so `t<1/12`. Substitution
gives `2*(1-1/24)/(1-1/12)^2=276/121`. For the full fixed-reference
marked difference the positive derivative is `1/(1-3t)`. Telescoping
one distinguished original interaction therefore gives `8 epsilon/3`,
including both kinds of roots and every retained source coefficient.

I independently executed `check_connected_constants.py`: 280392
labeled trees, 72 formal coefficient identities, 14 incidence sums,
six rational bounds and eight negative controls passed. The checker
explicitly rejects the missing path-root coefficient. The convergence
and nonzero scalar conclusions use the analytic argument above.

The result applies to all prescribed finite real jet orders under
the source hypotheses. It is not complex analyticity of a smooth
collar, a finite functional gauge-dependency theorem for the averaged
conditional law, or an estimate in the physical critical source norm.
The missing compact complement, normalized physical source ratios and
arbitrary-depth input remain unchanged. No field or source is removed.

Signed: `/root`, distinct internal AI analytic and scope review.
