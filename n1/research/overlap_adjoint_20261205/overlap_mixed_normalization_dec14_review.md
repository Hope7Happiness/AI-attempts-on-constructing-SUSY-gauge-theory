# Independent technical review of the mixed overlap normalization and exceptional counts

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 14 December 2026, Los Angeles.

**Accepted (1)–(4), the fixed-power criterion and the penultimate factorial test. No correction required.** At $s=x\rho u^R$ the difference of norms tends to zero without a bound on the pure terminal scalar. At that same scale the estimate for the norm of the difference retains $T$. The unconditional estimate in (2) uses the single integrated adjustment by $1/T$.

The [proposal by Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7690752824) used $2w^2=x\rho u^{2R}$ and bounded terminal weights, with $s=w^2$. I read `work/github_7690752824.txt`, Git blob hash `2c1221913cffb478f7fb65abb7744837b1d4be31`, SHA-256 `5bde68fff37b56f7fd03ec7f7e7b9b10c6ef00f4fed0d045214712f6f03ab640`. The reviewed proof uses the terminal contact divisor at arbitrary finite pair weights. Its two norm estimates and count criterion distinguish the stronger scales.

I authored neither reviewed file. I reviewed the complex contact, fine increment, contact by degree, short product, inclusive marks, joint high restoration, ordered pressure, relative high restoration, scalar difference, weighted and degree phases, complex high modes and saturated rows. I contributed geometric transport in separate spectral count work. I checked the use of degree tail (4) directly, taking volume rank (1) and the calibrated sea as inputs.

## Immutable inputs

I read Git objects directly. The first two files are the only changes. The other files agree with the sole parent. From mass-mark covariance onward they agree with input main as well. The branch from the fine increment input to the reviewed revision follows first parents. Input main is the second parent of the merge. Paths are relative to `n1/research/overlap_adjoint_20261205`.

