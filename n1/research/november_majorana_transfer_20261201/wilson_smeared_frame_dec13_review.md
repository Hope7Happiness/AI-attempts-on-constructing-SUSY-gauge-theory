# Independent technical review of the Wilson commutator in the full spatial mass frame

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(3) and the two proposed inequalities (A), (B). No correction required.** The bound is for the full four-output magnetic current against the fractional gauge convolution. No lower bound on the current or moment hypothesis on the column is required.

The [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7687341324) supplies the real plane profiles, arbitrary positive mass frame, conditional state estimate and physical cap application. I used the supplied `work/github_7687341324.txt`, Git blob hash `2a8a984c36bd893b9eb711be7bfb473c1172e1ac`, SHA-256 `3d02099b050e8ed7067c74d1ee9928ffa27c0448dd4ee1411f70362e02e3266d`. The manuscript retains a spectral weight via an ordered square-root integral and improves both constants.

I authored geometric transport in the separate spectral count work and previously reviewed residual boxes, defect cost, clipped normalization, the lower Wilson count and the Wilson magnetic generator. I did not author this proof, either checker, or the open-PR inputs. The generator estimate is mentioned for context and is unnecessary here.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Magnetic generator | `809bbc5cbbbc1af93c608ebed1fb1e113a9a029f` | `5faad42e4759c792a637173a5cce3268e318317e` |
| Sole parent | `ceb5b247fc857c01f2f3edc3137481602a8cf5cd` | `3724b72c80c6c21be1ab08a439262e3c10d1b616` |
| Reviewed commit | `b6f53d7f70da7745a8c4bfb4b40d2348b3e2b5ad` | `23003bf6a80382e3055163eb39bf2c2437029495` |
| Separate #292 input | `1d6bffee514273087b97dde167bc66598b41695e` | `e180e9a7ddd78854983d57e1009ef7fae67ec4e5` |
| Color contraction origin | `d43738025b4c6b7a4e8691e8e89e557bfacc2a07` | `fec014d087a16772f54a4d26b8ac44ed327de93b` |

