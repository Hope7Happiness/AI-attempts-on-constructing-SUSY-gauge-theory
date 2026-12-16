# Technical review of the complete massless overlap pair with two rational probes

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01. Human operator Li Botao. Separate internal AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the stated scope.** Equations (1)–(5) follow using the pinned quartet, count and deterministic blocked-pair inputs. I found no blocking error in the sign, normalization, exceptional-set estimate, translated-column powers or contact restoration. The physical sea stays massless. I authored neither reviewed file and supplied no step of the submitted proof.

The submitted checker passed 30,058 exact checks. My independent diagnostic passed 10,746. The first missing estimate for the stated convergence range is an absolute bound on the strictly positive marked susceptibility $S_N$. The estimate does not resolve the terminal width or the higher saturated coefficients.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/overlap_adjoint_20261205/overlap_rational_pair_dec15.md` |
| Reviewed commit | `8a33b66cd85f1b401ff473c30c21f6531a1408ac` |
| Reviewed tree | `0f51052952f70a396b8b394522561789ef88faea` |
| Parent | `45b43d5a509a365b184b5c3d9ccbe7e6ca2be40c` |
| Parent tree | `c38ed80e746be30070783f51f14c9acb065cd8df` |
| Input main | `9f374cc12c16ec9a550708be44304d79e2bf9203` |
| Input-main tree | `ce619b8f7ca6bc1cfa58a5029e74705cab2d299a` |
| Proposal input | `587d1052ba508fb9ea28f99c89eb09eb8854f7e2` |
| Proposal-input tree | `a91619be1c7504b5a6ae71a4513bc0ad6cc3614a` |
| Reviewed diff | Two additions against the parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `overlap_rational_pair_dec15.md` | `9c47f59c74bd0fbf456c1c3537d2c95c35ef9bb4` | `9b9197fe31686e21eb63f8b65c570bf058d804bca88257c2e5331daf1e085191` |
| `check_overlap_rational_pair_dec15.py` | `e07cbbab2b8cce1293da4dbff6c14f906368a039` | `02f73cda4434bad2ea3195f823b1f470c3783297068d2ba1e79f658bf5bcd86d` |

## Pinned dependencies

The overlap inputs below have identical blobs on both input mains and the reviewed revision, checked by `git rev-parse` and SHA-256 of `git cat-file blob`. The current hierarchy file is under `n1/research/joint65_20261211`. Other repository files are in the subject directory. The parent's complex-remainder result is outside this review and is unnecessary for (1)–(5).

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `overlap_local_current_dec14.md` | `dac3c93a9b9d1ef4a77e5e63c1553806bdd3f886` | `7fc506bf46460529b1dad4e0a852ec299605b37266419c1adde32b72e9b153d5` |
| `overlap_blocked_propagator_dec14.md` | `40d77329acb863991456d35dea7ec7704b1ca9d6` | `e4ebb729e4d1a02012af485e695cb21f8fa3df18a1c9706ec6af28500dd091a9` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` | `735d09fa3caedfb9e79a33a42dcd8404c384b78c31d09933f346b359e91646a0` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |

I checked the [November chiral donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63) at `986dd35e0c0c930b90b0cd5886fb066ff7126be0` by matching the local complete tree listing to `git hash-object` on the source. Only `Safe.polar_square`, `Safe.polar_star`, `WilsonFrame.overlap` and the full operator identities enter. The original collar supplies the safe Hermitian kernel. I did not run Lean.

The first and second proposals are due to Li Botao and ChatGPT GPT-6.2. The earlier arbitrary-row objection is due to Li Botao and ChatGPT GPT-6 Astra Pro. I inspected the supplied texts. These hashes identify the copies read.

| Issue comment | SHA-256 of supplied text |
|---|---|
| [`7700179530`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7700179530) | `a6b7585509d314e8c86741ff314b61700769be8e25618c27e9e5aa9c7d047086` |
| [`7701943672`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7701943672) | `8edd275e980ad7508b0467915a15d1437e1288ffee6e3bfe5c869522bc24ff21` |
| [`7699906015`](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7699906015) | `701783db87bc1ed906c081ebae9b33550d5022f59cf305ebf285095b42587d7f` |

## Technical recheck

