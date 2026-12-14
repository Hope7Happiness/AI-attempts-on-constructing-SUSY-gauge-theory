# Independent technical review of the full overlap contact norm and terminal occupation variance

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(5) for the full contact, at every stated width and rank.** The variance counts occupied terminal lines at fixed links under the positive tilt. The proof keeps the order of supremum and gauge integration. The size of the positive integral in massless vacuum units remains open.

I wrote neither reviewed file. My prior reviews include joint complex contact, mixed normalization, calibrated samples, exterior marks and mark covariance. I also contributed geometric transport in separate spectral count work. Here I independently checked the phase extension, the forward tilt, the complex determinant, the constants and the integrated tests.

## Immutable inputs

The reviewed commit adds exactly the first two files. Project paths are relative to `n1/research/overlap_adjoint_20261205`. The other project files agree byte for byte with the sole parent and input main. The last four rows are local donor sources checked against the project manifest for [the November revision](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0). SHA-256 uses the raw Git object payload without its type and length header.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `dce5cbed193068201e59df987be8b00d3a56507c` | `e7a944bb0a8442289c8db8c1e3c3efb286674daa` | `78021ae2f5477048abe27099ec5a75a21bf22d0cc1ec1b3217481f110ed19b1e` | `71544cf30f0b53da0a2550370811909b377b2892318c592a8ce073753fcdd921` |
| Sole parent | `4fbdfe8eb0fd211bc043f1b3a93d528edd063d0f` | `acf5acca1b96814f6cf425138361b9a92ca5924e` | `0841a024406851ad25e77ac9ec19fc158f427fd1e04cad24faf5f2c49bd01d0f` | `d0e254ad448175239028e8977c26a2a18b08c4515c25ac238dd8d09d9a604003` |
| Reviewed | `0820163981ed47b9d822bbc157556993d12e0173` | `1f2678d815b95c038775f29d214346c254481284` | `f32a60f23d33fad72345b54863f1589a73dd4ab7479eb8247360c9f14a8fd848` | `b819010281824f6c96ab027d8e2725dbd497c5d56697d71436ecfa63565fad17` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_contact_variance_dec14.md` | `02255d31bbdf04f6cdfe748f6b1b68e753add25a` | `47bd2bf540c226d229c39af0f5db197829c2659263f526b326ceab6f47747f01` |
| `check_overlap_contact_variance_dec14.py` | `c541958243d26c03bc69276d525cd81990df359c` | `66154f0dea485501724ff26bfbf8bed4e02203fccb604fc2707f43bad57343c5` |
| `overlap_joint_complex_contact_dec14.md` | `3747304b6640e4e8f13cf361193d6b7e5b6367ec` | `47a29cf0e33a22f5c04ff13cfdc6ea6b71b0eba78d7f9dd01e85295e9fe77e9d` |
| `chiral_occupation_source_integral.md` | `dee919763e5ed617ab148b797c2ae71b0ec7711c` | `325488ab1dd0d24a08da6d3f9e08f562961e9773138f9fc70de848f292681c6c` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |
| `YM/CF/Operator/Series.lean` | `1b15fc0b5224a50fdef22230ab250d9506651ff4` | `06f25891747d0a9b30de8b0bb73bb784c199347e32d870ec3ba0e4ba626f2703` |

## Source and phase checks

The November `Cliff.lean` spin intertwiner with conjugation squares to $-1$ and preserves chirality. Real adjoint transports, real temporal signs and the real site and color completion with spin identity preserve the paired frame. The project’s full-operator audit supplies the temporal-only seam extension. Equal signs on the two paths around a plaquette preserve the commutator estimate. The collar gives the adjoint cap $2/120=1/60$, hence `Gap.lean` gives $H^2\ge(1-30/60)1=1/2$ in operator order and $\|H\|\le13$. These satisfy `Series.lean`’s safety hypotheses for the Hermitian Wilson kernel $H$. With $P_+$ the positive chirality projection and $\Pi$ the positive Wilson projection, `Overlap.lean` gives

$$
 D=\tfrac12(1+\mathrm{chir}\,\operatorname{sign}H)
   =P_+\Pi+(1-P_+)(1-\Pi).
$$

I checked the four source files locally. I used the project audit for the seam, with no remote verification or Lean build. The donor input is the full operator and spin algebra. The adjoint Majorana orientation, occupation law, tilted determinant and contact estimates are project calculations.

Use the pinned joint complex contact (1) for the Hilbert coefficient norm, the positive exponent, division by $\operatorname{Pf}(-C)$ for charge $C$, and the whole contact including the mixed block. It gives $\|F\|_1/\|G\|_1=|p(M)|$ even at a zero of the massless vacuum. In occupation (1) let $S_+$ be the reference positive lines, $m$ the quaternionic rank of $\Pi$ and $n_i$ the occupied indicators. Each supported monomial obeys

$$
 \#\{\text{empty positive}\}-\#\{\text{occupied negative}\}
 =|S_+|-m.
$$

The positive rotation $(1+is)/\sqrt{1+s^2}$ and its conjugate on negative lines give the same unimodular factor to every term at that field. No equality of ranks or index divisibility enters. At $t=0$ the positive mass becomes $(1+is)s/[(1+is)\sqrt{1+s^2}]=m_s$.

For $x=2/(b+1)$ and the squared denominator $D_t$ of the source function $\ell_s$, direct multiplication gives

$$
 \begin{aligned}
 D_t&=1+s^2+2sxt+[1+s^2(1-x)^2]t^2,\\
 D_t\operatorname{Re}\ell_s(t)&=s+xt+s(1-x)^2t^2,\\
 -D_t\operatorname{Im}\ell_s(t)&=s^2+2sxt+[x+s^2(1-x)^2]t^2,\\
 D_t(1-|\ell_s(t)|^2)&=1+(1-x^2)t^2.
 \end{aligned}
$$

Thus $0<m_s<x\le|\ell_s(\infty)|\le y\le1$ for $0<s\le x/8$. At $x=1$ the maximum $y=1$ is achieved only in the compactified limit. For $x<1$, the derivative of $|\ell_s|^2$ has the sign of

$$
 sx+[x^2-2s^2x(1-x)]t-sx(1-x^2)t^2.
$$

There is exactly one positive root. In particular the maximizing test is independent of the links. By complex contact (3), $|\ell_s-\ell_0|\le s$ and $y^2\le x^2+2s^2$. For the rotated ratio $z$ in (3),

$$
 0\le\operatorname{Re}z
 \le\frac{xt/(1+t^2)+s+s|\ell_s|}{\sqrt{1+s^2}\,y}
 \le \frac12+\frac{2s}{x}\le\frac34,\qquad |z|\le1.
$$

On every monomial, at most $R$ tested lines are mismatched. With $P=Q^TQ$ from the tested coisometry and $V=N^4$,

$$
 \begin{aligned}
 1\le\frac{p^*}{p(xP+m_s(1-P))}
 &\le(y/x)^R\le(1+2s^2/x^2)^{R/2}\le e^{R(s/x)^2},\\
 R(s/x)^2&\le \frac{6V}{b^4}\frac{(b+1)^2s^2}{4}
 \le\frac{6Vs^2}{b^2}.
 \end{aligned}
$$

These are exactly (2). Both denominators are positive since every mismatch product is positive and occupation (1) has total mass one.

For each terminal line independently, the two unit endpoints of the vertical chord through $z_i$ are $\operatorname{Re}z_i\pm i\sqrt{1-(\operatorname{Re}z_i)^2}$. The weight of the upper endpoint is

$$
 \frac12\left(1+\frac{\operatorname{Im}z_i}
                         {\sqrt{1-(\operatorname{Re}z_i)^2}}\right)\in[0,1].
$$

A positive line enters only through $z_i^{1-n_i}$, a negative one only through $\overline z_i^{n_i}$. Therefore the marked expectation is the corresponding convex average of endpoint expectations, before taking absolute values. For unit phases each positive factor equals $z_i\overline z_i^{n_i}$. Removing the product of the constant phases leaves the absolute value of the occupation characteristic function. Only the upper estimate enlarges the phase domain. The common maximizer already has unit modulus.

## Forward tilt and determinant

As in mark covariance §3 take $W$ an isometry onto the positive Wilson space. Give line $i$ the mass $m_i=y$ on the tested set $T$, $m_i=m_s$ elsewhere. The diagonal $L$ has entries $m_i^{-1/2}$ on positive lines and $m_i^{1/2}$ on negative lines. Write $\det_{\mathrm M}$ for the positive square root of the complex determinant of a nonnegative quaternionic Hermitian matrix. In this calculation alone, $S$ denotes an occupation set of size $m$. For the isometry $W'=LW(W^\dagger L^2W)^{-1/2}$, its full row restriction to $S$ satisfies

$$
 \begin{aligned}
 \det_{\mathrm M}(W'_S (W'_S)^\dagger)
 &=|\det_{\mathbb C} W'_S|
  =\frac{\det_{\mathrm M}(W_S W_S^\dagger)}
        {\det_{\mathrm M}(W^\dagger L^2W)}
          \prod_{i\in S}L_i^2,\\
 p^*&=\left(\prod_{i\in S_+}m_i\right)\det_{\mathrm M}(W^\dagger L^2W).
 \end{aligned}
$$

Here $L_i$ is the common scale on both complex coordinates. The second equality for the normalization follows by summing the first formula after multiplying by the positive reference product. The denominator is invertible for every positive profile, even at a deficient vacuum minor. This derivation of the tilted projection $\Pi'=W'W'^\dagger$ applies to any subset of paired rows, extending the marking argument beyond its fixed final grid.

Return to $S$ for the pointwise supremum. For $K=P\Pi'P|_{\operatorname{ran}P}$ and $Z$ diagonal with $\overline z_i$ on both complex coordinates of line $i$, square occupation (1) first with independent real nonnegative entries in place of $\overline z_i$. Both sides are polynomials in those entries. Continue to complex values and remove the identity rows outside $T$ to obtain

$$
 \left(\mathbb E\prod_{i\in T}\overline z_i^{n_i}\right)^2
     =\det_{\mathbb C}(1-K+ZK).
$$

The left side is the complex square. For a common argument the generating polynomial is the product of $1-\lambda_i+\lambda_i\overline z$ over the quaternionic eigenlines of $K$, since the square matches and the value at one fixes the sign. Thus $0\le\lambda_i\le1$ are the Bernoulli parameters. With $v_i=\lambda_i(1-\lambda_i)$, idempotence gives (4) directly,

$$
 \sigma^2=\sum_{i\ {\rm terminal\ eigenlines}}v_i
 =\tfrac12\operatorname{Tr}_{\mathbb C}(K-K^2)
 =\tfrac12\|P\Pi'(1-P)\|_{\rm HS}^2 .
$$

The squared Hilbert–Schmidt norm is the complex trace of the adjoint times the block. The factor $1/2$ counts each quaternionic eigenline once. Deterministic eigenvalues zero and one contribute zero.

For the common maximizing unit phase,

$$
 \begin{aligned}
 \log\frac{J}{p^*}
 &=\frac12\sum_{i\ {\rm terminal\ eigenlines}}
        \log[1-2(1-\operatorname{Re}z)v_i]\\
 &\ge\frac12\sum_{i\ {\rm terminal\ eigenlines}}\log(1-2v_i)
 \ge -2\log(2)\,\sigma^2 .
 \end{aligned}
$$

The chord of $\tfrac12\log(1-2v)$ from $v=0$ to $1/4$ has slope $-2\log2$. For independent endpoint phases, $Z$ is unitary and $(Z+Z^\dagger)/2\le3/4$ in operator order. For any unit eigenvector of $K$ the squared norm of its image under $1-K+ZK$ is bounded by

$$
 (1-\lambda_i)^2+\lambda_i^2+\tfrac32 v_i=1-\tfrac12v_i .
$$

Hadamard in an orthonormal eigenbasis, with two complex columns per quaternionic eigenline, gives

$$
 \left|\mathbb E\prod_{i\in T}\overline z_i^{n_i}\right|
 \le\prod_{i\ {\rm terminal\ eigenlines}}\sqrt{1-v_i/2}
 \le e^{-\sigma^2/4}.
$$

No commutation of $K$ with $Z$ is used. The convex average retains the upper bound for each physical test. This proves (1), including $J\le S$ by continuity at infinity.

## Integration

Normalize $p^*d\mu_\beta$ to the probability for this paragraph. The smooth collar has positive finite mass and $0<p^*\le1$. Ordered frame completion is measurable. At fixed cutoff all entries $\ell_s(t)$ are continuous on the compactified intervals. The pointwise supremum equals that over a countable dense set of finite weights. Every physical norm ratio is bounded by $p^*$, so dominated convergence admits the field-independent common limiting test in $\mathcal W$. The supremum after integration is bounded by the integral of the pointwise supremum.

With $8\log 2>1$, Jensen and (1) give

$$
 \mathcal S^{8\log2}
 \le\mathbb E[(S/p^*)^{8\log2}]
 \le \mathbb E[e^{-2\log(2)\sigma^2}]
 \le\mathcal J\le\mathcal W\le\mathcal S
 \le\mathbb E[e^{-\sigma^2/4}]\le1 .
$$

For each finite threshold $L>0$,

$$
 \begin{aligned}
 \mathcal J &\ge e^{-2\log(2)L}\Pr(\sigma^2\le L),\\
 \mathcal S &\le\Pr(\sigma^2\le L)+e^{-L/4},\\
 1-\mathcal S &\ge(1-e^{-L/4})\Pr(\sigma^2>L),\\
 1-\mathcal J &\le1-e^{-2\log(2)L}+\Pr(\sigma^2>L).
 \end{aligned}
$$

The first two bounds give the criterion for a positive lower bound and the criterion for convergence to zero. The last two give the criterion for convergence to one. For bounded $Vs^2$ and $b\to\infty$, (2) gives the same factor between $1$ and $e^{6Vs^2/b^2}$ for the integrated positive masses. The variance still uses $y$. These statements require the conditional variance at each field and the gauge probability tilted by $p^*$. They give no lower estimate on the massless vacuum relative to the positive integral.

## Reproduction

Run in the project repository with Python 3.13.2 and SymPy 1.14.0. I also parsed all 10 displayed and 86 inline formulas in the submitted manuscript with strict KaTeX 0.16.21.

```sh
rev=0820163981ed47b9d822bbc157556993d12e0173
sub=n1/research/overlap_adjoint_20261205
base=dce5cbed193068201e59df987be8b00d3a56507c
git show -s --format='%H %T %P' "$rev" "$rev^" "$base"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_contact_variance_dec14.md check_overlap_contact_variance_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_contact_variance_dec14.py" | python3 -I -B -
```

```text
0820163981ed47b9d822bbc157556993d12e0173 1f2678d815b95c038775f29d214346c254481284 4fbdfe8eb0fd211bc043f1b3a93d528edd063d0f
4fbdfe8eb0fd211bc043f1b3a93d528edd063d0f acf5acca1b96814f6cf425138361b9a92ca5924e dce5cbed193068201e59df987be8b00d3a56507c
dce5cbed193068201e59df987be8b00d3a56507c e7a944bb0a8442289c8db8c1e3c3efb286674daa 9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4 62382d1ed1054c889f39468c44ad5ae1071cc76b
A n1/research/overlap_adjoint_20261205/check_overlap_contact_variance_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_contact_variance_dec14.md
02255d31bbdf04f6cdfe748f6b1b68e753add25a
47bd2bf540c226d229c39af0f5db197829c2659263f526b326ceab6f47747f01  -
c541958243d26c03bc69276d525cd81990df359c
66154f0dea485501724ff26bfbf8bed4e02203fccb604fc2707f43bad57343c5  -
Overlap contact variance: 15,188 exact checks passed
```

## Independent exact diagnostic

Run the following block with `python3 -I -B -`. The scalar tests use a quadratic form for the maximum of $|\ell_s|^2/(1-|\ell_s|^2)$ at $x<1$. The matrix tests start with rectangular quaternionic frames before normalization and tilt the occupation probabilities and Gram matrix separately. They compute the projection in the similar coordinates $L\Pi'L^{-1}$ and undo that similarity on the terminal compression. The determinant comparisons use fourth powers of absolute values. The extra terminal mass $9/16$ tests the row scalings algebraically.

For $x=1$, $s=17/144$, $m_s=17/145$, the finite list of common tests uses $t=\infty,3,1,0$. The two sparse models have equal probability after the positive tilt. At infinity the two ratios are $1$ and less than $3/4$. At $3$ they exceed $19/20$ and $4/5$, respectively. Their maximizing choices on the list are disjoint. The labels `J`, `W_menu` and `S_menu` denote the integrated common maximizer of $|\ell_s|$, the best common test on the list and the integrated fieldwise maximum on the list. These synthetic matrices test the algebra and the distinction between the two optimization orders. They make no claim about the distribution of physical links.

```python
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod
from sympy.polys.domains import QQ_I as C
from sympy.polys.matrices import DomainMatrix as M

