# Independent technical review of the Wilson exterior remainder

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao. Proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1) and (2). No correction required.** The determinant extends through saturation for complex skew forms. The uniform fixed radius in (1) applies to the polynomial remaining after removal of the shifted Gaussian, with the original signed partition in the denominator.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51` | `74e132a4eddeb2efa55b6b8b0837d2aad23ac210` |
| Sole direct parent | `0fbc5d961509e23961051321bb5f922c65df65ed` | `a5995a9d41f7816fbb591b06545112b7602ee972` |
| Exterior remainder | `635601d691c3900519528464249d0d9cf7f16700` | `2d372e5d09c83af26bca0bd42a095baef6ae8407` |

Only the first two files were added. All five direct citations and the three supplementary sources agree with the sole parent and input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_exterior_remainder_dec13.md` | `7da3123227c4ac05c641441b8b5232e962a77e7d` | `805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764` |
| `check_wilson_exterior_remainder_dec13.py` | `03d98e7d93cb901fd7d5e548de4613c97a7b6158` | `f21862adecceafcdeb1237f4ceb81701db5e369e6eaed35133289fbe4fed49c2` |
| `wilson_equation_distributions_dec07.md` | `3e30c28545f76b2563ca8681e35fe39fafca7275` | `a123dac2d0a3a1009e70b5af9fb65c99f65863259f2e01a32f75df62f1dbe34c` |
| `../stage35_20261124/sources/full_block_source_probe.md` | `ff60d94a8f9a5c9ef51224e83d31c4b307867a80` | `854d4dfb10dddf0eeb27b31caf4a5b61ec6ec7f52ae2253e0928a68cbea9cc65` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` | `ccc117b787f07102a982d071be103fa5710ca28195a25601900eb5f10b99a723` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` | `d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` | `47e7bdc58ebcf61a3a6599bc76364ea2263ae5894a9097bf7c39ffdba59d9a47` |
| `../stage35_20261124/currents/positive_mass_contact.md` | `80ff6b6517f5e697022eba4751a2b6769a8e8566` | `a2981f43fdd16c5ce07f74577e062d63fbac7d9015819271d12d61218c8c1d64` |

## Left tags and restricted determinant

Keep the thermal Wilson operator $D=D_W(m)$ on $12V$ coordinates, $V=N^4$, the negative exponent and division by $\operatorname{Pf}(C)$. A left source tag $\eta_i$ anticommutes with every field coordinate. Bringing $2j$ tags to the left of the fields in the ordered product gives sign $(-1)^{j(2j-1)}=(-1)^j$. The ordered physical pair on an invertible background is $(CD)^{-1}=D^{-1}C^{-1}$. Thus for the vacuum $P_m$ and ordinary source polynomial $Z$,

$$
Z(\eta;U)=P_m\exp\left[-\tfrac12\eta^T(CD)^{-1}\eta\right],
\qquad P_m=\frac{\operatorname{Pf}(-CD)}{\operatorname{Pf}(C)}
$$

on invertible fields. At singular fields the defining integral still gives the undivided complementary minors with the same left-tag signs.

On the sector with exact bad set $S$, $M_S=D+h_0P_S$ with $h_0=c'g^2$ is invertible by residual inverse (1). The projector $P_S$ contains all spin and color slots on the covered sites. Thus $CM_S$ is skew, $G_S=M_S^{-1}C^{-1}$ is skew and the shifted vacuum $p_S$ is nonzero. For the real restriction $E$ and $C_S=ECE^T$, $E^TE=P_S$ and $E^TC_SE=CP_S$. Therefore

$$
\begin{aligned}
CD&=G_S^{-1}-h_0E^TC_SE,\\
(P_m/p_S)^2
&=\det(1-h_0G_SE^TC_SE)
=\det(1-h_0EG_SE^TC_S)=\det H .
\end{aligned}
$$

