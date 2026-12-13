# Independent technical review of Wilson end intervals

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at the D02 and E07 interfaces. Human operator Li Botao. Submitted proof and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(4). No correction required.** I read the scalar spatial marks as scalar polynomials of unscaled spatial links and their conjugates. The covariant adjoint row in §3 also uses unscaled spatial links with the fixed degree, coefficient and support bounds. Uniformity in placement holds for each fixed number of insertions. I previously reviewed all five direct suppliers and related Wilson results, and authored the separate geometric transport argument. That argument is unused here. This is a review of the new application.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87` | `6fa96a96a8827588f400d205119402d72dc4d7d8` |
| Reviewed parent | `d580c9a1157bee422bc61de6d83a24fb73997bd4` | `1e177f22adf09c7bab996d6a8f187c44d9b2515a` |
| Reviewed commit | `717ed2455e4aefbada65251446f8898108c1d851` | `667085af019c026124386d75c2c9210df6ae9792` |

The first two files are the only additions. The five direct suppliers, five supporting sources and five prior reviews agree with both the parent and input main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_end_intervals_dec13.md` | `57c873074b58303eba2a8de5aa3353da35ee9611` | `0dbc825a0f149efb62418adef4b444414e662450efdc8e7e6329018a4933cf17` |
| `check_wilson_end_intervals_dec13.py` | `1eb61a559ea60eb95edba928ca721acf85cd408e` | `8c846627e36710158e58bc2fb132941b1212694ea2bc4eeaaf9d4ee547d4ddd5` |
| `../joint65_20261211/wilson_patch_limit_dec12.md` | `626607a1cbf3dc60934ca61aba658e8ec6a4ce16` | `62b0084e864caf4f46eccb150b6789a0ec78a939dc9b9f4d2035f6224a9eb810` |
| `../joint65_20261211/wilson_two_interval_limit_dec12.md` | `d50a387d31d5d97ee7acae78a7f1fea702ab5124` | `e7508ef8bdc9002905c38b9a42e8562548d381b24443fd79ffb7633808457a81` |
| `../joint65_20261211/wilson_pointwise_contacts_dec12.md` | `331a0442da9136c7ff1f396ff487ad2bb89d8a99` | `bf50d7aaf1ade53517a70da1ff0c117d5ffcda5ba1e2619c19d23364da5d4042` |
| `../joint65_20261211/wilson_sheet_contacts_dec12.md` | `dd8f6241c361890f95cbfe325402554f88dc5fd8` | `4bd3e508fcf4983ca6ce0001a46ce60eada69ede1177e3be9f4b6d8dce2538c7` |
| `../joint65_20261211/wilson_static_iteration_dec12.md` | `13695565944a7c3bd656ff0c3a56404f2e8fcb4a` | `6be9398192485ea734ebca35b549a7c0b1a59267ad13e676a3dbdc4dd5dd4fa3` |
| `../joint65_20261211/wilson_all_periods_dec12.md` | `8440d56b7047d69a404e39a63de49972ff562650` | `ab3c9ec1eeadc650154401f7f529f0ed514585b810da125c69dfe9946b432348` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `signed_pressure_dec12_inputs/source_transfer_theorem.md` | `75324f1cb1179284b54652d2eb2dc8f16e2087a5` | `2957edc0d24f105e3a76027259bd089a6a7ae08cb2b47fe95d146829b0970de3` |
| `../team_20261124/c14/canonical_source_metric_20261125/proof.md` | `91f50ab3b1ba57f35e02bda2ca5e8f23baaf2db9` | `8d48a3edec183429c497e453ea0265a51586eef38d75eb5a9dcf188a343c2879` |
| `../wilson_physical_flux_current/ward_compression.md` | `ff8145f7bf99f077c344e5e0376721b78376ed99` | `eae263b24678a99cbab5ed6521afd3cfaec3b2e3e62332c0b233d457705cef5d` |
| `../joint65_20261211/reviews/wilson_patch_limit_dec12_review.md` | `fcacf7a7368ef7cdff24efb6e558ce3099268f4a` | `473e423f072cf223ffa46fe83bf70f6914af4f463f9314e949c2b1469d974c96` |
| `../joint65_20261211/reviews/wilson_two_interval_limit_dec12_review.md` | `e6553c42bb026ee2134073cde1e8b55f681f0f8b` | `ca9323bfdee14b9a9bc8e2c99648a5273ec6fce2c515c0db955e5c4c8a964fd5` |
| `../joint65_20261211/reviews/wilson_pointwise_contacts_dec12_review.md` | `86f26973a3192107198efd94ca5ba3cef9ba60b4` | `10f5d166877b7ae805c1e3fee0d87ef0cf0f9bc81198ab8cdc3ba4d85dd936e6` |
| `../joint65_20261211/reviews/wilson_sheet_contacts_dec12_review.md` | `64118e1414460b648b441b0482d8d51ded619171` | `fa1d5ef0b839100ba27ba901f0c5782101b5db2b381d94e084fbcd025af4ddaa` |
| `../joint65_20261211/reviews/wilson_static_iteration_dec12_review.md` | `2ebf175fac3244e75aae795078542450fb9b879b` | `cdb1bd79de93e9697a6dab5908b2c61fb65ed794a3d117fff2b4c31d43ffe80f` |

