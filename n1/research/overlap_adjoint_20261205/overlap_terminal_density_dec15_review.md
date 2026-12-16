# Technical review of the separated-density bound for a terminal chiral reading

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted at the stated scope.** I found no blocking defect in (1)–(5). The constant $32^{-4n}$ for unit separated density is correct for one selected set of $n$ terminal lines. The result requires one of the stated contact controls. It gives an upper bound. The interacting limits, equality for physical rows and a nonzero condensate remain open.

I authored neither addition. I previously reviewed tree moments, terminal contacts, kernel growth, distinct sites, the collision paper and simultaneous point evaluation. This is internal AI review without Lean elaboration. The submitted checker passed 2,239 exact checks. My independent diagnostic passed 4,561.

## Immutable Git metadata

Reviewed subject `n1/research/overlap_adjoint_20261205/overlap_terminal_density_dec15.md`. The diff from the sole parent adds the proof and checker. The diff from input main adds ten proof and checker pairs.

| label | commit | tree |
|---|---|---|
| Reviewed commit | `a3f799922c2febc2237eba55f0756630b7ef52d7` | `b1939dfa5926ce9e23de4d426693db1aa2a15856` |
| Sole parent, corrected spread estimate | `43012b9ba869d49e1ad0ce8d0fa6927db3850178` | `2e928762b57379b69676eb37e23b5084fc4a160b` |
| Original spread estimate | `6513a5b7bb3ef4780f5c108f9e8fd12a57c8cfa8` | `daef2497c65cc92cd5b0c8fc086338809f2729d6` |
| Tree moments | `8ab249bb7a3c543fd97794f6a8c81f131ba24485` | `13daf37003130473f86a4308c31528c4d14fbdfe` |
| Corrected mixed minor | `792f0251698116775eeefdae589d4a0af403343e` | `2cb132e606e8afedcda9d5be84fd469b0f69b30f` |
| Original mixed minor | `d679671136c65476fb702a7b2124d01640b5ccc4` | `c79c3e3258a64ec6f4cd6905ee1d7cb85873108c` |
| Terminal contacts | `d3374ee8adaa2cd8a87c5371585d840d558a8fb8` | `f086acabd705564626abb5a54848e2aa96478eb7` |
| Terminal distances | `fc4338c7aa4071ddbacb08315db08954652b09f3` | `b6bca7023c8a13d8672513cc9eec6253b8d05683` |
| Kernel growth | `0635345fb8ec9d40df364cd8c1fd797b563082e7` | `908bcb4b49a6e5f50566a504aa678156a4282de3` |
| Contact order | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `93fa45d42dac924f6ffb0b25d785a3568a9a9899` |
| Distinct sites | `93da907258df042776b5be09364ccbf1cde8d337` | `1beffb1eedd30bfcd415f7fb24eda9e19ee246e4` |
| Site occupation | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `1068fd8806f505faaac3ed2177c9cadceb1c3493` |
| Input main | `8609bef29759ff6a5b72832e53b27aed12bca160` | `dfd352b9afd8a14e29809b9d0b11f3e2f07fca93` |

## Pinned inputs

All eight named inputs agree with the blobs at the reviewed commit in the subject directory. I checked the parent's explicit inner upper limit for shrinking neighborhoods.

