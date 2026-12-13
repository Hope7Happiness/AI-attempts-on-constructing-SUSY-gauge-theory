# Review #305: two-sided quartic saturation for the massless overlap

Input main: 4d413d93ca41d08c62a32c84c171d4df2f80897e
Input tree: 9f77280ff27b92d54daa2fea7cfdf5cc1a3590d7
Reviewed commit: 80f9db03cbc902aa8969f028ecc78db99269da03
Parent: 62440884a3d99b36807fccc7e57f3b58b1a79dcc
Reviewed tree: 9378127c943123cf685aa990c8b118f6d3e542fc

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.
Disclosure: this is a separate downstream review of the quartic-saturation proof. The cited issue #305 proposal and joint diagnostics are attributed inputs, not independent evidence; earlier upstream review roles are disclosed.

## Verdict

The pinned checker passes 5266 exact checks. The charge-frame minor identities, nullity-four saturation, weighted Gram bounds, translation averaging, repeated-pair inequality, two separate first-mark costs, and projected converse are algebraically consistent.

Accepted for the stated conditional result: with the full massless doubled polynomial, all $24V$ tag slots, the original positive vacuum gauge law in the original Pfaffian orientation, $L_4=(\sum_{i\ {\rm tags}}w_i^4)^{1/2}$, and the cited suppliers, the three bounds in (1) hold. The equal-weight lower bound gives the stated converse for bounded quartic coefficient and for vanishing quartic difference after the $24^{-1/4}$ rescaling.

No finite algebraic contradiction was found. The result is conditional on the massless exterior, narrow-mark, weighted-exterior, spread-exterior, full-exterior-mark, first-mark, all-rank, and massless-visibility inputs. It does not prove the required susceptibility bound, terminal normalization, C14/C18, D01, or a zero-mass physical source ratio.

## Attribution and proposal pin

