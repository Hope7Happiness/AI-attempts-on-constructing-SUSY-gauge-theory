# Independent review of the positions of same-chirality bilinears

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 15 December 2026, Los Angeles.

**Accepted (1)–(6) at `5fca3f95658c2a8f1e97124bda8eed37971401c4`.** No blocking defect found. The centered product, selection rule and normalization are exact on the original finite thermal lattice. The count and collision laws are conditional on the stated pure kernel sector. Forming an integrated probability requires positive sector mass. The unnormalized identity remains valid for zero sector mass.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed exterior marks, massless exterior, threshold erasure, fine susceptibility, translated spectrum, blocked propagators, local currents, the complex remainder, the blocked quartic and the issue proposals on rational mass removal. I contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This review covers only the two files added in the displayed diff. It makes no grade decision.

## Immutable sources

Input main is the sole parent. All listed project sources after the first two are unchanged from that parent. Paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers the raw Git payload. I verified the object identifiers and every manuscript pin. For the November conventions I checked the local copies of [Cliff lines 32–74](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L32-L74), [Gap lines 21–51](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L51) and [Overlap lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63) against the manifest, with the temporal-only seam extension in the full-operator audit. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main and sole parent | `b3da1888b995c2c71798c42c49218e4749b12270` | `c764783f47d4ae75e0bda23518f7049612dbd39a` | `749ce690cf6704261b1704b0d557eb190ff87e04548ba3f025c37883e9299bcb` | `073ac9feef7636847ebc5bae72e9c8071ec9b8a5db02adc576742ebeed83d50e` |
| Reviewed | `5fca3f95658c2a8f1e97124bda8eed37971401c4` | `a4911e67fa507a56983233095036b4cfeac09ee6` | `773370cacc2631dd9c941f57898dcba48872dc34d21dddf5779c886fc2d096e6` | `3d22d42cf3a3e99cbc5ca1eb5f95458ca0c31963a4804d1cffa6164336d66dfa` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `check_overlap_chiral_positions_dec15.py` | `061dd1b8f6294d756ee0bc5e1cfc3c877b6a9b3b` | `5ee50ed25d8b5f86318035187dc4a18514bb24484f0106cd8fa65d69ea2d8c01` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `reflected_chiral_powers.md` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` | `ef3323fd053089f598916103bf2ce28c0887ca4920bb9b9775830f6e28eac135` |
| `chiral_bilinear_separation_law.md` | `8293366e08570ef85a84c8eb35f9a8f85281594c` | `5a289b097a903b395737fb589fbdb269b5972b16143f0a41578d582174fb2a19` |
| `chiral_terminal_zero_modes.md` | `dcb21fd9ecf04cd64ead9cc02f959d619a81972f` | `2ee741968a6989b5b7875a93bce773272598f12fedb4bea1a5f57a7b39e8a213` |
| `chiral_kinetic_residue.md` | `6ac434ec1a007387a559ab666b2c74dc460f133e` | `8aac44355a0ecebe6661b21dc3bc05e0dc4770559e4aac83e27411a3cae533fb` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `fixed_resolution_saturation.md` | `cc8b2e0e26c2a30a0c4daee11a8abca7ce5aaf52` | `9298c208cfa1bd24bdf3b1bea9fea203bf459339a89b32286e4091a617c482e0` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Orientation and centering

Use the original half overlap $D$, $N=32\cdot3^j$, $V=N^4$, periodic gauge links and spatial spin, antiperiodic time spin and no center background. The real spin intertwiner $\mathrm{spinJ}$, chirality $\mathrm{chir}$ and charge $C=-\mathrm{spinJ}\,\mathrm{chir}$ are those of the massless measure. With one complete Majorana field, a four-spin block of $C$ has Pfaffian $-1$. Reordering spin and color at a site has sign $(-1)^{6\cdot3}=1$. Hence

$$
 \operatorname{Pf}(C)=(-1)^{3V}=1,\qquad
 \int d\lambda\ \exp(\lambda^T CD\lambda/2)=\operatorname{Pf}(CD)=p_0 .
$$

For a real color line with projector $P_i$ in chirality $s=\pm1$, $P_i^TC=CP_i$ and its two spin coordinates have charge entry $-s$. The line quadratic $S_i=\lambda^T C P_i\lambda/2$ of the reflected-powers source has square zero. At $D=1$ the positive exponent gives covariance $-C^{-1}$, so its expectation is $(-s)^2=1$. Thus for each strength $0\le z_i<1$,

$$
 1+z_i(S_i-1)=(1-z_i)\exp\!\left(\frac{z_i}{1-z_i}S_i\right).
$$

Multiplying the commuting even factors gives exactly the Pfaffian of §2 with the scalar prefactor $\prod_{i\ {\rm lines}}(1-z_i)$. The operator $S$ there acts by $z_i$ on each line and by zero on the other chirality. Each rank is two, so the squared prefactor is $\det_{\mathbb C}(1-S)$. The three equal strengths at a site make $S$ scalar in color there. No line can be selected twice and at most three can occur at a site.

## 2. Entire kernel, sign and continuation

Let $\Pi_0$ project onto $\ker D$ of complex dimension $q$. Normality and $D^*=\mathrm{chir}\,D\,\mathrm{chir}$ preserve the kernel and its orthogonal complement under chirality. An opposite-chirality zero mode is annihilated by both $D$ and $S(1-S)^{-1}$, killing the full polynomial. Otherwise take the paired orthonormal kernel frame $E$ with $EE^*=\Pi_0$. On the complement, multiplying $D+D^*=2D^*D$ by the inverse factors gives

$$
 D^{-1}+(D^{-1})^*=2,\qquad
 \mathrm{chir}(D^{-1}-1)\mathrm{chir}=-(D^{-1}-1).
$$

Thus on the selected chirality the compression of $(D+\varepsilon\Pi_0)^{-1}$ is $1+(\varepsilon^{-1}-1)EE^*$ for $0<\varepsilon\le1$. The full inverse is used only after regularization. For $p_{\rm red}$ the product of square roots of all nonzero singular values,

$$
 \det_{\mathbb C}(D+\varepsilon\Pi_0)=p_{\rm red}^2\varepsilon^q.
$$

Nonreal eigenvalues pair with their conjugates, and every real nonzero eigenvalue equals one. The regularized centered expression squared therefore equals

$$
 \begin{aligned}
 &p_{\rm red}^2\varepsilon^q\det_{\mathbb C}(1-S)
  \det_{\mathbb C}\!\left[1+(D+\varepsilon\Pi_0)^{-1}S(1-S)^{-1}\right]\\
 &=p_{\rm red}^2\varepsilon^q
   \det_{\mathbb C}\!\left[1+((D+\varepsilon\Pi_0)^{-1}-1)S\right]\\
 &=p_{\rm red}^2\varepsilon^q
   \det_{\mathbb C}\!\left[1+(\varepsilon^{-1}-1)E^*SE\right]\\
 &=p_{\rm red}^2\det_{\mathbb C}\!\left[\varepsilon 1+(1-\varepsilon)E^*SE\right].
 \end{aligned}
$$

Right multiplication by $1-S$ gives the first cancellation without commuting $S$ through $D$. The triangular block with source-free columns has identity diagonal there. Sylvester's determinant identity then restricts to the kernel.

For the unsquared sign, $\Pi_0$ is a spectral projection of $(D+D^*)/2$. Both $\Pi_0$ and $S$ satisfy the charge transpose relation and commute with the antiunitary action $v\mapsto\mathrm{spinJ}\,\overline v$. These relations persist on the straight path from identity to $D+\varepsilon\Pi_0+S(1-S)^{-1}$. The original $\mathrm{spinJ}$ congruence has determinant one and makes the Pfaffian real. The endpoint has Hermitian part

$$
 D^*D+\varepsilon\Pi_0+S(1-S)^{-1}>0.
$$

The path stays strictly accretive. The Pfaffian starts at one and cannot cross zero. This fixes the positive sign for each field. Passing to $\varepsilon=0$ gives the claimed nonnegative root on the positive cube, including the empty determinant for $q=0$. The original multi-affine polynomial extends it uniquely, including strengths one and complex profiles. No branch is selected at a complex argument.

Scaling all strengths gives degree $q/2$. On a pure kernel the untwisted index satisfies $q=|\nu|\in4\mathbb Z$. The invertible contribution is constant. Thus at order $d\ge1$ only $d=2k$, $q=4k$ in the chosen chirality can contribute. This proves (1), including accidental kernels. For equal unit profiles the root is the $d$th power of the sum of the $d$ labeled strengths. Its multilinear coefficient is $d!$, while the one-variable degree-$d$ coefficient is one.

## 3. Paired minors, mixed positivity and vacuum units

On the matching sector take a set $I$ of $d$ lines and let $E_I$ be the corresponding $2d$ rows. At its indicator strengths, homogeneity and affinity in each line isolate exactly the monomial on $I$. The weight divided by $p_{\rm red}$ is

$$
 \sqrt{\det_{\mathbb C}(E_I^*E_I)}=|\det_{\mathbb C}E_I|,\qquad
 \sum_{\substack{|I|=d\\{\rm line\ sets}}}|\det_{\mathbb C}E_I|
 =\sqrt{\det_{\mathbb C}(E^*E)}=1 .
$$

The last equality evaluates the polynomial at all strengths one. The weight is the modulus of the complex determinant to the first power. Uniformly permuting a sampled set gives the ordered physical positions $X_j$. Each bijection of the insertion labels to the selected lines occurs once in the product expansion, so at fixed links $U$,

$$
 B(f_1,\ldots,f_d)
 =d!\,p_{\rm red}\,\mathbb E\!\left[
      \prod_{j=1}^d f_j(X_j)\ \middle|\ U\right].
$$

This gives the upper bound of (2). For its lower bound, the compression $H_f=E^* f E$ of a real profile is Hermitian and commutes with the paired antiunitary $v\mapsto J\overline v$ on the kernel. Hence for such a matrix $H$,

$$
 HJ=JH^T,\qquad (HJ)^T=-HJ,\qquad
 \left[\frac{\operatorname{Pf}(HJ)}{\operatorname{Pf}(J)}\right]^2
 =\det_{\mathbb C}H .
$$

Continuation from identity through positive definite matrices fixes the root. A quaternionic rank-one positive summand $Y_i^*Y_i$ gives a skew form of complex rank at most two after multiplication by $J$. Its exterior square vanishes, so each independent strength occurs at most once. Resolve any positive semidefinite inputs into such summands. If the total has a null vector, all summands kill it. Otherwise right multiplication of the stacked paired rows by the inverse square root of the total gives an isometry. The preceding minor calculation applies and undoing the congruence multiplies every coefficient by the same positive root determinant of the total. Identifying strengths within each original input preserves nonnegative coefficients. Thus, for $H_{f_j}\ge c_j1$ with $c_j\ge0$, the expansion in $c_j1$ and $H_{f_j}-c_j1$ retains at least the pure identity contribution $d!\prod_{j=1}^d c_j$. This proves the mixed lower bound including singular inputs.

Since $Z_0=\int p_0\,d\mu_\beta>0$ for the original thermal collar, the integrated coefficient of the unit profiles is

$$
 Z(1,\ldots,1)=\frac{d!}{Z_0}
   \int_{\substack{\dim_{\mathbb C}\ker D=2d\\
                   \text{all of chirality }s}}
                   p_{\rm red}\,d\mu_\beta .
$$

There is no division by the vanishing pointwise vacuum. When this integral is positive, the reduced sector probability uses $p_{\rm red}\,d\mu_\beta$ divided by its sector integral. Signed translations conjugate the kernel projection and translate the site strengths. The Haar collar and reduced weight are unchanged. Each integrated marginal is therefore $1/V$ per site. These conclusions give (3) and agree with the two-position source at $d=2$.

## 4. Counts and collisions

For a site set $A$, the operator $H_{\mathbf1_A}$ is a positive contraction with eigenvalues $\lambda_j$ counted once per quaternionic line. At strengths $z$ on $A$ and one elsewhere the root for $z\ge0$ equals

$$
 \mathbb E[z^{n_A}\mid U]=\prod_{j=1}^d(1-\lambda_j+z\lambda_j),
$$

where $n_A$ counts sampled entries in $A$. Both sides continue polynomially. This proves (4), including the deterministic endpoints. The independent Bernoulli representation concerns this one count. Define $\tau=\operatorname{Tr}_{\mathbb C}/2$ and $\mu(A)=\tau H_{\mathbf1_A}/d$. Ordered sampling without replacement gives for $1\le l\le d$

$$
 \begin{aligned}
 \Pr(X_1,\ldots,X_l\in A\mid U)
 &=\binom dl^{-1}[t^l]\,\mathbb E[(1+t)^{n_A}\mid U]\\
 &=\binom dl^{-1}[t^l]\prod_{j=1}^d(1+t\lambda_j)
 \le\mu(A)^l .
 \end{aligned}
$$

For $l\ge2$, averaging two entries increases the numerator by one quarter of their squared difference times the degree-$(l-2)$ elementary symmetric polynomial of the others. Averaging the extreme entries decreases the sum of squared deviations by half their squared difference. It converges to zero since that sum is at most $d$ times the squared range. The limit gives (5), with equality at $l=1$.

The mixed derivative at identity in directions $H_f,H_g$ of the logarithm of the root is $-\tau(H_f H_g)$. Its first derivatives are $\tau H_f,\tau H_g$. The product rule and the $d(d-1)$ ordered pairs yield

$$
 d(d-1)\mathbb E[f(X_1)g(X_2)\mid U]
    =(\tau H_f)(\tau H_g)-\tau(H_fH_g).
$$

For $f,g\ge0$ the last trace is nonnegative by cyclicity and positivity of $H_f^{1/2}H_gH_f^{1/2}$. Use the indicator of each physical site $x$ and its closed torus ball of radius $\rho$. Sum over sites and multiply by $\binom d2$ for a union bound. This gives exactly (6) with factor $d^2/2$, including $\rho=0$ and coincident positions on different color lines. Conversely $n_A\le1+(d-1)\mathbf1_{\{n_A\ge2\}}$ implies

$$
 \Pr\!\left(\min_{i<j}d(X_i,X_j)\le\rho\mid U\right)
 \ge \Pr(n_A\ge2\mid U)\ge\frac{(d\mu(A)-1)_+}{d-1}
$$

when the diameter of $A$ is at most $\rho$. The positive part is the maximum with zero. The product of the two conditional marginals in (6) stays inside the sector integral.

## Scope and remaining estimates

The next estimates are the renormalized magnitude of (3) relative to the original vacuum and the joint spatial law under that same reduced weight. The conditional bounds alone give no cutoff-uniform small-ball estimate after integration. Uniform averaged marginals do not control their conditional products. Continuum bilinear normalization, constancy at separated positions, mixed chiralities, general physical source convergence and the full separated supersymmetry Ward identities remain open.

## Submitted checker

I replayed the committed checker from the repository root with Python 3.13.2 and SymPy 1.14.0. The 2,787 checks cover paired projections at orders two and four. Strict KaTeX parsed 11 displays and 109 inline expressions in the manuscript.

```sh
rev=5fca3f95658c2a8f1e97124bda8eed37971401c4
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_chiral_positions_dec15.md check_overlap_chiral_positions_dec15.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_chiral_positions_dec15.py" | python3 -I -B -
```

```text
5fca3f95658c2a8f1e97124bda8eed37971401c4 a4911e67fa507a56983233095036b4cfeac09ee6 b3da1888b995c2c71798c42c49218e4749b12270
b3da1888b995c2c71798c42c49218e4749b12270 c764783f47d4ae75e0bda23518f7049612dbd39a 922fc36c9d7f77184b94d47245dd294c1da19fea 281d40ab4dde35593bc34c6f43d51da62f5cca1d
A n1/research/overlap_adjoint_20261205/check_overlap_chiral_positions_dec15.py
A n1/research/overlap_adjoint_20261205/overlap_chiral_positions_dec15.md
c480bc750f47d20342d9b38fca2e3aedcc6e1d87
b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b  -
061dd1b8f6294d756ee0bc5e1cfc3c877b6a9b3b
5ee50ed25d8b5f86318035187dc4a18514bb24484f0106cd8fa65d69ea2d8c01  -
{'isometry': 6, 'paired': 6, 'kernel': 6, 'skew': 6, 'other degrees': 177, 'paired minor': 63, 'centered Berezin': 63, 'normalization': 6, 'mean': 240, 'factorial upper': 864, 'count determinant': 480, 'two labels': 240, 'mixed': 126, 'repulsion': 126, 'collision upper': 54, 'collision lower': 270, 'polarization': 18, 'ordered lower': 18, 'ordered upper': 18}
2787 exact checks passed
```

## Independent finite diagnostic

Run the following standalone Python block with `python3 -I -B -` and SymPy 1.14.0. It reuses my Gaussian-integer Pfaffian recursion with a new complementary-minor interface. The cases and comparisons use no submitted routine.

Two sites with three colors each give 24 Grassmann coordinates in the original site, spin, color order. In each of the two chiralities I test pure kernels of complex dimensions $0,4,8,12$, an opposite kernel and two mixed kernels. A nonzero four-spin block uses $(1+tT)^{-1}$ with $t=1,2$, $T^*=-T$, $T^2=-1$, hence contributes $1/(1+t^2)$ to $p_{\rm red}$. A paired unitary mixes the selected chirality. At Boolean strengths a selected line contributes its bare quadratic with sign $-s$. The sign of moving its two coordinates to the front is computed in the original ordering. The subset difference transform recovers all centered coefficients. I also evaluate the complete tilted Pfaffian at non-Boolean strengths for $\varepsilon=0,1/3,1$.

The order-four example tests noncommuting complex paired compressions. Changing the real color frame preserves equal-site compressions. For a profile zero on one line $i$ and one elsewhere, the lower bound uses $1-\tau H_i$ where $H_i$ compresses the individual line. A separate test requires a negative continued value at signed strengths. For the count tests the six lines are grouped three ways on a circle of seven grid steps, embedded in one torus axis. The tests include complex generating functions, every subset of occupied sites, all ordered site pairs, and every integer distance threshold through the diameter. These matrices test finite identities outside the thermal sequence. They are not asserted to arise from gauge links.

```python
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
from math import comb,factorial,lcm,prod
from sympy import I,Matrix,Rational as Q,diag,eye,zeros,expand,kronecker_product as kron

