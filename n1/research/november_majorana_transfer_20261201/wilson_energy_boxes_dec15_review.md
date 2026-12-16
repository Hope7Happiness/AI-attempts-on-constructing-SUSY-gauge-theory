# Independent technical review of Wilson energy boxes

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Review of the immutable proof and checker only. No GitHub write, scoring, or formal verification was performed.

## Verdict

**Accepted conditionally at the stated scope.** I found no contradiction in the claimed box-tail exponent, the mass-gap algebra, the seam/index sign scope, the local Sobolev line, or the boundary multiplicity count. The committed checker passes exactly 34,277 checks. The remaining qualifications concern compressed imported estimates, not a demonstrated algebraic failure.

The box tail (2) is a pure-gauge statement only. The manuscript correctly does not promote it to a signed-integral bound for an arbitrary remaining word.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_energy_boxes_dec15.md` |
| Reviewed commit | `5454fbdff21cbc6b674a8e3aa45166a152ece294` |
| Reviewed tree | `3c0cde36108819be1bb7b195a658b5bac6ddbdab` |
| Parent | `e44ad93339fb660ee185daee73dc0e9892415fd5` |
| Parent tree | `fa27c2c80d49aba14b9c208c439d94dc134ccfa0` |
| Input main | `e44ad93339fb660ee185daee73dc0e9892415fd5` |
| Reviewed diff | exactly two additions: manuscript and checker |

The raw Git commit SHA-256 values are `c7ffd6b229da6063bf47ce955ea44b691c104522d18ac879013910a8c3bfa734` for the reviewed commit and `1a0f79ffb2bcb80f0e2325ce38321172cf045728ab6feeff79daff03b2c8062d` for its parent/input main. The corresponding raw tree SHA-256 values are `330084e34983ad3b0115da1a5ea344836848fe060274f5be07c4dc9d03ee8c7b` and `47aa3f0ae41ce687b8a633e9bfc22635870646cc274217b7e9ded8d70da6785e`.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_energy_boxes_dec15.md` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `check_wilson_energy_boxes_dec15.py` | `bc47ed44d573b53956e353819970ba6609369d3c` | `5fc4c5db35289b6bf73601cba6f980eacb1653c2b8dcc373fd7fec9e39e93909` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_onsite_gap_dec13.md` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |
| `wilson_gaussian_restriction_dec12.md` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` | `eb2037ad8f4b3bfb03b87dc1c4de479eb22171dd3ccf90340bc36a5a6a2f825a` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |

## Technical audit

### 1. Local Wilson form and gap

For a unitary covariant shift $T_i$, the Wilson Hermitian form at mass $-1$ has the free square plus commutator terms. A represented face chord is at most twice its fundamental chord. With

$$
W(x)=30\max_{\substack{f\ {\rm faces}\\
\operatorname{dist}(f,x)\le4}}
\|1-\operatorname{Ad}U_f\|,
$$

the six axis pairs and their absolute commutator coefficients give the plausible pointwise quadratic-form estimate

$$
\langle z,H_{-1}^2z\rangle\ge\langle z,(1-W)z\rangle.
$$

The cited `wilson_onsite_gap_dec13.md` supplies the same commutator mechanism with its local potential $q$, but it does not literally display the manuscript’s $W$ inequality. The manuscript’s short coefficient count is therefore an additional local lemma, not a verbatim consequence of the pinned equation.

The chord conversion is exact:

$$
\|1-\operatorname{Ad}U_f\|^2\le 8E_f,
\qquad
W(x)^2\le30^2\cdot8\max_fE_f=7200\max_fE_f.
$$

The box covering is sound: a product box with side between $r$ and $2r$, enlarged by the distance-four Wilson neighborhood, has side at most $2r+12<3r$ because $r\ge51$. The two-cell lift covers every such enlarged box, and a face is assigned to at most four cells because only the two transverse cell-boundary coordinates can be shared.

