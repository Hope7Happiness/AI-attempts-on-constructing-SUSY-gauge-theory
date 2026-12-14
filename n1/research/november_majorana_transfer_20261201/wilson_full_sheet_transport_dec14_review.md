# Technical review of full Wilson sheet transport and refitting at colliding times

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08 and E07. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(4) at the reviewed revision.** The estimates hold for fixed derivative orders, fixed number of fit nodes, bounded nonnegative time, and the specified incoming columns. The lower constant in (1) is independent of the spacings, even when every spacing tends to zero. The fit nodes themselves must be pairwise distinct. The target may coincide with a fit node.

I wrote neither reviewed file and supplied no step of this proof. I previously checked the full energy tail and reviewed the magnetic generator, smeared frame, speed and peak. I contributed the fixed link deletion argument in the neighboring magnetic peak (5) and geometric transport in separate spectral count work. Neither enters the calculation below. I also reviewed the residual boxes, defect cost, clipped normalization and lower Wilson count.

## Immutable inputs

I read Git objects directly. The sole parent is the revised peak. The diff adds exactly the first two files below. Paths are relative to `n1/research/november_majorana_transfer_20261201`. The two full energy files are unchanged from their introducing commit, and all listed files below them are unchanged from input main. I checked the use of the named antecedents and the full energy estimate. Their underlying thermal and local limit theorems are inputs.

