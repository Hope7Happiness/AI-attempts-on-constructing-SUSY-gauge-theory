# Independent technical review of the joint overlap exterior with a complex mass

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(5), including the singular limit, both changes of copies, the positive lower bound and the stated width dependence.** Charge invariance in the high deletion is the antiunitary invariance made explicit below. The bounds allow distinct weights on opposite chiral pairs. They leave two different complementary masses in the lower and upper bounds.

The [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7688415201) introduced the comparator with the entire contact Gaussian. I read `work/github_7688415201.txt`, Git blob hash `6870e3e8d3b5c903de93f91ebe7f2b8bb5104492`, SHA-256 `23632876850facbae4523c5934589d32f13b7fdd70ac0c67db3dbf0ee4f41c4a`. The equality, pairwise complex arguments and lower bound go beyond that proposal.

I wrote neither reviewed file. I previously reviewed saturated rows, complex high modes, weighted and degree phases, scalar difference, relative high restoration, ordered pressure, joint high restoration, inclusive marks, the short product, fine increment and contact by degree. I contributed geometric transport in separate spectral count work. This review independently tests the complex matrix exchanges and the limiting positive comparison.

## Immutable inputs

The second parent of the sole parent is input main. The first two files are the only changes. All other project files below agree with both the sole parent and input main. Project paths are relative to `n1/research/overlap_adjoint_20261205`. I checked the donor source bytes against the project manifest for [the November commit](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0). No Lean build was run.

