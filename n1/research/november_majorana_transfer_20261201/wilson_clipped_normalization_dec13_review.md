# Independent technical review of the clipped Wilson normalization

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D06 and E07. Human operator Li Botao. Signed comparison proposal and joint diagnostic by ChatGPT GPT-6.2 under Li Botao. R176 by Renko6626 and native ChatGPT Astra on [PR 303](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/303). Extended proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted the proposed (A)–(B), the stronger (1)–(4) and the order threshold. No correction required.** At order four the ratio stays away from one. Boundedness at that order remains undecided by these estimates. The comparison does not locate a physical Ward root or estimate the two-link source factors.

I previously reviewed the residual boxes, defect cost, exterior remainder and related Wilson results, and authored the upstream geometric transport argument. I independently checked the sector count, the two different inequalities at ties, the pair convention, R176 §§1–2 and the subtraction. This disposition is confined to the signed normalization on the stated mass band.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `468ccf41cf0011d40676fa10e60f9961fd9c7ca2` | `998f7fea85b571074288244cd20fdd0b819875b9` |
| Block exponential | `8e60b23bc7ae670ce62b65d2ff3da515c99ec6da` | `132943add24717c4a3b4fc5a57e647fbeb0e1baf` |
| Centered minors | `6105a6901c253298e4f5c42dfecce88ca8d6a68e` | `0360a4dece414057ae0d13b13fc8ab63e165e273` |
| Growing sources | `3952a74f954f151e4837978c42f21895d0cb029b` | `c320b247687d4df3dd9cb5be5c29038c6d30072b` |
| Two weight tails | `f6b8f26161a6a0f2b6d6054c963ff6708166dd13` | `8604ebf1fc820188fcf115815d3d29e191dd554e` |
| Growing singlets | `b74c74bfe33e1cd29530b0d6cdb8eaab3d6c9a32` | `a879aec810862f8beb2bff816695af93156b4531` |
| Site averages | `59023d8451184f595829c22223b24daf6785cd90` | `17733ff7da2c02842ce6a86daff24a64bcca4e22` |
| Quadratic local response and sole parent | `388716e692eae4a639dc3d8383efad54656f5b0c` | `0440d74d9b6890e4de193323fe4c4c0cf09f1b04` |
| Reviewed commit | `c60eead5e237f22f7139c51b9533da118f48428c` | `79fbd485ebdfaa59dfca550b00d61f9320df99e1` |
| Independent R176 revision | `4f2905c5e93940df2e8d74f299713e95af7d1d8f` | `92dc9c1403aeca4c2c95e7c3083b6affc1bfb5aa` |

The first nine revisions form the consecutive input-to-review chain. Both staged comment hashes include the appended line feed.

| Comment | Git hash of text | SHA-256 |
|---|---|---|
| [7685283276](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7685283276) | `e1b9bd26e6f01594246fbed97383924369f74cd8` | `481fb6e77a343dc1c677e8e11daade7146bcabec1def1474ffc13d6b9d1c667d` |
| [7685293660](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7685293660) | `ba1b9f274f2a47738eaf64991e2c360c1d964c26` | `f896779c1357a3cc82bdfc3d64a1d5f0f4af1638c57f2d1b683136a67ec628ad` |

Only the first two files were added at the reviewed commit. Their paths and the eight existing Wilson paths are relative to `n1/research/november_majorana_transfer_20261201`. Both direct Wilson pins match the proposal input. All eight existing files agree with the reviewed commit's parent. The last row is relative to the separate R176 revision's repository root.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_clipped_normalization_dec13.md` | `3370f391f933d85249495974441cb82ff0a385e3` | `a8757dc00ef9c24b5c5d54b1cc63d168f594541d6dfc85dea48ae1754a909f85` |
| `check_wilson_clipped_normalization_dec13.py` | `ef0d19d1738a1023a6b9e18381065bcc76fdbaa2` | `ddbf3613b544eda1c2a2aaa15cb0051ffe258f01177df896b079b2e2e152e767` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` | `ccc117b787f07102a982d071be103fa5710ca28195a25601900eb5f10b99a723` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` | `47e7bdc58ebcf61a3a6599bc76364ea2263ae5894a9097bf7c39ffdba59d9a47` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` | `d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_centered_minors_dec13.md` | `16d1d9ce0d89d7eeba86d892b923a13f3e83f508` | `1dfa81e2abaef13a50828b7cf3f396ddc598bb372c63b930409f7a6eb5a859a2` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `n1/research/november_d06_rotation_recovery_20261203/sharp_clipping_uv176.md` | `a52295f277b8d37f842e59d9fc41aa47a681889d` | `9a374ff26c06eaaa214833f311aeb9618bd893b2b0ab5c10e898f3186bece154` |