## Fourth trace and gluing

Keep $a=(36\cdot3^n)^{-1}$, $N=36\cdot3^{2n}$, $\beta=4/g^2=4\log N$ and the full cap $|m|\le 1/2592$. With periodic links and spatial spin and antiperiodic time, the original ordered Wilson–Majorana expectation uses the negative exponent and division by $\operatorname{Pf}(C)$ for charge $C$. In transfer units the kinetic convolution $K$ has positive square root $L$, the spatial weight times full canonical Fock density is $B$, and $T=LBL$ on neutral invariants has $Z_1=\operatorname{Tr}T^N>0$. The seam and holonomy can be placed in unused time. Moving the seam preserves the site Jacobian on twelve rows and carries the continuation sign of each affected row. The resulting thermal trace is ordinary.

By patch (2), an invariant marked interval of $s$ slices has operator $A=LC_1KC_2K\cdots KC_sL$ with all crossing contractions understood. Each $C_j$ is the joint slice insertion. At finite cutoff these are bounded, including each scaled face. The coherent map (8)–(10) places the ordered annihilation list to the left of the density and the creation list to its right, retaining the original sorting signs. Its adjoint reverses both lists and exchanges types. In particular the coincident integral is taken once. For one mode the ordered images of $\psi\bar\psi$ and $\bar\psi\psi$ have opposite signs.

In $A^\dagger$ reverse the order of slices as well, conjugate coefficients and interchange the two arguments of each crossing kernel. A temporal face difference and its conjugate remain allowed after that reflection, and the static contractions are in the dual representations. The adjoint applies also at odd parity by two-interval limit §2. Decomposing the original polynomial by parity handles mixed lists. Concatenation multiplies adjacent $L$ factors to $K$ and preserves two distinct slices. Each complete interval has invariant ends, so the neutral join does not project out open colors inside either interval. The product $AA^\dagger AA^\dagger$ thus has a single admissible window of $4s$ slices.

For $Q=AA^\dagger$ and $D=T^{N/2-2s}$, the Schatten fourth power is the trace of the square of the positive product. Bounded $Q$ and trace-class $D$ for sufficiently large $N$ justify cyclicity. Direct expansion gives

$$
 \begin{aligned}
 \|T^{N/4-s}A\|_4^4
 &=\operatorname{Tr}(A^\dagger D A A^\dagger D A)
   =\operatorname{Tr}(D Q D Q),\\
 \|DQ-QD\|_{\rm HS}^2
 &=2\operatorname{Tr}(D^2 Q^2)-2\operatorname{Tr}(D Q D Q),\\
 \operatorname{Tr}(D^2Q^2)
 &=\operatorname{Tr}(T^{N-4s} A A^\dagger A A^\dagger).
 \end{aligned}
$$

Patch (1) bounds the last trace by $C Z_1$ since the entire glued word has bounded width. Its free face entries are bounded by the curl projection norm one. Free spin entries are uniformly bounded by the thermal grid estimate in patch §5, with the momentum ball of radius $\delta$ costing $C\delta^3$. Only finitely many pairings occur. Taking $A^\dagger$ instead gives the other side of (1). The physical sequence has $N\equiv4\bmod8$. Only $4\mid N$ is needed here. The algebraic placement of pointwise contacts (3) follows from the original transfer, and the patch theorem holds at all these periods.

## Linking powers and the middle

For end widths $s_1,s_2$ and occupied window width $w\le N/2$, the outside gap has $N-w$ blank slices. Take $N/4-s_1$ immediately before the first interval and $N/4-s_2$ immediately after the second. The unused outside count and the internal count satisfy

