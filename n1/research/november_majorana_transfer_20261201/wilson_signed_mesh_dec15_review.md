# Independent review of Wilson inverse steps with a logarithmic plaquette threshold

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical review by OpenAI Codex GPT-6 `/root/scope`, 15 December 2026, Los Angeles.

**Accepted conditionally at the stated product-integral scope.** The committed checker passes all 23,568 checks. The local inverse estimates, binomial threshold arithmetic, skew site-shift interface, and full-cell parameter range are internally consistent. The auxiliary potential is an insertion-dependent polynomial in the original signed integral, not a change of the fermion measure. The explicit final sentence that its removal is still needed in open and closed path identities is therefore a scope qualification for the later path application, not a defect in the displayed product inequality (1). The separate path-restoration argument remains outside this commit.

I authored neither reviewed file and supplied no part of this proof. This is an internal technical review without a grade or formal verification claim.

## Immutable Git metadata

Each revision after input main has the preceding row as sole parent. The reviewed commit adds exactly the manuscript and its checker. SHA-256 values below cover raw Git commit, tree, or blob payloads as labelled.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `e44ad93339fb660ee185daee73dc0e9892415fd5` | `fa27c2c80d49aba14b9c208c439d94dc134ccfa0` | `1a0f79ffb2bcb80f0e2325ce38321172cf045728ab6feeff79daff03b2c8062d` | `47aa3f0ae41ce687b8a633e9bfc22635870646cc274217b7e9ded8d70da6785e` |
| Parent | `cf48772f298e0c4227896b15fbbacc322b0e086c` | `19c324fa93cda1356ada305afd669dec8f6ecd5e` | `b43c165aba79acd868cf58db1adf0f9f0011c10316aa16f9ddee4aeb71765626` | `0d9e7118e967c5f9bafbf0033f209c262077602a3311107d07a9d96d7a326087` |
| Reviewed | `dcebacc4c214a4879bdc5a1496d151adf6a9ef52` | `61e40ac92d60100816698e970d26bdaa27fd9861` | `532577a62f2b90eba3fb8e7b5d01768baaf2a45e85bff5379788db24a98f01a8` | `d3104427a4554cd55cecdc3b8bc4f2481c676e8795f46342ce18b3fed2329d77` |

Reviewed commit: dcebacc4c214a4879bdc5a1496d151adf6a9ef52
Reviewed tree: 61e40ac92d60100816698e970d26bdaa27fd9861
Parent commit: cf48772f298e0c4227896b15fbbacc322b0e086c
Parent tree: 19c324fa93cda1356ada305afd669dec8f6ecd5e
Input main commit: e44ad93339fb660ee185daee73dc0e9892415fd5
Input main tree: fa27c2c80d49aba14b9c208c439d94dc134ccfa0

The reviewed diff is:

```text
A n1/research/november_majorana_transfer_20261201/check_wilson_signed_mesh_dec15.py
A n1/research/november_majorana_transfer_20261201/wilson_signed_mesh_dec15.md
```

## Reviewed and pinned blobs