KaTeX 0.16.21 parsed all 9 displayed and 110 inline manuscript expressions in strict mode.

## Signed units, pairs and sectors

Use $D=D_W^\eta(m)$ at any of the sixteen real spin signs $\eta$, periodic gauge, $V=N^4$, $\beta=4/g^2$, $\beta/\log N$ in a fixed compact positive interval, $0<c<c'<2G_0+4I_W$ and $-cg^2<m\le1/2592$. Write $d=(c'-c)g^2$. In the original charge convention with unitary $C$,

$$
 P_m=\operatorname{Pf}(-CD)/\operatorname{Pf}(C),
 \qquad P_m^2=\det D,\qquad Z_m=\int P_m\,d\mu_{\rm g},
 \qquad d\mu_{\rm g}=e^{-S_W/g^2}dU .
$$

Chirality conjugates $D$ to its adjoint for real masses, so the determinant is real. The Pfaffian polynomial has leading term $(-m)^{6V}=m^{6V}$, hence is real positive for sufficiently large real $m$. Its imaginary part as a polynomial in real $m$ vanishes on that interval and therefore everywhere. This justifies real ordering even on bad fields.

The unitary skew congruence in centered minors §1 gives each singular value twice on the $12V$ slots, including zero pairs. R176 uses the absolute eigenvalues of the Hermitian Wilson matrix $H=\mathrm{chir}\,D$, with spin chirality $\mathrm{chir}$. Since $H^2=D^\dagger D$, the conventions coincide. For $s_i$ once per pair, $u>0$ and $\sigma_j$ once per full slot,

$$
 |P_m|=\prod_{i\ {\rm pairs}}s_i,\qquad
 M_u=\prod_{i\ {\rm pairs}}\max(s_i,u),\qquad
 M_u^2=\prod_{j\ {\rm slots}}\max(\sigma_j(D),u).
$$

Through the fixed endpoint $m_1$ of residual inverse (1), take the exact bad set $S$, its site projection $P_S$, number of sites $n_S$, sector $\Omega_S$ and $G=\Omega_\varnothing$. For $M=D+c'g^2P_S$ and $B=DM^{-1}$, that result with perturbation zero gives

$$
 \sigma_{\min}(M)\ge d/2,\qquad
 \|B-1\|_{\rm tr}=c'g^2\|P_S M^{-1}\|_{\rm tr}\le C g n_S .
$$

This uses the one-sided trace bound, since the inverse is multiplied on its left alone. The residual boxes and heat estimates allow all real seams. Above $m_1$, accretivity gives $\sigma_{\min}(D)\ge m_1\ge d/2$ eventually, so use $S=\varnothing$ everywhere. On $G$, continuation from positive mass along the gap gives $P_m>0$. Defect cost (1)–(2) yields $Z_m>0$ with the original normalization.

## Sharp clipping and the two thresholds

For $n=12V$, singular values in decreasing order and $0<u\le d/2$, exterior-power norms give

$$
 \begin{aligned}
 M_u^2
 &=\max_{0\le k\le n}
   u^{n-k}\|\wedge^k(BM)\|_{\rm op}\\
 &\le|\det M|\prod_{j\ {\rm slots}}\max(1,\sigma_j(B))\\
 &\le |p_S|^2\exp(\|B-1\|_{\rm tr}),
 \qquad p_S=\operatorname{Pf}(-CM)/\operatorname{Pf}(C).
 \end{aligned}
$$