| Revision | Commit | Tree |
|---|---|---|
| Proposal input main | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Input main | `9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4` | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` |
| Sole parent | `ebabeb0d26f98fb00ba5fa1c2f5b1176ca93e32d` | `d775df1f84969f4f936f13bec601acea1873fc6c` |
| Reviewed commit | `128ecc580e88922087ada48908bda3bcd23b68c1` | `ab604f22df12c5a83602454edb7dbd5cf70497f4` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_joint_complex_contact_dec14.md` | `3747304b6640e4e8f13cf361193d6b7e5b6367ec` | `47a29cf0e33a22f5c04ff13cfdc6ea6b71b0eba78d7f9dd01e85295e9fe77e9d` |
| `check_overlap_joint_complex_contact_dec14.py` | `edcbc17a95326cd2c391e0807c1f73a472065ef0` | `54bff8102c72ce35fc753f2e3f4b676b4c07182a2810f4ba1fff2114456d98b4` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `chiral_occupation_source_integral.md` | `dee919763e5ed617ab148b797c2ae71b0ec7711c` | `325488ab1dd0d24a08da6d3f9e08f562961e9773138f9fc70de848f292681c6c` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `overlap_saturated_rows_dec13.md` | `f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1` | `47ab87e25fd7575d4f94d284ae2b358f1684fe6999b81c78bd138d8152d4dc77` |
| `overlap_weighted_phase_dec13.md` | `ffd95467b92ed25d5cc8d2b91951e63679ef0f14` | `23bc576fa68d26fda611a4cf3daeab89c1b61306dab2ca52423d89fdd3494879` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_independent_fine_tags_dec13.md` | `bd52858354b8feea035e0cf37c3842c9bbb785a3` | `3e0d2eb67d06f904b2a84be776f3085280d9611e8a651f65b4f8b27ec4ed0011` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `overlap_joint_high_dec13.md` | `742808ca060c27177223fd7ffa3184691f66f911` | `c214393ee5fcd50f58eb7e957680e8f51550f6cf09ce63381f3ec8f0de425a24` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |

| Donor file | Git blob | SHA-256 |
|---|---|---|
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |
| `YM/CF/Operator/Gap.lean` | `db71bd3e8cf38dc64154e75552717e434acbc64d` | `397fe604231ed98f14f6488d466c8da8873d7b785066deab1ac07119af6d48e2` |
| `YM/CF/Operator/Series.lean` | `1b15fc0b5224a50fdef22230ab250d9506651ff4` | `06f25891747d0a9b30de8b0bb73bb784c199347e32d870ec3ba0e4ba626f2703` |

All manuscript identifiers agree. Strict KaTeX 0.16.21 parsed 15 displayed and 108 inline formulas.

## November input and contact

The closed fundamental plaquette cap $1/120$ gives the adjoint cap $1/60$ by expanding $UXU^\dagger-X$ in the two differences. The temporal antiperiodic signs have unit plaquette product and all spatial hops are periodic. Hence the generic Wilson frame of Gap lines 21–48 has the same commutator cap. Lines 198–236 give the squared kernel bound $1-30/60=1/2$ and norm at most $13$. These satisfy Series lines 71–75, with the Hermitian kernel. Series lines 128–155 give the spectral sign and positive projection. I checked the grading and spin intertwiner in Cliff lines 32–74 and the polarity square, adjoint, grading projection and full half overlap in Overlap lines 14–20 and 43–63.

Write $\Gamma$ for chirality, $P_+=(1+\Gamma)/2$ and $\Pi$ for the positive Wilson projection. The source operator is

$$
 2D-1=\Gamma(2\Pi-1),\qquad
 D=P_+\Pi+(1-P_+)(1-\Pi).
$$

This product of two self-adjoint involutions in the first identity is unitary. Hence $D+D^\dagger=2D^\dagger D$ and $D^\dagger=\Gamma D\Gamma$. The adjoint real structure gives $D^T C=CD$, with $C=-\mathrm{spinJ}\,\Gamma$. These identities apply to the complete operator.

For the real terminal coisometry $Q$, let $P=Q^T Q$. At the actual width $b$, $s_b W_t^2=H$ and $x=2/(b+1)$ give $b^{-1/2}W_t=\sqrt{x}\,H^{1/2}$ and $(1-b^{-1})W_t^2/2=(1-x)H$. The latter has positive left-source contact sign. The auxiliary Gaussian cancels by multiplicativity on disjoint lists. The denominator still contains the mixed fine-terminal contact. For a tested charge-pair value $t$ of $H$, the corresponding block of $U$ and column of $A$ are

$$
 \begin{pmatrix}s&\sqrt{sxt}\\\sqrt{sxt}&t\end{pmatrix},
 \qquad
 \binom{\sqrt{s}}{\sqrt{xt}} .
$$

Inverting $1+iU$ and contracting with this column twice yields the manuscript's $\ell_s(t)$. Untested rows have $\ell_s(0)=s/(1+is)$. The diagonal formulas use the completed frame on the original fine space.

## The two copies and the kernel

For invertible $D$, $K=D^{-1}-1$ is anti-Hermitian. In the contact determinant with $Y=AKA^T$, direct unitary conjugation by the matrix with columns $(1,i)^T/\sqrt2,(i,1)^T/\sqrt2$ gives

$$
 \begin{pmatrix}1&U+Y\\-U+Y&1\end{pmatrix}
 \ \longmapsto\
 \begin{pmatrix}1+iU&Y\\Y&1-iU\end{pmatrix}.
$$

Factoring the two diagonal blocks on the left cancels the contact determinant. Interchanging rectangular factors gives the two off-diagonal blocks $L_+K,L_-K$ with $L_\pm=A^T(1\pm iU)^{-1}A$. Right multiplication by the two copies of $D$ uses $KD=1-D$. The modulus of the determinant multiplier is $|\det D|^2$, exactly the fourth power of the vacuum modulus. This proves (2).

The phase perturbation preserves charge transpose and the circle. At invertible phases (2) is valid without using chirality. All terms in (2) are continuous at zero phase, since the physical source is undivided and the contact norm is nonzero. Only now use the two original projections. For any orthogonal projection $B$ the exchange matrix with diagonal $B$ and off-diagonal $1-B$ is a self-adjoint unitary, with no rank constraint. Direct multiplication on the left by the exchange for $P_+$ and on the right by that for $\Pi$ uses

$$
 P_+ D=D\Pi,\qquad
 P_+(1-D)=(1-D)(1-\Pi),\qquad
 [P_+,L_\pm]=0 .
$$

The result is block diagonal with blocks $D+M(1-D)$ and $D+\overline M(1-D)$ for $M=P_+L_++(1-P_+)L_-$. The second matrix can differ from the entrywise conjugate of the first, as the independent tests below demonstrate. Their **determinants** are conjugates. Indeed transpose and charge give $\det[D+M(1-D)]=\det[D+(1-D)M]=p(M)^2$. Occupation (1) gives real nonnegative coefficients on each chiral quaternionic line. Consequently the product is $|p(M)|^4$. This proves (1).

For a high spectral projection $E$ of $D^\dagger D=(D+D^\dagger)/2$, charge invariance means

$$
 E^T C=CE,\qquad
 E C^{-1}\overline v=C^{-1}\overline{Ev}.
$$

This is invariance under the antiunitary $v\mapsto C^{-1}\overline v$. Commutation with the linear matrix $C$ can fail. The first relation follows by polynomial functional calculus in the finite spectrum. Also $E$ commutes with $D$, $\Gamma$ and $\Pi$ by the circle and projection identities. Replacing $D$ by $(1-E)D+E$ replaces $\Pi$ by $(1-E)\Pi+E P_+$. This remains an orthogonal projection with the requisite real structure. Restoring the original positive high vacuum factor on both sides proves the deletion statement, including when the terminal images of low kernel vectors are deficient.

## Positive majorants and comparison to the proposal

In the notation here the proposed positive matrix is $A^T(1+U^2)^{-1/2}A$. On each tested block with column $a$ above, spectral resolution and the triangle inequality give

$$
 |\ell_s(t)|=\left|a^T(1+iU)^{-1}a\right|
 \le a^T(1+U^2)^{-1/2}a .
$$

The untested coordinate has equality. Positivity of the mass coefficients recovers the proposed comparator on these sources. At $s=m_0/2$, (4) also gives its proposed calibrated bound $p(m_0 1+xP)$ by monotonicity, with the full contact convention. The proposed more general determinant inequality for arbitrary rectangular operators and its separate centered Taylor application are outside this verdict.

For (3), the squared denominator $D_t$ is $1+t^2+2sxt+s^2[1+(1-x)^2t^2]$. Subtraction gives numerator $s[1+i(1-x)t]^2$ over the product of the two denominators. Since $1+(1-x)^2t^2\le1+t^2\le D_t$, the difference costs at most $s$. The second estimate follows from

$$
 2(1-x^2)sxt-x^2\le(1-x^2)^2s^2t^2,\qquad
 D_t(|\ell_s(t)|^2-x^2)\le 2s^2D_t .
$$

There are at most $R$ tested pairs in any monomial and the untested modulus stays $m_s=s/\sqrt{1+s^2}$. Thus the second inflation factor is at most $(1+2(s/x)^2)^{R/2}\le e^{R(s/x)^2}$. At every allowed width,

$$
 R(s/x)^2\le\frac{6V}{b^4}\frac{(b+1)^2}{4}s^2\le\frac{6Vs^2}{b^2}.
$$

No multiplicity outside the tested set occurs. This gives (4).

## Lower bound and the complementary mass

Let the tested weights tend to infinity together at fixed $x>0$. With $y=|\ell_\infty|$ from §4,

$$
 y^2-x^2=\frac{s^2(1-x)^2(1-x^2)}{1+s^2(1-x)^2},\qquad
 \frac{\ell_s(0)\overline{\ell_\infty}}y
 =\frac{s^2[1-x+x^2+s^2(1-x)^2]+i s x}
        {(1+s^2)[1+s^2(1-x)^2]y}.
$$

Thus the rotated complement has real part $z>0$ for $s>0$. If $S$ is an occupied set of the Wilson rank in quaternionic lines and $S_+$ the positive reference, then $|S_+\setminus S|-|S\setminus S_+|=|S_+|-|S|$. This fixed difference makes the opposite chiral phases a common unit multiplier of the entire mass polynomial even for unequal ranks. It justifies the rotation without any vacuum division.

For the rotated mass $yP+z(1-P)+iv\Gamma(1-P)$, remove $\ker(1-D)$ from $D+(1-D)M$. In the decomposition with that kernel first, its rows are $(1,0)$, so the determinant uses only the complementary compression, without requiring $P$ to reduce the kernel. The retained space reduces $\Gamma$. Factoring $1-D$ and multiplying by $\Gamma$ gives $B+ivJ$ where $J$ is the positive compression of $1-P$. The matrix $B$ is Hermitian since $\Gamma D\Gamma=D^\dagger$ and $P$ commutes with $\Gamma$. For invertible $B$,

$$
 \frac{|\det(B+ivJ)|^2}{|\det B|^2}
 =\det[1+v^2(J^{1/2}B^{-1}J^{1/2})^2]\ge1.
$$

At singular $B$ the desired inequality follows immediately. Undo the common factors, take square roots using $p(M)^2$, and decrease $y$ to $x$ by positivity. This proves (5). At $s=0$, $y=x$ and $z=0$ give equality with the upper bound in the limiting uniform weights. No equality of the two complementary masses for positive $s$ follows.

## Reproduction

Run at the repository root under Python 3.13.2 and SymPy 1.14.0.

```sh
rev=128ecc580e88922087ada48908bda3bcd23b68c1
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_joint_complex_contact_dec14.md check_overlap_joint_complex_contact_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_joint_complex_contact_dec14.py" | python3 -I -B -
```

```text
128ecc580e88922087ada48908bda3bcd23b68c1 ab604f22df12c5a83602454edb7dbd5cf70497f4 ebabeb0d26f98fb00ba5fa1c2f5b1176ca93e32d
ebabeb0d26f98fb00ba5fa1c2f5b1176ca93e32d d775df1f84969f4f936f13bec601acea1873fc6c 8fdfd58be0fbfba17887df02a8249949cffa7c36 9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4
A n1/research/overlap_adjoint_20261205/check_overlap_joint_complex_contact_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_joint_complex_contact_dec14.md
3747304b6640e4e8f13cf361193d6b7e5b6367ec
47a29cf0e33a22f5c04ff13cfdc6ea6b71b0eba78d7f9dd01e85295e9fe77e9d  -
edcbc17a95326cd2c391e0807c1f73a472065ef0
54bff8102c72ce35fc753f2e3f4b676b4c07182a2810f4ba1fff2114456d98b4  -
{'difference': 80, 'quadratic': 80, 'undilated': 80, 'contact denominator': 80, 'skew': 33, 'projection': 30, 'circle': 30, 'projection exchange': 450, 'bordered Pfaffians': 450, 'positive bound': 450, 'rotated real mass': 90, 'complementary lower': 90, 'terminal monotonicity': 90, 'zero modes': 270}
Overlap joint complex contact: 2303 exact checks passed
```

The submitted checker uses real line matrices and reverses the overall charge sign on its test block. Its use of conjugating the whole second block and of squaring coefficients is valid there. The independent script uses $C=-\Gamma\,\mathrm{spinJ}$, nonreal quaternionic rotations, unequal weights on the two tested chiral pairs, and modulus squares of coefficients. It multiplies elementary two-forms on the fine field directly. For every monomial left after expanding the kinetic exponential, the missing slots of size $d$ must be saturated by sources. Their signs are $(-1)^{d(d-1)/2}$ from moving tags to the left and the permutation of the missing slots before the kinetic monomial. The test restores the kernel noise in the tags. Taking $D=1$ gives the entire contact norm. The auxiliary factor cancels exactly.

The independent occupation calculation takes the positive square roots of the complex principal determinants on the occupied quaternionic lines. The two degree parities are tested in separate algebra examples, including unequal ranks. At the limiting weight one can clear the common square root $y$ by fixed mismatch parity. The code tests the rotation and the second inequality of (5) this way, and the first follows termwise from $y^2\ge x^2$. The active high subspace has singular value $3/5$. Any already unit modes are unchanged on deletion. The first exchange is tested at an invertible angle with $e^{i\theta}=(1+i/17)/(1-i/17)$ and the cleared determinant at the original singular field.

```python
from collections import Counter
from itertools import combinations, product
from math import prod, isqrt
from sympy.polys.domains import QQ as F, QQ_I as G
from sympy.polys.matrices import DomainMatrix

