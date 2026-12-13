# Review #270: joint cubic Wilson contacts

Input main: b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
Reviewed commit: cee30883f2c7e6a5731f3e700f9142843ff94046
Parent: 7dfbd14b22b40771194251c1c4c42779ee95e7f7
Tree: bace863ddb7a83b84ca786c3c0676a928bdde26a

## Verdict

The commit updates both the proof pin and the cited absolute-row-sum supplier: it explicitly requires bounded spin-color rows supported at the two endpoint sites, with joint dependence on both sites and all links. The pinned checker passes 48697 exact checks. A separate exact diagnostic passes 23292. Signs, shifted endpoint support, physical signed weights, joint-vs-product scope, and the original divisor are consistent. No mathematical objection remains under the cited suppliers.

## Pins

| file | blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_joint_cubic_dec13.md | 13b8f6ef3ace3165a4ace09d0d782d6fbb9f3547 | 7e74a3d39036fec5eb774bb3f20b2467485a31c473b6280799d08d995ac2f404 |
| check_wilson_joint_cubic_dec13.py | 857fc1d2aaaff5c4a7de0873b25563ec7bc5dd23 | 4702326f9fc4e6ddfcca2dfd6a9ad0cbc7aa6cd072af827df8c73d6bcacfd99f |
| wilson_absolute_rows_dec13.md | 60879ca779f9b31475faeae5f4394002fd81481e | 50d453534b1cdce5cfaa17b94a854d78ed15ec2d604f85be0c45e3ea3c009029 |
| wilson_directional_density_dec13.md | b574f516b343ed9c6510fe7e71ab0f5848de77fd | 739ea3d174d28c1574494055a962e94dbc5fb7b52618b4d1a914f3fc5eb4aee3 |
| wilson_defect_exterior_dec13.md | 0c714bb29691da2bb622e73988fe60d271efcd0e | c271f7002dc4481ac7007a68eb693b123272f267feee0ca685cd08c67fb7c92f |
| wilson_defect_cost_dec13.md | ddf655349c3d4c094d74a606e9473ce096e3d07a | f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4 |

The proof changes its row-sum pin, and the cited supplier changes its endpoint-support hypothesis:
$$
\texttt{a03f66771ef603c8a20273ec8dd570aae4dea954}
\longrightarrow
\texttt{60879ca779f9b31475faeae5f4394002fd81481e}.
$$
The parent diff is whitespace-clean: 4 insertions and 3 deletions across the proof and supplier; the checker is unchanged.

## Replay

~~~text
git show --no-patch --format='%H%n%T%n%P' cee30883f2c7e6a5731f3e700f9142843ff94046
git diff --check 7dfbd14b22b40771194251c1c4c42779ee95e7f7 cee30883f2c7e6a5731f3e700f9142843ff94046
git show cee30883f2c7e6a5731f3e700f9142843ff94046:n1/research/november_majorana_transfer_20261201/check_wilson_joint_cubic_dec13.py | python3 -I -B -
python3 -I -B /tmp/wilson_joint_cubic_independent_dec13.py
~~~

~~~text
cee30883f2c7e6a5731f3e700f9142843ff94046
bace863ddb7a83b84ca786c3c0676a928bdde26a
7dfbd14b22b40771194251c1c4c42779ee95e7f7
Wilson joint cubic: 48697 exact checks passed
independent joint-cubic diagnostics: 23292 exact checks passed
signs, counts, powers, shifted endpoints, and bounds: exact
~~~

## Audit

For k=l+1, the two unpaired positions u<v have sign
$$
(-1)^{3k+k(k-1)/2+u+v+1}.
$$
The three classes contain
$$
3k!,\qquad 3l\,k!,\qquad {l\choose2}k!
$$
terms. The five linear terms retain sign
$$
(-1)^{k+k(k-1)/2}
$$
and are not removed. Exact power counting gives
$$
(a^{-1/2}/g)a^{3k/2}a^{5l/2}a^{4h}g^2
=g\,a^{4(l+h)+1}.
$$

