# Independent AI technical review of terminal visibility and massless current bounds

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305) · adjoint overlap · C14 and C18.

Human operator Li Botao. Derivation by OpenAI Codex GPT-6 `/root`. Distinct internal AI technical reviewer OpenAI Codex GPT-6 `/root/overlap_review`. 12 December 2026. No external human refereeing, formal verification or grade change.

**Verdict.** I accept (1)–(4) with their stated classes and original vacuum normalization. The terminal statement is restricted to $\mathcal T$. The two-current comparison retains its signed expectation on $\mathcal G_2^c$, and the four-current bound retains $b_{\rm rem}$, including possible four-zero-mode saturation. These estimates leave the unrestricted limits open.

## Immutable inputs

[Submission](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/32cc8b0b4cfa518c058d2933563b7a5739f2140c) `32cc8b0b4cfa518c058d2933563b7a5739f2140c` adds only the first two files to its sole [parent](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/94f3290154bde3e3619629f5fb4b4d5aaca987a5) `94f3290154bde3e3619629f5fb4b4d5aaca987a5`. The third file agrees with that parent. The fourth agrees with the [corrected selection result](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8fd794c10f6d744f8e3f2ab701c40142143b191a) `8fd794c10f6d744f8e3f2ab701c40142143b191a`. All remaining files agree with [input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/7cd04130c4fd087b984ac7ce257df1064d7c31ed) `7cd04130c4fd087b984ac7ce257df1064d7c31ed`. I compared `git ls-tree`, the specified revisions and `git hash-object` for complete bytes relative to `n1/research/joint65_20261211/`.

| File | Git blob |
|---|---|
| `overlap_opening_sources_dec12.md` | `417a3df8282b50ac41b9460efa52ef29d570662f` |
| `check_overlap_opening_sources_dec12.py` | `bccabce8914e75b5cbb9efc2d6635d71eb05b0f7` |
| `overlap_joint_density_dec12.md` | `4f74e22e1cd8825819e3395bfdf498945a879f93` |
| `overlap_joint_opening_dec12.md` | `5a3f620d50a30e191860d46b68f33a1dc9625322` |
| `overlap_current_transport_dec12.md` | `284a249344bc3ef9cbf03b2f85af7028d4c2b1e7` |
| `overlap_massless_marks_dec12.md` | `5d0cf114c43cd71d4a5d0ef555763153b13dc759` |
| `overlap_four_currents_dec12.md` | `76db072f6aa57ef84d36511481959580be62b23d` |
| `overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` |
| `../overlap_adjoint_20261205/terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `../overlap_adjoint_20261205/neutral_quartet_terminal_visibility.md` | `85d6e61c09bf0062077853138dcc007895b5f900` |
| `../overlap_adjoint_20261205/ward20_current_and_defect.md` | `b329e53892664337843c780a5750c964309e57af` |
| `../overlap_adjoint_20261205/nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |

## Terminal contact and the two visibility factors

The actual coisometry has $Q_b Q_b^*=1$ and $r=12\cdot32^4$ fixed complex slots. Sylvester's identity on an invertible field gives

$$
 \frac{T_b}{p_0}
 =\left(c_b+\frac1b\right)^{r/2}
 \left|\det\left(1+\frac{2}{b+1}
            Q_b(D^{-1}-1)Q_b^*\right)\right|^{1/2},
 \qquad c_b+\frac1b=\frac{1+b^{-1}}2 .
$$

Indeed $1/(bc_b+1)=2/(b+1)$. This factor retains the blocking noise. The half-overlap circle gives $D^{-1}+D^{-*}=2$ and $(D^{-1}-1)^*(D^{-1}-1)=|D|^{-2}-1$. The centered operator is skew-adjoint and anticommutes with chirality. Its hard contribution has norm at most $2(C_0 N+1)/(b+1)$ after compression. Each quaternionic line maps to a scaled isometry or zero, with opposite chiral images orthogonal. Thus the low part has at most four singular values, all equal when nonzero to

$$
 \frac{2}{b+1}d_+d_-\sqrt{\sigma^{-2}-1}.
$$

The determinant modulus to power one half for a skew-adjoint increment gives a power $1/4$ of one plus the squared singular value per complex slot. Bounded hard perturbation changes each ordered singular value by at most its norm. Hence the four low slots cost at most a constant times one plus the square of the displayed number. The other slots contribute a fixed constant since $r$ is fixed. Inserting (1) and $2N/(b+1)\le64$ gives $T_b/p_0\le C[1+(s_*/\sigma)^2]$ also when either image vanishes.

