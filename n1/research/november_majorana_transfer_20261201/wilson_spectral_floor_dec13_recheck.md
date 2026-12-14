# Independent technical review of the lower Wilson count and fourth-order normalization

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at D06 and E07. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. R176 by Renko6626 and native ChatGPT Astra on [PR 303](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/pull/303). Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accept (1)–(4) and the fourth-order criterion. No correction required.** The lower estimate holds throughout the strict residual interval. The matching upper estimate uses the stated positive mass restriction. At the prescribed fourth-order cutoff, boundedness along a sequence is equivalent to a strictly positive lower limit of the mass.

I authored the upstream geometric transport argument and previously reviewed related Wilson results including the residual boxes, defect cost and clipped normalization. I checked the use of that transport on each fixed field, the rank and signed-measure comparisons for every real spin sign, the spectral lower bound and the small-cutoff integration independently of other reviews.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `468ccf41cf0011d40676fa10e60f9961fd9c7ca2` | `998f7fea85b571074288244cd20fdd0b819875b9` |
| Block exponential | `8e60b23bc7ae670ce62b65d2ff3da515c99ec6da` | `132943add24717c4a3b4fc5a57e647fbeb0e1baf` |
| Centered minors | `6105a6901c253298e4f5c42dfecce88ca8d6a68e` | `0360a4dece414057ae0d13b13fc8ab63e165e273` |
| Growing sources | `3952a74f954f151e4837978c42f21895d0cb029b` | `c320b247687d4df3dd9cb5be5c29038c6d30072b` |
| Two weight tails | `f6b8f26161a6a0f2b6d6054c963ff6708166dd13` | `8604ebf1fc820188fcf115815d3d29e191dd554e` |
| Growing singlets | `b74c74bfe33e1cd29530b0d6cdb8eaab3d6c9a32` | `a879aec810862f8beb2bff816695af93156b4531` |
| Site averages | `59023d8451184f595829c22223b24daf6785cd90` | `17733ff7da2c02842ce6a86daff24a64bcca4e22` |
| Quadratic local response | `388716e692eae4a639dc3d8383efad54656f5b0c` | `0440d74d9b6890e4de193323fe4c4c0cf09f1b04` |
| Clipped normalization and sole parent | `c60eead5e237f22f7139c51b9533da118f48428c` | `79fbd485ebdfaa59dfca550b00d61f9320df99e1` |
| Reviewed commit | `926e9de0b38e203b10f2c2a71a7fab7410de699a` | `a6895af8c7804834a1f04a5f577dd973edf58c9f` |
| Separate R176 revision | `4f2905c5e93940df2e8d74f299713e95af7d1d8f` | `92dc9c1403aeca4c2c95e7c3083b6affc1bfb5aa` |

The first ten revisions are consecutive from input main to the reviewed commit. Its only changes are the first two files in the next table. The first thirteen paths are relative to `n1/research/november_majorana_transfer_20261201`. The eleven prior Wilson files agree with the parent. All except clipped normalization also agree with input main. The last path is relative to the root of the separate R176 revision.