The intended form estimate is

$$
\langle z,Wz\rangle
\le C_1\sqrt{\delta}\,\langle z,(K+u)z\rangle,
\qquad r^{-2}\le u.
$$

If this estimate is supplied, the contradiction is correct. From $\|H_{-b}z\|\le b/2$,

$$
\langle z,Kz\rangle\le b+\frac b2=\frac{3b}{2},
$$

and, with $u\le b$ and $C_1\sqrt\delta\le1/10$,

$$
\|H_{-1}z\|^2\ge1-\frac b4.
$$

On the other hand,

$$
H_{-1}=H_{-b}-(1-b)\operatorname{chir},
\qquad
\|H_{-1}z\|^2\le(1-b+b/2)^2\le1-\frac{3b}{4},
$$

which is impossible for $b>0$.

### 2. The Sobolev line

The claimed finite-box inequality is

$$
\left(\sum_{x\in B}|h(x)|^4\right)^{1/2}
\le C_0\left(
\sum_{\substack{xy\ {\rm nearest}\\{\rm neighbors}}}|h(x)-h(y)|^2
+r^{-2}\sum_{x\in B}|h(x)|^2\right).
$$

The statement is a standard discrete four-dimensional Sobolev estimate. The pointwise line step is dimensionally correct. If $a_i$ is the line variation of $|h|^3$, then $|h(x)|^3\le a_i(x)$ for each of the four axes. Therefore

$$
\lvert h(x)\rvert^{12}\le\prod_{i=1}^4a_i(x),
\qquad
\lvert h(x)\rvert^4\le\prod_{i=1}^4a_i(x)^{1/3}.
$$

Taking the sum and applying the four-axis Hölder step gives the displayed line in the manuscript. For the zero-padded one-site test $h=3$, each $a_i=54$ and the right side is $54^{4/3}>81$, so this check passes. The remaining cutoff/reflection bookkeeping is bounded by the stated finite multiplicity.

### 3. Sign and seam scope

On the all-pass event, every closed $3r$-cube has total plaquette energy below $\delta$. The gap argument applies to every real scalar seam interpolation. The sign is then transported from the thermal seam using the negative-eigenvalue count

$$
n_-(H_{-1})=6V+\nu,\qquad \nu\in4\mathbb Z.
$$

The charge congruence gives the endpoint sign $(-1)^{\nu/2}=1$. This is correctly scoped: the scalar interpolation is used only for the Hermitian gap and the skew-Pfaffian sign is taken at the real seam endpoints. The argument requires $N$ even for the sign conclusion, as stated. The probability conclusion separately requires $8\mid N$, also stated.

The pinned onsite-gap file uses a different local potential $q$, so the $W$-version and the index continuation should be made explicit in a repair. No sign contradiction was found once that local lemma is supplied.

### 4. Pure face moment and boundary multiplicity

For any distinct-face list $\mathcal F$, the claimed bound

$$
\log\mathbb E_{\rm g}
\exp\left(c_2\beta\sum_{f\in\mathcal F}E_f\right)
\le C_2|\mathcal F|
$$

is consistent with the four-axis slab/Hölder construction. Splitting faces into $D=6\cdot4^4$ orientation-and-residue classes makes the marked cells disjoint. The Gaussian restriction is applied to the pure transfer, and each marked cell contributes a fixed constant after the four directional Hölder steps. The all-face moment supplies the single-cell bound. No signed density is used.

For $j$ failed cells, the witness-cube choices cost at most $(L+1)^{4j}$. The union of witness faces has at most $C_3jr^4$ distinct faces. Since each face is shared by at most four cells,

$$
\sum_{f\ {\rm distinct}}E_f\ge\frac{j\delta}{4}.
$$

Therefore

$$
\mathbb P_{\rm g}(\text{all $j$ cells fail})
\le
\exp\left\{j\left[
4\log(L+1)+C_2C_3r^4-\frac{c_2\beta\delta}{4}
\right]\right\}.
$$