For $\sigma\le V^{-3/4}$, any fifth slot of the same size would violate $\|G\|_{\rm HS}^2\le A_0^2V$. The low plane is therefore unique in the range invoking the density estimate. The larger-mass bound is pointwise for each qualifying plane, so taking the union at degeneracy preserves it. The qualifying constraints are finite-dimensional projection tests and can also be expressed by existential quantification over compact orthonormal frames on each fixed spectral stratum.

At fixed sufficiently large cutoff the first cofactor tail of the density proof gives zero integrated $p_h$ at $\sigma=0$ on the specified class by decreasing $s$ to zero. The complementary inverse exists there, so $p_h>0$. The restricted gauge measure of that zero set vanishes and the undivided terminal integral there vanishes too.

For large $R$ the tail implies $\sigma\le C s_*/\sqrt R\le s_*<V^{-3/4}$. The sixth-power probability estimate therefore gives $CR^{-3}$, extended to $R\ge1$ by increasing the constant. The truncated first moment costs at most

$$
 R\cdot CR^{-3}+\int_R^\infty Ct^{-3}\,dt
 =\frac{3C}{2}R^{-2}.
$$

The moment integral above one is bounded by $Cp\int_1^\infty t^{p-4}dt=Cp/(3-p)$. These are full $Z_0$ units. At the lowest poles the new visibility threshold is $\sqrt L$ times the old $N/(\beta V)$ scale. The terminal word inequality for $b\ge3$ retains every noise subset and costs at most $2^r3^{r/2}$ times the top coefficient. Bounded gauge spectators cost their supremum norm.

## Two-current line

The original current has all six planes, four leaves per plane, $g^2=4/\beta$ and $\gamma^{ij}\gamma_\mu$ in that order. With the positive Majorana exponent the ordered line is $-F_xD^{-1}C^{-1}F_y^T$. Since $A=\mathrm{chir}\,D$, the identity $A^{-1}\mathrm{chir}=D^{-1}$ and the spectral projection of $A^2=|D|^2$ give the displayed $B_{xy}$ with its sign. The untwisted index is divisible by four and the negative chiral nullity is even, so the full nullity is divisible by four. Two rows cannot saturate any positive nullity.

For $h=\beta^{-1/2}$, (5) of the massless marks proof gives $\mathbb E_0(Y_xY_y\operatorname{tr}_y\Pi_h)\le C\beta^{-\epsilon}$, including $x=y$. Use disjoint translation-invariant cases. On the first and on the higher-multiplicity portion of the second the full inverse suffices. In the latter case at least one copy of $\sigma$ remains in the complement, so

$$
 \|D^{-1}\|_{\rm HS}^2=\|G\|_{\rm HS}^2+4\sigma^{-2}
 \le5 A_0^2 V .
$$

In the other case use $G$ and retain the low quartet separately. The unique projection is covariant under translations with the seam moved by spin signs. In all cases the vacuum mean of the selected squared inverse row norm at $x$ equals the translated average, at most $5A_0^2$. Spectral restriction decreases the total. The opposite projected endpoint costs $\sqrt{\operatorname{tr}_y\Pi_h}$, with the unitary charge and chirality factors preserving norms. Cauchy–Schwarz with the preceding moment gives $C\beta^{-\epsilon/2}$.

The remaining low line costs at most $C\beta\sqrt{l_xl_y}/\sigma$ since $\|F_x\|^2\le CY_x\le C'\beta$. At fixed displacement the average of $\sqrt{l_xl_y}$ over translations is bounded by $4/V$ because the two translates each sum to four. Above $V^{-3/4}$ this gives $C\beta V^{-1/4}$. At or below that threshold the event lies in $\mathcal A$ and (3) of the selection proof gives $C\beta^2/\sqrt L$. This proves the first line of (3). In the original full comparison the hard error is bounded by a vanishing term plus $C[1+(1+\log\beta)^2]/\sqrt\beta$. Removing the selected soft contribution leaves precisely the signed complementary expectation in the second line.

## Four currents and positive mark

Here the projection threshold changes to $h=\beta^{-\epsilon/3}$. The earlier four-current estimate (6) gives the same $C\beta^{-\epsilon}$ mixed curvature and local projector moment at this larger threshold. On the invertible selected cases choose the full inverse or the specified hard inverse with squared site-column norm at most $\beta^{\epsilon/2}$. The same site-row norm bound holds by normality. Thus the corresponding squared soft line costs at most $C\beta^{-\epsilon/2}$.

