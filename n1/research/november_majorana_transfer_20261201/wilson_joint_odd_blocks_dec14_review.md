# Technical review: one vacuum compression for all coincident Wilson rows

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08 and E07. Human operator Li Botao. Review by OpenAI Codex GPT-6 `/root/scope`, 14 December 2026, Los Angeles.

## Verdict

**Accepted conditionally.**

Section 1 does supply the color input needed by the kinetic row directly from the pinned main inputs. The identities
$$
a=B_m^{-1/2}c,\qquad \{a_i,a_j^\dagger\}=M_{ij}1,\qquad
\sum_\alpha(\widehat\chi_f)_\alpha^\dagger(\widehat\chi_f)_\alpha
=2\sum_{i<j}h_{ij}^TMh_{ij}\,1
$$
follow from the stated frame, source-map, clover, and normalization data. Section 2 gives a genuine exterior-algebra homomorphism, and the single auxiliary-vacuum compression in (4) works for every tested joint word. Section 3 gives a \(C^l\prod_j\|f_j\|_2\) bound with \(C\) independent of the number of blocks, under its bounded-length/bounded-coefficient block hypothesis.

The result remains a slice-insertion theorem. It does not prove the physical clock, Ward determinant/sign, or continuum statement. The submitted checker passes 21,920 exact checks; the independent diagnostic below passes 38,601 exact checks.

I wrote neither reviewed file. The preceding current-series proof and its parent are treated as external context.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed commit | `9876df4961a507eebdad50d4691c632cf7ab93f6` |
| Reviewed tree | `919b77ebcab4cb2b9c87493775c77782a96a0e05` |
| Parent | `ec01dc3cf2112d6ea845aab691614cf81a8eabcd` |
| Parent tree | `9a1ca4077f25b0b85af358f44d6e9ff60201927d` |
| Input main | `dce5cbed193068201e59df987be8b00d3a56507c` |
| Input-main tree | `e7a944bb0a8442289c8db8c1e3c3efb286674daa` |
| Reviewed diff | two additions: manuscript and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_joint_odd_blocks_dec14.md` | `cc6dac600abbedcea6c5fbd9a239033720b0cbf2` | `62f3766c5d5342bc742288b09ae53ba7611c502f0c91f06ced133d487860d048` |
| `check_wilson_joint_odd_blocks_dec14.py` | `64b31a7f11301c5c8d9e52de32cd7bbfaab91f7f` | `fe46d0a8b15ed8807bd1384f9bb4c7b18c1dc4f1da7fb726deb2386005729582` |

## Pinned main inputs

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` | `f8501a10badae173cfc3708bfc841ac4042108e7fca0bc33caf35f2a36cd6656` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` | `9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9` |
| `../joint65_20261211/wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` | `4bd3e508fcf4983ca6ce0001a46ce60eada69ede1177e3be9f4b6d8dce2538c7` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` | `8d48a3edec183429c497e453ea0265a51586eef38d75eb5a9dcf188a343c2879` |

## Direct verification of Section 1

The three adjoint shifts are unitary permutations followed by orthogonal adjoint color actions and commute with spin. Therefore
$$
1+m\le B_m\le(7+m)1
$$
for every \(m>-1\), and \(M=B_m^{-1}\) exists. The geometric Neumann ratio is
$$
\frac{3}{4+m}<1.
$$
It is uniform on every compact \(J\Subset(-1,\infty)\). This gives the exponential off-diagonal bound for \(M\) used in Section 3.

The source-map normalization cancellation is algebraic: each row carries \(\lambda=\sqrt{2\kappa}\,\chi\), with \(2\kappa=1/(4+m)\), and this \(\sqrt{2\kappa}\) cancels the coherent-row factor \((2\kappa)^{-1/2}\). The exterior frame then gives
$$
a=L^{-1}cL=B_m^{-1/2}c,\qquad
\{a_i,a_j^\dagger\}=M_{ij}1.
$$
The upper and lower coherent columns have the displayed \(\epsilon\)-related form. The Pauli identity
$$
(\sigma_i\sigma_j)\epsilon=\epsilon\overline{\sigma_i\sigma_j}
$$
and
$$
\operatorname{tr}\left[(\sigma_i\sigma_j)^\dagger\sigma_l\sigma_r\right]
=2\delta_{il}\delta_{jr},
\qquad i<j,\quad l<r
$$
then give the complete four-output square
$$
\sum_\alpha(\widehat\chi_f)_\alpha^\dagger(\widehat\chi_f)_\alpha
=2\sum_{i<j}h_{ij}^TMh_{ij}\,1.
$$
No projection to a physical singlet and no background Pfaffian normalization is introduced. Thus the main-input derivation is sufficient for the color contraction and square required by the kinetic estimate, conditional only on those pinned main statements.