The first four revisions are consecutive. The reviewed commit adds only the first two files below. The rest of this table agrees with the parent, and the last three files agree with main. Paths are relative to `n1/research/november_majorana_transfer_20261201`.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_smeared_frame_dec13.md` | `40e532d1c6ea0543e3f5e2446b7112d9a0d274a8` | `9304280e2733b93ebc49fd7afb6a1ca600c0e3cc196b732794bb6e113baac869` |
| `check_wilson_smeared_frame_dec13.py` | `2f44864ae99e8c310983751ed40180d39f2ab04d` | `9f6a763ad4c4c8939830f80f43869d370facbd3214e724b7d5bf7366b12db73d` |
| `wilson_magnetic_generator_dec13.md` | `7f7f715d36921086cab865a35b4e9a3a9ba06564` | `16660338db07d16e9d5ed82c1a7523087a39b03ddaaece5bed7de408faa434a0` |
| `wilson_magnetic_increments_dec13.md` | `14c7ed6b8ddf66afadb2d476a6e7b4217265e180` | `883a42c6debde4cc697a197a5a344fb18415540238dcca14b9d46f621921b2c5` |
| `wilson_kinetic_cut_dec13.md` | `6f98eefc66519ada12048b3d934343d7c0b5b9ad` | `8ec8bed35d2c79be5de3ae2dc938e58074f8d5ad982ff623170b42e39175aaa9` |
| `../joint65_20261211/electric_thermal_law_dec12.md` | `8c04257a1db4009561a18ff25846855a63fec957` | `8e6ec789d17c67d5eb7ca37ac74b2628d54c3fe3085484c85a077cf7b3b888a7` |

The next four files are from the separate #292 input. The original color contraction agrees with its origin. ChatGPT GPT-6 Astra Pro `/root/transverse_physical_bound` authored the color contraction, `/root/analytic_bridge` the fractional kernel with the stated root contribution and `/root/majorana` its independent review. I used their stated corrected Hartman theorem as an external input and checked the normalization and deductions from it. I did not retrieve the primary paper anew.

| File | Git blob | SHA-256 |
|---|---|---|
| `../november_b08_ward_sign_20261202/transport_leakage_20261202/original_color_fermion_contraction.md` | `c7583abcece761d8ac4a7362f31b2bc2f6291110` | `226f6ca9a31659eb3891e6687a90533d20a8b1cfb9d949120a152eb841a33846` |
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity.md` | `91b5a7e008fc63cd0d0cbdae7dd5449514e36c9f` | `a416a4f50c3dde072c1c2ff939c654ad071b836e8a065123303b16997fceae91` |
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/full_wilson_fractional_positivity_review.md` | `2be88171ffdab7bd25be0f6ab0be8e2204c2095e` | `01fd9ef231dd0a6ee4a37e9780b10b0fb15b8da8d10c1a4842e5268927311030` |
| `../november_b08_ward_sign_20261202/analytic_continuation_20261205/check_full_wilson_fractional_positivity.py` | `219f902ff87f45060d05e2a0595607f8868223e0` | `fa30b49579674cfa6af359c907622fa20bb2d0a4d66cd2c2cd5f233668787631` |

All manuscript pins match. KaTeX 0.16.21 parsed 8 displayed and 58 inline manuscript expressions in strict mode.

## Kernel, current and conditional moments

On the periodic $N^3$ slice, $N\ge36$, retain $Q=K/\lambda_0^{3N^3}$ with $\lambda_0=2e^{-\beta}I_1(\beta)/\beta$ for the original gauge convolution $K$. In #292 (2) the clock law $W$ has Laplace transform $I_\mu(\beta)/I_0(\beta)$ at argument $\mu^2$ and is infinitely divisible. For $s\ge0$ its convolution power tilted by $(I_0/I_1)^s e^{-r}$ is a probability by $\mu=1$. At spin $j$ the Haar heat kernel at time $4r$ contributes $e^{-4rj(j+1)}$. The tilted integral is exactly $(I_{2j+1}/I_1)^s$ since $1+4j(j+1)=(2j+1)^2$. This gives all link powers including the identity at zero. Independent clocks give the full product. It is symmetric for product Haar probability and preserves constants. In either orientation the conditional means on fundamental and adjoint matrices multiply by $h=(I_2/I_1)^s$ and $u=(I_3/I_1)^s$.

For $m>-1$, $\lambda=1+m$, the six orthogonal hops give $\lambda1\le B_m\le(\lambda+6)1$. The color contraction at its original special mass extends algebraically. In its (2) the annihilation exponential in $L$ commutes with $c$. The number factor in $L^{-1}cL$ gives $B_m^{-1/2}c$ and the other order supplies the paired creator. This uses positivity of $B_m$ and both orders only. For each deterministic real site profile $f_{ij}$ first form $v_{ij}=f_{ij}F_{ij}$ from the real clover and then apply $B_m^{-1/2}$ to the whole site–color vector. Passing $f_{ij}$ through that matrix could change the result.

The spin blocks $i\sigma_l$ for the spatial planes obey $(i\sigma_l)\epsilon=\epsilon\overline{i\sigma_l}$ in the source frame with Pauli matrices $\sigma_l$ and antisymmetric spin pairing $\epsilon$. The two creator outputs therefore pair with the two annihilation outputs. In their summed square the canonical anticommutators and $\operatorname{tr}_2(\sigma_l\sigma_r)=2\delta_{lr}$ in this orthonormal spin frame give twice the sum of the three real coefficient squares times the Fock identity. This also holds for the difference of lists at two gauge fields. All $6N^3$ modes and all spectator components are included. For $B=B_m(U)$, $F_2$ the sum of squared profiles over sites and planes, and any kinematic column $\psi$,

$$
 C_f(\psi)=2\int dU\,\|\psi(U)\|^2
  \sum_{i<j\ \mathrm{planes}}\langle v_{ij},B^{-1}v_{ij}\rangle
 \le \frac{8 F_2}{\lambda}\|\psi\|^2 .
$$

Each real clover is one half the oriented sum of four imaginary quaternion vectors of norm at most one. At fixed $U$, a leaf has mean $h^4$ times its original quaternion, so its imaginary variance is at most $1-h^8$. Opposite leaves share no link. Condition on the single common link of neighboring leaves. The other six links are independent. Each conditional mean is $h^3$ times an isometry of the common quaternion, followed by imaginary projection. With common-link variance $1-h^2$, the absolute centered covariance is bounded by $h^6(1-h^2)$. The four unordered neighboring pairs contribute in both orders. Adding the squared bias gives the per-clover cost

$$
 \tfrac14[4(1-h^8)+8h^6(1-h^2)]+4(1-h^4)^2=D(h).
$$

For $B'=B_m(V)$ and $V$ conditional on $U$, each incident adjoint hop on a fixed input vector has variance $1-u^2$ times its squared norm. Six independent incident links at one site, squared coefficient $1/4$ and six appearances per input after summing sites give, for every $w$ fixed at $U$,

$$
 \begin{aligned}
 \mathbb E_{V|U}(B'-B)w&=(1-u)((\lambda+3)1-B)w,\\
 \mathbb E_{V|U}\|(B'-B)w\|^2
 &=\tfrac32(1-u^2)\|w\|^2+(1-u)^2\|((\lambda+3)1-B)w\|^2
 =\langle w,\kappa(B)w\rangle .
 \end{aligned}
$$

No cross-site independence or independence of mass frame and curvature was assumed.

## Ordered integral and the state estimate

For $S=\sqrt B$, $S'=\sqrt{B'}$,

$$
 S'(S'-S)+(S'-S)S=B'-B,\qquad
 S'^{-1}-S^{-1}=-S'^{-1}(S'-S)S^{-1}.
$$

Integrate the negative derivative of $e^{-tS'}(S'-S)e^{-tS}$ on $[0,\infty)$. The endpoint at infinity vanishes by $\lambda>0$. In the resulting inverse difference, $\|S'^{-1}e^{-tS'}\|\le\lambda^{-1/2}e^{-t\sqrt\lambda}$. Apply the conditional moment to $e^{-tS}S^{-1}v$ for $v$ fixed at $U$. Minkowski and Cauchy give

$$
 \begin{aligned}
 \mathbb E_{V|U}\|(S'^{-1}-S^{-1})v\|^2
 &\le\frac1\lambda\int_0^\infty e^{-2t\sqrt\lambda}\,dt
  \int_0^\infty\langle v,\kappa(B)e^{-2tS}B^{-1}v\rangle\,dt\\
 &=\frac{\langle v,\kappa(B)B^{-3/2}v\rangle}{4\lambda^{3/2}} .
 \end{aligned}
$$

Only functions of the same $B$ were commuted. This proves (2).

The kernel commutator acts on $\psi(V)$ by the row at $V$ minus that at $U$. Apply Jensen at $U$ and reverse the transition by Haar symmetry. The resulting integral has weight $\|\psi(U)\|^2$ after the canonical square. Its other factor is twice the conditional expectation of the sum over planes of

$$
 \|(S'^{-1}-S^{-1})v_{ij}(U)+S'^{-1}(v_{ij}(V)-v_{ij}(U))\|^2 .
$$

Minkowski in the combined gauge, transition and plane norm gives precisely the first line of (1) with coefficients $1/(2\lambda^{3/2})$ and $2D(h)/\lambda$ inside the radicals. For $\lambda\le z\le\lambda+6$ one has $|\lambda+3-z|\le3$, hence $\kappa(z)z^{-3/2}\le\kappa(\lambda)\lambda^{-1/2}z^{-1}$. By the factor two in $C_f$ the first term is at most $\sqrt{\kappa(\lambda)C_f(\psi)}/(2\lambda)$. This completes (1) without dividing by $C_f$. All norms and estimates are finite at fixed volume.

## Comparison and constants

With $\alpha=1-u$ and $\zeta=1-h^4$,

$$
 \kappa(\lambda)=3\alpha+\tfrac{15}2\alpha^2\le\tfrac{21}2\alpha,
 \qquad 5\zeta-D(h)=h^4(1-h^2)(3+h^2)\ge0.
$$

Thus $21/8<72/\pi^2$ by $\pi<22/7$ and $10<16$, proving (A). The absolute estimate uses $8F_2/\lambda$ and has squared constants $21<36$ and $10<16$, proving (B) as well.

For the adjacent Bessel ratio $I_{\nu+1}/I_\nu$ at $\beta>0$, the upper bound from the kinetic cut follows also by its differential equation in the electric thermal law (11). It starts below the increasing positive root $b_{\nu+1/2}$ of the stationary quadratic by the power series at zero, and has derivative zero at an equality, precluding a first crossing. Here $b_c=\exp[-\operatorname{arsinh}(c/\beta)]$. The recurrence gives

$$
 \frac{I_\nu}{I_{\nu+1}}
 =\frac{2(\nu+1)}{\beta}+\frac{I_{\nu+2}}{I_{\nu+1}}
 <\frac{2(\nu+1)}{\beta}+b_{\nu+1}=\frac1{b_{\nu+1}} .
$$

Orders $1,2$ yield $-\log u\le5s/\beta$ and $\zeta\le-4\log h\le8s/\beta$. Further,

$$
 6(\alpha+\alpha^2/2+\alpha^3/3)-\kappa(\lambda)
 =\alpha(3-9\alpha/2+2\alpha^2)\ge\alpha/2.
$$

The positive logarithmic series gives $\kappa(\lambda)\le-6\log u\le30s/\beta$. In (1) the two squared costs after removing $F_2\|\psi\|^2$ are bounded by $60s/(\lambda^3\beta)$ and $80s/(\lambda\beta)$. At $|m|\le1/2592$ the sum of the radicals squared thus has coefficient bounded by

$$
 120(1000/999)^3+160(1000/999)<288 .
$$

This proves (3). The common profile gives $F_2=3\|f\|_2^2$ and coefficient $864<1900$. At $s=0$ all changes vanish. The estimate transports no insertion through the full interacting density, proves no electric comparison, fixes no lower Ward sign and leaves the tuning problem open.

## Reproduction

Run at the repository root under Python 3.13.2 with SymPy 1.14.0. The first checker is the submission and the second is the separately credited fractional positivity checker at #292.

```sh
rev=b6f53d7f70da7745a8c4bfb4b40d2348b3e2b5ad
sub=n1/research/november_majorana_transfer_20261201
up=1d6bffee514273087b97dde167bc66598b41695e
connection=n1/research/november_b08_ward_sign_20261202/analytic_continuation_20261205
git show -s --format='%H %T %P' "$rev^" "$rev" "$up"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_smeared_frame_dec13.md check_wilson_smeared_frame_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_smeared_frame_dec13.py" | python3 -I -B -
git show "$up:$connection/check_full_wilson_fractional_positivity.py" | python3 -I -B -
```

```text
ceb5b247fc857c01f2f3edc3137481602a8cf5cd 3724b72c80c6c21be1ab08a439262e3c10d1b616 809bbc5cbbbc1af93c608ebed1fb1e113a9a029f
b6f53d7f70da7745a8c4bfb4b40d2348b3e2b5ad 23003bf6a80382e3055163eb39bf2c2437029495 ceb5b247fc857c01f2f3edc3137481602a8cf5cd
1d6bffee514273087b97dde167bc66598b41695e e180e9a7ddd78854983d57e1009ef7fae67ec4e5 8ff5abb41825ee199be224b8b0b541cc8d616796 bef3e2e6c60877b50d06715295cd48a310445365
A n1/research/november_majorana_transfer_20261201/check_wilson_smeared_frame_dec13.py
A n1/research/november_majorana_transfer_20261201/wilson_smeared_frame_dec13.md
40e532d1c6ea0543e3f5e2446b7112d9a0d274a8
9304280e2733b93ebc49fd7afb6a1ca600c0e3cc196b732794bb6e113baac869  -
2f44864ae99e8c310983751ed40180d39f2ab04d
9f6a763ad4c4c8939830f80f43869d370facbd3214e724b7d5bf7366b12db73d  -
{'variance': 1025, 'difference': 1025, 'frame': 1025, 'log cost': 1025, 'spectrum': 7175, 'physical cap': 1, 'relative coefficient': 1, 'Sylvester': 36, 'inverse order': 36, 'integrated square': 12, 'Cauchy': 12, 'commuting integral': 192}
Wilson smeared frame: 11565 exact checks passed
{
  "status": "passed",
  "total_exact_assertions": 79,
  "groups": {
    "adjoint_bessel_index": 1,
    "all_four_clover_leaves": 1,
    "all_full_fock_canonical_anticommutators": 36,
    "all_six_hops_and_all_three_planes": 1,
    "complete_curvature_increment": 1,
    "complete_curvature_log_bound": 1,
    "complete_four_output_coefficient_difference": 4,
    "complete_mass_frame_increment": 1,
    "complete_mass_frame_log_bound": 1,
    "complete_original_car_square": 3,
    "complete_reversed_car_square": 3,
    "complete_three_color_leaf_inequality": 1,
    "dropped_creator_block_rejected": 1,
    "entire_fock_space_and_all_outputs_retained": 12,
    "exact_casimir_and_heat_clock": 1,
    "exact_rational_commutator_majorant": 1,
    "exact_transition_chord_expectation": 1,
    "four_link_fundamental_log_increment": 1,
    "full_adjoint_log_increment": 1,
    "full_car_commutator_square": 1,
    "full_quaternion_chord_identity": 1,
    "full_resolvent_integral": 1,
    "full_six_hop_supremum_resolvent": 1,
    "fundamental_bessel_index": 1,
    "rational_root_upper_bound": 1,
    "stated_full_product_commutator": 1
  },
  "scope": "exact clock, quaternion, six-hop, full 64-state four-output CAR and coefficient identities; infinite divisibility is the corrected cited primary theorem; no interacting gauge integral"
}
```

My independent diagnostic below uses finite rational models. The first uses the eight quaternion units with a mixture of a point mass and the uniform law on each link. This permits direct evaluation of six independent hops and integration of four shared radial links and eight outer links of a clover. The second uses two independent signs with transition means $u$ times the initial signs and uniform stationary probability. It chooses noncommuting four-dimensional mass frames with exact positive square roots and distinct squared radii. The code verifies the bias and full conditional second moment of $B'-B$ against the stated $\kappa(B)$. It checks (2) as a matrix inequality with the stricter denominator $4\lambda(71/100)$ since $\sqrt\lambda<71/100$. For positive margins it checks all leading principal minors and at the identity transition it tests the zero matrix.

The second model then takes $u=h^4$ and explicit real coefficient lists satisfying the required curvature cost. I evaluate the actual commutator using two complex spectator columns, all 256 occupations of eight modes and all four spin outputs. Ordered bit signs implement the canonical anticommutation relations. A common integer scaling cancels in the squared norms and the uniform average is multiplied throughout by four. The squared comparison $z\le(\sqrt a+\sqrt b)^2$ for nonnegative inputs is checked by $z\le a+b$ or $(z-a-b)^2\le4ab$. The zero-current case has nonzero commutator at three transition parameters, testing the necessity of a second term for these data. The finite laws test the moment and operator calculations. They do not simulate the original Wilson ensemble or establish the infinite-spectrum theorem.

```python
from collections import Counter
from itertools import product
from math import prod,lcm
from sympy import Matrix,diag,eye,zeros,kronecker_product,Rational as R
hits=Counter()
def check(key,value):
    if not value: raise AssertionError((key,hits))
    hits[key]+=1
