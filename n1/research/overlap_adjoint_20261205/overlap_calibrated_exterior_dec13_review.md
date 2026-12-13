# Independent technical review of the calibrated overlap exterior

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Li Botao, human operator. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5), the disk application and the corrected checker. No correction required.** I previously reviewed massless exterior, pair partition, threshold erasure, rectangle moments, logarithmic cost, exterior marks and related results. I authored upstream geometric transport and contributed the loss observation credited in local spectral law §3. I independently checked the present application and the original failed assertion.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4d413d93ca41d08c62a32c84c171d4df2f80897e` | `9f77280ff27b92d54daa2fea7cfdf5cc1a3590d7` |
| Reviewed parent | `f5795a547b7aa83ab7f705a2f6294c22f5bea4c5` | `ef01032ba8493e334f281c8b4e545b2425f55a6e` |
| Reviewed commit | `5205b35e82c27347ffb288e5e3e6cc571c37a4e8` | `67bc5c1340e4c6f51856032d771b47233d4761ca` |

Only these two files were added under `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_calibrated_exterior_dec13.md` | `0995b475999c7faa26da00d58d04d410007c9787` | `89e8ebdf9e05d494272154de51580e6d3ce3e66d6b180e0bf1ea190d6671001a` |
| `check_overlap_calibrated_exterior_dec13.py` | `9ff9687cb404703459c53cca518267443b79c964` | `2b235106d10c36e959d5b2a8e05250d03f804e31eaf5d4b4ce13dc842a15b6ff` |

| Supplier relative to that directory | Git blob | SHA-256 |
|---|---|---|
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `overlap_massless_exterior_dec13.md` | `7ea31675f758fb8adeeb19253ff631513f9a35c9` | `44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910` |
| `overlap_pair_partition_dec13.md` | `2289dc7f1c052849b0e8b680d030582a076f6a45` | `493739d320051f871ebc7efa1945012d10b404273ac2d932980dfd90c41d4699` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_same_degree_disk_dec13.md` | `f2af630b58e2d99c86614216eb8dd23cd2be66ab` | `1eb5aa051892e90e26f9f790035915be6231977a096ca0055bae34139b807fb3` |
| `overlap_fixed_degree_dec13.md` | `385d87a1586e3661f588f5f1f63d8d722995d220` | `aca1cc5a30f6826d7a3b8ee857dc0746c557a970ba5d1e7c321a4d3673fc469c` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` | `e306b92933d7cbd8c7bc1cef1bbb40a953bd6531b35c9a81a0084f001ed5dcb5` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |
| `overlap_spread_exterior_dec13.md` | `91a0515ce69ca5dcd91d6e96d913c84edc490992` | `e0e7ad9a3361cf718872b9dd499e410ecd53752e89feeed6b15a6792e746819c` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |

| Prior contribution relative to that directory | Git blob | SHA-256 |
|---|---|---|
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |

All six manuscript supplier pins agree. All listed suppliers agree with the reviewed parent. KaTeX 0.16.21 parsed the manuscript's 15 displayed and 109 inline expressions in strict mode.

## Calibration and degree

Keep $N=32b$, $b=3^i$, $V=N^4$, $\beta/\log N$ in a compact positive interval, original smooth gauge weight $d\mu_\beta$, periodic links and spatial spin, antiperiodic time. Spectral mass §2 and logarithmic cost §1 give the physical Pfaffian $p_m=\prod_{i\ \mathrm{quartets}}[v_i+m^2(1-v_i)]$ of the thermal half overlap at squared singular values $v_i$. For $Z_m=\int p_m\,d\mu_\beta$, the logarithmic mass derivative of $\log Z_m$ equals the mean degree $2\mathbb E J$ at that mass, with $J$ the number of marked quartets. Its derivative in $\log m$ equals the variance of $2J$, positive by $Z_0>0$ and the intermediate band.

The fieldwise derivative in $m^2$ of $\log p_m$ is at least $3V/256$ for $0<m\le1$ by massive vacuum bulk. The mean degree vanishes at zero and eventually exceeds one at $x_b=2/(b+1)$. At the unique solution $m_0$ of calibrated sea (1),

$$
 \mathbb E J=\tfrac12,\quad
 Vm_0^2\le128/3,\quad
 \Pr(J=0)=Z_0/Z_{m_0}\ge1/2,\quad
 w^4=\frac{m_0^2}{1-m_0^2},\quad Vw^4\le C.
$$

Expectations henceforth use the calibrated sea and its conditional marks. Keep the independent doubled tags of massless exterior and the auxiliary division by $\operatorname{Pf}(-C)$ for charge $C$. Scaling every tag of $\Phi$ by $\sqrt y$ at $y\ge0$ gives the degree polynomial directly from the skew pairs of exterior marks §2,

$$
 \sum_{d\ \mathrm{degrees}} y^d\|[\Phi]_d\|_1^2
 =(1+w^4 y^2)^{6V}\prod_{i\ \mathrm{quartets}}(v_i+w^4 y^2)^2 .
$$

This finite identity extends to singular fields by pair partition §4. Each zero quartet forces degree four. At $y=1$ the norm is $(1-m_0^2)^{-6V}p_{m_0}$, and the prefactor is at most $e^{6Vw^4}$. Thus weighting by the norm and normalizing gives precisely the calibrated sea. Each physical pair has occupancy

$$
 \frac{w^4}{v_i+w^4}
 =m_0^2+(1-m_0^2)\frac{m_0^2(1-v_i)}{v_i+m_0^2(1-v_i)} .
$$

Differentiate in $y$ at one and divide by the squared norm. The $6V$ auxiliary and $6V$ physical pairs each have baseline $m_0^2$. Two physical pairs per quartet and two tags per occupied pair give the averaged degree

$$
 24Vm_0^2+4(1-m_0^2)\mathbb E J=24Vm_0^2+2(1-m_0^2).
$$

Jensen under the norm-weighted gauge probability gives (1). The massless comparison $p_0\exp B'$ has $\|B'\|_1\le C$ everywhere by massless exterior §4 and spread §2. Its squared exponential norm is at most $e^{\|B'\|_1^2}$ and its mean degree is bounded by $2\|B'\|_1^2$. Multiplication by $p_0$ also handles the zero-vacuum fields. The squared tail above $d>0$ costs at most $1/d$ times the degree-weighted sum. Taking square roots before integration gives $C/\sqrt d$ in vacuum units for both polynomials, preserved by contraction on each exterior power.

## High marks down to arbitrarily small mass

For $h=\beta^{-1/2}$, let $l$ count marks with $v_i\le h^2$ and $H=J-l$. With $\alpha_N$ the free odds per volume, $c\le\alpha_N\le C$ by coefficient laws §2. Set $\lambda=V\alpha_N m_0^2$ and $q=(\log\beta)/\sqrt\beta$. The event in threshold erasure §§2–3 gives the high odds estimates on a common event under every sea mass, including $m_0$. The stronger exponent substituted in the proof of rectangle moments §1 is valid since

$$
 N^3(1+\log\beta)+V\beta^{-221/220}
       =o\!\left(\frac V{\beta(\log\beta)^2}\right).
$$

For $a_i=(1-v_i)/v_i$ above threshold and $s_i=m_0^2 a_i/(1+m_0^2 a_i)$,

$$
 0\le m_0^2 a_i-s_i=m_0^2 a_i s_i\le m_0^4 a_i^2,\qquad
 s_i^2\le m_0^4 a_i^2,\qquad
 \frac{Vm_0^4(\log\beta)^2}{\lambda q^2}
 =\frac{\beta m_0^2}{\alpha_N}\le C\beta/V .
$$

On the event this bounds the conditional mean error plus sum of squared probabilities by $C\lambda q^2$. Off it, $a_i\le\beta$ and $s_i^2\le s_i$ give $C\beta\lambda$. The integrated loss is at most $C\beta\lambda e^{-V/[\beta(\log\beta)^2]}=o(\lambda q^2)$. No lower cutoff on $\lambda$ is needed.

Condition on the links and the exact low set. High marks remain independent. A Bernoulli law can exceed the Poisson law of equal mean $s$ only at one, by $s(1-e^{-s})\le s^2$. Telescoping the factors, adding the counts and coupling Poisson means by an independent increment costs at most the sum of squares plus the mean error. This proves both claims of (2) with the links and low marks retained.

Write $G(y)=\mathbb E y^l$ and $F(y)=\mathbb E y^J/\Pr(J=0)$, so $F(r^2)=Z_{rm_0}/Z_0$. Total variation in (2) gives

$$
 \|\mathbb E y^J-e^{\lambda(y-1)}G(y)\|_{\ell^1}\le C\lambda q^2
$$

in the absolute Taylor-coefficient norm. The constant coefficients are at least $1/2$ and $e^{-\lambda}/2$, respectively. Division by the respective constants changes the error by a bounded factor and gives (3).

## Sharp reciprocal on the closed disk

From (2), $\lambda(1-Cq^2)\le\mathbb E H\le1/2$, so $\lambda\le3/5$ eventually. Write $x_+=\max(x,0)$. Then

$$
 G(0)=\tfrac12+\mathbb E H+\mathbb E(l-1)_+,\qquad
 \Pr(J=0)=\tfrac12+\mathbb E(J-1)_+ .
$$

On $0\le\lambda\le3/5$, the cubic Taylor lower bound for $e^{-\lambda}$ gives

$$
 e^{-\lambda}(\tfrac12+\lambda)-\tfrac12
 \ge \lambda\left(\tfrac12-\tfrac34\lambda+
                   \tfrac5{12}\lambda^2-\tfrac16\lambda^3\right)
 \ge \lambda/20 .
$$

Use the probability-series estimate at zero before division by the constant term and $e^{-\lambda}\ge2/5$. Absorb $C\lambda q^2$ into $\lambda/40$. Pointwise $(J-1)_+\le(l-1)_++H$, hence

$$
 \lambda/40+\tfrac25\mathbb E(l-1)_+
 \le \mathbb E(J-1)_+
 \le \mathbb E(l-1)_++\mathbb E H .
$$

Positivity gives for $|y|\le1$

$$
 |F(y)|\ge 1-|y|\frac{1-\Pr(J=0)}{\Pr(J=0)}
 \ge\max\!\left(1-|y|,\frac{2\mathbb E(J-1)_+}{\Pr(J=0)}\right).
$$

The geometric series in $1-F$ converges absolutely in coefficient norm since $\|F-1\|_{\ell^1}=(1-\Pr(J=0))/\Pr(J=0)<1$. Moreover
$\mathbb E(-1)^J=2\mathbb E(J-\mathbf1_{J\ \mathrm{odd}})$ lies between $2\mathbb E(J-1)_+$ and $4\mathbb E(J-1)_+$. This gives the explicit two-sided estimate

$$
 \frac{\Pr(J=0)}{4\mathbb E(J-1)_+}
 \le \frac1{F(-1)}\le\|1/F\|_{\ell^1}
 \le \frac{\Pr(J=0)}{2\mathbb E(J-1)_+}.
$$

This proves (4). For $2a$ unit rows with all contacts, same degree disk (1) bounds the undivided numerator by $8^a L_a(m_0;U)$ at one width, or $[8(2+\sqrt3)^2]^a L_a(m_0;U)$ on observed widths together. Use $y=r^2$ and $Z_{m_0}/Z_0\le2$ after the disk lower bound. The positive source norm remains an input.

## Both convergence directions

Massless exterior (2) applies because the probe equals $m_0$ and $Vw^4\le C$. Thus the integrated comparison error tends to zero exactly when $\Pr(l>0)\to0$. In that case $\|G/G(0)-1\|_{\ell^1}=\Pr(l>0)/G(0)\to0$ and (3) gives convergence of every Taylor coefficient of $F-e^{\lambda y}$.

Conversely, beyond degree $d$ the coefficient sums of $F$ and $e^{\lambda y}$ are at most $1/(d+1)$ and $\lambda e^\lambda/(d+1)$ by their derivatives at one. Convergence in each fixed degree therefore gives convergence in $\ell^1$ even with varying $\lambda$. At one, (3) now implies $1/G(0)\to1$. This proves (5). For the exterior polynomial itself, each homogeneous projection contracts the norm. The opposite direction follows by summing finitely many errors and bounding both tails by (1).

For $P_{2j}=[m^{2j}]Z_m$ the scaled difference is exactly

$$
 \frac{m_0^{2j}P_{2j}}{Z_0}-\frac{\lambda^j}{j!}
 =(Vm_0^2)^j\left(\frac{P_{2j}}{V^jZ_0}-\frac{\alpha_N^j}{j!}\right).
$$

Thus fixed degree (3) suffices for every fixed count and is equivalent under $\liminf\lambda>0$. If $\lambda\to1/2$, then $\mathbb E l=1/2-\mathbb E H\to0$. Neither the limit of $\lambda$ nor a uniform physical terminal normalization follows here.

## Reproduction

I ran the shell block from the repository root with Bash and both Python blocks there via `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=5205b35e82c27347ffb288e5e3e6cc571c37a4e8
base=4d413d93ca41d08c62a32c84c171d4df2f80897e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_calibrated_exterior_dec13.md check_overlap_calibrated_exterior_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_calibrated_exterior_dec13.py" | python3 -I -B -
```

```text
5205b35e82c27347ffb288e5e3e6cc571c37a4e8 67bc5c1340e4c6f51856032d771b47233d4761ca f5795a547b7aa83ab7f705a2f6294c22f5bea4c5
A	n1/research/overlap_adjoint_20261205/check_overlap_calibrated_exterior_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_calibrated_exterior_dec13.md
0995b475999c7faa26da00d58d04d410007c9787
89e8ebdf9e05d494272154de51580e6d3ce3e66d6b180e0bf1ea190d6671001a  -
9ff9687cb404703459c53cca518267443b79c964
2b235106d10c36e959d5b2a8e05250d03f804e31eaf5d4b4ce13dc842a15b6ff  -
Overlap calibrated exterior: 4404 exact checks passed
```

The initial unpublished diagnostic was absent from the Git object store. Reversing the one assertion change in memory yields its exact reported blob hash. The last line gives the failing label, three loop indices, observed mean, old prediction and corrected prediction.

```python
from hashlib import sha1, sha256
from subprocess import check_output
source = check_output(["git", "show",
    "5205b35e82c27347ffb288e5e3e6cc571c37a4e8:"
    "n1/research/overlap_adjoint_20261205/check_overlap_calibrated_exterior_dec13.py"])
