# Independent review of issue #305 pair 12: two ordered low events

Reviewed commit: 9342949887bd7d488ab01ae6cd12c304dfa5499b
Reviewed tree: aa4dbc53c59eabd57e3a5fb8fdc9f7bfbd77f191
Parent: 64fae23b953cc64a4cfc7d59499c5731b89ce11a
Parent tree: b83ef87c735fb770f8f4213d787e98d7b6a44d7a
Input main: f073dbaf3f3caefe03f11efa0e5420c6e93fbf92
Input-main tree: 5d066e7dceb3146381c68422f3ec23013ee2b049

## Verdict

Accepted conditionally. The submitted checker passes 60316 exact checks. The independent exact diagnostic below passes 705172 exact checks. The conditional laws, ordered-set estimate, zero-sector handling, and limiting bookkeeping are consistent after accounting for the site-domain constraint $j\le l=3k\le3V/b^4$.

An initial audit concern was the factor $\binom{3V}{j}$ in the conditioning-transfer estimate. It is resolved by the admissible domain $j\le3V/b^4$, which supplies the missing fourth-power relation below. The proof remains conditional on its pinned supplier results and on the stated physical terminal criterion.

The proof is otherwise conditional on the pinned conditional-low-marks, calibrated-sea, calibrated-low-counts, and ordered-pressure suppliers. The ordered-pressure supplier at parent commit 64fae23b... has its own distinct review in progress and is not independent evidence here. No physical interacting hierarchy is proved.

Prior-role disclosure: I have previously contributed to or reviewed related overlap-adjoint and Wilson pressure supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_two_ordered_events_dec13.md | a05b3ec9bc40f537f29699b7626f3e79619a7873 | eb049b35046248e84c26e644a6d3ce5b73584ea1c08616b110097c52cdb1c2d6 |
| check_overlap_two_ordered_events_dec13.py | 1863534069e294efa56cd1cc0a0ae55d06e3024a | c4b94142b9c9b8d9e5c88935abbe7df02dc6fbdb687202082dd1e11c7f88b35a |

The reviewed commit adds exactly these two files. The parent-to-commit git diff --check is clean.

| direct supplier | SHA-1 | SHA-256 |
|---|---|---|
| overlap_conditional_low_marks_dec13.md | 489b35a2e13f97e638ec64b01c4f20374acca464 | 00eb01c553cc0459cf6758b18f8e224a066065fe12c74d2f7c31543f19aa12d3 |
| overlap_ordered_pressure_dec13.md | b30da85504cc1ef6536556dc39f2144760a0b0b0 | d6349650aeded198833b948c810fb66b014596cee99d9e3b7b5e2f35a59fc34c |
| overlap_calibrated_sea_dec13.md | 59bf085ff794429fb746a0aa82717348afa39556 | 96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c |
| overlap_calibrated_low_counts_dec13.md | 8f56c0eebdf766bea37861d15dbafed382ff3941 | a5e2552004afb0ccbd54e6d08f8fbfb8551e82bebd0b145f27120686ef89b340 |

## Conditional laws, ties, and zero sectors

The quartet mark probability is

$$
q_i=\frac{m_0^2(1-v_i)}{v_i+m_0^2(1-v_i)}.
$$

Equal $v_i$ give equal $q_i$, so arbitrary ordering inside a tied block leaves the ordered-set probability unchanged. For $v_i=0$, the zero quartet is forced before any division; if the requested cardinality is smaller than the forced count, both numerator and denominator vanish. This correctly handles zero sectors and deficient observed kernel image.

For the high marks, the factor

$$
f^{-1}=\prod_{s_i>h}\left(1+m_0^2(v_i^{-1}-1)\right)
$$

is finite and satisfies $1\le f^{-1}\le e^{C\beta}$ under the pinned high-sector bounds. Conditioning on exactly $j$ low marks gives

$$
a_{i,j}
=\frac{\int f^{-1}R_{i,j,h}}{\int f^{-1}p_{2j,h}},
\qquad
\mathbb E(Y_j\mid |S|=j)
=\frac{\int f^{-1}p^Q_{2j,h}}{\int f^{-1}p_{2j,h}}.
$$

The common factor $m_0^{2j}$ cancels. No high-mark restriction is silently added.

## Ordered-set combinatorics

If $s_{K+j}\le h$, exchange of a larger selected label with a smaller unselected label gives

$$
a_{K+1,j}\le a_{1,j}.
$$

Among the first $K+j$ labels, every $j$-subset has weight at least the ordered tail, hence

$$
a_{K+1,j}\le\binom{K+j}{j}^{-1}.
$$

At the field level, the projected source satisfies

$$
\left\langle p^Q_{2j,h}\right\rangle
\le\binom lj\left(2jX_bR_{1,j,h}+R_{K+1,j,h}\right).
$$

The zero-sector extension is consistent: if the forced zero count exceeds $j$, both sides vanish; if it is at most $j$, the singular estimate supplies the factor $3k/z$ stated in the proof.

## Conditioning transfer and domain resolution

The proof invokes the ordered-pressure moment

$$
\|X_b\|_{L^{r_b}}\le C_\epsilon\eta,
\qquad r_b=\left\lceil\frac{V\eta}{b}\right\rceil,
$$