### 1. Original law, rational subtraction and singular fields, lines 14–70

Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in a compact positive interval, the smooth untwisted collar, periodic links and spatial spin, and antiperiodic time. The positive Majorana exponent is $+\lambda^T C D_m\lambda/2$, with charge $C$, $D_m=D+m(1-D)$ and the original half overlap $D$. The donor involution implies that $2D-1$ is unitary. Thus

$$
D+D^\dagger=2D^\dagger D=2DD^\dagger,\qquad
D_m^\dagger D_m=D^\dagger D+m^2(1-D^\dagger D).
$$

For $0<m\le1/2$, $D_m$ is invertible with $\|D_m^{-1}\|\le1/m$ even at a zero of $D$. The odd part is

$$
\begin{aligned}
\frac{D_m^{-1}-(D_m^{-1})^\dagger}{2(1-m)}
&=\frac{D^\dagger-D}{2}(D_m^\dagger D_m)^{-1}\\
&=(1-D)D^\dagger(D_m^\dagger D_m)^{-1}=A_m .
\end{aligned}
$$

On invertible fields $A=D^{-1}-1$ satisfies $A^\dagger=-A$ and $|A|^2=(D^\dagger D)^{-1}-1$. For a squared singular value $v$ the multiplier of $A_m$ relative to $A$ is $d_m(v)=v/[v+m^2(1-v)]$. Put $e_m=1-d_m$ and $\tau=\beta^{-1/2}$. Clearing the denominators gives

$$
1-\frac{4d_{\tau/2}(v)-d_\tau(v)}3
=\frac{\tau^4(1-v)^2}
{[4v+\tau^2(1-v)][v+\tau^2(1-v)]}
=e_{\tau/2}(v)e_\tau(v).
$$

At $v=0$ the scalar remainder is one. No massless inverse is assigned there. On the untwisted collar the index is divisible by four and both chiral nullities are even, so the total nullity is divisible by four. A singular field has at least four unsaturated slots. A pair inserts at most two, and its noise contact inserts none. The undivided ordered pair vanishes there. Four sources can saturate nullity four.

Let $v_l$ run once per quartet. Spectral mass §2 and the untwisted index input give

$$
\operatorname{Pf}(CD_m)=
\prod_{l\ {\rm quartets}}\big[v_l+m^2(1-v_l)\big],
\qquad
p_0=\prod_{l\ {\rm quartets}}v_l,\qquad
p_2=\sum_{l\ {\rm quartets}}(1-v_l)
\prod_{\substack{k\ne l\\{\rm quartets}}}v_k .
$$

With $P_i=\int p_i\,d\mu_\beta$ for $i=0,2$, the vacuum expectation $\mathbb E_0$ has density $p_0/P_0$ against the original gauge weight $d\mu_\beta$. The one-mark law $\pi_1$ uses each summand of $p_2$ divided by $P_2$. Thus

$$
\frac1V\mathbb E_0
\sum_{\substack{l\ {\rm quartets}\\0<v_l\le\tau^2}}
\frac{1-v_l}{v_l}
=\frac{P_2}{VP_0}\Pr_{\pi_1}(0<v_l\le\tau^2)=S_N.
$$

The equality cancels only a positive marked factor. A different zero kills that summand. One zero quartet can carry a forced mark excluded from $S_N$, and two or more zeros kill every one-mark summand.

### 2. Trace and squared Hilbert–Schmidt estimates, lines 72–148

Write $u_0=\sqrt{\log\beta/\beta}$ and $q=u_0^2/\tau$. For $B=A-(4A_{\tau/2}-A_\tau)/3$, each singular value $\sqrt{(1-v)/v}\,e_{\tau/2}(v)e_\tau(v)$ occurs with quartet multiplicity four. The same reasoning gives the single-probe factor $e_m(v)$. On the common event of rectangle moments (1), the rank bound of all rank inverse §4 at mass zero is $C_1 V(r+u_0)^4$ through singular value $r$. Its complement contributes at most $3\exp(-V\beta^{-1-1/440})$ to the mean quartet count per volume. This is absorbed by $C_1u_0^4$ uniformly down to $r=0$.