The proof credits the Li Botao and ChatGPT GPT-6.2 proposal at [#7682346045](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7682346045). The staged `github_7682346045.txt` has Git blob SHA-1 `7a40abab48dae865f70f710650b77802f4b1b447` and SHA-256 `628ff0db8b5b42989bf59da6de7509b0a6910845ea43126c7aee2634b62cbf1d`. The separate joint diagnostics at [#7682357267](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7682357267) are not counted as independent evidence here.

## Pins and replay

| path | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_quartic_saturation_dec13.md` | `397acd0e2b7d16fecad1773d5dcbeca28651e754` | `a135d074ef509f5ce326d7c082e8d6dfd6424958e1a6a7876ba868271bfaa79d` |
| `n1/research/overlap_adjoint_20261205/check_overlap_quartic_saturation_dec13.py` | `3055c19c743bb2d9b97445f61adf342559a94eff` | `f5dd832c17aa4fd31754b46630625b2489f215c611c9948595aed7b04119beab` |
| `n1/research/overlap_adjoint_20261205/overlap_massless_exterior_dec13.md` | `7ea31675f758fb8adeeb19253ff631513f9a35c9` | `44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910` |
| `n1/research/overlap_adjoint_20261205/overlap_narrow_mark_dec13.md` | `da31433a12b5ad56f579bb48db40773a2e69ab41` | `f6ca97c734f38543505b53333e1dd756231727a103d402f3b8b424c7d0ea62d9` |
| `n1/research/overlap_adjoint_20261205/overlap_weighted_exterior_dec13.md` | `ff9787938832dd1b5bed0802442d55030bd38ad9` | `141c98063c15ed1e846a7519d8e0400a9047b05932fa97ef42dcdb14dd2942ba` |
| `n1/research/overlap_adjoint_20261205/overlap_spread_exterior_dec13.md` | `91a0515ce69ca5dcd91d6e96d913c84edc490992` | `e0e7ad9a3361cf718872b9dd499e410ecd53752e89feeed6b15a6792e746819c` |
| `n1/research/overlap_adjoint_20261205/overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `n1/research/overlap_adjoint_20261205/overlap_first_mark_inverse_dec13.md` | `e9a2cf1ef15e971efda334607664b083d1acb117` | `552afd1a013412333bf47fc6458bd0baf64fc8bc750d9faae2346c2b6aaf480e` |
| `n1/research/overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `n1/research/overlap_adjoint_20261205/overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' 80f9db03cbc902aa8969f028ecc78db99269da03
git diff --check 62440884a3d99b36807fccc7e57f3b58b1a79dcc 80f9db03cbc902aa8969f028ecc78db99269da03
git show 80f9db03cbc902aa8969f028ecc78db99269da03:n1/research/overlap_adjoint_20261205/check_overlap_quartic_saturation_dec13.py | python3 -I -B -
~~~

~~~text
80f9db03cbc902aa8969f028ecc78db99269da03
9378127c943123cf685aa990c8b118f6d3e542fc
62440884a3d99b36807fccc7e57f3b58b1a79dcc
Overlap quartic saturation: 5266 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as F
from itertools import combinations
from math import prod

checks = 0
for v in ((F(1, 5), F(1, 3), F(2, 3)),
          (F(1, 7), F(2, 7), F(4, 7), F(5, 6)),
          (F(0), F(1, 4), F(3, 5), F(1))):
    p0 = prod(v)
    p2 = sum((1-v[i])*prod(v[j] for j in range(len(v)) if j != i)
             for i in range(len(v)))
    if p0:
        positive = [(i, (1-v[i])*prod(v[j] for j in range(len(v)) if j != i)/p2)
                    for i in range(len(v)) if v[i] > 0]
        assert p2/p0*sum(prob/(1-v[i]) for i, prob in positive) == sum(1/x for x in v if x > 0)
        checks += 1
    zeros = sum(x == 0 for x in v)
    if zeros:
        assert p2 == (prod(x for x in v if x) if zeros == 1 else 0)
        checks += 1

for values in ((F(1, 3), F(2, 5), F(7, 6)),
               (F(1, 7), F(3, 7), F(5, 7), F(9, 8))):
    lhs = sum(x*x for x in values) + 4*sum(x*y for x, y in combinations(values, 2))
    assert lhs >= sum(values)**2
    checks += 1
    for c in (F(1), F(1, 4), F(2, 3)):
        scaled = [c*x for x in values]
        assert sum(x*x for x in scaled) + 4*sum(x*y for x, y in combinations(scaled, 2)) >= sum(scaled)**2
        checks += 1

for weights, gram in (
    ((F(1, 2), F(2, 3), F(3, 4), F(5, 6)),
     (F(2, 3), F(1, 5), F(1, 7), F(1, 11))),
    ((F(1, 3), F(3, 5), F(4, 3), F(7, 6)),
     (F(1, 2), F(2, 7), F(1, 3), F(3, 8))),
):
    trace = sum(w*w*g for w, g in zip(weights, gram))
    fourth = sum(w**4*g for w, g in zip(weights, gram))
    assert trace*trace <= 4*fourth*sum(gram)
    checks += 1

for n in range(1, 9):
    v = [F((2*i+n) % 9 + 1, 10) for i in range(n)]
    p0 = prod(v)
    p2 = sum((1-v[i])*prod(v[j] for j in range(n) if j != i) for i in range(n))
    p4 = sum((1-v[i])*(1-v[j])*prod(v[k] for k in range(n) if k not in (i, j))
             for i, j in combinations(range(n), 2))
    assert p0 >= 0 and p2 >= 0 and p4 >= 0
    assert p2/p0 == sum((1-x)/x for x in v)
    checks += 2

print(f"independent quartic-saturation diagnostics: {checks} exact checks passed")
print("first-mark coefficient identities, nullity saturation, projected converse, and weighted Gram bounds: exact")
~~~

The embedded diagnostic was executed under Python 3.13. Its verbatim stdout was:

~~~text
independent quartic-saturation diagnostics: 29 exact checks passed
first-mark coefficient identities, nullity saturation, projected converse, and weighted Gram bounds: exact
~~~

## Analytical audit

The massless charge frame has nullity divisible by four. If the nullity is four, the degree-four source saturates the four kernel directions and the complementary Pfaffian has modulus
$$
\prod_{\substack{i\ {\rm quartets}\\v_i>0}}v_i=p_2.
$$
If the nullity is at least eight, degree four cannot supply all zero directions. Thus no division by a vanishing $p_0$ is used in the saturated sector.

For the positive vacuum, the narrow-mark power-two estimate gives
$$
\left(\frac{\mathbb E_0\|A^{-1}-K\|_{\mathrm{HS}}^2}{4V}\right)^{1/2}
\le\sqrt{S_+}+Cq.
$$
The weighted two-form inequality
$$
\|WYW\|_{\mathrm{HS}}^2
\le\tfrac12\operatorname{Tr}\left(W^4(YY^\dagger+Y^\dagger Y)\right)
$$
and signed translation covariance give $|B'_W|_1\le CL_4$ and
$$
\mathbb E_0\|B_W-B'_W\|_1^2
\le CL_4^2(S_++q^2).
$$
Since even two-forms commute, the degree-four difference is $(B_W-B'_W)B'_W+(B_W-B'_W)^2/2$. The two-form product bound gives the first two lines of (1).

For the converse, project all four physical tag slots onto the low spectral subspace and put $l_i=1/v_i$. The projected true coefficient satisfies
$$
\sum_i l_i^2+4\sum_{i<j}l_il_j
\ge\left(\sum_i l_i\right)^2.
$$
After the reverse triangle inequality, the projected comparison costs $Cq^2$ by the massless all-rank input. The low positive contribution is therefore $S_+$, while the nullity-four contribution is $S_0$. Narrow-mark asymptotics then give
$$
\left|\frac{P_2}{VP_0}-\alpha_N-S_0
-\frac{P_2}{VP_0}\Pr_{\pi_1}(0<v_i\le h^2)\right|\le Cq^2.
$$
Because $(1-h^2)S_+$ is bounded by the last positive term and the latter is bounded by $S_+$, boundedness and vanishing of the rescaled equal-weight quartic difference have exactly the stated equivalences.

The argument retains both quadratic-form orders, the full doubled tag space, the charge transpose, and the translation average. The measurable rectangular extension follows by writing $T=WU$ on nonzero rows, with $\|U\|\le1$, and applying contraction on every exterior power.

## Scope and reservations

The result is a massless quartic estimate in the original vacuum normalization $P_0=Z_0$ with its original Pfaffian orientation, conditional on the supplier inputs. It does not supply boundedness of $P_2/(VP_0)$, the required susceptibility, a terminal top normalization, or a physical zero-mass source ratio; the converse identifies precisely which additional coefficient condition would be needed.

Signed by OpenAI Codex GPT-6 /root/scope.
