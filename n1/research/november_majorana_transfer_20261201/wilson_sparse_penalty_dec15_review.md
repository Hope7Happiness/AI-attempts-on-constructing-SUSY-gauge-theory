# Technical review of the sparse site penalty at inverse square-root mass

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the revised scope.** The original revision `8a02568baf66635b8f0addb2a8cc54b95cc9d81d` fails its quadratic form (2) on the single-link example below. I reported the defect and checked the radius-five correction at `6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc`. I found no remaining blocking defect in (1)–(7) given the logarithmic boxes product inequality under separate review and the pinned Wilson inputs. This proves the stated inverse-step estimate at $K_*/\sqrt\beta\le u=|m|\le1/2592$ for the original signed measure. Restoration of physical observables requires separate identities.

I authored neither reviewed file. I previously reviewed the upstream cell seminorm and the application of the earlier signed mesh in root scale. This is internal AI review without Lean elaboration. The revised checker passed 46,691 exact checks. The independent diagnostic passed 8,098.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_sparse_penalty_dec15.md` |
| Reviewed commit | `6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc` |
| Reviewed tree | `8b1c4cc8b0f204ebaf867b2912997674484ce510` |
| Parent | `8a02568baf66635b8f0addb2a8cc54b95cc9d81d` |
| Parent tree | `c5ae5bdf4f6244f244bd6be3258764cbb0630971` |
| Logarithmic boxes | `c1d373a1a28d515ed7886390b4d0559965aca17f` |
| Logarithmic boxes tree | `6b1416658d75e9312d6ba7fb1a295708d38e47c6` |
| Signed mesh | `dcebacc4c214a4879bdc5a1496d151adf6a9ef52` |
| Signed mesh tree | `61e40ac92d60100816698e970d26bdaa27fd9861` |
| Input main | `e44ad93339fb660ee185daee73dc0e9892415fd5` |
| Input-main tree | `fa27c2c80d49aba14b9c208c439d94dc134ccfa0` |
| Reviewed diff | Two modified files against the sole parent, two additions against logarithmic boxes |

| file | commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `wilson_sparse_penalty_dec15.md` | `6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc` | `eed16f661b8650a2cd661968ba8d7b10f1b909d4` | `c7202c6314a5f55974476f5bdd9cd660a8821b9986d1cefa94938716f7ba7af7` |
| `check_wilson_sparse_penalty_dec15.py` | `6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc` | `a79d9d9c55d7a232ac7bfa031143a01c7a4c2947` | `e252a4ac3afdfebee509c2999cfe2eb92fedcdbf9bfedb6fdd145136b2e1c761` |
| `wilson_sparse_penalty_dec15.md` | `8a02568baf66635b8f0addb2a8cc54b95cc9d81d` | `6e332f32bfa9c9db3109666f85c90790eb665b0b` | `2c54ddd71d478e14a18992052ee7f170459a138dd61a0dce2cdc5821fdd3843d` |
| `check_wilson_sparse_penalty_dec15.py` | `8a02568baf66635b8f0addb2a8cc54b95cc9d81d` | `bc3e08f673e9ac90e4f994b1fc285fc02a34b902` | `6299132af081071860ed8418f439af58092fca7aa17559c41f37a1cb4f3b0ca2` |

## Pinned inputs

Each input was checked at the commit in its row and has the same blob at the reviewed commit. All paths are relative to the subject directory.

| file | commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `wilson_logarithmic_boxes_dec15.md` | `c1d373a1a28d515ed7886390b4d0559965aca17f` | `7da12840a9d2898e0dc158ce63a32a69d49073c3` | `4fdb8abb992dacefa75f9203604b755e0afb2faabeb69cfb15b863306db5edec` |
| `wilson_signed_mesh_dec15.md` | `dcebacc4c214a4879bdc5a1496d151adf6a9ef52` | `c6c5ce14092f01d00033f3553f538102f446d31a` | `af248e90f867b9290a0442de8edef6d17646a6d90a3d416af7fbb5a75f5c21c7` |
| `wilson_energy_boxes_dec15.md` | `5454fbdff21cbc6b674a8e3aa45166a152ece294` | `b1bcef7376f87e88649e32644270481923556a33` | `ba66d52c7f9ac4c406a49c94698acd77ba4099f01bb879afa22f43e8ef2162bc` |
| `wilson_onsite_gap_dec13.md` | `e44ad93339fb660ee185daee73dc0e9892415fd5` | `89c53902ee31f6907ab494645780a8e091989663` | `0d7b967ea4b2038a943eda158413b5214ca4af739a2bd5ff16f61bec3463a4ea` |
| `wilson_local_decay_dec13.md` | `e44ad93339fb660ee185daee73dc0e9892415fd5` | `9503ad0516d3606191ee553e491ab849872e0a47` | `594f890b934404a1ab7578289c2dc23a79cd86e61cba722ff5fa786efaa7df47` |
| `wilson_sparse_steps_dec13.md` | `e44ad93339fb660ee185daee73dc0e9892415fd5` | `8e9b8457282a10ec6795b38ef5b9d98c61f2236e` | `fd754f2244ebb3c1506d8396b5cfbbb70d87f3043197227e0a4ae7367cc2d900` |
| `wilson_full_cells_dec15.md` | `cf48772f298e0c4227896b15fbbacc322b0e086c` | `fb43f6125c0b54d4362ebb291d9676814ad0f26f` | `d3197319ac0c39d1c185df8bd0eeff84e5ca8f92fe6788a2b1a2d043ad389f9d` |
| `wilson_cell_seminorm_dec15.md` | `f15cb09b2735b75c2099e6d97a861464c05dbfcc` | `88274f3741579bf313441e193abba53de222231a` | `cd322d5cbaa6e928e92519b2004266a058636d89ebe54b2e5bcc24d445e9347d` |

I ran the following commands from the repository root to verify the revisions, the exact change and the raw file payloads.

```sh
git log -n 9 --format='%H %T %P %s' 6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc
git diff --name-status 8a02568baf66635b8f0addb2a8cc54b95cc9d81d 6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc
git diff --name-status c1d373a1a28d515ed7886390b4d0559965aca17f 6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc
git diff 8a02568baf66635b8f0addb2a8cc54b95cc9d81d 6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc -- n1/research/november_majorana_transfer_20261201/wilson_sparse_penalty_dec15.md n1/research/november_majorana_transfer_20261201/check_wilson_sparse_penalty_dec15.py
python3 -I -B - <<'PY'
from hashlib import sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
subject = "6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc"
initial = "8a02568baf66635b8f0addb2a8cc54b95cc9d81d"
boxes = "c1d373a1a28d515ed7886390b4d0559965aca17f"
mesh = "dcebacc4c214a4879bdc5a1496d151adf6a9ef52"
energy = "5454fbdff21cbc6b674a8e3aa45166a152ece294"
base = "e44ad93339fb660ee185daee73dc0e9892415fd5"
cells = "cf48772f298e0c4227896b15fbbacc322b0e086c"
seminorm = "f15cb09b2735b75c2099e6d97a861464c05dbfcc"
for name,pin in [
    ("wilson_sparse_penalty_dec15.md",subject),
    ("check_wilson_sparse_penalty_dec15.py",subject),
    ("wilson_sparse_penalty_dec15.md",initial),
    ("check_wilson_sparse_penalty_dec15.py",initial),
    ("wilson_logarithmic_boxes_dec15.md",boxes),
    ("wilson_signed_mesh_dec15.md",mesh),
    ("wilson_energy_boxes_dec15.md",energy),
    ("wilson_onsite_gap_dec13.md",base),
    ("wilson_local_decay_dec13.md",base),
    ("wilson_sparse_steps_dec13.md",base),
    ("wilson_full_cells_dec15.md",cells),
    ("wilson_cell_seminorm_dec15.md",seminorm),
]:
    path = "n1/research/november_majorana_transfer_20261201/"+name
    blob = git("rev-parse",pin+":"+path).decode().strip()
    if pin!=initial:
        assert blob==git("rev-parse",subject+":"+path).decode().strip()
    data = git("cat-file","blob",blob)
    print(name,pin,blob,sha256(data).hexdigest())