The determinant interchange follows by eliminating the two diagonal identity blocks in opposite orders. No choice of square root of $\det H$ fixes the source sign.

For $X=\sqrt{h_0}G_SE^TC_S$ and $Y=\sqrt{h_0}EG_S$,

$$
(CD)X=\sqrt{h_0}E^TC_SH,\qquad
(CD)(G_S+XH^{-1}Y)=1 .
$$

Where $H$ is invertible, $B=XH^{-1}Y=(CD)^{-1}-G_S$ is skew under transpose, also over the complex numbers. The two source quadratics commute, giving

$$
R_S=p_S^{-1}Z\exp(\eta^TG_S\eta/2)
=\frac{P_m}{p_S}\exp(-\eta^TB\eta/2).
$$

The weighted coefficient norm uses $t^{|I|}$ on each squared coefficient for a tag subset $I$. A unitary change of tag coordinates acts unitarily on every exterior degree. A canonical skew pair of singular value $\sigma$ contributes $1+t^2\sigma^2$ to the squared norm. Each such singular value occurs twice in $B^\dagger B$. Thus

$$
\begin{aligned}
\|R_S\|_t^4
&=|\det H|^2
\det(1+t^2Y^\dagger H^{-\dagger}X^\dagger XH^{-1}Y)\\
&=\det H\,
\det(H^\dagger+t^2 X^\dagger XH^{-1}YY^\dagger)\\
&=\det\begin{pmatrix}H&-tYY^\dagger\\ tX^\dagger X&H^\dagger\end{pmatrix}.
\end{aligned}
$$

Here $H^{-\dagger}=(H^{-1})^\dagger$. Moving only the leftmost $Y^\dagger$ to the right under the determinant yields the displayed order. The plus sign in the second line follows from opposite off-diagonal signs in the last line. Transposes implement skewness. Adjoints implement the Hilbert norm.

Hold $G_S,p_S$ fixed, and change only the subtracted $h_0$ to $s h_0$ for $0\le s\le1$. The determinant of the restricted matrix is polynomial in $s$ with constant one. The original exterior coefficients are polynomial in $s$ before any vacuum division. The off-diagonal products in (2) scale by $s$. Continuity extends the equality through every singular value of the parameter, including $s=1$. Multiplication by the exterior exponential is invertible with constant term one, preserving the lowest nonzero saturated degree. Also $\operatorname{rank}B\le12n_S$ on the invertible set, so coefficients of $R_S$ above degree $12n_S$ vanish there and by continuity at singular fields. The empty restriction gives the empty determinant one and $R_\varnothing=1$.

## Quantitative imports and the radius

Keep the periodic gauge and spatial variables, antiperiodic time spin, $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval, $0<c<c'<\alpha_*=2G_0+4I_W$ fixed, and $-cg^2<m\le1/2592$. The estimates apply for sufficiently large $N$. Up to the fixed $m_1$ use residual inverse with zero further perturbation. Its covering hypothesis holds on each $\Omega_S$. For the positive reference operator $K+g^2\mathbf1$ in that proof, $K=\operatorname{Re}D_W(0)$, the local heat bound gives

$$
\begin{aligned}
\|(K+g^2\mathbf1)^{-1/2}E^T\|_{\rm HS}^2
&\le C n_S\int_0^\infty e^{-s g^2}\left(V^{-1}+(1+s)^{-2}\right)ds\\
&\le C n_S[1+(Vg^2)^{-1}]\le C' n_S .
\end{aligned}
$$

The adjoint has the same norm. The unrestricted factor has norm at most $1/g$. The middle factor $(K+g^2\mathbf1)^{1/2}M_S^{-1}(K+g^2\mathbf1)^{1/2}$ has uniformly bounded norm by residual inverse (1). Using $C^{-1}E^TC_S=E^T$ yields

