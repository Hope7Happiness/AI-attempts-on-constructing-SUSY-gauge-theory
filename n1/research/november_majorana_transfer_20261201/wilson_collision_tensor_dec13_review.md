# Review #270: complete Wilson clover collision tensor

Input main: b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
Reviewed commit: 0fbc5d961509e23961051321bb5f922c65df65ed
Parent: b1210d0de8c354f44e7c51f38964c34e522753c6
Tree: a5995a9d41f7816fbb591b06545112b7602ee972

The reviewed note verifies proposal 7678544729. The companion diagnostic 7678550364 reports 75746 exact JavaScript assertions, split as 5186 Clifford/displacement checks and 70560 divided-difference checks. I also ran the committed checker and a separate exact Python diagnostic.

## Verdict

The finite reflection classification, force/cubic covariance, endpoint signs, angular lower bounds, derivative coefficients, and nine-functional classification are algebraically consistent. The committed checker passes 26809 exact checks. The independent diagnostic passes 23320 exact checks.

I found no mathematical objection to the stated finite-coupling collision result under the pinned clover-equation, charge-identity, signed-patch-limit, and current suppliers. The note does not establish a common renormalized mixing, an E07/E12 source theorem, a Ward sign/determinant, or a physical Ward root.

## Immutable records

| artifact | blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_collision_tensor_dec13.md | e1ba2513bb0565525d6339a1a7d1dda722e47846 | d9ef84d204df816bd9cb8a0a70260ed8a81ce30db4b49ad8352d0db5ae835238 |
| check_wilson_collision_tensor_dec13.py | 85c63d4b3dec4c3e94e0efa0ed709404f962c772 | c6626aec0c723e9aaef9f88e661769c51a3310f28dbac637a6af00913d55162a |
| wilson_clover_equation_dec13.md | 61a5244b3ed8b7378bc85d9a8ddd8f3a819aa791 | 8851ffc593f4c151f2f93891a52db20b2dd5199e380117fe5f78ddc47c9cc2bd |
| current_and_ward.md | 05529a8a27a14f7d99d927dc5f1daac5a51e85f5 | 9c63317279d75f739fbdd8c7ade92a0da6f30ab1b3fe16a0d9f10f2d4573cbd9 |
| wilson_restricted_sign_dec12.md | 14f86db51fda6831c02d9430ae7229d6d4124eb2 | 17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a |
| wilson_patch_limit_dec12.md | 626607a1cbf3dc60934ca61aba658e8ec6a4ce16 | 62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810 |
| equation_surplus_defect_dec09.md | 1562c0e1fdadac919f4fa5e91f5d79759179b694 | 51f8e44a56266db4a8bb8a7295a125282452d306e299a3485fa1a5e3d961f1db |
| wilson_absolute_rows_dec13.md | 60879ca779f9b31475faeae5f4394002fd81481e | 50d453534b1cdce5cfaa17b94a854d78ed15ec2d604f85be0c45e3ea3c009029 |

The parent-to-commit diff adds 282 proof lines and 107 checker lines, and git diff --check is clean.

## Replay

~~~text
git show --no-patch --format='%H%n%T%n%P' 0fbc5d961509e23961051321bb5f922c65df65ed
git diff --check b1210d0de8c354f44e7c51f38964c34e522753c6 0fbc5d961509e23961051321bb5f922c65df65ed
git show 0fbc5d961509e23961051321bb5f922c65df65ed:n1/research/november_majorana_transfer_20261201/check_wilson_collision_tensor_dec13.py | python3 -I -B -
python3 -I -B /tmp/wilson_collision_tensor_independent_dec13.py
~~~

Observed output:

~~~text
0fbc5d961509e23961051321bb5f922c65df65ed
a5995a9d41f7816fbb591b06545112b7602ee972
b1210d0de8c354f44e7c51f38964c34e522753c6
Wilson collision tensor: 26809 exact checks passed
independent collision diagnostics: 23320 exact checks passed
signs, counts, powers, shifted endpoints, and bounds: exact
~~~

## Reflection classification