For the remaining quartet, Cauchy–Schwarz over translates gives

$$
 \frac1V\sum_{x\ \mathrm{sites}} l_x l_{x+y}
 \le\frac1V\sum_{x\ \mathrm{sites}} l_x^2
 \le C_1 L^\gamma/V^2 .
$$

The squared line then costs $C\beta^2L^\gamma V^{-1/2}$ above the small-pole threshold. Below it, $p_0/\sigma^2=p_h$ on the invertible locus, so the integrated cost is at most $C\beta^4L^{\gamma-1}$. Both vanish for fixed $\gamma<1$ and $\beta$ in the stated logarithmic range. The exact kernels in this selected set have zero gauge measure by the preceding cofactor argument.

On the remaining invertible set let $J_x=\operatorname{tr}_x(\Pi_h|D|^{-2})$ and $L_x=\operatorname{tr}_x\Pi_h$ as in the four-current proof. The squared soft line costs at most $C Y_xY_y\sqrt{J_x L_x J_y L_y}$. On this band $p_0 J_x\le\operatorname{tr}_x(\Pi_h M)/(1-h^2)$. Cauchy–Schwarz with the translation-invariant complementary indicator gives at most $C b_{\rm rem}^2$ eventually. The unrestricted hard squared error is $O(\beta^{-\epsilon/3})$ from (7) of the four-current proof. The transported lines have bounded second moments, so the product errors cost $o(1)+C(b_{\rm rem}+b_{\rm rem}^2)$. The three gluino pairings keep signs $+,-,+$ and the comparison uses one common face Gaussian, including all shared leaves.

For nullity four only the determinant of the four kernel-restricted rows times the complementary Pfaffian can survive. Its magnitude is bounded by $C p_2$ times the product of $\sqrt{Y_x\operatorname{tr}_x\mathbf1_{\ker D}}$ over the four rows. Hölder with the same complementary indicator costs $C b_{\rm rem}^2$ since $\Pi_h M=p_2\mathbf1_{\ker D}$ there. Larger kernels cannot be saturated. These bounds prove (4) also at coincident sites.

At $m_*=V^{-1/2}$ the massive quartet factor for squared massless singular value $v$ is $v+m_*^2(1-v)$. Its unmarked part is $v$ and its marked part is $m_*^2(1-v)$. The unique-mark projector sum restricted to $v\le h^2$ therefore has undivided weight $m_*^2\Pi_h M$, including one forced kernel mark at nullity four and zero at larger nullities. Summing over all sites supplies exactly $V$, canceling $m_*^2$. The complementary indicator belongs only in the numerator. The zero-mark denominator remains $Z_0/Z_{m_*}$, so the resulting positive reading equals $b_{\rm rem}^2$ with the stated normalization.

## Reproducible checks

From the repository root the submitted checker passed **9,814** assertions with Python 3.13.2 and SymPy 1.14.0. My independent exact tests passed **2,670** assertions.

~~~sh
c=32cc8b0b4cfa518c058d2933563b7a5739f2140c
p=n1/research/joint65_20261211
git show -s --format='%H %P' "$c"
git diff --name-status "$c^" "$c"
git show "$c:$p/overlap_opening_sources_dec12.md" | git hash-object --stdin
git show "$c:$p/check_overlap_opening_sources_dec12.py" | git hash-object --stdin
git show "$c:$p/check_overlap_opening_sources_dec12.py" | python3 -I -B -
~~~

The first block checks the complete contact determinant for a coisometry mixing hard and low quaternionic slots, including vanishing chiral images, and discrete normalized tails. The second checks ordered Berezin coefficients by direct Pfaffian complements, kernel saturation and coincidences, translated profiles and all zero- and one-mark weights with an unrestricted denominator.

~~~sh
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as F, eye, zeros, diag, I, expand
from itertools import product
n = 0
def check(t):
    global n
    assert t
    n += 1
def block(q):
    return zeros(2).row_join(q).col_join((-q.H).row_join(zeros(2)))