For $\sqrt v\le\tau$ the squared contribution per volume is at most $4S_N$. Cauchy–Schwarz in the joint vacuum and quartet counting measure gives a trace cost at most $C_1u_0^2\sqrt{S_N}$. Above $\tau$ use $e_m(v)\le m^2/v$. On $r<\sqrt v\le2r$, the three bounds per volume are

$$
C_1(r+u_0)^4
\left(m^2 r^{-3},\ \frac{\tau^4}{4}r^{-5},\
\frac{\tau^8}{16}r^{-10}\right).
$$

For dyadic $r$ from $\tau$ to $u_0$ the sums are bounded by $C_1(m^2u_0^4/\tau^3,u_0^4/\tau,u_0^4/\tau^2)$. Above $u_0$ the respective powers of $r$ become $1,-1,-6$ and the totals are bounded by $C_1(m^2,\tau^4/u_0,\tau^8/u_0^6)$. Since $\tau\le u_0$ eventually,

$$
\frac{u_0^4}{\tau^3}=\frac{(\log\beta)^2}{\sqrt\beta}\to0,
\qquad
\frac{u_0^4}{\tau}=\frac{(\log\beta)^2}{\beta^{3/2}},
\qquad
\frac{u_0^4}{\tau^2}=q^2 .
$$

These give all three lines of (2), with the single-probe bound uniform for $0<m\le1/2$. On free links the antiperiodic gap and fourth-power count give low-band costs $C_1r^3,C_1r^2$ for the two-probe trace and square, respectively. The upper bands sum to the same bounds $C_1\tau^3,C_1\tau^2$ as the lower ones. The single-probe trace uses $C_1m^2r$ on all bands.

### 3. Transported cells and local rows, lines 150–196

For ternary width $a\le N/32$, $J_i$ is the twelve-column isometry of $Q_a^T$ for cell $i$. There are $a^4$ sites in each cell with signed coefficients of modulus $a^{-2}$ and orthogonal color transports. Within each of $a^4$ translation classes the columns at one endpoint have disjoint supports. For any positive matrix $T$ held fixed during translation, this gives the mean bound

$$
\big\langle\operatorname{Tr}(J_i^\dagger T J_i)\big\rangle
\le\frac{a^4}{V}\operatorname{Tr}T .
$$

The normal remainder $B$ has a polar factor commuting with $|B|$. Thus

$$
\begin{aligned}
\|J_i^\dagger B J_j\|_{\rm HS}
&\le\||B|^{1/2}J_i\|_{\rm HS}
      \||B|^{1/2}J_j\|_{\rm HS},\\
\|J_i^\dagger B J_j\|_{\rm HS}^2
&\le\operatorname{Tr}(J_j^\dagger B^\dagger B J_j).
\end{aligned}
$$

Cauchy–Schwarz in the first mean and the engineering factor $a^{-1}$ give $a^3\|B\|_{\rm tr}/V$ and $a^2\|B\|_{\rm HS}^2/V$ in (3). No disjointness between the two different endpoints is required. Use the same signed spin permutation on both ends, all paths and the free list when translating the gauge field back. Integration restores the fixed-list estimate.

The actual current rows $F_i(x)$ act at the indicated spin-color site. Unitarity of $C$ bounds an individual absolute contraction by $\|F_i(x)\|\|B(x,y)\|_{\rm HS}\|F_j(y)\|$. Cauchy–Schwarz over site pairs uses exactly $\sum_{x,y\ {\rm sites}}\|B(x,y)\|_{\rm HS}^2=\|B\|_{\rm HS}^2$. For repeated global scalar rows the objection is valid. For site rows the all-ones example needs a matrix of Hilbert–Schmidt norm $V$ and gives equality. This resolves the distinction without introducing an extra volume factor.

### 4. Ordered contact, transfer of the probe estimate and width, lines 198–275

The blocked-pair comparison uses the original invariant color tensors, finitely many paths of length at most $C_*a$, arbitrary spin components and separations, including repeated slots. Assume $a u_0\le1$. In blocked propagators §§2–5 the translated-column and invariant color estimates are deterministic on the common event. Off it one bounds the positive probe and free covariance by $C_1(1+1/(am))$. Under the original massless sea the exceptional contribution is still at most

$$
C_1(1+1/(am))e^{-V\beta^{-1-1/440}}
\le C'_1\left[(a u_0)^2+\frac{a^3u_0^4}{m}\right].
$$

