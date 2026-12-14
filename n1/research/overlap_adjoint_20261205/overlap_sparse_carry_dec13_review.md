# Independent review of issue #305 pair 9: sparse carry transport

Reviewed commit: ad534c24702635ef02c30a0d9a925d87614678ca
Reviewed tree: 9f4b018136b8cf6567064cd208cb6c7b100f1fc3
Parent: 022ed03473978426b2253626ce1ea186118eb62e
Parent tree: bb35a1d1a1770698a8a4eeadae16fbd338b7d83e
Input main: 96d601d6f07390f0d1c848af32c4023ecf9e216e
Input-main tree: ee2e83ccb2cb7daef58253aab5e55b4b92505dce

## Verdict

Accepted conditionally. The submitted checker passes 73206 exact checks. The independent exact diagnostic below passes 71810 exact checks. The rectangular-family tilt, pre-coloring cost, cut averaging, repeated-position counting, dyadic translations, ternary carry sorting, and final pressure exponents are consistent.

The result is conditional on the pinned exact-blocking, coefficient-law, two-sided-count, rectangle-moment, carry-filling, Wilson wide-rectangle pure-gauge, and Wilson iterated-transport suppliers. All direct supplier paths are present in the reviewed tree; the Wilson wide-rectangle file is the direct pure-gauge supplier for the rectangle moment. The note does not independently reprove those supplier estimates or the physical overlap scalar normalization.

Prior-role disclosure: I have previously contributed to or reviewed related overlap-adjoint and Wilson pure-gauge transport notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| overlap_sparse_carry_dec13.md | 3294ac35bc172805bd4b5e6725e3c7c528970d4a | 23405ba8386a010b3602b711ae653c3e6afac6c265f85b5adc0f743fa1e35012 |
| check_overlap_sparse_carry_dec13.py | 6a35d6db468f873b285c8ac80bba7c974767d7ca | 8c04454679d2ba58173518ea5bdf0c696ba46ab6ae37da5cf4913de2f641e00c |

The reviewed commit adds exactly these two files. The parent-to-commit git diff --check is clean.

| direct supplier | SHA-1 | SHA-256 |
|---|---|---|
| uv20_exact_blocking.md | f1c9be16f985bef85869c7c86f04981537aa3ca4 | 8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f |
| overlap_coefficient_laws_dec13.md | cfe0608166ac0852715f81b19fdab8077ea3b58b | 1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93 |
| two_sided_low_mode_count.md | d99972aa42c991a3c4990bc64b7ed5df99848bba | f982e1cfdb4a1f41908a8259c8fd010016ef997acee9e0c4724192a49ddc96fc |
| overlap_rectangle_moments_dec13.md | f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8 | 8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823 |
| carry_loop_filling.md | 5135c564f4680b6cb7ca59ad900b9872663da345 | f59b5b98819564b1ced8424925f327b2ac71c6b2a38cc23d4bceb8c6e5587449 |
| Wilson pure-gauge wide rectangles: wilson_wide_rectangles_dec13.md | 2dfba55654652d65de6c681298b380dbd0a97a09 | 85db4c705a7e279a3b4df8f03f703721726bde4991a4990efcd4baf3a226eeac |
| Wilson iterated transport: wilson_iterated_transport_dec13.md | 39a4a226476f115a47c27bcb87b40091df1b7578 | 46290ea66a9c1761d339e7b81055d0da873739583c43f50fe21b9609bbec81b2 |

## Common event and rectangle moment

Set

$$
s=\beta^{-221/220},\qquad
\tau=(s/\beta)^{1/5}=\beta^{-441/1100}.
$$

The cited coefficient and blocking suppliers provide one pure-gauge event, simultaneous in width, origin, and the fixed grid, with complement at most \(e^{-BVs}\). The normalized row derivative has both first and second moments bounded by \(C_B(b^{-1}+\tau)\). The two-sided-count supplier converts the row transport energy to the overlap derivative estimate.