PY
```

## Technical recheck

### 1. Failed original example and revised face coverage, lines 63–80 and 130–157

Use the local multiplication $W(x)$ of energy boxes (3), thirty times the largest adjoint chord of a face with some vertex at graph distance at most four from $x$. Let $K=\operatorname{Re}D_W^\eta(0)$, the kinetic form for the Wilson matrix with real spin seams $\eta$. Take a site $x$ other than its box's initial corner and two distinct axis units $e_i,e_j$. Set all links to identity except the positive $j$-link starting at $x+5e_i$, equal to $\operatorname{diag}(\mathrm i,-\mathrm i)$. The face based at $x+4e_i$ in directions $i,j$ has that holonomy up to inversion. Its fundamental deficit $E_f=1-\operatorname{tr}_{\mathbf2}U_f/2$ is one, and conjugation acts by $\operatorname{diag}(-1,-1,1)$ on the Pauli matrices. Hence $W(x)=60$.

All faces **contained** in the radius-four cube at $x$ are flat. In the parent revision the potential $q_x$ is therefore zero. A unit column $z$ supported at $x$ has $\langle z,Kz\rangle=4$, since each nearest-neighbor shift has zero diagonal. Original (2) would imply

$$
60\le\frac{\sigma}{100}(u+4)<\frac1{400},
\qquad 0<\sigma<1/20,
$$

which is false.

In the corrected proof any vertex within graph distance four has maximum coordinate distance at most four. Each coordinate changes by at most one between any two corners of a face. Hence every face entering $W(x)$ lies entirely in the revised radius-five cube, including across periodic seams. In particular the example now has $q_x\ge1/2$ eventually. Counting distinct faces by their least corners gives $6\cdot4(70+2\cdot35+15)=3720$. There are six orientations. For each of the two axes of the face the least absolute coordinate has two choices of base at each distance. Each transverse axis contributes an extra sign at positive distance. Counting four nonnegative distances with total at most four gives $\binom84+2\binom74+\binom64=70+2\cdot35+15$ after expansion of the two sign multiplicities. Radius four misses $8\cdot3\cdot2=48$ of these faces.

The earlier signed mesh lines 259–278 use the direct commutator argument of onsite gap lines 94–140. Its elementary term pairs the input of an identity or one shift with the common input of two oriented orthogonal hops. Every vertex of the commutator face is within maximum distance two of both inputs. Thus both radius-four cubes there contain that face. That estimate does not require all faces entering the larger $W(x)$ of energy boxes.

### 2. Filters, corner and form estimate, lines 61–225

Write $\ell=1+\log\beta$, $s=\lceil\ell^{1/4}\rceil$. The partition boxes $B$ have $\ell\le s^4\le|B|\le16s^4$. Every site is at maximum distance at most $2s-1$ from its initial corner $x(B)$. Since $2s-1+5\le3s$ eventually, its entire radius-five cube lies in the enlarged cube $\widetilde B$ of radius $3s$ about that corner.

For either face list $F$ in (1), the binomial count has success probability $p_F=\sum_{f\in F\ \mathrm{faces}}E_f/(2|F|)$ and $n_0=\lceil\beta|F|\rceil$ trials. For $\beta\ge10$,

$$
\frac{\beta}{2}\sum_{f\in F\ \mathrm{faces}}E_f
\le n_0p_F\le
\frac{11\beta}{20}\sum_{f\in F\ \mathrm{faces}}E_f.
$$

At thresholds $\lambda\ell/\beta$ and $2\lambda\ell/\beta$ the log tail bounds divided by $\lambda\ell$ are respectively at most $11/60-3\log(4/3)/4$ and $-1/4+3\log(4/3)/4$, each below $-1/100$. With $\lambda=T,2T$ and $T\ge100(D_{\rm cut}+1)$ for the stated $D_{\rm cut}$, this proves (1). The logarithmic-volume list uses at most $C\ell$ faces. Thus $4n_0\le C\beta\ell$. The potential combines only a fixed number of single-face factors and at most one enlarged-box factor. Its degree is at most $\beta^2$ eventually, uniformly over the sites.

If a listed local face exceeds $4T\ell/\beta$, then $q_x\ge1/2$ and $W(x)\le120q_x$. Else the corrected coverage and $W^2\le7200\max_f E_f$ give the pointwise bound $\sqrt{28800T\ell/\beta}$ for the remaining multiplication $W_0$. An internal path needs at most $8s$ edges. Unitarity and Cauchy–Schwarz with the covariant energy $\mathcal E_B(z)$ on unordered internal edges give

$$
|z(x)|^2\le2|z(y)|^2+16s\mathcal E_B(z),\qquad
\sum_{B\ \mathrm{boxes}}\mathcal E_B(z)\le2\langle z,Kz\rangle .
$$

The coefficient of $\mathcal E_B(z)$ after weighting by $W_0$ is bounded by $256s^5\sqrt{28800T\ell/\beta}\le C_T\ell^{7/4}/\sqrt\beta\to0$. Taking this at most $\sigma/200$ gives total gradient cost at most $(\sigma/100)\langle z,Kz\rangle$.

On boxes with total enlarged deficit at most $4T\ell/\beta$, average (3) over $y\in B$. A fixed face contributes to the maximum for at most $4\cdot9^4$ sites, using the graph-distance test defining $W$. Therefore

$$
\frac{2}{|B|}\sum_{x\in B\ \mathrm{sites}}W_0(x)
\le2\sqrt{\frac{7200\cdot4\cdot9^4\cdot4T\ell}{\beta |B|}}
\le\frac{\sigma u}{100}
$$

as soon as $K_*\ge(200/\sigma)\sqrt{7200\cdot4\cdot9^4\cdot4T}$. This cancellation of $\ell$ against $|B|$ is uniform at the endpoint. For larger total deficit use $y=x(B)$. There $q_y\ge1/2$ and $2\sum_{x\in B\ \mathrm{sites}} W_0(x)\le1/2$ eventually. Since these corners are distinct, this costs one additional $q$ in the form, yielding (2) with coefficient $121$. On columns supported only in boxes of the first kind with no high site both penalties drop out, giving (4).

### 3. Shifted inversion for both mass signs, lines 227–260

Set $H_m=\mathrm{chir}\,D_W^\eta(m)$, $J=C\,\mathrm{chir}$ for the original charge $C$, and $B^\eta(t)=J[H_m+\mathrm i(q+t1)]$ for $t\ge0$. The real site multiplication commutes with $J$ and chirality, so $B^\eta(t)$ is skew. For $v=\|B^\eta(t)z\|$ on a unit column, the imaginary part before multiplication by chirality and the real part after it yield

$$
\langle z,qz\rangle+t\le v,\qquad
|\langle z,Kz\rangle+m|\le v .
$$

For $m=u$ we have $v\ge u$. For $m=-u$ and $v\le1$, $\|(q+t1)z\|^2\le(1+t)(\langle z,qz\rangle+t)\le2v$. Using energy boxes (3), the corrected form (2) and the commuting cross term gives

$$
\begin{aligned}
1-\frac{\sigma}{100}(2u+v)-121v
&\le \|H_{-1}z\|^2
\le(\sqrt{(1-u)^2+2v}+v)^2
\le1-u+7v,\\
(1-2\sigma/100)u&\le(128+\sigma/100)v .
\end{aligned}
$$

Thus $v/(1+t)\ge3u/(8\cdot129)>u/512$ in this case. For $t\ge1$ use $v\ge t$, and for $v>1$ with $t\le1$ use $v/(1+t)>1/2$. The positive mass case with $t\le1$ gives at least $u/2$. The upper norm follows from $\|D_W^\eta(m)\|\le8+u$ and $\|q\|\le1$. This verifies (5) on all fields.

### 4. Tilt at the reduced threshold, lines 262–338

On the stated good event, (4) holds for zero-extended columns on the radius-$R$ cube, $q_x\le C\beta^{-D_{\rm cut}}\le\beta^{-40A}$ out to radius $3R$ and the represented face chord is at most $e=4\sqrt{T\ell/\beta}$. The two exact identities are

$$
\begin{aligned}
H_{-u}^2&=uH_{-1}^2+(1-u)H_0^2-u(1-u)1,\\
H_m^2&=H_{-1}^2-1+u^2 1+2(1+m)K .
\end{aligned}
$$

They follow by expanding $H_m^2=H_0^2+2mK+m^2 1$. The first gives $H_{-u}^2\ge u^2 1-uW$. The same lower bound for $m=u$ follows from the real part of $D_W^\eta(u)$. Taking weights $1-u,u$ on the lower bounds and using (4) gives

$$
H_m^2\ge
\left[1-(2-u)\frac{\sigma}{100}\right]u^2 1+
u\left[2(1+m)-(2-u)\frac{\sigma}{100}\right]K
\ge (1-\sigma/50)u^2 1+uK .
$$

For axis $i$ let $T_i$ be the forward shift, $L_i=1-(T_i+T_i^*)/2$ and $X_i=L_i+\gamma_i(T_i-T_i^*)/2$ with Euclidean spin matrices $\gamma_i$. The moving part of the full square in that axis is

$$
-2(1+m)(1-L_i)+\sum_{j\ne i\ \mathrm{axes}}
(X_i^*X_j+X_j^*X_i-2L_j)
\ge-2(1+m)1-2K-15e\,1 .
$$

The three mixed pairs each lose at most $5e$ by local decay §3. There are no double hops in the same axis since $X_i^*X_i=2L_i$. The square precedes compression. Conjugation by the weight in either sign of $\theta=(1-\sigma)E_*$, $E_*=|\log(1+m)|$, adds $\cosh\theta-1$ times the moving part to the Hermitian real part. Using $2(1+m)(\cosh E_*-1)=u^2$ and convexity of $\sinh$ on the positive axis gives

$$
2(1+m)(\cosh\theta-1)\le(1-\sigma)^2u^2,\qquad \cosh\theta-1\le u^2 .
$$

Reserve $(\sigma/2)H_m^2$. The remaining gradient coefficient is at least $(1-\sigma/2)u-2u^2>0$. The remaining scalar coefficient divided by $u^2$ is at least

$$
(1-\sigma/2)(1-\sigma/50)-(1-\sigma)^2-15e
=\frac{37}{25}\sigma-\frac{99}{100}\sigma^2-15e
\ge\frac{\sigma}{2}
$$

eventually, for example once $e\le\sigma/60$. Adding $t^2$ recovers local decay (6). This step only requires a bound on $e$ itself, which tends to zero for fixed $T,\sigma$. The ratio $e/u$ can grow at the lower endpoint.

For $b=u/512$, $M=16$, $n=\lceil16AM b^{-1}\log\beta\rceil$, $R=2n+8$, the Chebyshev denominator is at least $\frac12\beta^{32A}$ by (5). The global conjugation cost remains at most $9u/10000$ by the eight hops. With $w=\lceil1/u\rceil$, the exterior exponent obeys $u(R-2w)/10000\ge(262144/10000)A\log\beta-C$. This and the local bound on $q$ give error at most $\beta^{-20A}$ in local decay (7). Untilted inversion costs at most $C u^{-2}$, giving the stated $\beta^{-18A}$ allowance. For $S=\lceil A\log\beta/E_*\rceil$, $w^4\le C\beta^2$ and $C(S+1)^4\le C'\beta^2\ell^4\le\beta^3$. Truncating the inverse approximation $Q$ at distance $S$ to $Q_S$ costs at most $Cw^4$ times the largest removed block. The spare exponential powers $A/40000$ and $\sigma A$ absorb this. For the residual at $S,S+1$, $A(1/40000-1/50000)>4$ and $\sigma A>4$ absorb $u^{-1}$ and $16(1+\beta^2)$. At $t>\beta^2$ the onsite approximation and range-one residual have the stated $1/t$ and $16/t$ bounds.

### 5. Listed overlap and signed normalization, lines 340–439

Each axis has corner spacing at least $s$, hence at most seven possible corners within $3s$ of a site. Each enlarged box meeting the test through $B$ lies inside the radius-$4R$ parent since $3R+2s-1+3s\le4R$ eventually. For each fixed site the enlarged-box occurrence count is bounded by $7^4$ times the sum of the selected-parent overlap and the listed-potential multiplicity. Only the corner potential of a given box can contribute its enlarged-box polynomial. No factor $|B|$ arises even if every site carries a listed potential.

A face can be recorded on the unit cube based at its least corner in a local lift. At each site there are at most $2^4$ such cube bases, at most six face orientations per base and at most $11^4$ potential centers per face before the fixed multiplicity. This gives a separate uniform bound for the single-face occurrences. All these counts precede the choice of $T$.

The divided selected matrix factors are bounded by one on their event and by $\beta^{2A}$ elsewhere. Failure supplies at least one enlarged-box $Q_{\widetilde B}(T)\ge1/2$. For the potential, $\beta^{30A}q_x$ is bounded by the product of $1+\beta^{40A}Q_F(2T)$ over its listed occurrences by expansion of the nonnegative product. Each listed cube obeys the small-value test at $T\ell/\beta$ by (1). The remaining ordinary factors have no exceptional list.

The site coefficients depend on links out to $3s$ plus a fixed distance. The squared contraction still hops at most two sites. Take $r_0=\lceil C_0\ell^{1/4}\rceil+2$ sufficiently large. The expansion uses recorded radii $2j+r_0$ at degree $j\le R$. Nonzero truncated entries have endpoint displacement at most $S$, so $S+2w+1+2R+r_0\le4R$ eventually. The $Cw^8$ block terms, two endpoint factors, stencil bound and full-interval polynomial norm $2/b+n/M$ give a fixed power of $\beta$ for the absolute coefficient sum after division. Its power can be chosen independently of $T$. The ordinary support cube for a potential includes its listed cubes. Reflection and substitution preserve these properties.

Finally $L=8\lceil R\ell^7/8\rceil$ satisfies $L\ge4\lceil u^{-1/2}\rceil$, $8\mid L$, $R\ge\ell$ and $L\le\sqrt\beta\,\ell^9$ eventually. Choose $T$ for the preceding fixed overlap and support bounds, then $K_*$ also large enough for logarithmic boxes. Applying its (1) at $\min(\epsilon,\log 2)$ costs at most two per additional scalar before multiplication by its listed price. This gives (7) in the original signed integral $I^\eta$ divided by the all-antiperiodic partition $Z_4$, with negative exponent and original charge divisor. No positivity of the unshifted density enters this transfer.

## Submitted checker reruns

The initial checker passed despite the failed quadratic form. It did not test inclusion of the face neighborhood.

```sh
git show 8a02568baf66635b8f0addb2a8cc54b95cc9d81d:n1/research/november_majorana_transfer_20261201/check_wilson_sparse_penalty_dec15.py | python3 -I -B -
```

```text
{'length': 2484, 'halo': 2484, 'unique_corner': 2484, 'overlap': 26004, 'exact_cover': 630, 'mean': 105, 'unit': 105, 'order': 315, 'penalty': 512, 'division': 512, 'corner': 970, 'averaged': 20, 'quadratic': 20, 'singular': 1, 'margin': 4, 'interpolation': 544, 'gradient': 544, 'moving': 544, 'tilted': 544, 'upper': 80, 'negative_mass': 80}
38986 exact checks passed
```

The revised checker adds a neighborhood test with a distinguished vertex.

```sh
git show 6a92bc5ecbf8f89f045ba12a94582bf39e84c3bc:n1/research/november_majorana_transfer_20261201/check_wilson_sparse_penalty_dec15.py | python3 -I -B -
```

```text
{'face_in_cube': 7704, 'radius_four_misses': 1, 'length': 2484, 'halo': 2484, 'unique_corner': 2484, 'overlap': 26004, 'exact_cover': 630, 'mean': 105, 'unit': 105, 'order': 315, 'penalty': 512, 'division': 512, 'corner': 970, 'averaged': 20, 'quadratic': 20, 'singular': 1, 'margin': 4, 'interpolation': 544, 'gradient': 544, 'moving': 544, 'tilted': 544, 'upper': 80, 'negative_mass': 80}
46691 exact checks passed
```

## Independent exact diagnostic

The block enumerates unique faces by least corner, checks the direct commutator endpoints separately, and counts periodic box incidences on irregular partitions. For the single-link example it evaluates the adjoint action on all three Pauli matrices. Rational Schur pivots test the averaged and corner inequalities for all columns of a finite block. The Wilson checks use noncommuting three-color rotations and a four-component Clifford representation. Formal forward and backward factors isolate the moving terms of the square. Rational powers test both mass signs at the prescribed tilt. These are finite algebraic checks. I ran the block via `python3 -I -B -` on standard input.

```python
from collections import Counter
from itertools import combinations,product
from sympy import I, Matrix, Rational as Q, diag, eye, zeros, kronecker_product as kron