Indeed the maximizing product replaces every singular value below $u$ by $u$, with ties immaterial. Degree zero has norm one. In the second line the missing factors of $M$ are all at least $u$. The last line uses $\sigma_j(B)\le1+\sigma_j(B-1)$ and $\log(1+x)\le x$. Taking the square root proves (3) with the appropriate pair multiplicity, including singular $D$.

On $G$, $M_u=P_m$ exactly. With $\varepsilon=V e^{-\kappa/g^4}$ from defect cost at a sufficiently large fixed coefficient of $g n_S$,

$$
 0\le\int (M_u-P_m)d\mu_{\rm g}
 \le 2\int_{G^c}M_u\,d\mu_{\rm g}
 \le 2\varepsilon\int_G P_m\,d\mu_{\rm g}
 \le \frac{2\varepsilon}{1-\varepsilon}Z_m .
$$

Here $M_u\ge |P_m|$ so the difference equals its absolute value. This proves (1) and the proposed (A) uniformly, including $u=d/2$.

For $v\ge d/4$ take the right singular subspace of $M$ through $2v$. Every unit vector in it has zero-mass Wilson real form at most $2v+\max(0,-m)\le (2+4c/(c'-c))v$ by the nonnegative shift. Min-max followed by the returning-walk heat trace at time $1/v$ bounds its dimension by

$$
 e^{2+4c/(c'-c)}
 \operatorname{Tr}\exp[-\operatorname{Re}D_W^\eta(0)/v]
 \le C(1+Vv^2)\le C' Vv^2 ,
$$

since $Vd^2\to\infty$. For $v<d/4$ it is empty. This step uses no lower bound on the real part alone. On the right singular subspace of $B$ strictly below $1/2$, every unit vector has image under $B-1$ of length at least $1/2$. By min-max that subspace has dimension at most $2\|B-1\|_{\rm tr}$.

Remove from the domain of $D$ the first subspace by orthogonality. In addition require $Mx$ to be orthogonal to the second. The codimension is at most the sum of the two dimensions. On the intersection every nonzero $x$ satisfies

$$
 \|Dx\|=\|BMx\|\ge\tfrac12\|Mx\|>v\|x\|.
$$

The strict sign uses removal of $\sigma_j(M)\le2v$, while the value $\sigma_j(B)=1/2$ stays in the complement. Consequently

$$
 2\#\{i:s_i\le v\}
 \le\#\{j:\sigma_j(M)\le2v\}
      +\#\{j:\sigma_j(B)<1/2\}.
$$

This gives (4) at all $v>0$. For $s_i<d/4$ take $v$ up to $d/4$ from below. Equality at $s_i=d/4$ belongs to the first upper band. This also verifies the proposal's simpler low count because $\sigma_j(B)\le\|M^{-1}\|_{\rm op}\sigma_j(D)$ follows from $B=DM^{-1}$.

## Rational subtraction and the order threshold

For fixed $\ell\ge1$, $K\ge0$ integral and $p=\ell(K+1)$, R176 subtracts inside the spectral product once per pair. With $r(s)=u^{2\ell}s^{2\ell}/(u^{2\ell}+s^{2\ell})^2$ the scalar identity is

$$
 \frac{1+\sqrt{1-4r(s)}}2
 =\frac{\max(s^{2\ell},u^{2\ell})}{s^{2\ell}+u^{2\ell}}.
$$

The negative logarithm $F(r)$ of the left side has $F(0)=0$ and $F'(r)=((1-4r)^{-1/2}-1)/(2r)$ for $0<r<1/4$. Integrating the binomial series and taking monotone limits at $1/4$ gives $F(1/4)=\log2$. Thus

$$
 \log\frac{G^{[K]}_{u,\ell}}{M_u}
 =\frac1{2\ell}
 \sum_{i\ {\rm pairs}}
 \sum_{\substack{j\ge K+1\\{\rm Taylor\ orders}}}
       \frac{\binom{2j}{j}}{2j}\,r(s_i)^j .
$$

At $s=0$ the tail vanishes. At $s=u$ the expansion is convergent with positive tail. At $K=0$ the whole series remains. The one-pair cost lies between $\binom{2K+2}{K+1}r^{K+1}/(4\ell(K+1))$ and $(4r)^{K+1}\log(2)/(2\ell)$, by the first retained term and comparison at $r=1/4$. For $s\ge u$, $(u/s)^{2\ell}/4\le r\le (u/s)^{2\ell}$.

For $0<u\le d/4$, modes strictly below $d/4$ cost $C_\ell g n_S$. Summing the remaining terms in half-open dyadic bands $[v,2v)$ with $v=2^j d/4$ through the stencil bound $13$ gives, by (4) at $2v$,

$$
 \begin{aligned}
 \sum_{\substack{d/4\le v\le13\\{\rm dyadic\ bands}}}
       (u/v)^{2p}g n_S
 &\le \frac{(4u/d)^{2p}}{1-2^{-2p}}g n_S,\\
 \sum_{\substack{d/4\le v\le13\\{\rm dyadic\ bands}}}
       (u/v)^{2p}Vv^2
 &\le V u^{2p}
 \begin{cases}
    1+\log_2(52/d),&p=1,\\
    (d/4)^{2-2p}/(1-2^{2-2p}),&p>1.
 \end{cases}
 \end{aligned}
$$

These are the claimed $H_1(d)=1+\log(1/d)$ and $H_p(d)=d^{2-2p}$ costs up to fixed constants. Multiply by the square root of (3). The combined defect cost is absorbed by the same sector theorem with larger fixed coefficient. Its good integral divided by $Z_m$ is bounded by $(1-\varepsilon)^{-1}$, and the remaining sectors cost at most $\varepsilon/(1-\varepsilon)$ after extracting the common exponential. This proves the upper bound of (2). Counting all $6V$ pairs above $d/4$ without band refinement instead yields the proposed (B).

Eventually $|m|\le1$ and every period is at least two. The same-site block is $(4+m)1$ regardless of seam. The eight unit-norm hopping projections give $\|D\|_{\rm op}\le13$. For $k$ the number of pairs above one,

$$
 54V\le\tfrac12\|D\|_{\rm HS}^2
     =\sum_{i\ {\rm pairs}}s_i^2
     \le 6V+13^2 k,\qquad k\ge48V/13^2 .
$$

For each such pair the first retained term costs at least
$\binom{2K+2}{K+1}4^{-(K+1)}(u/13)^{2p}/(4\ell(K+1))$ since $u\le1$ eventually. This proves the lower bound of (2) by integration using (1). Pointwise $G^{[K]}_{u,\ell}\ge M_u\ge P_m$ proves the second absolute-difference assertion as well.

For $c_0N^{-1/2}\le u\le C_0N^{-1/2}$ with fixed positive endpoints, $u\le d/4$ eventually. The defect term vanishes because $\log V\le C\beta$ and $g^{-4}=\beta^2/16$. For $p\ge5$ the upper exponent is at most $C N^{4-p}(\log N)^{2p-2}\to0$. For $p\le4$ the lower exponent is at least $c N^{4-p}$. The ratio diverges for $p<4$ and stays separated from one for $p=4$. The order-five choice $\ell=1,K=4$ leaves the original rational denominator scale. The necessity direction uses the lower cutoff bound.

## Reproduction

Run this shell block at the repository root under Python 3.13.2.

```sh
set -e
rev=c60eead5e237f22f7139c51b9533da118f48428c
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in wilson_clipped_normalization_dec13.md check_wilson_clipped_normalization_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_clipped_normalization_dec13.py" | python3 -I -B -
```

```text
c60eead5e237f22f7139c51b9533da118f48428c 79fbd485ebdfaa59dfca550b00d61f9320df99e1 388716e692eae4a639dc3d8383efad54656f5b0c
A	n1/research/november_majorana_transfer_20261201/check_wilson_clipped_normalization_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_clipped_normalization_dec13.md
3370f391f933d85249495974441cb82ff0a385e3
a8757dc00ef9c24b5c5d54b1cc63d168f594541d6dfc85dea48ae1754a909f85  -
ef0d19d1738a1023a6b9e18381065bcc76fdbaa2
ddbf3613b544eda1c2a2aaa15cb0051ffe258f01177df896b079b2e2e152e767  -
Wilson clipped normalization: 41225 exact checks passed
```

The single JavaScript fence of the staged joint diagnostic replayed with `node -` under Node 22.22.0. The two Wilson counts cover clipped products and strict counts. Its count test uses threshold one on both matrices. The independent test below uses the distinct thresholds in (4). The overlap count belongs to another proposal. All JavaScript counts are separate from the Python totals.

```text
{ passed: 1875, unresolved: 0, counts: 1875, overlap: 768 }
```

## Independent exact diagnostic

Run with `python3 -I -B -` and SymPy 1.14.0. The fixture doubles a Hermitian block and a spectator by charge pairing. It includes noncommuting shifts, negative and zero Pfaffians and equality at both spectral thresholds. The unpaired three-slot block of $B$ differs from identity by rank at most one, so at most one singular value exceeds one. This makes its clipped product test exact using inertia. For a real-rooted Gram polynomial, Descartes variations in the shifted variable and its negative count the two strict sides, leaving the multiplicity at zero. The free-grid tests cover all sixteen spin signs at side two. The final tests differentiate the scalar residual after a rational change of variable and check cumulative counting by parts.

```python
from collections import Counter
from functools import cache
from itertools import product
from math import comb, prod
from sympy import I, Matrix, Poly, Rational as Q, diag, eye, expand, symbols, zeros

counts = Counter()
def check(label,val):
    if not val:
        raise AssertionError((label,counts))
    counts[label] += 1

# A rational Hermitian three-slot block and one positive spectator,
# doubled by the charge pairing. Shift one whole pair.
z = symbols("z",real=True)
def clean(A):
    return A.applyfunc(expand)
def pf(A):
    @cache
    def rec(idx):
        if not idx:
            return 1
        return expand(sum((-1)**(k+1)*A[idx[0],j]*rec(idx[1:k]+idx[k+1:])
                          for k,j in enumerate(idx[1:],1) if A[idx[0],j]))
    return rec(tuple(range(A.rows)))
def pol(A):
    cp = clean(A.H*A).charpoly()
    return Poly(cp.as_expr().subs(cp.gen,z),z,domain="QQ")
def inertia(p,t):
    # All roots real. Sign variations count positive and negative roots.
    a = p.shift(t).all_coeffs()
    def changes(seq):
        s = [v for v in seq if v]
        return sum(1 for x,y in zip(s,s[1:]) if x*y<0)
    pos = changes(a)
    neg = changes([x*(-1)**j for j,x in enumerate(a)])
    return neg,len(a)-1-pos-neg,pos

C = zeros(8)
C[:4,4:] = eye(4)
C[4:,:4] = -eye(4)
P = diag(1,0,0)
U = diag(1,I,-1)*Matrix([[4,3,0],[-3,4,0],[0,0,5]])/5
U *= Matrix([[5,0,0],[0,3,-4],[0,4,3]])/5
check("unitary", U.H*U==eye(3))
seen = Counter()
gap = Q(1,4)
for R,x,y,h in product((eye(3),U),(-gap,0,gap/2,gap,Q(1,2),1,2),
                       (1,2,3),(Q(1,2),1,2)):
    lam = (x,y,3)
    X = clean(R*diag(*lam)*R.H)
    M = X+h*P
    pm = pol(M)
    if inertia(pm,gap**2)[0]:
        continue
    B = clean(X*M.inv())
    pb = pol(B)
    D = diag(X,4,X.T,4)
    check("skew", (C*D).T==-C*D)
    check("orientation", pf(-C*D)==pf(C)*4*prod(lam))
    check("pairs", pol(D)==Poly(prod((z-s*s)**2 for s in (*lam,4)),z,domain="QQ"))
    check("factor", clean(B*M)==X and (B-eye(3)).rank()<=1)
    low,tie,_ = inertia(pb,Q(1,4))
    seen["half"] += int(tie>0)
    seen["zero"] += int(x==0)
    seen["negative"] += int(bool(x<0))
    seen["noncommuting"] += int(X*M!=M*X)
    check("trace rank", low**2<=4*clean((B-eye(3)).H*(B-eye(3))).trace())
    check("one expansion", inertia(pb,1)[2]<=1)
    for v in (0,gap/4,gap/2,gap,Q(1,2),1,2,3):
        below,equal,_ = inertia(pm,4*v*v)
        seen["tie M"] += int(equal>0)
        check("two thresholds", len([s for s in lam if abs(s)<=v])<=below+equal+low)
    for u in (gap/7,gap/2,gap):
        sharp = 4*prod(max(abs(s),u) for s in lam)
        slots = sorted([abs(s) for s in (*lam,4)]*2,reverse=True)
        check("degree maximum", sharp**2==max(u**(8-k)*prod(slots[:k]) for k in range(9)))
        check("absolute", sharp>=abs(4*prod(lam)))
        t = (sharp/(4*M.det()))**2
        check("clipping", t<=1 or inertia(pb,t)[0]<3)
for key in ("half","zero","negative","noncommuting","tie M"):
    check("coverage", seen[key]>0)

# The periodic and antiperiodic free momenta on a side-two torus.
for eta in product((1,-1),repeat=4):
    for m in (Q(-1,4096),Q(0),Q(1,4096)):
        sq = []
        for k in product((0,1),repeat=4):
            w = [1 if e<0 else 2*j for e,j in zip(eta,k)]
            sq.append((m+sum(w))**2+sum(a*(2-a) for a in w))
        check("free zero", (min(sq)==0)==(m==0 and min(eta)>0))
        check("free trace", sum(sq)==16*((4+m)**2+4))
        check("stencil", max(sq)<=169 and min(sq)>=0)
        check("large pairs", 169*6*len([x for x in sq if x>1])>=48*16)
        for u in (Q(1,8192),Q(1,4096),Q(1,2048)):
            sharp2 = prod(max(x,u*u)**6 for x in sq)
            check("free clipping", sharp2**2==prod(max(x,u*u)**12 for x in sq))
            check("free domination", sharp2>=prod(x**6 for x in sq))

# x=min((u/s)^(2ell),(s/u)^(2ell)). Differentiate in x,
# then clear the denominator (1+x)^(2K+1).
for k in range(13):
    numer = (1+z)**(2*k)
    for j in range(1,k+1):
        numer -= (1-z)*comb(2*j,j)*z**(j-1)*(1+z)**(2*k-2*j)/2
    p = Poly(numer,z)
    check("vanish", all(p.nth(i)==0 for i in range(k)))
    check("positive", all(p.nth(i)>0 for i in range(k,2*k+1)))
    check("first term", 2*p.nth(k)==comb(2*k+2,k+1))
    check("sum", p.eval(1)==4**k)
    for a in range(8):
        x = Q(a,7)
        check("bounds", p.nth(k)*x**k<=p.eval(x)<=4**k*x**k)

# Dyadic count via an independent cumulative summation by parts.
for k,n in product(range(1,9), range(1,13)):
    levels = [Q(2**j,2**n) for j in range(n+1)]
    cumulative = [3+4**j for j in range(n+1)]
    inc = [cumulative[0]]+[b-a for a,b in zip(cumulative,cumulative[1:])]
    f = [(levels[0]/x)**(2*k) for x in levels]
    direct = sum(x*y for x,y in zip(inc,f))
    parts = cumulative[-1]*f[-1]+sum(c*(x-y)
            for c,x,y in zip(cumulative,f,f[1:]))
    check("Abel", direct==parts)
    check("cost", direct<=4+(n+1 if k==1 else Q(4,3)))
print(dict(counts))
print("Independent exact checks",sum(counts.values()))
```

```text
{'unitary': 1, 'skew': 123, 'orientation': 123, 'pairs': 123, 'factor': 123, 'trace rank': 123, 'one expansion': 123, 'two thresholds': 984, 'degree maximum': 369, 'absolute': 369, 'clipping': 369, 'coverage': 5, 'free zero': 48, 'free trace': 48, 'stencil': 48, 'large pairs': 48, 'free clipping': 144, 'free domination': 144, 'vanish': 13, 'positive': 13, 'first term': 13, 'sum': 13, 'bounds': 104, 'Abel': 96, 'cost': 96}
Independent exact checks 3663
```

The 41,225 submitted and 3,663 independent Python checks total 44,888. These finite calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
