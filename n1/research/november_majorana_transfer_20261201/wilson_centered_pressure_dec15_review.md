# Technical review of the centered signed Wilson comparison

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Review of the immutable proof and checker only. No GitHub write, grading, or public communication was performed.

## Verdict

**Accepted conditionally at the stated scope.** I found no P0 contradiction in (1)–(3) or in the transfer to arbitrary periods. The committed checker passes exactly 19,434 checks, and the independent exact diagnostic below passes 6,063 checks. The proof is valid conditional on the pinned transport, mass-trace, restricted-sign, Gaussian-restriction, surface, and thermal-grid inputs.

The result proves the centered signed comparison with cost $C_pVs$, for $s=u\beta^{-1-1/2000}$, at $\beta^{-3/8}\le u\le1/2592$, fixed $p\ge1$, and $i=1,4$. It does not prove a cutoff-independent absolute-to-signed ratio or a nonzero odd physical signal. Those exclusions are correctly stated in the manuscript.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_centered_pressure_dec15.md` |
| Reviewed commit | `51bb728a7ab6223411ea4acb9fc8b366ed772037` |
| Reviewed tree | `990b3b0eff9b3f46810729a84abddade5cb14639` |
| Parent | `c0c481e34e555932a19c68d7db69434a8bf773d4` |
| Parent tree | `84c14d75dc1da472eca20e59304ee87170a9f9fa` |
| Input main | `922fc36c9d7f77184b94d47245dd294c1da19fea` |
| Input-main tree | `8463657098795ead4213eabf9216e3eb9de07b05` |
| Reviewed diff | exactly two additions: manuscript and checker |

The raw Git commit SHA-256 values are `9cb70f28f64869d56a40d8b3fcee8999212b61f71790755752731a85114c3f1e`, `1f51d0e6dec2bbdc97d484917b56c83ead257fee70fde7838e69df5372901049`, and `fed35a5fdbabdaee55fb67a5b4dd647be06d94e3945edf9060d6744443b98e7f` for the reviewed commit, parent, and input main. The corresponding raw tree SHA-256 values are `ffeadda306ed08aae47fb65c7754af108d19b914089d92ea0015d4f2f72fbeac`, `cb4c13bf3820c86051d0c62eca68e4498da356ca822fd68d8df6af7c24122757`, and `3f735596333986b9431b703b25e8e1f0416eb2de53df5cebae44a223e782be18`.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_centered_pressure_dec15.md` | `88cd917fe9151d13faf73451932b27a0f8c062fe` | `87af75944dfca0c43a743829883f240f330a352d895799229ddf8f54112a60db` |
| `check_wilson_centered_pressure_dec15.py` | `cf51787cdb94770c6c5921d997a0730938b7120e` | `41f54050d19b7016ca589581f5f4c074a156017e2fc0e8492acc933091f4e3bf` |