| Revision | Commit | Tree |
|---|---|---|
| Proposal input | `f073dbaf3f3caefe03f11efa0e5420c6e93fbf92` | `5d066e7dceb3146381c68422f3ec23013ee2b049` |
| Input main | `9d74ccd8ed857ceb10cf2a97927e9bdda8ffa3e4` | `10a9fbc44ccdf0b23ff48359c6f7141cd17d6178` |
| Fine increment input | `931973c526b68b15ff9ca0e1f7536ecf4df09fd9` | `b50765abce4de9d770e7cbf04ee21d599e214fc4` |
| Fine increment | `ef016e430b278165b5e8728e5337ad09b5d41ee4` | `991191e239f2ff9e53db455d5df1f5053be17fb4` |
| Contact by degree | `5b001933c2d8b148a7710ea98241adc4e6c30eca` | `ba38972e2d6b77581ccb0c5a8445a99a07eaecbb` |
| Degree tail | `8fdfd58be0fbfba17887df02a8249949cffa7c36` | `f697e01cdf16f7dad65a8ef38f60e397b2a089f8` |
| Merge of main | `ebabeb0d26f98fb00ba5fa1c2f5b1176ca93e32d` | `d775df1f84969f4f936f13bec601acea1873fc6c` |
| Complex contact and sole parent | `128ecc580e88922087ada48908bda3bcd23b68c1` | `ab604f22df12c5a83602454edb7dbd5cf70497f4` |
| Reviewed commit | `32a76aa5222c8cfb0a3c21224f57b6435c8b24a3` | `cfe24626fad6ae844d4ba21c5788955893157368` |

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_mixed_normalization_dec14.md` | `08012032d23edca6f72ad207a18ce7b22dd0fdd8` | `105e847dce17f49f1b74b9b705c88a76615e3e850cf8a00da7b42a45fb2c4383` |
| `check_overlap_mixed_normalization_dec14.py` | `72f69a9e3de00da0484e65d62ac3f8ff03c9660c` | `65b820e75bf2a4925139bc58e42825c1fb2f9c04979f8ddd3293d33ab8bb698f` |
| `overlap_joint_complex_contact_dec14.md` | `3747304b6640e4e8f13cf361193d6b7e5b6367ec` | `47a29cf0e33a22f5c04ff13cfdc6ea6b71b0eba78d7f9dd01e85295e9fe77e9d` |
| `overlap_fine_increment_dec14.md` | `ba30cc1a942e39e8998ca94dd7765e696ee681a3` | `21fff6b199f92da535a0307212310fdd57c3967af0f185d32418c6da881276e5` |
| `overlap_fine_contact_by_degree_dec14.md` | `85bfbd301c96ba4174d3cd6c305c8ab2b0146cfc` | `95c5e100f4704f99dcb4451a9e02dabc71ec1bf6aef7655e0ec7d8cfaf08452b` |
| `overlap_fine_degree_tail_dec14.md` | `0bc0a17ff46efc338657ef73f1575b183880c527` | `be7cb7c5b916c1856a397d1d342750033b9ab0dd40dfa88a82ef14ffb8c2fab2` |
| `check_overlap_fine_degree_tail_dec14.py` | `5584cdc6e5a161109ab08b92d7c1db783a8c98c6` | `2511d7c2c4e124e19e12d7a86d8a59e429f6c3511ff3b4aa01edb7c61f47d21a` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `overlap_last_terminal_moment_dec13.md` | `fbabfbed94b7b5d169984ef4a7c9327599323a63` | `eb7e625678ee24490a8a894fdf5122177ffe93ae1c08af41d52ff8bc9f9abb2b` |
| `overlap_susceptibility_gain_dec13.md` | `593b04916c6f8c1c9209a09a82a5260fd583ff32` | `af62cb58b956655c979431a4f4c5cbf8e11b1dfb212f63c0821c32749f904a27` |
| `overlap_volume_rank_dec13.md` | `55884609990dfe3dfe62478a9a47fd568ad95941` | `a8cb9ffbe2e6579ea8b9de3443e62f0249dbd3663fd3c0fcbbb9b578994be875` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` | `96759574a81c340b332d484e4f1cea225a307469a02d3cc99b8d49b0842d97c4` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `free_anchor.md` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` | `51831c7bf1d332d2d7bf6aa1d23b6da4683b6de4b95d4b15ea981502c5653f5e` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` | `96af21f49ad30570873cf75ce329b2f08c340f0f189f4a573be954bf2c18070c` |
| `overlap_independent_fine_tags_dec13.md` | `bd52858354b8feea035e0cf37c3842c9bbb785a3` | `3e0d2eb67d06f904b2a84be776f3085280d9611e8a651f65b4f8b27ec4ed0011` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` | `8556e72c4134d4cf227b5d9821d42398a1a32224ad6fe4cccfac3b8e47028d3f` |
| `overlap_joint_contact_dec13.md` | `a12142651cb00a9047d38adf5149cf9e5c763b5d` | `b59756aa7f0eea0431156efd4087615ede8d729e8edbcb904dd6aa2d21202559` |
| `overlap_complex_profiles_dec13.md` | `b8801bf3fe7797648958d08e70afbd4595ad6c47` | `125c48fe83cfedad2d110238bca79b05640f5cefe9603638c78164afd9429e47` |
| `overlap_all_weight_supremum_dec13.md` | `d602d6f8eb6379a033603e6922dfbb6c0ac78212` | `3f8415777177a602a99566890e9cb8e1cb8877e5959eb80df65c5e2d9f47c227` |
| `overlap_contact_norm_dec13.md` | `f9921d0b30d1b33cee589d0f434ef490b15dbc20` | `15cfee43075e4593a2019fbee6c0302743883b664587e9de33eb84ccf7482231` |
| `../november_majorana_transfer_20261201/wilson_localized_sources_dec13.md` | `5b20357f95401a8a7230d5d7bec8b9a125533472` | `4d1d077ad70849e65cc980fc96fe112f2ad33954e590357481b25044d62129e1` |

All manuscript and proposal pins agree. Strict KaTeX 0.16.21 parsed 10 displayed and 118 inline expressions in mixed normalization and 8 displayed and 124 inline expressions in degree tail.

## Direct verification of degree tail (4)

Use the manuscript's physical law with the original positive Majorana exponent, smooth collar and thermal spin structure. In $H_U(v,t)=p(x[vP+t(1-P)])$ let $A$ count the tested mass marks and $B$ the rest. Complete the tested rows first by the rest of the same terminal grid. The remaining scalar mass is common, so this completion leaves $H_U$ unchanged. In this frame the event $A>0$ is contained in that of at least one grid mark. Write $A_{\rm grid}$ for the count on the whole grid and $S=A+B$.

Conditional on $S=2j>0$, the mass factor $(xu)^{2j}$ cancels and the gauge density against $d\mu_\beta$ is $p_{2j}/\int p_{2j}\,d\mu_\beta$. For the full-grid projection $Q_b^T Q_b$, exterior marks (6)–(8) give

$$
 \mathbb E\left[\frac{A_{\rm grid}}{2j}\,\middle|\,U,S=2j\right]
 =
 \frac{[m^{2j}]\partial_h p(m(1+hQ_b^T Q_b))|_{h=0}}{2j p_{2j}}
 =\operatorname{Tr}(A_j Q_b^T Q_b).
$$

Each selected quartet contributes a projection of trace four in $A_j$. Its scalar numerator in (8) counts selections containing it. Summing those numerators counts each selection $j$ times, giving trace one after division by $4j p_{2j}$. This is valid on the coefficient law, including saturated fields of positive coefficient. Equal eigenvalues have equal coefficient weights.

Under signed translations $A_j$ and the grid projection translate by the same unitary, with the two root signs cancelling. Thus the expectation equals that with $\overline P_b$, the average over fine origins. In volume rank (1) set the tested rank to one and width to $b=N/32$. Its normalized trace is $\|\overline P_b\|/(12\cdot32^4)$ since $\overline P_b$ is positive. The moment order $\lceil V\eta/b\rceil$ is at least one. For $j\le j_{\rm f}(1/2)$ under exactly these coefficient laws,

$$
 \mathbb E\operatorname{Tr}(A_j\overline P_b)
 \le\mathbb E\|\overline P_b\|
 \le 12\cdot32^4 C\eta .
$$

This uses volume rank directly in place of the older estimate with logarithms. The free intermediate quartets in coefficient laws §2 give $j_{\rm f}(1/2)\ge cV$ because a positive fraction have squared singular values in a fixed compact interval inside $(0,1)$. For larger $j$ use $A_{\rm grid}/(2j)\le6\cdot32^4/(2j)\le C/V$. There is no mark at $S=0$. Averaging with the calibrated mean $\mathbb E S=1$ gives $\Pr(A>0)\le\mathbb E A_{\rm grid}\le C\eta$.

In the notation of degree tail §2, $H=H_U(u,u)$ and $H_+=H-H_U(0,u)$, so

$$
 \frac{\int H\,d\mu_\beta}{Z_0}=\frac{Z_{m_0}}{Z_0}\le2,\qquad
 \frac{\int H_+\,d\mu_\beta}{Z_0}
 =\frac{Z_{m_0}}{Z_0}\Pr(A>0)\le C\eta .
$$

Conversely the second inequality supplies the probability used in mixed normalization since $Z_{m_0}\ge Z_0$. No separate massless conditional probability on a singular field occurs.

## Pointwise comparison and the two norm changes

The contact in the divisor is just $G_t$. Put $E=Vs^2+sx$ as in §2. At any weight the whole contact contributes the auxiliary factor $(1+s^2)^{3V}$. In its remaining fourth power there are $12V-2R$ factors $1+s^2$ and $2R$ factors bounded above by $1+s^2+sx$ after division by the terminal contact. All are at least one. This gives

$$
 1\le\frac{\|G\|_1}{\|G_t\|_1}
 \le\exp(6Vs^2+R sx/2)\le 1+C_R E,
$$

uniformly on $s\le m_0$ by $Vm_0^2\le C$. The mixed complex identity uses the same weights in the two terms. Expand a mass monomial around $M_0$. The nonempty subsets of increment factors contribute at most the identical sum with $xP$ in the original slots and $s$ in the increment slots, since $|M_0|\le xP$ and $|M_s-M_0|\le s$ entrywise in the completed frame. Summing the nonnegative coefficients gives $|p(M_s)-p(M_0)|\le p_+-p_*$. Thus $D_U(s)\le C_R[p_+-p_*+E p_*]$.

For the reverse comparison use the single common test $W_t=s_b^{-1/2}1$. At any fixed weight, after division by $\|G_t\|_1$, the squared norm of the increment equals the product of the sum and the difference of the two norms. This follows because the term with no fine tags is unchanged and orthogonal to all positive fine degrees. Fine increment (1) bounds this product below at the common test by a constant times the bracket

$$
 p_+^2-p_*^2+sx(2R p_*^2-2x p_*p_*')+Vs^2 p_*^2 .
$$

Here $p_*'=\partial_x p(xP)$. The degree bound gives $xp_*'\le R p_*$. Also $p_+-p_*\ge s p_*'$ by testing the terminal mass increase alone. Hence

$$
 2s x^2p_*p_*'\le2p_*(p_+-p_*)\le p_+^2-p_*^2 .
$$

The bracket dominates both $p_+^2-p_*^2$ and $E p_*^2$. Meanwhile

$$
 (p_++p_*)[p_+-p_*+E p_*]
 \le(1+E/2)(p_+^2-p_*^2)+2E p_*^2 .
$$

The sum of the tested norms is at most $C_R(p_++p_*)$. Dividing proves the lower comparison whenever the sum is positive. At a zero sum the lower bracket vanishes and so does the required right side. This also handles $p_*=0$.

Since each normalized zero-fine norm is at most $p_*$, taking suprema of the orthogonal identity gives a squared increment at most $D_U(s)[2p_*+D_U(s)]$. Cauchy–Schwarz with the original measure divided by $Z_0$ gives the upper estimate for $I(s)$ in (1). The reverse triangle inequality gives $D(s)\le I(s)$. For the integrated complete norm the upper bound is $T+D(s)$, and the common test bounds it below by a constant times $T+\Delta$, since its zero-fine component is at least $6^{-R/2}p_*$ by the inverse map of fine increment §2.

## Counts, scales and strict boundaries

With $d=s/x$, $r=d/u$ and $q_{ah}$ the calibrated probabilities, $q_{00}=Z_0/Z_{m_0}$. The arguments for $p_+$ are $1+d,d$ in $H_U$, while those for $p_*$ are $1,0$. Thus the coefficient of the pure count $a$ in $q_{00}\Delta$ is $q_{a0}u^{-a}[(1+d)^a-1]$, and each mixed count contributes $q_{ah}(1+d)^a u^{-a}r^h$. This proves (3). The vacuum contribution to $T$ is exactly one.

The pure change is at most $R2^{R-1}dT$. For $h=1$, even total degree and even $R$ force $1\le a\le R-1$. This part costs at most $C_R\eta d u^{-R}$. For $h\ge2$, separate $a=0$ and use $r^h\le r^2$, giving $C_R r^2(1+\eta u^{-R})$. At $d=\rho u^R$,

$$
 \begin{aligned}
 d T&\le \rho(u^R+C_R\eta),\\
 r^2(1+\eta u^{-R})&=\rho^2(u^{2R-2}+\eta u^{R-2}),\\
 E&=V m_0^2r^2+x^2d\le C r^2+d .
 \end{aligned}
$$

Since $R\ge6$, $0<\rho\le1$ and $u\le\eta\le1$ eventually, (1) gives (2). The final substitution $\rho/T$ is admissible since $T\ge1$ and is finite at each fixed cutoff. The substitution is made once after integration.

For fixed $\alpha>1$, $d=\rho u^\alpha$. Each mixed term is the listed multiplier times $q_{00}^{-1}(1+d)^a\in[1,2^{R+1}]$. A negative power of $u$ occurs exactly for $a>(\alpha-1)h$, hence $h<R/(\alpha-1)$. The equality boundary contributes at most the unlisted bound. For unlisted terms with $a>0$, sum using $\rho\Pr(A>0)$, and for $a=0$ use even $h\ge2$. This proves (4) and both equivalences, since $d,r,E$ tend to zero uniformly in the stated range of $\rho$.

For $\alpha=R-2$ and $h\ge2$ the threshold is at least $2(R-3)\ge R$, with equality possible at $R=6$ but still excluded. At $h=1$ only odd $a=R-1$ lies above $R-3$. On the event $A+B=R$ the only values contributing to $\binom A{R-1}$ are $R-1$ and $R$. Therefore

$$
 \rho u^{-2}F_{R,R-1}-L_{R-2}
 =R\rho u^{-2} q_{R0}\le R\rho u^{R-2} T .
$$

This uses the same factorial observable as last terminal moment §1 restricted to the tested lines in the common frame. For $\alpha=R$ even the pair $(R-1,1)$ sits at equality, so the list is empty.

## Reproduction

Run at the repository root under Python 3.13.2. Both submitted checkers and the independent diagnostic use the standard library.

```sh
rev=32a76aa5222c8cfb0a3c21224f57b6435c8b24a3
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev" "$rev^"
git diff-tree --no-commit-id --name-status -r "$rev" | tr '\t' ' '
for f in overlap_mixed_normalization_dec14.md check_overlap_mixed_normalization_dec14.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_fine_degree_tail_dec14.py" | python3 -I -B -
git show "$rev:$sub/check_overlap_mixed_normalization_dec14.py" | python3 -I -B -
```

```text
32a76aa5222c8cfb0a3c21224f57b6435c8b24a3 cfe24626fad6ae844d4ba21c5788955893157368 128ecc580e88922087ada48908bda3bcd23b68c1
128ecc580e88922087ada48908bda3bcd23b68c1 ab604f22df12c5a83602454edb7dbd5cf70497f4 ebabeb0d26f98fb00ba5fa1c2f5b1176ca93e32d
A n1/research/overlap_adjoint_20261205/check_overlap_mixed_normalization_dec14.py
A n1/research/overlap_adjoint_20261205/overlap_mixed_normalization_dec14.md
08012032d23edca6f72ad207a18ce7b22dd0fdd8
105e847dce17f49f1b74b9b705c88a76615e3e850cf8a00da7b42a45fb2c4383  -
72f69a9e3de00da0484e65d62ac3f8ff03c9660c
65b820e75bf2a4925139bc58e42825c1fb2f9c04979f8ddd3293d33ab8bb698f  -
{'rectangular coefficient': 780, 'one or two marked': 780, 'support': 24396, 'terminal map': 333, 'contact parity': 47877, 'input filtration': 47877, 'monotone': 60, 'odd terminal': 60, 'mixed parity': 7548, 'orthogonal tail': 2064, 'full weight': 2064, 'capped weight': 91264, 'fixed degree': 160}
Overlap fine degree tail: 225263 exact checks passed
{'law': 36, 'mean': 36, 'share': 36, 'pure': 36, 'last two': 36, 'calibrated expansion': 648, 'pure change': 648, 'finite list': 648, 'penultimate': 108, 'empty list': 216, 'absolute scalar': 216, 'adaptive': 108, 'derivative': 612, 'vacancies': 612, 'field lower': 612, 'product': 612, 'threshold': 32, 'unique pair': 16}
Overlap mixed normalization: 5268 exact checks passed
```

The independent diagnostic first enumerates quartet selections and computes the conditional mark fraction by two routes, including forced and excluded quartets. It then uses diagonal fields with $a$ tested zero pairs and $h$ untested zero pairs. A tested identity pair has coefficients of magnitudes $1,1,1,1,1/x,1/x-1$ on the empty, fine, two mixed, terminal and top terms before the squared slot weights $s,xt$. A tested zero pair loses the empty term and has terminal coefficient of magnitude one. Here $t$ is the pair value of $H=s_bW_t^2$. The auxiliary contribution and untested pairs give the prefactor in the script. These explicit products test the norm bounds directly.

The mixture calculation maximizes over the three displayed finite weight lists separately on each field. Integer square roots bracket each radical by exact dyadic rationals with denominator $2^{128}$. The last tests use calibrated three-atom laws with only one chosen terminal or mixed atom, keeping parity, the exact unit mean and equation (4) of degree tail. They include powers as low as $7/6$ with rational $u^\alpha$ and strict equality boundaries. These finite laws test the algebra of the implication. They are not assertions of realization by the interacting theory.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod, isqrt

hits = Counter()
def test(tag,ok):
    if not ok:
        raise AssertionError((tag,hits[tag]))
    hits[tag] += 1

# Coefficient conditioning with exact zero and unit singular values.
for v in ((0,1,F(9,25),F(25,169),F(1,4),F(16,25)),
          (0,0,1,F(4,9),F(1,5),F(1,5)),
          (F(1,5),)*6):
    for j in range(1,7):
        w = {S:prod((1-a if i in S else a) for i,a in enumerate(v))
             for S in combinations(range(6),j)}
        p = sum(w.values(),F(0))
        if not p:
            continue
        b = [sum(q for S,q in w.items() if i in S)/(4*j*p)
             for i in range(6)]
        test("trace",4*sum(b)==1 and 4*j*max(b)<=1)
        f = []
        for y in range(6):
            rows = {y,(y+2)%6}
            h = 4*sum(b[i] for i in rows)
            f.append(h)
            exact = sum(q*len(rows.intersection(S)) for S,q in w.items())/(j*p)
            event = sum(q for S,q in w.items() if y in S)/p
            test("conditional",h==exact)
            test("subset",event<=2*j*h)
        test("origin average",sum(f)/6==F(2,6))

# A single paired integral. Weights on fine and terminal slots are
# respectively s and x*t in the squared norm. The kernel adds 1/x-1.
def pair(zero,s,x,t):
    q = 1/x-1
    p = F(not zero)
    return (p*p+s*s+2*s*x*t+(1+p*q)**2*(x*t)**2+(q*s*x*t)**2)/(1+t*t)

def total(V,a,h,s,x,weights):
    return ((1+s*s)**(12*V-len(weights)-h)*s**(2*h)*
            prod(pair(i<a,s,x,t) for i,t in enumerate(weights)))

# Compare sqrt(a)-sqrt(b) with u, without floating point.
def ge(a,b,u):
    d = a-b-u*u
    return d>=0 and d*d>=4*b*u*u
def le(a,b,u):
    d = a-b-u*u
    return d<=0 or d*d<=4*b*u*u

def bracket(v):
    n = isqrt((v.numerator<<256)//v.denominator)
    a = F(n,1<<128)
    return a,(a if a*a==v else a+F(1,1<<128))

integrals = {}
for R,V in ((6,2),(12,3)):
    for a,h in product(range(R+1),range(6*V-R+1)):
        if (a+h)%2:
            continue
        for x,s in product((F(1),F(1,2),F(1,14)),(F(0),F(1,19),F(1,37))):
            p = x**a if not h else F(0)
            plus = (x+s)**a*s**h
            e = V*s*s+s*x
            cost = plus-p+e*p
            dlo = dhi = ilo = ihi = F(0)
            for W in ((1,)*R,(0,)*R,(0,F(1,997),256)*(R//3)):
                l = total(V,a,h,s,x,W)
                z = total(V,a,h,F(0),x,W)
                test("orthogonal",l>=z and z<=p*p)
                test("upper",le(l,z,2**(R+3)*cost))
                test("increment",(l+z-(l-z))**2<=4*l*z)
                if l!=z:
                    ll,lh = bracket(l)
                    zl,zh = bracket(z)
                    il,ih = bracket(l-z)
                    dlo,dhi = max(dlo,ll-zh),max(dhi,lh-zl)
                    ilo,ihi = max(ilo,il),max(ihi,ih)
                if W[0]==1:
                    test("fixed lower",ge(l,z,cost/(8*6**R)))
                    test("empty coefficient",z*6**R>=p*p)
                    test("fixed square",6**R*(l-z)>=
                         plus**2-p**2+(2*(R-a)*s*x+V*s*s)*p**2)

            key = R,V,x,s
            prev = integrals.get(key,[F(0)]*5)
            integrals[key] = [i+j for i,j in zip(prev,(dlo,dhi,ilo,ihi,p))]
for dlo,dhi,ilo,ihi,T in integrals.values():
    test("mixture",dhi<=ilo and ihi*ihi<=dlo*(2*T+dlo))

# Three atoms. A single selected mixed or pure terminal count faces
# a disjoint complementary atom and the vacuum. The total mean is one.
eta,u,x,V = F(1,13),F(1,5**6),F(1,2),96**4
for R in (6,12,18):
    H = 2*R+6
    for a,h in product(range(1,R+1),sorted({0,1,2,3,4,5,6,7,R-1,R,R+1})):
        if (a+h)%2:
            continue
        r = eta/(a+h)
        q = (1-eta)/H
        c = 1-r-q
        test("calibration",c>=F(1,2) and r*(a+h)+q*H==1)
        test("tail (4)",r/c<=2*eta and 1/c<=2)
        A,B = r/(c*u**(a+h)),q/(c*u**H)
        T = 1+(A if h==0 else 0)
        test("terminal",1<=T<=1+2*eta/u**R)
        moment = r*comb(a,R-1) if a+h==R else F(0)
        for alpha in (F(7,6),F(4,3),F(3,2),F(2),F(R-2),F(R-1),F(R)):
            for rho in {F(1),1/T}:
                d = rho*F(1,5**int(6*alpha))
                s = x*d
                delta = 1+A*(1+d)**a*d**h+B*d**H-T
                w = r*(d/u)**h/u**a
                L = w if h>0 and a>(alpha-1)*h else F(0)
                test("strict list",L<=delta<=2**(R+1)*
                     (R*d*T+L+rho*eta+(d/u)**2))
                if a==(alpha-1)*h:
                    test("boundary",not L and w==r*rho**h)
                if alpha==R-2:
                    test("penultimate",0<=rho*moment/u**2-L<=R*rho*u**(R-2)*T)
                if alpha==R:
                    e = V*s*s+s*x
                    test("unconditional",not L and delta+e*T<=(R+8)*2**(R+1)*rho*eta)
                    if rho==1/T:
                        test("retuning",T*(delta+e*T)<=(R+8)*2**(R+1)*eta)

for R in (6,12,18,24):
    for alpha in (F(7,6),F(4,3),F(3,2),F(2),F(R-2),F(R)):
        H = int(R/(alpha-1))+1
        pairs = {(a,h) for a in range(1,R+1) for h in range(1,H+3)
                 if (a+h)%2==0 and a>(alpha-1)*h}
        test("capacity",all(h<R/(alpha-1) for a,h in pairs))
        if alpha==R-2:
            test("only pair",pairs=={(R-1,1)})
        if alpha==R:
            test("none",not pairs)
print(dict(hits))
print("Independent exact checks",sum(hits.values()))
```

```text
{'trace': 15, 'conditional': 90, 'subset': 90, 'origin average': 15, 'orthogonal': 1917, 'upper': 1917, 'increment': 1917, 'fixed lower': 639, 'empty coefficient': 639, 'fixed square': 639, 'mixture': 18, 'calibration': 189, 'tail (4)': 189, 'terminal': 189, 'strict list': 1449, 'boundary': 44, 'penultimate': 207, 'unconditional': 207, 'retuning': 189, 'capacity': 24, 'only pair': 4, 'none': 4}
Independent exact checks 10591
```

The submitted checkers give 5,268 mixed normalization and 225,263 degree tail checks. The independent diagnostic gives 10,591, for 241,122 total. The interacting bounds on $T$ and the last indicated moment remain open. No gauge simulation, score change, external human review or formal verification is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, distinct internal AI reviewer under Li Botao, 14 December 2026, Los Angeles.