$$
 \begin{aligned}
 N-w-(N/4-s_1)-(N/4-s_2)&=N/2-w+s_1+s_2\ge0,\\
 (N/2-w+s_1+s_2)+(w-s_1-s_2)&=N/2.
 \end{aligned}
$$

Both end bounds use (1) with their original orientation. Any extra outside power stays in the trace, including when there are no internal blank slices.

In temporal gauge a temporal link or its reversal transmits a representation index or its dual. The Haar projector on each marked gap is the integral of the tensor product of the site action and all these representations. The complete insertion intertwines the invariant spaces at its two ends by the temporal link rule of Ward compression. Hence all components at a crossing are retained together. On each slice use $G=B^{1/2}K^{1/2}$ in the actual sector. Factoring the joint multiplication between the two spatial half densities gives

$$
       G_{\rm left}^\dagger H G_{\rm right} ,
$$

where $H$ is the normalized joint map between the sectors. For canonical gluinos the hopping factor in coherent (8) cancels against the canonical field conversion. By the canonical metric (4)–(8) the squared norm of each normalized annihilation or creation row is bounded by $1/(1+m)$ for unit coefficient rows. A fixed ordered coherent product uses finitely many such rows and their sorting signs, as in sheet contacts (5)–(6). Unscaled link polynomials of fixed support, coefficients and degree have bounded operator norm, as do the finite static tensors. Thus the marked $H$ have uniform bounds. At a blank neutral step $H=1$ exactly.

On a gap with static representation list $R$ and positive transfer $T_R$,

$$
 \|G_R\|_{2N}^2=\|T_R\|_N,\qquad
 \|G\|_{2N}=Z_1^{1/(2N)}\quad\text{on neutral invariants}.
$$

There are precisely $N$ half factors in the $N/2$ remaining slices. Each charged gap contributes both adjacent half factors and hence one ratio $\|T_R\|_N/\|T\|_N$. A bounded count of bounded-width groups with unscaled temporal links has only a bounded number of charged gaps, regardless of their mutual separations. No ratio occurs once per slice of a long neutral separation. For each fixed spatial cluster with even sum of doubled spins apply static iteration (2), dividing the chosen $\epsilon>0$ over the finitely many charged gaps. Hölder gives

$$
 \frac14+\frac14+\frac{N}{2N}=1,\qquad
 |\langle O\rangle_m|
 \le \frac{C_\epsilon\beta^\epsilon}{Z_1}
       Z_1^{1/4}Z_1^{1/4}\big(Z_1^{1/(2N)}\big)^N
 = C_\epsilon\beta^\epsilon .
$$

This is (2). With only spatial middle insertions the ratios are all one and the bound is constant. Scaled temporal faces at the two ends are already included in (1).

## Vanishing at the identity

For §2 let $R$ now denote the scalar local invariant with $R(1)=0$. A bounded lattice box lifts to a contractible box at all large $N$, even across a periodic coordinate cut. Fix a tree to a common base. Its off-tree links become based loops, and residual gauge rotations conjugate them simultaneously. Averaging the polynomial over these rotations preserves its values and keeps all coefficient sums bounded. In the expansion in loop differences and conjugates, each linear functional is invariant separately. The matrix representation under conjugation splits into scalars and the traceless adjoint, so each linear term is a multiple of a trace or its conjugate. For a fundamental $SU(2)$ loop $U$,

$$
 \operatorname{tr}[(U-1)^\dagger(U-1)]
 =4-\operatorname{tr}U-\overline{\operatorname{tr}U}
 =-2\operatorname{tr}(U-1).
$$

This is an exact replacement of every linear term by a quadratic one. Products already of degree at least two keep that degree in loop differences. Commuting unlike steps by elementary squares and removing backtracks expresses each bounded loop as a bounded product of transported oriented faces. Telescope that product and use

$$
 U_f^{-1}-1=(U_f-1)^\dagger,\qquad
 U_f-1=\frac{g}{2}\sqrt\beta(U_f-1).
$$

Every selected difference supplies $g/2$ with bounded path factors. Selecting two yields $R/g^2$ in the allowed patch class, retaining the invariant contractions after undoing the tree. The same holds for $(M_i-M_i(1))/g^2$ for every spatial scalar mark $M_i$. In particular $|\langle R\rangle_m|\le Cg^2$.

## Arbitrary placements of a fixed list