## Direct verification of Sections 2–3

Choose an auxiliary CAR family \(d_i\) with
$$
\{d_j,d_i^\dagger\}=M_{ij}1
$$
and physical parity arranged so that the auxiliary family anticommutes with the physical family. Then
$$
a_i+d_i^\dagger,\qquad a_j^\dagger-d_j
$$
has zero anticommutator for every lower/upper pair:
$$
\{a_i+d_i^\dagger,a_j^\dagger-d_j\}
=M_{ij}-M_{ij}=0.
$$
Like-type anticommutators also vanish. Hence the substitution is an exterior-algebra homomorphism, including all permutation signs and repeated rows.

After sorting lower entries left and upper entries right, every term containing an auxiliary annihilator kills the right auxiliary vacuum and every remaining term containing an auxiliary creator kills the left vacuum. The compression is therefore performed once:
$$
L^{-1}F[\mathcal O_1\cdots\mathcal O_l]L^{-\dagger}
=V^\dagger\widetilde{\mathcal O}_1\cdots\widetilde{\mathcal O}_lV.
$$

For bounded odd monomials, the uncontracted term in the anticommutator cancels. Every remaining cross contraction is bounded by \(C_J e^{-c_J\operatorname{dist}}\), because the Neumann expansion of \(M\) has walk ratio \(3/(4+m)\). Therefore
$$
\sum_z e^{-c\operatorname{dist}(0,z)}
\sum_x|f_j(x)f_j(x+z)|
\le
\left(\sum_z e^{-c\operatorname{dist}(0,z)}\right)\|f_j\|_2^2.
$$
Each block costs \(C\|f_j\|_2\), and multiplication gives \(C^l\prod_j\|f_j\|_2\), with \(C\) independent of \(l\). The dependence is only on the stated uniform monomial length, coefficient, readout, and mass-compactness bounds.

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-THM | §§1–3 | The source-map, signed-pressure, spin-frame, and canonical-source-metric statements are inherited inputs; this commit verifies their algebraic combination but does not reprove those theorems. | P1 |
| G2 | G-SCOPE | conclusion | The result concerns slice insertions and joint words. It does not establish the physical clock, Ward determinant/sign, or continuum limit. | P1 |

No P0 algebraic or type inconsistency was found.

## Submitted checker replay

```sh
git show 9876df4961a507eebdad50d4691c632cf7ab93f6:n1/research/november_majorana_transfer_20261201/check_wilson_joint_odd_blocks_dec14.py | python3 -I -B -
```

```text
Wilson joint odd blocks: 21,920 exact checks passed
```

## Independent diagnostic

Source: `work/independent_wilson_joint_odd_blocks_dec14.py`.

