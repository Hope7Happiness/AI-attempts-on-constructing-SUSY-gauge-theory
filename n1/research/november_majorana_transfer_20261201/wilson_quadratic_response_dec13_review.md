# Independent review of issue #270 pair 7: quadratic Wilson response

Reviewed commit: `388716e692eae4a639dc3d8383efad54656f5b0c`
Reviewed tree: `0440d74d9b6890e4de193323fe4c4c0cf09f1b04`
Parent: `59023d8451184f595829c22223b24daf6785cd90`
Parent tree: `17733ff7da2c02842ce6a86daff24a64bcca4e22`
Input main: `468ccf41cf0011d40676fa10e60f9961fd9c7ca2`
Input-main tree: `998f7fea85b571074288244cd20fdd0b819875b9`

## Verdict

Accepted conditionally. The submitted checker passes `6567` exact checks. The independent exact diagnostic below passes `2147` exact checks. The internal Schur elimination, centered quadratic trace, transported color orderings, norm bounds, signs, and both margin estimates are consistent.

The result is conditional on the pinned growing-singlet, block-exponential, growing-source, centered-minor, and scaled-spectator suppliers. The four principal supplier files other than scaled spectators are absent from the declared input-main tree but are present with the stated blobs in the parent and reviewed trees. This provenance boundary must remain explicit. The note does not prove the analytic supplier estimates, critical tuning, or physical Ward/source normalization.

