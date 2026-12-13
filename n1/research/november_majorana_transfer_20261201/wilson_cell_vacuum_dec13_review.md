# Independent technical review of the Wilson cell vacuum

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the B08 interface. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (2) and (3) on the stated divisible torus under the cited sign, transfer and clipped moment inputs.** No blocking, major or minor issue found. The empty terminal pattern in §4 requires the unrestricted signed estimate (3). The second line of (2) concerns the event that every large cell is bad.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `2e304602a1040db9a389b5f5fcf8d2ed04d8318c` | `21b97b40bb5724703dc405642d5b6e9baef0725e` |
| Sole direct parent | `ad3f5fd426fe37eba64545ec77af347be867f221` | `16cd75a532115c53c32ae774f457422cb1da2bc9` |
| Cell vacuum | `c45a9c6b9da178d55b4981ac65f9820f07bc7c10` | `216b867941095d559fa484071d126fd1847ca10f` |

Only the first two files were added. All four direct local citations match the stated blobs. Each supplier and checker agrees with the sole direct parent. The box sign, repeated faces and unequal slabs pairs entered after input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| Target and direct inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_cell_vacuum_dec13.md` | `a744c5c9b4eb719cdc67633f97f9ef28df33071e` | `4058f9ee484178d20440825e482881a67bdac51f31b72dfd1f1acc174b15635e` |
| `check_wilson_cell_vacuum_dec13.py` | `9eea0bc0a5060ea145481428360e0bf2411b25d1` | `bd167e2859d4baa401401658c5b0ab0415a0702582ef089534f8cdccc7415868` |
| `wilson_box_sign_dec13.md` | `2a9039c1a74803ad85dbca484d41594b2b2089b9` | `37702f15d40b46b28ca8ed3d96d4dcf14291e9d25ed43390bc51f44a94745dd9` |
| `check_wilson_box_sign_dec13.py` | `3da832731d9395934c67630479e95916b78bfe45` | `dfe68d08673a1e96ba4ba189ed38b208d6f113c429f5283c4c832bd2d1af1c7e` |
| `wilson_repeated_faces_dec13.md` | `cd42c1b8a64fbb5b720804e92a60cff7562f4f13` | `f37f742b204d6c0e6a00ae0fd363044ee8b1c73b4cfa8b0fe575e9abe083a680` |
| `check_wilson_repeated_faces_dec13.py` | `f9ce781b53fea9fd246ffe0e7b0d9bc2dfc8f2ae` | `b102f14b2014b2803d86943442bfabb3557d3970e84c84c96c3cfa3581dacbe5` |
| `wilson_unequal_slabs_dec13.md` | `bd79176535aa56c7b89941b46c721e318c590a28` | `ac6037e90d55ad4e23e7ed530a58e22e23b96b645f5d57d373af2e27ab9fa3ea` |
| `check_wilson_unequal_slabs_dec13.py` | `081302f7cc85e985e2a89b04bbae91cac17a6544` | `2aad22be2ed959e06e606c411c0ed22acded9c426f05e424949e223cae358611` |
| `wilson_many_line_dec12.md` | `0b9c9b70c2525f261b7132c1d999b318567fa96a` | `9f6a163d32048bda6fe784e376ec1f1a9cbdfd245882b52da75b684dbec97c1f` |
| `check_wilson_many_line_dec12.py` | `bee0b4ae8e4bba1b7e19838e96cb8b62cf6eb074` | `5f6759ceb8f259c0cbd25188df424f313616a6b35afbbebc44f60106671ee916` |

| Further inputs | Git blob | SHA-256 |
|---|---|---|
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `../joint65_20261211/wilson_thermal_tails_dec12.md` | `bdd92061d8a44a6f38bc55222cb440319b45cd2e` | `2d55f83fffffbeebbd82f47e1cf973fa1033ff5bc1e420502834979b804de58c` |
| `../wilson_signed_electric_flux/README.md` | `a05dd65782d515e86dafe15a0d18e70575f8b251` | `ca2cb43a5a9ff9d81eb11fec85306c22925cec50b0b0a64c430497176c8831e2` |
| `../wilson_signed_magnetic_contact/README.md` | `0abbd3a91a4703fc628123cb4ee857b5f7d7bd21` | `3326699801e55b5a071c395c2341b4c350bfce41f459b683e7dd230a69d32a8b` |

## 1. Closed-cell test and signs

Keep $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval, classical periodic links, normalized product Haar and the four antiperiodic fermion signs. With the original charge $C$, Wilson matrix $D_W(m)$ and pure Wilson weight $d\mu_\beta$,

$$
 P_m^{(4)}=\frac{\operatorname{Pf}(-C D_W(m))}{\operatorname{Pf}(C)},\qquad
 Z_4=\int P_m^{(4)}\,d\mu_\beta,\qquad
 Z_{\rm g}=\int d\mu_\beta .
$$

Use the stated $d=\lfloor c_0\beta^{1/4}\rfloor$, $L=d\lfloor\beta^{1/2+1/1760}/d\rfloor$, $N=nL$, $8\mid n$, $V=N^4$ and $d^{-2}\le u=|m|\le1/2592$. Eventually $d\ge8$, $d\mid N$ and $N$ is even. In a large cell all the small cells have $d$ edges on each axis. A positive face of a given orientation has $d$ possible interval positions on each spanning axis and $d+1$ point positions on each transverse axis. Thus there are $6d^2(d+1)^2$ faces in a closed small cell, including the upper transverse slices.

A positive face based in the half-open $d$-box has its four vertices in the closed cell, including at a periodic seam. On the event $\chi=1$ that no large cell is bad, each such box satisfies

$$
 \sum_{\substack{f\ {\rm faces}\\{\rm base\ in\ box}}}|1-U_f|^2
 \le\sum_{f\ {\rm faces\ in\ closed\ cell}} 2E_f
 \le\delta^2,\qquad E_f=|1-U_f|^2/2,\quad\delta=10^{-6}.
$$

Box sign applies with no ordinary faces. Consequently $P_m^{(4)}>0$ and the smallest singular value is at least $u/2$ on this support for both signs of $m$. In particular the first integral of (2) is nonnegative. No bound of size $u/4096$ on a single actual chord is needed.

## 2. Uniform exponential insertions

Write $H=\exp[\beta\sum_{f\in F\ {\rm faces}}t_f E_f]$ on a set $F$ of distinct faces with $0\le t_f\le1/2$. Mark even zero exponents if desired. Each modified scalar face weight $k^{1-t_f}$, $k=e^{-\beta E_f}$, is bounded by $k^{1/2}$. In a unit-slice transfer a mixed face belongs to one transition. A spatial face splits into the two pointwise square roots on the adjacent slabs. Retain the full canonical Fock density in the fermionic case. Its positivity uses $m>-1$. The transition kernels after integration of the temporal links are bounded. Adjunction reverses orientation and preserves each deficit.

For $q=N$ unit slabs or $q=n$ large slabs below, write $A_i$ for the slab operators. The Hilbert–Schmidt property, even $q$ and the common all-antiperiodic trace give

$$
 |\operatorname{Tr}(A_1\cdots A_q)|
 \le\prod_{i\ {\rm slabs}}\big(\operatorname{Tr}[
                (A_i^\dagger A_i)^{q/2}]\big)^{1/q}.
$$

The trace on the right uses $q$ alternating copies. At a shared slice the two half weights of a face give one full weight. An interior face has $q$ images for one index, a shared face $q/2$ for each of two indices. Conditional expectation preserves the number of marked faces. On a target face the folded intervals and points determine a unique source face. The label of that face occurs only once, including at a double transverse boundary. Thus a terminal set $F'$ has $\mathbb E|F'|=|F|$, where the mean is over four uniform slab indices. For $q=N$, a nonempty $F'$ has size at least $(N/2)^4=V/16$.

For an empty $F'$ the two normalized log costs are exactly zero. Otherwise use the pure one-link Fourier comparison from magnetic contact §3. The eigenvalue ratio at $\beta/2$ versus $\beta$ is largest in the trivial representation by monotonicity of successive Bessel ratios. The substitution $s=2t$ in the Haar integral with density $(2/\pi)\sqrt{s(2-s)}$ gives ratio at most $2^{3/2}$. Congruence with the common spatial weights and min–max for each orientation in turn give

$$
 Z_{\rm g}(\beta/2)\le (2^{3V/2})^6 Z_{\rm g}(\beta)=2^{9V}Z_{\rm g}(\beta).
$$

The original transfer comparison and directional norm bounds give

$$
 Z_4\ge e^{-18V}(1-1/2592)^{6V} Z_{\rm g}(\beta),\qquad
 |P_m^{(4)}|\le 9^{6V}.
$$

The pure log cost is at most $9V\log2$. The signed log modulus costs at most
$V[9\log2+18+6\log(9/(1-1/2592))]\le45V$ on a nonempty terminal pattern. Take the expectation of the log bound using $V\le16|F'|$ there. This proves (3) with explicit admissible coefficients

$$
 \log\mathbb E_{\rm g}H\le144|F|,\qquad
 \left|\int P_m^{(4)}H\,d\mu_\beta\right|/Z_4\le e^{720|F|}.
$$

Here $\mathbb E_{\rm g}$ uses $d\mu_\beta/Z_{\rm g}$. A zero slab norm makes the corresponding original modulus zero, so taking logarithms loses no case. The signed cost uses an absolute bound only at the nonempty terminal patterns.

## 3. Every large cell bad

On $\psi=1$ choose one witness small cell per large cell. The number of choices is $(L/d)^{4n^4}$. A fixed positive face has one interval owner on each spanning axis and at most two point owners on each transverse axis. Its multiplicity in the witnesses is at most four, even when several witnesses coincide on a boundary face. Their union $F$ therefore satisfies

$$
 |F|\le6d^2(d+1)^2 n^4\le24d^4 n^4,\qquad
 4\sum_{f\in F\ {\rm faces}}E_f
 \ge\sum_{B\ {\rm witnesses}}\sum_{f\ {\rm faces\ in}\ B} E_f
 > \delta^2 n^4/2 .
$$

For a set $A$ of distinct faces let $H_A=\exp[(\beta/16)\sum_{f\in A\ {\rm faces}} E_f]$. The indicator of this witnessed event is at most $e^{-\beta\delta^2 n^4/128}H_F$.

Let $C_m^{(4)}(\beta^{-1})$ count each skew singular pair once with floor $\beta^{-1}$. The original thermal partition $Z_1$ is positive. Turning each periodic spatial spin to antiperiodic uses $|\operatorname{Tr}(\Pi T^N)|\le\operatorname{Tr}(T^N)$ for fermion parity $\Pi$ and the positive canonical transfer $T$ along that axis, giving $Z_1\le Z_4$. Many line (2) at zero shift therefore gives

$$
 \mathbb E_{\rm g}\left[
    \left(\frac{Z_{\rm g}C_m^{(4)}(\beta^{-1})}{Z_4}\right)^2
 \right]\le e^{C V\beta^{-221/220}} .
$$

Apply Cauchy–Schwarz under this pure probability. The product $H_A^2H_F^2$ has exponent coefficient $1/4$ on the intersection, $1/8$ on the symmetric difference and zero elsewhere. By §2 its square-root moment costs at most $72(|A|+24d^4 n^4)$ in the log. After summing over witnesses, the log of the second ratio in (2) is bounded by

$$
 72|A|+n^4\left[
  -\frac{\beta\delta^2}{128}
  +24\cdot72d^4+4\log(L/d)+C L^4\beta^{-221/220}
 \right].
$$

For example $c_0=10^{-5}$ satisfies $24\cdot72 c_0^4\le\delta^2/512$. The clipped moment constant is uniform in the fixed compact mass interval. Since

$$
 4\log(L/d)\le4(1/2+1/1760)\log\beta,\qquad
 L^4\beta^{-221/220}\le\beta^{1-1/440},
$$

the last two terms together are at most $\beta\delta^2/512$ eventually. The remaining negative coefficient is $\delta^2(1/128-1/512-1/512)=\delta^2/256$. This proves the second line with $c=\delta^2/256$, including exact zero modes.

## 4. No large cell bad

For the indicator $B_i$ of a bad large cell $i$, expand $\chi=\prod_{i\ {\rm cells}}(1-B_i)$. In the term corresponding to a subset $S$, assign each $B_i$ wholly to the slab containing its closed cell. It can depend jointly on both endpoint fields. The shared boundary links are common integration variables of consecutive kernels. No factorization of $B_i$ at those links is used. The tilted action still splits on each slice as in §2.

For $q=n$, reflections of an interval of $d$ consecutive steps inside $[0,L]$ send its starting coordinate $jd$ to $(L/d-1-j)d$. Each spanning edge is reversed by endpoints, each transverse point reflected as a point. The small-cell grid and the sum in (1) are invariant. Repeating one large slab on each axis therefore selects a single original large cell uniformly among $n^4$ cells. Its indicator has $n^4$ copies if selected and present. On a target field the product of these copies tests all the distinct target cells, with their shared links. The terminal product is then exactly $\psi$. If the selected original index is outside $S$, there are no indicators.

Write $A'$ for the terminal tilted face set. The shared-face rule gives $\mathbb E |A'|=|A|$ without independence from the cell choice. For an empty indicator pattern use the signed bound (3) on $A'$. Otherwise use $|P_m^{(4)}|\le C_m^{(4)}(\beta^{-1})$ and §3. In the common signed units this gives

$$
 \begin{aligned}
 \frac{\left|\int P_m^{(4)}H_A
        \prod_{i\in S\ {\rm cells}} B_i\,d\mu_\beta\right|}{Z_4}
 &\le \exp\left(720\mathbb E |A'|-c\beta n^4\frac{|S|}{n^4}\right)\\
 &=\exp(720|A|-c\beta |S|).
 \end{aligned}
$$

The triangle inequality and the binomial theorem now yield

$$
 0\le\frac{\int\chi P_m^{(4)}H_A\,d\mu_\beta}{Z_4}
 \le e^{720|A|}(1+e^{-c\beta})^{n^4}
 \le \exp(720|A|+n^4e^{-c\beta}).
$$

This also covers $A=\varnothing$ and the full face set. The term $n^4e^{-c\beta}$ need not be bounded under the stated constraint on $\beta/\log N$.

## 5. Replay from the repository root in Bash

```sh
rev=c45a9c6b9da178d55b4981ac65f9820f07bc7c10
base=2e304602a1040db9a389b5f5fcf8d2ed04d8318c
sub=n1/research/november_majorana_transfer_20261201
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git show -s --format=%P "$rev")" = ad3f5fd426fe37eba64545ec77af347be867f221
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{cell_vacuum,box_sign,repeated_faces,unequal_slabs}_dec13.py "$sub"/check_wilson_many_line_dec12.py; do
 git show "$rev:$f" | python3 -I -B -