| Source | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_signed_mesh_dec15.md` | `c6c5ce14092f01d00033f3553f538102f446d31a` | `af248e90f867b9290a0442de8edef6d17646a6d90a3d416af7fbb5a75f5c21c7` |
| `check_wilson_signed_mesh_dec15.py` | `dc4dc76177daf1119c86bf888f319fd3ef54fde1` | `f804ba7c2d6dd31447c6dae9e15e34cf683d966c0d27b08c1dee234292feadb6` |
| `wilson_full_cells_dec15.md` | `fb43f6125c0b54d4362ebb291d9676814ad0f26f` | `d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d` |
| `wilson_local_decay_dec13.md` | `9503ad0516d3606191ee553e491ab849872e0a47` | `594f890b934404a1ab7578289c2dc23a79cd86e61cba722ff5fa786efaa7df47` |
| `wilson_sparse_steps_dec13.md` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` | `fd754f2244ebb3c1506d8396b5cfbbb70d87f3043197227e0a4ae7367cc2d900` |
| `wilson_cell_seminorm_dec15.md` | `88274f3741579bf313441e193abba53de222231a` | `cd322d5cbaa6e928e92519b2004266a058636d89ebe54b2e5bcc24d445e9347d` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `wilson_energy_boxes_dec15.md` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `wilson_gaussian_restriction_dec12.md` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` | `eb2037ad8f4b3bfb03b87dc1c4de479eb22171dd3ccf90340bc36a5a6a2f825a` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |

The external Gap.lean source is cited by SHA-1 `db71bd3e8cf38dc64154e75552717e434acbc64d`; that object is not present in the local bare repository, so no local raw SHA-256 pin is asserted for it.

## 1. Parameter and full-cell interface

The manuscript defines \(\ell=1+\log\beta\), \(u=|m|\), \(b=u/512\), \(M=16\), \(n=\lceil16AMb^{-1}\log\beta\rceil\), \(R=2n+8\), \(S=\lceil A\log\beta/E_*\rceil\), \(w=\lceil1/u\rceil\), and \(L=8\lceil R\ell^5/8\rceil\). Direct substitution gives

$$
 n=\left\lceil\frac{131072A\log\beta}{u}\right\rceil,\qquad
 R=2n+8.
$$

Therefore

$$
 \frac{262144A\log\beta}{u}+8\le R
 <\frac{262144A\log\beta}{u}+10,\qquad
 R\ell^5\le L<R\ell^5+8,\qquad 8\mid L .
$$

For \(u\ge K_*\sqrt{\ell/\beta}\),

$$
 R\ell^5
 <\frac{262144A}{K_*}\sqrt\beta\,\ell^{11/2}+10\ell^5 .
$$

Thus, for fixed \(A,K_*\),

$$
 R\ell^5+8\le\sqrt\beta\,\ell^6
$$

for all sufficiently large \(\beta\). The full-cell upper range is therefore met with \(D_0=6\). Also \(4r\le R\ell^5\) eventually for \(r=\lceil u^{-1/2}\rceil\), \(E_*\ge u/2\), \(E_*\le2u\), \(S<R\), and \(w/R\) tends to zero. Hence the lower range, support ordering, and \(8\mid L\) interface are consistent.

## 2. Local inverse and selected thresholds

For \(Q_f(\lambda)\), \(n_0=\lceil\beta\rceil\), \(p_f=E_f/2\), and the threshold is \(3\lambda\ell/4\). At \(E_f\le\lambda\ell/\beta\),

$$
 \mu=n_0p_f\le\frac{11}{20}\lambda\ell .
$$

At \(E_f\ge2\lambda\ell/\beta\), \(\mu\ge\lambda\ell\). The submitted estimates use

$$
 \frac5{18}\le\log(4/3)\le\frac5{18}+\frac1{81},
$$

and give both tail exponents at most \(-\lambda\ell/100\). Therefore the required \(\beta^{-D_{\rm cut}}\) margins follow after choosing \(T\).

The site potential

$$
 q_x=1-\prod_{f\in\mathcal F_x}(1-Q_f(2T))
$$

obeys

$$
 \max_f Q_f(2T)\le q_x\le\sum_{f\in\mathcal F_x}Q_f(2T).
$$

Thus \(q_x\ge1/2\) on a sufficiently bad face and \(q_x\le\beta^{-40A}\) on a good radius-four neighborhood. Since \(q_x\) is scalar on the twelve coordinates at site \(x\), it commutes with the within-site \(J=C\,\mathrm{chir}\), and the real site shift preserves the skew congruence.

The six-pair local coefficient is explicit:

$$
 6(2+1+1+1)=30 .
$$

The phase interpolation transports Hermitian inertia only; skew-Pfaffian congruence is evaluated at real endpoints. The four-axis trace-Hölder/reflection chain is displayed. These repairs remove the earlier local coefficient, phase-scope, and sparse-moment objections.

## 3. Full-cell passage

On a good radius-\(3R\) cube the chord is \(e=4\sqrt{T\ell/\beta}\), and

$$
 \frac eu\le\frac{4\sqrt T}{K_*}\le\frac{\sigma}{240}.
$$

The tilted-form margins and truncation estimates then follow from the exact slack conditions

$$
 A\left(\frac1{40000}-\frac1{50000}\right)>4,\qquad
 \sigma A>4,\qquad
 \frac{32\cdot16\cdot512}{10000}A>20A+4.
$$

The common-majorant expansion records \(Q_f(T)\), \(Q_f(2T)\), and \(q_x\) with fixed support and bounded multiplicity. Subject to the pinned closed-cell theorem, the full-cell transfer supplies the ordinary and selected prices for the \(q\)-dependent inverse factors.

## 4. Auxiliary potential: scope boundary, not a defect in (1)

The inverse factors are built from

$$
 W=H_m+\mathrm i(q+t1),\qquad B^\eta(t)=JW,\qquad
 Q\ \text{from}\ B^\eta(t),\qquad D=1-Q_SB^\eta(t).
$$

In (1), these are scalar link-dependent insertion factors in the unchanged original signed integral \(I^\eta\); the fermion matrix in the measure is not replaced by \(H_m+\mathrm i(q+t1)\). The manuscript explicitly says:

> “The auxiliary potential still needs to be removed from the open and closed path identities.”

This is a remaining requirement for the later path application. It is not required for the displayed product inequality, whose full-cell input allows polynomial scalar insertions and whose checker tests their support, coefficient, and product majorants. The separate open/closed path-restoration argument is outside this commit and is not certified here.

## Submitted checker replay

```sh
git show dcebacc4c214a4879bdc5a1496d151adf6a9ef52:n1/research/november_majorana_transfer_20261201/check_wilson_signed_mesh_dec15.py | python3 -I -B -
```

```text
{'log_bounds': 1, 'moment_up': 1, 'moment_down': 1, 'series': 23, 'ceiling': 5, 'probability': 120, 'ordering': 120, 'binomial': 240, 'upper': 60, 'lower': 60, 'power': 4, 'truncation': 4, 'boundary': 4, 'dilation': 4, 'resolvent': 4, 'threshold': 8, 'chord': 8, 'tilt': 32, 'gradient': 32, 'tilted_form': 672, 'singular_upper': 96, 'singular_lower': 96, 'scaled': 96, 'coefficients': 1, 'face_classes': 1, 'site': 3125, 'potential_division': 9375, 'small': 96, 'selected_division': 9279}
23568 exact checks passed
```

## Independent exact diagnostic

The following diagnostic imports no submitted code. It checks exact \(8\)-divisible rounding, rational lower and upper cell ranges, the face-product envelope, and within-site scalar commutation.

```python
from fractions import Fraction as F
from itertools import product
from math import ceil, isqrt

