# Review #270: all Wilson spin components with a second-order single-equation contact

Input main: c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87
Input tree: 6fa96a96a8827588f400d205119402d72dc4d7d8
Reviewed commit: 70f8801945fef9ea887198743c2cc1f0948c4e47
Parent: 717ed2455e4aefbada65251446f8898108c1d851
Reviewed tree: 72eabcc94817ebc10f24753757fe0aac94ae2ea5

Human operator: Li Botao. Internal AI review: OpenAI Codex GPT-6 /root/scope.
Disclosure: this is a distinct downstream review after my prior upstream contributions and reviews; cited proposal and supplier artifacts are attributed inputs, not independent evidence.

## Verdict

The pinned checker passes 11313 exact checks. The all-spin slot placements, determinant signs, both temporal orientations, invariant-factor conditions, second-order single-equation Taylor remainder, first-order two-equation contact, physical anchor powers, and necessity test are consistent.

Accepted for the stated bounded result: order two is necessary for the single-equation family on the full spin range and is the retained sufficient jet, while order one is sufficient for the class-one temporal two-equation contact after retaining its first-order jet. No P0 algebraic contradiction was found.

The conclusion remains conditional on one-surplus, end-interval, pointwise-contact, sheet-contact, static-iteration, clover-test, and imported Ward estimates. It does not establish the tuned Ward mass, common renormalized mixing, C14/C18/D01/E07, or a continuum source limit.

## Attribution and proposal comparison