| file | commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `overlap_terminal_density_dec15.md` | `a3f799922c2febc2237eba55f0756630b7ef52d7` | `fafee3b0563f4cc059273569fcb7985f89157ce3` | `2e205b81583abb7c4e867d4898a4ceb0f51b372f2a315afc3c427082df70ea30` |
| `check_overlap_terminal_density_dec15.py` | `a3f799922c2febc2237eba55f0756630b7ef52d7` | `e3e218ae47b8f899924d3d6f8dfd906fb65441b0` | `172fb0e65548026546debf5efa6e376da0eee7fe699b7de7a2279d340a6722ac` |
| `overlap_terminal_spread_dec15.md` | `43012b9ba869d49e1ad0ce8d0fa6927db3850178` | `30c311c0cd65da4f14ddc1c7d890f736d5a92380` | `a7af4ffe9dde00b73c691de9cc572025fbbfb5766ba0c9703837f6534b25d8c3` |
| `overlap_tree_moments_dec15.md` | `8ab249bb7a3c543fd97794f6a8c81f131ba24485` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `overlap_centered_minors_dec15.md` | `792f0251698116775eeefdae589d4a0af403343e` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `overlap_terminal_distances_dec15.md` | `fc4338c7aa4071ddbacb08315db08954652b09f3` | `139cce8ec0e65a66606bf5243763abcfa37a5f0c` | `2702c7a7ce0a41b53f2b61124be888a41d08c9028cd34f2d180f9388bf5258a7` |
| `overlap_contact_order_dec15.md` | `8559b8b6f4a404d19de8111c8db56e0be763ace9` | `3bd3d50b539c55505c5c7c193ddf363a65a65d8a` | `d3445ccf08d9d37940a1f2e7e4ecb0f206fce846e64f86e6632a89fb7cec0ff5` |
| `overlap_site_occupation_dec15.md` | `4c34c70862bfc82025c6ef68ffc940619ce7daf4` | `43475010d3e27577eb832d650250ca49ed5f954b` | `69f79d78eff050184dca0773da5f18409b2cba94596ae8a2a6ac9ca0ba93ed27` |
| `overlap_chiral_positions_dec15.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `c480bc750f47d20342d9b38fca2e3aedcc6e1d87` | `b81a3889869621d8b3c00b869f7628a9c471ce29c6b06207249f17ff664e644b` |
| `overlap_chiral_collision_dec15.md` | `8609bef29759ff6a5b72832e53b27aed12bca160` | `2707f9c1a667840613584bb2a4e78e625a6f18bc` | `2f627667ded73231db7df50fba14f92afbdb25ae4c233fac7d85d78e8669ccb8` |

I ran the following from the repository root.

```sh
git log -13 --format='%H %T %P' a3f799922c2febc2237eba55f0756630b7ef52d7
git diff --name-status 43012b9ba869d49e1ad0ce8d0fa6927db3850178 a3f799922c2febc2237eba55f0756630b7ef52d7
git diff --name-status 8609bef29759ff6a5b72832e53b27aed12bca160 a3f799922c2febc2237eba55f0756630b7ef52d7
git diff 6513a5b7bb3ef4780f5c108f9e8fd12a57c8cfa8 43012b9ba869d49e1ad0ce8d0fa6927db3850178 -- n1/research/overlap_adjoint_20261205/overlap_terminal_spread_dec15.md
python3 -I -B - <<'PY'
from hashlib import sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
subject = "a3f799922c2febc2237eba55f0756630b7ef52d7"
parent = "43012b9ba869d49e1ad0ce8d0fa6927db3850178"
tree = "8ab249bb7a3c543fd97794f6a8c81f131ba24485"
centered = "792f0251698116775eeefdae589d4a0af403343e"
distances = "fc4338c7aa4071ddbacb08315db08954652b09f3"
contact = "8559b8b6f4a404d19de8111c8db56e0be763ace9"
occupation = "4c34c70862bfc82025c6ef68ffc940619ce7daf4"
base = "8609bef29759ff6a5b72832e53b27aed12bca160"
folder = "n1/research/overlap_adjoint_20261205/"
for pin,name in ((subject,"overlap_terminal_density_dec15.md"),
                 (subject,"check_overlap_terminal_density_dec15.py"),
                 (parent,"overlap_terminal_spread_dec15.md"),
                 (tree,"overlap_tree_moments_dec15.md"),
                 (centered,"overlap_centered_minors_dec15.md"),
                 (distances,"overlap_terminal_distances_dec15.md"),
                 (contact,"overlap_contact_order_dec15.md"),
                 (occupation,"overlap_site_occupation_dec15.md"),
                 (base,"overlap_chiral_positions_dec15.md"),
                 (base,"overlap_chiral_collision_dec15.md")):
    blob = git("rev-parse",pin+":"+folder+name).decode().strip()
    assert blob == git("rev-parse",subject+":"+folder+name).decode().strip()
    print(pin,name,blob,sha256(git("cat-file","blob",blob)).hexdigest())
