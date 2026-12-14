# Independent technical review of anisotropic weights and centered pair extraction for fine overlap tags

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(7), including the proposed common site boosts.** The mean $1/(6V)$ per pair is for deterministic directions in the homogeneous calibrated law. The contact and extraction identities hold field by field, including singular sectors. I found no blocking defect.

I read the [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7695098966), `work/github_7695098966.txt`, Git blob hash `fb68f512d681713dd79913714d1aed78b9a88d79`, SHA-256 `2551a335dea6666dcdec1e6a590a18f5fcc3b45e37771b8d1b21f6dea037b99d`. It gives the site contact calculation on both independent lists, the product constraint, and the norm and absolute increment bounds. Complex profiles (1),(6) already controls nonuniform scalar masses and site counts. Joint complex contact supplies the copy exchanges. Calibrated exterior (1) gives the homogeneous scale. The manuscript adds independent physical and auxiliary pair profiles, a separately variable physical contact, the deterministic pair share, the sharper coefficient factor, and the exact extractions with the other contacts retained.

I authored neither reviewed file. I previously reviewed joint complex contact, contact variance, mixed normalization, calibrated samples, exterior marks and mark covariance. My geometric transport work on separate spectral counts is outside this proof. I checked the use of the prior index, calibration and transported-site estimates as inputs.

## Immutable inputs