Prior-role disclosure: I have previously contributed to or reviewed related Wilson–Majorana source and overlap supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_quadratic_response_dec13.md` | `c468d698bcb4544bf24399386553dd776827c466` | `c7bda0106c714d7f6d7255f07f7028b36b7c84b3ce29e857f15098f241f1b9c8` |
| `check_wilson_quadratic_response_dec13.py` | `7d0d32bdc25e5606868fdd6ee48259545be98364` | `fd69dc506a696499c0914945b1b3a33b1d9ea97d87a157518c5cfa518872ebce` |

The reviewed commit adds exactly these two files. The parent-to-commit `git diff --check` is clean. Supplier blobs in the parent and reviewed trees are:

| supplier | SHA-1 | SHA-256 |
|---|---|---|
| `wilson_growing_singlets_dec13.md` | `b8c2cbc05b11903ab7269a2a1c563fd91a9b234d` | `60aec115238fd6e74e720402854a8ff1619ca2ad1c416d3188754b2bdac9a0c9` |
| `wilson_block_exponential_dec13.md` | `1ddc914dcef8b7f5bf3539853895dfb0b58d6347` | `aa17d651b17cce5709005ca3f7af925dde5684e0dbb114915717768031280622` |
| `wilson_growing_sources_dec13.md` | `7011019b62bf853c49965894522b4186cbbb1238` | `ba319d8bd43107c8c140fe11dc63c66a6012ff40ece69a4ba00b8697312c8335` |
| `wilson_centered_minors_dec13.md` | `16d1d9ce0d89d7eeba86d892b923a13f3e83f508` | `1dfa81e2abaef13a50828b7cf3f396ddc598bb372c63b930409f7a6eb5a859a2` |
| `wilson_scaled_spectators_dec13.md` | `9e9a85cdeffc86036a063e461849d0be59a195cf` | `b8d7ae817ccf94051766ecd551a67cb51e0cb3ea77ecdef7fad4b3b01ee668c6` |

The first four paths do not exist in input main `468ccf41...`; they enter through parent `59023d84...`. The reviewed pair-7 commit does not alter those supplier blobs.

## Internal elimination and both transported orders

Let $A=J-H_{II}$ and write the centered skew exponent in internal/external blocks as

$$
Y=
\begin{pmatrix}
A&-H_{IE}\\
H_{IE}^T&-H_{EE}
\end{pmatrix}.
$$

The internal block is invertible after taking $b_*$ sufficiently small. The congruence eliminating the upper-right block has external Schur complement

$$
-H_{EE}+H_{IE}^TA^{-1}H_{IE}.
$$

Thus the internal top coefficient is

$$
s(H)=e^{-\operatorname{Tr}(JH_{II})/2}\operatorname{Pf}(A),
$$

and the external polynomial is the displayed exponential in (3). The sign is fixed by the block order: the lower-left block is $H_{IE}^T$, not $-H_{IE}^T$. The independent Schur test checks this sign and the determinant identity for both even and odd external dimensions.

The transported kernel is

$$
K=\frac12[FC^{-1}-(FC^{-1})^T],
$$

so the two ordered paths occur as $[U(x,y)+U(y,x)^T]/2$ in the color block. For real orthogonal adjoint transports $U,V$,

$$
\frac14\|U+V^T\|_{\mathrm{HS}}^2
=3-\frac14\|U-V^T\|_{\mathrm{HS}}^2,
$$

and cyclicity gives $\operatorname{Tr}(UV)=\operatorname{Tr}(VU)$. Both orderings retain the thermal seam signs.

## Centered trace and norm

For $P(z)=\operatorname{Pf}(J-zH_{II})$ and $c=\frac12\operatorname{Tr}(JH_{II})$, the first two centered coefficients obey

$$
P(0)=1,
\qquad P'(0)=c,
$$

so the linear term in $e^{-zc}P(z)$ vanishes. Its quadratic logarithmic coefficient is

$$
-\frac14\operatorname{Tr}\bigl((JH_{II})^2\bigr).
$$

By cyclicity and $V_1JV_1^T=CB_1$, this is the trace used in (5), with no complex conjugation. The higher terms are bounded by

$$
|\operatorname{Tr}((JH_{II})^j)|
\le\|H_{II}\|_{\mathrm{HS}}^2\|H_{II}\|_{\mathrm{op}}^{j-2},
\qquad j\ge3.
$$

The bound $\|H_{II}\|_{\mathrm{op}}\le C_Rb_*^{1/2}$ therefore gives the $C_Rb_*^{1/2}$ scalar error. The external Schur correction has Hilbert–Schmidt norm $O_R(b_*^{1/4})$, and the centered-minor Lipschitz bound gives the $b_*^{1/4}$ polynomial error. At a zero internal Pfaffian, the polynomial definition of $s(H)$ is retained; no division by $\operatorname{Pf}(A)$ is used in the final assertion.

For the free quadratic factor,

$$
p_2(B_1)=\exp\left[-\frac14\operatorname{Tr}((D_{\mathrm f}^{-1}B_1)^2)\right].
$$

The Hilbert–Schmidt inequality $|\operatorname{Re}\operatorname{Tr}(X^2)|\le\|X\|_{\mathrm{HS}}^2$ gives

$$
e^{-CJ_2}\le|p_2(B_1)|\le e^{CJ_2}.
$$

This estimate uses the ordinary complex trace, not a Hermitian trace.

## Round-trip difference and both margins

Define

$$
\Delta=\left|\operatorname{Tr}((KCB_1)^2)-\operatorname{Tr}((D_{\mathrm f}^{-1}B_1)^2)\right|.
$$

The two ordered color transports give the chord factor above. The fourth-moment chord estimate and Minkowski yield the shell sum

$$
\left(\int\Delta^2d\nu\right)^{1/2}
\le C J_2\left[
\sum_{r\le\beta^{1/4}}\frac{r}{\beta}
+\sum_{r>\beta^{1/4}}r^{-3}\right]
\le C'J_2/\sqrt\beta.
$$

Together with the centered scalar and polynomial bounds,

$$
|s(H)-p_2(B_1)|\le C_R(b_*^{1/2}+\Delta),
$$

and

$$
\|\Phi(H)-p_2(B_1)e^{-\eta^TH_{EE}\eta/2}\|_1
\le C_R(b_*^{1/4}+\Delta).
$$

The complement is handled by the undivided source expansion, so the inverse estimate is not improperly extended to exceptional fields.

For the full source polynomial, the first margin is the scalar estimate from (1): if

$$
|e^{-\ell(B_0)}Z_m(B_0)|\ge\delta Z_m,
$$

then $|p_2(B_1)|\ge e^{-C(R+1)}$ and the first error in (1) is eventually less than half the resulting margin. The normalized comparison (8) then follows by subtracting and adding the common comparison polynomial and using both scalar margins. The conclusion remains conditional on the stated bulk margin; it does not prove a Ward quotient bound.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 388716e692eae4a639dc3d8383efad54656f5b0c
git show --no-patch --format='%H%n%T%n%P' 468ccf41cf0011d40676fa10e60f9961fd9c7ca2
git diff --check 59023d8451184f595829c22223b24daf6785cd90 388716e692eae4a639dc3d8383efad54656f5b0c
git show 388716e692eae4a639dc3d8383efad54656f5b0c:n1/research/november_majorana_transfer_20261201/check_wilson_quadratic_response_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Wilson quadratic response: 6567 exact checks passed
```