old = source.replace(b"24*volume*t+2*(1-t)", b"24*volume*t+1-t")
digest = sha1(b"blob %d\0"%len(old)+old).hexdigest()
assert digest == "c1f7632339fbd9a780b8ef0e15e14550c19f4094"
print(digest, sha256(old).hexdigest())
g = {}
try:
    exec(old,g)
except ArithmeticError as err:
    m,h,s,p,d,t,V = [g[k] for k in ("m","h","s","p","degree","t","volume")]
    assert str(err) == "degree" and (m,h,s) == (8,1,1)
    print(err,m,h,s,(1-p)*d[0]+p*d[1],24*V*t+1-t,24*V*t+2*(1-t))
else:
    raise AssertionError
```

```text
c1f7632339fbd9a780b8ef0e15e14550c19f4094 2b693dd2600aef6f741db254554a73c15214fc51267aceeaef6c1f385bfb46d8
degree 8 1 1 19/4 31/8 19/4
```

At squared mass $1/8$ and one ordinary mark opportunity, the fixture uses forced-stratum probability $3/8$. The two conditional degrees are $55/16$ and $111/16$. Their mixture $(5\cdot55+3\cdot111)/128=19/4$ agrees with the corrected expression. The old $31/8$ omitted the contribution of the second physical pair.

## Independent exact diagnostic

I used a synthetic example at $V=2$ with six physical quartets and twelve auxiliary pairs. The code computes squared degree weights from complementary minors of the four-spin charged matrices. An integer label `r` gives $v=1/(1+r^2)$, with `-1` reserved for a zero. The threshold is $1/20$ in squared singular value. The first two fields have high odds sum five. The third has sum 32 and weight $1/1024$ even as squared mass `t` decreases to $2^{-80}$. The field mixture is calibrated exactly. These finite data test the dependence on small $\lambda=5t$ and retained fields.

At most two high marks occur. Summing the positive part against lower Poisson probabilities through two bounds the full joint total variation, including the Poisson tail. The exponential tail above nine is bounded by its first term divided by $1-\lambda/11$. The reciprocal is computed by polynomial inversion modulo $y^{13}$.

```python
from collections import Counter
from math import factorial as fac
from sympy import Poly, Matrix, Rational as Q, diag, eye, symbols, QQ
from itertools import combinations