count = Counter()
def test(k,v):
    if not v:
        raise AssertionError(k)
    count[k] += 1

def sq(x):
    return expand(x*x.conjugate())

def pfaffians(B):
    test('skew',B == -B.T)
    a = [t.as_real_imag() for t in B]
    den = lcm(*(int(t.q) for z in a for t in z))
    entries = [[(int(u*den),int(v*den)) for u,v in a[i*B.cols:(i+1)*B.cols]]
               for i in range(B.rows)]
    @lru_cache(None)
    def pf(mask):
        if not mask:
            return 1,0
        j = mask.bit_length()-1
        rest = mask^(1<<j)
        w,sign,re,im = rest,1,0,0
        while w:
            bit = w & -w
            u,v = entries[bit.bit_length()-1][j]
            if u or v:
                x,y = pf(rest^bit)
                re += sign*(u*x-v*y)
                im += sign*(u*y+v*x)
            sign = -sign
            w ^= bit
        return re,im
    def minor(skip=()):
        mask = ((1<<B.rows)-1)-sum(1<<i for i in skip)
        u,v = pf(mask)
        return (u+I*v)/den**(mask.bit_count()//2)
    return minor

J = Matrix([[0,1],[-1,0]])
K = diag(I,-I)
J4 = diag(J,J)
G4 = diag(1,1,-1,-1)
C4 = -J4*G4
G,C,R = [kron(eye(2),M,eye(3)) for M in (G4,C4,J4)]
test('orientation',pfaffians(C)()==1)
T = Matrix.vstack(Matrix.hstack(zeros(2),eye(2)),Matrix.hstack(-eye(2),zeros(2)))
def clean(M):
    return M.applyfunc(expand)

def line(i,s):
    start = 12*(i//3)+(i%3)+(0 if s==1 else 6)
    return [start,start+3]

def rows(H):
    return [2*i+j for i in H for j in (0,1)]

O = Matrix([[1,2,2],[2,1,-2],[2,-2,1]])/3
blocks = diag(J,K,J*K)
W = Matrix.vstack(Matrix.hstack(3*eye(6),4*blocks),
                  Matrix.hstack(-4*blocks.H,3*eye(6)))/5
W = clean(kron(diag(O,O.T),eye(2))*W)
r6 = kron(eye(6),J)
test('paired',clean(W.H*W)==eye(12) and W*r6==r6*W.conjugate())

def order_sign(p):
    q = p+[i for i in range(24) if i not in p]
    return (-1)**sum(i>j for k,i in enumerate(q) for j in q[k+1:])

def experiment(s,z):
    D,F = zeros(24),eye(24)
    p = Q(1)
    for i,v in enumerate(z):
        ind = line(i,1)+line(i,-1)
        if v:
            B = (eye(4)-v*G4)/2
        else:
            t = 1+i%2
            B = (eye(4)+t*T).inv()
            p /= 1+t*t
        for j,k in product(range(4),repeat=2):
            D[ind[j],ind[k]] = B[j,k]
    labels = range(6)
    ind = [j for i in labels for j in line(i,s)]
    for j,k in product(range(12),repeat=2):
        F[ind[j],ind[k]] = W[j,k]
    D = clean(F*D*F.H)
    test('charge',D.T*C==C*D and D.H==G*D*G and D*R==R*D.conjugate())
    test('circle',clean(2*D.H*D)==D+D.H)
    raw = pfaffians(C*D)
    val = []
    for m in range(64):
        ins = [i for i in labels if m>>i&1]
        omit = [j for i in ins for j in line(i,s)]
        val.append(order_sign(omit)*(-s)**len(ins)*raw(omit))
    coeff = val.copy()
    for i in labels:
        for m in range(64):
            if m>>i&1:
                coeff[m] -= coeff[m^(1<<i)]
    cols = [i for i in labels if z[i]==s]
    d = len(cols)
    E = W[:,rows(cols)]
    if d:
        test('zero space',clean(D[:,ind]*E)==zeros(24,2*d))
    for m,b in enumerate(coeff):
        u = [i for i in labels if m>>i&1]
        if -s in z or len(u)!=d:
            test('degree',b==0)
        else:
            det = expand(E[rows(u),:].det(method='domain-ge')) if d else Q(1)
            test('ordered minor',det>=0 and b==p*det)
    test('total',sum(coeff)==(0 if -s in z else p))
    if -s not in z:
        zero = F[:,[ind[j] for j in rows(cols)]]
        pi = clean(zero*zero.H)
        a = [Q(i+2,9) for i in labels]
        source = zeros(24)
        for i,x in enumerate(a):
            for j in line(i,s):
                source[j,j] = x/(1-x)
        for eps in (Q(0),Q(1,3),Q(1)):
            raw_source = pfaffians(clean(C*(D+eps*pi+source)))()*prod(1-x for x in a)
            rhs = sum(c*prod(eps+(1-eps)*a[i] for i in labels if m>>i&1)
                      for m,c in enumerate(coeff))
            test('regularized',raw_source==rhs and (eps==0 or raw_source>0))
    if -s not in z and d:
        law = {tuple(i for i in labels if m>>i&1):r/p for m,r in enumerate(coeff) if r}
        return E,law

for s in (1,-1):
    for d in (0,2,4,6):
        ans = experiment(s,[s]*d+[0]*(6-d))
        if d==4:
            E,law = ans
    experiment(s,[-s]*2+[0]*4)
    experiment(s,[s,-s]+[0]*4)
    experiment(s,[s,s,-s,-s]+[0]*2)

d = 4
indices = range(6)
Jd = kron(eye(d),J)
H = [clean(E[rows([i]),:].H*E[rows([i]),:]) for i in indices]
tau = lambda M: expand(M.trace())/2
test('nonreal',any(h!=h.conjugate() for h in H))
test('noncommuting',any(clean(h*k-k*h)!=zeros(8) for h,k in combinations(H,2)))
def root(v):
    h = sum((x*y for x,y in zip(v,H)),zeros(8))
    return pfaffians(clean(h*Jd))()
def mixed(f):
    result = 0
    for m in range(1<<d):
        v = [sum(f[i][j] for i in range(d) if m>>i&1) for j in indices]
        result += (-1)**(d-m.bit_count())*root(v)
    ordered = sum(p*sum(prod(f[k][i] for k,i in enumerate(t)) for t in permutations(b))
                  for b,p in law.items())
    test('complex polarization',expand(ordered-result)==0)
    return result
test('factorial',mixed([[1]*6]*d)==factorial(d))
test('continuation',any(root([1-2*int(i==j) for i in indices])<0 for j in indices))
for shift in indices:
    f = [[int(i!=(k+shift)%6) for i in indices] for k in range(d)]
    lower = factorial(d)*prod(1-tau(H[(k+shift)%6]) for k in range(d))
    test('compressed lower',0<lower<=mixed(f)<=factorial(d))
    mixed([[(j//3+shift+I)**k for j in indices] for k in range(1,d+1)])
test('singular total',mixed([[1,1,1,0,0,0]]*d)==0)

changed = clean(kron(diag(O,O),eye(2))*E)
for z in (-1,0,I,1,2-I):
    M = diag(*([z]*6+[1]*6))
    test('color frame',clean(changed.H*M*changed)==clean(E.H*M*E))

for site in [(0,0,0,5,5,5),(0,0,1,3,6,6),tuple(indices)]:
    points = sorted(set(site))
    mass = {x:sum((H[i] for i in indices if site[i]==x),zeros(8)) for x in points}
    mu = {x:tau(mass[x])/d for x in points}
    test('site law',sum(mu.values())==1)
    dist = lambda x,y:min(abs(x-y),7-abs(x-y))
    subsets = [a for j in range(len(points)+1) for a in combinations(points,j)]
    for a in subsets:
        h = sum((mass[x] for x in a),zeros(8))
        n = {b:sum(site[i] in a for i in b) for b in law}
        mean = sum(mu[x] for x in a)
        test('first moment',sum(p*n[b] for b,p in law.items())==d*mean)
        for j in range(1,d+1):
            test('factorial bound',sum(p*comb(n[b],j) for b,p in law.items())
                 <=comb(d,j)*mean**j)
        for z in (-1,0,1,I,2-I):
            pgf = expand(sum(p*z**n[b] for b,p in law.items()))
            test('count polynomial',pgf==root([z if x in a else 1 for x in site]))
        test('count square',expand((eye(8)-2*h).det(method='domain-ge'))==
             sum(p*(-1)**n[b] for b,p in law.items())**2)
    for x,y in product(points,repeat=2):
        together = sum(p*sum(site[i]==x and site[j]==y for i,j in permutations(b,2))
                       for b,p in law.items())
        test('two sites',0<=together==d**2*mu[x]*mu[y]-tau(mass[x]*mass[y])
             <=d**2*mu[x]*mu[y])
    for r in range(4):
        prob = sum(p for b,p in law.items()
                   if any(dist(site[i],site[j])<=r for i,j in combinations(b,2)))
        bound = d**2*sum(mu[x]*mu[y] for x,y in product(points,repeat=2)
                         if dist(x,y)<=r)/2
        test('union bound',prob<=bound)
        for a in subsets:
            if all(dist(x,y)<=r for x,y in combinations(a,2)):
                test('diameter bound',max(Q(0),d*sum(mu[x] for x in a)-1)/(d-1)<=prob)
print(dict(count))
print(sum(count.values()),'independent exact checks passed')
```

```text
{'skew': 685, 'orientation': 1, 'paired': 1, 'charge': 14, 'circle': 14, 'ordered minor': 64, 'degree': 832, 'total': 14, 'regularized': 24, 'zero space': 10, 'nonreal': 1, 'noncommuting': 1, 'complex polarization': 14, 'factorial': 1, 'continuation': 1, 'compressed lower': 6, 'singular total': 1, 'color frame': 5, 'site law': 3, 'first moment': 84, 'factorial bound': 336, 'count polynomial': 420, 'count square': 84, 'two sites': 56, 'union bound': 12, 'diameter bound': 156}
2840 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 15 December 2026, Los Angeles.