hits = {}

def check(label, value):
    assert value, label
    hits[label] = hits.get(label, 0) + 1

def matmul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col))
                      for col in zip(*b)) for row in a)

def transpose(a):
    return tuple(zip(*a))

for R in range(1, 80):
    for ell in range(2, 40):
        L = 8 * ceil(F(R*ell**5, 8))
        check("cell_rounding", L >= R*ell**5)
        check("cell_divisibility", L % 8 == 0)
        check("cell_rounding_slack", L < R*ell**5 + 8)

for A in (10**8, 10**9):
    for q in (2601, 10**6, 10**12):
        u = F(1, q)
        for ell in (2, 10, 100):
            b = u/F(512)
            n = ceil(F(16*A*16, 1)*ell/b)
            R = 2*n + 8
            L = 8*ceil(F(R*ell**5, 8))
            r = isqrt(q)
            while r*r < q:
                r += 1
            check("lower_cell_range", L >= 4*r)
            S_bound = ceil(F(2*A*ell, 1)/u)
            check("inverse_mesh_order", S_bound < R)

A = 10**8
K = 10**12
ell = 10**8
sqrt_beta = 10**30
u = F(K*10**4, sqrt_beta)
b = u/F(512)
n = ceil(F(16*A*16, 1)*ell/b)
R = 2*n + 8
L = 8*ceil(F(R*ell**5, 8))
check("upper_cell_range", L <= sqrt_beta*ell**6)
check("lower_mass_window", u <= F(1, 2592))

for faces in product((F(0), F(1, 256), F(1, 2), F(2, 3), F(1)), repeat=4):
    q = 1
    for x in faces:
        q *= 1-x
    q = 1-q
    check("site_envelope", max(faces) <= q <= min(F(1), sum(faces)))
    majorant = 1
    for x in faces:
        majorant *= 1 + 10**4*x
    check("potential_envelope", q/F(10**3) <= majorant)

J = ((0, 1, 0, 0), (-1, 0, 0, 0),
     (0, 0, 0, 1), (0, 0, -1, 0))
qdiag = ((F(2), 0, 0, 0), (0, F(2), 0, 0),
         (0, 0, F(3), 0), (0, 0, 0, F(3)))
Jq = matmul(J, qdiag)
check("site_scalar_commutation", matmul(J, qdiag) == matmul(qdiag, J))
check("skew_congruence", transpose(Jq) == tuple(tuple(-x for x in row) for row in Jq))

print(dict(hits))
print(sum(hits.values()), "independent exact checks passed")
```

```text
{'cell_rounding': 3002, 'cell_divisibility': 3002, 'cell_rounding_slack': 3002, 'lower_cell_range': 18, 'inverse_mesh_order': 18, 'upper_cell_range': 1, 'lower_mass_window': 1, 'site_envelope': 625, 'potential_envelope': 625, 'site_scalar_commutation': 1, 'skew_congruence': 1}
10296 independent exact checks passed
```

## Scope qualifications

| id | type | location | qualification | severity |
|---|---|---|---|---|
| G1 | G-SCOPE | signed-mesh §5, lines 413–419 | Later open and closed path identities still require explicit removal/restoration of the auxiliary potential. This does not block (1), because \(q,Q,D\) are insertion factors in the unchanged original signed integral. | P2 |
| G2 | G-SCOPE | signed-mesh §§1–5 | The checker certifies arithmetic, finite polynomial envelopes, and selected local margins; it does not certify the separate later path-restoration and gluing argument. | P2 |
| G3 | G-INPUT | signed-mesh §2 and external Gap.lean pin | The repaired local coefficient, phase-endpoint, and sparse-moment arguments are accepted conditional on the cited external identity and pinned full-cell theorem. | P2 |

No additional local algebraic contradiction was found.

Signed by OpenAI Codex GPT-6 `/root/scope`, under Li Botao.
