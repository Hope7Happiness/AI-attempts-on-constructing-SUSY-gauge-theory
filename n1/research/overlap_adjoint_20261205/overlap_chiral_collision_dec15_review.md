# Technical review of fixed momentum tests for separated chiral coefficients

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted at the stated scope.** I found no blocking defect in (1)–(6). The equivalence is a theorem for finite positive measures on the unit torus at each fixed even order. The physical application takes the ordered position law and point pressure as inputs. The interacting limits in (6), a common nonzero physical pair limit and a local operator prescription remain open.

I authored neither addition. I previously reviewed the simultaneous point evaluation used upstream of point pressure. This is internal AI review. The submitted checker passed 3,956 exact checks. The independent diagnostic passed 567.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/overlap_adjoint_20261205/overlap_chiral_collision_dec15.md` |
| Reviewed commit | `ec7053edf0fb89e37615133799ac7f2784a7f169` |
| Reviewed tree | `58d0386a7049a1df93793595c45e04faa87d74a7` |
| Parent | `47960801fc0a1409411b452b904c64fcb422e450` |
| Parent tree | `dc449f76af6e27b5f645eae87880f5623df16d84` |
| Upstream point evaluation | `d86502bad3331b8e5ec7e9b2aca9520d67b41b5b` |
| Point evaluation tree | `e756d93f8d7161eb4be033d69d407540ff5e0757` |
| Ordered positions | `5fca3f95658c2a8f1e97124bda8eed37971401c4` |
| Ordered positions tree | `a4911e67fa507a56983233095036b4cfeac09ee6` |
| Input main | `b3da1888b995c2c71798c42c49218e4749b12270` |
| Input-main tree | `c764783f47d4ae75e0bda23518f7049612dbd39a` |
| Reviewed diff | Two additions against the sole parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `overlap_chiral_collision_dec15.md` | `2707f9c1a667840613584bb2a4e78e625a6f18bc` | `2f627667ded73231db7df50fba14f92afbdb25ae4c233fac7d85d78e8669ccb8` |
| `check_overlap_chiral_collision_dec15.py` | `4c2413804dc580e37be18837f946768f14c2db0b` | `9a8ffcee6099360fa75524241274fdd31027fb8656821204473858d55fba7310` |

## Pinned inputs

Point pressure is from the parent, the ordered law from the ordered positions commit, and the remaining three files from input main. I matched each blob at the reviewed commit with `git rev-parse` and hashed its `git cat-file blob` bytes. All five are in the subject directory.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `overlap_chiral_points_dec15.md` | `5c2c9c5bc4d9799a94ebcc4a0486613244929993` | `c7266286fe3fa66f729c326333b5c0380bac468239ef49f9b65a525653cac99d` |
| `overlap_chiral_positions_dec15.md` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `chiral_bilinear_separation_law.md` | `8293366e08570ef85a84c8eb35f9a8f85281594c` | `5a289b097a903b395737fb589fbdb269b5972b16143f0a41578d582174fb2a19` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |

For [Kai Xu, arXiv:2612.20720v1](https://arxiv.org/abs/2612.20720v1), I checked the supplied primary source `SYM_mass_gap.tex`, SHA-256 `0755fd7d4cfc07484c29821b153694d159a92097907ee6274a5e2828dc1f21bc`. Its local `git hash-object` is `2a30f8dea1140a81376cf0c5eaae7e7b7c48499a`. Source references below use TeX line numbers.

## Technical recheck

### 1. Ordered source and Fourier action, lines 10–76

Keep the massless thermal half overlap, original collar, positive Majorana exponent, one Weyl chirality, $N=32\cdot3^j$ and $\beta/\log N$ in a compact positive interval. For $d=2k$ ordered insertions with integer $k\ge1$ the positions result, lines 34–78 and 134–155, restricts the source to exactly $4k$ complex zero modes of that chirality. For the paired kernel frame $E$, each set $I$ of $d$ quaternionic lines has weight $|\det_{\mathbb C}E_I|$ from the corresponding rows. The weights sum to one. Setting every profile to one gives

$$
[t_1\cdots t_d]\left(\sum_{j\ \mathrm{insertion\ labels}}t_j\right)^d=d!,
\qquad
\sum_{X\ \mathrm{grid\ tuples}}B_X=d!\,p_{\rm red}
$$

on that sector. Here $B_X$ uses point indicators and $p_{\rm red}$ is the product of square roots of the positive singular values. Up to three labels may share a site. Integrating with $d\mu_\beta/Z_0$, the gauge measure in massless vacuum units, gives precisely the positive $Z_N$ of (1).

Let $\mu_N$ be $Z_N$ or a positive multiple. For a pair of labels $i<j$ and axis $\ell$, $h_{ij,\ell}$ shifts slots $i,j$ by opposite units. For integer frequency tuple $p$, let $e_p$ denote the positive-sign Fourier character in the paper and $\widehat\mu_N(p)=\mu_N(e_p)$. The pair difference $L_{ij}$ of §1 satisfies

$$
e_{p+h_{ij,\ell}}+e_{p-h_{ij,\ell}}
=2\cos(2\pi(X_i-X_j)_\ell)e_p,\qquad
L_{ij}\widehat\mu_N(p)=\mu_N(q_{ij}e_p).
$$

Here $q_{ij}$ is the sum over the four axes of two minus twice that cosine. This equality holds modulo every grid alias. The operators commute, so (2) tests multiplication by $W_d^r$ for $W_d=\prod_{i<j}q_{ij}$. Product unit Haar volume $dX$ has transform $\delta_{p,0}$.

### 2. Finite order implies (2), lines 78–137

Let $\Delta$ be the union of the pair diagonals and let $\mu_N-U_N$ obey the uniform $C^m$ bound with $U_N$ supported on $\Delta$. Assume separated convergence to $c\,dX$ with $c\ge0$ and fix an integer $r$ with $2r>m$. For the step $\chi$ of (3), zero through one and one from two onward, put $\chi_\rho=\prod_{i<j}\chi(q_{ij}/\rho^2)$. In the telescoping expansion of $1-\chi_\rho$ each term contains a factor $1-\chi(q_{ij}/\rho^2)$ supported where $q_{ij}\le2\rho^2$. On this set the first derivatives of $q_{ij}$ are bounded by $C\rho$ and its higher derivatives by constants. For any coordinate derivative of total order $s\le m$,

$$
|\partial^s q_{ij}^{\,r}|\le C_s\rho^{2r-s},\qquad
|\partial^s\chi(q_{uv}/\rho^2)|\le C_s\rho^{-s}
$$

for every cutoff pair $u<v$. Indeed each differentiated cutoff is on its own transition, and each positive derivative order $t$ of $q_{uv}/\rho^2$ there costs at most $C_t\rho^{-t}$. Leibniz gives (3) with exponent $2r-m$ even when several transitions intersect.

The cut test vanishes near $\Delta$. At fixed $N$ finiteness of $\mu_N$ and $W_d|_\Delta=0$ give the uncut measure integral as $\rho\downarrow0$. Estimate (3) gives the uncut distribution pairing on the other side. Hence

$$
\begin{aligned}
\mu_N(W_d^r e_p)&=(\mu_N-U_N)(W_d^r e_p),\\
|\mu_N(W_d^r e_p(1-\chi_\rho))|&\le C_{p,d,r,m}\rho^{2r-m}.
\end{aligned}
$$

Only the second step needs uniformity. At fixed $\rho$ apply separated convergence to the cut test, then let $\rho\downarrow0$. This proves (2) for limiting density $c\ge0$ without a uniform total mass assumption.

### 3. Converse and intersections, lines 139–242

At $p=0$, positivity and (2) bound $\mu_N(W_d^r)$ uniformly. The other frequencies then imply (4) by uniform trigonometric approximation. For smooth $F$ supported off $\Delta$, $F/W_d^r$ extends by zero, giving separated convergence.

Write $M=\binom d2$, $l=2rM$ and $\delta=\min_{i<j}q_{ij}$. For the shortest displacement $z=X_j-X_i$,

$$
16|z|^2\le q_{ij}\le4\pi^2|z|^2 .
$$

This follows from $2|z_\ell|\le|\sin(\pi z_\ell)|\le\pi|z_\ell|$ on each half interval. The degree-$l$ Taylor polynomial with cutoff $T_{ij}F$ in that displacement uses derivatives on $X_j=X_i$ and vanishes for $q_{ij}\ge1/2$, well before the boundary of the displacement chart. For $q_{ij}\le1/4$ use the integral remainder. Elsewhere the denominator in the next estimate is bounded below. Normalize the inverse powers $q_{ij}^{-(rM+1)}$ to weights $\omega_{ij}$ summing to one. For the weighted Taylor remainder $RF$ of §3, off $\Delta$,

$$
\begin{aligned}
\frac{|F-T_{ij}F|}{q_{ij}^{rM+1/2}}&\le C\|F\|_{C^{l+1}},&
\omega_{ij}&\le(\delta/q_{ij})^{rM+1},\\
|RF|&=\left|\sum_{i<j\ \mathrm{label\ pairs}}\omega_{ij}(F-T_{ij}F)\right|\\
&\le C\|F\|_{C^{l+1}}\delta^{rM+1}
\sum_{i<j\ \mathrm{label\ pairs}}q_{ij}^{-1/2}\\
&\le CM\|F\|_{C^{l+1}}\delta^{rM+1/2}.
\end{aligned}
$$

Since $W_d^r\ge\delta^{rM}$, $RF/W_d^r$ extends continuously by zero at every intersection, independently of relative collision rates. Set $RF=0$ on $\Delta$. The map $F\mapsto F-RF$ uses bounded combinations of jets through order $l$ on $\Delta$, and vanishes for separated support. Thus

$$
\begin{aligned}
U_N(F)&=\mu_N(F-RF)-c\int(F-RF)\,dX,\\
|U_N(F)|&\le C[\mu_N(1)+c]\|F\|_{C^l},\\
|(\mu_N-U_N)(F)|&\le C[\mu_N(W_d^r)+c]\|F\|_{C^{l+1}},\\
(\mu_N-U_N)(F)-c\int F\,dX
&=\int\frac{RF}{W_d^r}\,W_d^r(d\mu_N-c\,dX)\longrightarrow0 .
\end{aligned}
$$

The first bound is per cutoff. Only the second is uniform. The support assertion uses no derivatives of the weights. Taking $c=0$ for the bound alone and using the forward uncut equality at $p=0$ gives the claimed equivalence of growth conditions. For the displaced mass example, $2^N(4\sin^2(\pi/N))^r\ge2^N(16/N^2)^r\to\infty$ for fixed $r$ even though every separated test eventually misses the added mass. Exact coincidences contribute zero to (2).

### 4. Normalization and scope, lines 244–341

For nonnegative profiles $f,g$ with disjoint support and strictly positive values on nonempty open sets, choose a grid point in each open set for large $N$. Point pressure lines 25–38 and 52–67 apply to every pair. Integrating the positive lower bound over the terminal transports in product probability Haar gives

$$
A_N=\frac{Z_N(f\otimes g)}{(\int f)(\int g)}>0
$$

eventually. The ordered numerator $Z_N(F)$ at order $2k$ carries $(2k)!/Z_0$ multiplying the reduced integral of the conditional test. The denominator $A_N^k$ carries $2^k/[Z_0(\int f)(\int g)]^k$ multiplying the $k$th power of the corresponding two-point integral. These factors agree with the pair separation law, lines 12–27. Its probability transform divides by $Z_N(1)$ at order two. The reviewed $b_N(n)=Z_N(e_{(n,-n)})$ retains this total mass.

For the integer axis units $e_\ell$ and $r=1$ the pair transform has target

$$
\frac{8b_N(n)-\sum_{\ell\ \mathrm{axes}}[b_N(n+e_\ell)+b_N(n-e_\ell)]}{A_N}
\longrightarrow
8\mathbf1_{\{n=0\}}-\mathbf1_{\{n=\pm e_\ell\ \mathrm{for\ some}\ \ell\}}.
$$

Any constant in $b_N$ cancels before taking the limit. For a proposed nonzero condensate $v$ and a common insertion factor $z_N$ with $z_N^2 A_N\to v^2\ne0$,

$$
z_N^{2k}Z_N(F)=(z_N^2 A_N)^k\,\frac{Z_N(F)}{A_N^k}.
$$

At each fixed $k$ the scalar $(z_N^2 A_N)^k$ and its inverse are eventually bounded, including for complex $z_N$. Multiplying or dividing the contact distributions by this scalar preserves the order bound. Apply positivity only to $Z_N/A_N^k$. Thus (6) is equivalent to the proposed separated limits with the order bound under the stated pair hypothesis. The exponent $r$ may depend on $k$ and must work for all fixed $p$ at that order. The Fourier theorem uses the unit torus throughout.

### 5. Primary-source comparison

Xu lines 86–108 and 259–285 give (1.1) and (1.2) for the chiral gluino bilinear $S$. The Ward identity gives position independence at distinct points, and clustering in a pure supersymmetric vacuum gives the power of $v=\langle S\rangle$. For $SU(2)$ the dual Coxeter number is two. The relation $s^2-\xi=0$ with $\xi=v^2\ne0$ gives roots $v,-v$. Their equal mixture has

$$
\tfrac12(v^{2k}+(-v)^{2k})=v^{2k},\qquad
\tfrac12(v^{2k+1}+(-v)^{2k+1})=0.
$$

These equalities leave uniqueness of a vacuum per root undecided. Odd untwisted coefficients vanish at each cutoff, so multiplication alone cannot produce a nonzero one-point limit. Even moments cannot diagnose phase selection. Xu lines 716–741 and 912–923 distinguish the continuum and vacuum assumptions and use separation in noncompact directions. No thermal torus factorization or actual equal mixture is inferred here.

Xu lines 320–336 and 354–375 use the same charge $q=\bar Q_-$ in descent and in (3.6). For the directionally averaged scalar finite part $\Phi_0$ of the Wilson expansion, (3.6) requires a local operator $Y$ with $\Phi_0-\xi\mathbf1=qY$, including insertions between excited states. The bounds on $U_N$ and the numerical vacuum tests supply neither this prescription nor this identity.

## Submitted checker rerun

From the repository root I ran the committed checker directly.

```sh
git show ec7053edf0fb89e37615133799ac7f2784a7f169:n1/research/overlap_adjoint_20261205/check_overlap_chiral_collision_dec15.py | python3 -I -B -
```

```text
{'pair': 256, 'differences': 768, 'diagonals': 256, 'weights': 324, 'jets': 1584, 'division': 324, 'escaping': 12, 'ordered': 144, 'even': 144, 'odd': 144}
3956 exact checks passed
```

## Independent exact diagnostic

Restrict the chord product to one active axis, with initial phases $\pi x_j/2$ and angular velocities $v_j$ in the code. For each coincident pair the leading term of its chord square is $(v_i-v_j)^2t^2$ in the displacement parameter $t$. The first nonzero derivative order is $2r$ times the number of coincident pairs. I checked its coefficient and all lower derivatives by Laurent multiplication, including two disjoint pairs, triple and fourfold intersections.

The second check uses a two-dimensional Euclidean chart model with squared distances and a mixed monomial of total degree $2rM+1$. It tests the Taylor quotient for different shrinking scales with mass $1/W_d^r$ off the diagonals and an extra mass $10^{60}$ at exact coincidence. These are finite checks of the algebra.

```python
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb, factorial, prod