done
```

```text
A	n1/research/november_majorana_transfer_20261201/check_wilson_cell_vacuum_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_cell_vacuum_dec13.md
Wilson cell vacuum: 34515 exact checks
Wilson box sign: 14661 exact checks
Wilson repeated faces: 24574 exact checks
Wilson unequal slabs: 59516 exact checks
3814 finite assertions passed
```

The submitted checker has $1476+32904+128+7=34515$ assertions on cells, subset expansions, shared-face costs and exponents. The five pinned scripts total 137,080.

## 6. Independent finite calculations

The first script enumerates actual four-dimensional faces, including periodic seams. It folds all four vertices, tests every reflected small cell and counts a nonconstant set of tilted faces over all source cells. The witnesses are chosen to attain multiplicity four. Small grids here test the counting identities alone.

```sh
python3 -I -B - <<'PY'
from itertools import combinations,product
from collections import Counter
count = 0
def check(v):
    global count
    assert v
    count += 1
axes = range(4)
planes = list(combinations(axes,2))
def faces(d):
    return [(ij,x) for ij in planes for x in
            product(*(range(d+int(t not in ij)) for t in axes))]
for n,k,d in [(2,2,1),(2,2,2),(2,2,3),(4,2,1),(8,1,1)]:
    L,N = k*d,n*k*d
    cells = list(product(range(n),repeat=4))
    parts = list(product(range(k),repeat=4))
    small,large = faces(d),faces(L)
    def vertices(ij,x):
        for i,j in product((0,1),repeat=2):
            yield tuple((x[t]+i*(t==ij[0])+j*(t==ij[1]))%N for t in axes)
    def fold(u):
        return min(u%(2*L),2*L-u%(2*L))
    def source(ij,x):
        verts = list(vertices(ij,x))
        return (ij,tuple(min(fold(v[t]) for v in verts) for t in axes))
    def lift(cell,part,f):
        ij,x = f
        return (ij,tuple((L*cell[t]+d*part[t]+x[t])%N for t in axes))
    def mark(ij,x):
        return int((sum((t+2)*x[t] for t in axes)+3*ij[0]+ij[1])%7 < 3)
    copies = Counter()
    marked = 0
    for x in product(range(N),repeat=4):
        for ij in planes:
            copies[source(ij,x)] += 1
            marked += mark(ij,x)
    check(set(copies)==set(large))
    for (ij,x),m in copies.items():
        b = sum(t not in ij and x[t] in (0,L) for t in axes)
        check(m*2**b == n**4)
    chosen = Counter()
    total = 0
    for cell in cells:
        witness = tuple((k-1)*(j%2) for j in cell)
        local = set()
        for part in parts:
            sub = {lift(cell,part,f) for f in small}
            check(len(sub)==6*d*d*(d+1)**2)
            reflected = tuple(k-1-j if cell[t]%2 else j for t,j in enumerate(part))
            expected = {lift((0,)*4,reflected,f) for f in small}
            check({source(*f) for f in sub}==expected)
            half = {lift(cell,part,(ij,x)) for ij in planes for x in product(range(d),repeat=4)}
            check(len(half)==6*d**4 and half <= sub)
            if part == witness:
                chosen.update(sub)
            local.update(sub)
        check(local == {lift(cell,(0,)*4,f) for f in large})
        total += sum(m*mark(*lift(cell,(0,)*4,f)) for f,m in copies.items())
    check(total == n**4*marked)
    check(max(chosen.values()) == 4)
    check(len(chosen) <= 6*d*d*(d+1)**2*n**4)
    def energy(f):
        return 1+mark(*f)
    check(sum(m*energy(f) for f,m in chosen.items()) <= 4*sum(map(energy,chosen)))
    check(sum(m for m in chosen.values())==len(small)*n**4)
