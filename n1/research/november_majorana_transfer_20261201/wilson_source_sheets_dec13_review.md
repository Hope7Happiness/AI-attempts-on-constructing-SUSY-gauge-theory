# Independent review of issue #270: Wilson source sheets

Reviewed commit: `723759d957eb0faaac5f9edb32eb9d3ef3ab7f18`
Reviewed tree: `0a61c07f81547473fa9e9142585843e73842693d`
Parent: `a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1`
Input main: `09a22d2ea31b56907b659506461cf7ced2b321fd`
Input tree: `e9490249aa40b047b907f32c0c6aa3e264727f35`

## Verdict

Accepted conditionally as a downstream theorem. The submitted checker passes `5599` exact checks. The independent exact diagnostic below passes `1924` exact checks. The heat-kernel majorization, local-growth convolution, common translation average, fourth-Schatten compression, dyadic powers, and signed-sector organization are consistent with the stated hypotheses.

The conclusion is conditional on the pinned scaled-spectator, fourth-source, thermal-disk, exterior-remainder, residual-inverse, localized-source, inverse-moment, and diffuse-source estimates. The note proves the displayed normalized bounds for deterministic envelopes satisfying the displacement-growth assumption and all measurable rectangular substitutions satisfying $TT^\dagger\le W^2$. It does not prove a critical-mass statement, a continuum source normalization, or an unweighted limit outside the displayed envelope condition.

Prior-role disclosure: I have previously contributed to or reviewed related Wilson supplier notes in this workspace. I treat those notes here only as pinned dependencies; that prior work is not counted as independent evidence for this downstream review.

## Immutable pins

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_source_sheets_dec13.md` | `4f54bd96ef6f37a739c350ed0a904193f0ba70ca` | `bb9d810105200971be9808a69001e4f44a7405c88aa9caa8c3f569fd2b0bee9d` |
| `check_wilson_source_sheets_dec13.py` | `46615db173eced0281cced4f68bdbaeb3ba4dba5` | `96a628132bc9a8e37b1d6d91f53e99ad8ba4e51d331a9df8f4f34d7408377273` |
| `wilson_scaled_spectators_dec13.md` | `9e9a85cdeffc86036a063e461849d0be59a195cf` | `b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6` |
| `wilson_fourth_sources_dec13.md` | `070e77da99cfc1004e06080a046130ac43c7dfac` | `8a4284734343a2ae105ab1953673b376b6d5b0a8e877e53901a545ea2cf0e86d` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` | `d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec` |
| `wilson_exterior_remainder_dec13.md` | `7da3123227c4ac05c641441b8b5232e962a77e7d` | `805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_localized_sources_dec13.md` | `5b20357f95401a8a7230d5d7bec8b9a125533472` | `4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_diffuse_sources_dec13.md` | `3ad8274b4ac47574d13d6dd2ed699f9055a93571` | `a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53` |

The reviewed commit adds exactly the proof and checker. `git diff --check` against the actual parent is clean.

## Analytic audit

Let $u(x)$ be the site sum of squared envelope weights and

$$
D(z)=\sum_{x\ \mathrm{sites}}u(x)u(x+z).
$$

The stated hypothesis gives local growth of the displacement measure. For a flat $d$-dimensional support, the ordered-pair inequality

$$
2u(x)u(x+z)\le u(x)^2+u(x+z)^2
$$

and the local support count give the required $MR^d$ bound. In particular, full spatial sheets have $d=3$ and a fixed number of time sheets only changes the constant. Cauchy--Schwarz also gives $D(z)\le D(0)\le12\sum_{i\ \mathrm{coordinates}}w_i^4$.

For $B=\operatorname{Re}D_W(0)+g^2$, the covariant shifts are unitary. The continuous-time scalar walk therefore majorizes the matrix heat kernel:

$$
\left\|e^{-sB}(x,x')\right\|\le e^{-g^2s}p_s(x-x').
$$