u = Matrix([[1+I,1-I],[-1-I,1-I]])/2
v = Matrix([[I,0],[0,-I]])
for j in (1,4,13):
    K = diag(block(j*u),block(v/3))
    D = (eye(8)+K).inv()
    check((D+D.H-2*D.H*D).expand()==zeros(8))
    check((D[:4,:4].H*D[:4,:4]).expand()==eye(4)/(1+j*j))
    axes = ((0,1),(1,0),(F(3,5),F(4,5)))
    for (p,a),(q,d) in product(axes,repeat=2):
        Q = diag(p,p,q,q).row_join(diag(a,a,d,d))
        check(Q*Q.H==eye(4))
        low = Q[:,:4]*K[:4,:4]*Q[:,:4].H
        check((low.H*low).expand()==(j*p*q)**2*eye(4))
        check((eye(4)+low).det(method='domain-ge')==(1+(j*p*q)**2)**2)
        for b in (3,9,81):
            c,x = F(b-1,2*b),F(2,b+1)
            left = c**4*(D+Q.H*Q/(b*c)).det(method='domain-ge')
            J = (Q*K*Q.H).expand()
            right = (c+F(1,b))**4*(eye(4)+x*J).det(method='domain-ge')
            check(expand(left-D.det(method='domain-ge')*right)==0)
            check(x*32*b<=64)
            check(J.H==-J)
for j in range(1,15):
    prob = [F(63,64**(i+1)) for i in range(j)]+[F(1,64**j)]
    check(sum(prob)==1)
    for k in range(j):
        R = 4**k
        check(sum(prob[k:])==F(1,R**3))
        check(sum(prob[i]*4**i for i in range(k,j+1))<=F(3,2*R**2))
    for p in (1,2):
        check(sum(prob[i]*4**(p*i) for i in range(j+1))<=1+F(p,3-p))
print(n)
PY
python3 -I -B - <<'PY'
from sympy import Matrix, Rational as F, diag, eye, zeros
from itertools import product, combinations
from math import prod
n = 0
def check(t):
    global n
    assert t
    n += 1
def pf(A):
    if not A.rows:return 1
    return sum((-1)**(1+j)*A[0,j]*pf(A.extract(S,S))
               for j in range(1,A.rows)
               for S in [[k for k in range(1,A.rows) if k!=j]])
def coeff(A,J):
    if len(J)!=len(set(J)):return 0
    R = tuple(i for i in range(8) if i not in J)
    sgn = (-1)**sum(i>j for i,j in combinations(J+R,2))
    return sgn*pf(A.extract(R,R))
e = Matrix([[0,1],[-1,0]])
C = diag(e,-e,e,-e)
X = zeros(2).row_join(eye(2)).col_join((-eye(2)).row_join(zeros(2)))
def D(t):
    return (t*t*eye(4)+t*X)/(1+t*t)
for a,b in product((F(0),F(1,3),F(2)),repeat=2):
    A = C*diag(D(a),D(b))
    p = pf(A)
    check(A.T==-A)
    check(p==a*a*b*b/((1+a*a)*(1+b*b)))
    if p: K = -A.inv()
    for i,j in product(range(8),repeat=2):
        check(coeff(A,(i,j))==(p*K[i,j] if p else 0))
    for i,j,k,l in combinations(range(8),4):
        z = coeff(A,(i,j,k,l))
        if p:
            check(z==p*(K[i,j]*K[k,l]-K[i,k]*K[j,l]+K[i,l]*K[j,k]))
        else:
            check(abs(z)==(b*b/(1+b*b) if l<4 and a==0 else
                           a*a/(1+a*a) if i>=4 and b==0 else 0))
for m in (3,5,8,11):
    v = [(i*i+3)%7+1 for i in range(m)]
    l = [F(4*x,sum(v)) for x in v]
    for d in range(m):
        y = l[d:]+l[:d]
        check(sum((a+b)/2 for a,b in zip(l,y))==4)
        check(sum(a*b for a,b in zip(l,y))<=sum(a*a for a in l))
for V in (5,16):
    for v in product((0,F(1,4),1),repeat=4):
        d = [x+F(1,V)*(1-x) for x in v]
        p = [F(1,V)*(1-x)/a for x,a in zip(v,d)]
        w = [prod(d)*prod(y if flag else 1-y for y,flag in zip(p,s))
             for s in product((0,1),repeat=4)]
        check(sum(w)==prod(d) and w[0]==prod(v))
        for flag in (0,1):
            for t in (F(1,8),F(1,2)):
                lhs = sum(w[2**(3-i)]*(i+1) for i in range(4) if v[i]<=t)
                rhs = sum((1-v[i])*prod(v[:i]+v[i+1:])*(i+1)
                          for i in range(4) if v[i]<=t)
                check(V*flag*lhs==flag*rhs)
print(n)
PY
~~~

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI technical reviewer, 12 December 2026.