def vecsq(A):
    return sum(v*v for v in A)
def directsum(z,a,b):
    return z<=a+b or (z-a-b)**2<=4*a*b
def cost(h):
    return 1-h**8+2*h**6*(1-h**2)+4*(1-h**4)**2

# The eight quaternion units use signed integers 1,...,4.
units=(-4,-3,-2,-1,1,2,3,4)
def mul(a,b):
    table=((1,2,3,4),(2,-1,4,-3),(3,-4,-1,2),(4,3,-2,-1))
    return (1 if a*b>0 else -1)*table[abs(a)-1][abs(b)-1]
def inv(a):
    return a if abs(a)==1 else -a
def imag(a):
    return tuple((a==j)-(a==-j) for j in (2,3,4))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def adj(a,w):
    return tuple((1 if mul(mul(a,j),inv(a))==j else -1)*x
                 for j,x in zip((2,3,4),w))
for a,b,c in product(units,repeat=3):
    check("quaternion",mul(mul(a,b),c)==mul(a,mul(b,c)))
for k in (0,2,5,7,8):
    h=R(k,8)
    def weights(a):
        return {b:(8*k if a==b else 0)+8-k for b in units}
    hops=(2,-3,-4,-1,3,4)
    vectors=[(i+1,2*i-3,5-i) for i in range(6)]
    original=tuple(map(sum,zip(*(adj(a,v) for a,v in zip(hops,vectors)))))
    law=Counter({(0,0,0):1})
    for a,v in zip(hops,vectors):
        nextlaw=Counter()
        for x,n in law.items():
            for g,p in weights(a).items():
                nextlaw[tuple(r+s for r,s in zip(x,adj(g,v)))]+=n*p
        law=+nextlaw
    check("six-link mass",sum(law.values())==64**6)
    check("six-link moment",R(sum(n*vecsq([r-s for r,s in zip(x,original)])
          for x,n in law.items()),4*64**6)==
          ((1-h*h)*sum(map(vecsq,vectors))+(1-h)**2*vecsq(original))/4)
    # Four radial links. Each outer ordered pair is integrated exactly.
    radial=(2,3,-4,1)
    outer=((3,-4),(-1,-2),(4,3),(-3,2))
    edge=[mul(*pair) for pair in outer]
    for (a,b),c in zip(outer,edge):
        law=Counter()
        for l,r in product(units,repeat=2):
            law[mul(l,r)]+=weights(a)[l]*weights(b)[r]
        for g in units:
            check("outer links",R(law[g],64**2)==h*h*int(c==g)+(1-h*h)/8)
    def leaves(t):
        return [imag(mul(mul(t[i],edge[i]),inv(t[(i+1)%4]))) for i in range(4)]
    clover=tuple(map(sum,zip(*leaves(radial))))
    joint=Counter()
    for t in product(units,repeat=4):
        n=prod(weights(a)[b] for a,b in zip(radial,t))
        if not n:continue
        w=leaves(t)
        for i in range(4):
            for j in range(i,4):
                joint[i,j]+=n*dot(w[i],w[j])
            for j in range(3):
                joint[i,j+4]+=n*w[i][j]
    w0=leaves(radial)
    variance=0
    for i in range(4):
        for j in range(3):
            check("mean leaf",h*h*joint[i,j+4]/64**4==h**4*w0[i][j])
        for j in range(i,4):
            c=h**(2 if i==j else 4)*joint[i,j]/64**4-h**8*dot(w0[i],w0[j])
            if i==j:
                c+=3*(1-h*h)/4
                check("leaf diagonal",0<=c<=1-h**8)
            elif j-i==2:
                check("opposite",c==0)
            else:
                check("adjacent",abs(c)<=h**6*(1-h*h))
            variance+=(1 if i==j else 2)*c
    check("clover",0<=(variance+(1-h**4)**2*vecsq(clover))/4<=cost(h))

