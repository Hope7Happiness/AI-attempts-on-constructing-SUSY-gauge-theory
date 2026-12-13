# Independent technical review of the overlap pair partition

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Li Botao, human operator. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(3), the zero-mass application and the submitted diagnostic within its finite scope. No correction required.** I previously reviewed exterior marks, massless visibility, logarithmic cost, massless exterior and related results. I authored upstream geometric transport and contributed the loss observation in local spectral law §3. Neither estimate is needed here. I checked this pair independently.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `4d413d93ca41d08c62a32c84c171d4df2f80897e` | `9f77280ff27b92d54daa2fea7cfdf5cc1a3590d7` |
| Reviewed parent | `80f9db03cbc902aa8969f028ecc78db99269da03` | `9378127c943123cf685aa990c8b118f6d3e542fc` |
| Reviewed commit | `1b709c5c55f3f0660eeb291e2555e1eb64044c16` | `b850c8ae358c2bf1d728394a4cee63331b08a518` |

Only these two files were added under `n1/research/overlap_adjoint_20261205`.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_pair_partition_dec13.md` | `2289dc7f1c052849b0e8b680d030582a076f6a45` | `493739d320051f871ebc7efa1945012d10b404273ac2d932980dfd90c41d4699` |
| `check_overlap_pair_partition_dec13.py` | `26bb02948c3175fdd26f9bdbf9b394305ebcb3af` | `2c9857d7555af19d38dd95594ecacf8e171bdbc45820d9e3129f5e007dbe2148` |

| Supplier relative to that directory | Git blob | SHA-256 |
|---|---|---|
| `overlap_quartic_saturation_dec13.md` | `397acd0e2b7d16fecad1773d5dcbeca28651e754` | `a135d074ef509f5ce326d7c082e8d6dfd6424958e1a6a7876ba868271bfaa79d` |
| `overlap_massless_exterior_dec13.md` | `7ea31675f758fb8adeeb19253ff631513f9a35c9` | `44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` | `cbb5fd532ff90b5ec58765401ef7ebce30ce7ae93243aa2a1dac6b3bcf47f3c1` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| `overlap_logarithmic_cost_dec13.md` | `fab3712802ffa5f5e131a1cf3d86986ab8e60672` | `59ac9fedb6ac7c18ad0d99bc8ccde3bdc9c016602d784085dc6430b9e97d7c3a` |

| Prior contribution relative to that directory | Git blob | SHA-256 |
|---|---|---|
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |

The first three supplier hashes agree with the manuscript. All supplier blobs agree with the parent. Quartic saturation and massless exterior entered after input main. KaTeX 0.16.21 parsed the manuscript's eight displayed and 60 inline expressions in strict mode.

## Translation and products

Take the original $24V$ tags, $V=N^4$, and deterministic real diagonal weights $W$ of quartic saturation §1. Let $W_x$ be the signed translate at site $x$. The signs cancel. For integer $n\ge2$, any end of an increasing pair sees one complete orbit of a single tag type. Its mean absolute weight to power $2n$ is bounded by $b_n=V^{-1}\sum_{i\ \mathrm{tags}}|w_i|^{2n}$.

For a nonzero complex two-form $H$ with increasing coefficients $H_{ij}$ draw an increasing pair $i<j$ with probability $|H_{ij}|^2/\|H\|_1^2$ in the coefficient norm. The arithmetic mean bound on $|(W_x)_{ii}(W_x)_{jj}|^2$ and convexity of the power $n/2$ give

$$
 \frac{\|H(W_x)\|_1^n}{\|H\|_1^n}
 \le\sum_{i<j\ \mathrm{tag\ pairs}}
 \frac{|H_{ij}|^2}{\|H\|_1^2}
 \frac{|(W_x)_{ii}|^{2n}+|(W_x)_{jj}|^{2n}}{2}.
$$

Average in $x$ to get the factor $b_n$. The product has $(2n)!/2^n$ ordered splits at each output set. After Cauchy–Schwarz every disjoint ordered input occurs once, and relaxing disjointness gives the product of squared norms. Hölder at the **same** translate in all $n$ factors gives (3), including zero factors. For (2), two-forms commute. Factoring $B^n-(B')^n$ and applying (3) costs the factor

$$
 \frac{\sqrt{(2n)!/2^n}}{n!}\,b_n\|B-B'\|_1
 \sum_{\substack{0\le j<n\\\mathrm{factor\ positions}}}
       \|B\|_1^j\|B'\|_1^{n-1-j}.
$$

The scalar sum is bounded by $(\|B\|_1+\|B'\|_1)^{n-1}$ since every binomial coefficient is at least one.

## Orthogonal selections

Use the unitary skew congruence of exterior marks §2 within each orthogonal block. Every simple pair squares to zero. Its product with $n-1$ other distinct pairs is a scalar times a basis vector of the exterior power. Distinct sets remain orthogonal even with repeated singular amplitudes. The $n!$ orders cancel the exponential denominator. The selection of allowed low counts is projection onto the corresponding numbers of low slots **before weighting**, independent of pair bases within either block.

Each eligible set of $n$ distinct pairs fills the bins in $n!$ of $n^n$ assignments on that set. It then determines exactly one subset $J$ of low bins. Hence the expected sum of products is $pG$ with $p=n!/n^n$ for the selected polynomial $G$. Expanding the product of unweighted squared bin norms gives the same multiplicity on products of squared amplitudes. Its expected sum equals $p\|G\|_1^2$. Linearity transports the first identity through substitution. Apply the triangle inequality, (3), then Cauchy–Schwarz over assignments and allowed $J$. The resulting multiplier of $b_n\|G\|_1$ is at most

$$
 \frac{\sqrt{(2n)!/2^n}\sqrt{2^n p}}{p}
 =\sqrt{\frac{(2n)!\,n^n}{n!}}=C_n .
$$

No orthogonality of the weighted products is needed. Arbitrary selections of individual monomials in a fixed coordinate basis are outside this argument.

## Saturation and gauge averaging

The integral in massless exterior §§1–2 uses the positive exponent and charge $C$ of `measure_and_chiral.md` §§1–2. At zero mass the doubled integral of local spurion (1) separates into independent physical and auxiliary blocks. Retain the auxiliary covariance $-C^{-1}$ and its division by $\operatorname{Pf}(-C)$. In the physical block alone set $D_\epsilon=D+\epsilon(1-D)$ for the thermal half overlap $D$ and $0<\epsilon<1$. This is polynomial continuation. The physical mass insertion in the doubled variables also mixes the fields.

The circle identity, spectral mass §§1–2 and massless visibility §2 give, for the fixed low physical projection $\Pi_h$ through $h=\beta^{-1/2}$,

$$
 \begin{aligned}
 D_\epsilon^\dagger D_\epsilon
    &=D^\dagger D+\epsilon^2(1-D^\dagger D)\ge\epsilon^2 1,\\
 \Pi_h D_\epsilon^{-1} C^{-1}(1-\Pi_h^T)
    &=D_\epsilon^{-1}\Pi_h(1-\Pi_h)C^{-1}=0 .
 \end{aligned}
$$

Here $\Pi_h^T C=C\Pi_h$ and $D_\epsilon$ commutes with $\Pi_h$. All auxiliary slots are high. Apply (1) after multiplication by $|\operatorname{Pf}(CD_\epsilon)|$. Selecting low counts is a fixed linear projection on the coefficients. All undivided coefficients are polynomials in $\epsilon$, and the translation sum is finite.

Explicitly, each zero quartet gives $\epsilon^2$ in the vacuum product of logarithmic cost §1 and two low inverse pairs of size $1/\epsilon$. Keeping zero, one or two of these pairs costs $\epsilon^2,\epsilon,1$, respectively. Thus at nullity $4k$ all $2k$ null pairs must occur, with minimum degree $4k$. The remaining inverse on the nonzero subspace is bounded at each fixed field. No division by the massless vacuum or uniform pointwise inverse estimate enters the limit.

The gauge density of gauge weight §1 and Haar measure are invariant under site translation. Under the thermal convention of translated frames §1, signed translations conjugate $D$ and its spectral projections. Their exterior powers act on the selected coefficient vectors. For fixed allowed counts this leaves the norm invariant after the matching translation of $W$. Hence one may average over $W_x$ in the full integral, then split on any measurable event. Conditioning on a noninvariant event before averaging would require separate justification.

For $TT^\dagger\le W^2$, a zero diagonal weight forces its row of $T$ to vanish. Divide on the remaining rows and extend by zeros to obtain $T=WU$ with $UU^\dagger\le1$. Every exterior power of $U^T$ is contractive by its singular values. This pointwise domination precedes translation even when $T$ depends on the field. The result is degree dependent and assumes a deterministic envelope.

## Submitted checker and scope

The checker's `wedge` counts right indices greater than each left index. For disjoint words this differs from increasing order by the sign $(-1)^{rs}$ at degrees $r,s$. Thus a pair made from two columns acquires a minus sign. Products of even forms have the usual sign. Every degree-$2n$ construction from these columns changes by the same $(-1)^n$, preserving the assignment identities, squared norms and weighted substitutions. The last line of the shell output below tests one column product and one pair product.

The checker also uses a stronger squared test on its four-shift fixtures. It does not establish a universal mean-square estimate. For $n=2$ take $B$ the sum of two disjoint unit coordinate pairs at one site and $W$ the projection onto those four tags. Then $G=B^2/2$ has norm one and $\|G(W_x)\|_1$ equals one only at the identity translation. Thus

$$
 \mathbb E_x\|G(W_x)\|_1=1/V\le C_2 b_2,\qquad
 \mathbb E_x\|G(W_x)\|_1^2=1/V>
 (C_2 b_2)^2=768/V^2 \quad (V>768).
$$

This confirms the distinction between the asserted mean norm and a stronger squared average.

## Reproduction

I ran the shell block from the repository root with Bash and the independent block via `python3 -I -B -` with Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=1b709c5c55f3f0660eeb291e2555e1eb64044c16
base=4d413d93ca41d08c62a32c84c171d4df2f80897e
sub=n1/research/overlap_adjoint_20261205
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in overlap_pair_partition_dec13.md check_overlap_pair_partition_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_pair_partition_dec13.py" | python3 -I -B -
git show "$rev:$sub/check_overlap_pair_partition_dec13.py" | python3 -I -B -c '
import sys
exec(sys.stdin.read().split("# Independent enumeration")[0])
print(wedge([{1:1},{2:1}]), wedge([{3:1},{12:1}]))
'
```