$$
\begin{aligned}
\|H-1\|_1
&=h_0\|EM_S^{-1}E^T\|_1\le C_1g^2 n_S,\\
\|X\|_{\rm HS}^2+\|Y\|_{\rm HS}^2
&=h_0\left(\|M_S^{-1}E^T\|_{\rm HS}^2+
\|EM_S^{-1}\|_{\rm HS}^2\right)\le C_2 n_S .
\end{aligned}
$$

The first line uses two Hilbert–Schmidt factors, the second one restricted factor in each order. The trace norm of a positive Gram matrix is its trace. The perturbation of the block identity in (2) thus has trace norm at most $2C_1g^2n_S+t C_2 n_S$. Bounding the determinant by the exponential of this norm and taking a fourth root gives $\|R_S\|_t\le e^{C_3(g^2+t)n_S}$.

Use defect cost (3) for each nonempty exact set before summing, followed by the comparison in its §3 on $G$. For the original gauge measure $d\mu_\beta=e^{-S_W/g^2}dU$ this gives

$$
\int_{\Omega_S}|p_S|\|R_S\|_t\,d\mu_\beta
\le2\exp\{[-b_1+(C_3+C_4)g^2+C_3t]n_S\}
\int_G P_m\,d\mu_\beta .
$$

The already summed weight $e^{Agn_S}$ for fixed $A$ would not absorb a fixed positive $C_3t$. The sector estimate does. Choose $C_3t_0\le b_1/4$ and then $(C_3+C_4)g^2\le b_1/4$. The boxes are disjoint, number at most $V$, with at least $\lfloor a_0/g\rfloor^4$ sites each. Put $x=\exp(-b_1\lfloor a_0/g\rfloor^4/2)$. Then $x\le\exp(-b_1a_0^4/(32g^4))$ and $Vx\le1/2$ eventually, since $\log V=O(g^{-2})$. Relative to $\int_G P_m\,d\mu_\beta$, the nonempty sum is at most

$$
2[(1+x)^V-1]\le\frac{2Vx}{1-Vx}\le4Vx .
$$

Writing $\varepsilon=V e^{-\kappa_2/g^4}\le1/2$ as in defect cost (2), the original signed divisor satisfies $Z_m\ge(1-\varepsilon)\int_G P_m\,d\mu_\beta>0$. Hence the two normalized bounds are at most

$$
\frac{4Vx}{1-\varepsilon}\le8Vx,\qquad
\frac{1+4Vx}{1-\varepsilon}\le1+2(\varepsilon+4Vx).
$$

Decreasing the common exponent constant proves (1). Above $m_1$, accretivity and positive orientation give exactly zero and one. No factor from an absolute replacement of $Z_m$ is introduced.

The bound retains the shifted Gaussian in the exact reconstruction. Controlling that factor in physical source norms and locating the interacting Ward root remain separate questions. No milestone or score change.

## Reproduction

Bash from the repository root, Python 3.13.2.

```sh
rev=635601d691c3900519528464249d0d9cf7f16700
base=b3dac2a6c3e748c02bf2d9060ae0e1ae5aaeeb51
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in wilson_exterior_remainder_dec13.md check_wilson_exterior_remainder_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_exterior_remainder_dec13.py" | python3 -I -B -
```

```text
635601d691c3900519528464249d0d9cf7f16700 2d372e5d09c83af26bca0bd42a095baef6ae8407 0fbc5d961509e23961051321bb5f922c65df65ed
A	n1/research/november_majorana_transfer_20261201/check_wilson_exterior_remainder_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_exterior_remainder_dec13.md
7da3123227c4ac05c641441b8b5232e962a77e7d
805cf15210a99a13513bfd53a869faa33cbc39493b0b4e198e6490f8134ad764  -
03d98e7d93cb901fd7d5e548de4613c97a7b6158
f21862adecceafcdeb1237f4ceb81701db5e369e6eaed35133289fbe4fed49c2  -
Wilson exterior remainder: 1217 exact checks passed, 153 regular and 39 saturated cases
```