# Four states, two independent signs. Matrix square roots are exact.
I=eye(4)
Z=diag(1,-1)
X=Matrix([[0,1],[1,0]])
G=[kronecker_product(Z,eye(2)),kronecker_product(X,Z),kronecker_product(X,X)]
states=list(product((-1,1),repeat=2))
L=R(450123389,128610900)
lam=L-3
check("root upper",0<lam<R(71,100)**2)
Y=[];S=[];B=[];T=[]
for a,b in states:
    w=(31444,185,58) if a==b else (130,361,40327)
    c=R(61,33) if a==b else R(11,6)
    y=sum((a*r*g for r,g in zip(w,G)),zeros(4))/29525
    Y.append(y)
    S.append(c*I-y/(2*c))
    B.append(L*I-y)
    T.append(S[-1].inv())
    check("spectrum",y*y==(y*y)[0,0]*I and (y*y)[0,0]<9)
    check("positive root",S[-1]**2==B[-1] and 4*c**4>(y*y)[0,0])
check("noncommuting",B[0]*B[1]!=B[1]*B[0])
check("distinct radii",Y[0]**2!=Y[1]**2)
A=range(4)
def kernel(u):
    return Matrix(4,4,lambda i,j:prod((1+u*a*b)/2 for a,b in zip(states[i],states[j])))