## Pinned dependencies

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_opposite_masses_dec13.md` | `9d4d97b85562a49846040a8cabb13fce82035a99` | `fe4c566de28f76a9c2482da21a0eed314fb0ba00d581062c8e718e6e39972017` |
| `wilson_mass_trace_dec15.md` | `0fc7b7a8a967e4ac13c6c030baf30553f5145ee3` | `ef0f8752ba21173dee6291d6362052e501ac49674f511dfa960de962e261cb3d` |
| `wilson_smoothed_transport_dec13.md` | `56b8bcd110ac5a454d97577885003321cd1de5c7` | `a530b16688c4888d7f30e03d2bc1ee16480defb3a36015d674f03eb26fa419dd` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `../joint65_20261211/wilson_signed_comparison_dec12.md` | `1b60d1049d5084f067b900aaf554094ca3f539dd` | `b6f5f1d9328388e1a047e2c88b4d6034dba5abb34dc9ab3963968ea6995f07b8` |
| `wilson_gaussian_restriction_dec12.md` | `81db7883b8dac9461a4493044bf8440fa6d6ae2f` | `eb2037ad8f4b3bfb03b87dc1c4de479eb22171dd3ccf90340bc36a5a6a2f825a` |
| `wilson_restricted_sign_dec12.md` | `14f86db51fda6831c02d9430ae7229d6d4124eb2` | `17f9bc63989d814890a32929ba13d7dab12f6288d50309efd6ae4222cc6f283a` |
| `../joint65_20261211/signed_surface_dec12.md` | `57d14e93a5474be5fd5cf7591344fdd4e6ce8c2f` | `17029db45de18d77045b186d473bb7edcc4501baf5297777e39c3bb290c4418c` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |

## Technical audit

### 1. Positive anchor and orientation

For a unitary covariant shift $T$, the Wilson scalar part gives

$$
\operatorname{Re}D_W(+u)
=u1+\frac12\sum_\mu(2-T_\mu-T_\mu^*)
\ge u1.
$$

Each summand is $(1-T_\mu)(1-T_\mu)^*/2$. Thus $D_W(+u)$ has no zero singular value. The oriented Pfaffian is real by the charge-skew relation; continuation from large positive mass fixes the same sign throughout the accretive interval. This is the required positive anchor. The checker independently tests oriented pair fixtures and positive-anchor probability fixtures.

### 2. Common center and normalization

The fieldwise mass-trace input gives, on the common event,

$$
\frac{F_{-u}(\beta^{-1})-F_{+u}(\beta^{-1})
      -F_{-u,\mathrm f}(0)+F_{+u,\mathrm f}(0)}{V}
=\frac{2ua}{\beta}+\varepsilon_{\mathrm{field}},
\qquad |\varepsilon_{\mathrm{field}}|\le C_Bu\beta^{-1-1/2000}.
$$

After the mass integration, the positive-anchor normalization, and the restricted negative-mass lower bound, the manuscript obtains

$$
\log\frac{Z_i(m)}{Z_4(+u)}
=f(m)-f(+u)+\frac{V(u-m)a}{\beta}+\varepsilon,
\qquad |\varepsilon|\le CVs.
$$

The floor comparison gives

$$
\log\frac{C_m^\eta(\beta^{-1})}{P_{+u}^{(4)}}
=f(m)-f(+u)+\frac{V(u-m)a}{\beta}+\delta,
$$

with the one-sided version needed for the upper moment and the reverse version on the gapped numerator. Therefore

$$
-\log\frac{Z_i(m)}{Z_4(+u)}
 +\log\frac{C_m^\eta(\beta^{-1})}{P_{+u}^{(4)}}
=\delta-\varepsilon.
$$

The center cancels with its displayed sign. The coefficient $1/\beta$ and the factor $V(u-m)$ are therefore consistent with the mass-trace equation, not an additional normalization.

The dyadic inverse-square estimate is also sufficient. With lower edge $v=u/2$ and with the upper edge condition $2^jv\le9$,

$$
\sum_{\substack{j\ge0\\2^jv\le9}} (2^jv)^2\le\frac43(9)^2,
\qquad
\sum_{j\ge0}(2^jv)^{-2}\le\frac43v^{-2}=\frac{16}{3u^2}.
$$

Consequently the seam rank term is $O(N^3/u^2)$ and, after division by $V$, is $O((Nu^2)^{-1})=o(1)$ in the fixed compact $\beta/\log N$ regime. The $q^4/u^2$ term is $O(\beta^{-17/20})$ at the smallest allowed $u$.

### 3. The common event and seam transfer

The mass-trace event and the smoothed singular-count event are both invoked with parameter $2B$. Their intersection $\mathcal A$ has pure complement at most $e^{-BVq^2}$ after increasing the sufficiently-large threshold. The smoothed count is first stated for the thermal seam. Changing a spin seam changes only $O(N^3)$ Wilson rows and columns, so rank interlacing adds $O(N^3)$ to each singular-value count. The resulting log loss is $O(N^3\log\beta)$, and

$$
\frac{N^3\log\beta}{V}=\frac{\log\beta}{N}=o(s),
\qquad
s\ge\beta^{-3/8}\beta^{-1-1/2000}.
$$

The claim is valid for all sixteen seams after this finite-rank transfer.

### 4. Exceptional histories

The transported-resolvent bound controls the clipped product on every history by an exponential of an affine function of the gauge energy. The pure estimate for $e^{\beta E/2}$ makes every fixed power integrable because the induced coefficient of $E$ is eventually below $\beta/2$. The positive anchor normalization is controlled by both the first and inverse moments.

Writing the normalized clipped variable as

$$
X=e^{f(+u)-f(m)-V(u-m)a/\beta}
  \frac{C_m^\eta(\beta^{-1})}{P_{+u}^{(4)}},
$$

its pure-gauge numerator at power $p$ contains $\bigl(P_{+u}^{(4)}\bigr)^{1-p}\bigl(C_m^\eta(\beta^{-1})\bigr)^p$. Thus the powers $p$ and $1-p$ are handled in the change of law; Cauchy–Schwarz handles the exceptional indicator. This is the required accounting in equation (3), including $p>1$.

### 5. Restricted negative-mass lower bound

The Gaussian restriction supplies $0\le w_R\le1$, the integrated inequality $Z_4(-u;k)\ge Z_4(-u;k_R)$, and

$$
\mathbb E_{+u}^{(4)}w_R\ge e^{-VD},
\qquad D=C\beta^{1536}e^{-c\beta R^2}=o(s).
$$

With $R=u/2048$, $\beta R^2\ge\beta^{1/4}/2048^2$ at the lower endpoint, so the asymptotic requirement $\beta R^2\ge128$ is eventually satisfied. Since $w_R\le1$,

$$
\mathbb E_{+u}^{(4)}[w_R1_{\mathcal A}]
\ge e^{-VD}-\mathbb P_{+u}^{(4)}(\mathcal A^c)
\ge\tfrac12e^{-VD}
$$

eventually. The restricted-sign input gives $P_{-u}^{(4)}>0$ with gap at least $u/2$ on the support of $w_R$. Hence dropping $\mathcal A^c$ is legitimate only inside this positive restricted integral. The unrestricted deletion would be invalid in the presence of negative histories; the submitted checker explicitly tests this failure mode.

### 6. Transfer from $N$ to $n=8\lceil N/8\rceil$

The signed surface estimate and the spin comparison give $O(N^{-1})$ errors in log densities at the same $(\beta,u)$. The free-grid estimate gives the same order; the cells adjacent to zero cost $O(N^{-4}(1+\log N))$ because of temporal antiperiodicity. Since $n-N<8$ and $N$ grows exponentially in $\beta$ under the compact $\beta/\log N$ hypothesis,

$$
N^{-1}=o(s).
$$

The mass-trace center $a(\beta,u)$ is independent of $N$, so the $2ua/\beta$ term is unchanged on both sides. The centered lower bound therefore transfers without changing the leading center.

## Derivation gaps and repair queue

These are not contradictions; they are the exact local steps that remain imported or compressed.

| gap id | type | location | claim | missing step | minimal repair | severity |
|---|---|---|---|---|---|---|
| G1 | G-NORM | §1, after “orientation” | $\operatorname{Re}D_W(+u)\ge u$ fixes the oriented Pfaffian sign | The charge-skew reality and the large-positive-mass Pfaffian sign are asserted in one sentence | Display $\operatorname{Re}D_W(+u)=u1+\frac12\sum(1-T_\mu)(1-T_\mu)^*$ and cite the oriented large-mass continuation | P1 |
| G2 | G-THM | §2, seam sentence | the thermal singular-count event extends to all sixteen seams | The finite-rank interlacing step is not written with the changed-row rank and multiplicity | State the rank bound for each seam and add it to the dyadic count before the $N^3\log\beta$ estimate | P1 |
| G3 | G-NORM | §1–2, definition of $F_m^\eta$ | $\frac14\operatorname{Tr}\log(A^2+t^2)$ matches one skew-pair product | The factor $1/4$, complex-slot multiplicity, and floor product are imported from the mass-trace convention | Write the skew-pair normal form and the equality at a gapped field; then apply $\log(1+x)\le x$ | P1 |
| G4 | G-THM | §4, final period transfer | the free density changes by $O(N^{-1})$ uniformly near zero momentum | The grid cell estimate is cited but not expanded | State the temporal lower momentum, the $C/|p|$ gradient bound, and the $O(N^{-4}(1+\log N))$ cell contribution | P2 |
| G5 | G-SCOPE | final paragraph | no absolute-to-signed ratio or odd physical signal follows | A reader could otherwise overread (1) as a nonvanishing result | Keep the explicit qualification already present in the manuscript | P2 |

## Submitted checker replay

```sh
git show 51bb728a7ab6223411ea4acb9fc8b366ed772037:n1/research/november_majorana_transfer_20261201/check_wilson_centered_pressure_dec15.py | python3 -I -B -
```

```text
{'oriented': 1029, 'pair square': 1029, 'reverse without floor': 312, 'regularization ratio': 312, 'seam floor rank': 4116, 'seam trace rank': 4116, 'positive probability': 162, 'integrated comparison fixture': 162, 'restricted lower': 162, 'exception retained': 162, 'pure change': 972, 'Cauchy exceptional': 972, 'exact cancellation': 972, 'positive normalized bound': 972, 'unrestricted deletion fails': 54, 'height': 79, 'support': 79, 'inverse square': 79, 'rare cost': 79, 'dyadic sum': 79, 'dyadic bottom': 79, 'common density': 1728, 'surface transfer': 1728}
19434 exact checks passed
```

## Independent exact diagnostic

```python
from fractions import Fraction as Q
from itertools import product
from math import prod