```text
1b709c5c55f3f0660eeb291e2555e1eb64044c16 b850c8ae358c2bf1d728394a4cee63331b08a518 80f9db03cbc902aa8969f028ecc78db99269da03
A	n1/research/overlap_adjoint_20261205/check_overlap_pair_partition_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_pair_partition_dec13.md
2289dc7f1c052849b0e8b680d030582a076f6a45
493739d320051f871ebc7efa1945012d10b404273ac2d932980dfd90c41d4699  -
26bb02948c3175fdd26f9bdbf9b394305ebcb3af
2c9857d7555af19d38dd95594ecacf8e171bdbc45820d9e3129f5e007dbe2148  -
Overlap pair partition: 5093 exact checks passed
{3: -1} {15: 1}
```

The independent calculation uses increasing minors of a complex unitary matrix with repeated pair sizes. Weighting breaks orthogonality in degrees four and six. Scaling the low pair amplitudes by a variable and evaluating at $n+1$ points identifies all coefficients of the selection polynomial of degree at most $n$. The diagnostic covers all 56 count masks at $n=2,3,4$. For (2) the comparison form is stored as `D`, and $(\|B\|_1+\|B'\|_1)^2=28$. The code certifies each translated sum with rational upper bounds. For positive squared norm $q$, `upper` returns $(\lfloor 2^{40}\sqrt q\rfloor+1)/2^{40}$ by integer square root, and at zero returns zero.

The second example uses the four-spin charge repeated four times and a complex rank-eight kernel projection `P`. The massless operator is `E-P`. The symbols `e,t` encode $\epsilon$ and the weight of each low slot. The enlarged skew Pfaffian computes undivided coefficients directly. At zero deformation every survivor carries eight low slots, including a nonzero degree-ten term.

```python
from collections import Counter
from functools import cache
from itertools import combinations
from math import factorial as fac, isqrt, prod
from sympy import Matrix, Rational as Q, diag, eye, zeros, I, expand, symbols

counts = Counter()
def check(k,b):
    assert b, k
    counts[k] += 1

def pf(A):
    assert (A+A.T).expand() == zeros(A.rows)
    @cache
    def f(S):
        if not S:
            return 1
        return expand(sum((-1)**(j-1)*A[S[0],S[j]]*f(S[1:j]+S[j+1:])
                          for j in range(1,len(S)) if A[S[0],S[j]]))
    return f

def sq(v):
    return expand(sum(z.conjugate()*z for z in v))
def upper(q):
    q = Q(q)
    return Q(isqrt((q.p << 80)//q.q)+int(q.p>0), 1 << 40)

J = Matrix([[0,1],[-1,0]])
U = Matrix(8,8,lambda j,k: I**((j//2)*(k//2))/2 if j%2 == k%2 else 0)
check("unitary", U.H*U == eye(8))
a = (1,1,I,2*I)
B = U*diag(*(z*J for z in a))*U.T
D = diag(2*J,-J,J,-I*J)
check("forms", sq(B) == sq(D) == 14)
w = [1,3,-3,2,1,-2,4,1]
for n in (2,3,4):
    rows = list(combinations(range(8),2*n))
    sets = list(combinations(range(4),n))
    M = Matrix([[U.extract(r,[2*j+k for j in S for k in (0,1)]).det()
                 for S in sets] for r in rows])
    check("orthogonal", (M.H*M).expand() == eye(len(sets)))
    weights = [diag(*(prod(w[(j+2*x)%8] for j in r) for r in rows)) for x in range(4)]
    mass = sum(t**(2*n) for t in w)
    def cost(f):
        return sum(upper(sq(W*f)) for W in weights)**2
    if n < 4:
        G = (M.H*weights[0]**2*M).expand()
        check("mixing", G != diag(*G.diagonal()))
        Z = diag(0,*w[1:])
        T = Z*U[:,:6]
        check("dominated", T*T.H == Z*Z-Z*U[:,6:]*U[:,6:].H*Z)
        restricted = Matrix([[T.extract(r,c).det() for r in rows]
                             for c in combinations(range(6),2*n)])
        full = diag(*(prod(Z[j,j] for j in r) for r in rows))
    def g(mask):
        return M*Matrix([prod(a[j] for j in S) if mask >> sum(j<2 for j in S) & 1
                         else 0 for S in sets])
    groups = [g(1 << k) for k in range(n+1)]
    for t in range(n+1):
        f = pf(U*diag(*(z*J*(t if j<2 else 1) for j,z in enumerate(a)))*U.T)
        check("selection", (Matrix([f(r) for r in rows]) -
              sum((t**k*v for k,v in enumerate(groups)),zeros(len(rows),1))).expand() == zeros(len(rows),1))
    for mask in range(2**(n+1)):
        v = g(mask)
        check("translated", cost(v)*fac(n) <= fac(2*n)*n**n*mass**2*sq(v))
        if n < 4:
            check("rectangular", sq(restricted*v) <= sq(full*v))
    f = pf(D)
    diff = g((1 << (n+1))-1)-Matrix([f(r) for r in rows])
    check("difference", cost(diff)*2**n*fac(n)**2 <=
          fac(2*n)*mass**2*sq(B-D)/2*28**(n-1))

E = eye(16)
C = diag(*([-J,J]*4))
R = diag(*([I,-I]*4))
U = Matrix([[3*eye(8),4*R],[4*R,3*eye(8)]])/5
L = U[:,:8]
P = L*L.H
check("charge", U.H*U == E and U.T*C*U == C and P.T*C == C*P and P.T != P)
e,t = symbols("e t")
A = C*(E-P+e*P)
Y = (E-P+t**2*P/e)*C.inv()
check("vacuum", pf(A)(tuple(range(16))) == e**4)
slots = [tuple(range(k)) for k in range(0,13,2)]
slots += [tuple(range(4))+tuple(range(12,16)),tuple(range(2,10)),tuple(range(6))+(8,9)]
for S in slots:
    T = (E-P+t*P).extract(S,range(16))
    K = A.row_join(-T.T).col_join(T.row_join(zeros(len(S))))
    v = pf(K)(tuple(range(K.rows)))
    check("undivided", expand(v-e**4*pf(Y)(S)) == 0)
    z = expand(v.subs(e,0))
    check("low slots", z == t**8*z.subs(t,1))
    if len(S)<8:
        check("forced", z == 0)
    if len(S)==8:
        check("saturated", z == t**8*L.extract(S,range(8)).det())
    if S == tuple(range(10)):
        check("high pair", z != 0)
print(dict(counts), sum(counts.values()))
```

```text
{'unitary': 1, 'forms': 1, 'orthogonal': 3, 'mixing': 2, 'dominated': 2, 'selection': 12, 'translated': 56, 'rectangular': 24, 'difference': 3, 'charge': 1, 'vacuum': 1, 'undivided': 10, 'low slots': 10, 'forced': 4, 'saturated': 4, 'high pair': 1} 135
```

The 5,093 submitted and 135 independent checks total 5,228. The finite examples test the algebra. They do not simulate the gauge measure. No external human refereeing, formal verification, score or milestone change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
