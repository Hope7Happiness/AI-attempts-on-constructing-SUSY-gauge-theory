# Technical review of the Wilson complex mass disks and normalized sources

[Issue 270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`, Wilson–Majorana C14 and C18 at B08. Human operator Li Botao. [Submitted argument](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270#issuecomment-7670618548) by Li Botao and ChatGPT GPT-6.2. Enlarged radius and repository diagnostic by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted the submitted disk and the enlarged result (1)–(6). No blocking, major or minor error found.** Both give absolute integral bounds on the full normalized source derivatives. The larger radius uses a common exponential in the comparison. Its cancellation preserves the original quotient. Neither radius gives a fixed complex neighborhood in the limit.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `35acdbb7e3b8adbaa034f16573adc366e185650c` | `9a2423dbf1956b29d46cfd502b2df813042593a7` |
| Direct parent | `26a6c790b7e952bcc7b90f3b8778d09381e4dbc5` | `226620f8353419346917807385d9b05011ff047f` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/dbeaf07ba9c11d34c27a4ee90c1296db2e5102ad) | `dbeaf07ba9c11d34c27a4ee90c1296db2e5102ad` | `d82c9aca071eae7c9eced38959c8784bc62a9b2b` |

The supplied copy `work/github_7670618548.txt` has 4,893 bytes, Git blob `3f6ea5c9471a0ea9076a9ff3c182b825defae0ee` and SHA-256 `e711bf06ced64bd5a922544b02c6d7d590d167690776f0b5ad888ce4c342dc76`. Its exterior, shifted winding and thermal discrepancy pins match both input main and the reviewed tree. All four proof citations in the enlarged argument match the reviewed tree. I reviewed the supplied comment copy. The separate joint issue diagnostic is excluded.

| File relative to `n1/research/november_majorana_transfer_20261201` | Git blob |
|---|---|
| `wilson_centered_disk_dec13.md` | `8e130a0c9e65474c33d31d15c5fa66745ce104d8` |
| `wilson_exterior_edge_dec13.md` | `f3d78af4382a42ef9dcbe48d0dbc83b989024a2d` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` |
| `wilson_angular_moment_dec13.md` | `8c61d191f92e930d7d02bc487107a062a5aeb294` |
| `wilson_covariant_edge_dec13.md` | `be16e92015dd5c80f91023adca936f9ce0fb6647` |
| `wilson_cap_slopes_dec13.md` | `9f092de01a8e055852fca9d999021e825214418d` |
| `wilson_thermal_discrepancy_dec13.md` | `94bf1cf37b86a1dd1815054983c4fd7a0edc0ebe` |
| `../joint65_20261211/thermal_mass_response_dec12.md` | `8ce6b397e8c87036f9fdb1c252c96a0a04980f4c` |
| `check_wilson_centered_disk_dec13.py` | `3477efa94b6ea00fddb51317fd61bbcee9b0f9f6` |
| `check_wilson_exterior_edge_dec13.py` | `d61f68ea35c88deeff1c9156551cf0768d7cc511` |
| `check_wilson_shifted_winding_dec13.py` | `d0bbc3f6d0a37a2b6bbd03ce0fc57680ed1c0c8f` |
| `check_wilson_angular_moment_dec13.py` | `55d37ae032a155ee881165f2b88b2dcca1ab5dd5` |
| `check_wilson_covariant_edge_dec13.py` | `8f1b6d8c4b2359642d0c5683601472ce347a3806` |
| `check_wilson_cap_slopes_dec13.py` | `ce47c52484876997eaf834060d7fc2b4fcdc7ddf` |
| `check_wilson_thermal_discrepancy_dec13.py` | `82c242adf51af8d88c946c9b4054ed16b9375f74` |
| `../joint65_20261211/check_thermal_mass_response_dec12.py` | `ad342112592fed786a071c9de99d36b4fa8a0c87` |

## Complete ordered coefficients

Take $V=N^4$, $n=6V$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval. The original density $p_\eta(z)=\operatorname{Pf}(-CD_W^\eta(z))/\operatorname{Pf}(C)$ uses charge $C$, complex additive mass $z$ and any of the sixteen real spin choices $\eta$. The partition $Z_\eta(z)$ integrates this over $d\mu_{\rm g}=e^{-S_W/g^2}dU$ with product probability Haar measure. The matrix has $2n$ coordinates. The coefficient $J^\eta_{2h}(z)$ with $2h$ ordered rows, $0\le h\le n$, has degree at most $n-h$ in $z$ by saturation of the Berezin integral.

For one link the two directed hops combine by transposition. The rank-two spin projector gives two bilinears whose exponentials use minors of the same adjoint rotation. Its three-dimensional determinant is one and its cofactors are entries. Each bilinear therefore costs at most one rotation entry after reduction. This proves degree at most four in that link's quaternion, including all complementary minors. Complex mass, subtraction and multiplication by a scalar depending only on mass preserve this bound.

I use exterior (3) at fixed $0<c<c'<1/320$, with the common free-boundary box event $G$ at $c'$ and $\varepsilon=V e^{-b_{c'}/g^4}\to0$. The supporting linear functional estimate applies to the array of coordinate coefficients before testing the rows. Taking the supremum over the prescribed unit lists defines a fixed seminorm even if the optimizer varies with the links. Quotienting its kernel permits absorption with the same $\varepsilon$ through $h=n$. A zero seminorm integral is immediate. The row families are compact, being finite unions over support masks. Their suprema are measurable.

For real $|m|\le1/2592$ let $b=m+c g^2>0$, $a=\log(1+b)$ and $D=1/[(c'-c)g^2]$. On $G$ the Hermitian part at $m$ is at least $(b+D^{-1})1$. Exponential conjugation along one axis with adjacent log weights differing by at most $a$ costs at most $e^a-1=b$ by the complementary hop projections. For $w=z-m$ with $|w|\le1/(2D)$ the inverse norm is therefore at most $D/(1-D|w|)\le2D$. The site diagonal charge is unitary. Taking the log weight to be $a$ times cyclic distance from the second support gives the cross norm $2D e^{-as}$ at separation $s$.

The ordered covariance $(CD_W^\eta(z))^{-1}$ is complex skew. On orthonormal rows its compression has norm at most $2D$, so the Pfaffian modulus is at most $(2D)^h$ by squaring and bounding the determinant. Orthonormalization of the original unit rows contributes volume at most one. Dependent rows give zero. For odd lists of lengths $l,2h-l$ with $s>0$ interpolate both cross blocks by the same scalar in $[0,1]$. Erasure averages the matrix with its block sign conjugate, preserving the norm bound. The Pfaffian starts at zero. Its derivative has $l(2h-l)$ terms of size at most $2D e^{-as}(2D)^{h-1}$. Thus (2) holds with $H=l(2h-l)e^{-as}$, also at $s=0$ by the unrestricted estimate with $H=1$. At saturation separated odd lists actually vanish, since each disjoint site support has even capacity and the two odd lengths sum to the full dimension.

## Submitted radius

At a real spin choice the real Pfaffian is positive on $G$ by continuation from large positive mass, with leading coefficient $(-1)^n=1$. Real absorption gives $Z_\eta(m)\ge(1-2\varepsilon)\int |p_\eta(m)|\,d\mu_{\rm g}>0$. On $G$,

$$
 \partial_z\log p_\eta(z)=\tfrac12\operatorname{Tr}D_W^\eta(z)^{-1},
 \qquad
 \left|\partial_z\log p_\eta(z)\right|\le2nD .
$$

At $|w|\le1/(32nD)$ the log change is at most $1/16$. Since $e^u<1/(1-u)$ for $0<u<1$, the relative change is below $1/15$. Absorb the difference polynomial itself to obtain

$$
 \int |p_\eta(m+w)-p_\eta(m)|\,d\mu_{\rm g}
 \le\frac{Z_\eta(m)}{15(1-\varepsilon)(1-2\varepsilon)}
 \le\frac{2}{15}Z_\eta(m),\qquad
 |Z_\eta(m+w)|\ge\frac{13}{15}Z_\eta(m).
$$

For $\varepsilon\le1/8$ the normalized source factor multiplying $H(2D)^h$ is at most $16/[13(1-\varepsilon)(1-2\varepsilon)]\le512/273<4$. No inverse is taken on $G^c$. This proves the submitted comparison for all source degrees.

## Three real masses and all spin signs

Take $r>0$ with $2Dr\le1$, $2nD^2r^2\le1$. At $x=m,m\pm r$ the Hermitian lower bound on $G$ is at least $b+1/(2D)$, even when $b<r$. Each free-boundary box allows removal of every flat unit seam phase. The event is therefore independent of the seam and of these three masses.

For a complex seam variable $w$ the determinant is a reciprocal Laurent polynomial of degree at most $6N^3$ in each direction by the seam ranks and charge transposition. Distributing the modulus through the $N$ layers costs at most $\exp(\lvert\log|w|\rvert/N)-1$ in operator norm. For $q=(1+1/(2D))^{-N}$ this excludes roots in the open annulus $q<|w|<q^{-1}$. Only the two real signs need Pfaffians. The square roots at these signs are positive. Comparing reciprocal root pairs along at most four axes gives, for the physical thermal choice denoted by $1$,

$$
 |\log(p_\eta(x)/p_1(x))|
 \le24N^3\log\frac{1+q}{1-q}\le96N^3q=o(1).
$$

Here $N/D$ dominates $\log N$. The absolute integral on $G^c$ costs at most $\varepsilon/(1-\varepsilon)$ times the positive integral on $G$ for each real choice. Thus $\int_G p_\eta(x)\,d\mu_{\rm g}$ and $Z_\eta(x)$ both equal $(1+o(1))Z_1(x)$ uniformly. This argument still holds just outside the cap because the box input and the polynomial degree are independent of mass.

## Pressure and the centered moment

Write $P_{\rm f}(x)$ for the physical thermal identity-link Pfaffian. The cap slope theorem bounds the difference of log slopes in $\tau=\log(1+x)$ by $CV\beta^{-2/3}$ on a fixed enlargement. The conversion to additive slopes divides by $1+x$. The thermal grid has a temporal shift $\pi/N$ for either parity. Its free singular value $q_x(k)$ satisfies $q_x(k)^2\ge x^2+c|k|^2$, and at most $CVu^4$ grid points have $|k|\le u$. The second additive derivative is bounded in modulus by $6\sum_{k\ \mathrm{thermal\ momenta}}q_x(k)^{-2}\le CV$, using six pairs per momentum. This uses the grid calculation for arbitrary sides, independently of any special sequence in the joint pressure theorem.

Set $\gamma=\partial_m\log P_{\rm f}(m)$. Integrating the slope error and the free curvature gives

$$
 |\log Z_1(m\pm r)-\log Z_1(m)\mp\gamma r|
 \le CV(\beta^{-2/3}r+r^2).
$$

For $r=2048\kappa\beta^{2/3}/V$ the right side is at most $2048C\kappa+O(\kappa^2\beta^{4/3}/V)$. Choose fixed $\kappa>0$ sufficiently small, then $N$ large. In particular

$$
 2Dr=\frac{1024\kappa\beta^{5/3}}{(c'-c)V},\qquad
 2nD^2r^2=\frac{3\cdot2048^2\kappa^2\beta^{10/3}}{4(c'-c)^2V}.
$$

Both vanish. This proves (3) with the neighboring masses inside the fixed enlargement.

For the mass displacement $w=z-m$ on $G$ take $Y=\partial_m\log p_\eta(m)-\gamma$, real. The second log derivative is $-\operatorname{Tr}(D_W^\eta(m+w)^{-2})/2$, of modulus at most $4nD^2$. The analytic log starting from zero satisfies

$$
 \log\left(e^{-\gamma w}\frac{p_\eta(m+w)}{p_\eta(m)}\right)
 =wY+E(w),\qquad |E(w)|\le2nD^2|w|^2\le|w/r|^2 .
$$

At the two real endpoints use $e^{r|Y|}\le e^{rY}+e^{-rY}$ and $e^{-E(\pm r)}\le e$ to get

$$
 \frac{\int_G p_\eta(m)e^{r|Y|}\,d\mu_{\rm g}}{Z_\eta(m)}
 \le e\,\frac{e^{-\gamma r}Z_1(m+r)+e^{\gamma r}Z_1(m-r)}
                 {Z_1(m)}(1+o(1))
 \le 2e^2(1+o(1))\le20 .
$$

On $|w|\le d=r/2048$ the modulus of the analytic logarithm is at most $(1+r|Y|)/2048$. Convexity gives $e^{u/2048}-1\le(e^u-1)/2048$ for $u\ge0$. Absorb the centered difference, which is polynomial in the links at every fixed $w$. Its integrated absolute value divided by $Z_\eta(m)$ is bounded by

$$
 \frac{20e}{2048(1-\varepsilon)}<\frac{15}{448}<\frac18 .
$$

Hence $|e^{-\gamma w}Z_\eta(m+w)|\ge7 Z_\eta(m)/8$. Multiply (2) by $|e^{-\gamma w}|$, absorb the source array and divide by the centered partition modulus. The remaining constant is

$$
 \frac{8}{7(1-\varepsilon)}
       \left(\frac1{1-2\varepsilon}+\frac18\right)
 \le\frac{40}{21}<4 .
$$

The scalar exponential cancels. The enlarged radius divided by the submitted radius equals $32nDd=48\kappa\beta^{5/3}/(c'-c)$. Equation (6) only controls the centered difference.

## Differentiation and separation

For either radius $d$ use the scalar Cauchy formula on its circle for every fixed row list. The quotient is holomorphic on a neighborhood of the closed disk. Move the list supremum inside the absolute contour integral, then integrate in the links. This costs $j!d^{-j}$ for derivative order $j$ and proves (1), including $h=0$. At $h=n$ the source numerator is the row determinant divided by $\operatorname{Pf}(C)$. Its normalized first derivative is $-J^\eta_{2n} Z_\eta'/Z_\eta^2$, even though its numerator is constant. A bounded mass-independent gauge spectator costs at most one. Moving rows require their own product-rule terms.

For $m\ge-c_0g^2$ with fixed $0<c_0<c$, $a\ge\log(1+(c-c_0)g^2)\ge C/\log N$ for some $C>0$. For fixed $j,h$ and $s/(\log N)^2\to\infty$, $as/\log N\to\infty$ while the remaining log cost is $O_{j,h}(\log N)$. This proves decay faster than every inverse power for either radius. It supplies no physical Ward sign, normalized Ward quotient, critical trajectory or uniform estimate for arbitrary growing derivative orders.

## Executed checks

```sh
set -eo pipefail
base=35acdbb7e3b8adbaa034f16573adc366e185650c
rev=dbeaf07ba9c11d34c27a4ee90c1296db2e5102ad
sub=n1/research/november_majorana_transfer_20261201
joint=n1/research/joint65_20261211
git merge-base --is-ancestor "$base" "$rev"
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_wilson_{centered_disk,exterior_edge,shifted_winding,angular_moment,covariant_edge,cap_slopes,thermal_discrepancy}_dec13.py "$joint/check_thermal_mass_response_dec12.py"; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
```

Ancestry and both whitespace checks passed. Only the new proof and diagnostic were added over the direct parent. The target passed **14,629** exact assertions. The seven supplier replays passed **122,262**, **96,722**, **15,820**, **84,039**, **31,158**, **25,403** and **97,803** checks in command order. The target recurrence is a scalar polynomial test through Taylor order fourteen. Its synthetic cases with $h>n$ have no role in the physical source range. The moment in (5) uses the two-sided pressure proof above.

Independent checks used `python3 -I -B -`.

* Seed $2701317$ gave two twelve-coordinate skew pencils with six paired sites on a circle, charge blocks with upper entry one, diagonal skew coefficients $3+i/8$ for site $0\le i<6$ and nearest-neighbor entries in $\{\pm1/16,\pm1/8\}$. A third block pencil had coefficients $0,1,1,1,1,-1$ at the center. Its vacuum vanishes there. The three weights were $1,2,1/10000$. At displacements $\mathrm i/192$ and $(\pm3+4\mathrm i)/(5\cdot8192)$, all **2,048** even coordinate subsets gave **12,288** exact Gaussian-rational Wick identities against signed complementary Pfaffians and **6,144** integrated bounds. I used $D=1$, $e^a=9/8$ and all disjoint odd support splits. Formal division and the independently expanded geometric inverse of the total partition agreed in **61,440** coefficient comparisons through order nine, including saturation.
* **10,455** further rational checks covered the constants, Laurent factors for all sign patterns on sides $3,4,5,8,17,32,63$, and a signed scalar pressure test. For $N=2^p$, $1\le p\le12$, take $D=1$, $r=1/(4N^2)$, $\gamma=n(1-r)$ and the three densities $(1+w)^n$, $(1+(1-2r)w)^n$, $w^2(w-1)(1+w)^{n-3}$ with equal weights. The first two give $r|Y|=3/8$ and $2nr^2=3/4$. I used $|\log(1+u)-u|\le |u|^2/[2(1-|u|)]$ for $|u|<1$ and the third density's ratio to the first bounded by $|w|^2(1+|w|)/(1-|w|)^3$. At $w=r/2048$ the uncentered ratio exceeds $9/8$ for all nine cases $N\ge16$ while the centered absolute error stays below $1/8$ throughout the disk. This tests the scalar comparison separately from the lattice pressure theorem.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