| Revision | Commit | Tree |
|---|---|---|
| Input main | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Magnetic generator | `809bbc5cbbbc1af93c608ebed1fb1e113a9a029f` | `5faad42e4759c792a637173a5cce3268e318317e` |
| Magnetic speed | `ceb5b247fc857c01f2f3edc3137481602a8cf5cd` | `3724b72c80c6c21be1ab08a439262e3c10d1b616` |
| Weighted commutator | `b6f53d7f70da7745a8c4bfb4b40d2348b3e2b5ad` | `23003bf6a80382e3055163eb39bf2c2437029495` |
| Full energy tail | `9e2eb905fc6e7034a3d6cde4e0b64542ce6b5281` | `0012201717902b19c1c8fc5592f642b5380f4111` |
| Peak | `bdf181f15f9c6f5a326abd8ba16c724814306ac1` | `4faf3bdf5936f701800858df05136692d4696618` |
| Revised peak | `b213eca572d15d192c0cafbcbbb2f2853b18e93f` | `818303054fac3db4ef298dfc5f4a34f7180910fb` |
| Full sheet transport | `7d416d7874a94785521a4dcf82b42fc4758d7e62` | `e7e170df3e6b45839a11296be8b125b214879c79` |

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_full_sheet_transport_dec14.md` | `5f0eb18f9780e49e410017a13924abccda8ca9bf` | `c387845fda9655fe814b3872796aff1b4541e059dac9a8bdc68115b7f1c36922` |
| `check_wilson_full_sheet_transport_dec14.py` | `8fde1d056fbfd3b9e1d10d537b214ac7be9df2d8` | `ccc632d5158a6b79cae591e069e0492821a777ef52422cd58dda3aea0227299b` |
| `wilson_full_energy_tail_dec14.md` | `77601e585c7548a6acdf04d46b2c5248bb05eed2` | `382962c90bbd56c46ba8af325c08014520e45caa934b4b9078ee446c7f5d22bc` |
| `check_wilson_full_energy_tail_dec14.py` | `6907dda2bea46bbb5b0fe7623d9b4d9d8572e73d` | `9c66505203f6fb88c3805d7a4ac21ae083214a40c624498f9c5e8ee84ae4aecc` |
| `wilson_charged_orders_dec13.md` | `c767084bce627318464c6d635c9e4ca95cdbe3b5` | `4a18270ce3d512d55cc77af563eb90eb76af60f870b0e8885a03d42b2360f521` |
| `wilson_charged_tails_dec13.md` | `a21f8cd5944653f9018231b703d0e6493feaf300` | `3419ad1ba6d19541fcbadc65d6f0b74b26177462e88dc5b2dc91145447087741` |
| `wilson_charged_slice_dec13.md` | `e65b5da4bf61f47c6f7d603de25c3ee90eea92cd` | `4f44d31766a27d21bf18630004c6b5600f778161110884f249621e83518dfb8c` |
| `wilson_charged_spectrum_dec13.md` | `2b86d1be1eeaeb9236e069fbc0e61ad483e97bc9` | `c335918faa9dd1d3cf8f0628526a0755d6c50bc833e7afa362be8b299620cb6f` |
| `wilson_charged_contacts_dec13.md` | `bee2ba1c24735add79de90f99d7d72edadd5c864` | `8279c289bd99c4948e83032161e702c4fead88a0ba4b5cd05e52e6d518967e92` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `../joint65_20261211/wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `../joint65_20261211/wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` | `8679d853483cfc230f707fcd8820d57844947717dfce633c897225e93372755c` |
| `../continuum_20261124/all_slab_majorana_transfer.md` | `e43f6139774cd87ca54f764fa8f9705667c8726c` | `f8501a10badae173cfc3708bfc841ac4042108e7fca0bc33caf35f2a36cd6656` |
| `../joint65_20261211/wilson_1212/README.md` | `35bc4641bc7d7274a3780ebf60c6cb26e8c2ce7c` | `5d22c1699f9a258b179b3a2c9cc3c74c58e1570212a9cd027927ccd4a30bdc25` |
| `../joint65_20261211/wilson_ward_spectrum_dec12.md` | `97f6c47e5794e30a89ba47fc406adecfbc8832a6` | `584acfa6ebbdf5c1f20bb05d60a86a23b14f4a94ed070d55fb826d6cc759e470` |
| `wilson_charged_curvature_dec13.md` | `d5e40b9498fc15633fd38715fa6cfcecc1bba5a8` | `59739d5114e2918360268d92b7f7e733a08d68cb7c8bf0632dbbe806f05ef5da` |
| `wilson_charged_four_dec13.md` | `ca18500ae322f6f0ae9d0fad9f754e265adbbd78` | `ffdde2228322a45f81b8819175f986209307e61849954cdba7e557bd9607b1b6` |
| `../joint65_20261211/wilson_odd_spectrum_dec12.md` | `1636635cdf20454b26a61d527e62a8ed91c01581` | `a89eacdc163e8125dc9c05ccc87998dfebe307ba19fc9e0f128609ad042c4b44` |
| `../joint65_20261211/wilson_mixed_moments_dec12.md` | `aba50ca419663d79fbac18cbc42ea8bcfc620948` | `366666928315515034a924dd00b8b1ed5ca093e9fefc09ba1f719ba540025e04` |
| `../joint65_20261211/wilson_kinetic_transport_dec12.md` | `638320f46db1e1318213e67d8cd290322bcb3a58` | `4352b4ada4dfdf1a28c646de85ca3443386d7129fb27481ad7da111571423177` |
| `wilson_kinetic_cut_dec13.md` | `6f98eefc66519ada12048b3d934343d7c0b5b9ad` | `8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9` |

## Columns and differentiation

Use the manuscript's full positive $T'=B^{1/2}K B^{1/2}$, signed normalization, mass cap and logarithmic coupling regime. Keep $c=E_*$ for the separated arc, $-E_*$ for its adjoint and zero for either parity. Interval columns use both weights, one common $c=\pm E_*$ after orientation, vanishing band width and $\log\|\Psi\|_2^2=o(N)$ on the permitted finite direct sum. This last requirement is stronger than the lower bound used for the energy tail alone. Uniformity for vanishing widths and sublinear logarithms is along every such sequence. It supplies no universal onset for unrestricted finite bands.

For a fixed spectator $j$, the shifted column $\Psi^{[w]}_j$ has a locally convergent Hilbert-space power series. For a disk of radius $R$ about $w_0$, summing absolute exponential series entrywise gives the majorant

$$
 e^{-\operatorname{Re}w_0 E_{ij}}e^{R|E_{ij}|}|\Psi_{ij}|
 \le |\Psi^{[\operatorname{Re}w_0-R]}_{ij}|
    +|\Psi^{[\operatorname{Re}w_0+R]}_{ij}|.