checks = 0
def test(ok):
    global checks
    if not ok:
        raise AssertionError
    checks += 1

def bar(z):
    return C(z.x, -z.y)

def norm2(z):
    return Q(str((z*bar(z)).x))

def real(z):
    test(z.y == 0)
    return Q(str(z.x))

# For x < 1, |ell|^2 = H/(1+H) for
# H = (a+2*q*t+c*t^2)/(1+e*t^2). Test the maximum by PSD.
for j, d in product(range(1, 11), (8, 11, 29, 121)):
    x = Q(2, 1+3**j)
    s = x/d
    a, q, c, e = s*s, s*x, x*x+s*s*(1-x)**2, 1-x*x
    u = x*x+2*s*s
    h = u/(1-u)
    test(c/(c+e) >= x*x and h > a and e*h > c)
    test((h-a)*(e*h-c) > q*q)
    for t in (0, s, Q(1,3), 1, 2/x, 1/s, 1/s**2):
        w = C(s+x*t, s*(1-x)*t)/C(1-s*(1-x)*t, s+t)
        H = (a+2*q*t+c*t*t)/(1+e*t*t)
        test(norm2(w) == H/(1+H) <= u)
        re = Q(str((C(1,s)*w).x))
        test(re >= 0 and 16*re*re <= 9*x*x*(1+s*s))