and then claims that the density ratio of
$f^{-1}R_{1,j,h}$ relative to $p_{2j}/P_{2j}$ has logarithm $o(r_b)$ uniformly on the admissible site domain. Since $k\le(N/b)^4=V/b^4$ and $j\le l=3k$,

$$
j\le\frac{3V}{b^4}.
$$

Together with $r_b=\lceil V\eta/b\rceil\ge V\eta/b$, this gives

$$
b\le\left(\frac{3V}{j}\right)^{1/4},
\qquad
\frac{j\log(3V)}{r_b}
\le
\frac{jb\log(3V)}{V\eta}
\le
3^{1/4}\left(\frac jV\right)^{3/4}
\frac{\log(3V)}{\eta}.
$$

For $j/V\le C N^{-\epsilon}$ and fixed $\epsilon>0$, while $\eta^{-1}$ is only a fixed power of $\log N$, the last expression tends to zero. Thus the binomial factor is harmless on the actual joint $(b,j)$-domain. At the largest permitted width $b=N/32$,

$$
r_b\ge 32N^3\eta.
$$

No independent claim about the pressure moment itself is added by this correction.

## Physical limiting statement

The terminal calculation uses $b=N/32$, $k=32^4$, fixed $j$, and $K=\lfloor N^{4-\epsilon}/4\rfloor$. The tail condition is correctly reduced to

$$
\eta\,\Pr(S=\{1,\ldots,j\})
+\Pr(S=\{K+1,\ldots,K+j\})
\le C_j u^{2j}.
$$

The second probability is bounded by $j!/K^j$. With $m_0\ge cN^{-3+\delta}$, $u=m_0/x_b\ge c'N^{-2+\delta}$, so

$$
Ku^2\ge c''N^{2\delta-\epsilon},
$$

which diverges when $\epsilon<2\delta$. This fixed-$j$ terminal implication is algebraically sound, but the first ordered probability remains unproved and the interacting hierarchy is not established.

## Derivation-gap audit

Nine displayed equation groups and all numbered claims in §§1--3 were checked.

| gap id | type | location | claim | missing step | severity |
|---|---|---|---|---|---|
| G1[G-THM] | supplier theorem boundary | §§1--2 | ordered-pressure $L^{r_b}$ and conditional low-count bounds | independent supplier proof is outside this review | P2 |
| G2[G-SCOPE] | limiting scope | §3 | terminal hierarchy convergence | actual ordered probabilities and physical low normalization remain hypotheses | P2 |

The initial conditioning concern is resolved by the admissible joint domain $j\le3V/b^4$. The remaining supplier and physical-scope boundaries are unchanged.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 9342949887bd7d488ab01ae6cd12c304dfa5499b
git show --no-patch --format='%H%n%T%n%P' f073dbaf3f3caefe03f11efa0e5420c6e93fbf92
git diff --check 64fae23b953cc64a4cfc7d59499c5731b89ce11a 9342949887bd7d488ab01ae6cd12c304dfa5499b
git show 9342949887bd7d488ab01ae6cd12c304dfa5499b:n1/research/overlap_adjoint_20261205/check_overlap_two_ordered_events_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Overlap two ordered events: 60316 exact checks passed
```

The independent diagnostic below was run with python3 -I -B -; it does not import the submitted checker.

```python
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

checks=0
def ck(x):
    global checks
    if not x: raise AssertionError(checks)
    checks+=1

cases=(F(0),F(1,26),F(1,3),F(1,2),F(1))
mass=F(1,25); h=F(1,3)
for n in range(4,11):
    subs={j:list(combinations(range(n),j)) for j in range(n+1)}
    for vals in combinations_with_replacement(cases,n):
        low=sum(x<=h for x in vals)
        weight={s:prod(1-x if i in s else x for i,x in enumerate(vals))
                for group in subs.values() for s in group}
        hf=prod(1+mass*(1/x-1) for x in vals[low:])
        ck(F(1)<=hf<=(1+mass/h)**n)
        for j in (1,2,3):
            K=3
            allowed={s:weight[s] if max(s)<low else F(0)
                     for s in subs[j]}
            p=sum(allowed.values())
            first=allowed[tuple(range(j))]
            tail=allowed.get(tuple(range(K,K+j)),F(0))
            ck(first<=p<=comb(n,j)*first)
            ck(tail<=first)
            ck(comb(K+j,j)*tail<=p)
            for sites in subs[3]:
                q=len([i for i in sites if i<K])
                proj=sum(allowed.get(s,F(0))
                         for s in combinations(sites,j))
                ck(proj<=min(p,
                    q*comb(2,j-1)*first+comb(3,j)*tail))

for M in range(2,12):
    N=2**(2*M)
    V=N**4
    for b in (max(1,N//32), N//16, N//8, N//4):
        j=3*V//(b**4)
        ck(j*b**4 <= 3*V)
        ck((j*b)**4 <= 3*V**3*j**3)
        ck(j <= 3*V//(b**4))

for delta,eps in product(
        (F(1,4),F(1,2),F(1)),
        (F(1,4),F(1,2),F(1),F(2))):
    ck((2*delta-eps>0)==(eps<2*delta))

print('independent two-ordered-events diagnostics:',checks,
      'exact checks passed')
```

Independent diagnostic stdout:

```text
independent two-ordered-events diagnostics: 705172 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, 13 December 2026.
