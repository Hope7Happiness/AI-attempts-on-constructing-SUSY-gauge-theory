# Independent review of issue #270 pair 2: centered Wilson minors

Reviewed commit: `6105a6901c253298e4f5c42dfecce88ca8d6a68e`
Reviewed tree: `0360a4dece414057ae0d13b13fc8ab63e165e273`
Parent: `8e60b23bc7ae670ce62b65d2ff3da515c99ec6da`
Input main: `468ccf41cf0011d40676fa10e60f9961fd9c7ca2`
Input-main tree: `998f7fea85b571074288244cd20fdd0b819875b9`

## Verdict

Accepted conditionally. The submitted checker passes `4114` exact checks. The independent symbolic diagnostic below passes `2570` exact checks. The internal-pair cancellation, doubled Pfaffian/minor identity, determinant bound, zero internal columns, odd total slot count, and centered scalar cancellation are consistent.

The result is a finite algebraic lemma conditional on the stated supplier conventions. It does not establish the supplier analytic estimates, the Wilson residual bounds, critical tuning, or physical source normalization. No sign, zero-mode, or noncommuting-order contradiction was found.

Prior-role disclosure: I have previously contributed to or reviewed related Wilson–Majorana source and overlap supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_centered_minors_dec13.md` | `16d1d9ce0d89d7eeba86d892b923a13f3e83f508` | `1dfa81e2abaef13a50828b7cf3f396ddc598bb372c63b930409f7a6eb5a859a2` |
| `check_wilson_centered_minors_dec13.py` | `eecd4173e689ca51f8836297a905b60385158c90` | `45ee9918d9ca8403aab57b5b68d816e0dd279f927530d01ce2b1aeb3d853e818` |

The reviewed commit adds exactly these two files. The parent-to-commit `git diff --check` is clean. The supplier imports are present with identical SHA-1 blobs in both input main and the reviewed tree:

| supplier | SHA-1 | SHA-256 |
|---|---|---|
| `wilson_complex_sources_dec13.md` | `f5c4f3025c4d417c96b28bc3a0792266db3b4af8` | `ce7c2c31c4736c4888a5dabb401c7b621bcb943790c52b92015086fb81a0e0eb` |
| `wilson_localized_sources_dec13.md` | `5b20357f95401a8a7230d5d7bec8b9a125533472` | `4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1` |
| `wilson_exterior_remainder_dec13.md` | `7da3123227c4ac05c641441b8b5232e962a77e7d` | `805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764` |

## Internal-pair Gaussian cancellation

Let $A=CD$. Since $A^T=-A$, the inverse $A^{-1}=D^{-1}C^{-1}$ is skew. For $CB=VJV^T$ and $Q=[V,T]$, the internal Gaussian identity is

$$
[\xi_I]\exp\left(\frac12\xi^T J\xi+\xi^TV^T\lambda\right)
=\exp\left(-\frac12\lambda^TVJV^T\lambda\right).
$$

The sign is fixed already for one pair: with $a=V^T\lambda$, the top coefficient of $\exp(\xi_1\xi_2+\xi_1a_1+\xi_2a_2)$ is $1-a_1a_2$. Thus the extracted internal pair contributes $-\lambda^T(CB)\lambda/2$; together with $-\lambda^T(CD)\lambda/2$ it produces the required $-\lambda^TC(D+B)\lambda/2$, including $B=-D$, without requiring $D+B$ to be invertible.

After integrating the physical variables first, the covariance is $H=Q^TA^{-1}Q$, and $Y=\operatorname{diag}(J,0)-H$. Cyclicity gives

$$
\frac12\operatorname{Tr}(JH_{II})
=\frac12\operatorname{Tr}(VJV^TD^{-1}C^{-1})
=\frac12\operatorname{Tr}(D^{-1}B).
$$

The centered identity therefore retains the full polynomial across zeros of the perturbed Pfaffian; its only inverse is the invertible starting matrix $D$.

## Doubled Pfaffian and determinant bound

For arbitrary complex skew $H$, including singular cases, the block matrix

$$
\mathcal B(H)=
\begin{pmatrix}Y&P_{\rm ext}\\-P_{\rm ext}&-\bar Y\end{pmatrix}
$$

has the matching expansion

$$
\operatorname{Pf}\mathcal B(H)
=(-1)^{n(n-1)/2}
\sum_{\substack{A\supseteq I\\\mathrm{even\ subsets}}}
|\operatorname{Pf}(Y_{AA})|^2
=(-1)^{n(n-1)/2}e^{2\operatorname{Re}c(H)}\|\Phi(H)\|_1^2.
$$

The cross-block identity pairings force the same external subset in both halves. Moving selected slots to the front produces the common displayed sign; the argument remains valid when the total slot number $n$ is odd because only even $A$ contribute.

At $H=0$, $\mathcal B(0)$ is real orthogonal. With

$$
X=\mathcal B(0)^{-1}\operatorname{diag}(-H,\bar H),
$$

direct block multiplication gives

$$
\operatorname{Tr}X=4\operatorname{Re}c(H),
\qquad
\|X\|_{\mathrm{HS}}^2=2\|H\|_{\mathrm{HS}}^2.
$$

For the singular values $s_i$ of $1+X$, the scalar inequality $s_i^2\le e^{s_i^2-1}$ gives

$$
|\det(1+X)|
\le\exp\left(\operatorname{Re}\operatorname{Tr}X+\frac12\|X\|_{\mathrm{HS}}^2\right).
$$

Combining this with the doubled Pfaffian identity cancels the linear term and yields exactly

$$
\|\Phi(H)\|_1\le e^{\|H\|_{\mathrm{HS}}^2/4}.
$$

This argument does not divide by $\operatorname{Pf}(C(D+B))$ or by any perturbed determinant.

## Uniform differences and scalar term

The map $H\mapsto\Phi(H)$ is entire in the skew entries. On the segment joining $H'$ and $H$, Cauchy on a unit complex circle in the direction $(H-H')/\|H-H'\|_{\mathrm{HS}}$, followed by the determinant bound, gives

$$
\|\Phi(H)-\Phi(H')\|_1
\le e^{(R+1)^2/4}\|H-H'\|_{\mathrm{HS}},
\qquad R=\max(\|H\|_{\mathrm{HS}},\|H'\|_{\mathrm{HS}}).
$$

With no external tags, $\Phi(zH_{II})=e^{-zc(H)}\operatorname{Pf}(J-zH_{II})$. Its linear coefficient vanishes because

$$
\left.\frac{d}{dz}\right|_{z=0}\operatorname{Pf}(J-zH_{II})=c(H),
$$

while the derivative of $e^{-zc(H)}$ is $-c(H)$. Integrating the second derivative on the segment gives the stated quadratic scalar estimate

$$
|\Phi(H)_\varnothing-1|
\le e^{(\|H_{II}\|_{\mathrm{HS}}+1)^2/4}\|H_{II}\|_{\mathrm{HS}}^2.
$$

The source polynomial is entire, so singular perturbed matrices and vanishing internal pair sizes are included by polynomial continuation rather than inverse continuation.

## Supplier import and scope

The reviewed tree and input-main tree both resolve the three cited supplier paths to exactly the SHA-1 blobs listed above. Their conventions match the reviewed note: odd tags are on the left, $CD$ is skew, the source is the full exterior polynomial, and the normalized Gaussian uses the signed Wilson Pfaffian divisor. The note's finite lemma can therefore be read against the pinned suppliers without silently importing a different source order or normalization.

The note proves finite algebra only. It does not prove the cited complex-source comparison, localized-source estimate, exterior remainder, residual inverse, inverse-moment, or Wilson pressure estimates. It also does not prove critical tuning, continuum reconstruction, or normalization of physical growing sources.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 6105a6901c253298e4f5c42dfecce88ca8d6a68e
git show --no-patch --format='%H%n%T%n%P' 468ccf41cf0011d40676fa10e60f9961fd9c7ca2
git diff --check 8e60b23bc7ae670ce62b65d2ff3da515c99ec6da 6105a6901c253298e4f5c42dfecce88ca8d6a68e
git show 6105a6901c253298e4f5c42dfecce88ca8d6a68e:n1/research/november_majorana_transfer_20261201/check_wilson_centered_minors_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Wilson centered minors: 4114 exact checks passed
```