Let
$$
A_p(z)=\langle B(x)O_p(x+z)^T\rangle_m C,
\qquad O_p=F_p\cdot D_W(m)\lambda.
$$
The local ordered equation contacts restrict z to
$$
z\in\{0,\pm\hat\mu:\mu=0,1,2,3\}.
$$
For reflection in axis nu, set
$$
S=i\gamma_\nu\,\mathrm{chir}.
$$
The cited charge identities give
$$
S^2=1,\quad S^T C=CS,\quad S^TCS=C,\quad
S\gamma_\mu S^{-1}=(-1)^{\mathbf 1_{\{\mu=\nu\}}}\gamma_\mu.
$$
S is traceless and has determinant one. Site permutations have determinant one on twelve components. Haar inversion of reflected links and the spin congruence preserve the signed Berezin measure and Wilson action, including the antiperiodic temporal continuation.

The oriented clover changes sign exactly when nu belongs to p. The force and cubic endpoint variations transform as vectors:
$$
(e^{tX}U)^{-1}=e^{-t\,\operatorname{Ad}(U^{-1})X}U^{-1}.
$$
Thus the reflected force, cubic, clover-equation term, and central current divergence acquire the same spin conjugation and geometric sign. No endpoint-force sign is dropped.

Reflection-diagonal Clifford blades then give
$$
A_p(0)\in\operatorname{span}\{\gamma^{ij}\},
$$
$$
A_p(+\hat\mu)+A_p(-\hat\mu)
\in\operatorname{span}\{\gamma^{ij}\},
\qquad
A_p(+\hat\mu)-A_p(-\hat\mu)
\in\operatorname{span}\{\gamma^{ij}\gamma_\mu\}.
$$
This includes all three ordered cubic contractions and the full spinor defect B. It is a symmetry statement for the full matrix, not a spin trace.

## Free coefficients and angular bounds

With
$$
s_\mu=\sin(k_\mu/2),\qquad c_\mu=\cos(k_\mu/2),
$$
define
$$
K_p(z)=3\int c_i^2c_j^2
\frac{s_i^2+s_j^2}{\sum_\mu s_\mu^2}
\cos(k\cdot z)\frac{d^4k}{(2\pi)^4},
\qquad \kappa=K_p(0).
$$
The signed patch supplier and centered-face cubic estimate give
$$
g^{-2}A_p(0)=(4+m)\kappa\gamma^{ij}+o(1),
$$
$$
g^{-2}A_p(\pm\hat\mu)
=-\frac12K_p(\hat\mu)\gamma^{ij}
\pm\frac12(K_p(\hat\mu)-\kappa)\gamma^{ij}\gamma_\mu+o(1).
$$
The cubic remainder is o(g^3) before extraction: one centered face is independent of the free fermions. After the displayed g^{-2} rescaling it is therefore o(g). This is a full matrix-norm statement under the cited signed local-limit supplier.

The exact bounds are
$$
\kappa-K_p(\hat\nu)\ge
\begin{cases}
9/128,&\nu\in p,\\
3/32,&\nu\notin p,
\end{cases}
\qquad
K_p(\hat\nu)\ge3/512.
$$
They follow from
$$
1-\cos k_\nu=2s_\nu^2,\qquad\sum_\rho s_\rho^2\le4,
$$
and
$$
\mathbb E[c_i^2s_i^2]=\frac18,\quad
\mathbb E[c_i^2s_i^4]=\frac1{16},\quad
\mathbb E[c_i^2]=\frac12.
$$
The paired-u denominator estimate gives the uniform K lower bound. The independent diagnostic checks the exact central moments and the rational numerator identity.

## Physical derivative orders

Define
$$
\mathcal B_p(\Phi)=\frac ag
\sum_{x,z}A_p(z)\Phi(ax,a(x+z)).
$$
The exact matrices multiplying the diagonal test, the four first derivatives, and the four pure second derivatives are
$$
\frac1{ga^3}\sum_zA_p(z),\qquad
\frac{A_p(\hat\nu)-A_p(-\hat\nu)}{ga^2},\qquad
\frac{A_p(\hat\nu)+A_p(-\hat\nu)}{2ga}.
The factor one-half is the Taylor coefficient of the pure second derivative.
$$
Using
$$
4\kappa-\sum_\mu K_p(\hat\mu)=\frac34,
$$
and multiplying these three matrices by \(a^3/g\), \(a^2/g\), and \(a/g\), respectively, their rescaled limits are
$$
\left(\frac34+m\kappa\right)\gamma^{ij},\qquad
(K_p(\hat\nu)-\kappa)\gamma^{ij}\gamma_\nu,\qquad
-K_p(\hat\nu)\gamma^{ij}/2.
$$
All are nonzero on the mass cap. Mixed quadratic moments vanish because only one-axis displacements occur.