tests = Counter()
def check(key,ok):
    assert ok,key
    tests[key] += 1

# Enumerate each unoriented face once by its least corner.
miss = 0
for axes in combinations(range(4),2):
    ranges = [range(-5,5) if k in axes else range(-4,5) for k in range(4)]
    for base in product(*ranges):
        coordinates = [((v,v+1) if k in axes else (v,)) for k,v in enumerate(base)]
        if sum(min(map(abs,r)) for r in coordinates)>4:
            continue
        radius = max(max(map(abs,r)) for r in coordinates)
        check("five",radius<=5)
        miss += int(radius>4)
check("missed faces",miss==48)
# The older direct commutator needs only the two actual endpoints.
steps = [tuple(sign*int(k==i) for k in range(4)) for i in range(4)
         for sign in (-1,1)]
for a,b in product(steps,repeat=2):
    if any(i*j for i,j in zip(a,b)):
        continue
    y = tuple(i+j for i,j in zip(a,b))
    vertices = [(0,)*4,a,b,y]
    for x in [(0,)*4]+steps:
        check("direct support",max(abs(i-j) for u in vertices for v in (x,y)
                                    for i,j in zip(u,v))<=2)

# Periodic irregular partitions with a potential at every site.
for s in (5,7,10):
    N,R = 129*s-1,6*s
    starts = tuple(range(0,N//s*s,s))
    ends = starts[1:]+(N,)
    def arc(a,k):
        return {(a+i)%N for i in range(-k,k+1)}
    slots = [(set(range(x,y)),arc(x,3*s)) for x,y in zip(starts,ends)]
    selected = (0,1,4*R,7*R,N-1)
    above = Counter()
    parents = Counter()
    corners = Counter()
    for cover,large in slots:
        check("five halo",all(arc(z,5)<=large for z in cover))
        corners.update(large)
    for p in selected:
        near,parent = arc(p,3*R),arc(p,4*R)
        parents.update(parent)
        for cover,large in slots:
            if near&cover:
                check("parent",large<=parent)
                above.update(large)
    for y in range(N):
        check("listed",above[y]**4+12*corners[y]**4<=7**4*(parents[y]**4+12))

X = Matrix([[0,1],[1,0]])
Y = Matrix([[0,-I],[I,0]])
Z = diag(1,-1)
U = diag(I,-I)
check("one link",U.det()==1 and U.trace()==0 and U.H*U==eye(2))
check("adjoint",U*X*U.H==-X and U*Y*U.H==-Y and U*Z*U.H==Z)
sigma,u = Q(1,32),Q(1,4096)
check("old form fails",60>sigma*(4+u)/100)
check("new form passes",60<=sigma*(4+u)/100+121*Q(1,2))

# Rational Schur pivots certify the toy block estimates for every column.
def positive(A):
    while A.rows:
        if A[0,0]<=0:
            return False
        A = A[1:,1:]-A[1:,0]*A[0,1:]/A[0,0]
    return True
def point(j):
    return eye(16)[:,j]*eye(16)[j,:]
for seam in (1,-1):
    K = zeros(16)
    for x in range(16):
        for i in range(4):
            y = x^(1<<i)
            if y>x:
                v = eye(16)[:,x]-(seam if i==0 and x%3==0 else 1)*eye(16)[:,y]
                K += v*v.T/2
    for j in range(1,16):
        good = sigma*u/50*point(j)
        bad = sigma/(200*16*2)*point(j)
        check("averaged",positive(sigma*(u*eye(16)+K)/100-good))
        check("corner",positive(sigma*K/100+point(0)/2-bad))
        high = point(1+j%15)
        check("both penalties",positive(sigma*K/100+121*(point(0)+high)/2
                                       -bad-60*high))
        if seam==1:
            ones = Matrix([1]*16)
            check("corner needed",(ones.T*(sigma*K/100-bad)*ones)[0]<0)

# Noncommuting unitary color shifts and a four-component spin representation.
rot = [Matrix([[1,0,0],[0,0,-1],[0,1,0]]),
       Matrix([[0,0,1],[0,1,0],[-1,0,0]]),
       Matrix([[0,-1,0],[1,0,0],[0,0,1]]),
       Matrix([[0,1,0],[0,0,1],[1,0,0]])]
gamma = [kron(A,B,eye(3)) for A,B in ((X,eye(2)),(Y,eye(2)),(Z,X),(Z,Y))]
chi = kron(Z,Z,eye(3))
one = eye(12)
T = [(-1)**i*kron(eye(4),g) for i,g in enumerate(rot)]
check("noncommuting",all(g.T*g==one for g in T) and T[0]*T[1]!=T[1]*T[0])
def axis(i,r=1):
    g = T[i]
    return one-(g*r+g.T/r)/2+gamma[i]*(g*r-g.T/r)/2
L = [one-(g+g.T)/2 for g in T]
W = [axis(i) for i in range(4)]
K = sum(L,zeros(12))
def H(m):
    return chi*(m*one+sum(W,zeros(12)))
def equal(A,B):
    return (A-B).applyfunc(lambda x:x.expand())==zeros(12)
check("interpolate",equal(H(-u)**2,u*H(-1)**2+(1-u)*H(0)**2-u*(1-u)*one))
for m in (-u,u):
    h = H(m)
    check("mass",equal(h**2,H(-1)**2+(u**2-1)*one+2*(1+m)*K))
    for i in range(4):
        moving = -2*(1+m)*(one-L[i])
        for j in range(4):
            if j!=i:
                moving += W[i].H*W[j]+W[j].H*W[i]-2*L[j]
        for r in (Q(4,5),Q(5,4)):
            tilted = (h+chi*(axis(i,r)-W[i]))**2
            check("tilted square",equal((tilted+tilted.H)/2,
                                        h**2+((r+1/r)/2-1)*moving))
# Make both exponential factors rational by taking 1+m to be a power.
for k in (21,32,64):
    sigma = Q(1,k)
    for direction in (-1,1):
        a = 1+direction*Q(1,2**20)
        m = a**k-1
        u = abs(m)
        check("cap",0<u<=Q(1,2592))
        check("threshold",(1+m)*(a**k+a**(-k)-2)==u**2)
        for r in (a**(k-1),a**(1-k)):
            loss = (r+1/r)/2-1
            e = sigma/60
            check("tilt cost",2*(1+m)*loss<=(1-sigma)**2*u**2)
            check("gradient margin",(1-sigma/2)*u-2*loss>0)
            check("scalar margin",(1-sigma/2)*(1-sigma/50)*u**2
                  -(2*(1+m)+15*e)*loss>=sigma*u**2/2)
print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'five': 3720, 'missed faces': 1, 'direct support': 432, 'five halo': 384, 'parent': 549, 'listed': 2835, 'one link': 1, 'adjoint': 1, 'old form fails': 1, 'new form passes': 1, 'averaged': 30, 'corner': 30, 'both penalties': 30, 'corner needed': 15, 'noncommuting': 1, 'interpolate': 1, 'mass': 2, 'tilted square': 16, 'cap': 6, 'threshold': 6, 'tilt cost': 12, 'gradient margin': 12, 'scalar margin': 12}
8098 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
