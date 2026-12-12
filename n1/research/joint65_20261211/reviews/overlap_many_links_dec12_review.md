# Independent AI technical review of isolated neutral quartet stability

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (4)–(10) under (1)–(3), the stated metric and separation conditions, and the extra reading hypothesis for the outside test in (5). The projection and inverse in (4) and (5) refer to the moving spectral spaces. The two estimates in (10) use the fixed compression. The results include $\sigma=0$. They make no assertion about how frequently the reference bounds hold.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/ca6581287974d3e017ae0b2141836a29511f4ca9) `ca6581287974d3e017ae0b2141836a29511f4ca9` adds only the first two files to its sole [parent and input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7cd04130c4fd087b984ac7ce257df1064d7c31ed) `7cd04130c4fd087b984ac7ce257df1064d7c31ed`. The other files are unchanged at that parent. I verified the tree entries, revisions and hashes of the complete bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_many_links_dec12.md` | `ea3ef033520ea51019dfa62972e6e66160d92f5c` |
| `check_overlap_many_links_dec12.py` | `09f9598bfa877e489f79df873eda21606c2d59f5` |
| `../overlap_adjoint_20261205/gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` |
| `../overlap_adjoint_20261205/spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `../overlap_adjoint_20261205/marked_locality.md` | `0b5c0f5b8866befacdf4454b1467a008cdf697c7` |
| `../overlap_adjoint_20261205/positive_quartet_vacuum_radial_average.md` | `f37c56065e67cf16906c5aeccb5ad017003cda1e` |
| `../overlap_adjoint_20261205/higher_order_real_fiber_opening.md` | `4bf65ff5871e0586dc035156ab371cfb5b5b537f` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` |

I separately fetched [the original November source, lines 52–64](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L64) at `986dd35e0c0c930b90b0cd5886fb066ff7126be0`. The full file rehashes to Git blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, matching the source registry. The half factor and the doubled right side in `gw` agree. The thermal seam uses the generic frame as in the local operator audit. I did not run Lean.

## Locality and simultaneous variations

The adjoint plaquette cap is $1/60$, so the reference Wilson bounds are $H^2\ge1/2$ and $\|H\|\le13$. Real variations use inverse backward transports, also the analytic continuation on complex link charts. For each orientation the shift variation is a block multiplication times a permutation. Its norm is at most the largest single-link variation. Thus the entire stencil change is bounded by $Ch$ independently of $l$, including the intermediate fields. One may fix a contour enclosing the positive interval with a constant margin from both real spectral bands. The small norm change preserves the resolvent estimate there even for nonnormal complex perturbations.

Since $A=(\mathrm{chir}+\operatorname{sign}H)/2$, its change is exactly the change of the positive spectral projection of $H$. At a single insertion the perturbed stencil has both endpoints in the finite shape. Conjugating each resolvent with either sign of the exponential weight changes the stencil norm by at most $C(e^{a'}-1)$. Taking $a'$ small and $a<a'/2$ gives bounded outgoing and incoming weighted legs, hence $\|H_i\|\le Ch$ after removing the endpoint weights. The block row obeys $\|K\|^2=\|\sum_{i\ \mathrm{chosen}}K_i^2\|\le C$ by summability over translates.

For the sum of individual insertions the replacement of the full left resolvent by its single-change counterpart produces a second insertion at a distinct mark. Between the two finite stencils the single-change resolvent has a block bounded by $C e^{-a'\mathrm{dist}(i,j)}$. Its accompanying factors have uniformly bounded rank and each stencil costs $Ch$. Integrating the resulting trace norm gives

$$
 \|E\|_1\le C h^2l^2 V^{-a'C_*}\le V^{-30}
$$

for instance if $a'C_*>31$ and $V$ is large. This proves (6). Once the compressed inverse bound below is known, restoring $E$ changes the inverse in trace norm by at most $CV^{-29}$ by two inverse factors. The hard trace log costs at most $C\sqrt V\,V^{-30}$. Left and right multiplication by bounded $A'$ and the projections gives the stated $O(V^{-28})$ allowance for (7).

## Fixed and moving subspaces

Because $A^2=D^\dagger D$ and $P$ is a separated spectral projection of this square, $P$ commutes with $A,D$ and chirality. In particular $R=Q R Q=R^\dagger$, $\|R\|=1/\sigma_5$, and $\|R K_i\|_{\rm HS}=\|G K_i\|_{\rm HS}$ since $K_i$ commutes with chirality. The direct-sum norms in the submission follow by summing the squared column norms. Moreover $\|T_d\|\le B$ and the off-diagonal remainder has operator norm at most $B V^{-1/4}$. Thus $\|H_*T\|<1/2$ eventually without requiring $h l$ to tend to zero.

Ignoring $E$ temporarily, multiplication on $Q$ gives the first inverse formula of (7). The identity $H_*-J T H_*=J$ gives the graph term, and subtracting the graph term from the diagonal compression gives the last line of (7). The product of the two Hilbert–Schmidt legs bounds the inverse difference in trace norm by $Ch l$, the graph correction in norm by $Ch l/\sqrt V$, and the Schur correction by $Ch l/V$. These inequalities survive restoration of $E$.

The hard lower bound on $Q$ follows from $\|R_B\|\le\sigma_5^{-1}+Ch l$. On the four-dimensional graph the two components of $P-R_B A'P$ are orthogonal and $A'$ maps it into $P$ by the Schur matrix. The singular min–max inequalities give the two spectral bounds of (4). More explicitly,

$$
 \sqrt V d\le C(V^{-1/6}+hV^{-3/8}),\qquad
 \sqrt V d\longrightarrow0 .
$$

All intermediate small real rotations satisfy the same bounds, since the stencil gap persists even at intermediate points. The separated projection of $D^\dagger D$ varies continuously and its chiral ranks are integer-valued and constant. The two chiral quaternionic lines, together with even eigenspace multiplicities and conjugate pairing, leave either one nonreal quartet or four zero slots.

Left multiplication of $Q A'P'$ by $R_B$ gives (8) after separating $P+Q$ on the input. The potentially large term satisfies

$$
 \|R_B P'A'P'\|\le C\sqrt V\,d\,\|Q P'\|
$$

because $R_B=R_B Q$. Absorption gives $\|QP'\|\le Ch l/\sqrt V$. Equal projection ranks give $\|P-P'\|=\|QP'\|$ by their principal angles. In (9), $P R'=(P-P')R'$ and $R_B P'=R_B(P'-P)$ have norm at most $Ch l$. The graph term costs at most $Ch l$ as well. All three have rank at most four. Adding the trace-norm estimate for $R_B-R$ proves the Hilbert–Schmidt assertion of (4).

## Chosen and outside readings

The exact identity $J-J_d=-J_d(T-T_d)J$ gives a Hilbert–Schmidt error at most $Ch^2V^{-1/4}$. Thus both $TJ-T_dJ_d$ and $JT-J_dT_d$ have Hilbert–Schmidt norms at most $ChV^{-1/4}$. For a selected block the diagonal part of $TJ K^\dagger P$ costs $Ch/\sqrt V$, and the error costs at most $ChV^{-1/4}\sqrt{l/V}$ in the entire column. In the inverse change the diagonal term of $RK JT$ costs $Ch$ per chosen block and its error at most $Ch\sqrt l V^{-1/4}$. For the outside test use directly the assumed $\|K_i R K\|_{\rm HS}$ and its adjoint in (7). This proves the two fixed-compression estimates with the stated $b_i$.

By self-adjointness $\|K_iR_B\|_{\rm HS}\le C$. Multiplying (8) on the left by $\sqrt V K_i$ bounds its last term by $Ch l d$ because the intervening $QP'$ retains the projection angle. The omitted $P$ component costs

$$
 \sqrt V\|K_i P(P'-P)\|_{\rm HS}
 \le C h l/\sqrt V .
$$

Since $d\le C/\sqrt V$, taking adjoints gives the claimed scaled local projection estimate and $\|P'K_i\|_{\rm HS}\le C/\sqrt V$. In particular the local step in (9) uses the second occurrence of the moving projection,

$$
 R_B P'K_i=R_B(P'-P)P'K_i,\qquad
 \|R_B P'K_i\|_{\rm HS}\le Ch l/\sqrt V .
$$

The two terms containing $R'K_i$ have combined coefficient at most $Ch l/\sqrt V$. This tends to zero uniformly in the allowed range of $l$, giving the claimed absorption and (5). The selected case also gives change at most $Ch$ at a single varied translate.

On the whole selected set, comparison with $T_d-T_dJ_dT_d$ gives off-diagonal Hilbert–Schmidt cost $CV^{-1/4}$ for $K^\dagger R_B K$. The moving correction costs at most

$$
 \|K\|\left(\sum_{i\ \mathrm{chosen}}
         \|(R'-R_B)K_i\|_{\rm HS}^2\right)^{1/2}
 \le Ch l^{3/2}/\sqrt V
 \le ChV^{-5/16}.
$$

Thus the ordered-pair estimate (3) holds at the varied field. This summation uses the block-row operator norm only once.

## Determinants and the low Schur matrix

On the fixed $Q$ space Sylvester's identity gives the hard determinant ratio $\det(1+H_* T)$ before the square root, ignoring the trace error already bounded. Its diagonal counterpart is the product of the exact single-change ratios. Factoring the latter leaves $1+J_d(T-T_d)$. The correction is block off-diagonal, of zero trace, with squared Hilbert–Schmidt norm at most $Ch^2V^{-1/2}$. The trace logarithm from degree two onward is bounded by twice that squared norm. Taking half the real part yields the first line of (10). The diagonal log costs at most $Ch$ per change by the trace norm estimate in the submission. The fixed Schur difference in the second line is $\mathrm{chir}\,P K(J-J_d)K^\dagger P$ up to the restored error, hence after multiplying by $V$ its bound is $Ch^2 l V^{-1/4}+CV^{-27}$.

For $X=P-R_B A'P$ restricted to $P$, $D'X=PS$ and $PX=P$. Compressing the overlap identity gives $S+S^\dagger=2S^\dagger S$. The opposite chiralities are exchanged by the skew-adjoint $S(1-S)^{-1}$, whose inverse factor exists since $\|S\|\le d$. Each off-diagonal entry is quaternionic between the two lines. If its quaternion norm is $|y|$, the squared singular values of $S$ all equal $|y|^2/(1+|y|^2)$. Thus $|\det S|^{1/2}=\|S\|^2$, including the kernel case.

## Reproducible checks

From the repository root the submitted checker passed **3,717** assertions using Python 3.13.2 and SymPy 1.14.0.

~~~sh
c=ca6581287974d3e017ae0b2141836a29511f4ca9
p=n1/research/joint65_20261211
git show -s --format='%H %P' "$c"
git diff --name-status "$c^" "$c"
git show "$c:$p/overlap_many_links_dec12.md" | git hash-object --stdin
git show "$c:$p/check_overlap_many_links_dec12.py" | git hash-object --stdin
git show "$c:$p/check_overlap_many_links_dec12.py" | python3 -I -B -
~~~

My independent **292** exact assertions check complex quaternionic mixing through a zero quartet and separate rectangular perturbations with two through six interacting blocks and an outside test. The latter are finite compression identities and scale tests. The general lattice bounds are the analytic estimates above.

~~~sh
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as F, I, diag, eye, zeros
n = 0
def check(v):
    global n
    assert v
    n += 1
def eq(x, y):
    check((x-y).expand().is_zero_matrix)
def pair(a,b,c,d):
    return Matrix([[a+I*b,c+I*d],[-c+I*d,a-I*b]])
def overlap(u,t):
    Y = zeros(2).row_join(t*u).col_join((-t*u.H).row_join(zeros(2)))
    return ((t*t*eye(4)+Y)/(1+t*t)).expand()
C = diag(1,1,-1,-1,1,1,-1,-1)
P = diag(eye(4),zeros(4))
Q = eye(8)-P
u,v = pair(1,1,1,1)/2,pair(1,-1,1,-1)/2
W = diag(u,v)
for j in range(-4,5):
    t = F(j or 1,120)
    U = diag(eye(4),eye(4))*(1-t*t)
    U[:4,4:],U[4:,:4] = -2*t*W,2*t*W.H
    U = U/(1+t*t)
    eq(U.H*U,eye(8))
    D = (U*diag(overlap(v,F(j,200)),overlap(u,F(1,2)))*U.H).expand()
    A,L = C*D,(U*P*U.H).expand()
    eq(A,A.H)
    eq(D+D.H,2*D.H*D)
    eq(A*L,L*A)
    B = diag(zeros(4),A[4:,4:].inv())
    R = (U*diag(zeros(4),(C[4:,4:]*overlap(u,F(1,2))).inv())*U.H).expand()
    eq(A*R,eye(8)-L)
    eq(Q*L,-B*A*P*L+B*L*A*L)
    eq(R-B,P*R-B*L-B*A*P*R)
    X = (P-B*A*P).expand()
    S = (D*X).expand()[:4,:4]
    eq(D*X,diag(S,zeros(4)))
    eq(S+S.H,2*S.H*S)
    Z = (S*(eye(4)-S).inv()).expand()
    eq(Z,-Z.H)
    eq(C[:4,:4]*Z,-Z*C[:4,:4])
    g = (S.H*S).expand()[0,0]
    eq(S.H*S,g*eye(4))
    check(S.det(method='domain-ge')==g**2 and (g==0)==(j==0))
for l in range(2,7):
    m = 2*l
    V = 2**24
    H = diag(*(Matrix([[1,k],[k,-1]])/512 for k in range(l)))
    K = Matrix(4+m,m,lambda i,j: F((-1)**(i*j+j),4096) if i<4
               else int(i-4==j)+F(1+i%3,4096*l))
    R = diag(zeros(4),*(F((-1)**j,j+1) for j in range(m)))
    T = K.T*R*K
    Td = diag(*(T[i:i+2,i:i+2] for i in range(0,m,2)))
    J,Jd = [(eye(m)+H*t).inv()*H for t in (T,Td)]
    E = Jd*(T-Td)
    check(E.trace()==0)
    eq(J-Jd,-E*J)
    eq((eye(m)+H*Td)*(eye(m)+E),eye(m)+H*T)
    A = diag(zeros(4),R[4:,4:].inv())+K*H*K.T
    B = diag(zeros(4),A[4:,4:].inv())
    eq(B,R-R*K*J*K.T*R)
    eq(K.T*B*K,T-T*J*T)
    eq((B*A)[:,:4],R*K*J*K[:4,:].T)
    eq((A-A*B*A)[:4,:4],K[:4,:]*J*K[:4,:].T)
    check(A[4:,4:].det()*R[4:,4:].det()==(eye(m)+H*T).det())
    check(abs((eye(m)+E).det()-1)<=(E.T*E).trace())
    for i in range(0,m,2):
        X = K[:,i:i+2]
        eq((B-R)*X,-R*K*J*T[:,i:i+2])
        eq(X.T*(B*A)[:,:4],T[i:i+2,:]*J*K[:4,:].T)
        check(V*(X[:4,:].T*X[:4,:]).trace()==8)
    check(((T-Td).T*(T-Td)).trace()**2*V<=1)
    def square(X):
        return (X.T*X).trace()
    h = F(1,64)
    check(64**2*square(T-T*J*T-Td+Td*Jd*Td)<=4)
    check(V**2*square(K[:4,:]*(J-Jd)*K[:4,:].T)<=64*h**4*l*l/64**2)
    for i in range(0,m+1,2):
        X = K[:,i:i+2] if i<m else Matrix.ones(4+m,2)/4096
        bound = 1 if i<m else F(l,64**2)
        check(square((B-R)*X)<=64*h*h*bound)
        check(V*square(X.T*(B*A)[:,:4])<=64*h*h*bound)
    check(64**2*square(X.T*R*K)<=1)
print(n)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