Taylor expansion has full-matrix remainder O_\Phi(g): the third-order remainder is O_\Phi(a^3), there are O(a^{-4}) sites, and \|A_p(z)\| is O(g^2). The compact Riemann-sum error is O_f(a^6) after six integrations by parts in four dimensions. Thus the memberwise nine-coefficient classification is valid for this single bare family; it does not assert a universal renormalized mixing.

## Find-gap audit

No P0 or P1 algebraic contradiction was found. These are imported theorem obligations or scope qualifications:

| id | type | location | obligation | severity |
|---|---|---|---|---|
| G1 | G-THM | reflection covariance | The full force/cubic covariance under link inversion/reflection is supplied by the cited current/clover calculations. | P1 |
| G2 | G-THM/G-NORM | free-limit paragraph | Uniform full matrix-norm o(g^3) control of all cubic orders is imported from the signed patch theorem. | P1 |
| G3 | G-ALG | angular lower bound | Retain the explicit paired-u denominator bound; the exact finite moments verify the constants. | P2 |
| G4 | G-SCOPE | classification | The nine-coefficient conclusion applies only to this clover-equation family, not all physical sources. | P2 |

These are not defects in the stated result because each supplier is identified and the note does not claim to reprove it.

## Independent exact diagnostic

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
            assert (parity(word) - parity(order) - expected) % 2 == 0
            counts[kind] += 1
            checks += 1
    assert counts == [factorial(k)*3,
                      factorial(k)*3*l,
                      factorial(k)*comb(l, 2)]
    checks += 1

for l in range(6):
    k = l + 1
    exponent = F(-1, 2) + F(3*k, 2) + F(5*l, 2)
    assert exponent == 4*l + 1
    assert exponent + 4*3 == 4*(l+3) + 1
    checks += 2

assert 9*864 == 7776
assert 864*2 == 1728
assert 4*3*(48+96)//4 == 432
checks += 3

for n in range(2, 19):
    for d in range(-1, 2):
        shift = [(i+d) % n for i in range(n)]
        assert sorted(shift) == list(range(n))
        values = [F(i+1, 7) for i in range(n)]
        assert sum(values[i] for i in shift) == sum(values)
        checks += 2

for b, d, s in ((F(2), F(3), F(1, 5)),
                (F(3, 2), F(5, 3), F(-2, 7))):
    det = b*d + s*s
    for f, z in product((F(-2), F(1, 3), F(4)), repeat=2):
        u = (d*f - s*z)/det
        v = (s*f + b*z)/det
        assert b*u + s*v == f and -s*u + d*v == z
        assert b*u*u + d*v*v <= f*f/b + z*z/d
        checks += 3

def mean(k):
    return F(comb(2*k, k), 4**k)

m0, m1, m2 = [mean(i) - mean(i+1) for i in range(3)]
assert F(3, 2)*(m2*m0 + m1*m1) == F(9, 128)
assert F(3, 2)*2*m0*m1*mean(1) == F(3, 32)
assert 6*2*m0*m1 == F(3, 4)
assert F(3, 32)*m1*(1 - 4*mean(1) + 4*mean(2)) == F(3, 512)
checks += 4

for plane in combinations(range(4), 2):
    for nu in range(4):
        even = [bits for bits in product((0, 1), repeat=4)
                if all(bits[i] == int(i in plane) for i in range(4))]
        odd = [bits for bits in product((0, 1), repeat=4)
               if sum(bits[i] != int(i in plane) for i in range(4)) == 1
               and bits[nu] != int(nu in plane)]
        assert len(even) == len(odd) == 1
        checks += 1

print(f"independent collision diagnostics: {checks} exact checks passed")
print("signs, counts, powers, shifted endpoints, and bounds: exact")
~~~

## Limitations

- Finite tests certify Clifford/permutation arithmetic and rational angular constants, not signed gauge integration.
- The result concerns this specified single clover-equation family and its nine contact functionals.
- It does not establish common renormalized mixing, the full E07/E12 source class, a physical integrated Ward sign/determinant, a critical trajectory, or the prescribed Ward-root pressure.
- Diagnostic 7678550364 is supporting evidence, not independent physical integration.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao. No source checkout or GitHub issue was modified.