| File | Git blob | SHA-256 |
|---|---|---|
| `wilson_spectral_floor_dec13.md` | `a887189d6a062cdcc0adb9c6eff7cd6d8b9217c3` | `1825fe0e9dd9f3691e79099290dfca2228f05eaf0bce672f02958392af08e24b` |
| `check_wilson_spectral_floor_dec13.py` | `31e5f18f9c8b480e21ce6d4c50f3a69aca34b327` | `8b0d7fdb9a8a016185ba2e97e71094e1df05866ee25543a390c17d9143d258f8` |
| `wilson_clipped_normalization_dec13.md` | `3370f391f933d85249495974441cb82ff0a385e3` | `a8757dc00ef9c24b5c5d54b1cc63d168f594541d6dfc85dea48ae1754a909f85` |
| `wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |
| `wilson_diffuse_sources_dec13.md` | `3ad8274b4ac47574d13d6dd2ed699f9055a93571` | `a958a4eb91b8b7760edca19481c13e27e15e626e092a597974da6115a1ddcf53` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_inverse_moments_dec13.md` | `fda4b2906c2c1e2b73718868e30acaf7fb063b7d` | `b00c3a1a79accf1a3ca4d91cd4261cc879423c953f187ac8a2c1a852c77db41e` |
| `wilson_residual_boxes_dec13.md` | `ad298f044deb59396fd87f373906ca20657f378a` | `ccc117b787f07102a982d071be103fa5710ca28195a25601900eb5f10b99a723` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` | `47e7bdc58ebcf61a3a6599bc76364ea2263ae5894a9097bf7c39ffdba59d9a47` |
| `wilson_signed_shift_cost_dec13.md` | `6bbad4b0b3cc9d10d52c91b081ecd91097bc5a7a` | `a58c29ade26711dd0c08e2f489e5123074f851db525ff96ff77128e5da39b62b` |
| `wilson_smoothed_transport_dec13.md` | `56b8bcd110ac5a454d97577885003321cd1de5c7` | `a530b16688c4888d7f30e03d2bc1ee16480defb3a36015d674f03eb26fa419dd` |
| `wilson_iterated_transport_dec13.md` | `39a4a226476f115a47c27bcb87b40091df1b7578` | `46290ea66a9c1761d339e7b81055d0da873739583c43f50fe21b9609bbec81b2` |
| `n1/research/november_d06_rotation_recovery_20261203/sharp_clipping_uv176.md` | `a52295f277b8d37f842e59d9fc41aa47a681889d` | `9a374ff26c06eaaa214833f311aeb9618bd893b2b0ab5c10e898f3186bece154` |

KaTeX 0.16.21 parsed all 10 displayed and 135 inline manuscript expressions in strict mode.

## Spin transfer and (3)

At spin signs $\eta$ on periodic gauge links, keep the Wilson matrix $D=D_W^\eta(m)$ on $12V$ slots, $V=N^4$, the unitary charge matrix $C$, Wilson action $S_W$ and product Haar probability $dU$. With the original negative exponent,

$$
 d\mu_{\rm g}=e^{-S_W/g^2}dU,\qquad
 P_m=p_\eta=\frac{\operatorname{Pf}(-CD)}{\operatorname{Pf}(C)},\qquad
 Z_m=Z_\eta=\int p_\eta\,d\mu_{\rm g}.
$$

Unitary skew congruence duplicates every singular value. The $s_i$ count one representative per Majorana pair, hence $6V$ values including zeros. Keep $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval. At fixed $0<c<c'<2G_0+4I_W$ below the residual threshold and $-cg^2<m\le1/2592$, put $d=(c'-c)g^2$, $q=(\log\beta)/\sqrt\beta$ and $h=|m|+q$.

Let $\xi$ denote the thermal signs, spatially periodic and temporally antiperiodic. One seam changes two directed hops on $N^3$ edges with spin rank two and color dimension three. Its rank cost is at most $12N^3$. Intersect the right singular span through a threshold $s$ at signs $\eta$ with the kernel of the difference from the thermal matrix. At most $48N^3$ dimensions are lost. On this intersection the thermal operator norm is at most $s$, also at ties. Geometric transport (1) on its event $\mathcal A$ thus gives

$$
 2\#\{i:s_i\le s\}\le C V(s^4+q^4)+48N^3,\qquad
 \frac{N^3}{Vq^4}=\frac{\beta^2}{N(\log\beta)^4}\longrightarrow0 .
$$

Here and below $C$ in inequalities denotes a fixed bound. Taking $s=C_1t$ for any fixed $C_1>0$ gives the upper count in (1) for $t\ge h$. This argument on $\mathcal A$ requires no residual event.

Through the residual endpoint $m_1$, let $G$ be the event of no bad boxes. Residual boxes (2) allows every unit scalar seam phase on this same event. Residual inverse (1) with empty covering and zero perturbation gives $\|D^{-1}\|\le2/d$ along each seam arc on $G$. Above $m_1$ take $G$ to be the whole space and use $\operatorname{Re}D\ge m$ and $1/m_1\le2/d$ eventually. The angular derivative $\partial_\theta D$ has rank at most $12N^3$ and bounded norm. Therefore

$$
 \left|\partial_\theta\log|\det D|\right|
 =\left|\operatorname{Re}\operatorname{Tr}(D^{-1}\partial_\theta D)\right|
 \le 12N^3\|D^{-1}\|\|\partial_\theta D\| .
$$

Integrate over at most four arcs of length at most $\pi$ each. At the real endpoints $p_\eta^2=\det D$ and $p_\eta>0$ on $G$ by defect cost §2. Thus $e^{-CN^3\beta}\le p_\eta/p_\xi\le e^{CN^3\beta}$ there. No paired Pfaffian is required on the intermediate arcs.

Take the geometric exponent parameter sufficiently large. For $m\ge0$, inverse moments §2 gives thermal exceptional mass at most $e^{-c_2 Vq^2}$ on the full space. For $m<0$, diffuse sources §3 and inverse moments §4 apply the positive anchor at $M/\beta$ with fixed $M>4c$. The second moment of the absolute density is bounded by $C e^{C V(M/\beta)q^2}$, so Cauchy–Schwarz gives an exponentially small exceptional mass also on $G$. These estimates use the geometric value of $q$ from geometric transport §4.

With $\varepsilon=Ve^{-\kappa/g^4}$ from defect cost (2), for either real sign choice the original partition lies between $1-\varepsilon$ and $1+\varepsilon$ times its integral on $G$. The numerator and denominator comparisons therefore give

$$
 \begin{aligned}
 \frac{\int_{G\setminus\mathcal A}p_\eta\,d\mu_{\rm g}}{Z_\eta}
 &\le C\frac{1+\varepsilon}{1-\varepsilon}
      e^{2CN^3\beta-c_2 Vq^2},\\
 \frac{N^3\beta}{Vq^2}&=\frac{\beta^2}{N(\log\beta)^2}\longrightarrow0,\\
 \left|1-\frac{\int_{G\cap\mathcal A} p_\eta\,d\mu_{\rm g}}{Z_\eta}\right|
 &\le\frac{\varepsilon}{1-\varepsilon}+C e^{-c_3Vq^2}\longrightarrow0 .
 \end{aligned}
$$

This proves (3) uniformly. When $m\ge q$, accretivity gives $\|D^{-1}\|\le1/m$ on every field at every phase. The endpoint Pfaffians are positive there. Repeating the comparison with the full denominator and the thermal positive-mass bound gives (3) on all of $\mathcal A^c$.

## Fixed-field lower count and (4)

For $h\le t\le1/512$ the radius $R=\lfloor1/(16t)\rfloor$ satisfies

$$
 \frac1{32t}\le R\le\frac1{16t},\qquad R\ge32,\qquad
 4R+3\le\frac1{4q}+3\le\frac1q
$$

eventually. At a fixed displacement $z=x-y$ with $r=1+\operatorname{dist}(x,y)\le4R+3$, the final width in geometric transport §2 equals $r$. For the averaged color transport $Q_y(x)$ and ordered color transport $U(x,y)$, Jensen and the path-removal estimate before its (6) yield

$$
 \left(\frac1V\sum_{y\ {\rm sites}}
 \|Q_y(y+z)-U(y+z,y)\|_{\rm HS}^2\right)^{1/2}
 \le C\frac{r+r^2 q}{\sqrt\beta}\le\frac{2C}{\log\beta}.
$$

For the largest of the eight hop defects $b_y(x)$, its (5) at threshold one gives mean square at most $C(q^2+r^2q^2/\beta)\le C' q^2$. Both averages are translations of the same field on $\mathcal A$. This proves (4) with no change of measure.

With $e$ a unit spin-color vector, $\chi_R(z)=(1-|z|_\infty/R)_+$ the maximum-coordinate tent and $\psi_y(x)=R^{-2}\chi_R(x-y)Q_y(x)e$, the corresponding field with $U$ has squared norm at least

$$
 \frac{(2\lfloor R/2\rfloor+1)^4}{4R^4}\ge\frac14.
$$

Summing (4) over at most $(2R+1)^4$ displacements with factor $R^{-4}$ bounds the mean square norm of the difference by $C/(\log\beta)^2$. Thus the fraction with $\|\psi_y\|<1/4$ is at most $C'/(\log\beta)^2$. Removing centers within $R+2$ of a seam costs at most $C R/N\le C/(Nq)$ in fraction.

For the remaining centers the sum of the eight hopping projections equals four times the identity. Subtracting the field at the central site in each hop leaves the mass term and covariant differences bounded individually by $R^{-2}(R^{-1}+b_y(x))$, since $\|Q_y(x)\|\le1$. The image is supported on $|x-y|_\infty\le R$ because the tent is zero at $R$. Consequently

$$
 \frac1V\sum_{y\ {\rm retained\ centers}}\|D\psi_y\|^2
 \le C (m^2+R^{-2}+q^2)\le C't^2 .
$$

Markov's inequality at $4C't^2$ leaves at least $V/2$ centers satisfying both norm bounds for large $N$. Each greedy deletion removes at most $(4R+7)^4$ centers. The selected vectors and, separately, their images are pairwise orthogonal by disjoint support. Hence the same norm quotient bound holds for the entire span. Dividing its dimension by two for pairs gives, for a fixed $C_1$,

$$
 \#\{i:s_i\le C_1t\}\ge\frac{V}{4(4R+7)^4}\ge c_1 V t^4 .
$$

This also checks the terminal shell and the pair factor in (1).

## Scalar remainder and signed integration in (2)

For fixed integers $\ell\ge1$, $K\ge0$, set $p=\ell(K+1)$ and $0<u\le d/4$. Relative to the sharp product $M_u=\prod_{i\ {\rm pairs}}\max(s_i,u)$, R176 §2 and clipped normalization §4 give for the corrected product $G^{[K]}_{u,\ell}$

$$
 \begin{aligned}
 r(s)&=\frac{u^{2\ell}s^{2\ell}}{(u^{2\ell}+s^{2\ell})^2},\\
 \log\frac{G^{[K]}_{u,\ell}}{M_u}
 &=\frac1{2\ell}\sum_{i\ {\rm pairs}}
    \sum_{\substack{j\ge K+1\\{\rm Taylor\ orders}}}
        \frac{\binom{2j}{j}}{2j}r(s_i)^j .
 \end{aligned}
$$

For $s\ge u$, $(u/s)^{2\ell}/4\le r(s)\le(u/s)^{2\ell}$. The first term bounds the scalar tail below, and $(4r(s))^{K+1}\log(2)/(2\ell)$ bounds it above. Thus on $G$, where $s_i\ge d/2$ and $M_u=P_m$, the log excess is between fixed positive multiples of $u^{2p}\sum_{i\ {\rm pairs}}s_i^{-2p}$. On the whole space $G^{[K]}_{u,\ell}\ge M_u\ge |P_m|$.

Eventually $h<1/512$ uniformly by the mass cap. On $G\cap\mathcal A$, the stencil bound $s_i\le13$ gives $\sum_{i\ {\rm pairs}}s_i^{-2p}\ge6V/13^{2p}$. For $p>2$ use (1) at $t=h$ to obtain the stronger bound $c_1 V h^4(C_1h)^{-2p}$. For $p=2$,

$$
 \begin{aligned}
 \sum_{i\ {\rm pairs}}s_i^{-4}
 &=4\int_0^\infty s^{-5}\#\{i:s_i\le s\}\,ds\\
 &\ge\frac{4c_1V}{C_1^4}
        \int_{C_1h}^{C_1/512}\frac{ds}{s}
 =\frac{4c_1V}{C_1^4}\log\frac1{512h}.
 \end{aligned}
$$

Combining with the constant lower bound gives the factor $L_p(h)$ in (2), equal to $1$ for $p=1$, $1+\log(1/h)$ for $p=2$ and $h^{4-2p}$ for $p>2$. For the resulting lower exponent $a=c_{\ell,K} V u^{2p} L_p(h)$, integrate the nonnegative excess over $P_m$. The intersection has signed mass at least $1/2$ in partition units. Therefore

$$
 \frac{\int G^{[K]}_{u,\ell}\,d\mu_{\rm g}}{Z_m}
 =1+\frac{\int(G^{[K]}_{u,\ell}-P_m)\,d\mu_{\rm g}}{Z_m}
 \ge1+\frac{e^a-1}{2}\ge e^{a/2}.
$$

For $m\ge q$ one has $m\le h\le2m$, $s_i\ge m$ and $M_u=P_m>0$ everywhere since $d/4<q$ eventually. On $\mathcal A$ the upper bound for counts holds at every threshold $s\ge m$, including those below $C_1h$. Integration gives

$$
 \sum_{i\ {\rm pairs}}s_i^{-2p}
 \le 6V\,13^{-2p}+C_pV\int_m^{13}s^{3-2p}\,ds
 \le C'_p V L_p(h).
$$

The remainder on $\mathcal A^c$ has log excess at most $X=C V(u/m)^{2p}$. At $m=q$ and above, uniformly down to arbitrarily small $u$,

$$
 \frac{X}{V q^2}
 \le C\frac{(d/(4q))^{2p}}{q^2}
 \le C\frac{(c'-c)^2}{(\log\beta)^4}\longrightarrow0 .
$$

Apply the all-field version of (3) to the excess. Since $e^X-1\le X e^X$,

$$
 C e^{-c_3 Vq^2}(e^X-1)
 \le C' V u^{2p}q^{-2p} e^{-c_3Vq^2/2}
 \le C'' V u^{2p}.
$$

Using only the excess preserves the power of $u$. Adding this last bound to $\exp(C V u^{2p} L_p(h))$ and taking the logarithm proves (2) since $L_p(h)\ge1$.

## Fourth order

At $p=4$, $c_0N^{-1/2}\le u\le C_0N^{-1/2}$ with fixed positive endpoints implies $c_0^8\le Vu^8\le C_0^8$ and $u\le d/4$ eventually. The lower logarithmic bound is $c_{\ell,K}c_0^8 h^{-4}$. For $|m|\le q$ this is at least $c_{\ell,K}c_0^8\beta^2/(16(\log\beta)^4)$. Whenever $m\to0$, $h\to0$ and the ratio diverges. Since $m>-cg^2$, a sequence with zero lower limit has a subsequence converging to zero, which precludes boundedness. A strictly positive lower limit gives $m\ge q$ eventually, a uniform upper bound by (2) and uniform separation from one by its lower bound. An oscillating sequence can therefore be unbounded without tending to infinity. This criterion concerns the rationally corrected product. The sharp ratio tends to one by clipped normalization (1). No location of the physical Ward mass follows.

## Reproduction

Run from the repository root under Python 3.13.2.

```sh
set -e
rev=926e9de0b38e203b10f2c2a71a7fab7410de699a
sub=n1/research/november_majorana_transfer_20261201
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in wilson_spectral_floor_dec13.md check_wilson_spectral_floor_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_wilson_spectral_floor_dec13.py" | python3 -I -B -
```

```text
926e9de0b38e203b10f2c2a71a7fab7410de699a a6895af8c7804834a1f04a5f577dd973edf58c9f c60eead5e237f22f7139c51b9533da118f48428c
A n1/research/november_majorana_transfer_20261201/check_wilson_spectral_floor_dec13.py
A n1/research/november_majorana_transfer_20261201/wilson_spectral_floor_dec13.md
a887189d6a062cdcc0adb9c6eff7cd6d8b9217c3
1825fe0e9dd9f3691e79099290dfca2228f05eaf0bce672f02958392af08e24b  -
31e5f18f9c8b480e21ce6d4c50f3a69aca34b327
8b0d7fdb9a8a016185ba2e97e71094e1df05866ee25543a390c17d9143d258f8  -
Wilson spectral floor: 29116 exact checks passed
```

## Independent exact witness

Run the following block with `python3 -I -B -`. On the free torus of side two each momentum has twelve slots. For each of the 32 single-seam sign changes, the two allowed momenta in that axis have opposite cosines and sines. Their squared singular values are the squared Wilson scalar plus the sum of the squared sines. The derivative of their log determinant is checked both separately and after multiplying them. The bound uses the rank of the two seam hops.

For the free cutoff test the integer weight is $R\chi_R$. In the code, `S` sums its square, `A` its product with the positive lattice Laplacian, and `B` the squared Laplacian plus the squared centered first differences before division by two. Reflection cancels scalar-gradient terms and the spin Clifford relation fixes the squared gradient. The exact squared norm quotient is $m^2+m A/S+B/(4S)$. Direct enumeration also checks the shell grouping at small radii.

The last test uses synthetic quartic counts at dyadic endpoints, separately from the free Wilson calculation. With lowest value $2^{-r}$ and $V u^8=1$, the exact weighted fourth moment is

$$
 6\left[16^r+\frac{15}{16}
       \sum_{\substack{0\le j<r\\{\rm dyadic\ shells}}}16^j\right]
 =\frac{6(17\cdot16^r-1)}{16}.
$$

The witness checks the first omitted term and the upper Taylor bound at all three factorizations of $p=4$.

```python
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, prod