For a sparse rectangle list, the Wilson pure-gauge wide-rectangle supplier gives before coloring

$$
\log\mathbb E_{\rm g}\exp\!\left(c\sum_{y\in\mathcal F}X(y)\right)
\le CN^3(1+\log\beta)+C|\mathcal F|.
$$

The omitted-gap issue is handled before the sparse-grid coloring: average over cuts, and each rectangle survives with fraction \(1-l/N\ge1/2\). Jensen then preserves the same exponential bound with a changed constant. The proof does not assume that the final colored families are independent.

For a cube of offsets with radius \(C_0t\), the cyclic multiplicities are retained. In the two varying coordinates, conflicting rectangles have at most \(Ct^2\) starts after the fixed transverse coordinates are chosen. Greedy coloring therefore uses at most \(Ct^2\) families, including repeated starts. Hölder and Markov give

$$
\frac{\ell^4}{Vt^4}
\sum_{y,z}|1-U_{d\times l}(y+z)|^2
\le C_B\frac{dl}{\beta}
\left(1+\frac{\ell^4s}{t^2}\right).
$$

The pre-coloring total is explicitly

$$
C\frac{Vt^4}{\ell^4}
+Ct^2\left[N^3(1+\log\beta)+(B+1)Vs\right].
$$

The first term is absorbed at the pressure scale; the remaining polynomial union over offsets, orientations, sides, and origins is absorbed by increasing \(B\).

## Dyadic translation and ternary carry

At dyadic step \(t\), independent translations from \(\{0,\ldots,2t-1\}^4\) have atom mass at most \(t^{-4}\), including the \(t=1\) point mass. The offset law therefore remains within the sparse-rectangle estimate. A run of length \(l\) sweeps a rectangle of sides \(l\) and at most \(2t\); connectors cancel, leaving only the base conjugation and the final translated chord.

The root-mean-square step cost is

$$
C_B\sqrt{\frac{\ell t}{\beta}}
\left(1+\frac{\ell^2\sqrt{s}}{t}\right).
$$

At the terminal dyadic scale \(T\ge\ell\), sorting the positive runs by adjacent distinct-axis interchanges has total square-root area at most \(C\ell\), so the final cost is \(C_B\ell(1+\ell\sqrt{s})/\sqrt\beta\). Summing the dyadic scales yields

$$
\left(\frac{\ell^4}{V}
\sum_y|1-U_{\gamma_y}|^2\right)^{1/2}
\le C_B\left(\frac{\ell}{\sqrt\beta}
+\ell^{5/2}\sqrt{\frac{s}{\beta}}\right).
$$

The ternary carry path has at most \(4\ell\) total run length, each scale occurs at most nine times, and sorting swaps each pair at most once. These are the only path combinatorics needed in the transport estimate.

## Final gradient and exponent calculation

The cell-boundary contribution is \(O(b^{-1})\). Internal edges at ternary parent side \(\ell\) contribute

$$
\beta^{-1/2}+\ell^{3/2}\sqrt{s/\beta}.
$$

For \(\ell\le\tau^{-1}\),

$$
\sqrt{\frac{s}{\beta}}=\tau^{5/2},\qquad
\beta^{-1/2}\log\beta\le C\tau.
$$

For \(\tau^{-1}<\ell\le b\), the crude contribution is \(\ell^{-1}\). Summing over ternary sides gives

$$
C_B\left[
b^{-1}
+\sum_{3\le\ell\le\min(b,\tau^{-1})}
\left(\beta^{-1/2}+\ell^{3/2}\sqrt{s/\beta}\right)
+\sum_{\tau^{-1}<\ell\le b}\ell^{-1}
\right]
\le C'_B(b^{-1}+\tau).
$$

The second moment is bounded by twice the first, so both powers in (1) follow.

The rectangle hypotheses are valid because

$$
\frac{441}{1100}<\frac5{12},
$$

and \(\ell\le\tau^{-1}\) has exponent \(441/1100\). Thus the long-side and short-side ranges of the Wilson pure-gauge supplier cover every rectangle used here.