Expand each $M_i=M_i(1)+(M_i-M_i(1))$ in the signed expectation. The all-constant term is precisely the subtracted product in (3) or (4). In any other term discard the constant positions and combine every mark within the local interval of $R$ with that interval. Collect remaining coincident times into single spatial groups.

* In (3), if one interval remains, extract $g^2$ from $R$ and $g^2$ from one remainder, then use patch (1). Otherwise the two outermost groups each contain $R$ or a remainder. Extract $g^2$ at each end, keeping all other factors unscaled. Formula (2) gives $C_\epsilon g^4\beta^\epsilon$.
* Whenever the local word is strictly internal, its temporal legs across any gap have even sum of doubled spins within its bounded spatial support. Apply the central gauge transformation $-1$ on one time side within the word, choosing the other cut outside the box. Spatial links there have both endpoints transformed, adjoint gluinos are unchanged, and each crossing leg of spin $j$ receives $(-1)^{2j}$. Gauge averaging eliminates odd total parity. This checks the static hypothesis for the original contracted word, including shared crossing bonds.
* In §3 a covariant adjoint row at identity is fixed by every constant gauge rotation and hence zero. Root the tree at its base. A single loop difference supplies $g/2$, so the invariant two-gluino word divided by $g$ consists of terms with one scaled face and unscaled factors. In patch (1) its free reading vanishes because the face is centered and independent of the ordered Wick contraction, also at coincidence. Therefore $\langle R\rangle_m=o(g)$ uniformly in the stated positions and masses.
* In (4) a single interval with a remainder costs $Cg^3$ by extraction. If $R$ is an outer end, the second end supplies $g^2$ and all middle marks are spatial, again giving $Cg^3$. For internal $R$ the outer remainders give $C_\epsilon g^4\beta^\epsilon$. Since $g\beta^\epsilon=2\beta^{\epsilon-1/2}$, choosing $0<\epsilon<1/2$ yields the required bound.

A compact physical support plus fixed lattice collars occupies at most $O(1/a)+O(1)$ slices, with $Na=3^n\to\infty$. This fits the window eventually. The constants allow a fixed number of marks with arbitrary coincidences and separations in the window. They do not control a growing number of insertions, an absolute sum over all placements, or scaled factors throughout a growing list of intervals. Tuning the mass and controlling the physically normalized defects remain open.

## Reproduction

Run in Bash from the repository root, Python 3.13.2 and SymPy 1.14.0.

```sh
set -eo pipefail
rev=717ed2455e4aefbada65251446f8898108c1d851
base=c040d31fd42843efd3d67bb01fd0ac1a5bdc8e87
sub=n1/research/november_majorana_transfer_20261201
git merge-base --is-ancestor "$base" "$rev"
git show -s --format='%H %T %P' "$rev"
git diff --name-status "$rev^" "$rev"
for f in wilson_end_intervals_dec13.md check_wilson_end_intervals_dec13.py
do
  git rev-parse "$rev:$sub/$f"
  git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_end_intervals_dec13.py" | python3 -I -B -
```

```text
717ed2455e4aefbada65251446f8898108c1d851 667085af019c026124386d75c2c9210df6ae9792 d580c9a1157bee422bc61de6d83a24fb73997bd4
A	n1/research/november_majorana_transfer_20261201/check_wilson_end_intervals_dec13.py
A	n1/research/november_majorana_transfer_20261201/wilson_end_intervals_dec13.md
57c873074b58303eba2a8de5aa3353da35ee9611
0dbc825a0f149efb62418adef4b444414e662450efdc8e7e6329018a4933cf17  -
1eb61a559ea60eb95edba928ca721acf85cd408e
8c846627e36710158e58bc2fb132941b1212694ea2bc4eeaaf9d4ee547d4ddd5  -
Wilson thermal end intervals: 14143 exact checks passed
```

The first independent check uses one canonical mode at each of two gauge values, a complex oriented crossing multiplier, the two opposite joint orders and noncommuting kinetic and spatial factors. It checks reversal and four adjacent copies at $N=36$, $s=2$.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import I,Matrix,diag,eye,kronecker_product as kp,Rational as Q
t=Counter()
def ck(key,ok):
    assert ok,key
    t[key]+=1
def clean(A):
    return A.expand()
def hs(A):
    return (A*A.H).trace().expand()
