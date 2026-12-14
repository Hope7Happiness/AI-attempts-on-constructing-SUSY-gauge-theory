# Independent technical review of the cyclic Wilson local limit

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D01 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) in the stated domains. No correction required.** I authored the upstream geometric transport argument and previously reviewed the patch theorem, residual boxes, defect cost, exterior remainder, diffuse sources, end intervals, scaled spectators and heat weights. I independently checked the present proof against the short arc and transfer inputs.

The unrestricted placement limit uses the strict mass band. The full compact mass domain gives the comparison and scaled differences for bounded-width groups separated by gaps of order $N$. The latter argument uses the patch theorem directly. Neither result supplies a spatially summed error or critical tuning.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `09a22d2ea31b56907b659506461cf7ced2b321fd` | `e9490249aa40b047b907f32c0c6aa3e264727f35` |
| Scaled spectators | `a7fed05d1784fedcc287f92ee3d85f5e4a8c46b1` | `b3f30142074b1971c6e433058fd8f6c00bffd141` |
| Source sheets | `723759d957eb0faaac5f9edb32eb9d3ef3ab7f18` | `0a61c07f81547473fa9e9142585843e73842693d` |
| Heat weights | `8c852722c8fce099363f0943f39807abe2d74d96` | `c9335ea6f17c353dea46ae51ec9704526eb92d86` |
| Short arc and sole parent | `f7b2bb1d41610ce687caaa4438eb962910eb2e4a` | `ce46d0c04e3d2a0e8a88fd22de4958041c0d48c3` |
| Reviewed commit | `e595255d6d236524ddd645326a11928f2d2de7ea` | `9f0e89d70b984ba0bc0a054cfe07afde3e98d2db` |