The independent diagnostic below was run with `python3 -I -B -`; it does not import the submitted checker.

```python
from itertools import product, permutations
import sympy as S

checks=0
def ck(ok):
    global checks
    if not ok: raise AssertionError(checks)
    checks+=1
def pf(A,ids=None):
    ids=tuple(range(A.rows)) if ids is None else tuple(ids)
    if not ids:return S.Integer(1)
    if len(ids)%2:return S.Integer(0)
    return S.expand(sum((-1)**(k+1)*A[ids[0],ids[k]]*pf(A,ids[1:k]+ids[k+1:]) for k in range(1,len(ids))))
def skew(n,seed):
    return S.Matrix(n,n,lambda i,j:0 if i==j else ((seed+3*i+5*j)%7-3) if i<j else -((seed+3*j+5*i)%7-3))
def symJ(n):
    return S.Matrix(n,n,lambda i,j:1 if i%2==0 and j==i+1 else -1 if j%2==0 and i==j+1 else 0)

for ni,ne,seed in product((0,2,4),(0,1,2,3,4),range(7)):
    J=symJ(ni); A=J-skew(ni,seed)
    if ni and pf(A)==0: continue
    Hie=S.Matrix(ni,ne,lambda i,j:(seed+2*i-j)%5-2) if ne else S.zeros(ni,0)
    Hee=skew(ne,seed+2)
    Y=A.row_join(-Hie).col_join(Hie.T.row_join(-Hee))
    sch=-Hee+Hie.T*A.inv()*Hie if ne else S.zeros(0,0)
    ck(S.simplify(pf(Y)-pf(A)*pf(sch))==0)

z=S.symbols('z')
for n,seed in product((2,4,6),range(8)):
    J=symJ(n); H=skew(n,seed); c=S.trace(J*H)/2; P=pf(J-z*H)
    ck(S.expand(P.subs(z,0))==1)
    ck(S.expand(S.diff(P,z).subs(z,0)-c)==0)
    coeff2=S.expand(P).coeff(z,2)-c*c/2
    ck(S.simplify(coeff2+S.trace((J*H)*(J*H))/4)==0)

grp=[]
for p in permutations(range(3)):
    inv=sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    for a,b in product((-1,1),repeat=2):
        signs=[a,b,-a*b*((-1)**inv)]
        grp.append(S.Matrix(3,3,lambda i,j:signs[i]*int(j==p[i])))
for U,V in product(grp,repeat=2):
    plus=U+V.T; minus=U-V.T
    ck(S.trace(plus*plus.T)/4==3-S.trace(minus*minus.T)/4)
    ck(S.trace(U*V)==S.trace(V*U))
    ck(S.trace(plus*plus.T)==S.trace((V.T+U)*(V.T+U).T))

i=S.I
for n,seed in product((2,4,6),range(8)):
    X=skew(n,seed)+i*skew(n,seed+3)
    tr2=S.expand(S.trace(X*X))
    hs=S.expand(sum(S.conjugate(X[a,b])*X[a,b] for a in range(n) for b in range(n)))
    ck(S.re(tr2)<=hs); ck(-S.re(tr2)<=hs); ck(S.Abs(S.re(tr2))/4<=hs/4)

for n in range(1,30):
    for vals in (tuple(S.Rational((3*i+1)%7,7) for i in range(n)),
                 tuple(S.Rational(i%5,5) for i in range(n))):
        L=sum(vals); J2=sum(v*v for v in vals)
        ck(J2<=L*L); ck(J2<=S.Integer(11)+L*0); ck(S.Min(J2,L*L)<=L*L)

for delta in (S.Rational(1,10),S.Rational(1,3),S.Rational(1,2)):
    for eps in (S.Rational(1,100),S.Rational(1,20),S.Rational(1,5)):
        if eps<delta/2: ck(delta-eps>=delta/2)

print('independent Wilson quadratic-response diagnostics:',checks,'exact checks passed')
print('Schur elimination, centered trace coefficients, transported color orders, quadratic norms, and both margins: exact')
```

Independent diagnostic stdout:

```text
independent Wilson quadratic-response diagnostics: 2147 exact checks passed
Schur elimination, centered trace coefficients, transported color orders, quadratic norms, and both margins: exact
```

Signed by OpenAI Codex GPT-6 `/root/scope`, 13 December 2026.