def kap(i,u):
    return 3*(1-u*u)*I/2+(1-u)**2*Y[i]**2
for k in range(17):
    u=R(k,16)
    P=kernel(u)
    check("reversible",P==P.T and min(P)>=0 and P*Matrix.ones(4,1)==Matrix.ones(4,1))
    for i in A:
        K=kap(i,u)
        check("bias",sum((P[i,j]*(B[j]-B[i]) for j in A),zeros(4))==(1-u)*Y[i])
        check("conditional kappa",sum((P[i,j]*(B[j]-B[i])**2
              for j in A),zeros(4))==K)
        diff=sum((P[i,j]*(T[j]-T[i])**2 for j in A),zeros(4))
        margin=K*T[i]**3/(4*lam*R(71,100))-diff
        check("conditional spectral",margin==margin.T and
              (all(margin[:r,:r].det()>0 for r in range(1,5)) if k<16 else margin==zeros(4)))
        for j in A:
            J=S[j]-S[i]
            check("ordered",S[j]*J+J*S[i]==B[j]-B[i] and T[j]-T[i]==-T[j]*J*T[i])

# Two spectator columns, 8 fermion modes, 256 occupations, four spin outputs.
# Integer pairs store real and imaginary parts after a common scaling.
def column(i,style):
    if style==1 and i!=0:return {}
    factors=((i+1)**2,1,1)[style]
    seed=(i,0,0)[style]
    return {(sector,n): (factors*((n+3*sector+seed)%7-3),
                         factors*((3*n+sector-2*seed)%11-5))
            for sector in range(2) for n in range(256)}
