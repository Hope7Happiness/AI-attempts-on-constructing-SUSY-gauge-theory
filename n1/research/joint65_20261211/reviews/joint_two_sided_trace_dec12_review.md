# Independent AI technical review of the two-sided trace and positive Wilson mass response

[#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270) · Wilson–Majorana · [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(6) on the preceding pure gauge event. Equations (1)–(2) and (4) use site-diagonal spin tests with the color identity. The trace norm in (5) allows arbitrary contractions. Equation (6) retains the finite-period term and requires strictly positive Wilson mass.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/d5050662939f9eae94e5ea8c3ac930bc74ee2f63) `d5050662939f9eae94e5ea8c3ac930bc74ee2f63` adds only the first two files to its sole parent `4c2e1fa2ab6ae98d240138b217c1178c38273a70`. The projected and strip proofs match their earlier revisions. The last six files agree with the declared input main `9cc248044e78044d4f25d7c2b365d0b67b80a875`. I compared `git ls-tree`, revision lookups and `git hash-object` on the full bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `joint_two_sided_trace_dec12.md` | `be27dd1d34698ed9d6bf8ee6f4358e87922b3ace` |
| `check_joint_two_sided_trace_dec12.py` | `0ed7ca44132de3fc0fcfbf4dccfbe063d6145210` |
| `joint_projected_residual_dec12.md` | `de8fad41c9713a4df50a3ffc14457a67f5e0e9d4` |
| `joint_strip_law_dec12.md` | `0463a455ae4b7f3692359626d6d3490d8b8326c0` |
| `transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` |
| `thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../stage30_20261124/wilson/ward/current_and_ward.md` | `05529a8a27a14f7d99d927dc5f1daac5a51e85f5` |
| `../stage35_20261124/currents/positive_mass_contact.md` | `80ff6b6517f5e697022eba4751a2b6769a8e8566` |
| `wilson/local_scalar_lower_comparison.md` | `615111fde33601b1345f931678dd544db1ce76ae` |

## Both signs and the shared frame

The spectral theorem gives $\|G_{\pm s}\|\le1/s$ for $s>0$. At $m>0$, Wilson accretivity or the half-overlap circle gives $A^2\ge m^2$, hence the common bound $1/d$ including $s=0$. Since $G_{-s}^*=G_s$,

$$
 K_s-K_{-s}^*L_s
 =G_s(1+L_s)-(1+L_{-s}^*)G_sL_s
 =G_s-L_{-s}^*G_sL_s .
$$

The diagonal of $K_s$ agrees with free, as $g_y(y)=1$ and $\chi(y,y)=1$. For fixed $y$ the part of the linear term from $x$ is

$$
 \operatorname{tr}\!\left[J_0(y)K_{-s}(x,y)^*L_s(x,y)\right]
 =
 \operatorname{tr}\!\left[J_0(y)\chi(x,y)
 G_{{\rm f},-s}(x,y)^*g_y(x)L_s(x,y)\right].
$$

Thus the residual is evaluated in exactly its own column frame. The free commutator costs $C\sqrt V$ by the two Hilbert–Schmidt bounds, at most $CV/\beta$ at the stated volumes. In the single-hop contribution the entire color dependence is $\operatorname{tr}(O-1)=-\|O-1\|_{\rm HS}^2/2$. The site test may depend on the field because the bound is pointwise and the test acts trivially on color.

The overlap contour identity is $R-R_{\rm f}=R_{\rm f}\Delta R_{\rm f}+R_{\rm f}\Delta R\Delta R_{\rm f}$. In the second term replace the product of changed hop norms by half their squared sum. Exponential convolution absorbs the displacement powers from both free kernels and sums out the unmarked hop. Each pair therefore costs at most $Cr^{-6}$ times the convolution of $b_y^2$ against a fixed decaying exponential at $x$. Outside the translated strip estimate the cutoff forces a displacement of at least $N/3-N/5$. At fixed $x-y$ both the trivial $CV$ and the projected proof's full squared bound apply after summing in $y$. Counting the $Cr^3$ displacements at radius $r$ gives, per site,

$$
 C_B\left[\frac1\beta\sum_{\substack{1\le r\le\beta\\\mathrm{radii}}}r^{-2}
 +\beta^{-5/3}\sum_{\substack{1\le r\le\beta\\\mathrm{radii}}}r^{-1}
 +\sum_{\substack{r>\beta\\\mathrm{radii}}}r^{-3}\right]
 +Ce^{-c'N}\le C'_B/\beta .
$$

This proves (4) at each sign. Independent polar contractions at each site attain the sum of trace norms of the color-traced spin blocks.

## Quadratic term

Every band projection commutes with both resolvents. The low projection has rank at most $C_B V q^4$, and a band at $v\ge q$ has rank at most $C_B V v^4$. Enlarge the scale by a fixed factor covering the rank constant and cap it at four, since $12V\le4^4 V$. The projected difference then costs at most

$$
 C_B\sqrt{V/\beta}\,\sqrt{\min(v,s)}
 + C_B\sqrt V\,\beta^{-5/6}(1+\log\beta)
$$

because the enlarged scale is at most a fixed multiple of $v$. For the low band the ordinary squared cost is $C_B V q/\beta=C_B Vq^4$, so the product trace norm after the resolvent costs $C_B Vq^4/d$. The difference can use twice this estimate.

On a higher band the individual term costs at most $(C_B V/\beta)v/\max(v,s)$. The number of bands through the fixed upper spectral bound is at most $C_J(1+\log\beta)$. In the difference the bands $v\le s$ contribute at most twice the ordinary bound in each band, with the sum of $v/s$ bounded by two. For $v>s$, insert the band on both sides of each resolvent in

$$
 T_s-T_{-s}=
 (L_{-s}-L_s)^*G_sL_s
 +L_s^*(G_s-G_{-s})L_s
 +L_s^*G_{-s}(L_s-L_{-s}).
$$

The middle resolvent is $2is(A^2+s^2)^{-1}$, bounded there by $2s/v^2$. The middle term costs $C_B(V/\beta)s/v$. Each outer change, using Schatten Hölder, costs at most

$$
 \frac{C_B V}{\beta}
 \left[\sqrt{s/v}+\frac{q(1+\log\beta)}{\sqrt v}\right].
$$

The geometric sums give fixed bounds for $s/v$ and $\sqrt{s/v}$. The last sum is at most $\sqrt q(1+\log\beta)/(1-2^{-1/2})$, bounded for $\beta\ge1$. At $s=0$ the difference vanishes exactly. This proves (5) in trace norm.

Subtract the two identities (3) and use (4) twice. With the identity test, the derivative of $F-F_{\rm f}$ is $1/(4i)$ times the trace of the sign difference in (1). Integrating $1/d\le1/s$ over $[u,t]$ gives (2). An interacting kernel of rank $k$ contributes $(k/2)\log(t/u)$, so integration to zero needs a separate argument there.

## Positive Wilson masses

The preceding event depends on the strips alone. The Wilson compact mass interval may include $[0,1]$ throughout this step. The oriented Pfaffian is real by the charge congruence, has leading coefficient one in degree $6V$, and has no zero for positive mass by accretivity. The negative-exponent factor $(-1)^{6V}$ is one. Differentiating $P_m^2=\det D_W(m)$ at one site gives half the full diagonal inverse trace. At $s=0$ the spin test $\mathrm{chir}$ times arbitrary site phases gives precisely the phased sum of those inverse traces before taking the factor $1/2$. For $m\ge q^2$ both $\beta^{-1}(1+\log\beta)$ and $q^4/m$ are bounded by $Cq^2$.

For $a>0$, on the span from the $i$th increasing eigenvalue of $W$ upward the lower bound on $\|D_W(a)v\|/\|v\|$ is $\lambda_i(W)+a$. This subspace has codimension at most $i-1$ and gives the singular-value bound by min–max. The absolute closed-walk comparison retains all twelve internal components and permits the real spin seam. At time $r\ge1$ the scalar periodic heat trace is at most $C(1+N/\sqrt r)^4\le C'(1+V/r^2)$. Testing at $r=1/t$ bounds the count through $t$ by $C(1+Vt^2)$. The previous count gives the other branch $C_B V(t^4+q^4)$.

For $a<q^2$, integrating $2t^{-3}$ per counted singular value gives the following contributions, with the constant term integrated on the entire interval starting at $a$,

$$
 \begin{aligned}
 \int_a^\infty 2t^{-3}\,dt&=a^{-2},\\
 \int_a^{q^2}2t^{-1}\,dt&=2\log(q^2/a),\\
 \int_{q^2}^1 2t^{-3}(t^4+q^4)\,dt&=2(1-q^4),\\
 \int_1^\infty 24Vt^{-3}\,dt&=12V .
 \end{aligned}
$$

These yield the claimed squared Hilbert–Schmidt estimate. The derivative of the inverse is $-D_W(a)^{-2}$. Even for a nonnormal matrix its trace norm is at most the squared Hilbert–Schmidt norm of the inverse. Testing by diagonal phases bounds the sum of absolute site traces. The free squared Hilbert–Schmidt cost is at most $CV$ by the shifted grid. Finally,

$$
 \int_m^{q^2}a^{-2}da=m^{-1}-q^{-2},\qquad
 \int_m^{q^2}\log(q^2/a)\,da
 =q^2-m-m\log(q^2/m)\le q^2 .
$$

Together with the endpoint estimate at $q^2$ this proves (6), including the sum with absolute values taken at individual sites.

## Exact replay

The submitted checker reported 6,282 counted tests. My four independent scripts passed **18,538** assertions, respectively 117, 252, 17,724 and 445. Run the following from a checkout containing the submission.

The first script uses a finite three-site model with noncommuting color rotations, independent column frames, two spin slots and complex spin tests. It evaluates the paired color trace at each site pair, including the free commutator. The second checks the band products as two-by-two matrices using $\|X\|_1^2=\|X\|_{\rm HS}^2+2|\det X|$. The third tests dyadic scale enlargement, both sums, zero shift and positive mass. It uses $\log k\le k-1$ and $2^{-1/2}\le3/4$. The fourth checks exact antiderivatives and site response in nonnormal accretive matrices.

~~~sh
git show d5050662939f9eae94e5ea8c3ac930bc74ee2f63:n1/research/joint65_20261211/check_joint_two_sided_trace_dec12.py | python3 -I -B -
python3 -I -B - <<'PY'
from sympy import Matrix, I, Rational as Q, eye, zeros, diag, kronecker_product as kron, expand
def unit(i,j,p,q):
    R=eye(3)
    R[i,i]=R[j,j]=Q(p*p-q*q,p*p+q*q)
    R[i,j]=Q(2*p*q,p*p+q*q)
    R[j,i]=-R[i,j]
    return R
def block(B,i,j,d):return B[d*i:d*(i+1),d*j:d*(j+1)]
def build(f):
    return Matrix.vstack(*(Matrix.hstack(*(f(i,j) for j in S)) for i in S))
def zero(X):return all(expand(x)==0 for x in X)
S=range(3)
R=unit(0,1,1,1)
U=unit(1,2,1,1)
V=unit(2,0,1,2)
f=Matrix([[1,2],[-1,1]])/5
h=Matrix([[4,1],[1,3]])
F=build(lambda i,j:h+i*eye(2) if i==j else (f if i<j else f.T))
links={(0,1):R,(0,2):U,(1,2):V}
def O(i,j):
    if i==j:return eye(3)
    return links[i,j] if i<j else links[j,i].T
A=build(lambda i,j:kron(block(F,i,j,2),O(i,j)))
def g(i,y):
    return eye(3) if i==y else R**(1+y)*U**(1+i)*V**(i+y)
J=[Matrix([[0,I],[-1,0]]),diag(I,-1),Matrix([[0,1],[1,0]])]
test=diag(*(kron(t,eye(3)) for t in J))
cnt=0
def X(s):
    Z=(F-I*s*eye(6)).inv()
    return build(lambda i,j:block(Z,i,j,2)*(1 if i==j else Q(1,2)))
def K(Y):
    return build(lambda i,y:kron(block(Y,i,y,2),g(i,y).T))
for s in (0,Q(1,3),-Q(1,3)):
    x,z=X(s),X(-s)
    B=A-I*s*eye(18)
    G=B.inv()
    k,l=K(x),K(z)
    L=(B*k-eye(18)).applyfunc(expand)
    M=(B.H*l-eye(18)).applyfunc(expand)
    assert zero(G-k+l.H*L-M.H*(G*L).applyfunc(expand))
    cnt+=1
    H=((F-I*s*eye(6))*x-eye(6)).applyfunc(expand)
    paired=0
    for i in S:
        for y in S:
            t=J[y]*block(z,i,y,2).H
            ans=3*(t*block(H,i,y,2)).trace()
            for j in S:
                E=g(i,y)*O(i,j)*g(j,y).T-eye(3)
                assert 2*E.trace()==-(E.T*E).trace()
                ans-=Q(1,2)*(E.T*E).trace()*(t*block(F,i,j,2)*block(x,j,y,2)).trace()
                cnt+=1
            got=(kron(J[y],eye(3))*block(l,i,y,6).H*block(L,i,y,6)).trace()
            assert expand(ans-got)==0
            cnt+=1
            paired+=ans
    assert expand(paired-(test*l.H*L).trace())==0
    assert all(zero(block(k,y,y,6)-kron(block(x,y,y,2),eye(3))) for y in S)
    cnt+=2
print(cnt)
PY
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as Q, I, diag, eye, expand
def sq(X):return expand((X.H*X).trace())
def bounded(X,w):
    gap=w-sq(X)
    a=expand(X.det())
    return gap>=0 and gap**2>=4*expand(a*a.conjugate())
cnt=0
X=Matrix([[1,I],[1+I,2],[-1,3*I],[2,1-I],[7,-1]])
Y=Matrix([[2,1],[-1,2*I],[I,2],[3+I,I],[1,3]])
for q in [Q(1,2),Q(1,9)]:
    for a in [0,q**2,1]:
        eig=(a,q+a,-q-a,2*q+a,5*q+a)
        A=diag(*eig)
        for s in [0,q*q,q,2*q,1]:
            if not max(a,s):continue
            R=(A-I*s*eye(5)).inv().applyfunc(expand)
            U=X+I*s*Y
            W=X-I*s*Y
            for v in (0,q,2*q,4*q,8*q,16*q):
                P=diag(*(int(bool(abs(z)<=q if not v else v<abs(z)<=2*v)) for z in eig))
                if not P.trace():continue
                g=Q(1)/max(a,s) if not v else Q(1)/max(s,v)
                C=P*W
                D=P*U
                T=(C.H*R*D).applyfunc(expand)
                assert bounded(T,g*g*sq(C)*sq(D))
                cnt+=1
                if v>s:
                    pieces=[(C-D).H*R*D,D.H*(R-R.H)*D,D.H*R.H*(D-C)]
                    assert (sum(pieces[1:],pieces[0])-T+T.H).applyfunc(expand)==0*eye(2)
                    assert bounded(pieces[0],sq(C-D)*sq(D)/v**2)
                    assert bounded(pieces[1],4*s*s*sq(D)**2/v**4)
                    assert bounded(pieces[2],sq(D)*sq(D-C)/v**2)
                    cnt+=4
print(cnt)
PY
python3 -I -B - <<'PY'
from fractions import Fraction as F
cnt=0
for k in range(1,31):
    q=F(1,k*k)
    beta=k**6
    assert q**4==q/beta
    cnt+=1
    for i in range(k+1):
        s=F(i*i,k*k)
        low=mid=outs=extra=0
        for j in range(18):
            v=q*2**j
            scale=min(4,7*v)
            assert scale>=q and scale<=7*v and min(scale,s)<=7*min(v,s)
            cnt+=1
            if v<=s:
                low+=v/s
            else:
                mid+=s/v
                w=F(3,4) if j%2 else 1
                w/=2**(j//2)
                assert 2**j*w*w>=1
                cnt+=1
                outs+=i*w
                extra+=F(1+6*(k-1),k)*w
        assert low<=2 and mid<=2 and outs<=4 and extra<=21
        cnt+=1
        for m in (0,q*q/2,q*q,1,9):
            d=max(m,s)
            if d>0:
                assert (m*m+s*s)>=d*d
                cnt+=1
print(cnt)
PY
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as Q, diag, eye, zeros, log, symbols, diff, simplify
cnt=0
a,m,q,t=symbols('a m q t',positive=True)
L=log(q*q/a)
assert simplify(diff(a*(1+L),a)-L)==0
assert simplify(diff(t*t-q**4/t**2,t)-2*(t**4+q**4)/t**3)==0
assert simplify((t*t-q**4/t**2).subs(t,1)-(t*t-q**4/t**2).subs(t,q*q)
                -2*(1-q**4))==0
assert simplify(diff(-1/a,a)-1/a**2)==0
cnt+=4
W=diag(0,1,0,2)
H=diag(1,1,-1,-1)
sites=(diag(1,0,1,0),diag(0,1,0,1))
for j in range(-4,5):
    B=Matrix([[j,j+1],[1-j,j*j]])/5
    D=W+zeros(2).row_join(B).col_join((-B.T).row_join(zeros(2)))
    assert H*D*H==D.T and D+D.T==2*W
    cnt+=1
    for k in [1,2,3,7,17,101]:
        u=Q(1,k*k)
        X=D+u*eye(4)
        Y=X.inv()
        assert X.det()>0
        assert (Y.T*Y).trace()<=((W+u*eye(4))**(-2)).trace()
        assert sum(abs((P*Y**2).trace()) for P in sites)<=(Y.T*Y).trace()
        cnt+=3
        for P in sites:
            Z=(X+t*P).det().expand()
            assert Z.diff(t).subs(t,0)==X.det()*(P*Y).trace()
            assert (diag(P,P)*diag(Y,Y.T)).trace()==2*(P*Y).trace()
            cnt+=2
        h=Q(1,k+1)
        T=(X+h*eye(4)).inv()
        assert T-Y==-h*Y*T
        cnt+=1
print(cnt)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