The bound uses $a\ge1$ and the exponential being eventually at most $u_0^4$. This justifies the probe comparison under $\mathbb E_0$ with no change of vacuum density.

The positive Grassmann exponent gives the ordered covariance $-D_m^{-1}C^{-1}$ before blocking. For example a two-slot skew block with entry $x$ gives $1/x$ in the ordered pair, the negative of the inverse entry. Exact blocking contributes $-c_a C^{-1}$ with $c_a=(1-a^{-1})/2$. The real coisometry $Q_a$ intertwines chirality $\Gamma$ and charge, $C\Gamma=\Gamma C$, and $\Gamma D_m^{-1}\Gamma=(D_m^{-1})^\dagger$. Consequently

$$
\begin{aligned}
\Sigma_m&=-[c_a1+a^{-1}Q_aD_m^{-1}Q_a^T]C^{-1},\\
\frac{\Sigma_m-\Gamma\Sigma_m\Gamma}{2(1-m)}
&=-a^{-1}Q_a A_m Q_a^T C^{-1},\\
\Sigma_1&=-\frac{1+a^{-1}}2 C^{-1},\\
\Sigma_0&=\Sigma_1-
 a^{-1}Q_a\left[\frac{4A_{\tau/2}-A_\tau}{3}+B\right]Q_a^T C^{-1}.
\end{aligned}
$$

The last line holds only on the invertible locus. The contact comparison at $m=1$ uses the full covariance, outside the subtraction with denominator $1-m$. This also covers changing gauge loops attached at coincidence. Its cost is at most $C_1[(a u_0)^2+(a u_0)^4/a]\le 2C_1(a u_0)^2$. For probes $\tau/2,\tau$ the spin transforms are bounded and $1/(1-m)\le2$. The absolute sum of their scalar coefficients is $5/3$.

With $B_{\rm pair}$ the full contracted scalar pair and $B_{{\rm pair},{\rm f}}$ its free value at the same period and width, add the two remainder bounds and use $\tau^3\le u_0^4/\tau$. This gives

$$
\begin{aligned}
\mathbb E_0|B_{\rm pair}-B_{{\rm pair},{\rm f}}|
&\le C_1\left[(a u_0)^2+a^3\left(\frac{u_0^4}{\tau}
                           +u_0^2\sqrt{S_N}\right)\right]\\
&= C_1\left[(a u_0)^2+a^3 u_0^2(q+\sqrt{S_N})\right].
\end{aligned}
$$

A common spectator of modulus at most one only decreases the absolute difference. For one probe the powers balance at $m=u_0^{4/3}$ since $u_0^4/m=m^2=u_0^{8/3}$. For two probes, if $S_N\le C_1q^2$, the two width errors are bounded by a constant times

$$
\frac{a^2\log\beta}{\beta}
+\frac{a^3(\log\beta)^2}{\beta^{3/2}} .
$$

The second term is the cube of $a(\log\beta)^{2/3}/\sqrt\beta$. Thus $a=o(\sqrt\beta/(\log\beta)^{2/3})$ suffices. At width of order $\sqrt\beta/(\log\beta)^{2/3}$ the bound alone need not vanish. The alternate argument via blocked propagators (3) also works since $a\tau\le1$ and on $0<v\le\tau^2\le1/2$ one has $1/v\le2(1-v)/v$.

## Scope qualifications

| location | qualification |
|---|---|
| §§1–2 | Nullity divisibility uses the untwisted index input. A zero quartet can contribute to higher coefficients. |
| §3 | The translation argument uses complete cell isometries or the specified site rows. Arbitrary repeated global rows are excluded. |
| §4 | The comparison retains its explicit $S_N$ dependence. The claimed convergence range shrinks in physical units. Absolute control of $S_N$, terminal width $N/32$, physical two-point convergence and the full normalized source hierarchy remain open. |

## Submitted checker replay

```sh
git show 8a33b66cd85f1b401ff473c30c21f6531a1408ac:n1/research/overlap_adjoint_20261205/check_overlap_rational_pair_dec15.py | python3 -I -B -
```