c=kp(eye(2),Matrix([[0,1],[0,0]]))
L=kp(Matrix([[3,1],[1,2]])/5,eye(2))
K=L*L
B=diag(2,1,3,2)
T=L*B*L
a=T**7
D=T**14
C=[B,c*B,B*c.H,c*B*c.H,-c*B*c.H]
dual=[0,2,1,3,4]
for i,X in enumerate(C):
    ck('joint adjoint',X.H==C[dual[i]])
ck('contact',C[4]!=C[2]*B.inv()*C[1])
for seed in range(3):
    op=Matrix([[0,1+I*(seed+1)],[-1+I*seed,0]])
    gap=kp((Matrix([[3,1],[1,2]])/5)**2,eye(2)).multiply_elementwise(kp(op,Matrix.ones(2)))
    rev=K.multiply_elementwise(kp(op.H,Matrix.ones(2)))
    ck('crossing',gap.H==rev and gap!=rev)
    for j,k in ((1,0),(2,3),(3,4),(0,0),(1,2)):
        U=clean(C[j]*gap*C[k])
        V=clean(C[dual[k]]*rev*C[dual[j]])
        A=L*U*L
        ck('reversal',clean(A.H-L*V*L).is_zero_matrix)
        q=clean(A*A.H)
        glued=clean(L*U*K*V*K*U*K*V*L)
        ck('glue',clean(glued-q*q).is_zero_matrix)
        for M in (A,A.H):
            Qm=clean(M*M.H)
            X=clean(a*M)
            val=hs(clean(X*X.H))
            ck('fourth',val==(D*Qm*D*Qm).trace().expand())
            err=(T**28*Qm*Qm).trace().expand()-val
            ck('commutator',err>=0 and 2*err==hs(clean(D*Qm-Qm*D)))
            ck('strict',err>0)
print(dict(t),sum(t.values()))
PY
```

```text
{'joint adjoint': 5, 'contact': 1, 'crossing': 3, 'reversal': 15, 'glue': 15, 'fourth': 30, 'commutator': 30, 'strict': 30} 129
```

The second check uses rectangular coisometries between two- and three-dimensional spaces to test the placement of the charged factors. Raising Hölder to power $2N$ gives a rational comparison. This tests the algebra after imposing the sector restrictions, independently of the analytic static comparison.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from sympy import Matrix,diag,eye,I
from fractions import Fraction as Q
t=Counter()
def ck(key,ok):
    assert ok,key
    t[key]+=1
def fourth(X):
    return ((X*X.H)**2).trace().expand()
N=36
G=diag(2,1)
H=diag(1,2,3)
T=G.H*G
S=H.H*H
U=Matrix([[1,2,2],[2,1,-2]])/3
V=Matrix([[2,-2,1],[1,2,2]])/3
ck('coisometries',U*U.H==V*V.H==eye(2))
Z=(T**N).trace()
Zc=(S**N).trace()
A=Matrix([[1,2*I],[3,1]])
B=Matrix([[2,3],[I,1]])
for h in range(2,6):
    group=G.H*U*H*S**(h-2)*H.H*V.H*G
    ck('charged gaps',group==G.H*U*(H*H.H)**(h-1)*V.H*G)
    for i,j in ((1,1),(1,2),(3,2)):
        l=N//4-i
        r=N//4-j
        X=T**l*A
        Y=B*T**r
        for x in range(N//2-i-j-h+1):
            y=(N//2-i-j-h-x)//2
            w=i+x+h+y+j
            e=N-w-l-r
            R=T**x*group*T**y
            val=(A*R*B*T**(N-w)).trace().expand()
            ck('linking',val==(X*R*Y*T**e).trace().expand())
            a=2*(x+y+e)+2
            b=2*(h-1)
            ck('half factors',a+b==N and 2*Q(1,4)+Q(a+b,2*N)==1)
            ck('Holder',(val*val.conjugate()).expand()**N<=
               (fourth(X)*fourth(Y))**(N//2)*Z**a*Zc**b)
for n in range(12):
    N=36*3**(2*n)
    for i in range(1,6):
        for j in range(1,6):
            for w in (i+j,i+j+1,N//2-1,N//2):
                e=N-w-(N//4-i)-(N//4-j)
                ck('physical',N%8==4 and e>=0 and e+w-i-j==N//2)
print(dict(t),sum(t.values()))
PY
```

```text
{'coisometries': 1, 'charged gaps': 4, 'linking': 146, 'half factors': 146, 'Holder': 146, 'physical': 1200} 1643
```