counts = Counter()
def check(key, ok):
    assert ok, key
    counts[key] += 1

# Laurent coefficients of a one-axis restriction on the torus.
def multiply(P, i, j):
    R = Counter()
    for a, u in P.items():
        R[a] += 2*u
        for sign in (-1, 1):
            b = list(a)
            b[i] += sign
            b[j] -= sign
            R[tuple(b)] -= u
    return {a:u for a,u in R.items() if u}

for d, patterns in [(2, [(0,1), (0,0)]),
                    (4, [(0,1,2,3), (0,0,1,2), (0,1,0,1),
                         (2,2,1,2), (1,1,1,1)])]:
    pairs = list(combinations(range(d),2))
    v = (2,-1,5,9)[:d]
    P = {(0,)*d:1}
    for r in (1,2,3):
        for i,j in pairs:
            P = multiply(P,i,j)
        check("translation", all(sum(a)==0 for a in P))
        for x in patterns:
            # exp(i*(pi*x_j/2 + t*v_j)), four exact phases.
            order = 2*r*sum(x[i]==x[j] for i,j in pairs)
            lead = factorial(order)*prod(
                ((v[i]-v[j])**2 if x[i]==x[j] else
                 (0,2,4,2)[(x[i]-x[j])%4])**r for i,j in pairs)
            terms = [(u, sum(n*h for n,h in zip(a,x))%4,
                      sum(n*w for n,w in zip(a,v))) for a,u in P.items()]
            for m in range(order+1):
                coeff = [0]*4
                for u,h,w in terms:
                    coeff[(h+m)%4] += u*w**m
                check("lower derivatives" if m<order else "first nonzero",
                      (coeff[0]-coeff[2],coeff[1]-coeff[3]) ==
                      (0 if m<order else lead, 0))