Independent run with SymPy 1.14.0 over exact Gaussian rationals. The ordered bit positions place all tags before all fields. Multiplication by each elementary even exponential is direct exterior multiplication. The complete field mask performs the Berezin integral. The code divides by its shifted constant coefficient, so the common charge divisor cancels. It tests that divisor separately. Restrictions include reversed and nonconsecutive pairs. In the code $X,Y$ omit $\sqrt h$, with $h$ restored on their Gram matrices. The negative control replaces all Hilbert adjoints by plain transposes.

```sh
python3 -I -B - <<'PY'
from itertools import combinations
from math import prod
from collections import Counter
from sympy.polys.domains import QQ_I as F
from sympy.polys.matrices import DomainMatrix as DM
checks,cases=Counter(),Counter()
def ck(k,ok):
    if not ok: raise ArithmeticError(k,checks)
    checks[k]+=1
def eye(n): return DM.eye(n,F).to_dense()
def matrix(n,f):
    return DM([[f(i,j) for j in range(n)] for i in range(n)],(n,n),F)
def conj(z): return F(z.x,-z.y)
def adj(A): return A.transpose().applyfunc(conj,F)
def pair(W,i,j,v):
    if not v: return
    bit=2**i+2**j
    for k,u in tuple(W.items()):
        if not k&bit:
            sign=(-1)**((k>>i).bit_count()+(k>>j).bit_count())
            W[k|bit]=W.get(k|bit,F.zero)+sign*u*v
def gaussian(W,A,start):
    rows=A.to_list()
    for i,j in combinations(range(A.shape[0]),2):
        pair(W,start+i,start+j,rows[i][j])
    return {k:x for k,x in W.items() if x}
def integrate(A):
    n=A.shape[0]
    W=gaussian({0:F.one},-A,n)
    for i in range(n): pair(W,i,n+i,F.one)
    return {k%(2**n):v for k,v in W.items() if k>>n==2**n-1 and v}
for n in (4,6,8):
    C=matrix(n,lambda i,j:F((-1)**(i+i//2) if j==i^1 else 0))
    charge=gaussian({0:F.one},C,0)[2**n-1]
    for pattern in dict.fromkeys(((1,), (0,n//2-1), tuple(range(n//2)))):
        inds=[j for i in pattern for j in (2*i+1,2*i)]
        E=eye(n).extract(inds,list(range(n)))
        T=E.transpose()
        U=E*C*T
        for mode in range(2+(len(pattern)>1)):
            dense=(mode==1)
            def change(i,j):
                active=i>j if dense else i in inds and j not in inds
                return F((2*i+j)%3-1,(j-i)%3-1) if active else F(int(i==j))
            L=matrix(n,change)
            low=pattern[:1] if mode==2 else pattern
            z=[F(i+2,1-i) if dense or i not in low else F.one for i in range(n//2)]
            A=L*matrix(n,lambda i,j:z[i//2] if i==j else F.zero)*C*L.transpose()
            G=A.inv()
            p=integrate(A)[0]
            ck('shifted',p*p==A.det() and p!=0)
            ck('charge',p/charge==(-1)**(n//2)*prod(z))
            if (p*conj(p))!=F.one and p.y: cases['complex_nonunit']+=1
            X,Y=G*T*U,E*G
            for h in (F.zero,F.one/F(3),F.one,F(2)):
                M=A-(T*U*E).scalarmul(h)
                H=eye(len(inds))-(E*X).scalarmul(h)
                raw=integrate(M)
                R=gaussian({k:v/p for k,v in raw.items()},G,0)
                ck('vacuum',R.get(0,F.zero)**2==H.det())
                ck('degrees',all(k.bit_count()%2==0 and k.bit_count()<=len(inds) for k in R))
                ck('recover',gaussian(dict(R),-G,0)=={k:v/p for k,v in raw.items()})
                if H.det():
                    B=M.inv()-G
                    ck('update',B==(X*H.inv()*Y).scalarmul(h).to_dense() and B.transpose()==-B)
                    ck('order',R==gaussian({0:R[0]},-B,0))
                    cases['regular']+=1
                else:
                    null=n-M.rank()
                    ck('saturation',min(k.bit_count() for k in R)==null)
                    cases['nullity_'+str(null)]+=1
                for t in (F.zero,F.one/F(5),F(3)/F(2),F(2)):
                    Q=H.hstack((Y*adj(Y)).scalarmul(-t*h))
                    Q=Q.vstack((adj(X)*X).scalarmul(t*h).hstack(adj(H)))
                    w=sum((t**k.bit_count()*v*conj(v) for k,v in R.items()),F.zero)
                    ck('norm',Q.det()==w*w)
                    if t==F(2):
                        W=H.hstack((Y*Y.transpose()).scalarmul(-t*h))
                        W=W.vstack((X.transpose()*X).scalarmul(t*h).hstack(H.transpose()))
                        if W.det()!=w*w: cases['transpose_failures']+=1
ck('negative_control',cases['transpose_failures']>0)
print(dict(checks),sum(checks.values()))
print(dict(cases))
PY
```