checks = Counter()
def check(tag, ok):
    if not ok:
        raise AssertionError((tag, checks))
    checks[tag] += 1

# Free 2^4 Wilson torus. A bit 0 is periodic and 1 is antiperiodic.
# Each momentum has 12 slots, or 6 Majorana pairs at real endpoints.
def spectrum(m, eta):
    sq = []
    for roots in product((-1,1), repeat=4):
        cos = [0 if a else b for a,b in zip(eta, roots)]
        sq.append((4+m-sum(cos))**2 + sum(eta))
    return sq

for m in (Q(1,8192), Q(1,4096), Q(1,2592)):
    ends = {e:spectrum(m,e) for e in product((0,1), repeat=4)}
    for e,L in ends.items():
        check("positive mass", min(L)>=m*m and max(L)<=13**2)
        check("paired vacuum", prod(x**3 for x in L)**2==prod(x**6 for x in L))
        for axis in range(4):
            if e[axis]:
                continue
            f = e[:axis]+(1,)+e[axis+1:]
            M = ends[f]
            for z in sorted(set(L+M)):
                jump = sum(x<=z for x in L)-sum(x<=z for x in M)
                check("rank at ties", 12*abs(jump)<=12*2**3)
            rest = e[:axis]+e[axis+1:]
            for t in (Q(0), Q(1,9), Q(1,3), Q(2,3), Q(1)):
                # Seam angle is 4 arctan(t), momentum half that angle.
                c,s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
                values = []
                trace = paired = Q(0)
                for roots in product((-1,1), repeat=3):
                    h = 4+m-sum(0 if a else b for a,b in zip(rest,roots))
                    x,y = (h-c)**2+s*s+sum(rest), (h+c)**2+s*s+sum(rest)
                    A,B = h*h+1+sum(rest), 2*h
                    check("seam product", x*y==A*A-B*B*c*c)
                    trace += 6*h*s*(1/x-1/y)
                    paired += 6*B**2*c*s/(A*A-B*B*c*c)
                    values.extend((x,y))
                check("complex gap", min(values)>=m*m)
                check("log derivative", trace==paired and abs(trace)<=12*2**3/m)
                if t in (0,1):
                    check("real endpoint", sorted(values)==sorted(L if t==0 else M))