The reviewed commit adds exactly the first two files. All project paths are relative to `n1/research/overlap_adjoint_20261205`. The other project files agree with the sole parent and proposal main. SHA-256 uses raw Git payloads without headers. The last two rows give [November donor](https://github.com/yang-mills-group/OpenAI-chiral-20261115/tree/986dd35e0c0c930b90b0cd5886fb066ff7126be0) identifiers checked against the project manifest and the SHA-256 values recorded in the pinned joint complex contact review. The donor blobs are absent from this project object store. I used the project’s full-operator audit for the adjoint thermal seam. This review used no remote retrieval or Lean build.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Proposal main | `dce5cbed193068201e59df987be8b00d3a56507c` | `e7a944bb0a8442289c8db8c1e3c3efb286674daa` | `78021ae2f5477048abe27099ec5a75a21bf22d0cc1ec1b3217481f110ed19b1e` | `71544cf30f0b53da0a2550370811909b377b2892318c592a8ce073753fcdd921` |
| Input main, sole parent | `7a038c7d8093a3654e7c7b6b8106b8771df52725` | `1da4d2dc81607fae2875fcb7d0318c365e132283` | `df6e9b95c2852af82a69dc00f3150e2c669fac80b9ad2a1c900147bb35df0f82` | `5217718076c71034d354585c16d48236f90d07fcb621613782e0d7573c4ccea2` |
| Reviewed | `373db60f1a53bc1e80090ac834f814576dc222d0` | `7119a6a41953b2bf1e14380e5183bbe888f3c854` | `536ac477171165c3f39460441ea7e911ff77680414a7a250adb51883ee58aaec` | `a8769d643b4410b5b6b7fc7c29e617697f0bee3aeecb74903bc9b85af6a2756c` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_anisotropic_contact_dec14.md` | `7ac6ec6911be3de60ba77d1da3eceb2aa2de8f05` | `927e9e764c26a386a95cd47ecd10209d3ba5276d3eaa73fa7c083d672c5b936a` |
| `check_overlap_anisotropic_contact_dec14.py` | `9aa71707a4b0beac646ace82aa93640a25e1ebd8` | `c9a441190876438fca7d3e57780edca339f8f4071f577d441f0790e02f00d796` |
| `overlap_massless_exterior_dec13.md` | `7ea31675f758fb8adeeb19253ff631513f9a35c9` | `44e4c5358dfc5516a6d0ada9f9e388e957aff7acfe7601cbdf99556b93b39910` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` | `f9006f4364c8042322b34c7e2c1625b6094b1d622faf66d7c3068d61c013cdde` |
| `overlap_joint_complex_contact_dec14.md` | `3747304b6640e4e8f13cf361193d6b7e5b6367ec` | `47a29cf0e33a22f5c04ff13cfdc6ea6b71b0eba78d7f9dd01e85295e9fe77e9d` |
| `chiral_occupation_source_integral.md` | `dee919763e5ed617ab148b797c2ae71b0ec7711c` | `325488ab1dd0d24a08da6d3f9e08f562961e9773138f9fc70de848f292681c6c` |
| `e01_symmetry_audit.md` | `a0ca962a332b4d341d1352ea2f06fbb30d8a1c9a` | `b93276188d784e7068d47520a4b9ed5302e9b79a34fbb0a72ad105c3fb08bc75` |
| `overlap_calibrated_exterior_dec13.md` | `0995b475999c7faa26da00d58d04d410007c9787` | `89e8ebdf9e05d494272154de51580e6d3ce3e66d6b180e0bf1ea190d6671001a` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` | `37afa5c959a3bfae9bd86406d6304887afddd9a0db3510e57c269229e95f7425` |
| `gauge_weight.md` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_audit.md` | `e0df2c4aea51bad1a8258f4d1d01f2cfa63d50e8` | `f3f3083e3c1dae7fdd2c97caa3fbded1a2df86d9d7e702b6ff6883f947bafa03` |
| `overlap_independent_fine_tags_dec13.md` | `bd52858354b8feea035e0cf37c3842c9bbb785a3` | `3e0d2eb67d06f904b2a84be776f3085280d9611e8a651f65b4f8b27ec4ed0011` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` | `5e675e5ff11d177a23dff6f4f418949cb137157bdc3899e77d9729dd9e6da2b7` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` | `e306b92933d7cbd8c7bc1cef1bbb40a953bd6531b35c9a81a0084f001ed5dcb5` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_joint_complex_contact_dec14_review.md` | `35741f68ae12296ea6fc2cc867057075662e82ce` | `8c720af58834c926324025d6b9ffd3ee46d848e7f879eee7c76787ceb3de5ae3` |
| `../november_majorana_transfer_20261201/adjoint_full_operator_sources.json` | `b51853f63237ff5ad1f473e70d707ef04554cc34` | `518cadf7bc967fab0662dc79e7fab6f2ba6f2deef2b59ba6268f3ffb75e3dd96` |
| `YM/CF/Lattice/Overlap.lean` | `87963f7dd352d0ef4ef29b075298251b2d95ad86` | `80559b4027fc19f5b84d9a7ec61434aa5a715866504678de9f69508a8e3f06e2` |
| `YM/CF/Lattice/Cliff.lean` | `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d` | `ad109e1a00a03e7b0a600bb9caa7661e9a07092d114c2c17b8cf7eb7f6edc46e` |

## Full contact calculation

The real orthogonal change of site and color frame acts on four spin components. Its full determinant is the fourth power of a sign. It preserves charge $C$, chirality and the orientation $\operatorname{Pf}(C)=1$. The positive exponent gives the physical covariance $D^{-1}C^{-1}$ when the massless half overlap $D$ is invertible. Division by $\operatorname{Pf}(-C)$ makes the empty auxiliary coefficient one, with covariance $-C^{-1}$. The two tag lists remain independent.

By the polar identities, $2D-1$ is unitary. In the notation of joint complex contact, $K=D^{-1}-1$ satisfies

$$
 K+K^\dagger=(D^\dagger)^{-1}
       (D+D^\dagger-2D^\dagger D)D^{-1}=0 .
$$

For the physical and auxiliary squared weights $S,H$ and the contact $U$, put $Y=S^{1/2}KS^{1/2}$ as in that proof. Each diagonal matrix acts equally on the two coordinates of each pair. The physical Gaussian after contact multiplication has skew matrix

$$
 S^{1/2}D^{-1}C^{-1}S^{1/2}+(U-S)C^{-1}=(U+Y)C^{-1}.
$$

The auxiliary one has matrix $-HC^{-1}$. The unitary skew-pair norm identity of exterior marks §2 yields

$$
 \frac{\|F(U,S,H)\|_1^4}
 {\prod_i[(1+U_i^2)(1+H_i^2)]^2}
 =|\det D|^2\,
 \frac{\det\begin{pmatrix}1&U+Y\\-U+Y&1\end{pmatrix}}
      {\det(1+U^2)}.
$$

Here and below pair products run over one list of $6V$ pairs. Rotating the copies diagonalizes the contact to $1\pm iU$, with the exchange multiplying $Y$ off diagonal. Factor these diagonal blocks, then interchange the two rectangular factors inside the determinant. This gives $L_\pm=S^{1/2}(1\pm iU)^{-1}S^{1/2}=S(1\pm iU)^{-1}$ and the right side becomes

$$
 |\det D|^2
 \left|\det\begin{pmatrix}1&L_+K\\ L_-K&1\end{pmatrix}\right|
 =
 \left|\det\begin{pmatrix}D&L_+(1-D)\\ L_-(1-D)&D\end{pmatrix}\right|.
$$

The last equality multiplies the block columns on the right. It requires no commutation of a varying profile with $D$. For singular $D$ the angles $(1+e^{i\theta}(2D-1))/2$ preserve charge transpose and the circle. Avoid the finite set of singular angles and take the limit at this stage. Both sides are continuous by the undivided Berezin coefficients. This also allows zero weights and nonzero contact on the same pair.

At the original field, with $P_+$ the positive chirality projection and $\Pi$ the positive Wilson projection, $D=P_+\Pi+(1-P_+)(1-\Pi)$. Exchange copies on negative chirality rows and on $1-\Pi$ columns. The $D$ terms connect equal signs, the $1-D$ terms opposite signs. The two diagonal blocks after exchange are $D+M(1-D)$ and $D+\overline M(1-D)$, where $M=P_+L_++(1-P_+)L_-$. Their determinants are $p(M)^2$ and its conjugate by the paired mass polynomial. The fourth root proves (3).

In occupation (1) each monomial has positive minus negative mismatch count

$$
 3V-\operatorname{rank}_{\mathbb H}\Pi=\nu/2,\qquad
 \nu=\operatorname{Tr}[\mathrm{chir}(1-D)] .
$$

Here a mismatch is an empty positive or occupied negative quaternionic line. Opposite chiral phases common within each chirality therefore have one modulus-preserving effect on the whole sum. The untwisted index law $4\mid\nu$ gives even total degree for the calibration. For $s_0=m_0/\sqrt{1-m_0^2}$ the homogeneous phase on positive pairs is $(1-is_0)/\sqrt{1+s_0^2}$. At the original contact $U=S$, the weights $S_i=s_0w_i$ satisfy

$$
 \left|\frac{S_i}{1+iS_i}\right|=m_0 w_i/r_i,\qquad
 r_i^2=1+m_0^2(w_i^2-1),\qquad 1\le r_i\le w_i .
$$

Positivity of the coefficients gives (4). Both lists supply a factor $(1+s_0^2)^{3V}$ at homogeneity. The calibration and the bulk derivative bound imply

$$
 1\ge 3Vm_0^2/128,\qquad
 K_0\le 2\exp\!\left(\frac{6Vm_0^2}{1-m_0^2}\right)
$$

for all sufficiently large $N$. In particular the bound is uniform. No lower bound on $m_0$ is used.

## One deterministic pair and the increment

Let $P_i$ project onto a deterministic pair and $D_{m_0}=D+m_0(1-D)$. Since $D_{m_0}^\dagger D_{m_0}=m_0^2+(1-m_0^2)D^\dagger D\ge m_0^2$, the conditional probability of a mark is well defined. Differentiating the mass determinant at the homogeneous mass gives

$$
 a_i=\left.m_0\frac{d}{dt}\log p(m_0 1+tP_i)\right|_{t=0}
    =\frac{m_0}{2}\operatorname{Tr}[P_i(1-D)D_{m_0}^{-1}].
$$

Average the matrix $(1-D)D_{m_0}^{-1}$ against $p_{m_0}d\mu_\beta/Z_{m_0}$. At distinct sites, integration of an independent adjoint rotation at one site kills the matrix element. At a common site, the color endomorphism commutes with every adjoint rotation and is scalar. Signed translations identify its diagonal site blocks since the wrap sign occurs twice. A unit real site and color row thus contributes the same partial spin trace for each fixed chirality.

For a spatial reflection in axis $j$, the spin lift $i\,\mathrm{chir}\,\gamma_j$ preserves $C$, interchanges chirality and conjugates the reflected Wilson kernel to its negative. The sign of the kernel therefore changes along with chirality in their product. The resulting half overlap is conjugate to the original. The smooth collar and the positive homogeneous Pfaffian are invariant, with no change in the temporal seam. The two partial spin traces agree in the average. Since the sum of the $6V$ probabilities has mean one, (5) follows.

For any nonempty deterministic subset the probability of simultaneous marks is at most $1/(6V)$ by inclusion in a single mark event. Expanding the product over marked pairs and using $w_i/r_i\ge1$ gives

$$
 \frac1{Z_{m_0}}\int p((m_0w_i/r_i)_i)\,d\mu_\beta
 \le 1+\frac{\prod_i(w_i/r_i)-1}{6V}.
$$

The auxiliary ratios enter only in the contact product $R$. Applying (4) now gives the upper norm increment $K_0 E$. For an increasing tag set $I$, its coefficient multiplier $c_I$ uses at most two powers of each $\sqrt{w_i}$ and $\sqrt{v_i}$. Thus $1\le c_I\le L$ and

$$
 (c_I-1)^2\le\frac{L-1}{L+1}(c_I^2-1).
$$

Summing with the original squared coefficient moduli gives monotonicity and the squared difference estimate. The integrals of the norm difference and the norm sum in $Z_0$ units are bounded by $K_0E$ and $K_0(2+E)$ respectively. Cauchy–Schwarz gives the second inequality of (1), including $L=1$.

For common site boosts $w_x$ on both lists the six pairs on each list at each site give

$$
 \begin{aligned}
 B&\le\prod_{x\ {\rm sites}}w_x^6\le1+\rho V,\\
 \log R
 &=6\sum_{x\ {\rm sites}}\log[1+m_0^2(w_x^2-1)]\\
 &\le 6m_0^2[(1+\rho V)^{1/3}-1]\le 2Vm_0^2\rho,\\
 E&\le e^{2Vm_0^2\rho}(1+\rho/6)-1\le C\rho
       \qquad(0\le\rho\le1).
 \end{aligned}
$$

The second line uses $1+\sum_{x\ {\rm sites}}(w_x^2-1)\le\prod_{x\ {\rm sites}}w_x^2$. This proves (2), the proposed $C\rho$ and $C\sqrt\rho$ bounds, and the factor $(1+\rho V)^{1/6}$ on a single site. Its squared tag weight is at most $C V^{-1/2}V^{1/6}=C N^{-4/3}$. For just one physical pair with $w_i=\sqrt{1+\rho V}$,

$$
 E=r_i-1+\frac{w_i-r_i}{6V}
    \le \tfrac12 m_0^2\rho V+\rho/12 .
$$

## Extraction with the other contacts retained

For a pair set $A$ use the manuscript’s contact $U=s_0(1-P_A)$ and $S=s_0t$ on $A$, unchanged off $A$. On the source side the contact subtraction on $A$ also scales by $t$. This is precisely the substitution by $\sqrt t$ on each of its tags in the centered polynomial. Dividing its norm by $t^{|A|}$ picks the terms with every such tag present. Ordering signs leave the norm unchanged.

On the mass side the terms of degree $|A|$ in $t$ are precisely those marking every pair in $A$. Their remaining positive minus negative mismatch count is $\nu/2$ minus the chirality difference of $A$, fixed at that field. Thus the modulus is the sum of their positive weights. The relative contact and mass factors multiply to

$$
 (1+s_0^2)^{-|A|/2}(s_0/m_0)^{|A|}=1 .
$$

This proves (6) for all $A$, including the empty set and impossible events. Since $\|\Phi_1\|_1=(1+s_0^2)^{6V}p_{m_0}$, the integral of (6) in $Z_0$ units is $K_0$ times the calibrated simultaneous probability. For nonempty deterministic $A$ it is at most $K_0/(6V)$, with equality for one pair.

Finally, scale the squared weight of just one unsubtracted positive physical pair by $t$. Splitting the mass polynomial into terms omitting and containing that mark, the squared norm ratio is

$$
 \begin{aligned}
 &\frac{1+s_0^2t^2}{1+s_0^2}
 \left|1-a_i+a_i\,t\frac{1+is_0}{1+is_0t}\right|^2\\
 &\qquad=\frac{(1-a_i)^2+2t a_i(1-a_i)+t^2(a_i^2+s_0^2)}{1+s_0^2}.
 \end{aligned}
$$

The negative pair conjugates the expression inside the modulus. The powers of $t$ count zero, one or two actual tags, giving (7). For a field-dependent transported pair the conditional event still lies inside the containing site’s event of at least one mark. Complex profiles (1) bounds its probability by the mean site count, giving the stated bound for $n=N/b$. The deterministic averaging argument for (5) is unavailable on an adaptive pair. The mixed fine and terminal normalization and the physical unweighted source estimate remain open.

## Reproduction

Run from the project repository with Python 3.13.2 and SymPy 1.14.0. Strict KaTeX 0.16.21 parsed 15 displayed and 103 inline formulas in the manuscript.

```sh
rev=373db60f1a53bc1e80090ac834f814576dc222d0
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^" dce5cbed193068201e59df987be8b00d3a56507c
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_anisotropic_contact_dec14.md check_overlap_anisotropic_contact_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_anisotropic_contact_dec14.py" | python3 -I -B -
```

```text
373db60f1a53bc1e80090ac834f814576dc222d0 7119a6a41953b2bf1e14380e5183bbe888f3c854 7a038c7d8093a3654e7c7b6b8106b8771df52725
7a038c7d8093a3654e7c7b6b8106b8771df52725 1da4d2dc81607fae2875fcb7d0318c365e132283 a7e00ea4427c90e33eaa3c53b194677e96f262bc 79160fa727b6967afc22a7e270e0c56a7b3e6f55
dce5cbed193068201e59df987be8b00d3a56507c e7a944bb0a8442289c8db8c1e3c3efb286674daa 9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4 62382d1ed1054c889f39468c44ad5ae1071cc76b
A n1/research/overlap_adjoint_20261205/check_overlap_anisotropic_contact_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_anisotropic_contact_dec14.md
7ac6ec6911be3de60ba77d1da3eceb2aa2de8f05
927e9e764c26a386a95cd47ecd10209d3ba5276d3eaa73fa7c083d672c5b936a  -
9aa71707a4b0beac646ace82aa93640a25e1ebd8
c9a441190876438fca7d3e57780edca339f8f4071f577d441f0790e02f00d796  -
{'circle': 32, 'skew': 32, 'positive': 512, 'mass one': 32, 'homogeneous': 32, 'full extraction': 512, 'local sectors': 384, 'auxiliary': 384, 'two full lists': 384, 'saturation': 312, 'increment': 57186, 'one mean share': 3006, 'site price': 3006}
total 65814
```

## Independent exact diagnostic

Run the following block with `python3 -I -B -`. I multiply the exterior factors directly with their sorted slot signs, including both independent tag lists. On the mass side I normalize complex determinants of full quaternionic row minors from rectangular frames. The tests include non-real coefficients, zero vacuum sectors, different Wilson ranks, weights equal to zero with nonzero contact, and all sixteen forced subsets on four pairs. The spin lift acts in the order of the two positive pairs followed by the two negative ones.

The two finite calibrated laws test the averaging steps. The first averages signed permutations, spread rows and chirality exchange in a singular orbit with a vacuum remainder. The second puts half of the tilted probability on the vacuum and a quarter on each opposite defect, giving mean degree one. In this four-pair model the mean share is $1/4$. The two-list test uses squared-weight multipliers one and $16/9$, for which both the nontrivial contact ratio and its mass ratio equal $4/3$. It checks the absolute bound by weighted Cauchy–Schwarz before taking square roots. These synthetic laws test the finite algebra. The adjoint gauge average and the physical calibration use the analytic inputs above.

```python
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from sympy.polys.domains import QQ_I as C
from sympy.polys.matrices import DomainMatrix as DM

counts = Counter()
def test(key,ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1

def real(z):
    if z.y:
        raise AssertionError(z)
    return Q(str(z.x))

def bar(z):
    return C(z.x,-z.y)

def sq(z):
    return real(z*bar(z))

def mat(a):
    return DM(a,(len(a),len(a[0])),C)

def adj(A):
    return mat([[bar(z) for z in c] for c in zip(*A.to_list())])

n = 8
I = range(n)
J = range(4)
E = mat([[C(int(i==j)) for j in I] for i in I])
def diag(values):
    return mat([[values[i//2] if i==j else C(0) for j in I] for i in I])

P = diag([C(int(i<2)) for i in J])
charge = mat([[C((-1 if i<4 else 1)*(-1)**i*int(j==i^1))
               for j in I] for i in I])
test('charge',charge*charge==-E and charge.transpose()==-charge)
s,m = Q(3,4),Q(3,5)

# Multiply by 1 + z e_i e_j, sorting individual exterior slots.
def wedge(poly,i,j,z):
    if not z:
        return
    mask = (1<<i)+(1<<j)
    for b,a in list(poly.items()):
        if b & mask:
            continue
        swaps = (b>>i).bit_count()+(b>>j).bit_count()+(i>j)
        poly[b|mask] = poly.get(b|mask,C(0))+a*z*C((-1)**swaps)

def source(A):
    poly = {0:C(1)}
    rows = A.to_list()
    for i,j in combinations(I,2):
        wedge(poly,i,j,rows[i][j])
    for i in I:
        wedge(poly,n+i,i,C(1))
    full = (1<<n)-1
    return {b>>n:z for b,z in poly.items() if b&full==full and z}

def deg(b,i):
    return ((b>>(2*i))&3).bit_count()

def scale(poly,roots,common=Q(1)):
    return {b:z*C(common**(b.bit_count()//2)*prod(roots[i]**deg(b,i) for i in J))
            for b,z in poly.items()}

def shift(poly,delta):
    result = poly.copy()
    for i in J:
        wedge(result,2*i,2*i+1,C(delta[i]*(1 if i<2 else -1)))
    return result

def norm(poly):
    return sum(sq(z) for z in poly.values())

aux = source(-charge)
test('auxiliary',real(aux[0])==1 and len(aux)==16)
aux0 = scale(aux,[1]*4,s)
test('auxiliary',norm(aux0)==(1+s*s)**4)

# Dense non-real quaternionic columns. The second positive row
# drops rank in the singular case.
def graph(singular):
    one,zero = (C(1),C(0)), (C(0),C(0))
    q = [(C(1,1),C(1,-2)), (C(2,-1),C(-1,1)),
         (C(0,-2),C(2,1)), (C(2,3),C(-1,0))]
    blocks = [(one,zero),(q[1],zero) if singular else (zero,one),
              (q[0],q[1]),(q[2],q[3])]
    rows = []
    for L in blocks:
        rows.append([v for a,b in L for v in (a,b)])
        rows.append([v for a,b in L for v in (-bar(b),bar(a))])
    return mat(rows)

def occupations(B):
    if B is None:
        return E*C(0),{3:Q(1)}
    W = adj(B)
    G = W*B
    probs = {}
    r = B.shape[1]//2
    for chosen in combinations(J,r):
        rows = [2*i+j for i in chosen for j in range(2)]
        val = real(B.extract(rows,range(2*r)).det())
        test('minor',val>=0)
        if val:
            probs[3^sum(1<<i for i in chosen)] = val
    mass = sum(probs.values())
    test('minor',mass**2==real(G.det()))
    return B*G.inv()*W,{b:z/mass for b,z in probs.items()}

def evaluate(probs,values):
    return sum(C(z)*prod((values[i] for i in J if b>>i&1),start=C(1))
               for b,z in probs.items())

def test_model(B):
    Pi,probs = occupations(B)
    D = P*Pi+(E-P)*(E-Pi)
    test('circle',D+adj(D)==adj(D)*D*C(2) and D.transpose()*charge==charge*D)
    raw = source(charge*D)
    test('vacuum',raw.get(0,C(0))==C(probs.get(0,0)))
    sea = {b:z*m**b.bit_count() for b,z in probs.items()}
    p = sum(sea.values())
    base = scale(raw,[1]*4,s)
    bnorm = norm(base)
    test('homogeneous',bnorm*norm(aux0)==(1+s*s)**8*p*p and p>0)
    for k in range(8):
        roots = [Q((i+2*k+1)%5,2) for i in J]
        h = [Q((i+3*k)%7,3) for i in J]
        S = [r*r for r in roots]
        U = S if k<2 else [Q((i*i+3*k)%5,4) for i in J]
        phys = shift(scale(raw,roots),[a-b for a,b in zip(U,S)])
        M = [C(S[i])/C(1,U[i]*(1 if i<2 else -1)) for i in J]
        value = evaluate(probs,M)
        test('mass square',value**2==(D+diag(M)*(E-D)).det())
        squared = norm(phys)*norm(scale(aux,h))
        test('contacts',squared==sq(value)*prod((1+u*u)*(1+r**4) for u,r in zip(U,h)))
    for a in range(16):
        centered = shift(base,[-s*(a>>i&1) for i in J])
        top = {b:z for b,z in centered.items() if all(deg(b,i)==2 for i in J if a>>i&1)}
        q = sum(z for b,z in sea.items() if b&a==a)/p
        test('saturated',norm(top)==bnorm*q*q)
    A = ((E-D)*(D+(E-D)*C(m)).inv()*C(m/2)).to_list()
    for i in J:
        q = sum(z for b,z in sea.items() if b>>i&1)/p
        test('variation',q==real(A[2*i][2*i]+A[2*i+1][2*i+1]))
        for d,val in enumerate(((1-q)**2,2*q*(1-q),q*q+s*s)):
            piece = {b:z for b,z in base.items() if deg(b,i)==d}
            test('sectors',norm(piece)*(1+s*s)==bnorm*val)
    return A,raw,base

models = [None,E,E.extract(I,range(4)),E.extract(I,range(4,8)),graph(0),graph(1)]
data = [test_model(B) for B in models]
test('nonreal',all(any(z.y for z in raw.values()) for _,raw,_ in data[-2:]))

# Spin reflection i chir gamma_1 for two site/color coordinates.
lift = E.extract([i^5 for i in I],I)
test('reflection',lift.transpose()*charge*lift==charge and lift*P*lift==E-P)

# Deterministic spread rows, averaging signed permutations and chirality.
# The singular orbit receives tilted mass 1/total, the vacuum the rest.
A = data[-1][0]
total = real(sum(A[i][i] for i in I))
test('orbit',total>=2)
for n0 in range(1,22):
    f = (Q(n0*n0-1,n0*n0+1),Q(2*n0,n0*n0+1))
    vals = []
    for u,v in (f,f[::-1]):
        for sign,off in product((-1,1),(0,4)):
            h = (u,sign*v)
            z = sum(C(h[i]*h[j])*A[off+2*i+k][off+2*j+k]
                    for i,j,k in product(range(2),repeat=3))
            vals.append(real(z))
    test('orbit',min(vals)>=0 and max(vals)<=1)
    test('orbit',sum(vals)/(len(vals)*total)==Q(1,4))

# A second calibrated law uses the vacuum with weight 1/2 and the two
# opposite rank defects with weight 1/4 each, after the mass tilt.
def moments(poly):
    pr = {b:sq(z)/norm(poly) for b,z in poly.items()}
    return [[sum(p*Q(4,3)**(k*sum(deg(b,i) for i in J if mask>>i&1))
                 for b,p in pr.items()) for k in (1,2)] for mask in range(16)]

a = moments(aux0)
laws = [(Q(1,4),3,moments(data[0][2])),(Q(1,4),12,moments(data[1][2])),
        (Q(1,2),0,moments(data[2][2]))]
for u,v in product(range(16),repeat=2):
    k = u.bit_count()+v.bit_count()
    L,R,B = Q(16,9)**k,Q(4,3)**k,Q(4,3)**u.bit_count()
    bound = R*(1+(B-1)/4)-1
    mean = cs = Q(0)
    for prob,forced,w in laws:
        ratio = R*Q(4,3)**(u&forced).bit_count()
        actual = w[u][1]*a[v][1]
        err2 = actual-2*w[u][0]*a[v][0]+1
        test('two lists',actual==ratio**2)
        test('coefficient',0<=err2*(L+1)<=(actual-1)*(L-1))
        mean += prob*ratio
        cs += prob*err2/(ratio+1)
    test('increment',0<=mean-1<=bound)
    test('absolute',cs*(mean+1)<=(L-1)/(L+1)*bound*(2+bound))
print(dict(counts))
print(sum(counts.values()),"independent exact checks passed")
```

```text
{'charge': 1, 'auxiliary': 2, 'circle': 6, 'vacuum': 6, 'homogeneous': 6, 'mass square': 48, 'contacts': 48, 'saturated': 96, 'variation': 24, 'sectors': 72, 'minor': 30, 'nonreal': 1, 'reflection': 1, 'orbit': 43, 'two lists': 768, 'coefficient': 768, 'increment': 256, 'absolute': 256}
2432 independent exact checks passed
```

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