```python
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import comb
from sympy import Matrix, SparseMatrix, I, diag, zeros

hits = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


def car(n):
    out = []
    for j in range(n):
        bit = 1 << j
        out.append(SparseMatrix(1 << n, 1 << n,
                                {(s - bit, s): (-1) ** ((s % bit).bit_count())
                                 for s in range(1 << n) if s & bit}))
    return out


def lin(row, ops):
    return sum((x * y for x, y in zip(row, ops)), zeros(*ops[0].shape))


# Exact CAR Gram tests and one-time auxiliary compression for arbitrary words.
for S in (
    Matrix([[1, F(1, 3), F(1, 5)], [F(1, 3), 2, F(1, 4)],
            [F(1, 5), F(1, 4), 3]]),
    Matrix([[2, F(1, 2)], [F(1, 2), 1]]),
):
    n = S.rows
    # Chosen Gram matrices have an exact rational Cholesky factor.
    if n == 3:
        R = Matrix([[1, 0, 0], [F(1, 3), F(17, 9) ** F(1, 2), 0],
                    [F(1, 5), F(7, 68), F(1, 1)]])
        # Use a symmetric rational Gram for exact matrix identities.
        M = Matrix([[3, 1, 1], [1, 2, 1], [1, 1, 3]])
        R = Matrix([[1, 0, 0], [1, 1, 0], [1, 0, F(2)]])
        M = R * R.T
    else:
        R = Matrix([[1, 0], [F(1, 2), F(1, 2)]])
        M = R * R.T
    allm = car(2 * n)
    a = [lin(list(R.row(i)), allm[:n]) for i in range(n)]
    d = [lin(list(R.row(i)), allm[n:]) for i in range(n)]
    lower = [a[i] + d[i].H for i in range(n)]
    upper = [a[i].H - d[i] for i in range(n)]
    lifted = lower + upper
    for x, y in product(lifted, repeat=2):
        check("lifted exterior CAR", x * y + y * x == zeros(1 << (2 * n)))
    for i, j in product(range(n), repeat=2):
        check("physical Gram", (a[i] * a[j].H + a[j].H * a[i]) == M[i, j] * Matrix.eye(1 << (2 * n)))
    # Vacuum compression: all lower entries are sorted before all upper entries.
    for size in range(0, 4):
        for seq in product(range(2 * n), repeat=size):
            inversions = sum(1 for p in range(size) for q in range(p + 1, size)
                             if seq[p] >= n and seq[q] < n)
            ordered = tuple(sorted(seq, key=lambda z: z >= n))
            full = Matrix.eye(1 << (2 * n))
            for z in seq:
                full = full * lifted[z]
            compressed = full[:1 << n, :1 << n]
            plain = Matrix.eye(1 << (2 * n))
            for z in ordered:
                plain = plain * (a[z] if z < n else a[z - n].H)
            check("vacuum compression", compressed == (-1) ** inversions * plain[:1 << n, :1 << n])


# Four-output magnetic square with exact Pauli and antisymmetric spin algebra.
eps = Matrix([[0, 1], [-1, 0]])
pauli = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1))
planes = [x * y for x, y in ((pauli[0], pauli[1]), (pauli[0], pauli[2]),
                              (pauli[1], pauli[2]))]
for x in planes:
    check("Clifford epsilon", x * eps == eps * x.conjugate())
for x, y in product(planes, repeat=2):
    check("Clifford trace", (x.H * y).trace() == 2 * int(x == y))

n = 4
phys = car(n)
R = Matrix([[2, 1], [1, 2]])
M = R * R.T
a = [[lin(list(R.row(i)), phys[s::2]) for s in range(2)] for i in range(2)]
for q in range(1, 5):
    for r in range(-2, 3):
        h = [Matrix([r + i, 2 * r - i * q]) for i in range(3)]
        expected = 2 * sum((v.T * M * v)[0] for v in h) * Matrix.eye(1 << n)

        def row(s, upper):
            value = zeros(1 << n)
            for plane, v in zip(planes, h):
                mat = plane * eps if upper else plane
                for pos, spin in product(range(2), repeat=2):
                    field = a[pos][spin]
                    value += v[pos] * mat[s, spin] * (field.H if upper else field)
            return value

        outputs = [row(s, upper) for upper, s in product((True, False), range(2))]
        for side in (0, 1):
            square = sum((z.H * z if side == 0 else z * z.H for z in outputs),
                         zeros(1 << n))
            check("magnetic four-output square", square.expand() == expected)


# Exponential Gram-kernel summation: exact finite profile bound on a periodic line.
for N in (3, 5, 8, 13, 21):
    for rnum, rden in ((1, 3), (2, 5), (3, 7)):
        r = F(rnum, rden)
        kernel_sum = 1 + 2 * r / (1 - r)
        for f in product(range(-2, 3), repeat=min(N, 5)):
            ff = list(f) + [0] * (N - len(f))
            lhs = F(0)
            for x in range(N):
                for y in range(N):
                    dist = min((x - y) % N, (y - x) % N)
                    lhs += abs(ff[x] * ff[y]) * r ** dist
            rhs = kernel_sum * sum(v * v for v in ff)
            check("exponential profile bound", lhs <= rhs)
        for length in range(0, 12):
            partial = sum(r ** j for j in range(length + 1))
            check("geometric exponential sum", partial <= kernel_sum)


# Uniform Neumann ratio on the stated mass interval m>-1.
for m in (F(-9, 10), F(-1, 2), F(0), F(3, 2), F(9)):
    q = F(3, 4) if m == F(-1, 1) else F(3, 1) / (4 + m)
    check("Neumann ratio", q < 1)
    for length in range(0, 16):
        check("Neumann tail", sum(q ** j for j in range(length + 1)) <= 1 / (1 - q))


print(dict(hits))
print("Independent Wilson joint odd blocks:", sum(hits.values()), "exact checks passed")
```

Verbatim stdout:
```text
{'lifted exterior CAR': 52, 'physical Gram': 13, 'vacuum compression': 344, 'Clifford epsilon': 3, 'Clifford trace': 9, 'magnetic four-output square': 40, 'exponential profile bound': 37875, 'geometric exponential sum': 180, 'Neumann ratio': 5, 'Neumann tail': 80}
Independent Wilson joint odd blocks: 38601 exact checks passed
```

The diagnostic is finite exact evidence, not a proof of the infinite-volume theorem or of the inherited source inputs.

Signed by OpenAI Codex GPT-6 /root/scope, 14 December 2026.