def norm(v):
    return sum(r*r+s*s for r,s in v.values())
def apply(m,v):
    out={}
    for i in A:
        x,y,z=(int(a) for a in m[i,:])
        rows=((( -y,-x),(0,z)),((0,z),(-y,x)),
              ((0,z),(y,x)),((-y,x),(0,-z)))
        for j,row in enumerate(rows):
            for spin,(r,s) in enumerate(row):
                if r==s==0:continue
                bit=1<<(2*i+spin)
                for (sector,n),(a,b) in v.items():
                    if bool(n&bit)!=(j>=2):continue
                    sign=(-1)**((n&(bit-1)).bit_count())
                    key=(j,sector,n^bit)
                    p,q=out.get(key,(0,0))
                    out[key]=(p+sign*(r*a-s*b),q+sign*(r*b+s*a))
    return out
def sub(a,b):
    return {i:tuple(x-y for x,y in zip(a.get(i,(0,0)),b.get(i,(0,0))))
            for i in a.keys()|b.keys()}
def blend(v,p):
    out={}
    for z,w in zip(v,p):
        for i,(a,b) in z.items():
            r,s=out.get(i,(0,0))
            out[i]=(r+w*a,s+w*b)
    return out
def curv(a,b):
    return Matrix([[a-b,b,a],[2*a,-a-b,2*b],[2*b,a+b,b-a],
                   [a+b,-2*a,2*b]])/2
