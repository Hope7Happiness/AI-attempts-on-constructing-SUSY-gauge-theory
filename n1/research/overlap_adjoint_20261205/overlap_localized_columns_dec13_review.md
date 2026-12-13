# Independent review of localized overlap columns

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, C14 and C18 at D01. Operator Li Botao. Submission and checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accept all four bounds in (1) on the cited geometric event.** For fixed $B\ge1$ the pure failure probability is at most $e^{-BVq^2}$, with $q$ as in §1 of the submission. No defect found. I checked the live issue and its 127 comments through [7677614472](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7677614472). The issue remained open. The comparison preserves the full thermal operator and source space. The geometric transport supplier credits this reviewer path. This review tests its use in the new theorem.

## Pins

| Revision | Commit | Tree |
|---|---|---|
| Input main | `999fd6460215c329e1c815440620d8f3c0f4580d` | `081a95c008e91bef78e393adfa634b9c8b1ffb77` |
| Sole parent | `c30d35999db78839d1b34c5895180a59843394be` | `db7ac03fb22330b394f1fe759d1ca29408c56c24` |
| Localized columns | `b0e7037ce33382f77c916ca1c7d56a4654107ccb` | `870ce9b967b2e84f7b0ae9b402cef0aa497ddf45` |

Paths relative to `n1/research/overlap_adjoint_20261205`. Only the first two files were added. All other files agree with the sole parent. Rows three through six match the direct citations.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_localized_columns_dec13.md` | `5a98241b16507c1db99ee7a0ab65eb970a013eee` | `4d8f360f83a9f5b0d5d9b34d431dcd477f866cf661c2fb43df327c7d3dcb68ba` |
| `check_overlap_localized_columns_dec13.py` | `3a15ca0e692dbe84dfb6af8e404be38a6caa81a2` | `9400c0e86b8670bdd7552aa19a32938f2e73c2ca113d117ae1a2b04bbd8ecf0b` |
| `overlap_ordered_inverse_dec13.md` | `c13de080bd9a1a0f36ef8389fa83779c8ed72e21` | `47557d9fdfc4b93380bd58e88567f3f30043add5913e1334550c5071ec1ad2e2` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `../joint65_20261211/transported_resolvent_dec12.md` | `29b4b06c515540e9473371e487e814a2859debd6` | `98b1b4d7ff0f70eacd31490202f9e0aba71692952ec5f848b9b6d9b97a44d7bf` |
| `overlap_variational_counts_dec13.md` | `1af1e364563d6ac58782112b98aec6d471d609f7` | `c55ef9b36fedfce4a600f8236663cee996a47472bd2effa838013110e8a701d2` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `plaquette_low_mode_count.md` | `eabdc56e95619b72c8ac73711bea90fe9a2a365f` | `8c6087ecd04158d1fdf65b820ccca94055ed7bdfa1a3fcc6fab3c8ac8f30e219` |
| `../november_majorana_transfer_20261201/wilson_smoothed_transport_dec13.md` | `56b8bcd110ac5a454d97577885003321cd1de5c7` | `a530b16688c4888d7f30e03d2bc1ee16480defb3a36015d674f03eb26fa419dd` |
| `../november_majorana_transfer_20261201/check_wilson_geometric_transport_dec13.py` | `4608921ab24220745e109042aeb70b206f4283d5` | `3bb65d2cbd27bb54b9b4d5092e31013205cb8c747b4a5beed13a9d5af5119104` |

[November donor, Overlap.lean](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63), commit `986dd35e0c0c930b90b0cd5886fb066ff7126be0`, blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`, SHA-256 `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2`. Lines 14–20 and 52–63 checked at source. No Lean build.

## Dimensions, seam and loss

Take $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in the stated compact positive interval, $T=\sqrt\beta$, $q=\log\beta/T$, $q\le u\le t\le t_0$ and $0<\delta\le1/2$. For small fixed $t_0$ and large $N$, $1\le\ell=1/(8u)$ and $1+4\ell\le1/u\le1/q<T$ with $T/N\to0$. The normalized cutoff $f_y$ is periodic. Its denominator is translation independent, with square between $c\ell^4$ and $C\ell^4$ by the inner and outer balls. Its neighbor increments are at most $Cu^3$, including across the coordinate seam.

The map $F$ has $12V$ rows and $12V^2$ columns. Its blocks $F_y(x)=f_y(x)Q_y(x)$ use the color transport average $Q_y$ and spin identity. Thus $FF^\dagger$ is site diagonal with blocks $\sum_{y\ {\rm copies}}f_y(x)^2Q_y(x)Q_y(x)^\dagger\le1$, and $0\le E=1-FF^\dagger\le1$. For the half overlap $A=\mathrm{chir}\,D$, let $\Pi_t$ project onto $|A|\le t$ and $\Pi_{t,\rm f}$ denote its free counterpart. The latter has scalar site diagonal since $A_{\rm f}^2$ is scalar at each momentum. In particular the resolution is exactly