```text
{'shifted': 21, 'charge': 21, 'vacuum': 84, 'degrees': 84, 'recover': 84, 'update': 71, 'order': 71, 'norm': 336, 'saturation': 13, 'negative_control': 1} 786
{'complex_nonunit': 16, 'regular': 71, 'transpose_failures': 51, 'nullity_2': 8, 'nullity_4': 3, 'nullity_6': 1, 'nullity_8': 1}
```

The 16 complex nonunit cases count shifted input matrices. The 84 subtractions include 71 regular and 13 singular cases, with full saturation through dimension eight. The transpose substitution fails 51 times as expected.

A second run checks both restriction orders in a finite factorization model and enumerates nonuniform sector sizes. Here $N$ in the code counts matrix coordinates, $W$ has eigenvalues $d,1,\ldots,1$, $L$ is a signed cyclic permutation, and the matrix tested is $WLW$. The sector loop uses rational box weights and signed-divisor losses.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import prod
c=Counter()
def ck(k,ok):
    if not ok: raise ArithmeticError(k,c)
    c[k]+=1
for d in range(2,8):
    N=d*d
    u=Q(d-1,N)
    # W=I+u*11^T. L is a signed cyclic permutation.
    for seed in range(4):
        s=[1-2*int((i+seed)%5==0) for i in range(N)]
        def G(i,j):
            return (s[i]*int(j==(i+1)%N)+u*(s[i]+s[j-1])+u*u*sum(s))
        for k in (1,N//2,N):
            B=k*(1+Q(d*d-1,N))
            ck('local',B<=2*k)
            for flip in (False,True):
                v=sum((G(i,j) if flip else G(j,i))**2 for i in range(k) for j in range(N))
                ck('one_sided',v/d**2<=B)
for r in (2,3):
    x=Q(1,2**(r**4))
    for V in range(1,11):
        w=[Q(1,2**(r**4+i%3)) for i in range(V)]
        a=2*sum(prod(I) for j in range(1,V+1) for I in combinations(w,j))
        ck('sectors',a==2*(prod(1+y for y in w)-1))
        ck('binomial',a<=2*((1+x)**V-1)<=4*V*x)
        for e in (Q(0),V*x,Q(1,4),Q(1,2)):
            ck('signed',a/(1-e)<=8*V*x and (1+a)/(1-e)<=1+2*(e+4*V*x))
print(dict(c),sum(c.values()))
PY
```

```text
{'local': 72, 'one_sided': 144, 'sectors': 20, 'binomial': 20, 'signed': 80} 336
```

The two independent runs give 1,122 checks. Together with the submitted checker the total is 2,339. The finite models test the algebra and summation estimates. Uniformity relies on the analytic estimates above. This is an internal AI review without external human refereeing or formal certification.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