# Exact free Wilson image of the cutoff. Each shell is divided by
# the number of axes attaining its maximum absolute coordinate.
for R in (2,3,7,16,31,32,33,64,101,257):
    S,A,B = R*R,8*R,64
    for r in range(1,R+1):
        for j in range(1,5):
            count = comb(4,j)*2**j*(2*r-1)**(4-j)
            w = R-r
            out,inside = max(w-1,0), w+int(j==1)
            lap = j*(2*w-out-inside)
            S += count*w*w
            A += count*w*lap
            B += count*(lap*lap+j*(out-inside)**2)
    check("cutoff norm", 15*S==R*R*(16*R**4+20*R**2-21))
    check("mass cross", A==8*R**2*(2*R**2-1))
    check("hop square", B==16*R*(4*R**3+4*R**2-2*R-1))
    # Independent pointwise enumeration for small radii.
    if R<=7:
        brute = [0,0,0]
        def w(z):
            return max(0,R-max(map(abs,z)))
        for z in product(range(-R,R+1), repeat=4):
            weight = w(z)
            lap = grad = 0
            for i in range(4):
                x,y = (w(z[:i]+(z[i]+a,)+z[i+1:]) for a in (-1,1))
                lap += 2*weight-x-y
                grad += (x-y)**2
            brute[0] += weight**2
            brute[1] += weight*lap
            brute[2] += lap*lap+grad
        check("direct stencil", brute==[S,A,B])
    if R>=32:
        t = Q(1,16*R)
        for m in (-t/3, Q(0), t/2, t):
            rayleigh = m*m+m*Q(A,S)+Q(B,4*S)
            check("variational", 0<=rayleigh<=Q(16,R**2)+t*t)