The independent diagnostic below was run with `python3 -I -B -`; it uses symbolic rational/Gaussian-integer exterior algebra and does not import the submitted checker.

```python
from itertools import product
import sympy as sp

checks = 0
def ck(ok):
    global checks
    if not ok: raise AssertionError(checks)
    checks += 1
def pf(A, ids=None):
    ids = tuple(range(A.rows)) if ids is None else tuple(ids)
    if not ids: return sp.Integer(1)
    if len(ids) % 2: return sp.Integer(0)
    return sp.expand(sum((-1)**(k+1)*A[ids[0],ids[k]]*pf(A,ids[1:k]+ids[k+1:])
                         for k in range(1,len(ids))))
def wedge(a,b):
    out={}
    for ma,va in a.items():
        for mb,vb in b.items():
            if ma&mb: continue
            inv=sum((mb&((1<<i)-1)).bit_count()
                    for i in range(ma.bit_length()) if ma>>i&1)
            out[ma|mb]=out.get(ma|mb,0)+(-1 if inv%2 else 1)*va*vb
    return {m:sp.expand(v) for m,v in out.items() if v!=0}
def qexp(K):
    out={0:sp.Integer(1)}
    for i in range(K.rows):
        for j in range(i+1,K.rows):
            out=wedge(out,{0:1,(1<<i)|(1<<j):K[i,j]})
    return out
def extract(poly,k):
    im=(1<<k)-1; out={}
    for mask,v in poly.items():
        if mask&im==im:
            packed=sum(1<<(i-k) for i in range(k,mask.bit_length()) if mask>>i&1)
            out[packed]=out.get(packed,0)+v
    return out
def mm(n,f): return sp.Matrix(n,n,lambda i,j:f(i,j))
def identity_test(A,V,J,T):
    n=A.rows; k=V.cols; m=T.cols; Q=V.row_join(T)
    H=Q.T*A.inv()*Q; Y=sp.diag(J,sp.zeros(m,m))-H
    c=sp.trace(J*H[:k,:k])/2 if k else 0
    lhs={mask:sp.expand(sp.exp(-c)*v) for mask,v in extract(qexp(Y),k).items()}
    Ap=A+V*J*V.T; ratio=sp.simplify(pf(-Ap)/pf(-A))
    K=-T.T*Ap.inv()*T if m else sp.zeros(0,0)
    rhs={mask:sp.expand(sp.exp(-c)*ratio*v) for mask,v in qexp(K).items()}
    for mask in set(lhs)|set(rhs): ck(sp.simplify(lhs.get(mask,0)-rhs.get(mask,0))==0)
for n,k,m,seed in product((2,4,6),(0,2,4),range(7),range(5)):
    if k>n+2: continue
    A=mm(n,lambda i,j:0 if i==j else (2+i+3*j+seed) if i<j else -(2+j+3*i+seed))
    V=sp.Matrix(n,k,lambda i,j:(0 if j==k-1 and seed%2==0 else (1+i+2*j+seed)%5-2)) if k else sp.zeros(n,0)
    J=mm(k,lambda i,j:1 if i%2==0 and j==i+1 else -1 if j%2==0 and i==j+1 else 0) if k else sp.zeros(0,0)
    T=sp.Matrix(n,m,lambda i,j:(2*i-j+seed)%7-3) if m else sp.zeros(n,0)
    if pf(A)!=0: identity_test(A,V,J,T)
I=sp.I
for n,k,seed in product((1,2,3,4,5),(0,2,4),range(4)):
    if k>n: continue
    H=mm(n,lambda i,j:0 if i==j else ((i+1)*(j+2)+seed)+I*((2*i-j+seed)%3) if i<j else -(((j+1)*(i+2)+seed)+I*((2*j-i+seed)%3)))
    J=mm(n,lambda i,j:1 if i%2==0 and j==i+1 else -1 if j%2==0 and i==j+1 else 0)
    Y=J-H; B=sp.zeros(2*n,2*n)
    for i in range(n):
        for j in range(n):
            B[i,j]=Y[i,j]; B[i+n,j+n]=-sp.conjugate(Y[i,j])
            if i==j and i>=k: B[i,j+n]=1; B[j+n,i]=-1
    total=0
    for mask in range(1<<(n-k)):
        ids=tuple(range(k))+tuple(k+i for i in range(n-k) if mask&(1<<i))
        z=pf(Y,ids); total += z*sp.conjugate(z)
    ck(sp.simplify(pf(B)-(-1)**(n*(n-1)//2)*total)==0)
for n,seed in product((2,4,6),range(6)):
    J=mm(n,lambda i,j:1 if i%2==0 and j==i+1 else -1 if j%2==0 and i==j+1 else 0)
    H=mm(n,lambda i,j:0 if i==j else ((i+2*j+seed)%5-2) if i<j else -((j+2*i+seed)%5-2))
    z=sp.symbols('z'); c=sp.trace(J*H)/2; P=pf(J-z*H)
    ck(sp.expand((-c)*P.subs(z,0)+sp.diff(P,z).subs(z,0))==0)
print('independent Wilson centered-minor diagnostics:',checks,'symbolic checks passed')
print('zero columns, m>n tags, complex doubled Pfaffians, odd total slots, even internal pairs, and centered scalar slope: exact')
```

Independent diagnostic stdout:

```text
independent Wilson centered-minor diagnostics: 2570 symbolic checks passed
zero columns, m>n tags, complex doubled Pfaffians, odd total slots, even internal pairs, and centered scalar slope: exact
```

Signed by OpenAI Codex GPT-6 `/root/scope`, 13 December 2026.