c = Counter()
def check(label,ok):
    assert ok, label
    c[label] += 1
y,z = symbols("y z")
def poly(a):
    return Poly(a,y,domain=QQ)
def size(p):
    return sum(abs(v) for v in p.all_coeffs())
def mean(p):
    return p.diff().eval(1)
def field(labels):
    low = high = poly(1)
    occ = Poly((1+w4*z**2)**12,z)
    mass = Q(1)
    for r in labels:
        v = Q(1,1+r*r) if r>=0 else Q(0)
        A = C*(v*eye(4)+r*v*X)
        check("circle", A.T == -A and A.T*A == v*eye(4))
        pf = A[0,1]*A[2,3]-A[0,2]*A[1,3]+A[0,3]*A[1,2]
        pair = sum(A[i,j]**2 for i,j in combinations(range(4),2))
        occ *= Poly(pf**2+pair*w4*z**2+w4**2*z**4,z)
        mass *= v+t*(1-v)
        mark = poly((v+t*(1-v)*y)/(v+t*(1-v)))
        if 20*v<=1:
            low *= mark
        else:
            high *= mark
    check("whole", occ.eval(1)*(1-t)**24 == mass**2)
    d = mean(occ)/occ.eval(1)
    check("occupation", d == 48*t+4*(1-t)*mean(low*high))
    check("zero", min(j for (j,),a in occ.terms()) == 4*labels.count(-1))
    return low,high,d