The endpoint support is actual: the unpaired cubic site is x+d with d equal to zero or one of the eight nearest-neighbor displacements. The absolute row sum is applied to the actual block $J_2(x+d,y)$, including gauge- and anchor-dependent endpoint covectors. The nine choices cost at most nine times the supplied row bound. This yields
$$
7776D\,k!(3l)\,g\,a\,L_*^{l+h}C_1\beta^2
$$
for class one and
$$
864D\,k!{l\choose2}\,g\,a\,L_*^{l+h}C_1\beta^2
$$
for class two. Both vanish on the stated sequence for fixed l,h.

The improved $B_1$ bound is explicitly restricted to products of single-site profiles whose rows and spectators depend on their own anchors only. It is not applied to the arbitrary jointly dependent class. The use of $Z_m$ remains the original signed divisor; defect restoration supplies the absolute row norm on the negative interval.

## Gap audit

| id | type | obligation | severity |
|---|---|---|---|
| G1 | G-THM | Pfaffian/Wick sign is an imported ordered convention. | P1 |
| G2 | G-THM/G-NORM | Absolute row sum, restoration, and signed-divisor uniformity are imported suppliers. | P1 |
| G3 | G-SCOPE | The $B_1$ improvement is only for own-anchor product tests. | P1 |
| G4 | G-SCOPE | This auxiliary one-surplus estimate does not pay the both-unpaired-cubic residual or close the physical Ward root. | P2 |

No finite sign, power, endpoint, or divisor error was found.

## Independent diagnostic

~~~python
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial

checks = 0
def parity(word):
    return sum(x > y for i, x in enumerate(word)
               for y in word[i+1:]) % 2

for l in range(6):
    k = l + 1
    slots = (0, 1, 2) + tuple(range(k + 3, k + 3 + l))
    counts = [0, 0, 0]
    for u, v in combinations(range(l + 3), 2):
        paired = [i for i in range(l + 3) if i not in (u, v)]
        for order in permutations(paired):
            word = []
            for j, i in enumerate(order):
                word.extend((3 + j, slots[i]))
            word.extend((slots[u], slots[v]))
            kind = int(u >= 3) + int(v >= 3)
            expected = (3*k + k*(k-1)//2 + u + v + 1) % 2
            assert (parity(word)-parity(order)-expected) % 2 == 0
            counts[kind] += 1
            checks += 1
    assert counts == [factorial(k)*3, factorial(k)*3*l, factorial(k)*comb(l,2)]
    checks += 1

for l in range(6):
    k = l + 1
    exponent = F(-1,2) + F(3*k,2) + F(5*l,2)
    assert exponent == 4*l + 1
    assert exponent + 12 == 4*(l+3) + 1
    checks += 2

assert 9*864 == 7776
assert 864*2 == 1728
assert 4*3*(48+96)//4 == 432
checks += 3

for n in range(2,19):
    for d in range(-1,2):
        shift = [(i+d)%n for i in range(n)]
        assert sorted(shift) == list(range(n))
        values = [F(i+1,7) for i in range(n)]
        assert sum(values[i] for i in shift) == sum(values)
        checks += 2

for b,d,s in ((F(2),F(3),F(1,5)), (F(3,2),F(5,3),F(-2,7))):
    det = b*d+s*s
    for f,z in product((F(-2),F(1,3),F(4)), repeat=2):
        u = (d*f-s*z)/det
        v = (s*f+b*z)/det
        assert b*u+s*v == f and -s*u+d*v == z
        assert b*u*u+d*v*v <= f*f/b+z*z/d
        checks += 3

print(f"independent joint-cubic diagnostics: {checks} exact checks passed")
print("signs, counts, powers, shifted endpoints, and bounds: exact")
~~~

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