Only the first two files were added relative to the parent. Paths below are relative to `n1/research/november_majorana_transfer_20261201`. The four manuscript supplier pins agree with the parent. The final eight files are unchanged from input main. The patch reference `871e55e5485584950c62382a0ef690c997978b81` in the two-interval proof is a commit containing the identical patch blob.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_cyclic_limit_dec13.md` | `14de7a985f4d315ab57026f221fa5c1f2ed3a2b0` | `298c1c0cdab7480cdcb55054d32e59112af8eded1fc61d979e524a73f9f607d9` |
| `check_wilson_cyclic_limit_dec13.py` | `6775b3739ef2bb52c929874bbc029a92aa005838` | `81f0070711058178470ae006676b7c31b75507c540564db69fbd3720ed66651b` |
| `wilson_short_arc_limit_dec13.md` | `d695b332758b39893ed078a162db4c260459a0e3` | `948de897f013ac2ef6254a3374ffe7e281ef29be006eda79637e424e54829e68` |
| `wilson_scaled_spectators_dec13.md` | `9e9a85cdeffc86036a063e461849d0be59a195cf` | `b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6` |
| `../joint65_20261211/wilson_sheet_rosters_dec12.md` | `d30581f9540a39c22c960c63ff601bb0b2b3c38a` | `e4252b24c085f04c662824420d73afc1697ea48a7a25dd14b6f8b505aef00b09` |
| `../joint65_20261211/wilson_two_interval_limit_dec12.md` | `d50a387d31d5d97ee7acae78a7f1fea702ab5124` | `e7508ef8bdc9002905c38b9a42e8562548d381b24443fd79ffb7633808457a81` |
| `../joint65_20261211/wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` | `62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `../joint65_20261211/wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` | `bf50d7aaf1ade53517a70da1ff0c117d5ffcda5ba1e2619c19d23364da5d4042` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` | `916a2124067dbdc06d21c874d81f68685ea02b164a185b12369d461cf6e99157` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |

## Full transfer and signs

For every integer $N\ge36$ in the patch theorem, take periodic gauge and spatial spin, antiperiodic temporal spin, canonical gluinos, the negative exponent and division by the charge Pfaffian. At $m>-1$ the spatial Wilson matrix $B_m\ge(m+1)1$ and $2\kappa=(m+4)^{-1}<1/3$. Signed pressure §2 gives a strictly positive full Fock density $F_m^{\rm can}$. For the spatial Wilson weight $v$ and temporal convolution $K$, the neutral transfer and physical partition are

$$
 T=K^{1/2}vF_m^{\rm can}K^{1/2},\qquad Z_1=\operatorname{Tr}T^N>0 .
$$

At fixed cutoff $vF_m^{\rm can}$ is bounded with bounded inverse. For $\beta=4/g^2>0$ every Wilson character coefficient is positive and $K$ is trace class by the source transfer theorem. Thus $T$ on Gauss invariants is positive, injective and trace class. The trace is ordinary, including odd insertions in the word. A parity insertion would instead produce periodic time. All periods §2 extends the thermal input of pointwise contacts beyond its original divisibility assumption. The shifted-grid calculation of mass response (2) uses any integer side.

For a group of $s$ slices including all crossing arguments let $A$ denote its bounded interval operator. Each term is $K^{1/2} C_1 K\cdots K C_s K^{1/2}$ with joint slice matrices $C_i$ of patch (2). Open colors contract before restriction at the two outer ends. Zero blank slices between copies join two half factors into one $K$ between distinct slices. Conjugating reverses the kernels, the order of the interval and the two coherent lists, exchanging creators and annihilators. This preserves the allowed local class, including links, conjugates, scaled face differences and coincidences by source transfer (8)–(10). A long interval reverses its bounded local groups and self-adjoint blank powers. All centered expansions below keep a fixed number of local factors.

Choose the spin seam in an unused gap and retain the signs of the original ordering. Moving an odd block once around an even word gives one minus sign from its antiperiodic continuation and one from passing the odd complement. Their product is positive, as required by cyclicity of the ordinary trace. An odd total word vanishes. When a group is odd its mean vanishes. For mixed parities work term by term, keeping the original reordering sign also on the disconnected term.

## The midpoint and integer moments

Use $u=\operatorname{Tr}(T^{N-s}A)/Z_1$ and $A_c=A-uT^s$. The adjoint mean is $\overline u$. For $0\le r\le N-2s$, the positive spectral sum of short arc §3 gives

$$
 \begin{aligned}
 F_A(r)&=Z_1^{-1}\operatorname{Tr}(T^{N-2s-r} A_c T^r A_c^\dagger)\\
 &=Z_1^{-1}\operatorname{Tr}(T^{N-2s-r} A T^r A^\dagger)-|u|^2,\\
 F_A(N-2s-r)&=F_{A^\dagger}(r),\\
 Z_1^{-1}\|T^{N/4-s/2} A_c T^{N/4-s/2}\|_2^2
 &=F_A(N/2-s)\le\sqrt{F_A(r)F_{A^\dagger}(r)} .
 \end{aligned}
$$

The last inequality is Cauchy–Schwarz between the two spectral weights, valid at a half-integer midpoint too. Here $\|\cdot\|_p$ denotes the Schatten norm.

* For $-cg^2<m\le1/2592$, fixed $0<c<c'<2G_0+4I_W$ and $\beta/\log N$ in a compact positive interval, take $s=o(N)$ and $r=\lfloor N/4\rfloor$. Both reflected readings fit in $2s+r\le\lfloor N/2\rfloor$ slices eventually. Short arc (1) applies to the uncentered readings and separate means.
* For $m\in J\Subset(-1,\infty)$, $4\le\beta\le B_0\log N$, $\beta\to\infty$, use bounded $s$ and first fix integer $r$. Patch (1) applies to the width $2s+r$. Take the upper limit with $r$ fixed, then let $r\to\infty$, as in two intervals (4).

In either case the disconnected free pairings cancel. A cross contraction vanishes uniformly when both cyclic gaps diverge. Indeed for a momentum ball of radius $\epsilon$ the bounded curl symbol costs $C\epsilon^4$ in the limit superior, and the thermal inverse bounded by $C_J/|k|$ at momentum $k$ costs $C_J\epsilon^3$ by the shifted grid count. Away from the ball, fixed trigonometric polynomials approximate the symbols uniformly over the compact mass family, and their coefficients vanish at diverging cyclic separation by discrete orthogonality. The temporal shift only changes alias phases. The strict band lies in such a compact family eventually. Thus (3) follows.

Fix integer $p\ge3$, $L=N-2ps>0$ eventually and $H=A_c^\dagger A_c$. For the analytic family $H^{pz/2}T^{Lz/2}$ the left edge has operator norm at most one. The right edge has squared Hilbert–Schmidt norm $\operatorname{Tr}(T^{L/2}H^pT^{L/2})$. Imaginary powers act on the outside, with the kernel of $H$ set to zero throughout. Interpolating at $z=1/p$ yields

$$
 \begin{aligned}
 \|A_cT^{L/(2p)}\|_{2p}^{2p}
 &=\operatorname{Tr}\!\left[(T^{L/(2p)}H T^{L/(2p)})^p\right]\\
 &\le\operatorname{Tr}\!\left[T^L(A_c^\dagger A_c)^p\right]
 \le C_p Z_1 .
 \end{aligned}
$$

The order of the pair on the right is essential. The adjoint acts in the reflected interval and the trace reads $L+2ps=N$ physical slices. Blanks replacing groups in the centering have exactly width $s$. The last inequality uses short arc (2) in the strict band or patch (1) at bounded $2ps$ on the full domain. Only the trace on the right needs integer length. This proves (4) without rounding a fractional power or changing period.

## Interpolated powers and cyclic shifts

Interpolate the following family at $\theta=1/(p-1)$, placing fraction $\theta$ on the small midpoint norm,

$$
 T^{z(N/4-s/2)}A_c
 T^{(1-z)L/(2p)+z(N/4-s/2)},\qquad
 \frac{1-\theta}{2p}+\frac{\theta}{2}=\frac1p .
$$

Writing $\alpha,\omega$ for the two exponents there gives $\alpha+\omega=N/p-s$ with both nonnegative. The endpoint partition powers interpolate to $Z_1^{1/p}$. This proves (5). Adding back the scalar term costs $|u|$ after normalization since $\|T^{N/p}\|_p=Z_1^{1/p}$. Both interpolations are valid on the infinite transfer space. Test by a finite-rank matrix in the bilinear trace pairing, analytically continue its singular values with the dual exponents in §3 and keep its two unitary factors fixed. Each edge dual norm is at most one. Positive powers are bounded at fixed cutoff, and imaginary powers are strongly continuous on the spectral support. Scalar three-lines and the supremum over finite-rank tests give the claimed norms.

Let $k$ groups have widths $s_i$ and successive blank lengths $a_i\ge\delta N$. Choose $p>\max(k,4/\delta,2)$ integral. Under complex translations $|z_i|<\delta N/8$ with cyclic indices, denote the real residual lengths after assigning the right and left powers by $l_i$. Then

$$
 \begin{aligned}
 l_i &= a_i+\operatorname{Re}(z_{i+1}-z_i)-\omega_i-\alpha_{i+1}
 > 3\delta N/4-2N/p>\delta N/4,\\
 \sum_{\substack{1\le i\le k\\\mathrm{cyclic\ gaps}}}l_i
 &=N-\sum_{\substack{1\le i\le k\\\mathrm{groups}}}s_i
       -\sum_{\substack{1\le i\le k\\\mathrm{groups}}}(N/p-s_i)
 = N(1-k/p).
 \end{aligned}
$$

Each remaining power has Schatten $N/l_i$ norm $Z_1^{l_i/N}$. The group and gap reciprocal exponents total one and their partition factors cancel the divisor exactly. With no centered factor the powers sum to $N$ even at complex shifts. Every other term tends uniformly to zero by (5). A seam chosen midway in one blank gap stays clear for all real displacements in the disks. At fixed cutoff each gap has real length exceeding one eventually, giving local trace-norm convergence of its spectral series. This gives a holomorphic continuation with the required integer signs.

For fixed difference orders $j_i$ of total $j$, Cauchy's estimate at real displacements at most $j$ uses radii $\delta N/16$. The mixed derivative is bounded by the disk supremum of the connected expression times $(16/(\delta N))^j$ and the product of $j_i!$. Integrating over unit segments or symmetric unit averages proves (2) with coefficients and internal placements fixed under translation.

Finally, in the strict band, group any subsequence by equal limiting starting positions modulo the circle after scaling by $N$. With finitely many factors, one cluster fits a sublinear arc. Multiple clusters have sublinear widths and gaps at least $\delta N$ for some fixed positive $\delta$ along a further subsequence. Apply (2) at $j=0$, short arc (1) inside each cluster and free cross-contraction decay. This proves the uniform unrestricted (1). On the full domain the same step uses only the stated separated bounded-width groups and patch (1).

## Reproduction

KaTeX 0.16.21 parsed all 10 displayed and 89 inline expressions of the manuscript in strict mode. The following replay ran from the repository root under Python 3.13.2.

```sh
set -e
rev=e595255d6d236524ddd645326a11928f2d2de7ea
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in wilson_cyclic_limit_dec13.md check_wilson_cyclic_limit_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_cyclic_limit_dec13.py" | python3 -I -B -
```

```text
e595255d6d236524ddd645326a11928f2d2de7ea 9f0e89d70b984ba0bc0a054cfe07afde3e98d2db f7b2bb1d41610ce687caaa4438eb962910eb2e4a
A	n1/research/november_majorana_transfer_20261201/check_wilson_cyclic_limit_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_cyclic_limit_dec13.md
14de7a985f4d315ab57026f221fa5c1f2ed3a2b0
298c1c0cdab7480cdcb55054d32e59112af8eded1fc61d979e524a73f9f607d9  -
6775b3739ef2bb52c929874bbc029a92aa005838
81f0070711058178470ae006676b7c31b75507c540564db69fbd3720ed66651b  -
Wilson cyclic limit: 7535 exact checks passed
```

## Independent exact diagnostic

Run the block with `python3 -I -B -`. First, for a real rank-deficient centered matrix, `E`, `G`, `B` are the powers $2p,2,p$ of the right-padded, midpoint and interpolated norms. Clearing the exponents gives `B**(2*(p-1)) <= E**(p-2)*G**p`. The reverse-order trace differs in every tested case. Next a one-mode Berezin integral computes the complementary Pfaffian independently of the coherent trace. It tests the seam, coincident contacts, adjacent reflected products, nonzero means and mixed differences of orders $(2,1,1,1)$ with four odd groups. The last tests use $p=33$ and $\delta=1/8$ with unequal widths.

```python
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product