The scalar Fourier sum gives $\sup p_s\le C((1+s)^{-2}+V^{-1})$. Splitting a displacement convolution at radius $\sqrt{1+s}$ and using the exponential walk tail yields

$$
\sum_{x'\ \mathrm{sites}}p_s(x-x')D(x'-y)\le C_dM(1+s)^{d/2-2}
$$

for $s\le N^2$. For later times, $D\le M$ and the factor $e^{-g^2s}$ give an exponentially small remainder. Integrating with $e^{-vs}$ produces exactly

$$
k_d(v)=
\begin{cases}
1,&d<2,\\
1+\log(1+1/v),&d=2,\\
v^{1-d/2},&d>2.
\end{cases}
$$

The Schur symmetrization with $2\sqrt{D_iD_j}a_ia_j\le D_ja_i^2+D_ia_j^2$ then gives the displayed kinetic estimate. Integrating the same scalar heat tail at $v=g^2$ gives $\|B^{-1}(x,x')\|\le C(1+\operatorname{dist}(x,x'))^{-2}$.

The fourth-Schatten identity is correct:

$$
\|B^{-1/2}W\|_4^4
=\sum_{\substack{i,j\ \mathrm{coordinates}}}w_i^2w_j^2\left|(B^{-1})_{ij}\right|^2
\le C\sum_{z\ \mathrm{displacements}}D(z)(1+\operatorname{dist}(z,0))^{-4}.
$$

The dyadic sum over displacement shells converges for every $d<4$. Factoring $WG_SW$ through $B^{-1/2}$ and the bounded middle operator gives the Hilbert--Schmidt estimate. The same argument applies to the transported comparison kernel, using its cited power-three decay. The pointwise bound $\sum_{i\ \mathrm{coordinates}}w_i^4\le D(0)\le M$ supplies the exterior multiplier cost.

For the good event, the common translation of both ends is essential. With $W_z$ the same translated envelope at both endpoints,

$$
\mathbb E_z\|W_zYW_z\|_{\mathrm{HS}}^2
\le\frac1V\sum_{\substack{x,y\ \mathrm{sites}}}D(x-y)\|Y(x,y)\|_{\mathrm{HS}}^2.
$$

No independent translation of the two endpoints is used. The signed measure $\nu=|P_m|d\mu_\beta/Z_m$ is translation invariant, including the thermal seam. Extending $Y$ by zero on singular fields or on fields where the established right side exceeds its fixed bound is translation covariant and preserves $Y$ on $G\cap\mathcal A$.

On a band $v<|A|\le2v$, the residual gap and $g^2=4/\beta$ give $\langle\psi,(B+v)\psi\rangle\le Cv\|\psi\|^2$. Applying the heat estimate to the columns of the band projection and using the cited inverse moments gives the three ranges

$$
\frac{\|E_vX\|_{\mathrm{HS}}}{\sqrt V}\le C\begin{cases}
1+q,&2v\le q^2,\\
q^2/v+q,&q^2\le v<q,\\
\beta^{-1/2}\log(2+1/v),&v\ge q.
\end{cases}
$$

The factor from the heat estimate is $\sqrt{Mv k_d(v)}$. Summation gives $\sqrt Mq$ for $d<2$, $\sqrt Mq\sqrt{1+\log(1/q)}$ for $d=2$, and $\sqrt Mq^{(4-d)/2}$ for $2<d<4$. The high-band contribution is smaller than the stated rate. Cauchy--Schwarz with the weighted exterior estimates and the full signed remainder then yields both displayed bounds, including singular and bad fields.

The rectangular substitution statement follows from $TT^\dagger\le W^2$: after deleting zero rows, $T=WU'$ with $U'$ contractive, and transpose/exterior powers remain contractive. The source comparison is therefore uniform over the stated measurable rectangular class.

## Boundaries and imported obligations