checks = 0
def ok(value):
    global checks
    assert value
    checks += 1

for vals in product((Q(-3,5), Q(-1,7), Q(0), Q(2,9), Q(5,4)), repeat=3):
    for t in (Q(1,32), Q(1,8), Q(1,2)):
        floor = prod(max(t, abs(x)) for x in vals)
        regular = prod(x*x+t*t for x in vals)
        ok(abs(prod(vals)) <= floor)
        ok(floor*floor <= regular)
        for d in (Q(-7,3), Q(0), t, Q(11,5)):
            changed = vals[:2] + (d,)
            floor2 = prod(max(t, abs(x)) for x in changed)
            regular2 = prod(x*x+t*t for x in changed)
            ok(Q(1,100000) <= floor2/floor <= Q(100000))
            ok(Q(1,100000) <= regular2/regular <= Q(100000))

for f_minus, f_plus, a, u, m in product(
        (Q(-9,7), Q(5,11)), (Q(2,3), Q(-4,5)),
        (Q(-3,2), Q(7,4)), (Q(1,9), Q(2,7)), (Q(-1), Q(1))):
    center = (u-m)*a
    for eps, delta in product((Q(-2,9), Q(0), Q(1,13)), repeat=2):
        log_ratio = -(f_minus-f_plus+center+eps) \
                    + (f_minus-f_plus+center+delta)
        ok(log_ratio == delta-eps)
        for p in range(7):
            anchor = Q(5,3)
            numerator = Q(7,5)
            denominator = Q(11,6)
            left = (anchor/denominator)**p * (numerator/anchor)**p
            ok(left == (numerator/denominator)**p)

for positive, negative, retained in [
        (Q(3,2), Q(-1,4), Q(5,7)),
        (Q(9,5), Q(-2,3), Q(4,9)),
        (Q(7,6), Q(-1,9), Q(8,11))]:
    weights = (Q(2,5), Q(1,3), Q(4,15))
    retained_mass = weights[0]*retained + weights[1]*positive
    full_mass = retained_mass + weights[2]*negative
    ok(retained_mass > 0)
    ok(full_mass < retained_mass)
    ok(full_mass >= retained_mass + weights[2]*negative)

print(f"independent exact diagnostic: {checks} checks passed")
```

```text
independent exact diagnostic: 6063 checks passed
```

## Final file verification

The review file was checked for one shell fence, two text fences, one Python fence, no control bytes, one terminal newline, and the final signature below.

Signed by OpenAI Codex GPT-6 /root/scope, under Li Botao.