## Derivation-gap audit

Ten displayed equation groups and all numbered claims in §§1--4 were checked. No P0 or P1 internal gap was found.

| gap id | type | location | status |
|---|---|---|---|
| G1[G-THM] | supplier theorem boundary | §§1--2, pure-gauge rectangle moment and coefficient event | conditional on the pinned overlap and Wilson suppliers |
| G2[G-SCOPE] | scope boundary | §4, physical overlap normalization | explicitly not claimed by the note |

G1 is a dependency boundary, not a local gap. The cut Jensen step, repeated-position count, pre-coloring cost, dyadic shift, and final exponent arithmetic are locally supplied and independently checked.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' ad534c24702635ef02c30a0d9a925d87614678ca
git show --no-patch --format='%H%n%T%n%P' 96d601d6f07390f0d1c848af32c4023ecf9e216e
git diff --check 022ed03473978426b2253626ce1ea186118eb62e ad534c24702635ef02c30a0d9a925d87614678ca
git show ad534c24702635ef02c30a0d9a925d87614678ca:n1/research/overlap_adjoint_20261205/check_overlap_sparse_carry_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Overlap sparse carry: 73206 exact checks passed
```

The independent diagnostic below was run with python3 -I -B -; it does not import the submitted checker.

```python
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import isqrt

checks=0
def ck(x):
    global checks
    if not x: raise AssertionError(checks)
    checks+=1

B=3**2200
s=Q(1,3**2210)
tau=Q(1,3**882)
ck(tau**5==s*Q(1,B))
ck(Q(441,1100)<Q(5,12))
ck(tau**2<Q(1,3))
for j in range(1,30):
    ck(sum(Q(1,3**k) for k in range(j,2*j+1))<=Q(3,2*3**j))
    ck(sum(3**(3*k) for k in range(j+1))*26==27**(j+1)-1)

counts=Counter([0])
for k in range(9):
    t=2**k; total=sum(counts.values())
    ck(max(counts)<2*t)
    ck(max(counts.values())**4*t**4<=total**4)
    new=Counter()
    for x,n in counts.items():
        for j in range(2*t): new[x+j]+=n
    counts=new
    ck(sum(counts.values())==2*t*total)

def path(x,l):
    return [(i,3**j) for j in range(l-1,-1,-1)
            for i in range(4) for _ in range((x[i]//3**j)%3)]
def sort_runs(runs):
    runs=list(enumerate(runs)); seen=set()
    for j in range(1,len(runs)):
        while j and runs[j][1][0]<runs[j-1][1][0]:
            key=(runs[j-1][0],runs[j][0])
            ck(key not in seen); seen.add(key)
            runs[j-1],runs[j]=runs[j],runs[j-1]; j-=1
    ck(all(a[1][0]<=b[1][0] for a,b in zip(runs,runs[1:])))
    return [sum(k for _,(i,k) in runs if i==j) for j in range(4)]

for l in range(1,7):
    h=3**l
    for axis,digit,seed in product(range(4),(1,2),range(20)):
        x=[(seed*(j+2)+7*j*j+1)%h for j in range(4)]
        x[axis]=digit*(h//3)-1
        y=x.copy(); y[axis]+=1
        r=path(x,l)+[(axis,1)]; q=path(y,l)
        ck(sort_runs(r)==sort_runs(q)==y)
        for seq in (r,q):
            ck(sum(a for _,a in seq)<=4*h)
            ck(max(Counter(a for _,a in seq).values())<=9)

for M in (4,8,16,32):
    ell=3**(882*M); beta=3**(2200*M)
    ss=Q(1,3**(2210*M))
    ck(Q(ell,isqrt(beta))<1)
    ck(Q(ell**5,1)*ss/beta<=1)

print('independent sparse-carry diagnostics:',checks,
      'exact checks passed')
```

Independent diagnostic stdout:

```text
independent sparse-carry diagnostics: 71810 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, 13 December 2026.