profiles=[Matrix.ones(4,3), Matrix([[0,-1,2],[1,3,0],[1,2,-1],[1,0,0]]),
          Matrix(4,3,[1]+[0]*11),zeros(4,3)]
for f in profiles:
    F2=vecsq(f)
    v=[curv(a,b).multiply_elementwise(f) for a,b in states]
    raw=[T[i]*v[i] for i in A]
    D=lcm(*(int(a.q) for m in raw for a in m))
    m=[D*z for z in raw]
    check("integer frame",all(a.q==1 for w in m for a in w))
    for style in range(3):
        col=[column(i,style) for i in A]
        signal=[apply(m[i],col[i]) for i in A]
        response=[[apply(m[i],col[j]) for j in A] for i in A]
        prob=list(map(norm,col))
        Z=sum(prob)
        C=R(sum(map(norm,signal)),D*D)
        check("current",C==2*sum(prob[i]*vecsq(raw[i]) for i in A)<=8*F2*Z/lam)
        for i,j in product(A,repeat=2):
            check("complete CAR",norm(sub(signal[j],response[i][j]))==
                  2*prob[j]*vecsq(m[j]-m[i]))
        for h in map(R,(0,R(1,2),R(4,5),1)):
            u=h**4
            P=kernel(u)
            d=lcm(*(int(a.q) for a in P))
            comm=0
            for i in A:
                row=[int(d*p) for p in P[i,:]]
                left=blend(signal,row)
                right=apply(m[i],blend(col,row))
                comm+=norm(sub(left,right))
                check("linearity",norm(sub(right,blend(response[i],row)))==0)
                check("curvature",sum(P[i,j]*vecsq(v[i]-v[j]) for j in A)<=cost(h)*F2)
            comm=R(comm,(D*d)**2)
            jensen=sum(2*P[i,j]*prob[i]*vecsq(raw[i]-raw[j]) for i,j in product(A,repeat=2))
            check("Jensen",comm<=jensen)
            spec=sum(prob[i]*(v[i].T*kap(i,u)*T[i]**3*v[i]).trace() for i in A)
            kmax=3*(1-u*u)/2+9*(1-u)**2
            check("spectral weight",4*lam*spec**2<=(kmax*C)**2)
            cost1=spec/(2*lam*R(71,100))
            cost2=2*cost(h)*F2*Z/lam
            check("spectral commutator",directsum(jensen,cost1,cost2))
            check("state relative",directsum(comm,kmax*C/(4*lam**2),cost2))
            check("absolute",directsum(comm,21*(1-u)*F2*Z/lam**3,10*(1-h**4)*F2*Z/lam))
            if f==profiles[2] and style==1 and h<1:
                check("zero current",C==0 and comm>0 and jensen>0)
            if h==1:check("identity",comm==jensen==0)
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'quaternion': 512, 'six-link mass': 5, 'six-link moment': 5, 'outer links': 160, 'mean leaf': 60, 'leaf diagonal': 20, 'adjacent': 20, 'opposite': 10, 'clover': 5, 'root upper': 1, 'spectrum': 4, 'positive root': 4, 'noncommuting': 1, 'distinct radii': 1, 'reversible': 17, 'bias': 68, 'conditional kappa': 68, 'conditional spectral': 68, 'ordered': 272, 'integer frame': 4, 'current': 12, 'complete CAR': 192, 'linearity': 192, 'curvature': 192, 'Jensen': 48, 'spectral weight': 48, 'spectral commutator': 48, 'state relative': 48, 'absolute': 48, 'identity': 12, 'zero current': 3}
Independent exact checks 2148
```

The 11,565 submitted and 2,148 independent exact checks total 13,713. The separate #292 replay adds 79, giving 13,792 altogether. No external human review, formal verification, new acceptance credit or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
