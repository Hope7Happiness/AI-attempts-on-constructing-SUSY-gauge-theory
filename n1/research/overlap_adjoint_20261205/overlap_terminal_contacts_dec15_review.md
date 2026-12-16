# Technical review of an order-eight contact bound for all massless terminal degrees

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted at the stated scope.** I found no blocking defect in (1)–(5). The argument gives a sufficient condition at fixed terminal resolution, with the low-mode threshold held fixed. The positive comparison can be strict. Establishing (5) on the interacting sequence, a converse for the original words and uniformity as the terminal resolution grows remain open.

I authored neither addition. I previously reviewed distinct sites, the collision paper, simultaneous point evaluation and kernel growth. This is internal AI review without Lean elaboration. The submitted checker passed 1,382 exact checks. My independent diagnostic passed 1,054.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/overlap_adjoint_20261205/overlap_terminal_contacts_dec15.md` |
| Reviewed commit | `d3374ee8adaa2cd8a87c5371585d840d558a8fb8` |
| Reviewed tree | `f086acabd705564626abb5a54848e2aa96478eb7` |
| Sole parent, terminal distances | `fc4338c7aa4071ddbacb08315db08954652b09f3` |
| Parent tree | `b6bca7023c8a13d8672513cc9eec6253b8d05683` |
| Kernel growth | `0635345fb8ec9d40df364cd8c1fd797b563082e7` |
| Kernel-growth tree | `908bcb4b49a6e5f50566a504aa678156a4282de3` |
| Contact order | `8559b8b6f4a404d19de8111c8db56e0be763ace9` |
| Contact-order tree | `93fa45d42dac924f6ffb0b25d785a3568a9a9899` |
| Distinct sites | `93da907258df042776b5be09364ccbf1cde8d337` |
| Distinct-sites tree | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` |
| Site occupation | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` |
| Site-occupation tree | `1068fd8806f505faaac3ed2177c9cadceb1c3493` |
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` |
| Input-main tree | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` |
| Reviewed diff | Two additions against the sole parent, proof and checker |

## Pinned inputs

All files are in the subject directory. I matched the seven named input blobs and two upstream derivations at the reviewed commit. The diff from input main adds six proof and checker pairs.

| file | commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `overlap_terminal_contacts_dec15.md` | `d3374ee8adaa2cd8a87c5371585d840d558a8fb8` | `fca362c4bd76354f0482db6aa7894ef064163a3f` | `b66ba7f872b38548ec5fdf13e3b3099ac71c17b1ee516e96bac24c4535e860c3` |
| `check_overlap_terminal_contacts_dec15.py` | `d3374ee8adaa2cd8a87c5371585d840d558a8fb8` | `e3f233f0f0efc72fde300e9444a605f817bf8c57` | `da1cafaf43f56f442335156851a10e99c55091d974e23e4f938bb1b055c61e4d` |
| `overlap_terminal_distances_dec15.md` | `fc4338c7aa4071ddbacb08315db08954652b09f3` | `139cce8ec0e65a66606bf5243763abcfa37a5f0c` | `2702c7a7ce0a41b53f2b61124be888a41d08c9028cd34f2d180f9388bf5258a7` |
| `overlap_contact_order_dec15.md` | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `3bd3d50b539c55505c5c7c193ddf363a65a65d8a` | `d3445ccf08d9d37940a1f2e7e4ecb0f206fce846e64f86e6632a89fb7cec0ff5` |
| `overlap_site_occupation_dec15.md` | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `43475010d3e27577eb832d650250ca49ed5f954b` | `69f79d78eff050184dca0773da5f18409b2cba94596ae8a2a6ac9ca0ba93ed27` |
| `separated_soft_source_hierarchy.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `b967e1bfda787018888832c17bb6abfa2cb82447` | `239cc31663f272c5308388f839e50bfad37afe787e5bbb26fb3a794c321dfc93` |
| `plaquette_low_mode_count.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` | `8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219` |
| `overlap_chiral_collision_dec15.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `2707f9c1a667840613584bb2a4e78e625a6f18bc` | `2f627667ded73231db7df50fba14f92afbdb25ae4c233fac7d85d78e8669ccb8` |
| `terminal_normalization_equivalence.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` | `2c5f16f6f0785e966a2e7cea92aa8c064eb5b0356a16655db034529e13bff10d` |
| `terminal_paired_visibility.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `a6935f243e4caccd35704daf009ba82e8409b710` | `8b10cc697d1edca856e88f2a92959021dd727b7318d571bffe353204dd67fa85` |
| `physical_source_pfaffian_bound.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `91ce58e5271a3e42ddd12c4bb90feb6fa5d71b10` | `76f1d1fe5943d250276b0ce09885ee8e7152362c38b8a8ff420cd2f17ef722ef` |

I ran the following from the repository root.

```sh
git log -7 --format='%H %T %P' d3374ee8adaa2cd8a87c5371585d840d558a8fb8
git diff --name-status fc4338c7aa4071ddbacb08315db08954652b09f3 d3374ee8adaa2cd8a87c5371585d840d558a8fb8
git diff --name-status 8609bef29759ff6a5b72832e53b27aed12bca160 d3374ee8adaa2cd8a87c5371585d840d558a8fb8
python3 -I -B - <<'PY'
from hashlib import sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
subject = "d3374ee8adaa2cd8a87c5371585d840d558a8fb8"
parent = "fc4338c7aa4071ddbacb08315db08954652b09f3"
contact = "8559b8b6f4a404d19de8111c8db56e0be763ace9"
occupation = "4c34c70862bfc82025c6ef68ffc940619ce7daf4"
base = "8609bef29759ff6a5b72832e53b27aed12bca160"
folder = "n1/research/overlap_adjoint_20261205/"
for pin,name in ((subject,"overlap_terminal_contacts_dec15.md"),
                 (subject,"check_overlap_terminal_contacts_dec15.py"),
                 (parent,"overlap_terminal_distances_dec15.md"),
                 (contact,"overlap_contact_order_dec15.md"),
                 (occupation,"overlap_site_occupation_dec15.md"),
                 (base,"separated_soft_source_hierarchy.md"),
                 (base,"plaquette_low_mode_count.md"),
                 (base,"overlap_chiral_collision_dec15.md"),
                 (base,"terminal_normalization_equivalence.md"),
                 (base,"terminal_paired_visibility.md"),
                 (base,"physical_source_pfaffian_bound.md")):
    blob = git("rev-parse",pin+":"+folder+name).decode().strip()
    assert blob == git("rev-parse",subject+":"+folder+name).decode().strip()
    print(pin,name,blob,sha256(git("cat-file","blob",blob)).hexdigest())