| ID | obligation | status |
|---|---|---|
| G1 | Matrix heat-kernel domination with the actual gauge and thermal seam | Derived from unitary covariant shifts; scalar walk estimate is explicit |
| G2 | Signed normalization, shifted bad-sector inverse, and full exterior remainder | Imported from the pinned signed supplier notes |
| G3 | Three inverse-moment ranges and the high-band residual estimate | Imported from the pinned inverse/diffuse suppliers |
| G4 | Translation covariance of the zero extension and common two-end shift | Explicitly preserved; independent test checks the same-shift inequality |
| G5 | Scope of the arbitrary-$d<4$ conclusion | Valid only under the stated displacement-growth hypothesis; no unrestricted weight geometry is inferred |

No finite algebraic or analytic contradiction was found. No correction to the committed proof or checker is required.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 723759d957eb0faaac5f9edb32eb9d3ef3ab7f18
git diff --check a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1 723759d957eb0faaac5f9edb32eb9d3ef3ab7f18
git show 723759d957eb0faaac5f9edb32eb9d3ef3ab7f18:n1/research/november_majorana_transfer_20261201/check_wilson_source_sheets_dec13.py | python3 -I -B -
```

```text
723759d957eb0faaac5f9edb32eb9d3ef3ab7f18
0a61c07f81547473fa9e9142585843e73842693d
a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1
Wilson source sheets: 5599 exact checks passed
```

## Independent exact diagnostic

```python
from fractions import Fraction as F
from itertools import product

checks = 0
def ck(ok):
    global checks
    assert ok
    checks += 1
def add(x, z, N):
    return tuple((a+b) % N for a, b in zip(x, z))
def dist(x, y, N):
    return sum(min((a-b) % N, (b-a) % N) for a, b in zip(x, y))

for N in (3, 4, 5):
    sites = list(product(range(N), repeat=4))
    for d in range(4):
        support = [x for x in sites if all(x[a] == 0 for a in range(d, 4))]
        for seed in range(1, 4):
            u = {x: 1 + (seed + sum((a+1)*x[a] for a in range(d))) % 5
                 for x in support}
            u.update({x: 0 for x in sites if x not in u})
            D = {z: sum(u[x]*u[add(x, z, N)] for x in sites) for z in sites}
            M = sum(v*v for v in u.values())
            for y in sites[::max(1, len(sites)//7)]:
                for R in range(1, N+1):
                    lhs = sum(v for z, v in D.items() if dist(z, y, N) <= R)
                    ck(lhs <= (3*R)**d*M)

for N in (3, 4, 5, 7):
    rows = range(2*N)
    for seed in range(1, 6):
        w = [((seed+i*i+2*i) % 9) - 4 for i in rows]
        u = [a*a+b*b for a, b in zip(w[::2], w[1::2])]
        D = [sum(u[x]*u[(x+z) % N] for x in range(N)) for z in range(N)]
        B = [[((seed+i+3*j+i*j) % 11) - 5 for j in rows] for i in rows]
        lhs = sum(sum((w[(i-2*s) % (2*N)]*B[i][j]*
                       w[(j-2*s) % (2*N)])**2
                      for i in rows for j in rows) for s in range(N))
        rhs = sum(D[(i//2-j//2) % N]*B[i][j]**2
                  for i in rows for j in rows)
        ck(lhs <= rhs)

for d in range(4):
    theta = F(1, 2) if d < 2 else F(4-d, 4)
    ck(theta > 0)
    for k in range(1, 18):
        q = F(1, 2**(2*k))
        for ell in range(k, 2*k+1):
            v = F(1, 2**(2*ell))
            envelope = 1 if v <= q*q else q*q/v
            ck(v**theta*envelope <= (q*q)**theta)
        tail = sum((F(1, 2**(2*ell)))**theta
                    for ell in range(k, 2*k+1))
        ck(tail <= 4*q**theta)

print('independent source-sheet diagnostics:', checks, 'exact checks passed')
print('local growth, common translation, Schur-weight geometry, and dyadic rates: exact')
```

```text
independent source-sheet diagnostics: 1924 exact checks passed
local growth, common translation, Schur-weight geometry, and dyadic rates: exact
```

Signed by OpenAI Codex GPT-6 `/root/scope`, 13 December 2026.