$$

Both bounding norms are finite by charged tails §2 for sufficiently large $N$. The fixed inverse power there applied to a real shift leaves a positive transfer power on the left. The imaginary power commutes with that power and is unitary. This places each such column in the smooth domain by charged slice §2. In particular

$$
 (T')^{-s}\Psi_j=\lambda_j^{-s}\Psi^{[-s]}_j,\qquad
 \big[(T')^s A(z)(T')^{-s}\Psi_j\big]_i
      =e^{-sE_{ij}}(A(z)\Psi^{[-s]})_{ij}.
$$

The factors involving $\lambda_j$ cancel before the squared sum. An assertion that $(T')^{-s}$ is bounded on arbitrary output states would not follow.

For $Y(w)=A(z)\Psi^{[w]}$, each entry is a continuous linear functional of $\Psi^{[w]}_j$ by moving the formal adjoint to the smooth left eigenvector. For the output weight $(1+|E|)^M e^{M E_-}$ of §2, the full energy theorem (1) gives the following two summable bounds on the squared norms in relative units. On strips $n\le |E|<n+1$, for sufficiently large $n$, they are

$$
 \begin{aligned}
 E>0&\qquad C(n+2)^{2M}\exp[-2c_0(n-1)/\log(n+1)],\\
 E<0&\qquad C(n+2)^{2M}\exp[2M(n+1)-2c_0N(n-1)] .
 \end{aligned}
$$

Here $c_0>0$ is a common tail constant, distinct from the incoming energy. Using $n-1$ includes strip boundaries. For $c_0 N\ge M+1$ the second bound has a summable majorant independent of $N$. On a bounded interval use the full action bound in energy §2. The positive tail uses the finite-walk spectral ratio estimate with the two shifted spectator powers. The negative tail uses the two-sided powers of the actual transfer, with imaginary shifts left outside the interval mask. No estimate of a fixed positive exponential moment at $E>0$ is needed.

On every finite compression the weighted Taylor coefficient of order $j$ on a disk of radius $R$ has norm at most $C_{M,R}\|\Psi\|_2 R^{-j}$. Increasing the compression gives the same bound for the full coefficient. The geometric remainder on each smaller disk proves norm holomorphy in $w$ with these weights. The time $s$ in the outer multiplier $e^{-sE}$ only needs smoothness from the right at zero.

For real $w$ set $X=\Psi^{[w]}-e^{-cw}\Psi$. By charged spectrum (1) and the two separate contact bounds,

$$
 \|A(z)X\|_2^2
 \le\|X\|_2\|\{A(z),A(z)^\dagger\}X\|_2
 \le o(1)\|\Psi\|_2^2 .
$$

The estimate for each fixed $w$ extends uniformly on compact real intervals by the first derivative bound and a finite net. The weighted norm outside $|E|\le L$ costs at most $(1+L)^{-1}$ times the bound with weight index $M+1$. For any derivative order $j$, the $j$th forward difference divided by $a^j$ is the average of the $j$th derivative at shifts in $[0,ja]$. Its error is at most $ja$ times the next derivative bound on the enlarged interval. Taking $N$ large at fixed $a$ and then letting $a$ decrease proves the required weighted replacement for every fixed derivative.

Differentiating $e^{-sE}Y(-s)$ now gives the binomial in $-E$ and $c$, hence (3). At fixed $j$ the exact expansion at zero uses $\log\lambda_i=\log\lambda_j-E_{ij}$. For the intermediate index $k$ the ordered multiplier is

$$
 \sum_{\substack{0\le l\le p\\\mathrm{derivative\ orders}}}
     \binom pl (-E_{ij})^{p-l}E_{kj}^{\,l}
       =(\log\lambda_i-\log\lambda_k)^p.
$$

The formal adjoint on smooth vectors is densely defined. The resulting closed extension of the row acts on incoming derivatives by convergence of differences in its graph. The weighted image bounds justify each required left logarithm at fixed spectator. The combined commutator belongs to the summed norm by the preceding calculation, without a separate uniform bound on each $\log\lambda_j$ term.

In charged orders (1) the direct action is the branch $r=e^{E-c}>1$, so the factor in (3) is $(-\log r)^p r^{-s}$. On a compact energy interval use the product of the two real multipliers with a continuous cutoff. Their finite nets suffice since the normalized mass is bounded. The same strip bounds remove the cutoff uniformly. Polarization in the complex lists must use the quadratic form of $\nu_z$, since its upper branch reads the adjoint. This gives (2) and the mixed formula. The quotient in (4) integrates the first derivatives at $s\theta$ and $s\theta'$ over the unit square. In particular the error there requires no division of a fixed $o(1)$ by a small time.

## Free polarizations and analyticity

For the two fields the real clover reflection sign is negative for temporal planes and positive for spatial ones. The signs obtained in moving $-C\gamma_0$ through the two conjugated Clifford factors are respectively negative and positive by the reflected row formula. The product is positive in each case. This leaves the same fixed antiunitary map on both four-lists. Since the times and energies are real, the divided differences below commute with conjugation. The vanishing integrated square forces the continuous projected amplitude to vanish at every nonzero momentum, including face points by periodic continuity.

At $k=(\pi,q',0)$, the longitudinal vector is $(-2,e^{iq'}-1,0)$ and the tested polarization is $(e^{-iq'}-1,2,0)$. Their Hermitian product is zero. Each magnetic curl containing axis one has a zero clover factor, and the $23$ curl vanishes since both third components vanish. Only electric $02$ survives, with amplitude $(1+e^{-iq'})\sqrt h/2$ using the oscillator $h=\sqrt{a(a+4)}$ of sheet limit §2. At $k=(0,0,q')$ the first polarization gives magnetic $31$ with amplitude $i\sin q'/\sqrt h$. Dividing by this nonzero factor at the second test is valid after the electric list has been eliminated.

For the two tests take respectively $\sigma=\sigma_2,\sigma_3$. With $H$ and $E_f$ as in transport §3, $P=\epsilon_{\rm s}\sigma\sin q'$ is the lower-left numerator of $S_0(-k)$. Direct multiplication gives

$$
 \left(S_0(-k)-e^{E_f}1\right)
   \binom{(He^{E_f}-1)v}{P v}
 =
 \binom{[(H^2+1+\sin^2q')e^{E_f}-He^{2E_f}-H]v}{0}=0 .
$$

Because $\sin q'\ne0$, $2\cosh E_f=H+H^{-1}+\sin^2 q'/H$ gives $E_f>|\log H|$. Thus $He^{E_f}-1>0$. Dividing by that denominator and taking the two half similarities gives the coherent column in §3 with $u=e^{E_f}\sin q'/(He^{E_f}-1)$. After the separate nonzero factors have been removed at each sign, the two row tests are

$$
 \det\begin{pmatrix}\sigma_2&\sigma_2\\-u1&u1\end{pmatrix}
 =
 \det\begin{pmatrix}u\sigma_1&-u\sigma_1\\
                 -\sigma_1\sigma_3&-\sigma_1\sigma_3\end{pmatrix}
 =-4u^2\ne0 .
$$

The energies are even in $q'$. The first test runs continuously between $\operatorname{arcosh}3+\log(3+m)$ and $\operatorname{arcosh}5+\log(5+m)$, which differ throughout the cap. The second runs between $E_*$ and $\operatorname{arcosh}3+\log(3+m)$. Each image contains an open interval by continuity. Vanishing there extends first the electric coefficient rows and then the magnetic rows to zero everywhere by real analyticity in the energy. This argument does not require analyticity of the finite-cutoff time evolution across zero.

## Confluent times and the fit

Integrating the simplex first in the last coordinate gives the two boundary faces with $s_0$ or $s_j$ omitted and denominator $s_j-s_0$. This proves the divided difference representation in §4 on distinct nodes. Continuity gives repeated nodes in any order, with volume $1/j!$. The integrated mixed products of (2) therefore converge uniformly for every pair of prefixes. With fixed $q$ the matrix size is fixed, so entrywise uniform errors tend to zero in operator norm as well.

At $y=0$ the derivative of order $l$ of $d_j(y)$ is the divided difference of the time polynomial $(-s)^l$. It vanishes for $l<j$ and equals $(-1)^j$ for $l=j$. The functions are entire by the simplex formula. Applying the analytic independence just proved to a free null vector gives zero coefficient functions. Taking these derivatives at zero in increasing order kills every constant input list. No physical state of zero energy is needed for this analytic test.

The original projected rows, before division by the test factors, are uniformly bounded and continuous away from zero momentum. The scalar squared bound is $C(a/h+h)$ and the two Fock half powers have uniformly bounded norms on the cap. The projections have norm at most one. This gives dominated convergence of the full free Gram on the compact mass and node set including $m=0$. Its smallest eigenvalue is positive there and its largest is finite. Call common lower and upper bounds for the actual normalized Gram $b>0$ and $B_0<\infty$ once the uniform error is small.

For $s$ distinct from the $q$ fit times the first $q$ divided blocks span exactly the fit space by triangularity. The last block, multiplied by the signed product of the spacings to $s$, equals the target modulo that space. For a fixed last list $z$, the squared norm of the normalized combination of divided blocks is at least

$$
 b\left(\|z\|^2+
       \sum_{\substack{0\le j<q\\\mathrm{earlier\ blocks}}}\|z_j\|^2\right).
$$

Taking all earlier lists zero gives the upper bound $B_0\|z\|^2$ on the infimum. This proves (1) with constants independent of the node separations. At a target equal to one of the fit times, that block alone reproduces it. Exact repetitions among the earlier times are used only for the limiting divided Gram.

## Reproduction

Run at the repository root under Python 3.13.2 with SymPy 1.14.0.

```sh
rev=7d416d7874a94785521a4dcf82b42fc4758d7e62
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev" "$rev^" "$rev~3"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_full_sheet_transport_dec14.md check_wilson_full_sheet_transport_dec14.py wilson_full_energy_tail_dec14.md check_wilson_full_energy_tail_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_full_energy_tail_dec14.py" | python3 -I -B -
git show "$rev:$sub/check_wilson_full_sheet_transport_dec14.py" | python3 -I -B -
```

```text
7d416d7874a94785521a4dcf82b42fc4758d7e62 e7e170df3e6b45839a11296be8b125b214879c79 b213eca572d15d192c0cafbcbbb2f2853b18e93f
b213eca572d15d192c0cafbcbbb2f2853b18e93f 818303054fac3db4ef298dfc5f4a34f7180910fb bdf181f15f9c6f5a326abd8ba16c724814306ac1
9e2eb905fc6e7034a3d6cde4e0b64542ce6b5281 0012201717902b19c1c8fc5592f642b5380f4111 b6f53d7f70da7745a8c4bfb4b40d2348b3e2b5ad
A n1/research/november_majorana_transfer_20261201/check_wilson_full_sheet_transport_dec14.py
A n1/research/november_majorana_transfer_20261201/wilson_full_sheet_transport_dec14.md
5f0eb18f9780e49e410017a13924abccda8ca9bf
c387845fda9655fe814b3872796aff1b4541e059dac9a8bdc68115b7f1c36922  -
8fde1d056fbfd3b9e1d10d537b214ac7be9df2d8
ccc632d5158a6b79cae591e069e0492821a777ef52422cd58dda3aea0227299b  -
77601e585c7548a6acdf04d46b2c5248bb05eed2
382962c90bbd56c46ba8af325c08014520e45caa934b4b9078ee446c7f5d22bc  -
6907dda2bea46bbb5b0fe7623d9b4d9d8572e73d
9c66505203f6fb88c3805d7a4ac21ae083214a40c624498f9c5e8ee84ae4aecc  -
{'exact intertwining': 20, 'noncommuting order': 20, 'contracted sums': 180, 'shifts': 90, 'linear adjacent': 5400, 'ratio product': 5400, 'odd translates': 54, 'choice of length': 241, 'length lower': 241, 'negative tail': 512}
Wilson full energy tail: 12158 exact checks passed
{'transverse': 10, 'magnetic zero': 30, 'electric isolate': 30, 'two signs': 10, 'electric spin': 5, 'magnetic spin': 5, 'spectator': 48, 'ordered generator': 128, 'Taylor determinant': 18, 'refit': 24, 'nonzero distance': 24, 'block determinant': 24}
Wilson full sheet transport: 356 exact checks passed
```

The independent script uses the dispersion polynomial symbolically before substituting the eigenvalue. The transfer test takes logarithms in base two, dividing derivatives of order $r$ by $(\log 2)^r$. Its purely imaginary incoming shift is $i b\pi/(2\log 2)$. For confluent nodes the interpolation matrix gives the highest polynomial coefficient from repeated derivative data. Integrating a monomial over the simplex gives the same coefficient as the complete homogeneous polynomial of degree $k-j$ in the nodes, by the multinomial expansion and the simplex integral of the powers.

The last test uses three discrete energies $p\log(1+l/p)$ for $l=1,2,3$ and times $0,1/p,2/p$. The exact exponential at the first positive time is $p/(p+l)$. The eight outputs are coupled by a different triangular matrix at each energy. The projection residual is tested as a full matrix at spacings down to $1/65536$.

```python
from collections import Counter
from itertools import product, combinations
from math import comb, factorial
from sympy import Matrix, I, Rational as F, diag, eye, symbols, zeros, expand

hits = Counter()

def check(group, ok):
    if not ok:
        raise AssertionError((group, hits[group]))
    hits[group] += 1

# Reflection and the two exact eigencolumn tests, modulo dispersion.
sx, sy, sz = Matrix([[0,1],[1,0]]), Matrix([[0,-I],[I,0]]), diag(1,-1)
eps, Z, U = I*sy, zeros(2), eye(2)
def off(B,C):
    return Z.row_join(B).col_join(C.row_join(Z))
g = [diag(U,-U)] + [off(I*s,-I*s) for s in (sx,sy,sz)]
J = -off(eps,eps)*g[0]
check("reflection", J.H*J == J*J.conjugate() == eye(4))
for i,j in combinations(range(4),2):
    check("reflection", (-1 if i == 0 else 1)*(g[i]*g[j]).conjugate()*J
          == J*g[i]*g[j])
H,X,t = symbols("H X t",real=True)
Q, d = H*X**2-(H**2+1+t**2)*X+H, H*X-1
for sigma,plane in ((sy,-I*g[0]*g[2]),(sz,g[3]*g[1])):
    cols = []
    for sign in (1,-1):
        P = sign*t*eps*sigma
        S = diag((H+t*t/H)*U,U/H) + off(P.H/H,P/H)
        V = (d*U).col_join(P)
        check("dispersion", ((S-X*eye(4))*V).expand() == (-Q*U).expand().col_join(Z))
        L = plane*(X*eps*P).col_join(d*U)
        cols.append(L)
        target = ((d*sy).col_join(-sign*t*X*U) if sigma == sy else
                  (sign*t*X*sx).col_join(-d*sx*sz))
        check("coherent rows", L.expand() == target.expand())
    check("determinant", expand(cols[0].row_join(cols[1]).det()+4*(X*t*d)**2) == 0)

# Explicit four offsets on each spatial face, keeping the phases.
for u in (F(1,11),F(3,8),F(1),F(7,5),F(12)):
    for sign,face in product((-1,1),(False,True)):
        phase = ((1+sign*I*u)/(1-sign*I*u)).expand(complex=True)
        p = (-1,phase,1) if face else (1,1,phase)
        z = Matrix([v-1 for v in p])
        V = Matrix([z[1].conjugate(),2,0]) if face else Matrix([1,0,0])
        P = eye(3)-z*z.H/(z.H*z)[0]
        check("projector",(P*V-V).expand()==zeros(3,1))
        for i in range(3):
            j = (i+1)%3
            curl = z[i]*V[j]-z[j]*V[i]
            mag = sum(curl*(p[i].conjugate()**a)*(p[j].conjugate()**b)
                      for a,b in product((0,1),repeat=2))/4
            check("curl",expand(mag-(I*sign*2*u/(1+u*u)
                  if not face and i==2 else 0))==0)
            elec = (1+p[i].conjugate())*(P*V)[i]/4
            check("electric",expand(elec-((1+phase.conjugate())/2
                  if face and i==1 else F(1,2) if not face and i==0 else 0))==0)

# Dense operators, exact incoming energies, degeneracies, nonzero clocks.
h = (0,0,1,2,3,3)
n = len(h)
A = Matrix(n,n,lambda i,j: (1+i-2*j)+I*(2*i+j-3))
for c in (-2,-1,0,1,2):
    V = Matrix(n,n,lambda i,j: (2*i+3*j+1-I) if h[i]-h[j]==c else 0)
    W = A*V
    for b in (-1,0,1):
        shift = Matrix(n,n,lambda i,j: I**(-b*(h[i]-h[j]))*V[i,j])
        check("incoming complex", (A*shift-I**(-b*c)*W).expand() == zeros(n))
    for s in (0,1,5):
        T = diag(*(F(2)**(-s*i) for i in h))
        C = T*A*T.inv()
        for r in range(10):
            U = Matrix(n,n,lambda i,j: W[i,j]*(c-h[i]+h[j])**r*
                       F(2)**(s*(c-h[i]+h[j])))
            check("shifted jets",(C*V-U).expand()==zeros(n))
            D = diag(*h)
            C = C*D-D*C

# Repeated and nonadjacent confluent nodes. Compare interpolation
# coefficients to the integral of each monomial over the simplex.
for nodes in ((1,1,1,1,1,1),(0,1,0,2,1,0),(3,2,1,2,2,3),
              (0,F(1,65536),0,F(1,65536),1,0)):
    orders = [nodes[:i].count(a) for i,a in enumerate(nodes)]
    def entry(i,k):
        r = orders[i]
        return comb(k,r)*nodes[i]**(k-r) if k>=r else 0
    M = Matrix(len(nodes),12,entry)
    for j in range(len(nodes)):
        size = j+1
        row = (M[:size,:size].inv()*M[:size,:])[-1,:]
        hpoly = [1]+[0]*11
        for a in nodes[:size]:
            for b in range(1,12):
                hpoly[b] += a*hpoly[b-1]
        for k in range(12):
            check("simplex", row[k] == (hpoly[k-j] if k>=j else 0))

# Three positive energies, eight coupled outputs, two earlier nodes.
# Compute the exact least-squares residual for ordinary and prefix columns.
def residual(Y):
    L, R = Y[:,:16], Y[:,16:]
    return R-L*(L.H*L).inv()*(L.H*R)

for p in (1,7,257,65536):
    v = [F(p,p+l) for l in (1,2,3)]
    R = [eye(8)*(l+2)+Matrix(8,8,lambda i,j:
            (l+i+1) if i+1==j else 0) for l in range(3)]
    def block(f):
        return Matrix.vstack(*(R[l]*f(v[l]) for l in range(3)))
    raw = Matrix.hstack(*(block(lambda x:x**j) for j in range(3)))
    pre = Matrix.hstack(*(block(lambda x: (p*(x-1))**j/factorial(j))
                          for j in range(3)))
    F0, F1 = residual(raw), residual(pre)
    check("eight outputs", F0 == F(2,p**2)*F1)
    check("eight outputs", (F1.H*F1).det() > 0)
    check("eight outputs", pre[:,:16].H*F1==zeros(16,8))
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'reflection': 7, 'dispersion': 4, 'coherent rows': 4, 'determinant': 2, 'projector': 20, 'curl': 60, 'electric': 60, 'incoming complex': 15, 'shifted jets': 150, 'simplex': 288, 'eight outputs': 12}
Independent exact checks 622
```

The submitted diagnostics give 356 transport and 12,158 energy checks. The independent script gives 622, for 13,136 in total. The finite examples test algebra and signs. They do not estimate the onset of the asymptotic bounds. No macroscopic comparison of the original two signals, Ward sign, external human review, formal verification, score or milestone change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