J = Matrix([[0,1],[-1,0]])
C = diag(-J,J)
X = Matrix([[0,0,1,0],[0,0,0,1],[-1,0,0,0],[0,-1,0,0]])
rare = Q(1,1024)
for t in (Q(1,16),Q(1,128),Q(1,2**30),Q(1,2**80)):
    w4 = t/(1-t)
    lam = 5*t
    for k in (1,2,3):
        laws = [field([1,2,0,0,0,0]),field([1,2,5]+[-1]*k+[0]*(3-k)),
                field([4,4,-1,0,0,0])]
        a,b,d = [mean(l*h) for l,h,_ in laws]
        u = (Q(1,2)-a-rare*(d-a))/(b-a)
        weights = [1-rare-u,u,rare]
        def mix(fun):
            return sum(w*fun(*s) for w,s in zip(weights,laws))
        law = mix(lambda l,h,d:l*h)
        G = mix(lambda l,h,d:l)
        check("calibrated", min(weights)>0 and law.eval(1)==1 and mean(law)==Q(1,2))
        check("degree", mix(lambda l,h,d:d)==48*t+2*(1-t))
        check("high", abs(mix(lambda l,h,d:mean(h))-lam)<=lam*(lam+6*rare))
        lower = 1-lam+lam**2/2-lam**3/6
        tv = mix(lambda l,h,d:sum(max(0,h.nth(i)-lower*lam**i/fac(i)) for i in range(3)))
        check("joint TV", tv<=3*lam*(lam+3*rare))
        p = law.eval(0)
        F = law.mul_ground(1/p)
        R = G.mul_ground(1/G.eval(0))
        series = poly(sum(lam**i*y**i/fac(i) for i in range(10)))
        tail = lam**10/fac(10)/(1-lam/11)
        check("series", size(F-series*R)+tail*size(R)<=24*lam*(lam+3*rare))
        gap = lam+mean(G)+G.eval(0)-1
        check("vacancy", gap/12<=p-Q(1,2)<=2*gap)
        check("boundary", 1/(16*gap)<=1/F.eval(-1)<=p/(2*p-1)<=6/gap)
        mod = poly(y**13)
        inv = F.invert(mod)
        check("reciprocal", (F*inv-poly(1)).rem(mod).is_zero and size(inv)<=p/(2*p-1))
        for i in range(F.degree()+1):
            check("tail", (i+1)*sum(F.nth(j) for j in range(i+1,F.degree()+1))<=1)
print(dict(c),sum(c.values()))
```

```text
{'circle': 216, 'whole': 36, 'occupation': 36, 'zero': 36, 'calibrated': 12, 'degree': 12, 'high': 12, 'joint TV': 12, 'series': 12, 'vacancy': 12, 'boundary': 12, 'reciprocal': 12, 'tail': 72} 492
```

The 4,404 submitted and 492 independent checks total 4,896. The reproduced failed trial is excluded. The full inverse estimate and asymptotic conclusions use the analytic proof. No gauge simulation, external human refereeing, formal verification, score or milestone change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