PY
```

## Technical recheck

### 1. Uniform site bound and Gram comparison, lines 10–74

Keep the original thermal half overlap $D$, smooth gauge collar, positive Majorana exponent and physical averaging $Q_b$ at lattice side $N=32b$, $b=3^j\ge3$. Fix the physical threshold $M>0$ with $N\ge16M$. For any unit column $z$ supported on $|D|\le M/N$, normality gives $\|D^*z\|=\|Dz\|\le M/N$. The covariant Laplacian $L$ includes the time seam. For Wilson moduli $S,X$, the low-mode forms (2)–(3) and the admitted face bound give $1/\sqrt2\le S,X\le7$. Thus

$$
\begin{aligned}
L&=2DSD^*+1-(S+X)/2,\\
\langle z,Lz\rangle&\le14M^2/N^2+1-1/\sqrt2
<14/256+293/1000 .
\end{aligned}
$$

Here $(707/1000)^2<1/2$. The site occupation proof, lines 54–102, bounds the norm of the diagonal block of $(L+1/32)^{-1}$ by $157/500$ independently of $z$. Cauchy–Schwarz in the positive form of $L+1/32$ against any unit spin-color column at site $x$ yields

$$
\|z(x)\|^2
\le\frac{157}{500}\left(\frac{293}{1000}+\frac{14}{256}+\frac1{32}\right)
=\frac{951891}{8000000}=\frac18-\frac{48109}{8000000}.
$$

Apply this to every unit column in the range of the paired isometry $E$. The site projection $P_x$ has six quaternionic lines, so with $\tau=\operatorname{Tr}_{\mathbb C}/2$,

$$
\tau(E^*P_xE)\le6\frac{951891}{8000000}
=\frac{2855673}{4000000}<1 .
$$

This uses both chiralities and applies to every selected subspace. The averaging coefficient is $b^{-2}$ per transported site. Terminal distances (6) therefore applies to the unaltered $Q_b$ and the original count law of $E$. Its determinant $\det_{\mathbb H}$ counts each quaternionic eigenvalue once. For $n\ge2$ ordered positions $X_i$, let $q_{ij}$ be the squared chord of labels $i,j$ and $\delta=\min_{i<j}q_{ij}$. The weight $\Psi_n$ minimizes the product of chord powers under incident exponent budget four at each label. Choosing no edges or one shortest edge with weight four gives

$$
0\le\Psi_n\le\min(1,\delta^4),\qquad
\det_{\mathbb H}(E^*Q_b^*Q_bE)\le C_n\mathbb E_E\Psi_n .
$$

The first bound extends by zero on any coincidence. This proves (1) from the pinned Gram theorem with no gauge exception.

### 2. Fine poles, ordering and multiplicities, lines 76–141

Let $d$ be the complex dimension of the kernel. The two chiral dimensions are even, and their difference is divisible by four by the untwisted index. Their sum $d$ is divisible by four as well. Each positive squared singular value $0<u_i<1$ supplies paired plus and minus lines, with $i$ repeated as a separate line label according to multiplicity. Each quartet contributes $(\sqrt{u_i})^{4/2}=u_i$ to the product $p_{\rm red}$ of square roots of positive fine singular values. Unit singular values give one.

For $0<u_i\le M^2/N^2$ the polar identification of the two chiral spaces gives $v_i=\sqrt{(1-u_i)/u_i}$. Select $m$ plus lines in $I$ and $m$ minus lines in $J$. With $\ell_i=\mathbf1_{i\in I}+\mathbf1_{i\in J}$ the complete factors are

$$
u_i v_i^{\ell_i}=
\begin{cases}
u_i & \ell_i=0,\\
\sqrt{u_i(1-u_i)} & \ell_i=1,\\
1-u_i & \ell_i=2 .
\end{cases}
$$

Each lies in $[0,1]$. This includes a repeated selection of the same quartet across the two chiralities. The exact zero modes enter as compulsory columns, outside this formula. The paired dimension of $E_{I,J}$ is $n=d/2+2m$. At fixed cutoff the number of choices is finite. These bounded factors and the finite gauge weight give finite positive measures (2) after division by the original vacuum integral $Z_0>0$.

For (3) use all kernel and retained positive lines in $E$. Write $P_{\rm soft}$ for the projection onto the positive lines in its domain and $T$ for the stated diagonal matrix with kernel entry one and positive-line entries $\sqrt{z_\pm v_i}$. For nonnegative site arguments $z_x$ expand the shifts in

$$
\det_{\mathbb H}\!\left(P_{\rm soft}+TE^*
    \left(\sum_{x\ \mathrm{sites}}z_xP_x\right)ET\right).
$$

Each diagonal shift is affine with complementary principal determinant as its coefficient by a scalar Schur complement, also at singular matrices by continuity. Taking a shift deletes one optional line. Every unshifted positive line contributes $z_\pm v_i$ by determinant congruence. Extracting $[z_+^m z_-^m]$ and multiplying by $p_{\rm red}$ gives the full weighted count polynomial in (2). This expansion removes the square roots in the formal variables. Unitary changes of paired basis in each chiral eigenspace leave the full expression invariant. The spectral projections with the specified endpoint convention are measurable, so the gauge integral needs no choice across crossings.

Given the counts, uniform random ordering recovers the law on ordered tests, including asymmetric ones. The count polynomial at unit arguments has mass one for each selected plane. There is no extra factorial in (2). For $m=0$ on a specified pure chirality, the collision paper uses $n!$ times that same probability. With $x_b=2/(b+1)$ and $Z_N$ its ordered measure, the restricted value is $x_b^n Z_N(F)/n!$.

### 3. Original density and degree comparison, lines 143–184

For terminal complex rank $r=12\cdot32^4$, charge $C$ and $c_b=(1-b^{-1})/2$, terminal normalization gives

$$
T_b=c_b^{r/2}\operatorname{Pf}\!\left(C[D+(bc_b)^{-1}Q_b^*Q_b]\right),
\qquad
c_b(1+(bc_b)^{-1})=\frac{1+b^{-1}}2,\qquad
\frac{(bc_b)^{-1}}{1+(bc_b)^{-1}}=x_b .
$$

If $Q_b$ loses rank on the kernel, some nonzero kernel vector also lies in $\ker Q_b$. The Pfaffian and all Gram volumes containing the kernel vanish. This covers $d>r$. Otherwise write $E_0$ for the full kernel inclusion. By paired visibility, lines 7–17, and hierarchy (1), with $K_{+-}$ the full contact-subtracted inverse from minus to plus projected off $Q_b E_0$,

$$
T_b=\left(\frac{1+b^{-1}}2\right)^{r/2}
p_{\rm red}\,x_b^{d/2}\det_{\mathbb H}(E_0^*Q_b^*Q_bE_0)
\det_{\mathbb H}(1+x_b^2 K_{+-}^*K_{+-}) .
$$

The omitted fine inverse for $u_i>M^2/N^2$ has norm at most $N/M$ before the contractive projections. Each singular value changes by at most this amount upon omission. For a singular value $s\ge0$,

$$
0\le\frac{d}{ds}\log(1+x_b^2s^2)
=\frac{2x_b^2s}{1+x_b^2s^2}\le x_b,\qquad
Nx_b=\frac{64b}{b+1}\le64 .
$$

At most $r$ factors suffice, so the original determinant is at most $e^{64r/M}$ times the retained determinant. The hard-mode estimate concerns the whole positive determinant. The following degree comparison is applied after truncation.

Use the hierarchy's $A,B$ for the projected chiral image matrices with column weights $\sqrt{v_i}$. The retained transfer is $AB^*$. Write $e_m$ for the elementary symmetric polynomial of degree $m$ in quaternionic eigenvalues. The coefficient of $x_b^{2m}$ satisfies

$$
e_m((AB^*)^*(AB^*))\le e_m(AA^*)e_m(BB^*) .
$$

Indeed each square transfer minor factors through the two row Gram square roots and a middle contraction by polar decomposition. Its complex determinant modulus is bounded by the two quaternionic row Gram determinants multiplied together. Summing the squared volumes by the Gram minor expansion gives the displayed inequality, also for rank loss. Expanding the two right factors on input lines now selects $I,J$ independently. Each selected column of weight $\sqrt{v_i}$ supplies precisely $v_i$.

Eliminating the compulsory kernel Gram block in $E_{I,J}^*Q_b^*Q_b E_{I,J}$ projects each selected column orthogonally off $Q_bE_0$. Both $Q_b$ and this projection preserve chirality. The remaining Gram matrix splits into the plus and minus blocks, so the enlarged determinant is exactly the product of the kernel and two unweighted projected Gram determinants. This identity concerns each term of the upper bound. The transfer on the left still contains interference.

Multiplying by $x_b^{d/2}x_b^{2m}=x_b^n$ gives the strength in (2). Terms with $n>r/2$ have zero volume. The only $n=0$ term uses $d=m=0$ and contributes the vacuum integral before the outer factors. The other terms have $n\ge2$. Dropping $[(1+b^{-1})/2]^{r/2}\le1$, applying (1) and integrating yields

$$
\frac{\int T_b\,d\mu_\beta}{Z_0}
\le e^{64r/M}\left(1+
\sum_{\substack{4\mid d,\ m\ge0,\ 2\le n=d/2+2m\le r/2\\
\mathrm{kernel\ dimensions\ and\ pole\ degrees}}}
C_n\mu_{N,d,m}(\Psi_n)\right).
$$

Here $d\mu_\beta$ is the original gauge measure. The finite maximum of the Gram constants at fixed $r$ gives (4). The positive upper bound can retain terms even where physical projection loses rank.

### 4. Contact hypothesis and word bound, lines 186–220

For each fixed $d,m$ in (4), use $\Delta$ for the union of pair diagonals of the $n$ positions. Condition (5) requires one constant for all smooth tests supported off $\Delta$ and all stated cutoffs. The norm includes every coordinate derivative through order eight and the function itself. The contact criterion applies to these finite positive measures with derivative order eight, independently of the pole degree $m$. Its dyadic tests have uniformly bounded $C^8$ norm and increase to at least $(\delta/16)^4$ off $\Delta$. Conversely, for a separated test all derivatives through order seven vanish at a nearest pair coincidence. Taylor's integral remainder along the shortest displacement bounds $|F|$ by a constant times $\|F\|_{C^8}\delta^4$, using shortest displacement length at most $\sqrt\delta/4$. Thus (5) is equivalent to

$$
\sup_N\mu_{N,d,m}(\delta^4)<\infty .
$$

The power vanishes on every collision, including multiple intersections. The implication to (4) follows by positivity and $\Psi_n\le\delta^4$. The argument controls the integrals of the weighted tests. It does not assume a bound on the unweighted masses.

For a terminal coordinate subset $J$ of size $k$, let $I_J$ be its original unnormalized coefficient. A noise contraction on $s$ rows costs at most $c_b^{s/2}$. In the positive finite-rank comparison the remaining $k-s$ mean rows contribute

$$
((bc_b)^{-1})^{-(k-s)/2}\,b^{-(k-s)/2}=c_b^{(k-s)/2}.
$$

At most $2^k$ subsets occur. Restoring the factor in $T_b$ yields

$$
|I_J|\le2^k c_b^{(k-r)/2}T_b\le2^r3^{r/2}T_b ,
$$

since $b\ge3$. Gauge spectators of supremum norm at most one preserve this integrated estimate after division by $Z_0$. Fixed physical rows expand by finitely many exterior minors. The proof establishes sufficiency for all these words at the prescribed resolution.

## Submitted checker rerun

I ran the committed checker in isolation. It tests the positive-line expansion, saturation, Schur factors and degree comparison in the real subalgebra.

```sh
git show d3374ee8adaa2cd8a87c5371585d840d558a8fb8:n1/research/overlap_adjoint_20261205/check_overlap_terminal_contacts_dec15.py | python3 -I -B -
```

```text
{'soft': 1, 'paired isometry': 4, 'nonnegative': 384, 'unit site': 64, 'saturation': 384, 'principal': 216, 'ordinary degree': 12, 'Schur': 256, 'pole degree': 60, 'loss': 1}
1382 exact checks passed
```

## Independent exact diagnostic

I counted all closed paths through length thirty by four independent axis counts and summed the resolvent majorant with its geometric tail. The finite algebra test uses complex paired coordinates and non-real quaternionic unit matrices. I computed the original Pfaffian by skew elimination with the charge orientation fixed by its vacuum value. The small test has two positive quartets, a terminal complex rank of eight, either zero or two quaternionic kernel lines, and several coisometries. These are algebraic fixtures without a claim of realization by gauge links.

All 45 direct Pfaffian comparisons passed, including nine cases with loss of a kernel line. The degree majorization was strict in six cases. For $v=(256,1)$, $M=6$ and $N=32b$, only the first line pair is retained. The omitted operator norm is at most one. Each singular factor $\sqrt{1+x_b^2s^2}$ changes by at most $x_b$ and is at least one. Two quaternionic singular values therefore give a two-sided multiplicative factor $(1+x_b)^4$ for the determinant. The other spectra test the full finite identity. The count test uses three distinct squared strengths in each chiral variable, enough for bidegree at most two in each, and also rotates one degenerate chiral eigenspace.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import factorial as fac,prod
from sympy import Matrix,eye,zeros,diag,I,Rational as R,cancel

tests = Counter()
def check(key,yes):
    assert yes,key
    tests[key] += 1

# Count closed length 2j paths by their four individual axis counts.
p = []
for j in range(16):
    count = 0
    for a in range(j+1):
        for b in range(j-a+1):
            for c in range(j-a-b+1):
                parts = (a,b,c,j-a-b-c)
                count += fac(2*j)//prod(fac(i)**2 for i in parts)
    p.append(F(count,8**(2*j)))
    check("returns", 0<p[-1]<=p[max(j-1,0)])
rho = F(128,129)
g = (sum(z*rho**(2*j) for j,z in enumerate(p[:-1]))+
     p[-1]*rho**30/(1-rho**2))*F(32,129)
check("inverse", g<F(157,500))
c = F(157,500)*(F(293,1000)+F(14,256)+F(1,32))
check("site", F(707,1000)**2<F(1,2) and c==F(951891,8000000)<F(1,8))
check("both chiralities", 6*c==F(2855673,4000000)<1)

# Exact skew elimination, with the original positive charge orientation.
def pf(S):
    A = S.copy()
    out = 1
    for i in range(0,A.rows,2):
        j = next((j for j in range(i+1,A.rows) if A[i,j]!=0),None)
        if j is None:
            return 0
        if j!=i+1:
            A.row_swap(i+1,j)
            A.col_swap(i+1,j)
            out = -out
        z = A[i,i+1]
        out *= z
        for k in range(i+2,A.rows):
            for h in range(k+1,A.rows):
                A[k,h] = cancel(A[k,h]-(A[i,k]*A[i+1,h]-A[i,h]*A[i+1,k])/z)
                A[h,k] = -A[k,h]
    return cancel(out)

J = Matrix([[0,1],[-1,0]])
units = [eye(2),diag(I,-I),J,Matrix([[0,I],[I,0]])]
def paired(n):
    return diag(*([J]*n))
def volume(A):
    if not A.rows:
        return 1
    return pf((paired(A.rows//2)*A).expand())
def frame(n,t):
    V = Matrix.vstack(*[(i+1)*units[(i+t)%4] for i in range(n)])
    return (eye(2*n)-2*V*V.H/sum(i*i for i in range(1,n+1))).expand()
def slots(L):
    return [x for i in L for x in (2*i,2*i+1)]
def gram(Q):
    return volume((Q.H*Q).expand())

strict = 0
for kp,km in ((0,0),(1,1),(2,0),(0,2)):
    a = kp+2
    n = a+km+2
    ker = list(range(kp))+list(range(a,a+km))
    plus = [kp,kp+1]
    minus = [n-2,n-1]
    U = diag(frame(a,0),frame(km+2,1))
    check("unitary", (U.H*U).expand()==eye(2*n))
    C = diag(paired(a),-paired(km+2))
    check("orientation", abs(pf(C))==1)
    for v in ((16,16),(16,25),(256,1)):
        u = [R(1,1+w*w) for w in v]
        red = prod(u)
        D = zeros(2*n)
        for i,(l,h) in enumerate(zip(plus,minus)):
            j = slots([l,h])
            D[j[0]:j[0]+2,j[0]:j[0]+2] = u[i]*eye(2)
            D[j[2]:j[2]+2,j[2]:j[2]+2] = u[i]*eye(2)
            D[j[0]:j[0]+2,j[2]:j[2]+2] = -u[i]*v[i]*eye(2)
            D[j[2]:j[2]+2,j[0]:j[0]+2] = u[i]*v[i]*eye(2)
        check("half overlap", D.H*D==(D+D.H)/2 and (C*D).T==-C*D)
        check("vacuum", pf(C*D)/pf(C)==(red if not ker else 0))
        choices = [U[slots([0,1,a,a+1]),:]]
        if (kp,km)==(1,1):
            choices.append(eye(2*n)[slots(plus+minus),:])
        for Q in choices:
            check("coisometry", (Q*Q.H).expand()==eye(8))
            P = (Q.H*Q).expand()
            Q0 = Q[:,slots(ker)]
            G = gram(Q0)
            if G and ker:
                H = (eye(8)-Q0*(Q0.H*Q0).inv()*Q0.H).expand()
            else:
                H = eye(8)
            K = (H*Q[:,slots(plus)]*diag(v[0],v[0],v[1],v[1])*
                 Q[:,slots(minus)].H*H).expand()[:4,4:]
            B = (K.H*K).expand()
            coef = [1,B.trace()/2,volume(B)]
            for b in (3,9,27):
                x = R(2,b+1)
                cb = R(b-1,2*b)
                S = (C*(D+P/(b*cb))).expand()
                check("skew", S.T==-S)
                direct = cb**4*pf(S)/pf(C)
                source = (cb+R(1,b))**4*red*x**len(ker)*G
                check("full Pfaffian" if G else "lost kernel",
                      direct==source*sum(c*x**(2*m) for m,c in enumerate(coef)))
                if v[1]==1:
                    check("cut", u[0]<=R(6,32*b)**2<u[1])
                    keep = (v[0]*H*Q[:,slots(plus[:1])]*Q[:,slots(minus[:1])].H*H
                           ).expand()[:4,4:]
                    trunc = source*volume(eye(4)+x*x*keep.H*keep)
                    check("omission", trunc/(1+x)**4<=direct<=trunc*(1+x)**4)
            for m in range(3):
                total = 0
                sub = list(combinations(range(2),m))
                for L,Ri in product(sub,repeat=2):
                    t = prod(v[i] for i in L+Ri)
                    sel = ker+[plus[i] for i in L]+[minus[i] for i in Ri]
                    total += t*gram(Q[:,slots(sel)])
                    ell = [L.count(i)+Ri.count(i) for i in range(2)]
                    check("quartets", (red*t)**2==prod(
                        u[i]**(2-k)*(1-u[i])**k for i,k in enumerate(ell)))
                check("each degree", 0<=G*coef[m]<=total)
                strict += int(bool(G*coef[m]<total))

        if v[1]==1:
            continue
        # Compare the two count polynomials on a unisolvent grid.
        positive = plus+minus
        soft = diag(*[int(i in positive)*eye(2) for i in range(n)])
        for pattern in (list(range(1,n+1)),[i%2 for i in range(n)],[1]*n):
            Z = diag(*[w*eye(2) for w in pattern])
            A = (U.H*Z*U).expand()
            coeff = Counter()
            for size in range(5):
                for sel in combinations(positive,size):
                    ids = slots(ker+list(sel))
                    H = A.extract(ids,ids)
                    z = volume(H)
                    check("square", z>=0 and z*z==H.det(method="domain-ge"))
                    l = sum(i in plus for i in sel)
                    t = prod(v[positive.index(i)%2] for i in sel)
                    coeff[l,size-l] += t*z
            for y,z in product((0,1,2),repeat=2):
                powers = [1]*n
                for i,j in enumerate(positive):
                    powers[j] = (y if i<2 else z)*(4 if v[i%2]==16 else 5)
                T = diag(*[p*eye(2) for p in powers])
                actual = volume(soft+T*A*T)
                expected = sum(c*y**(2*l)*z**(2*h) for (l,h),c in coeff.items())
                check("count polynomial", actual==expected)
                if v[0]==v[1]:
                    W = eye(2*n)
                    W[2*kp:2*a,2*kp:2*a] = frame(2,1)
                    Y = (W.H*A*W).expand()
                    check("degenerate rotation", actual==volume(soft+T*Y*T))
            if min(pattern)==max(pattern)==1:
                for m in range(3):
                    check("no factorial", coeff[m,m]==sum(
                        prod(v[i] for i in sel) for sel in combinations(range(2),m))**2)

check("strict loss", strict>0)
print("strict degrees",strict)
print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
strict degrees 6
{'returns': 16, 'inverse': 1, 'site': 1, 'both chiralities': 1, 'unitary': 4, 'orientation': 4, 'half overlap': 12, 'vacuum': 12, 'coisometry': 15, 'skew': 45, 'full Pfaffian': 36, 'quartets': 90, 'each degree': 45, 'square': 384, 'count polynomial': 216, 'degenerate rotation': 108, 'no factorial': 24, 'cut': 15, 'omission': 15, 'lost kernel': 9, 'strict loss': 1}
1054 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