def mat(rows):
    return M(rows, (len(rows), len(rows[0])), C)

def adj(A):
    return mat([[bar(z) for z in col] for col in zip(*A.to_list())])

def diag(values):
    return mat([[z if i == j else C(0) for j in range(len(values))]
                for i,z in enumerate(values)])

def tr(A):
    return real(sum(row[i] for i,row in enumerate(A.to_list())))

def mul(values):
    return prod(values, start=C(1))

# b=1, y=1. The full rotation and complementary mass are rational.
s, m, rot = Q(17,144), Q(17,145), C(Q(144,145),Q(17,145))
menu = [C(0,-1)] + [C(s+t)/C(1,s+t) for t in (3,1,0)]
test(norm2(rot)==1 and rot*menu[-1]==C(m))
T = set(range(4))
positive = set(range(0,8,2))
I = diag([C(1)]*8)

def graph(r,kind):
    # Two sparse tests and two dense quaternionic graphs.
    rows = []
    for i in range(8):
        lo, hi = [], []
        for j in range(r):
            if kind < 2:
                a = C(int((j==1 and i==2) or (j==0 and i==0 and kind==1)))
                a += C(Q(1,3) if j==0 and i==4 else 0)
                b = C(0)
            elif i < r:
                a, b = C(int(i==j)), C(0)
            else:
                a = C(i-2*j, (i*j+1)%7-3)
                b = C((i+j)%5-2, 2*i+j-5)
            lo.extend((a,b))
            hi.extend((-bar(b),bar(a)))
        rows.extend((lo,hi))
    return mat(rows)