print(count,'four-dimensional face, witness, fold and tilted-label checks')
PY
```

```text
44750 four-dimensional face, witness, fold and tilted-label checks
```

The second script uses a three-state positive definite transfer with a negative entry. It enumerates all marked subsets of an eight-step cycle, keeping endpoint weights on the shared sites. It verifies the alternating trace, the unrooted Hölder inequality and the exact no-bad-event expansion. Replacing a transfer by its pointwise absolute value strictly changes both the unrestricted and the all-bad traces in these examples.

```sh
python3 -I -B - <<'PY'
import sympy as s
from math import prod
from itertools import product
from functools import lru_cache
count = 0
def check(v):
    global count
    assert v
    count += 1
n = 8
T = s.Matrix([[4,2,-1],[2,4,2],[-1,2,4]])
B = s.Matrix(3,3,lambda i,j:int(i!=j or i==1))
bad = T.multiply_elementwise(B)
good = T-bad
Q = [s.eye(3),s.diag(1,2,3)]
check(T.is_positive_definite)
check(all(x>=0 for x in good))
def trace(blocks):
    return prod(blocks,start=s.eye(3)).trace()
@lru_cache(None)
def local(i,j,b):
    M = bad if b else T
    X = Q[i]*M*Q[j]
    y = ((X.T*X)**(n//2)).trace()
    check(y==((M*Q[j]**2*M.T*Q[i]**2)**(n//2)).trace())
    return X,y
def direct(M,a):
    return trace(Q[i]**2*M for i in a)
for mask in (0,1,0x55,0x69,0x8b,0xff):
    a = [(mask>>i)&1 for i in range(n)]
    total = 0
    check(direct(T,a)>0)
    check(direct(T,a)<direct(T.applyfunc(abs),a))
    check(direct(bad,a)<direct(bad.applyfunc(abs),a))
    for word in product((0,1),repeat=n):
        blocks = [local(a[i],a[(i+1)%n],b) for i,b in enumerate(word)]
        z = trace(x for x,y in blocks)
        check(abs(z)**n <= prod(y for x,y in blocks))
        check(z == trace(Q[a[i]]**2*(bad if b else T) for i,b in enumerate(word)))
        check(sum((a[i]+a[(i+1)%n])*(n//2) for i in range(n)) == n*sum(a))
        total += (-1)**sum(word)*z
    check(total == direct(good,a)>0)
print(count,'signed trace, shared square root, Holder and exclusion checks')
PY
```

```text
4642 signed trace, shared square root, Holder and exclusion checks
```

The last script uses $\beta=2^{1760j}$ and exact floors. The values of $M$ test finite choices of the clipped moment cost in the log. The limiting argument in §3 covers any fixed such constant.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
from itertools import product
count = 0
def check(v):
    global count
    assert v
    count += 1
delta = F(1,10**6)
c0 = F(1,10**5)
check(F(9,1)/(1-F(1,2592)) < 10)
check(24*72*c0**4 <= delta**2/512)
check(F(1,128)-F(1,512)-F(1,512)==F(1,256))
for a,f in product((0,1),repeat=2):
    check(F(2*(a+f),16) <= F(1,4))
for j in (24,25,32,40):
    beta = 1<<(1760*j)
    X = 1<<(881*j)
    d = (1<<(440*j))//10**5
    L = d*(X//d)
    check((10**5*d)**4 <= beta < (10**5*(d+1))**4)
    check(d*d >= 2592 and d>=8 and L%d==0 and L<=X<L+d)
    check(L**4*(1<<(4*j)) <= beta*(1<<(1768*j)))
    for M in (1,10**6,10**12):
        error = 4*881*j+F(M*L**4,1<<(1768*j))
        check(error <= beta*delta**2/512)
        check(-beta*delta**2/128+72*6*d*d*(d+1)**2+error <= -beta*delta**2/256)
print(count,'rational exponent, floor and witness-budget checks')
PY
```

```text
43 rational exponent, floor and witness-budget checks
```

The 49,435 independent checks give 186,515 with the five pinned scripts. The comparison retains the full signed denominator. It provides no uniform absolute-to-signed vacuum ratio and no completion of physical C14 or C18.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