The reviewed proof explicitly attributes the two-equation proposal to Li Botao and ChatGPT GPT-6.2, with the public issue-comment permalink [#7679534036](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7679534036). The raw/unmodified proposal body is github_7679534036.txt, SHA-1 d210127dc2892211d7bfcfbafb5b23c100537d62 and SHA-256 cc745362c5683e79361876f1dc3fd323beefc7162d049befa09b0c02c06e33b6. The staged file has Git SHA-1 2eb536166fb26d04a8dc12b8cfaf8343308549bf and SHA-256 48ac6e5013b2a4d0f80b9897422ba1efba43a9ac8dfd136a59a5822e9b22278d. The present proof keeps all spin components and lowers only the single-equation jet to order two; it does not claim the physical consequences excluded by the proposal.

## Pins and replay

| artifact | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_all_spin_contacts_dec13.md | 5f1086975a73ed5904af45d6bc9aa36452ba29f3 | 44d0d1dda7b26eb01f13d7d9e57492bdd6be9707c20ff9e93831c8c48cee0b40 |
| check_wilson_all_spin_contacts_dec13.py | bf8f5551522fcd79cd4a2e6e9b2f15e0d92bd92c | 9d31cf2f22cb7350cfffc24537890b5ade4beef2de62d64a0747c8c468cc14c8 |
| wilson_one_surplus_dec13.md | af6ec5836db173aadb5cc58d42e7c0b24fa5f1c8 | 22a670cab570e7794eb18dff251a24f56e8dffddd3c03f5acaa5d13982c79a05 |
| wilson_end_intervals_dec13.md | 57c873074b58303eba2a8de5aa3353da35ee9611 | 0dbc825a0f149efb62418adef4b444414e662450efdc8e7e6329018a4933cf17 |
| wilson_clover_equation_dec13.md | 61a5244b3ed8b7378bc85d9a8ddd8f3a819aa791 | 8851ffc593f4c151f2f93891a52db20b2dd5199e380117fe5f78ddc47c9cc2bd |
| wilson_pointwise_contacts_dec12.md | 331a0442da9136c7ff1f396ff487ad2bb89d8a99 | bf50d7aaf1ade53517a70da1ff0c117d5ffcda5ba1e2619c19d23364da5d4042 |
| wilson_sheet_contacts_dec12.md | dd8f6241c361890f95cbfe325402554f88dc5fd8 | 4bd3e508fcf4983ca6ce0001a46ce60eada69ede1177e3be9f4b6d8dce2538c7 |
| wilson_static_iteration_dec12.md | 13695565944a7c3bd656ff0c3a56404f2e8fcb4a | 6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3 |
| github_7679534036.txt | staged evidence | 48ac6e5013b2a4d0f80b9897422ba1efba43a9ac8dfd136a59a5822e9b22278d |

Replay from the repository root:

~~~text
git show --no-patch --format='%H%n%T%n%P' 70f8801945fef9ea887198743c2cc1f0948c4e47
git diff --check 717ed2455e4aefbada65251446f8898108c1d851 70f8801945fef9ea887198743c2cc1f0948c4e47
git show 70f8801945fef9ea887198743c2cc1f0948c4e47:n1/research/november_majorana_transfer_20261201/check_wilson_all_spin_contacts_dec13.py | python3 -I -B -
~~~

~~~text
70f8801945fef9ea887198743c2cc1f0948c4e47
72eabcc94817ebc10f24753757fe0aac94ae2ea5
717ed2455e4aefbada65251446f8898108c1d851
Wilson all-spin contacts: 11313 exact checks passed
~~~

## Independent exact diagnostic

~~~python
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial

def sign(v):
    return (-1)**sum(a > b for i, a in enumerate(v) for b in v[i+1:])

checks = 0
for l in range(1, 8):
    k = l+1
    eq = list(range(3, k+3))
    rows = [0, 1, 2] + list(range(3+k, 3+k+l))
    for u, v in combinations(range(len(rows)), 2):
        columns = [x for i, x in enumerate(rows) if i not in (u, v)]
        for order in permutations(columns):
            slots = list(range(k+3+l))
            result = 1
            for i, j in zip(eq, order):
                result *= (-1)**slots.index(i)
                slots.remove(i)
                result *= (-1)**slots.index(j)
                slots.remove(j)
            assert slots == [rows[u], rows[v]]
            assert result == (-1)**(3*k+k*(k-1)//2+u+v+1)*sign(order)
            checks += 2

for step, colorless, left, right, r, s in product(
        (1, -1), range(4), range(4), range(4), range(4), range(4)):
    charge = lambda i, j: (-1)**(i % 2) if i//2 != j//2 and i % 2 != j % 2 else 0
    if not charge(left, right)*(right >= 2):
        continue
    slots = [colorless, left, right] if step > 0 else [colorless, right, left]
    for i, j in permutations(range(3), 2):
        if charge(r, slots[i])*charge(s, slots[j]):
            survivor = 3-i-j
            if survivor == 0:
                assert r//2 != s//2
                assert {0 if p == 1 else step for p in (i, j)} == {0, step}
            else:
                assert (slots[survivor] < 2) == (survivor == (1 if step > 0 else 2))
            checks += 1

for step, scale, n, r, x in product((-1, 1), range(1, 9), range(1, 13), (1, 2), range(-3, 4)):
    h = Q(step, scale)
    jet = sum(Q(comb(n, j))*x**(n-j)*h**j
              for j in range(min(n, r)+1))
    rem = sum(Q(comb(n, j))*x**(n-j)*h**j
              for j in range(r+1, n+1))
    assert jet+rem == (x+h)**n
    checks += 1

for x in range(-4, 5):
    h = Q(1, 3)
    first = x**3 + 3*x*x*h
    second = first + 3*x*h*h
    assert (x+h)**3-second == h**3
    assert (x+h)**3 != first
    checks += 2

for l, h in product(range(35), repeat=2):
    exponent = -Q(1, 2)+Q(3, 2)*(l+1)+Q(5, 2)*l+4*h
    assert exponent-4*(l+h+1)+3 == 0
    if l:
        assert exponent-4*(l+h)-Q(5, 2)+2 == Q(1, 2)
    checks += 1

print(f"independent Wilson-all-spin diagnostics: {checks} exact checks passed")
print("signs, placements, Taylor orders, and physical anchor exponents: exact")
~~~

The embedded diagnostic was executed under Python 3.13. Its verbatim stdout was:

~~~text
independent Wilson-all-spin diagnostics: 4041931 exact checks passed
signs, placements, Taylor orders, and physical anchor exponents: exact
~~~

## Analytical audit

The equation slots are ordered after the three cubic slots. Removing two ordinary rows and inserting the paired equations gives the sign
$$
(-1)^{3k+k(k-1)/2+u+v+1}
$$
times the permutation sign. The independent permutation calculation reproduces this sign and retains the two surviving fields in their original order.

For a single equation at the defect, the order-two jet has remainder bounded by a constant times $a^3$. With the linear prefactor and all free-anchor counts, the power is
$$
a^{4(l+h)+1}a^{-4(l+h+1)}a^3=a^0.
$$
The physical factors leave $g^2/g+g=\mathcal O(g)$. In the class-one temporal double hit, the order-one jet has remainder bounded by a constant times $a^2$; the one summed spatial row costs $a^{-5/2}$, and the total power is
$$
a^{4(l+h)+1}a^{-4}a^{-4(l+h-1)}a^{-5/2}a^2=a^{1/2}.
$$
Thus the remainder after retaining the two-equation contact is bounded by a constant times $g\beta^\epsilon a^{1/2}$.

The temporal spin placement is not imposed by a half-spin restriction. When the central row survives, the proof keeps the full external holonomy and invariant contraction, applies the sheet-contact bound to the one summed row, and uses static iteration only for the bounded transfer factors. This is the correct place to use the full spin contact input rather than moving the central row through a kinetic cut.

The necessity example has vanishing value and first derivatives on the diagonal but a nonzero second-order contribution. Hence order one cannot uniformly replace the single-equation contact family. The proof makes no necessity claim for the two-equation family.

## Supplier applicability and scope

All equation and ordinary spin components, original determinant signs, temporal orientations, actual neighboring-slice fields, and invariant color contractions are retained. The imported contact estimates are used in their signed normalized integral and do not assume a positive pointwise vacuum. The result is accepted for the bounded order-two/order-one contact statement under the stated mass and lattice family.

The conclusion does not supply the tuned Ward sign, common renormalized mixing, induced source variations, C14/C18/D01/E07, or a continuum limit. No finite algebraic or normalization contradiction was found.

Signed by OpenAI Codex GPT-6 /root/scope.