# A synthetic pair list with cumulative rank 6 V s^4 at every dyadic
# endpoint down to 2^(-r). This isolates the fourth-order power.
for J in (24,48,96):
    N,u = 2**(2*J), Q(1,2**J)
    V = N**4
    check("cutoff", V*u**8==1)
    for r in range(1,17):
        ranks = [6*V//16**j for j in range(r+1)]+[0]
        L = [(Q(1,2**j), ranks[j]-ranks[j+1]) for j in range(r+1)]
        check("all pairs", sum(n for x,n in L)==6*V)
        fourth = sum(n*(u/x)**8 for x,n in L)
        check("fourth moment", fourth==Q(6*(17*16**r-1),16))
        for ell,k in ((1,3),(2,1),(4,0)):
            lo = hi = Q(0)
            for x,n in L:
                y = (u/x)**(2*ell)
                a = y/(1+y)**2
                first = Q(comb(2*k+2,k+1),4*ell*(k+1))*a**(k+1)
                # Replace log(2) by its upper bound 1.
                upper = Q(1,2*ell)*(4*a)**(k+1)
                lo += n*first
                hi += n*upper
            check("Taylor bounds", Q(comb(2*k+2,k+1),4*ell*(k+1)*4**(k+1))*fourth
                  <=lo<=hi<=Q(4**(k+1),2*ell)*fourth)

print(dict(checks))
print("Independent exact checks", sum(checks.values()))
```

```text
{'positive mass': 48, 'paired vacuum': 48, 'rank at ties': 576, 'seam product': 3840, 'complex gap': 480, 'log derivative': 480, 'real endpoint': 192, 'cutoff norm': 10, 'mass cross': 10, 'hop square': 10, 'direct stencil': 3, 'variational': 20, 'cutoff': 3, 'all pairs': 48, 'fourth moment': 48, 'Taylor bounds': 144}
Independent exact checks 5960
```

The 29,116 submitted and 5,960 independent exact checks total 35,076. These finite calculations supplement the analytic review. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 13 December 2026, Los Angeles.