The third check uses noncommuting unit quaternions on a two-square rectangle. The boundary is the product of the transported right face with the left face. The exact telescoping, trace cancellation and adjoint transformation are checked for four choices of scale.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from fractions import Fraction as Q
from functools import reduce
t=Counter()
def ck(name,ok):
    assert ok,name
    t[name]+=1
e=(1,0,0,0)
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def scale(z,a):
    return tuple(z*x for x in a)
def delta(a):
    return add(a,scale(-1,e))
def adj(a):
    x,y,z,w=a
    return (x,-y,-z,-w)
def mul(a,b):
    x,y,z,w=a
    u,v,s,h=b
    return (x*u-y*v-z*s-w*h,x*v+y*u+z*h-w*s,
            x*s+z*u+w*v-y*h,x*h+w*u+y*s-z*v)
def word(*args):
    return reduce(mul,args,e)
def link(i):
    v=[(i*j*j+2*j-i*i)%17-8 for j in (1,2,3)]
    r=sum(x*x for x in v)
    return (Q(1-r,1+r),*(Q(2*x,1+r) for x in v))
def tr(a):
    return 2*a[0]
def sq(a):
    return tr(mul(adj(a),a))
for i in range(40):
    A,B,C,D,E,F,G=[link(i+3*j) for j in range(7)]
    P=word(A,G,adj(D),adj(F))
    S=word(B,C,adj(E),adj(G))
    R=word(A,B,C,adj(E),adj(D),adj(F))
    W=word(A,S,adj(A))
    ck('two faces',R==mul(W,P))
    ck('mixed',2*tr(delta(R))==2*tr(mul(delta(W),delta(P)))-sq(delta(W))-sq(delta(P)))
    for z in (link(i+1),link(i+2)):
        U=word(z,R,adj(z))
        ck('invariant',tr(delta(U))==tr(delta(R)))
        ck('covariant',delta(U)==word(z,delta(R),adj(z)))
    for b in (2,5,16,33):
        L=add(word(A,scale(b,delta(S)),adj(A),P),scale(b,delta(P)))
        ck('telescoping',L==scale(b,delta(R)))
        ck('second power',sq(L)==-2*b*b*tr(delta(R)))
        ck('first power',add(L,scale(-1,adj(L)))==scale(b,add(R,scale(-1,adj(R)))))
print(dict(t),sum(t.values()))
PY
```

```text
{'two faces': 40, 'mixed': 40, 'invariant': 80, 'covariant': 80, 'telescoping': 160, 'second power': 160, 'first power': 160} 720
```

The last check enumerates all choices of nonconstant marks in three temporal placements with repetitions. The distinguished local interval is $[0,2]$. The final scalar test uses $\epsilon=1/4$.

```sh
python3 -I -B - <<'PY'
from collections import Counter
from itertools import combinations_with_replacement
from math import prod
from fractions import Fraction as Q
t=Counter()
def ck(key,test):
    assert test,key
    t[key]+=1
for times in combinations_with_replacement(range(-5,10),3):
    a=[Q(i-1,4) for i in times]
    b=[Q(i+3,7) for i in times]
    total=0
    for mask in range(1,8):
        marks=[i for j,i in enumerate(times) if mask>>j&1]
        total+=prod(x if mask>>j&1 else y for j,(x,y) in enumerate(zip(b,a)))
        intervals={0}|{i for i in marks if i<0 or i>2}
        if len(intervals)==1:
            ck('coincident',all(0<=i<=2 for i in marks))
            continue
        left,right=min(intervals),max(intervals)
        ck('scalar ends',left<right and all(i==0 or i in marks for i in (left,right)))
        if left*right==0:
            ck('one row',all(i==0 or i<0 or i>2 for i in intervals))
        else:
            ck('internal',left<0<2<right and min(marks)==left and max(marks)==right)
    ck('expansion',total==prod(x+y for x,y in zip(a,b))-prod(a))
for i in range(2,50):
    beta=i**4
    g=Q(2,i*i)
    ck('absorption',g**4*i<=2*g**3 and g*g*beta==4)
print(dict(t),sum(t.values()))
PY
```

```text
{'scalar ends': 4240, 'one row': 3295, 'expansion': 680, 'coincident': 520, 'internal': 945, 'absorption': 48} 9728
```

The 14,143 submitted checks and 12,220 independent checks total 26,363. These finite diagnostics supplement the analytic estimates. No external human refereeing, formal verification, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