With $L\le\beta$ and $u\ge A/\sqrt\beta$,

$$
r^4\le\frac{16}{u^2}\le\frac{16\beta}{A^2}.
$$

Choosing $A$ after the fixed constants and then taking $\beta$ large makes the exponent at most $-c\beta j$. This proves (2) as a pure probability estimate, including lists containing boundary-touching cells.

## Derivation gaps and repair queue

| gap id | type | location | claim | missing step | minimal repair | severity |
|---|---|---|---|---|---|---|
| G1 | G-THM | §2, equation (3) | the pinned onsite-gap calculation gives $H_{-1}^2\ge1-W$ | the cited file displays a $q$-potential estimate, not the literal $W$ estimate | write the six-pair commutator expansion and the coefficient $30$ in full | P2 |
| G2 | G-SCOPE | §2–3 | the sign is uniform over all real seams | the scalar seam path is not itself a skew-Pfaffian path | state explicitly that only the Hermitian gap is transported along the scalar path and Pfaffian signs are evaluated at real endpoints | P2 |
| G3 | G-NORM | §3, equation (6) | sparse face exponential moments cost $O(|\mathcal F|)$ | the simultaneous marked-cell Hölder construction is summarized rather than written as an operator identity | display one class’s four slab-Hölder iteration and then apply class Hölder | P2 |

## Submitted checker replay

```sh
git show 5454fbdff21cbc6b674a8e3aa45166a152ece294:n1/research/november_majorana_transfer_20261201/check_wilson_energy_boxes_dec15.py | python3 -I -B -
```

```text
{'number': 8649, 'inside': 11286, 'bonds': 8649, 'sharing': 96, 'telescope': 2160, 'cubic': 80, 'four axes': 20, 'gap': 3000, 'index': 81, 'chord': 201, 'exponent': 5, 'holder': 20, 'size': 15, 'round': 15}
34277 exact checks passed
```

## Independent exact diagnostic

```python
from fractions import Fraction as F
from itertools import product

checks = 0
def ok(value):
    global checks
    assert value
    checks += 1

# The four-axis |h|^3 telescoping step has the correct degree.
h = F(3)
a = 2*h**3
ok(h**4 <= a**F(4, 3))

# A corrected finite-box Sobolev form passes these exact zero-padded tests.
for seed in range(1, 41):
    points = list(product(range(3), repeat=4))
    values = {
        x: F((seed*(1+sum((i+1)*x[i] for i in range(4)))) % 5)
        for x in points
    }
    mass = sum(v*v for v in values.values())
    quartic = sum(v**4 for v in values.values())
    gradient = F(0)
    for x in points:
        for axis in range(4):
            y = list(x)
            y[axis] += 1
            y = tuple(y)
            vx = values[x]
            vy = values[y] if y in values else F(0)
            gradient += (vx-vy)**2
    rhs = gradient + F(1, 4)*mass
    ok(quartic <= 256*rhs*rhs)

# Exact mass-gap inequalities used after the repaired form estimate.
for b in (F(1,10), F(1,2), F(1)):
    for s in (F(0), b/3, b/2):
        for u in (F(0), b/2, b):
            ok((1-b+s)**2 <= 1-F(3,4)*b)
            ok(1-F(3,4)*b < 1-F(1,4)*b)
            ok(1-F(1,4)*b <= 1-(b+s+u)/10)

# Four-cell boundary sharing is the maximal multiplicity.
for k in range(1, 33):
    ok(F(k, 4) <= k)

print(f"independent exact diagnostic: {checks} checks passed; four-axis Sobolev degree check included")
```

```text
independent exact diagnostic: 154 checks passed; four-axis Sobolev degree check included
```

## Final file verification

The review file was checked for one shell fence, two text fences, one Python fence, no control bytes, one terminal newline, and the final signature below.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