hits = Counter()
def check(k,c):
    if not c:
        raise AssertionError((k,hits[k]))
    hits[k] += 1

Z,O,I = G(0),G(1),G(0,1)
def bar(x):
    return G(x.x,-x.y)
def sq(x):
    return x.x**2+x.y**2
def mat(rows):
    return DomainMatrix(rows,(len(rows),len(rows[0])),G)
def eye(n):
    return mat([[O if i==j else Z for j in range(n)] for i in range(n)])
def blk(a,b,c,d):
    return a.hstack(b).vstack(c.hstack(d))
def cc(a):
    return a.applyfunc(bar,G)
def adj(a):
    return cc(a).transpose()
def diag(q):
    return mat([[G.convert(q[i//2]) if i==j else Z for j in range(2*len(q))]
                for i in range(2*len(q))])
def quat(a,b):
    return mat([[a,b],[-bar(b),bar(a)]])
def turn(a,b,u):
    return blk(E2*G(a),u*G(b),adj(u)*G(-b),E2*G(a))
def swap(P):
    e = eye(P.shape[0])
    return blk(P,e-P,e-P,P)
def ell(s,x,t):
    return G(s+x*t,s*(1-x)*t)/G(1-s*(1-x)*t,s+t)

# Two-spin blocks, positive chiral pairs first. The site test uses lines 0,2.
E2,E,E12 = eye(2),eye(8),eye(12)
P,Q0 = diag([1,0,1,0]),diag([1,1,0,0])
Q = E.extract([0,1,4,5],range(8))
J = quat(Z,O)
C = mat([[G((1 if i>=4 else -1)*((i^1)==j)*(-1 if i%2 else 1))
          for j in range(8)] for i in range(8)])
A = quat(G(F(1,2),F(1,2)),G(F(1,2),F(-1,2)))
B = quat(G(0,F(3,5)),G(F(4,5)))
T = turn(F(3,5),F(4,5),A)
V = turn(F(5,13),F(12,13),B)
H = blk(T,T*Z,T*Z,V)
L = turn(F(3,5),F(4,5),J)
rot = eye(8).to_list()
for i,r in enumerate([0,1,4,5]):
    for j,c in enumerate([0,1,4,5]):
        rot[r][c] = L.to_list()[i][j]
H0 = H*mat(rot)
check("unitary",adj(H0)*H0==E)
high = H*P*adj(H)
check("charge transpose",high.transpose()*C==C*high and C*high!=high*C)
spin = Q0*G(2)-E
def field(proj):
    return Q0*proj+(E-Q0)*(E-proj)

# Direct Grassmann coefficient sum from complement monomials in lambda.
def sign(u,v):
    c = 0
    while v:
        w = v & -v
        c += (u//w).bit_count()
        v -= w
    return -1 if c%2 else 1

def wedge(a,b):
    out = Counter()
    for i,u in a.items():
        for j,v in b.items():
            if not i&j:
                out[i|j] = out.get(i|j,Z)+sign(i,j)*u*v
    return {k:v for k,v in out.items() if v}

def raw(D,x):
    m = (C*D).to_list()
    p = {0:O}
    for i,j in combinations(range(8),2):
        if m[i][j]:
            p = wedge(p,{0:O,(1<<i)|(1<<j):m[i][j]})
    xi = {0:8,1:9,4:10,5:11}
    q = {}
    for mask,c in p.items():
        u = 255^mask
        a = {0:c*sign(u,mask)*(-1)**(u.bit_count()//2)}
        for i in range(8):
            if u>>i&1:
                row = {1<<i:O}
                if i in xi:
                    row[1<<xi[i]]=O
                a = wedge(a,row)
        for j,v in a.items():
            q[j] = q.get(j,Z)+v
    for j,eps in ((8,1),(10,-1)):
        q = wedge(q,{0:O,3<<j:G(eps*(1/x-1))})
    f = Counter()
    for j,v in q.items():
        f[(j&255).bit_count(),((j>>8)&3).bit_count(),(j>>10).bit_count()] += sq(v)
    return f

def norm(f,s,x,t,u):
    return sum(v*s**i*(x*t)**j*(x*u)**k for (i,j,k),v in f.items())

def occ(pi):
    rank = int(sum(pi.to_list()[i][i].x for i in range(8))/2)
    weights = {}
    for w in combinations(range(4),rank):
        keys = [j for i in w for j in (2*i,2*i+1)]
        a = pi.extract(keys,keys).det()
        c = F(isqrt(a.x.numerator),isqrt(a.x.denominator))
        check("quaternionic minors",G(c*c)==a)
        weights[tuple(sorted(set(w)^{0,1}))] = c
    check("mismatch charge",sum(weights.values())==1 and
          all(sum(1 if i<2 else -1 for i in w)==2-rank for w in weights))
    return weights

def p(w,m):
    return sum((v*prod((m[i] for i in subset),start=O)
                for subset,v in w.items()),Z)

def cleared(D,L):
    return blk(D,L*(E-D),cc(L)*(E-D),D)

def angle_test(D,sqrt_s,x,f,g):
    s = sqrt_s**2
    b,c = F(1,3),F(5,2)
    t,u = b*b/x,c*c/x
    R = diag([b,c])*Q
    A = (E*G(sqrt_s)).vstack(R)
    H = A*A.transpose()+diag([0]*4+[(1-x)*t,(1-x)*u])
    L = A.transpose()*(E12+H*I).inv()*A
    check("two rows",L==diag([ell(s,x,v) for v in (t,0,u,0)]))
    K = D.inv()-E
    Y = A*K*A.transpose()
    B = blk(E12,H+Y,-H+Y,E12)
    V = blk(E12,E12*I,E12*I,E12)
    check("first exchange",adj(V)*B*V==blk(E12+H*I,Y,Y,E12-H*I)*G(2))
    d = cleared(D,L)
    ratio = norm(f,s,x,t,u)/norm(g,s,x,t,u)
    check("angular determinant",sq(d.det())==ratio**4)
    check("clearing",d.det()*(E12+H*H).det()==D.det()**2*B.det())

def lower(w,s,x):
    a = ell(s,x,0)
    b = G(x,s*(1-x))/G(-s*(1-x),1)
    y2 = sq(b)
    r = (a*bar(b)).x
    check("real complement",r==s*s*(1-x+x*x+s*s*(1-x)**2)/
          ((1+s*s)*(1+s*s*(1-x)**2)) and y2>=x*x and r>=0)
    # y=sqrt(y2), z=r/y. All degrees have the same parity.
    vals = [b,a,bar(b),bar(a)]
    v = p(w,vals)
    target = rotated = Z
    for subset,h in w.items():
        j = sum(i in (0,2) for i in subset)
        k = len(subset)-j
        target += G(h*y2**((j+k)//2)*(r/y2)**k)
        rotated += h*prod((vals[i]*(bar(b) if i<2 else b) for i in subset),
                           start=O)/y2**((j+k)//2)
    parity = len(next(iter(w)))%2
    check("rotation",sq(rotated)==sq(v)*y2**parity)
    check("lower",sq(v)>=sq(target)*y2**parity)
    return sq(v)>sq(target)*y2**parity

strict = complex_singular = nonreal_second = 0
for j,k in product((0,1),repeat=2):
    seed = diag([1,j,0,k])
    original = H0*seed*adj(H0)
    deleted = H*seed*adj(H)
    check("high",field(deleted)==high+(E-high)*field(original))
    for pi in (original,deleted):
        D = field(pi)
        check("projection",adj(pi)==pi==pi*pi)
        check("charge",D.transpose()*C==C*D)
        check("circle",adj(D)==spin*D*spin and D+adj(D)==adj(D)*D*G(2))
        if D!=cc(D) and not D.det():
            complex_singular += 1
        w = occ(pi)
        r = F(1,17)
        Da = (D*G(1,r)-E*G(0,r))*(O/G(1,-r))
        x = F(1,2)
        angle_test(Da,F(2,3),x,raw(Da,x),raw(E,x))
        for x in (F(1),F(1,2),F(1,5)):
            f,g = raw(D,x),raw(E,x)
            for s,m in ((F(0),F(0)),(F(3,4),F(3,5)),(F(5,12),F(5,13))):
                strict += lower(w,s,x)
                for t,u in ((0,5),(3,0),(F(1,7),F(7,3)),(10**5,F(1,13))):
                    b,a,d = (ell(s,x,z) for z in (t,0,u))
                    L = diag([b,a,d,a])
                    vals = [b,a,bar(d),bar(a)]
                    M = diag(vals)
                    W = D+M*(E-D)
                    second = D+cc(M)*(E-D)
                    check("second exchange",swap(Q0)*cleared(D,L)*swap(pi)
                          ==blk(W,E*Z,E*Z,second))
                    if second!=cc(W):
                        nonreal_second += 1
                    h = p(w,vals)
                    check("occupation",W.det()==h*h and second.det()==bar(h*h))
                    ratio = norm(f,s,x,t,u)/norm(g,s,x,t,u)
                    check("complex exterior",ratio==sq(h))
                    p1 = p(w,[G(s+x),G(s),G(s+x),G(s)])
                    p2 = p(w,[G(x),G(m),G(x),G(m)])
                    check("upper",ratio<=sq(p1) and ratio<=(1+2*(s/x)**2)**2*sq(p2))

check("strict",strict>0 and complex_singular>0 and nonreal_second>0)
for i in range(6):
    N = 32*3**i
    for l in range(i+1):
        b = 3**l
        x = F(2,b+1)
        R = 6*(N//b)**4
        for s in (F(1,N*N),F(9,N*N)):
            check("rank",R*(s/x)**2<=6*N**4*s*s/b**2)
            for t in (F(0),F(1,13),F(37),F(10**8)):
                a = ell(s,x,t)
                check("modulus",sq(a)<=min((s+x)**2,x*x+2*s*s))
                check("increment",sq(a-ell(0,x,t))<=s*s)
print("Nonreal singular cases, nonconjugate matrices, strict lower cases",
      complex_singular,nonreal_second,strict)
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
Nonreal singular cases, nonconjugate matrices, strict lower cases 6 252 42
{'unitary': 1, 'charge transpose': 1, 'high': 4, 'projection': 8, 'charge': 8, 'circle': 8, 'quaternionic minors': 40, 'mismatch charge': 8, 'two rows': 8, 'first exchange': 8, 'angular determinant': 8, 'clearing': 8, 'real complement': 72, 'rotation': 72, 'lower': 72, 'second exchange': 288, 'occupation': 288, 'complex exterior': 288, 'upper': 288, 'strict': 1, 'rank': 42, 'modulus': 168, 'increment': 168}
Independent exact checks 1857
```

The submitted checker gives 2,303 checks and the independent diagnostic gives 1,857, for 4,160 total. The finite matrices test the algebra, including cases outside the physical untwisted index restriction. They do not sample the interacting gauge law. No uniform massless normalization, score change, external human review or formal verification is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
