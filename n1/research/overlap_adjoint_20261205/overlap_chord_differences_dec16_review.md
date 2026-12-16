# Independent review of cubic differences for the weighted overlap pair

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI review by OpenAI Codex GPT-6 `/root/overlap_review`, 16 December 2026, UTC.

**Accepted (1)–(4) and the two-label comparison at `cfb8126f38f9b5de255e59db5be34639f26ec690`.** No blocking defect found. Both the mesh term and the possible accidental-kernel contribution are required in the stated generality. The interacting uniform bound in tree moments (6) remains open.

I authored neither reviewed file and supplied no part of this proof. I previously reviewed the mixed centered minor, ordered positions, prescribed points, single-site occupation, contact order and terminal distances, and contributed upstream geometric transport and observations in the local spectral law and two-sided counts. This internal technical review covers the two additions at the head and assigns no grade.

## Immutable sources

Input main is the sole parent. Every manuscript pin matches. Each listed project dependency has the same blob at parent and head. Project paths are relative to `n1/research/overlap_adjoint_20261205`. SHA-256 covers raw Git payloads. I verified the [Overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63), [Cliff](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L34-L74) and [Gap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Operator/Gap.lean#L21-L48) donor hashes against the full-operator manifest. No Lean build was run.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main and sole parent | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Reviewed | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |

| Source | Git blob | SHA-256 |
|---|---|---|
| `overlap_chord_differences_dec16.md` | `4b880b08dc092981c91a07ef54db2cf03cd2b74a` | `414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced` |
| `check_overlap_chord_differences_dec16.py` | `1a7ebd2e09ce1635f513bd97c4afdeb378d22af3` | `30a2720f45c1007bff3329c8ee2755a47813e8897b54644e27c8ede625f92a1c` |
| `overlap_tree_moments_dec15.md` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `overlap_centered_minors_dec15.md` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `overlap_chiral_points_dec15.md` | `5c2c9c5bc4d9799a94ebcc4a0486613244929993` | `c7266286fe3fa66f729c326333b5c0380bac468239ef49f9b65a525653cac99d` |
| `chiral_bilinear_separation_law.md` | `8293366e08570ef85a84c8eb35f9a8f85281594c` | `5a289b097a903b395737fb589fbdb269b5972b16143f0a41578d582174fb2a19` |
| `reflected_chiral_powers.md` | `d2bf399dc4abe6e977c17d17dd8ed9c8ea378ed1` | `ef3323fd053089f598916103bf2ce28c0887ca4920bb9b9775830f6e28eac135` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `overlap_contact_order_dec15.md` | `3bd3d50b539c55505c5c7c193ddf363a65a65d8a` | `d3445ccf08d9d37940a1f2e7e4ecb0f206fce846e64f86e6632a89fb7cec0ff5` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` | `345dfe91c4a64d22ae3b56e1e26b9bdd3510d333abc4fbb6771bf09f50c4e1bf` |
| `profile_ordered_terminal_source.md` | `9f78f2452f12f2c231836867c4c2dcbc4851b49d` | `09311a9c67bf28382b464efa55421599345ef5eed351dd15d6f07debfff98c5d` |
| `terminal_paired_visibility.md` | `a6935f243e4caccd35704daf009ba82e8409b710` | `8b10cc697d1edca856e88f2a92959021dd727b7318d571bffe353204dd67fa85` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `separation_moment_physical_source.md` | `a34fe8964a5e2ba9e52cfbdc2a5ccd330cc7bc30` | `bb201ede997ccdd682f030606180195df12a3d9ee483213109ece93dd3ff4ed8` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |

## 1. Mixed lines at a fixed field

Use the adjoint half overlap $D$ at $N=32b$, $b=3^j\ge3$, with periodic links and spatial spin, antiperiodic time, smooth collar $d\mu_\beta$ and the stated compact range of $\beta/\log N$. The charge $C=-\mathrm{spinJ}\,\mathrm{chir}$ has $\operatorname{Pf}(C)=1$ in the prescribed orientation. The exponent is $+\lambda^T CD\lambda/2$. For a line projection $P_i$ the factor is $\lambda^T C P_i\lambda/2-1$. The two ordered labels have distinct chiralities even at $X=Y$, with three independent color choices on each side.

Let $E_\pm$ include the full chiral kernels of quaternionic dimensions $h_\pm$. Since $D^*D=(D+D^*)/2$ and $D$ is normal, its inverse on the complement extended by zero satisfies

$$
 \operatorname{Re}D^+=1-E_+E_+^*-E_-E_-^*,\qquad
 K=D^+-\operatorname{Re}D^+,\qquad K^*=-K .
$$

Here the real part is the Hermitian part. Chirality conjugation takes $D^+$ to $(D^+)^*$, so $K$ reverses chirality. The full block from minus to plus is $K_{+-}$. Let $p_{\rm red}$ be the product of square roots of the nonzero singular values with complex multiplicity. On invertible fields positivity and $\operatorname{Pf}(CD)^2=\det(CD)$ give $\operatorname{Pf}(CD)=p_{\rm red}$.

For one plus line $R_+$ and one minus line $R_-$, centered minors (1) requires $1-h_+=1-h_-\ge0$. For $h_+=h_-=0$ the determinant in that input is the complex determinant of the paired scalar $R_+^* K_{+-} R_-$. In paired bases, for complex entries $z,v$,

$$
 \det_{\mathbb C}\begin{pmatrix}z&v\\-\bar v&\bar z\end{pmatrix}
 =|z|^2+|v|^2
 =\tfrac12\left\|\begin{pmatrix}z&v\\-\bar v&\bar z\end{pmatrix}\right\|_{\rm HS}^2 .
$$

The Hilbert–Schmidt norm here sums squares on complex coordinates. The nine line blocks partition the site block, giving $p_{\rm red}\|K_{+-}(X,Y)\|_{\rm HS}^2/2$.

For $h_+=h_-=1$, swapping the two complex column pairs in centered minors (2) is even. The matrix becomes

$$
 \begin{pmatrix}
 R_+^*E_+&R_+^*K_{+-}R_-\\
 0&-E_-^*R_-
 \end{pmatrix}.
$$

Each diagonal block contributes half its squared Hilbert–Schmidt norm, including a zero projection. The two sums over color lines factor. For either chirality their site contribution is $a_\pm(X)=\operatorname{Tr}_{\mathbb C}[(E_\pm E_\pm^*)(X,X)]/2$ and

$$
 \sum_{X\ {\rm sites}}a_\pm(X)
 =\tfrac12\operatorname{Tr}_{\mathbb C}(E_\pm^*E_\pm)=1 .
$$

Thus the mixed weight on this stratum is $p_{\rm red}a_+(X)a_-(Y)$ and sums to $p_{\rm red}$. The remaining kernel dimensions give zero by selection. This proves (1) with the neutral inverse retained on the invertible locus. The two-label factor from tree moments (1) is $x_b^2/Z_0$ with $x_b=2/(b+1)$ and $Z_0=\int\operatorname{Pf}(CD)\,d\mu_\beta$. There is no ordering factorial, additional site-volume divisor or deletion of coincident opposite lines.

## 2. Dyadic comparison with explicit constants

For integer frequency $k$ the reading $\widehat\mu(k)$ integrates $\cos(2\pi k\cdot(X-Y))$ against the ordered grid measure. With $e_\ell$ the unit vector along axis $\ell$, the bracket in (2) integrates the following identity at angle $\theta=2\pi\,2^j(X-Y)_\ell$,

$$
 (2-2\cos\theta)^3
 =8(1-3\cos\theta+3\cos^2\theta-\cos^3\theta)
 =20-30\cos\theta+12\cos(2\theta)-2\cos(3\theta).
$$

Thus each full bracket is nonnegative for $\mu\ge0$, despite the negative coefficients. Cosine suffices without exchange symmetry. The equality holds modulo the frequency period $N$, including coincidences with frequency zero. At $N=96$, $j=5$ and displacement $1/96$, for example, the third harmonic is constant and the bracket on that atom is $20+15-6-2=27$.

For $d$ the largest shortest coordinate distance and $q_{12}$ the squared chord, the individual chord at distance $v\in[0,1/2]$ satisfies $4v\le2\sin(\pi v)\le2\pi v$. Consequently $4d\le\sqrt{q_{12}}\le4\pi d$. For $t_{12}=\max(N^{-1},\min(1,\sqrt{q_{12}}))$ and $w(t)=t^4(1+\log(1/t))^2$,

$$
 w'(t)=2t^3(1+\log(1/t))(1+2\log(1/t))>0,\qquad 0<t\le1 .
$$

On the diagonal only $w(1/N)$ survives. Otherwise $d\ge1/N$ and $1\le t_{12}/d\le4\pi$. The largest $j_*$ with $2^{j_*}d\le1/2$ lies between $0$ and $J=\lfloor\log_2(N/2)\rfloor$. Then

$$
 \begin{aligned}
 \tfrac14&<2^{j_*}d\le\tfrac12,\qquad 2d\le 2^{-j_*}<4d,\\
 1+\log(1/t_{12})&\le1+\log(1/d)<1+(j_*+2)\log2\le3(1+j_*),\\
 (1+j_*)\log2&\le\log(1/d)
          \le\log(4\pi)+\log(1/t_{12}).
 \end{aligned}
$$

In particular

$$
 \frac{16}{9(4\pi)^4}w(t_{12})
 \le 2^{-4j_*}(1+j_*)^2
 \le\frac{256(1+\log(4\pi))^2}{(\log2)^2}w(t_{12}).
$$

At $j_*$ in a maximizing axis, $2-2\cos\theta\ge2$. Its cube alone gives eight times the middle weight as a lower bound. For the upper bound the sum through $j_*$ over the four axes is at most

$$
 4(2\pi)^6d^6(1+j_*)^2
 \sum_{\substack{0\le j\le j_*\\\mathrm{dyadic\ levels}}}4^j
 \le\frac{(2\pi)^6}{12}\,2^{-4j_*}(1+j_*)^2 .
$$

Above $j_*$ each sixth power is at most $64$. Dividing that part by $2^{-4j_*}(1+j_*)^2$ bounds it by

$$
 256\sum_{\substack{r\ge1\\\mathrm{level\ offsets}}}\frac{(1+r)^2}{16^r}
 =256\left(\frac{1+1/16}{(1-1/16)^3}-1\right)=256\frac{977}{3375}.
$$

Add $w(1/N)\le w(t_{12})$. This proves both directions pointwise. Positivity permits integration with any additional nonnegative weight, for mixed or like chiralities. With two labels the tree has one edge, hence (2) tests precisely the corresponding instance of tree moments (6). If the mesh term were omitted, a diagonal atom of mass $N^4$ would give zero on every bracket but weighted mass $(1+\log N)^2\to\infty$. This is a general positive-measure example.

## 3. Commutators and integration

For $U_{j,\ell}$ the site phase in (3), the complex matrix $T$ has

$$
 ((\operatorname{ad}_{U_{j,\ell}})^3T)(X,Y)
 =\left(e^{2\pi\mathrm i\,2^j X_\ell}-e^{2\pi\mathrm i\,2^j Y_\ell}\right)^3 T(X,Y).
$$

Indeed left and right multiplications commute as operations on the matrix space. The absolute square of the scalar multiplier is $(2-2\cos(2\pi\,2^j(X-Y)_\ell))^3$. Site phases are periodic and commute with the real seam sign. This proves (3) including diagonal blocks, which give zero to each commutator. The calculation uses complex coordinates throughout, so no quaternionic covariance of the phase is needed.

Inserting (1) into the mesh term on invertible fields gives

$$
 \frac{x_b^2}{2 Z_0}\int_{\ker D=0}
      w(1/N)\|K_{+-}\|_{\rm HS}^2 p_{\rm red}\,d\mu_\beta
   =\frac{x_b^2}{2}\mathbb E_0
        \left[w(1/N)\|K_{+-}\|_{\rm HS}^2\right].
$$

The same substitution at each frequency bracket gives the corresponding term of (4) by (3). The vacuum law has full weight on invertible fields since the Pfaffian vanishes on the kernel strata. The remaining contribution is (2) evaluated on the ordered measure with atom

$$
 \frac{x_b^2}{Z_0}\int_{h_+=h_-=1}
      a_+(X)a_-(Y)p_{\rm red}\,d\mu_\beta .
$$

This term is outside $\mathbb E_0$. Its actual gauge mass is left unspecified. At every fixed cutoff the undivided centered coefficients are polynomials of bounded matrix entries. Therefore (1) controls the integrals even near a zero without invoking a bound on the bare inverse. No uniform control of the interacting two-label mass or the higher tree moments follows from this comparison.

## Submitted checker

I ran the following shell block at the repository root with Python 3.13.2. All 19,985 checks passed. The submitted manuscript passed strict KaTeX parsing of eight displays and 67 inline expressions.

```sh
rev=cfb8126f38f9b5de255e59db5be34639f26ec690
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_chord_differences_dec16.md check_overlap_chord_differences_dec16.py
do
    git rev-parse "${rev}:$sub/$f"
    git show "${rev}:$sub/$f" | shasum -a 256
done
git show "${rev}:$sub/check_overlap_chord_differences_dec16.py" | python3 -I -B -
```

```text
cfb8126f38f9b5de255e59db5be34639f26ec690 58d8274762a2f66eed9b69c133cafe5a66e1c734 9cb19ba623008afe624e87358c7712ce1859dd82
9cb19ba623008afe624e87358c7712ce1859dd82 5acee41465353654930f6aa594147471e5031390 663477021a165941173251130af3282fbbb93757 f09dc450fd5b4bbb11179385b6007b544258d1b8
A n1/research/overlap_adjoint_20261205/check_overlap_chord_differences_dec16.py
A n1/research/overlap_adjoint_20261205/overlap_chord_differences_dec16.md
4b880b08dc092981c91a07ef54db2cf03cd2b74a
414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced  -
1a7ebd2e09ce1635f513bd97c4afdeb378d22af3
30a2720f45c1007bff3329c8ee2755a47813e8897b54644e27c8ede625f92a1c  -
{'half trace': 625, 'determinant': 625, 'two lines': 256, 'one each': 25, 'cosines': 1, 'conjugate': 1, 'diagonal': 1, 'ad cubed': 784, 'matrix': 49, 'mesh': 17488, 'lower sum': 65, 'upper sum': 65}
19985 exact checks passed
```

## Independent diagnostic

I ran this block with `python3 -I -B -`, Python 3.13.2 and SymPy 1.14.0. It imports no submitted code. All 53,156 checks passed.

The algebraic models have two site blocks, three color lines per chirality per site and the stated charge orientation. They test the half-overlap circle and symmetries without assuming realizability by an admitted gauge field. On each matched block the four singular values are $1/\sqrt{a}$ for the positive scalar $a$ in the code, giving $1/a$ in the reduced product. For adjacent complex pairs the charge has upper entries $-1,+1$ on plus and minus. Expanding the two centered insertions therefore gives the four complementary Pfaffians in `direct`. This tests the unsquared sign independently of the centered-minor formula.

I compared all 180 line readings and 20 site sums, including the accidental kernel. The two-component test measure assigns weights two and three to the invertible and accidental examples. I kept the mesh coefficient as a formal variable, used exact 24th roots of unity on the allowed grids, including the constant-phase test, and checked the dyadic bounds on every nonzero coordinate distance for six cutoffs.

```python
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
import sympy as sp
from sympy.polys.domains import QQ_I as Q

counts = Counter()
def test(name, ok):
    assert ok, name
    counts[name] += 1

def pf(A):
    value = Q.one
    while A:
        n = len(A)
        p = next((j for j in range(1, n) if A[0][j]), None)
        if p is None:
            return Q.zero
        t = A[0][p]
        value *= (-1)**(p+1)*t
        rest = [j for j in range(1, n) if j != p]
        B = [[Q.zero]*(n-2) for _ in rest]
        row = [A[0][j]/t for j in rest]
        for a, i in enumerate(rest):
            for b in range(a+1, n-2):
                j = rest[b]
                B[a][b] = A[i][j]+row[b]*A[p][i]-row[a]*A[p][j]
                B[b][a] = -B[a][b]
        A = B
    return value

def rotation(n, i, j, a, b, c):
    R = sp.eye(n)
    R[i, i] = R[j, j] = sp.Rational(a, c)
    R[i, j] = -sp.Rational(b, c)
    R[j, i] = -R[i, j]
    return R

kron = sp.kronecker_product
colors = rotation(3, 0, 1, 3, 4, 5)*rotation(3, 0, 2, 5, 12, 13)
plus = kron(rotation(2, 0, 1, 3, 4, 5), colors, sp.eye(2))
minus = kron(rotation(2, 0, 1, 5, 12, 13), colors.T, sp.eye(2))
W = sp.diag(plus, minus)
J = kron(sp.eye(12), sp.Matrix([[0, 1], [-1, 0]]))
chir = sp.diag(sp.eye(12), -sp.eye(12))
C = -J*chir
def expand(A):
    return A.applyfunc(sp.expand)
def hs(A):
    return sp.expand(sum(x*sp.conjugate(x) for x in A))
def slots(j):
    return slice(2*j, 2*j+2)
def site(j):
    return slice(6*j, 6*j+6)

def field(h, k):
    D, K, red = sp.eye(24), sp.zeros(24), sp.Integer(1)
    for start, size in ((0, h), (12, k)):
        for i in range(2*size):
            D[start+i, start+i] = 0
    for j in range(max(h, k), 6):
        u, v = j-2+sp.I, 1+sp.I*(j % 3)
        T = sp.Matrix([[u, v], [-sp.conjugate(v), sp.conjugate(u)]])
        a = 1+hs(T)/2
        i0, i1 = slots(j), slots(6+j)
        K[i0, i1], K[i1, i0] = T, -T.H
        for x, y in product((i0, i1), repeat=2):
            D[x, y] = (D[x, y]-K[x, y])/a
        red /= a
    D, K = [expand(W*A*W.T) for A in (D, K)]
    test("charge", (C*D).T == -C*D and D*J == J*D.conjugate())
    test("chirality", D.H == chir*D*chir and K.H == -K and chir*K*chir == -K)
    test("half circle", expand(2*D.H*D) == D+D.H)
    E, H = plus[:, :2*h], minus[:, :2*k]
    P = sp.diag(E*E.T, H*H.T)
    test("complement", expand(D*(sp.eye(24)-P+K)) == sp.eye(24)-P)
    test("kernel", expand(D*P) == sp.zeros(24) and expand(K*P) == sp.zeros(24))
    A = [[Q.convert(x) for x in row] for row in (C*D).tolist()]
    @cache
    def deleted(*indices):
        keep = [i for i in range(24) if i//2 not in indices]
        return pf([[A[i][j] for j in keep] for i in keep])
    test("vacuum", deleted() == Q.convert(red if not h+k else 0))
    def direct(i, j):
        return deleted()+deleted(i)-deleted(6+j)-deleted(i, 6+j)
    weights = {}
    for x, y in product(range(2), repeat=2):
        weight = Q.zero
        for i, j in product(range(3*x, 3*x+3), range(3*y, 3*y+3)):
            if (h, k) == (0, 0):
                answer = red*hs(K[slots(i), slots(6+j)])/2
            elif (h, k) == (1, 1):
                answer = red*hs(E[slots(i), :])*hs(H[slots(j), :])/4
            else:
                answer = 0
            test("line minors", direct(i, j) == Q.convert(answer))
            weight += direct(i, j)
        answer = 0
        if (h, k) == (0, 0):
            answer = red*hs(K[site(x), site(2+y)])/2
        if (h, k) == (1, 1):
            answer = red*hs(E[site(x), :])*hs(H[site(y), :])/4
        test("site pair", weight == Q.convert(answer))
        weights[x, y] = answer
    if (h, k) == (1, 1):
        test("accidental", sum(weights.values()) == red and weights[0, 0] > 0)
    return red, weights, K[:12, 12:]

test("orientation", pf([[Q.convert(x) for x in row] for row in C.tolist()]) == Q.one)
reg, W0, T = field(0, 0)
acc, W1, _ = field(1, 1)
for state in ((2, 0), (0, 2), (2, 2)):
    field(*state)

@cache
def char(n):
    # Exact 24th roots of unity.
    return sp.expand_complex(sp.exp(sp.pi*sp.I*sp.Rational(n % 24, 12))).expand()

@cache
def phase_test(n):
    z = char(n)
    U = sp.diag(sp.eye(6), z*sp.eye(6))
    A = T
    for _ in range(3):
        A = expand(U*A-A*U)
    c = sp.expand(20-30*sp.re(z)+12*sp.re(char(2*n))-2*sp.re(char(3*n)))
    test("cosine", sp.expand(c-hs(sp.Matrix([1-z]))**3) == 0)
    test("matrix", sp.expand(hs(A)/2-c*(W0[0, 1]+W0[1, 0])/reg) == 0)
    return c, hs(A)

for n in range(24):
    phase_test(n)
mesh = sp.symbols("mesh", positive=True)
for b in (3, 9, 27):
    N = 32*b
    xb = sp.Rational(2, b+1)
    Z0 = 2*reg
    mu = {ij: xb**2*(2*W0[ij]+3*W1[ij])/Z0 for ij in W0}
    @cache
    def cosine(n):
        return sum(w*sp.re(char(n*(x-y))) for (x, y), w in mu.items())
    for offsets in ((0, 0, 0, 0), (3, 4, 8, 12), (23, 0, 2, 1), (7, 11, 13, 17)):
        reading = mesh*cosine(0)
        inverse = mesh*hs(T)
        residue = mesh*acc
        for j in range((N//2).bit_length()):
            price = sp.Rational((1+j)**2, 16**j)
            for l in offsets:
                n = l*2**j
                delta = 20*cosine(0)-30*cosine(n)+12*cosine(2*n)-2*cosine(3*n)
                c, ad = phase_test(n % 24)
                test("axis", sp.expand(delta-c*(mu[0, 1]+mu[1, 0])) == 0)
                reading += price*delta
                inverse += price*ad
                residue += price*c*(W1[0, 1]+W1[1, 0])
        test("physical factors", sp.expand(reading-xb**2*(inverse/2+3*residue/Z0)) == 0)
        test("mesh", reading.expand().coeff(mesh) == sum(mu.values()))

for b in (3, 9, 27, 81, 243, 729):
    N = 32*b
    J = (N//2).bit_length()-1
    hits = [0]*(N//2+1)
    for r in range(J+1):
        f = 2**r
        tail = sum(F((1+j)**2, 16**j) for j in range(r+1, J+1))
        base = F((1+r)**2, 16**r)
        test("tail", tail <= F(977, 3375)*base)
        for a in range(N//(4*f)+1, N//(2*f)+1):
            hits[a] += 1
            d = F(a, N)
            test("quarter arc", F(1, 4) < f*d <= F(1, 2))
            test("chord power", 16*d**4 <= F(1, f**4) < 256*d**4)
            low = 4*d**6*sum((1+j)**2*4**j for j in range(r+1))
            test("low levels", low <= base/12)
    test("unique shell", hits[0] == 0 and set(hits[1:]) == {1})
test("alias", char(24) == 1 and phase_test(8)[0] == 27)
test("diagonal", phase_test(0) == (0, 0) and W1[0, 0] > 0)
print(dict(counts))
print(sum(counts.values()), "independent checks passed")
```

```text
{'orientation': 1, 'charge': 5, 'chirality': 5, 'half circle': 5, 'complement': 5, 'kernel': 5, 'vacuum': 5, 'line minors': 180, 'site pair': 20, 'accidental': 1, 'cosine': 24, 'matrix': 24, 'axis': 368, 'physical factors': 12, 'mesh': 12, 'tail': 60, 'quarter arc': 17472, 'chord power': 17472, 'low levels': 17472, 'unique shell': 6, 'alias': 1, 'diagonal': 1}
53156 independent checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 16 December 2026, UTC.