checks = Counter()
def ck(k,b):
    assert b,k
    checks[k] += 1

def diag(v):
    return [[x*int(i==j) for j in range(len(v))] for i,x in enumerate(v)]
def adj(a):
    return list(zip(*a))  # real matrices
def mul(*args):
    a = args[0]
    for b in args[1:]:
        a = [[sum(x*y for x,y in zip(r,c)) for c in adj(b)] for r in a]
    return a
def tr(*args):
    a = mul(*args)
    return sum(row[i] for i,row in enumerate(a))
def moment(a,n):
    return tr(*([mul(adj(a),a)]*(n//2)))

# Rank-deficient centered interval, noncommuting with positive T.
for p in (4,6,8):
    D = 2*p*(p-1)
    def T(x):
        assert (D*x)%1==0
        return diag([1,2**int(D*x),3**int(D*x)])
    for s in (1,2):
        for N in range(2*p*s+1,2*p*s+7):
            A = [[0,2,-1],[1,0,0],[-3,0,0]]
            H = mul(adj(A),A)
            L = N-2*p*s
            x,y = F(L,2*p),F(N-2*s,4)
            alpha = y/(p-1)
            omega = alpha+x*F(p-2,p-1)
            ck("center", tr(T(N-s),A)==0 and alpha+omega+s==F(N,p))
            E = moment(mul(A,T(x)),2*p)
            B = moment(mul(T(alpha),A,T(omega)),p)
            G = moment(mul(T(y),A,T(y)),2)
            ck("placement", E < tr(T(L),*([H]*p)) == tr(T(L),*([adj(A),A]*p)))
            ck("reverse", tr(T(L),*([A,adj(A)]*p)) != tr(T(L),*([H]*p)))
            ck("interpolate", B**(2*(p-1))<=E**(p-2)*G**p)
            def square(r):
                return tr(T(N-2*s-r),A,T(r),adj(A))
            r = N//4
            ck("reflection", G**2<=square(r)*square(N-2*s-r))

# One-mode Berezin integral. Variables of each slice are x,y in that order.
# Onsite b*x*y, hopping y*x_next, seam -y_last*x_first.
def thermal(N,b):
    @cache
    def pf(v):
        if not v:
            return 1
        i = v[0]
        z = 0
        for k in range(1,len(v)):
            j = v[k]
            a = (1 if i%2 else b) if j==i+1 else int(i==0 and j==2*N-1)
            if a:
                z += (-1)**(k-1)*a*pf(v[1:k]+v[k+1:])
        return z
    def sign(q):
        return (-1)**sum(i>j for i,j in combinations(q,2))
    def raw(word):
        w = [2*(t%N)+x for t,x in word]
        if len(set(w))!=len(w):
            return 0
        q = tuple(i for i in range(2*N) if i not in w)
        return (-1)**(sum(t//N for t,x in word)%2)*sign(tuple(w)+q)*pf(q)
    T = diag([b,1])
    c = [[0,1],[0,0]]
    marks = {():T,(0,):c,(1,):adj(c),(0,1):diag([1,0]),(1,0):diag([-1,0])}
    def trace(word):
        slots = [[] for i in range(N)]
        tlist = []
        phase = 1
        for t,x in word:
            r = t%N
            tlist.append(r)
            phase *= (-1)**(((t-r)//N)%2)
            slots[r].append(x)
        return phase*sign(tlist)*tr(*(marks.get(tuple(s),diag([0,0])) for s in slots))
    ck("partition", trace([])==raw([])==b**N+1)
    return raw,trace

for N,b in product((5,6,9,12),(2,3)):
    raw,trace = thermal(N,b)
    for p in (3,4):
        if 2*p>=N:
            continue
        u = F(raw([(0,0),(0,1)]),raw([]))
        C = diag([1-b*u,-u])
        total = 0
        for bits in product((0,1),repeat=2*p):
            q = [(i,x) for i,t in enumerate(bits) if t for x in (0,1)]
            total += (-u)**(2*p-sum(bits))*raw(q)
        ck("adjacent", total==tr(diag([b**(N-2*p),1]),*([C]*(2*p))))
        odd = [(i,1-i%2) for i in range(2*p)]
        ck("odd reflection", raw(odd)==trace(odd)==1)
    for t,u in product(range(-1,N+1),repeat=2):
        for q in ([(t,0)],[(t,0),(u,1)],[(t,1),(u,0)],[(t,1),(t,0),(u,0),(u+1,1)]):
            ck("coherent", raw(q)==trace(q))
            ck("period", raw([(q[0][0]+N,q[0][1])]+q[1:])==-raw(q))

for N,b in product((21,22,23),(2,3)):
    raw,trace = thermal(N,b)
    for t in (-1,0,N-1):
        def f(z):
            q = [(t+5*i+u,i%2) for i,u in enumerate(z)]
            ck("cyclic", raw(q)==trace(q))
            return raw(q)
        v = f([0]*4)
        ck("odd groups", v==b**(N-12)>0)
        for steps in ((0,1),(-1,1)):
            scale = steps[1]-steps[0]
            # Orders (2,1,1,1) give five independent difference steps.
            d = 0
            for a,c,e,g,h in product(steps,repeat=5):
                z = [a+c,e,g,h]
                d += (-1)**((a,c,e,g,h).count(steps[0]))*f(z)
            def diff(r):
                return (r**steps[1]-r**steps[0])/scale
            ck("differences", F(d,scale**5)==v*diff(F(b))**3*diff(F(1,b))**2)

p = 33
for N,k in product((1009,1010,1153),range(2,7)):
    s = list(range(1,k+1))
    a = [(N-sum(s))//k]*k
    a[-1] += N-sum(s)-sum(a)
    ck("widths", min(a)>=F(N,8) and 2*p*max(s)<N)
    l = [F(N-2*t,4*(p-1)) for t in s]
    r = [F(N,p)-t-x for t,x in zip(s,l)]
    for z in product((-F(N,64),F(N,64)),repeat=k):
        gaps = [a[i]+z[(i+1)%k]-z[i]-r[i]-l[(i+1)%k] for i in range(k)]
        ck("holder", min(gaps)>F(N,32) and F(k,p)+sum(gaps)/N==1)
print(dict(checks),sum(checks.values()))
```

```text
{'center': 36, 'placement': 36, 'reverse': 36, 'interpolate': 36, 'reflection': 36, 'partition': 14, 'coherent': 3440, 'period': 3440, 'adjacent': 8, 'odd reflection': 8, 'cyclic': 1170, 'odd groups': 18, 'differences': 36, 'widths': 15, 'holder': 372} 8701
```

The 7,535 submitted and 8,701 independent checks total 16,236. These finite diagnostics supplement the analytic argument. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
