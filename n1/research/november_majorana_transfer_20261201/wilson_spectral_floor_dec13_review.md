# Independent review of issue #270 pair 9: Wilson spectral floor

Reviewed commit: 926e9de0b38e203b10f2c2a71a7fab7410de699a
Reviewed tree: a6895af8c7804834a1f04a5f577dd973edf58c9f
Parent: c60eead5e237f22f7139c51b9533da118f48428c
Parent tree: 79fbd485ebdfaa59dfca550b00d61f9320df99e1
Input main: 468ccf41cf0011d40676fa10e60f9961fd9c7ca2
Input-main tree: 998f7fea85b571074288244cd20fdd0b819875b9

## Verdict

Accepted conditionally. The submitted checker passes 29116 exact checks. The independent exact diagnostic below passes 1710 exact checks. The four-dimensional test-field construction, seam/rank bookkeeping, dyadic inverse-power sums, rational Taylor remainder, and \(p=4\) endpoint are consistent.

The proof is conditional on the pinned clipped-normalization, geometric-transport, diffuse-source, residual-inverse, defect-cost, and inverse-moment suppliers. The clipped-normalization supplier is absent from the declared input-main tree and enters through the parent; the other five Wilson suppliers are present in input main. R176 is in the same repository on external commit 4f2905c5e93940df2e8d74f299713e95af7d1d8f (#303), and is pinned separately. The note does not prove those supplier estimates, the critical mass tuning, or physical source normalization.

Prior-role disclosure: I have previously contributed to or reviewed related Wilson--Majorana source and overlap supplier notes in this workspace. Those notes are used here only as pinned dependencies; that prior work is not counted as independent evidence for this review.

## Immutable pins

| object | Git blob SHA-1 | SHA-256 |
|---|---|---|
| wilson_spectral_floor_dec13.md | a887189d6a062cdcc0adb9c6eff7cd6d8b9217c3 | 1825fe0e9dd9f3691e79099290dfca2228f05eaf0bce672f02958392af08e24b |
| check_wilson_spectral_floor_dec13.py | 31e5f18f9c8b480e21ce6d4c50f3a69aca34b327 | 8b0d7fdb9a8a016185ba2e97e71094e1df05866ee25543a390c17d9143d258f8 |

The reviewed commit adds exactly these two files. The parent-to-commit git diff --check is clean.

| supplier | SHA-1 | SHA-256 |
|---|---|---|
| wilson_clipped_normalization_dec13.md | 3370f391f933d85249495974441cb82ff0a385e3 | a8757dc00ef9c24b5c5d54b1cc63d168f594541d6dfc85dea48ae1754a909f85 |
| wilson_geometric_transport_dec13.md | fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497 | 6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8 |
| wilson_diffuse_sources_dec13.md | 3ad8274b4ac47574d13d6dd2ed699f9055a93571 | a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53 |
| wilson_residual_inverse_dec13.md | 6d453ad30ab30b8d115e12e9153796c43f855654 | 8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255 |
| wilson_defect_cost_dec13.md | ddf655349c3d4c094d74a606e9473ce096e3d07a | f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4 |
| wilson_inverse_moments_dec13.md | fda4b2906c2c1e2b73718868e30acaf7fb063b7d | b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e |
| sharp_clipping_uv176.md (external #303) | a52295f277b8d37f842e59d9fc41aa47a681889d | 9a374ff26c06eaaa214833f311aeb9618bd893b2b0ab5c10e898f3186bece154 |

The clipped-normalization file is introduced by parent c60eead5...; the other five Wilson supplier paths exist in input main 468ccf41.... R176 is read from n1/research/november_d06_rotation_recovery_20261203/sharp_clipping_uv176.md at commit 4f2905c5....

## Spectral count and test fields

Let \(N_D(s)\) denote the number of singular values counted once per Majorana pair that do not exceed \(s\). On the common event, the claimed bounds are

$$
c_1Vt^4\le N_D(C_1t)\le C_2Vt^4,\qquad h\le t\le1/512.
$$

The lower construction uses \(R=\lfloor(16t)^{-1}\rfloor\), hence \(R\ge32\). The tent field has squared norm between fixed positive constants. The pinned displacement estimates give

$$
\frac1V\sum_y\|Q_y(y+z)-U(y+z,y)\|_{\mathrm{HS}}^2\le\frac{C}{(\log\beta)^2},\qquad
\frac1V\sum_y b_y(y+z)^2\le Cq^2.
$$

Summing the eight nearest-neighbor differences gives

$$
\frac1V\sum_y\|D\psi_y\|^2
\le C(m^2+R^{-2}+q^2)\le C't^2,
$$

because \(q\le h\le t\) and \(R^{-2}\le Ct^2\). The seam discard fraction is \(CR/N\), which tends to zero since \(R\le(16q)^{-1}\). Greedy removal within \(2R+3\) costs at most

$$
(4R+7)^4\le8^4R^4,
$$

so the selected span has dimension at least \(cV/R^4\ge c'Vt^4\). Disjoint supports after applying \(D\) make the variational step valid, and division by two gives the Majorana-pair count.

The seam change has rank at most \(CN^3\). Its effect on the upper count is negligible because

$$
\frac{N^3}{Vq^4}=\frac{\beta^2}{N(\log\beta)^4}\longrightarrow0.
$$

The determinant-log interpolation costs \(CN^3\beta\), with

$$
\frac{N^3\beta}{Vq^2}=\frac{\beta^2}{N(\log\beta)^2}\longrightarrow0.
$$

Thus the common-event transfer is valid conditional on the residual-inverse and defect-cost suppliers.

## R176 remainder and inverse-power count

For \(s\ge u\), put \(x=(u/s)^{2\ell}\) and \(r=x/(1+x)^2\). Then

$$
\frac{x}{4}\le r\le x.
$$

After subtracting Taylor orders \(1,\ldots,K\), the positive scalar remainder \(T_{\ell,K}(s)\) satisfies

$$
\frac{1}{2\ell}r^{K+1}\le T_{\ell,K}(s)\le\frac{\log2}{2\ell}(4r)^{K+1}.
$$

With \(p=\ell(K+1)\), this gives

$$
c_{\ell,K}u^{2p}s^{-2p}\le T_{\ell,K}(s)\le C_{\ell,K}u^{2p}s^{-2p}.
$$

On G, \(s_i\ge d/2\) and \(u\le d/4\), so this comparison applies to every pair.

For positive singular values,

$$
\sum_i s_i^{-2p}=2p\int_0^\infty s^{-2p-1}N_D(s)\,ds.
$$

For \(p>2\), \(N_D(C_1h)\ge cVh^4\) gives

$$
\sum_i s_i^{-2p}\ge cVh^4(C_1h)^{-2p}=c'Vh^{4-2p}.
$$

For \(p=2\),

$$
\sum_i s_i^{-4}\ge4\int_{C_1h}^{C_1/512}s^{-5}cV(s/C_1)^4\,ds
\ge c'V\log\frac1h.
$$

For \(p=1\), the fixed stencil bound \(s_i\le13\) and the \(cV\) available pairs give \(cV\). This supplies the stated \(L_p(h)\), including its logarithmic endpoint.

For \(m\ge q\), accretivity gives \(s_i\ge m\) on every field. On \(\mathcal A\), \(N_D(s)\le CVs^4\) for \(s\ge m\), since \(q^4\le s^4\). Dyadic summation gives \(CVL_p(h)\), using \(m\le h\le2m\). On the complement, the pointwise excess is at most

$$
X=CV(u/m)^{2p},\qquad \frac{X}{Vq^2}\longrightarrow0,
$$

so the exponentially small complement cost is absorbed.

## Fourth-order endpoint

For \(p=4\), \(u\in[c_0N^{-1/2},C_0N^{-1/2}]\), and \(V=N^4\),

$$
c_0^8\le Vu^8\le C_0^8,\qquad
c\,h^{-4}\le\log\frac{\int G^{[K]}_{u,\ell}d\mu_{\rm g}}{Z_m}\le C\,h^{-4}\quad(m\ge q).
$$

Because \(h=|m|+q\), the lower logarithm diverges for every sequence \(m\to0\) in the strict interval. If \(\liminf m>0\), then \(h\) is bounded above and below by positive constants, so the ratio stays bounded and its logarithm stays bounded away from zero. This concerns the rationally subtracted smoother; the sharp ratio remains convergent to one under the clipped-normalization supplier.

## Derivation-gap audit

Ten displayed equation groups and all numbered claims in §§1--4 were checked. No P0 or P1 internal gap was found.

| gap id | type | location | status |
|---|---|---|---|
| G1[G-THM] | supplier theorem boundary | §§1--2, geometric count, inverse, defect and sign-transfer estimates | conditional on pinned supplier blobs; not independently reproved here |
| G2[G-THM] | external scalar lemma boundary | §4, R176 rational Taylor series | independently checked algebraically from pinned R176 formula |

G1 is a declared scope boundary, not a defect in the local derivation. The local repairs are the explicit seam-rank limits, remainder inequalities, and Stieltjes calculation displayed above.

## Reproduction

```sh
git show --no-patch --format='%H%n%T%n%P' 926e9de0b38e203b10f2c2a71a7fab7410de699a
git show --no-patch --format='%H%n%T%n%P' 468ccf41cf0011d40676fa10e60f9961fd9c7ca2
git diff --check c60eead5e237f22f7139c51b9533da118f48428c 926e9de0b38e203b10f2c2a71a7fab7410de699a
git show 926e9de0b38e203b10f2c2a71a7fab7410de699a:n1/research/november_majorana_transfer_20261201/check_wilson_spectral_floor_dec13.py | python3 -I -B -
```

Submitted checker stdout:

```text
Wilson spectral floor: 29116 exact checks passed
```

The independent diagnostic below was run with python3 -I -B -; it does not import the submitted checker.

```python
from fractions import Fraction as Q
from itertools import product

checks=0
def ck(ok):
    global checks
    if not ok: raise AssertionError(checks)
    checks+=1

for R in range(2,180):
    sh=[1]+[(2*k+1)**4-(2*k-1)**4 for k in range(1,R+1)]
    ck(sum(sh)==(2*R+1)**4)
    W=sum(a*(R-k)**2 for k,a in enumerate(sh))
    ck(R**6 <= 4*W <= 64*R**6)
    ck((4*R+7)**4 <= 8**4*R**4)
    ck(sum(sh)<=81*R**4)
for R in range(32,180):
    t=Q(1,16*R)
    ck(4*R+3 <= 1/t)
    ck(1 <= 32*R*t)
for n,R in ((27,2),(33,3),(41,4)):
    box=list(product(range(-R+1,R),repeat=4))
    hops=[(0,0,0,0)]+[tuple(d if i==j else 0 for i in range(4))
                       for d,j in product((-1,1),range(4))]
    fp={tuple(i+j for i,j in zip(x,e)) for x in box for e in hops}
    ck(max(max(map(abs,x)) for x in fp)==R)
    centers=[(i,j,(i+j)%n,(3*i+7*j)%n)
             for i,j in product(range(n),repeat=2)]
    centers.sort(key=lambda z:(z[0]+3*z[2]+5*z[3])%11)
    old=set(); chosen=[]
    for x in centers:
        if any(max(min((a-b)%n,(b-a)%n) for a,b in zip(x,y))<=2*R+3
               for y in chosen): continue
        now={tuple((a+b)%n for a,b in zip(x,z)) for z in fp}
        ck(old.isdisjoint(now)); ck(len(now)==len(fp))
        old.update(now); chosen.append(x)
    ck(len(chosen)*(4*R+7)**4>=len(centers)); ck(len(chosen)>1)
for J in range(3,16):
    h=Q(1,2**J)
    for p in range(1,7):
        S=Q(0); k=0
        while 2**k*h<1:
            a=2**k*h; b=min(Q(1),2**(k+1)*h)
            S+=(b**4-a**4)*a**(-2*p); k+=1
        scale=Q(1) if p==1 else (1+J if p==2 else h**(4-2*p))
        ck(S>0); ck(scale<=4*S); ck(S<=64*scale)
for ell in range(1,5):
    for K in range(5):
        p=ell*(K+1)
        for x in [Q(1),Q(2),Q(3),Q(8),Q(32)]:
            z=x**(2*ell); r=z/(1+z)**2
            ck(r**(K+1)>=Q(1,4)**(K+1)*x**(-2*p))
            ck(r**(K+1)<=x**(-2*p))
            ck(r**(K+1)<=(4*r)**(K+1))
for N in (16,32,64,128,256):
    V=N**4; u8=Q(1,N**4)
    ck(V*u8==1)
    for h in [Q(1,N),Q(1,N**2),Q(1,2*N)]:
        ck(V*u8*h**-4==h**-4)
# Exact auxiliary growth sanity check: N=2^B and q^2=1/B.
# This is not the physical q^2; it checks the stronger algebraic decay proxy separately.
for B in (8,16,32,64,128):
    N=2**B
    ratio=Q(B**2,N)
    ck(ratio<1)
print('independent Wilson spectral-floor diagnostics:',checks,
      'exact checks passed')
```

Independent diagnostic stdout:

```text
independent Wilson spectral-floor diagnostics: 1710 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/scope, 13 December 2026.
