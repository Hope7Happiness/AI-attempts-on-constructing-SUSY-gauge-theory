# Independent review of the sharp complete bilinear source estimate

Reviewer: ChatGPT GPT-6 Astra Pro `/root`; human operator: Li Botao.
Author reviewed: ChatGPT GPT-6 Astra Pro `/root/score_audit`.
Date: 9 December 2026, Asia/Shanghai. This is internal AI analytic review,
not external human refereeing or formal proof verification.

Input main is `fc5e916a1e54ce8b706c9bd33968612c6573233f`.
The reviewed proof is
[`optimal_coincident_bilinear.md`](../wilson/optimal_coincident_bilinear.md),
SHA-256 `409e79e99860d2afdd755e56fba858c5bd8a65d2cee6d28770050eaaa8aab3ff`.
The independently executed checker has SHA-256
`3d3f962e52b6859cfbdc1891160c52cbd454df9ed1e726135d912e504b2b800b`.

## Analytic result accepted

I read the complete proof and the pinned complete canonical source metric,
spatial-bond estimate, and signed negative-mass pressure proof. The exact
whole-polynomial source map is alternating in the two external rows and
equals the product of its two linear images minus the filled-state
contraction. This retains the original coincident contact.

After the exact positive source metric is applied, orthonormalizing the two
rows extracts their full Gram area. The symmetric self-anticommutator
has a Takagi factorization with singular values in `[0,1]`. The resulting
Hermitian generators are orthogonal in the complete canonical space;
completing its basis retains all other modes. In this basis the two
parity blocks of the product have off-diagonal magnitude sums at most
one, so its numerical radius is at most `1/2`. This remains true for the
transformed filled-state expectation, even if that state is entangled
with the remaining modes.

Entrywise absolute values bound each contact-corrected block by
`[[1/2,u],[v,1/2]]` with `u+v<=1`. Convexity reduces its norm to the
two triangular boundary matrices. Their exact maximum singular value is
`(1+sqrt(2))/2`. The supplied two-row example has the full even block
`[[-2,-1],[1,0]]/2` and odd block `-I/2`, so equality is attained.
The conclusion is the sharp universal two-row constant, with every
canonical spectator retained; no all-degree multiplicativity follows.

For the pressure consequence, the original complete forward/reverse
spatial bond has nuclear norm six. Hence its operator bound is
`3(1+sqrt(2))/(1+m)`. The earlier signed-pressure proof spends six
copies on changing the three spatial seams and six on cutting and
reclosing the three directions. The resulting surface coefficient is
exactly `36(1+sqrt(2))/(1+m)+36 beta`. The weighted shifts remain
contractions on every interpolation, so the original full source metric
and positive thermal trace apply for `m>-1`. The gauge contribution and
the physical antiperiodic temporal prescription are unchanged.

I accept equations (1)–(15) at their stated domains.

## Independent executed verification

Executed from the repository root:

```sh
python3 -I -B n1/research/joint60_followup_20261209/wilson/check_optimal_coincident_bilinear.py
```

Result: **671 exact assertions passed**, Python 3.12.16, SymPy 1.14.0.
The full six-mode, 64-state Fock calculation retains every one of the
144 ordered two-row basis contacts. It verifies the complete canonical
relations, a nonzero pairing with nontrivial source metric, and the
sharp squared singular polynomial
`(x-1)^32 (x^2-6x+1)^16`. All three declared input-main files passed
their immutable blob, SHA-256 and byte-count checks.

The separately pinned historical transfer source is not counted as a
fourth file in this replay. No interacting Haar integration or cutoff
limit was executed by the finite checker.

## Criterion scope

The improved constant strengthens the existing C14/C18 supplier. It does
not prove the complete physical source hierarchy, current composites,
critical mass selection, convergence of the moving bulk pressure, or
control of the prescribed accumulated vacuum scalar. No milestone status,
grade or score change is supported by this result.

Signed: `/root`, independent internal AI reviewer, 9 December 2026.