PY
```

## Technical recheck

### 1. One subset and the physical row norm, lines 10–69 and 107–129

Keep the original thermal half overlap, smooth gauge weight $d\mu_\beta$, massless vacuum integral $Z_0>0$, positive Majorana exponent and $N=32b$ with $b=3^j\ge3$, $V=N^4$. Fix the distinct terminal lines and their chiral order, with fine inclusions $R_\pm$ under the adjoint of the physical averaging map $Q_b$. Use $B$ for the undivided centered reading with one factor $\lambda^T C P_i\lambda/2-1$ for each selected line projection $P_i$, where $C$ is the charge matrix. The mixed minor gives a nonnegative reading also at a singular field. Polarization excludes repeated use of the identical fine line. Different lines at one site remain, including opposite chiralities.

Each physical cell has $b^4$ sites. For the product $A$ of the $n$ assigned cells and product grid probability $\lambda_N$, including repeated cells,

$$
|A|=32^{-4n},\qquad
\lambda_N(\{X\})=b^{-4n}\mathbf1_A(X)
=32^{4n}V^{-n}\mathbf1_A(X)
$$

on grid tuples $X$, with the prescribed boundary convention. The three quaternionic color coefficients for each transported line have squared norms summing to $b^{-4}$ on its cell. Tree moments, lines 68–85, first bounds the square root fieldwise by

$$
\sqrt{B(R_+,R_-)}
\le\sum_{X\ \mathrm{tuples}}\sqrt{\lambda_N(\{X\})}
       \left(\sum_{I,J\ \mathrm{fine\ lists\ at}\ X}B(I,J)\right)^{1/2}.
$$

This uses the complex determinant modulus to the one-half power, subadditive in each quaternionic row or column, followed by Cauchy–Schwarz in all color lists. The sum of the squared coefficient products is exactly $\lambda_N(\{X\})$ with zero-reading lists included.

Let $q_{ij}$ be the squared pair chord of positions $X_i,X_j$, $\delta=\min_{i<j}q_{ij}$ and $\Delta=\{\delta=0\}$. Split the last sum with the continuous cutoff $\chi_\rho$ in (3) and its complement. Take the gauge $L^2$ norm for the measure $\eta_N\,d\mu_\beta/Z_0$ with the same positive scalar $\eta_N$ on both sides. The triangle inequality for the cutoff part gives

$$
\sum_{X\ \mathrm{tuples}}\chi_\rho(X)
\sqrt{\lambda_N(\{X\})\nu_N(\{X\})},\qquad
\nu_N(\{X\})=\frac{\eta_N}{Z_0}
  \int\sum_{I,J\ \mathrm{fine\ lists\ at}\ X}B(I,J)\,d\mu_\beta.
$$

Take $e_{N,\rho}$ to be the norm of the remaining positive sum. It is important that this splitting precede the gauge norm. The original physical choice is $\eta_N=x_b^n$ for $x_b=2/(b+1)$. Changing the common scalar preserves the row inequality.

### 2. Two ways to remove the remainder, lines 71–166

For mixed or pure chiralities, use the tree weight $w_N$ with edge lengths $t_{ij}=\max(N^{-1},\min(1,\sqrt{q_{ij}}))$. For fixed $0<\rho<1/2$ and $N\ge1/\rho$, the event $\sqrt\delta\le\rho$ equals $\min_{i<j}t_{ij}\le\rho$. By tree moments (4)–(5),

$$
e_{N,\rho}^2
\le \lambda_N\left(\frac{\mathbf1_{\{\sqrt\delta\le\rho\}}}{w_N}\right)
    \nu_N(w_N)
\le\frac{C_n}{1+\log(1/\rho)}\sup_N\nu_N(w_N).
$$

This proves the required iterated limit under the first condition.

For a single chirality, odd $n$ gives zero by index selection. Even $n$ contributes only in the pure sector of $2n$ complex zero modes of that chirality. For a paired kernel frame $E$, let $p_E(X)$ be its ordered sampling probability and $p_{\rm red}$ the product of square roots of the positive singular values. A set of $n$ lines has probability equal to the absolute complex determinant of the corresponding paired rows. It is uniformly permuted before forgetting colors. Therefore on that sector

$$
\sum_{I,J\ \mathrm{fine\ lists\ at}\ X}B(I,J)
=n!\,p_{\rm red}\,p_E(X),\qquad
d\alpha_N=\frac{\eta_N n!}{Z_0}\mathbf1_{\mathrm{sector}}\,
p_{\rm red}\,d\mu_\beta,\qquad
\nu_N(\{X\})=\int p_E(X)\,d\alpha_N.
$$

The identity holds for repeated positions because all permutations of the distinct lines are counted with their multiplicities. The one-site bound gives mean count at most $610887/2000000<1$ on every such frame. Squaring the discarded norm gives the bound

$$
e_{N,\rho}^2
\le 32^{4n}\int\left(V^{-n/2}
   \sum_{\substack{X\ \mathrm{tuples}\\\sqrt\delta\le\rho}}
                    \sqrt{p_E(X)}\right)^2d\alpha_N .
$$

The Gram weight $\Psi_n$ minimizes pair-chord powers subject to total incident power at most four per label and vanishes on $\Delta$. Condition (2) is precisely spread (6) for this mixture. The fraction of grid tuples with shortest chord at most $\rho$ is bounded by $\binom n2(N^{-1}+\rho/2)^4$. In spread (1), first choose its parameter $a$ small, then its internal tail radius small, then $R$ large. With these fixed take the upper limit in $N$ followed by $\rho\downarrow0$ in the grid fraction. This proves (3) by the corrected spread lines 224–230, even for unbounded total mixing masses. No limit at a fixed radius is required.

The alternative $\delta^4$ suffices by $\Psi_n\le\min(1,\delta^4)$. For the integer derivative order $0\le m<8$, contact order (1) bounds $\nu_N(\mathbf1_{\Delta^c}\delta^{m/2})$ uniformly under the separated test norm bound. Off the diagonal, $\delta^4\le4^{8-m}\delta^{m/2}$ globally and $\delta^4\le\rho^{8-m}\delta^{m/2}$ in the tail. For the endpoint, a mass $N^8$ at two positions one lattice step apart has eighth chord moment between $4^8$ and $(2\pi)^8$. The whole moment lies in every fixed positive neighborhood eventually. This example concerns general positive measures.

### 3. Upper semicontinuity and separated convergence, lines 168–213

For finite positive measures $\lambda,\mu$ on the compact product torus let $u,v$ be their respective densities relative to $\sigma=\lambda+\mu$. For positive continuous $g$,

$$
\frac12\left(\int g\,d\lambda+\int g^{-1}\,d\mu\right)
-\int\sqrt{uv}\,d\sigma
=\frac12\int\left(\sqrt{ug}-\sqrt{v/g}\right)^2d\sigma\ge0.
$$

For $0<\epsilon\le1$, the measurable choice $g=\sqrt{(v+\epsilon)/(u+\epsilon)}$ satisfies $ug\le\sqrt{u(v+\epsilon)}\le\sqrt2$ and $v/g\le\sqrt{v(u+\epsilon)}\le\sqrt2$. Both tend to $\sqrt{uv}$, including where either density is zero. For fixed $\epsilon$ the range lies in the positive interval with endpoints $\sqrt{\epsilon/(1+\epsilon)}$ and its reciprocal. Continuous approximation in $L^1(\sigma)$ followed by clipping to this interval also approximates the reciprocal since inversion there is Lipschitz. This proves (4) by dominated convergence. Every objective for continuous $g>0$ is continuous under joint weak convergence, so their infimum is upper semicontinuous.

For each fixed $\rho$, both measures receive the same cutoff. Their affinity is exactly the cutoff sum in (3), since $\sqrt{\chi_\rho^2}=\chi_\rho$. The first measure converges to $\chi_\rho\mathbf1_A dX/|A|$ by the cell Riemann sums for Haar probability $dX$. The boundary of $A$ has zero volume. The second converges to $\chi_\rho\nu$ since the product of the cutoff with any continuous test has compact support off $\Delta$. This uses only the assumed separated convergence of $\nu_N$ and local finiteness of $\nu$ there.

The singular part of $\nu$ is carried on a volume-null set, including any mass on a cell boundary. The first limiting measure assigns it zero mass. For the density $f$ of the absolutely continuous part, upper semicontinuity therefore gives

$$
\begin{aligned}
\limsup_{N\to\infty}
\left(\frac{\eta_N}{Z_0}\int B(R_+,R_-)\,d\mu_\beta\right)^{1/2}
&\le |A|^{-1/2}\int_{A\setminus\Delta}\chi_\rho\sqrt f\,dX
  +\limsup_{N\to\infty}e_{N,\rho}\\
&\le |A|^{-1/2}\int_{A\setminus\Delta}\sqrt f\,dX
  +\limsup_{N\to\infty}e_{N,\rho}.
\end{aligned}
$$

Send $\rho$ to zero and square to obtain (1), also in the extended sense. No weak limit of the uncut total masses was used. A purely singular separated limit gives zero. A constant density $c$ gives $|A|^{-1}(\sqrt c\,|A|)^2=c\,32^{-4n}$. The ordered factor $n!$ is already in $\nu_N$. The left side tests one specified terminal subset. A gauge spectator bounded by one in modulus is dominated before integration by the same positive reading.

### 4. Relative Fourier and physical weights, lines 215–251

For $n=2k$ in one chirality let $Z_N$ be the ordered coefficient in vacuum units and $A_N$ the order-two coefficient on the stated disjoint profiles divided by the product of their integrals. Work on the sequence where $A_N>0$. Then $\eta_N=A_N^{-k}$ yields $\nu_N=Z_N/A_N^k$ with the same ordered normalization as collision (6). For $W_n=\prod_{i<j}q_{ij}$ and fixed positive integer $r$, all the Fourier limits including zero imply weak convergence of $W_n^r\nu_N$ to $W_n^r dX$. The zero mode controls the masses, and trigonometric polynomials are dense. Dividing a compactly supported separated test by $W_n^r$ gives a continuous test after zero extension, hence the separated limit is $dX$.

Putting exponent $r$ on every edge uses incident budget $r(n-1)$ at every label. If this is at most four then $\Psi_n\le W_n^r$, including at contacts. The total masses are uniformly bounded, and the closed-set upper bound for weak convergence gives

$$
\limsup_{N\to\infty}\nu_N(\Psi_n\mathbf1_{\{\sqrt\delta\le\rho\}})
\le\int_{\{\sqrt\delta\le\rho\}}W_n^r\,dX
\longrightarrow0\qquad(\rho\downarrow0).
$$

The applicable even cases are $n=2$ with $1\le r\le4$ and $n=4$ with $r=1$. In these cases (1) gives (5). At any even order the separated unit-density limit and (2) suffice directly. For $x_b^2A_N\to L\ge0$ finite,

$$
\frac{x_b^n}{Z_0}\int B(R_+,R_-)\,d\mu_\beta
=(x_b^2A_N)^{n/2}
\frac{\int B(R_+,R_-)\,d\mu_\beta}{Z_0 A_N^{n/2}}.
$$

The rightmost ratio has finite upper limit bounded by $32^{-4n}$. Thus the physical upper limit is at most $L^{n/2}32^{-4n}$, including $L=0$. The calculation imposes no value of $L$.

## Submitted checker rerun

I ran the checker from the reviewed commit in isolation. Its finite cell, singular, variational, factorial and exponent tests all passed.

```sh
git show a3f799922c2febc2237eba55f0756630b7ef52d7:n1/research/overlap_adjoint_20261205/check_overlap_terminal_density_dec15.py | python3 -I -B -
```

```text
{'cell': 72, 'scalar': 72, 'atom': 24, 'singular': 24, 'factorial': 4, 'upper': 640, 'boundary': 150, 'attain': 490, 'partition': 192, 'budget': 5, 'over': 85, 'range': 1, 'tail': 480}
2239 exact checks passed
```

## Independent exact diagnostic

The first paired frame has one positive-amplitude column in each of $n$ disjoint physical cells with separated closures. The three equal strips in each cell have amplitudes in the ratio $1,2,2$. Normalizing each column gives squared norm denominator $3b^4$. One prescribed permutation of the cells has probability $1/n!$. For unit reduced weight and scalar, the ordered density on that permutation is $|A|^{-1}$ times the product of the squared strip amplitudes divided by three per label. Both the transported Gram determinant and the density bound equal $(25/27)^n$. These frames test the algebra without a claim of physical gauge realization.

Separately, on the product of cells I kept a constant regular density except on a layer fixing the first site, and put a singular mass 49 on that layer. Its affinity contribution squared is $49/b^4$. Restriction of one coordinate to every third site with triple mass has the same uniform weak limit as the full cell law and squared affinity $1/3$. This tests why the limiting inequality can be strict.

For two labels in a common cell I placed one frame of unit mixing mass on each disjoint side-two block. Each frame consists of two orthogonal colors with constant amplitude $1/4$ on the same sixteen sites. Its ordered law is uniform on the $16^2$ pairs. The mean count per occupied site is $1/8$. All chords are at most $4\pi/N<88/(7N)$, so the integrated $\Psi_2$ moment tends to zero. Taking the squared affinity before mixing gives at most $16/b^4$. Mixing first gives squared affinity $(1-1/b)^8$, of which the diagonal alone has squared affinity $(1-1/b)^8/16^2$. The distinction persists despite the vanishing weighted tail.

The final algebraic test compares the four-label product with the empty graph and each perfect matching at edge power four. The three matchings partition the six edges. Integer logarithms give exact multiplicative comparisons.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial,prod

checks = Counter()
def check(label,ok):
    assert ok,label
    checks[label] += 1

# One pure quaternionic line per disjoint physical cell.
# The three equal strips in each cell carry positive amplitudes 1,2,2.
a = (1,2,2)
for n in (2,4,6):
    cell = F(1,32**(4*n))
    terms = [prod(a[i] for i in I) for I in product(range(3),repeat=n)]
    for j in range(1,8):
        b = 3**j
        N = 32*b
        m = b**4
        strip = m//3
        norm = strip*sum(t*t for t in a)
        check("isometry", norm==3*m and F(max(a)**2,norm)<F(1,3))
        entry2 = F((strip*sum(a))**2,m*norm)
        terminal = entry2**n
        # On one cell permutation, probabilities have an ordering factor.
        ordered = F(strip**n*sum(t*t for t in terms),factorial(n)*norm**n)
        check("one permutation",ordered==F(1,factorial(n)))
        check("ordered mass",factorial(n)**2*ordered==factorial(n))
        affinity2 = F((strip**n*sum(terms))**2,m**n*norm**n)
        # In the continuum each strip tuple has volume cell/3^n.
        integral2 = (cell/3**n)**2*F(sum(terms)**2,3**n)/cell
        check("density equality",terminal==affinity2==integral2/cell==F(25,27)**n)
        # A codimension-four singular slice and the missing regular layer.
        count = m**n
        layer = m**(n-1)
        for scale in (0,1,3):
            regular = (count-layer)*F(scale,b**(2*n)*N**(2*n))
            singular = layer*F(7,b**(2*n)*b**(2*(n-1)))
            check("regular",regular**2==cell*scale**2*(1-F(1,m))**2)
            check("singular",singular**2==F(49,m))
        # First axis of label one restricted to residue zero mod three.
        check("strict",F(3*(count//3)**2,count**2)==F(1,3))
        x = F(2,b+1)
        for L in (0,F(2,3),5):
            A = (L+F(1,b))/x**2
            unscaled = A**(n//2)*cell
            check("physical",x**n*unscaled==(L+F(1,b))**(n//2)*cell)

# Two orthogonal colors uniformly supported on each 2^4 block.
# Each frame has unit mixing mass, all blocks in the same terminal cell.
for j in range(1,12):
    b = 3**j
    N = 32*b
    m = b**4
    blocks = (b//2)**4
    h = 16
    prob = F(1,h*h)
    check("mean",2*h*prob==F(1,8))
    check("polarized",2*prob==F(2,h**2) and h*h*prob==1)
    check("support",blocks*h== (b-1)**4)
    upper = blocks*F(88,7*N)**8
    check("moment tail",0<upper<=F(88,7*32)**8/(16*m))
    check("near radius",F(88,7*N)<F(1,b))
    conditional = blocks*(h*h)**2*prob/m**2
    integrated = (blocks*h*h)**2*prob/m**2
    diagonal = (blocks*h)**2*prob/m**2
    check("split early",conditional<=F(h,m))
    check("split late",integrated==(1-F(1,b))**8)
    check("exact contact",diagonal==integrated/h**2)
    check("endpoint",N**8*F(4,N)**8==4**8 and
          N**8*F(44,7*N)**8==F(44,7)**8)

# Logarithms to base two of positive squared chord weights.
# The three perfect matchings partition the six edges at n=4.
for powers in product((-4,-1,0,2),repeat=6):
    matches = [powers[0]+powers[5],powers[1]+powers[4],powers[2]+powers[3]]
    check("matching",min(0,4*min(matches))<=sum(powers))
for power in range(-12,6):
    for r in range(1,5):
        check("pair",min(0,4*power)<=r*power)
print(dict(checks))
print(sum(checks.values()),"exact checks passed")
```

```text
{'isometry': 21, 'one permutation': 21, 'ordered mass': 21, 'density equality': 21, 'regular': 63, 'singular': 63, 'strict': 21, 'physical': 63, 'mean': 11, 'polarized': 11, 'support': 11, 'moment tail': 11, 'near radius': 11, 'split early': 11, 'split late': 11, 'exact contact': 11, 'endpoint': 11, 'matching': 4096, 'pair': 72}
4561 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