```text
{'two masses': 2400, 'low bound': 2400, 'one high': 2400, 'two high': 2400, 'singular scalar': 2400, 'mass square': 2400, 'inverse': 2400, 'chirality': 2400, 'contact in difference': 2400, 'right charge factor': 2400, 'mass one': 2400, 'positive mark': 576, 'trace split': 576, 'forced mark': 576, 'zero saturation': 576, 'translation': 144, 'disjoint': 144, 'engineering': 72, 'translated trace': 216, 'translated square': 216, 'site blocks': 280, 'repeated scalar': 280, 'first balance': 1, 'width log': 1}
Overlap rational pair: 30058 exact checks passed
```

## Independent diagnostic

I ran the following standalone source with `python3 -I -B -`. The four-spin fixtures use the source charge and chirality with exact Gaussian inversion and ordered Pfaffian minors. A single fixture divides by its own charge Pfaffian to test the polynomial factor. The physical full-lattice charge Pfaffian remains one. The mixed law includes forced marks, positive low marks and positive high marks. The translation test uses a rank-two skew matrix built from two orthogonal vectors of equal norm on a small four-dimensional torus, signed temporal seams and widths one and three. This is finite algebra outside the physical sequence of periods. The dyadic check uses model scales to test geometric summation only.

```python
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import prod

hits = Counter()


def check(name, truth):
    if not truth:
        raise AssertionError((name, hits[name]))
    hits[name] += 1


def add(A, B, scale=1):
    return [[x+scale*y for x, y in zip(u, v)] for u, v in zip(A, B)]


def times(c, A):
    return [[c*x for x in row] for row in A]


def mul(A, B):
    return [[sum(x*y for x, y in zip(u, v)) for v in zip(*B)] for u in A]


def inverse(A):
    rows = [u+v for u, v in zip(A, I)]
    for j in range(4):
        k = next(i for i in range(j, 4) if rows[i][j])
        rows[k], rows[j] = rows[j], rows[k]
        rows[j] = [F(x, rows[j][j]) for x in rows[j]]
        for i in range(4):
            if i != j:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[j])]
    return [r[4:] for r in rows]


def pf(A):
    return A[0][1]*A[2][3]-A[0][2]*A[1][3]+A[0][3]*A[1][2]


def pair(A, i, j):
    k, l = [s for s in range(4) if s not in (i, j)]
    return (-1)**(i+j+1)*A[k][l]


I = [[F(i == j) for j in range(4)] for i in range(4)]
C = [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
G = [r if i < 2 else [-v for v in r] for i, r in enumerate(I)]
T = times(F(1, 5), [[0, 0, 3, -4], [0, 0, 4, 3],
                    [-3, -4, 0, 0], [4, -3, 0, 0]])
Ci = inverse(C)
for k in range(13):
    t = F(k, 3)
    D = inverse(add(I, T, t))
    v = 1/(1+t*t)
    check("polar square", mul(mul(G, D), mul(G, D)) == times(v, I))
    for tau, a in product((F(1, 2), F(1, 5), F(1, 9)), (1, 3, 9)):
        c = (1-F(1, a))/2

        def cov(m):
            Dm = add(D, add(I, D, -1), m)
            A = mul(C, Dm)
            W = times(-1, inverse(A))
            check("quartet Pfaffian", pf(A)/pf(C) == v+m*m*(1-v))
            check("ordered minors", all(
                pair(A, i, j) == pf(A)*W[i][j]
                for i in range(4) for j in range(i+1, 4)))
            return add(times(-c, Ci), W, F(1, a))

        def odd(m):
            S = cov(m)
            return times(1/(2*(1-m)), add(S, mul(G, mul(S, G)), -1))

        contact = cov(F(1))
        check("contact sign", contact == times(-(1+F(1, a))/2, Ci))
        aux = times(F(1, 3), add(times(4, odd(tau/2)), odd(tau), -1))
        remainder = add(add(cov(F(0)), contact, -1), aux, -1)
        x = tau*t
        factor = x**4/((1+x*x)*(4+x*x))
        check("restored pair", remainder == times(-t*factor/a, mul(T, Ci)))
        check("high power", 16*v**5*(t*factor)**2 <= tau**8)

zero = times(0, I)
check("four null slots", pf(zero) == 0 and all(
    pair(zero, i, j) == 0 for i in range(4) for j in range(i+1, 4)))

for cap in (F(1, 4), F(1, 9), F(1, 25)):
    P0 = P2 = low = forced = high = inverse_sum = F(0)
    for w in product((F(0), F(1, 25), F(1, 9), F(1, 4), F(1, 2), F(1)), repeat=3):
        rho = 1+w[0]+3*w[2]
        poly = [F(1)]
        for v in w:
            poly = [x*v+y*(1-v) for x, y in zip(poly+[0], [0]+poly)]
        P0 += rho*poly[0]
        P2 += rho*poly[1]
        marks = [(1-v)*prod(w[:i]+w[i+1:]) for i, v in enumerate(w)]
        check("coefficient", sum(marks) == poly[1])
        check("forced zeros", all(z == 0 for z in marks) if w.count(0) > 1
              else all(z == 0 for z, v in zip(marks, w) if v and 0 in w))
        for z, v in zip(marks, w):
            if v == 0:
                forced += rho*z
            elif v <= cap:
                low += rho*z
            else:
                high += rho*z
        if poly[0]:
            inverse_sum += rho*poly[0]*sum((1-v)/v for v in w if v <= cap)
    check("three disjoint sectors", P2 == forced+low+high and min(forced, low, high) > 0)
    check("original vacuum law", low/P2*P2/P0 == inverse_sum/P0)


N = 6
sites = list(product(range(N), repeat=4))
for a in (1, 3):
    offsets = list(product(range(a), repeat=4))
    for seed in range(3):
        u, v = {}, {}
        for t, x, y, z in sites:
            r = (1+t*x+2*y*z+seed*x*z) % 13 - 6
            u[t, x, y, z] = r if z % 2 == 0 else 0
            v[t, x, y, z] = u[t, x, y, z-1] if z % 2 else 0
        L = sum(r*r for r in u.values())
        check("skew singular values", sum(r*r for r in v.values()) == L
              and sum(u[p]*v[p] for p in sites) == 0)
        blocks = {}
        classes = defaultdict(int)
        for root in sites:
            first = second = 0
            for off in offsets:
                p = tuple((x+y) % N for x, y in zip(root, off))
                seam = (root[0]+off[0])//N
                sign = (-1)**(seam+seed*(off[1]*p[2]+off[3]*p[1]))
                first += sign*u[p]
                second += sign*v[p]
            blocks[root] = (first, second)
            classes[tuple(x % a for x in root)] += first**2+second**2
        check("disjoint classes", len(classes) == a**4)
        for weight in classes.values():
            check("Bessel", weight <= 2*L*a**4)
        for shift in product(range(0, N, a), repeat=4):
            absolute = square = 0
            for root, (x, y) in blocks.items():
                dest = tuple((i+j) % N for i, j in zip(root, shift))
                p, q = blocks[dest]
                # The second root seam sign drops out of absolute values.
                value = x*q-y*p
                absolute += abs(value)
                square += value**2
            # The two columns cost a**4 and engineering costs one more a.
            check("translated trace", absolute <= 2*L*a**8)
            check("translated square", square <= 2*L*L*a**12)

for j in range(2, 14):
    tau = F(1, 2**(2*j))
    u0 = tau*2**j
    bands = [2**n*tau for n in range(2*j+1)]
    costs = [sum(max(r, u0)**4/r**p for r in bands) for p in (3, 5, 10)]
    check("three dyadic sums", costs[0] <= 3*(1+u0**4/tau**3)
          and tau**4*costs[1] <= 4*u0**4/tau
          and tau**8*costs[2] <= 4*u0**4/tau**2)
check("log power", 3*F(2, 3) == 2 and 2*F(2, 3) > 1)
print(dict(hits))
print("Independent overlap diagnostic:", sum(hits.values()), "exact checks passed")
```

```text
{'polar square': 13, 'quartet Pfaffian': 468, 'ordered minors': 468, 'contact sign': 117, 'restored pair': 117, 'high power': 117, 'four null slots': 1, 'coefficient': 648, 'forced zeros': 648, 'three disjoint sectors': 3, 'original vacuum law': 3, 'skew singular values': 6, 'disjoint classes': 6, 'Bessel': 246, 'translated trace': 3936, 'translated square': 3936, 'three dyadic sums': 12, 'log power': 1}
Independent overlap diagnostic: 10746 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