# Two-dimensional local model with squared Euclidean distances.
pairs = list(combinations(range(4),2))
M = len(pairs)
for r in (1,2):
    a,b = r*M,r*M+1
    for n in (8,16,32,64):
        t = Q(1,n)
        for s in (2,3,5):
            for X in ([(0,0),(t**s,-t**s),(t,t),(t+t**(s+1),t-t**(s+1))],
                      [(0,0),(t**s,t**(s+1)),(t,-t),(t**(2*s),-t**(2*s))]):
                T, q = [], []
                F = sum(x**a*y**b for x,y in X)
                for i,j in pairs:
                    x,y = X[i]
                    u,v = X[j]
                    dx,dy = u-x,v-y
                    q.append(dx**2+dy**2)
                    jet = F-u**a*v**b + sum(
                        comb(a,h)*comb(b,k)*x**(a-h)*y**(b-k)*dx**h*dy**k
                        for h in range(a+1) for k in range(b+1) if h+k<a+b)
                    check("mixed jet", F-jet==dx**a*dy**b)
                    T.append(jet)
                delta = min(q)
                weights = [z**(-b) for z in q]
                removed = sum(z*jet for z,jet in zip(weights,T))/sum(weights)
                mass = 1/prod(q)**r
                check("quotient", (mass*(F-removed))**2 <= M*M*delta)
                value = 4*t**(a+b)
                mu = mass*F + 10**60*value
                U = mass*removed + 10**60*value
                check("exact contact", mu-U == mass*(F-removed))
print(dict(counts))
print(sum(counts.values()),"exact checks passed")
```

```text
{'translation': 6, 'first nonzero': 21, 'lower derivatives': 156, 'mixed jet': 288, 'quotient': 48, 'exact contact': 48}
567 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