$$
 \operatorname{Tr}(F\Pi_{t,\rm f}F^\dagger)
 =\frac{\operatorname{rank}(\Pi_{t,\rm f}\ {\rm on\ one\ copy})}{12V}
   (12V-\operatorname{Tr}E).
$$

At fixed displacement $r=1+d(x,y)$, with $d$ the periodic graph distance, geometric transport §2 compares each sampled path to the ordered path. The independent offsets translate with the base. Removing active vertices in decreasing order costs rectangle side bounds $Cw_i,Cr$ in the supplier's widths. The sums of $\sqrt{w_i}$ and $w_i$ are bounded by $C\sqrt W,CW$ for $W=\min(r,1/q)$ after coincident initial vertices collapse. The squared mean error from geometric (3) therefore bounds the translation average of the color variance $3-\operatorname{tr}Q_y(x)Q_y(x)^\dagger$. On support,

$$
 C\left(Wr/\beta+W^2r^2q^2/\beta\right)
 \le \frac{C'}{\beta u^2}(1+q^2/u^2)
 \le C''(q/u)^2.
$$

Summing with $f_y^2$ and four spins proves line one. In fact this also gives $\operatorname{Tr}E\le CV/(\beta u^2)$.

For $K$ the massless parametrix and $L=AK-1$, geometric (1),(8) imply (2) at list parameter $\min(4,C't)$. The cap four supports all $12V$ rows. Use $\Pi_t=K^\dagger A\Pi_t-L^\dagger\Pi_t$. Below radius $R$ both block sums for $K$ cost $CR$ by $r^{-3}$ decay. Above it the column square sum costs $C/R^2$, so the long part times $E^{1/2}$ on the right costs at most $C\sqrt{\operatorname{Tr}E}/R$ in Hilbert–Schmidt norm by site diagonality. For $R<1$ the short part is empty. Hence

$$
 \sqrt{\operatorname{Tr}\Pi_t E}
 \le C\left(R\sqrt V\,t^3+t\sqrt{\operatorname{Tr}E}/R+\sqrt V\,qt\right).
$$

The choice $tR=\sqrt{q/u}$ is valid since $q/t\le q/u\le\sqrt{q/u}$. Squaring proves line two. Retaining the stronger first bound and choosing $tR=(u\sqrt\beta)^{-1/2}$ also gives $\operatorname{Tr}\Pi_t E\le CVt^4[(u\sqrt\beta)^{-1}+(q/t)^2]$.

## Both projection errors

For neighboring sites the adjoint hop $O$ carries color only. The common spin seam sign factors out of $OF_y(x')-F_y(x)$. In geometric (5) take threshold one. On supported displacements the squared hop error for $Q_y$ costs $Cq^2$ in translation mean. There are at most $Cu^{-4}$ displacements for either endpoint per direction. Thus (3) costs $CVu^{-4}(u^4q^2+u^6)\le CVu^2$.

The smooth collar gives $H^2\ge1/2$ for the Hermitian Wilson kernel $H$. The donor normalization gives $A=(\mathrm{chir}+\operatorname{sgn}H)/2$. On the fixed positive contour of transported resolvent §3 the resolvents $R,R_{\rm f}$ obey $RF_y-F_yR_{\rm f}=R(HF_y-F_yH_{\rm f})R_{\rm f}$. For a normalized free momentum vector $v$ of eigenvalue $\lambda$, $R_{\rm f}v$ remains at that momentum with pointwise norm at most $C/\sqrt V$. Spin time is antiperiodic on each copy and the output. The local term cancels. Bounded contour length, eight hops and (3) give $\sum_{y\ {\rm copies}}\|(A-\lambda)F_y v\|^2\le Cu^2$. For $|\lambda|\le(1-\delta)t$ the gap to the complementary interacting projection is at least $\delta t$. The shifted grid misses zero and the free symbol in variational counts §4 bounds the one-copy multiplicity by $CVt^4$. The sum over copies has already been taken, giving line three.

In the reverse direction $G_{\rm f}=A_{\rm f}^{-1}$ acts on every copy. The spin kernel in $KF-FG_{\rm f}$ is common to both terms, including wraps. At fixed $r=1+d(x,z)$ the color difference in (5) has pointwise squared sum over $y$ bounded by a constant from $\sum_{y\ {\rm copies}} f_y^2=1$ at both ends. For $r\le1/u$ the long cutoff is one. Translate a shortest path with $z$. Cauchy–Schwarz over at most $r$ steps and (3) give mean squared cost $Cu^2r^2$ for transporting all $F_y$. Telescoping $Q_z$ from $Q_z(z)=1$ costs $Cq^2r^2$ by geometric (5) at each intervening fixed displacement. Summing the right multipliers uses $\sum_{y\ {\rm copies}}\|F_y(z)\|^2\le1$ in operator norm.

Each block from all copies at $z$ to one site $x$ is $12$ by $12V$. The squared block norm is at most the sum of the squared component norms. The short operator bound $CR$ follows by both scalar block sums. For $R=u/t^2\le1/u$, a dyadic shell of radius $h\ge\max(1,R/2)$ contributes at most $CV\min(h^{-2},u^2)$ to the long Hilbert–Schmidt square. The shell count through $1/u$ is at most $C+2\log_2(t/u)$ since $1/(Ru)=(t/u)^2$. This includes $R<1$ and $t=u$. The remaining geometric tail costs $CVu^2$.

The short term multiplies $\|A\Pi_t\|_{\rm HS}\le C\sqrt V t^3$, the long one multiplies $\|A\Pi_t\|\le t$. With $Rt^3=ut$ and the residual in (2), for $Av=\lambda v$ in $\Pi_t$ use

$$
 (KF-FG_{\rm f})^\dagger Av-F^\dagger L^\dagger v
 =F^\dagger(K^\dagger A-L^\dagger)v-G_{\rm f}F^\dagger Av
 =(1-\lambda G_{\rm f})F^\dagger v .
$$

At a free eigenvalue $\mu$ with $|\mu|>(1+\delta)t$, $|1-\lambda/\mu|\ge\delta/(1+\delta)$. At $\lambda=0$ the multiplier is one. Summing the squared estimate gives $CVt^2u^2[1+\log(t/u)]/\delta^2$, line four. No interacting inverse occurs.

## Exact replay

In Bash from the repository root. The second output uses only the shared geometric path and width functions.

```sh
rev=b0e7037ce33382f77c916ca1c7d56a4654107ccb
base=999fd6460215c329e1c815440620d8f3c0f4580d
sub=n1/research/overlap_adjoint_20261205
set -eo pipefail
git merge-base --is-ancestor "$base" "$rev"
test "$(git show -s --format=%P "$rev")" = c30d35999db78839d1b34c5895180a59843394be
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
git show "$rev:$sub/check_overlap_localized_columns_dec13.py" | python3 -I -B -
python3 -I -B - "$rev" <<'PY'
import subprocess,sys
name = 'n1/research/november_majorana_transfer_20261201/check_wilson_geometric_transport_dec13.py'
ns = {'__name__':'geometry'}
exec(compile(subprocess.check_output(['git','show',sys.argv[1]+':'+name]),name,'exec'),ns)
ns['check_paths']()
ns['check_widths']()
print('Shared geometry',dict(ns['checks']),'total',sum(ns['checks'].values()))
PY
```

```text
A	n1/research/overlap_adjoint_20261205/check_overlap_localized_columns_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_localized_columns_dec13.md
Overlap localized columns: 23258 exact checks
Shared geometry {'paths': 218, 'tent': 180, 'inactive': 36, 'widths': 19338} total 19772
```

Independent rational checks of both radii include non-dyadic choices, values below and above one lattice spacing and the exact infinite tail.

```sh
python3 -I -B - <<'PY'
from fractions import Fraction as F
n=0
def ck(b):
    global n
    assert b,n
    n+=1
for i in range(3,42):
    t=F(1,i*i)
    for j in (i,i+1,2*i,i*i-1,i*i,i*i+1,3*i*i):
        u=F(1,j*j)
        for k in (j,j+1,j*i,j*i*i,j*i*i+1):
            q=F(1,k*k)
            R=F(j,k)/t
            ck((R*t)**2==q/u and q/t<=R*t and R<=1/q)
        R=u/t**2
        ck(R*t**3==u*t and R<=1/u)
        h=1
        while h<max(1,R/2):h*=2
        slots=0
        while h<=1/u:
            slots+=1
            h*=2
        order=0
        while 2**order<t/u:order+=1
        ck(slots<=2+2*order)
        ck(slots*u*u+F(4,3*h*h)<=(4+2*order)*u*u)
print(n,'rational radius and infinite tail checks')
PY
```

```text
2184 rational radius and infinite tail checks
```

Independent complete matrix test with Python and NumPy. This $2^4$ thermal fixture checks the algebra outside the large-volume sequence. It has 192 outputs and 3,072 stacked inputs. A flat adjoint holonomy $\operatorname{diag}(1,-1,-1)$ on the last temporal links cancels the spin seam on two colors, giving eight exact interacting zeros. Use scalar weights $7/8$ at the center and $1/8$ elsewhere. At opposite times average the two transports with weights $3/4,1/4$ to give $\operatorname{diag}(1,1/2,1/2)$. Use long cutoff one.

At spatial corner with $j$ components equal to $\pi$, the free squared value is $(1+2j/\sqrt{1+4j^2})/2$. At $t=5/6$ and $\delta=1/10$ both free thresholds select just $j=0$. The rational projector tests retain all rows. The kernel identities are tested modulo 101 and 149 using square roots of $1,5,17,37$ in each field. Only algebraic identities are tested modulo primes. The projection traces and squared errors use rational arithmetic.

```sh
python3 -I -B - <<'PY'
import numpy as np
from fractions import Fraction as Fr
n=0
def ck(b):
    global n
    assert b,n
    n+=1
I=lambda d:np.eye(d,dtype=np.int64)
J=lambda d:np.ones((d,d),dtype=np.int64)
k=np.kron
d=192
Id=I(d)
site=np.arange(d)//12
color=np.arange(d)%3
C=np.diag((color==0).astype(np.int64))
Z=k(J(16),k(I(4),np.diag([0,1,1])))
Pf=k(J(8),I(24))
P=2*Pf*C.diagonal()+Z
ck(np.array_equal(P@P,16*P) and np.trace(P)==16*16)
ck(np.array_equal(Z@Z,16*Z) and np.trace(Z)==8*16)
ck(np.array_equal(Pf@Pf,8*Pf) and np.trace(Pf)==24*8)
Q=2-(((site[:,None]^np.arange(16))&1)*(color!=0)[:,None])
F=Q*(1+6*(site[:,None]==np.arange(16)))
E=256-(F*F).sum(axis=1)
ck(E.min()>=0 and E.max()<=256)
low=high=0
for f in F.T:
    low+=int(((((16*Id-P)*f)@Pf)**2).sum())
    high+=int((((P*f)@(8*Id-Pf))**2).sum())
den=(16*16*8)**2
lost=Fr(int(E.sum()),256)
projected=Fr(int(P.diagonal()@E),4096)
ck(16==projected+(192-lost)/8+Fr(high-low,den))
print('Tr E, Tr PE, forward, reverse:',*(str(x) for x in
      (lost,projected,Fr(low,den),Fr(high,den))))
S=np.array([[0,1],[-1,0]])
g=np.diag([1,1,-1,-1])
gamma=k(np.array([[0,1],[1,0]]),I(2))
B=k(I(2),g)
W=k(S,g@gamma)
ck(np.array_equal(S@S,-I(2)) and np.array_equal(W@W,I(8)))
for p,roots in ((101,[1,45,44,21]),(149,[1,68,49,22])):
    inv=lambda a:pow(a,-1,p)
    eq=lambda a,b:ck(not np.any((a-b)%p))
    Af,G=np.zeros_like(Id),np.zeros_like(Id)
    for h in range(8):
        b=2*h.bit_count()
        r=roots[b//2]
        ck((r*r-1-b*b)%p==0)
        a=((B+(b*B+W)*inv(r))*inv(2))%p
        v=(1+b*inv(r))*inv(2)%p
        eq(a@a,v*I(8))
        w=np.array([(-1)**((h&x).bit_count()) for x in range(8)])
        H=k(np.outer(w,w),k(a,I(3)))*inv(8)%p
        Af=(Af+H)%p
        G=(G+H*inv(v))%p
    A=(Af*C.diagonal()+k(I(16),k(g,I(3)))@(Id-C-Z*inv(16)))%p
    eq(Af@G,Id)
    eq(A.T,A)
    eq(A@Z,0)
    eq(A@A,Af@Af@C+Id-C-Z*inv(16))
    K=(G*Q[:,site]*inv(2))%p
    L=(A@K-Id)%p
    eq(K.T@A-L.T,Id)
    for f in F.T:
        D=(K*f-f[:,None]*G)%p
        eq(D.T@A-f[:,None]*L.T,np.diag(f)-G@(f[:,None]*A))
        eq(-f[:,None]*(L.T@Z),f[:,None]*Z)
        eq(D,G*(Q[:,site]*inv(2)*f-f[:,None]))
print(n,'full-space rational and modular checks')
PY
```

```text
Tr E, Tr PE, forward, reverse: 12 3/4 121/8 63/8
144 full-space rational and modular checks
```

The rank check gives $16=3/4+(192-12)/8-121/8+63/8$. The submitted checker ran 23,258 assertions, shared helpers 19,772, and independent tests 2,328. No gauge integration, physical spectral limit or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026, Los Angeles.