def model(r,kind,tau=Q(1)):
    masses = [tau**2 if i in T else m for i in range(8)]
    d = [a**(-1 if i in positive else 1) for i,a in enumerate(masses)]
    D = diag([C(q) for q in d for _ in (0,1)])
    L = diag([C(tau**(-1 if i in positive else 1)) for i in range(4) for _ in (0,1)])
    B = graph(r,kind)
    bare = {}
    for S in combinations(range(8),r):
        sub = B.extract([2*i+j for i in S for j in (0,1)], range(2*r))
        val = real(sub.det())
        test(val >= 0)
        if val:
            bare[frozenset(S)] = val
    test(sum(bare.values())**2 == real((adj(B)*B).det()))
    mass = {S:p*prod(masses[i] for i in S^positive) for S,p in bare.items()}
    total = sum(mass.values())
    law = {S:p/total for S,p in mass.items()}
    G = adj(B)*D*B
    test(total > 0 and total**2 == real(G.det())*prod(masses[i]**2 for i in positive))
    # Direct forward tilt in the similar coordinates L Pi' L^{-1}.
    A = D*B*G.inv()*adj(B)
    test(A*A == A and A*D == D*adj(A))
    for S,p in law.items():
        rows = [2*i+j for i in S for j in (0,1)]
        test(real(A.extract(rows,rows).det()) == p*p)
    K = L.inv()*A.extract(range(8),range(8))*L
    test(K == adj(K))
    V = K-K*K
    test(L*V == A.extract(range(8),range(8,16))*A.extract(range(8,16),range(8))*L)
    mean,second = [sum(p*len(S&T)**k for S,p in law.items()) for k in (1,2)]
    test(mean == tr(K)/2 and second-mean**2 == tr(V)/2)
    test((mean == int(mean) and tr(V)==0) == (kind==0))
    cap = real((I-V*C(Q(1,2))).det())
    def marked(z):
        return sum(C(p)*mul(z[i] if i in positive else bar(z[i])
                            for i in (S^positive)&T) for S,p in law.items())
    def characteristic(z):
        Z = diag([bar(v) for v in z for _ in (0,1)])
        phi = sum(C(p)*mul(bar(z[i]) for i in S&T) for S,p in law.items())
        test(phi**2 == (I-K+Z*K).det())
        if kind >= 2 and len(set(z)) == 4:
            test(Z*K != K*Z)
        if all(norm2(v)==1 for v in z):
            test(marked(z) == z[0]*z[2]*phi)
            test(norm2(phi)**2 <= cap)
            if len(set(z)) == 1:
                c = Q(str(z[0].x))
                test(norm2(phi)**2 == real((I-V*C(2*(1-c))).det()))
                test(norm2(phi)**2 >= real((I-V*C(2)).det()))
    ends = [C(0,1),C(Q(3,5),Q(4,5)),C(Q(5,13),Q(12,13)),C(Q(7,25),Q(24,25))]
    mix = [Q(i,7) for i in (1,2,4,6)]
    inside = [C(q)*v+C(1-q)*bar(v) for q,v in zip(mix,ends)]
    average = C(0)
    for bits in product((0,1),repeat=4):
        z = [v if u else bar(v) for u,v in zip(bits,ends)]
        characteristic(z)
        weight = prod(q if u else 1-q for q,u in zip(mix,bits))
        average += C(weight)*marked(z)
    test(average == marked(inside) and norm2(average)**2 <= cap)
    characteristic(inside)
    characteristic([C(0,1)]*4)
    if tau != 1:
        return
    values = []
    for w in menu:
        z = [rot*w]*4
        unrotated = [w]*4 + [menu[-1]]*4
        original = sum(C(p)*mul(unrotated[i] if i in positive else bar(unrotated[i])
                       for i in S^positive) for S,p in bare.items())
        test(original*rot**(4-r) == C(total)*marked(z))
        characteristic(z)
        values.append(norm2(marked(z)))
    test(all(v**2 <= cap for v in values))
    return values

forced, mixed, _, _ = [model(r,k) for k,r in enumerate((2,2,2,4))]
for k in (2,3):
    model(2*k-2,k,Q(3,4))
# Equal field probabilities after the p* tilt. Menu begins at infinity.
test(forced[0]==1 and mixed[0]<Q(3,4)**2)
test(forced[1]>Q(19,20)**2 and mixed[1]>Q(4,5)**2)
test(all(v<forced[0] for v in forced[1:]) and mixed[1]>mixed[0])
print(f"Forward tilt and phase checks: {checks:,} passed")
print("Equal tilted mixture on the four common tests: J < 7/8 < W_menu < S_menu")
```

```text
Forward tilt and phase checks: 2,089 passed
Equal tilted mixture on the four common tests: J < 7/8 < W_menu < S_menu
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
