# Independent technical review of signed overlap spectral windows

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18 at D01. Human operator Li Botao. Proof and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(7) and their stated expectation versions. No correction required.** The event is common to all thresholds and windows. The displacement bound is a site average. The two-sided count down to a sufficiently large fixed multiple of the hopping scale leaves individual zeros and lower inverse moments unresolved.

I authored the upstream geometric transport proof and contributed the loss observation credited in the earlier local spectral law §3. I previously reviewed rectangle moments, threshold erasure, exterior marks, complex profiles, ordinary degrees and related overlap and Wilson estimates. I checked the common event, spectral argument, signed multiplicities and kernels independently here.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `09354408b49420a6b1d13068710a6fbe1dc2d909` | `8ee9951121a55a45e6ed528322a2e055a1fe80ac` |
| Complex profiles | `dae532e0d6a7b6aa0b3e44a3f028aa7fb6b47b89` | `977a6c8e1c8f7f28a5d523df1306874375bae0b3` |
| Large-cutoff hypothesis | `9f30917a553489bac32e398470c63074301e2176` | `086e6bbdd7bd8343bd3e956e4169139793f4a3ec` |
| Contact norm | `91cc13bd33968907a2f582775495bc8efb1e1226` | `6361eefaa34631aa86c273d0fcef0a6724fcd7dd` |
| Ordinary degrees | `73f1663d80706c426cdded1631036dd4a1d85314` | `ff13c950c5dc9ff9c59bb3f41474ef447d84973f` |
| Calibrated low counts and sole parent | `f8dd948a26d5b5f3d54ac32842f25d98366efd69` | `2284ac3bfb5619ca4ee9f5c5e89d3170d7b353a8` |
| Reviewed commit | `dab382a842775a7eafcc665dd45bedab30ed8600` | `681d531381a03156318486c8c6a9cc1b6d1a38eb` |

Only the first two files were added at the reviewed commit. All paths are relative to `n1/research/overlap_adjoint_20261205`. The next seven rows match all direct manuscript pins. Every listed supplier and disclosure blob agrees with both the parent and input main.

| File | Git blob | SHA-256 |
|---|---|---|
| `overlap_spectral_windows_dec13.md` | `3297f2f010255e1e4d81b460b17a854f1e6c18b4` | `c5f490251a213877906cc50c4ffecdde1dbcf74f3e97bfd6d2a1fa4bbe6e02b6` |
| `check_overlap_spectral_windows_dec13.py` | `37cb860e6dd193d4ac2512950817bfbfcc660c1f` | `1629304ee3549cdf35a12c9cc68a23263010386e557f12fc71304c54770f5320` |
| `overlap_threshold_erasure_dec13.md` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `overlap_color_resolution_dec13.md` | `9e1b00a10c0d3b3d6d1eb0931b0969a01174264d` | `d30d90a9221cc888e77cbec10a41ac606e5a754d1ba664ed812f41e9429ea12b` |
| `overlap_local_spectral_law_dec13.md` | `e027e94043b32e7aaa3c0246715e8f3a5df6ae71` | `fbcc113e796fcbd7c01964f68812e10d9c1beac4b65de214403b04a7c5d5afe0` |
| `overlap_momentum_trace_dec13.md` | `91f4a6c1681606ccdc75c2fa8e0da525261d2b0c` | `4d52b602a520bf7b5f624a613e2675e5d90551157256c70f1cc7c8b65388adb8` |
| `overlap_resolution_fourth_dec13.md` | `d5a7f2ac563c08e315a742af23c68bcad7e8d632` | `d4ace8aace354583a6c2399a586174cd89994f15d19ab2395c264c4ea2872de6` |
| `overlap_all_rank_inverse_dec13.md` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `overlap_variational_counts_dec13.md` | `1af1e364563d6ac58782112b98aec6d471d609f7` | `c55ef9b36fedfce4a600f8236663cee996a47472bd2effa838013110e8a701d2` |
| `overlap_rectangle_moments_dec13.md` | `f4fdf8bd73c92870a4a1088abc7c4c8304ed86d8` | `8c274bc45ca92aa69351bcd904ad4470a7050229cde223c8636f5776e42cf823` |
| `overlap_binary_averages_dec13.md` | `2eb90057cda719ce3a56a4de5e4dcc1f8ca44e1f` | `8aa4881db5256a3ef4ed3f8a79cdc52d95e2dc6d4852cb7569fb0f0556bdf25e` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` | `1bfd20458d7970633b01c906f283b8c827e82816b45f1fab1a77919e1e013c93` |
| `overlap_mark_covariance_dec13.md` | `3051cc570a56d7e46d332fb29ac1939ac7c57ec1` | `c64c2a0869c3cdec9ba412ea789faab633e0c2ca133c820be9587e15aa597e5f` |
| `../november_majorana_transfer_20261201/wilson_geometric_transport_dec13.md` | `fcb2d4b887c2ed7efbdf3dcba47198cfdcbe9497` | `6eb8c7215fab9eeac35a4960aa20e6b704e06278bc5f933394d3aab6252b2aa8` |

KaTeX 0.16.21 parsed all 14 displayed and 133 inline manuscript expressions in strict mode.

## Common gauge event and the inverse estimate

Keep the full adjoint half overlap $D$, periodic links and spatial spin, antiperiodic time spin, positive Majorana exponent, smooth gauge collar, $N=32\cdot3^i$, $V=N^4$ and $\beta/\log N$ in a fixed compact positive interval for sufficiently large $N$. For $u_0=\sqrt{\log\beta/\beta}$ and $\sigma=1/[\beta(\log\beta)^2]$, the two relevant ratios are

$$
 \frac{N^3(1+\log\beta)}{V\sigma}
 =\frac{\beta(\log\beta)^2(1+\log\beta)}N\longrightarrow0,\qquad
 \frac{\beta^{-221/220}}\sigma
 =\frac{(\log\beta)^2}{\beta^{1/220}}\longrightarrow0 .
$$

With the $8V\sigma$ allowance of threshold erasure §2 the rectangle union costs at most $e^{-7V\sigma}$ in the pure law. Cauchy–Schwarz and coefficient laws (2)–(3) give an upper bound $\exp(-7V\sigma/2+CV\beta^{-221/220})$ under every mass in $[0,1]$ and every prescribed coefficient law through the free mean at mass $1/2$. At $b=N/32$, positivity in mark covariance §1 bounds the normalized terminal top probability by the sea probability at $x_b=2/(b+1)$ times the partition ratio $Z_{x_b}/Z_0$. Its logarithmic cost is at most $CV(x_b^2+x_b/\beta+\beta^{-221/220})$. The resulting failure probability is at most $e^{-V\sigma}$ in each law. These transfers use one gauge set. All later spectral choices are deterministic on that set.

The modified event still gives the fourth moment. In threshold erasure §2 and resolution fourth §§2–5 a rectangle of sides $d,l\le\sqrt\beta/\log\beta$ has $a=dl/\beta\le(\log\beta)^{-2}$. For $Y$ the squared fundamental chord and $T=C_0a\log\beta$, the exceptional second moment is at most $C a^2/(\log\beta)^2$. The remaining fourth moment costs at most

$$
 C\left[a^4+\frac{a^2 T^3}{(\log\beta)^2}\right]
 \le C' a^4(1+a\log\beta)\le C'' a^4.
$$

Weighting the exceptional fourth norm of the chord by $\sqrt{\log\beta}$ cancels the denominator in its fourth power. After the squared norm inequality the exceptional cost per averaging level is $C u_0^2/\log\beta$ over at most $C\log\beta$ levels. Thus the physical color rows $F(x)$ from the copy space retain their exact row square and the requisite second and fourth hopping moments.

For $A=\mathrm{chir}\,D$ and its free counterpart $A_{\rm f}$ on each copy, $A^2=D^\dagger D$. Tensor the rows with spin identity and put $R=AF-F A_{\rm f}$. Momentum trace (2) at zero operator mass gives $\|F P_p\|_{\rm HS}^2=12$ and $\|R P_p\|_{\rm HS}^2\le C u_0^2$ for an entire thermal momentum projection $P_p$. Here $\|\cdot\|_{\rm HS}$ is the Hilbert–Schmidt norm. The thermal half shift makes $A_{\rm f}$ invertible. All ranks (1) applies to any output projection, so for $\Pi_t=\mathbf1_{\{|A|\le t\}}$ and $k=\operatorname{rank}\Pi_t$,

$$
 \begin{aligned}
 \sqrt k=\|\Pi_tF\|_{\rm HS}
 &\le t\|\Pi_t F A_{\rm f}^{-1}\|_{\rm HS}
          +\|\Pi_t R A_{\rm f}^{-1}\|_{\rm HS}
 \le C(t+u_0)(kV)^{1/4},\\
 k&\le C Vt^4,\qquad
 \|\Pi_t R A_{\rm f}^{-1}\|_{\rm HS}^2
       \le C u_0^2\sqrt{kV}\le C V t^2 u_0^2\quad(t\ge u_0).
 \end{aligned}
$$

This proves (3) with the actual full free stack. It includes $k=0$ and requires no inverse of $A$.

## Free grid and multiplicities

For free momentum $p$ write $s(p)$ for the scalar singular value. With the scalar Wilson term $d_0$ of variational counts §4,

$$
 d_0=-1+\sum_{\mu\ \mathrm{coordinate\ directions}}(1-\cos p_\mu),
 \qquad s(p)^2=\frac12\left(1+
 \frac{d_0}{\sqrt{d_0^2+\sum_{\mu\ \mathrm{coordinate\ directions}}\sin^2 p_\mu}}\right).
$$

The denominator squared is at least one. A zero requires every sine to vanish and $d_0<0$, leaving only the origin. Taylor expansion on a fixed ball gives

$$
 \left|s(p)^2-\frac{|p|^2}{4}-\frac{|p|^4}{16}
       +\frac1{12}\sum_{\mu\ \mathrm{coordinate\ directions}}p_\mu^4\right|
 \le C|p|^6 .
$$

Along $p=r\omega$ with unit $\omega$, differentiating the smooth square gives $|\partial_r(s^2)-r/2|\le C r^3$. Hence $|s-r/2|\le C r^3$ and $|\partial_rs-1/2|\le C r^2$ for small $r>0$. The full gradient is bounded there. Choose $t_0$ so the needed levels lie on rays with derivative at least $1/4$.

Thermal grid cubes have side $2\pi/N$ and circumradius $2\pi/N$. For $u_0\le d\le t$, Lipschitz control enlarges a band at $t$ of width $2d$ by at most $C/N$ on each edge. Since $N u_0\to\infty$, radial integration costs at most $CV t^3d$ grid points, also for a band of twice the width. At $d\ge t/2$ one may instead count the entire sublevel through $4t$ in the window argument.

On four spins $A_{\rm f}(p)^2=s(p)^2 1$ and $\operatorname{Tr}_{\rm spin} A_{\rm f}(p)=0$ by tracelessness of chirality and its products with the four gamma matrices. Each sign has spin rank two. The diagonal site block of a momentum projection contributes $1/V$ times the spin projection and the color-copy identity. Since $F(x)F(x)^\dagger=1_3$ on color, the compressed multiplicity is

$$
 \frac1V\sum_{x\ \mathrm{sites}}2\,\operatorname{tr}(F(x)F(x)^\dagger)=6
$$

for one sign and twelve for both. Neither a further quartet factor nor the number of copies enters.

## Directed differences and the narrow logarithm

Write $P,E$ for the physical and free spectral projections of the same set, either the ball or the selected window. The coisometry gives two exact identities,

$$
 \begin{aligned}
 P-FEF^\dagger &=P F(1-E)F^\dagger-(1-P)F E F^\dagger,\\
 \operatorname{rank}P-\operatorname{Tr}(FEF^\dagger)
 &=\|P F(1-E)\|_{\rm HS}^2-\|(1-P)FE\|_{\rm HS}^2 .
 \end{aligned}
$$

For an incoming free band $E_d$ use output $P$. For an outgoing band apply the same estimates with $1-P$. In bases diagonalizing $A,A_{\rm f}$ the residual entry is $(\lambda-\nu)$ times the corresponding entry of $F$ at signed eigenvalues $\lambda,\nu$. The three window tests $T=A,-A,|A|$ all have spectral functions of Lipschitz constant one on the real line. On opposite sides of membership the distance of the free tested value to the nearer endpoint is therefore at most $|\lambda-\nu|$. A tied endpoint goes in the innermost band with the exact open-left, closed-right convention.

For distances below $u_0$ the two costs are at most $CVt^3u_0$ by the compressed momentum count. For distances in $[d,2d)$ with $d=2^l u_0$, use the band count and (3). Restrict to $s(p)\le2t$ for the ball or $s(p)\le4t$ for the window. For trace norm $\|\cdot\|_1$,

$$
 \begin{aligned}
 \|P F E_d\|_{\rm HS}^2
 &\le d^{-2}\|R E_d\|_{\rm HS}^2\le C V t^3u_0^2/d,\\
 \|P F E_d F^\dagger\|_1
 &\le\|P F E_d\|_{\rm HS}\|F E_d\|_{\rm HS}
 \le C V t^3u_0 .
 \end{aligned}
$$

Signed subprojections cost at most the full momentum in each positive squared norm. The squared leakage sums with $\sum_{l\ge0\ \mathrm{dyadic\ levels}}2^{-l}=2$. For the ball the operator sum has at most $C[1+\log(t/u_0)]$ terms.

Beyond the respective cutoff all free values are outside, with $|1-\lambda/\nu|\ge1/2$ on $P$. For the far free band $E_>$, (3) at $t$ or $2t$ gives

$$
 \begin{aligned}
 \|P F E_>\|_{\rm HS}^2
 &\le4\|P R A_{\rm f}^{-1}\|_{\rm HS}^2
 \le CVt^2u_0^2\le CVt^3u_0,\\
 \|P F E_> F^\dagger\|_1
 &\le\sqrt{\operatorname{rank}P}\|P F E_>\|_{\rm HS}
 \le C Vt^3u_0 .
 \end{aligned}
$$

This finishes (1) with $B_t=F\Pi_{t,\rm f}F^\dagger$ for the free ball $\Pi_{t,\rm f}$. For $u_0\le\Delta\le t$ and $2t\le t_0$, subtract the two ball **rank** estimates and use the free band count. The window rank, also for either sign separately, is at most $CVt^3(\Delta+u_0)\le C'Vt^3\Delta$. For $d>\Delta$ only incoming bands remain. Thus

$$
 \|P F E_d F^\dagger\|_1
 \le C Vt^3u_0\sqrt{\Delta/d}.
$$

Starting with the first $d>\Delta$, the resulting geometric sum is bounded by $(1-2^{-1/2})^{-1}$. Only the terms through $\Delta$ contribute to the logarithm, proving $1+\log(\Delta/u_0)$ in (5). The rank estimate has no logarithm.

## Counts and kernels

With grid density $V/(2\pi)^4$ and four-ball volume $\pi^2(2t)^4/2$, the leading ball count per $Vt^4$ is $6/\pi^2$. Its boundary thickness costs at most $C(t^3+N^{-1})$, proving (2) after (1). On a thin shell use $v=s(r\omega)$ and the radial derivative above to obtain

$$
 |r-2v|\le Cv^3,\qquad |r^3\,dr/dv-16v^3|\le Cv^5 .
$$

The leading density per $V t^3\Delta$ is $16\cdot2\pi^2 m_T/(2\pi)^4=2m_T/\pi^2$ for compressed multiplicity $m_T$. Integrating on $(t,t+\Delta]$ costs relative error at most $C(t^2+\Delta/t)$. The two boundaries cost $CVt^3/N$ grid points. Adding the directed rank error gives exactly the second line of (5), with no division of an accumulated ball Taylor error by the shell width.

For fixed displacement $z$, translations permute the sites. Composing inverse translation with blockwise norming contractions gives $\sum_{x\ \mathrm{sites}}\|X(x+z,x)\|_1\le\|X\|_1$ for any matrix $X$ on the fine space. In the compressed kernel the one-copy free spin block multiplies the color factor $F(x+z)F(x)^\dagger$. Its spin norm is at most $C t^3\Delta$ for a window by the free count. For the original ordered adjoint transport $U(x+z,x)$, orthogonality and translation at each hop give

$$
 \left[\frac1V\sum_{x\ \mathrm{sites}}
 \|F(x+z)-U(x+z,x)F(x)\|_{\rm HS}^2\right]^{1/2}
 \le C |z|_1 u_0 .
$$

Right multiplication by $F(x)^\dagger$ contracts, and the color row square is identity. For $|z|_1\le D_*/t$ with fixed $D_*$ the normalized cost is at most $C_{D_*}u_0/t\le C_{D_*}u_0/\Delta$. This proves (6) after (5). Each temporal wrap contributes a single minus sign because $e^{ip_{\rm time}N}=-1$. This sign is already in the one-copy free block. Color transport is periodic.

For the ball the free spin block is scalar. The earlier local law (2) uses the same cube estimate and the phase error $C |z|_1/N$. Its proof only needs $Nt\to\infty$ uniformly, which holds here. With seam sign $\eta(x,z)$ and the scaled Fourier integral $\Phi$ of §5, the scalar differs from $\eta(x,z)t^4\Phi(tz)$ by at most $C_{D_*}t^4[t^2+(Nt)^{-1}]$. Together with (1) and the path estimate this proves (7).

Off the event the projection and kernel costs before normalization are bounded by $CV$. Even the free inverse in (3) has $\|F A_{\rm f}^{-1}\|_{\rm HS}^2=12\sum_{p\ \mathrm{thermal\ momenta}}s(p)^{-2}\le CV$ by dyadic counting from the thermal gap. All normalized losses are absorbed by $e^{-V\sigma}$ since $t,\Delta\ge u_0$. At $t=C_0 u_0$ the relative ball error is bounded by $C[C_0^{-1}+C_0^2u_0^2+(NC_0u_0)^{-1}]$. Large fixed $C_0$ gives two-sided order control. A vanishing relative error follows when $u_0/t\to0$ and $t\to0$. The results do not exclude exact zeros or give a fixed-$Nt$ limit.

## Replays

The following submitted check ran from the repository root using Python 3.13.2.

```sh
set -e
rev=dab382a842775a7eafcc665dd45bedab30ed8600
sub=n1/research/overlap_adjoint_20261205
git show -s --format='%H %T %P' "$rev"
git diff-tree --no-commit-id --name-status -r "$rev"
for f in overlap_spectral_windows_dec13.md check_overlap_spectral_windows_dec13.py
do
    git rev-parse "$rev:$sub/$f"
    git show "$rev:$sub/$f" | shasum -a 256
done
git show "$rev:$sub/check_overlap_spectral_windows_dec13.py" | python3 -I -B -
```

```text
dab382a842775a7eafcc665dd45bedab30ed8600 681d531381a03156318486c8c6a9cc1b6d1a38eb f8dd948a26d5b5f3d54ac32842f25d98366efd69
A	n1/research/overlap_adjoint_20261205/check_overlap_spectral_windows_dec13.py
A	n1/research/overlap_adjoint_20261205/overlap_spectral_windows_dec13.md
3297f2f010255e1e4d81b460b17a854f1e6c18b4
c5f490251a213877906cc50c4ffecdde1dbcf74f3e97bfd6d2a1fa4bbe6e02b6  -
37cb860e6dd193d4ac2512950817bfbfcc660c1f
1629304ee3549cdf35a12c9cc68a23263010386e557f12fc71304c54770f5320  -
Overlap spectral windows: 201409 exact checks passed
```

For an independent test I used SymPy 1.14.0. The four-by-sixteen complex Fourier frame in the code is scaled by 20. A separate Fourier dual divided by two is unitary. I checked the two directed terms, the dual bound with both the input mass and the output rank, and the difference between total leakage and the squared Hilbert–Schmidt error. For $B=FEF^\dagger$ this difference is $\operatorname{Tr}(B-B^2)$. The synthetic spectra include tied edges, both signs, zero modes and far bands.

For the physical 32-site time grid at zero spatial momentum I used integer Laurent polynomials modulo $X^{64}+1$ with $X=e^{i\pi/64}$. An odd integer $j$ gives $p_{\rm time}=\pi j/32$. The code works on one of two identical spin blocks. Its `a` is $2s(p)$ and `U` is $2A_{\rm f}(p)/s(p)$ there. Multiplying by $2s(p)$ checks the free symbol directly. The matrices $2\,1\pm U$ are four times the signed projections. Temporal orthogonality and both wrap directions are exact in the same ring. The separate color test uses rows scaled by five, periodic noncommuting rotations and both travel directions. The final tests check the dyadic majorant, the symbolic fourth-order coefficients and the two volume constants.

```python
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from sympy import Matrix, eye, diag
from sympy.polys.domains import ZZ_I

counts = Counter()
def ck(k,b):
    if not b:
        raise ArithmeticError(k)
    counts[k] += 1

# A rectangular complex Fourier frame with different row rotations.
u = [ZZ_I(1,0),ZZ_I(0,1),ZZ_I(-1,0),ZZ_I(0,-1)]
def bar(x):
    return ZZ_I(x.x,-x.y)
def sq(x):
    return int(x.x*x.x+x.y*x.y)
rows = range(4)
cols = range(16)
M = [[u[(i*j+(i//2)*(j//4))%4] for j in cols] for i in rows]
W = diag(Matrix([[3,4],[-4,3]]),Matrix([[4,3],[-3,4]]))
X = [[sum(int(W[i,k])*M[k][j] for k in rows) for j in cols] for i in rows]
d2 = 400
def gram(J):
    return [[sum((X[i][j]*bar(X[k][j]) for j in J),ZZ_I.zero) for k in rows] for i in rows]
def diagonal(A):
    return sum(int(A[i][i].x) for i in rows)
ck('rows',gram(cols)==[[ZZ_I(d2*int(i==k),0) for k in rows] for i in rows])
dual = [[u[(i*k)%4] for k in rows] for i in rows]
ck('dual',all(sum(dual[i][j]*bar(dual[k][j]) for j in rows)==ZZ_I(4*int(i==k),0)
              for i,k in product(rows,repeat=2)))

def compare(t,w,h,mode,lam):
    vals = [1,max(1,t-h),t,t+w,t+w+h,2*t,4*t,4*t+1]
    nu = [-z for z in vals]+vals
    def value(z):
        return mode*z if mode else abs(z)
    def keep(z):
        return t<value(z)<=t+w if w else abs(z)<=t
    def far(z):
        return abs(z)>(4 if w else 2)*t
    rank = sum(map(keep,lam))
    B = gram([j for j in cols if keep(nu[j])])
    C = [[d2*int(i==k and keep(lam[i]))-B[i][k] for k in rows] for i in rows]
    bins = defaultdict(list)
    for j,z in enumerate(nu):
        gap = min(abs(value(z)-t),abs(value(z)-t-w))
        k = (gap//h).bit_length()
        bins[far(z),keep(z),0 if not k else h*2**(k-1)].append(j)
    directed = [[ZZ_I.zero]*4 for i in rows]
    trace = leak = 0
    for (remote,inside,d),J in bins.items():
        H = gram(J)
        active = [i for i in rows if keep(lam[i])!=inside]
        cost = sum(sq(X[i][j]) for i in active for j in J)
        mass = diagonal(H)
        if remote:
            ck('far',not inside and cost<=4*sum(
                F(sq(X[i][j])*(lam[i]-nu[j])**2,nu[j]**2)
                for i in active for j in J))
        elif d:
            ck('gap',all(abs(lam[i]-nu[j])>=d for i in active for j in J))
            ck('residual',cost*d*d<=sum(sq(X[i][j])*(lam[i]-nu[j])**2
                                        for i in rows for j in J))
        else:
            ck('edge',cost<=mass)
        A = [[H[i][k] if i in active else ZZ_I.zero for k in rows] for i in rows]
        polar = sum(bar(dual[i][k])*A[i][k] for i,k in product(rows,repeat=2))
        ck('dual-band',sq(polar)<=4*cost*min(mass,len(active)*d2))
        if w and d>w:
            ck('narrow',not inside and len(active)==rank)
        sign = -1 if inside else 1
        for i,k in product(rows,repeat=2):
            directed[i][k] += sign*A[i][k]
        trace += sign*cost
        leak += cost
    ck('operator',C==directed)
    ck('trace',trace==rank*d2-diagonal(B))
    ck('defect',sum(sq(x) for r in C for x in r)==
       d2*(leak-diagonal(B))+sum(sq(x) for r in B for x in r))

for h in (1,3):
    for t in (h,3*h,13*h):
        for w,mode in [(0,0)]+[(w,m) for w in sorted({h,(t+h)//2,t}) for m in (-1,0,1)]:
            for lam in ((0,0,0,0),(-t,t,-t-w,t+w),(1,t+1,4*t+1,-4*t),
                        (-t-1,-t-w-1,t+w+1,2*t)):
                compare(t,w,h,mode,lam)

# Exact residues of Laurent polynomials at X=exp(i*pi/64).
def poly(items):
    r = Counter()
    for n,v in items:
        q,k = divmod(n,64)
        r[k] += (-1 if q%2 else 1)*v
    return {k:v for k,v in r.items() if v}
def mon(n,v=1):
    return poly([(n,v)])
def add(*ps):
    return poly((k,v) for p in ps for k,v in p.items())
def mul(a,b):
    return poly((i+j,x*y) for i,x in a.items() for j,y in b.items())
def sc(c,p):
    return mul(mon(0,c),p)
def mm(A,B):
    return [[add(*(mul(x,y) for x,y in zip(r,c))) for c in zip(*B)] for r in A]

for j in range(-31,32,2):
    eps = 1 if j>0 else -1
    a = add(mon(32+j,-eps),mon(32-j,eps))
    b = add(mon(32+j,eps),mon(32-j,eps))
    U = [[a,b],[sc(-1,b),sc(-1,a)]]
    g = add(mon(0,2),mon(2*j,-1),mon(-2*j,-1))
    r = add(mon(2*j),mon(-2*j,-1))
    ck('symbol',[[mul(a,x) for x in row] for row in U]==
       [[g,r],[sc(-1,r),sc(-1,g)]])
    for sign in (-1,1):
        B = [[add(mon(0,2*int(i==k)),sc(sign,U[i][k]))
              for k in range(2)] for i in range(2)]
        ck('spin',mm(B,B)==[[sc(4,x) for x in row] for row in B])
        ck('six',sc(2*3,add(B[0][0],B[1][1]))==mon(0,24))
    for x,z in product(range(32),range(-15,16)):
        wraps,y = divmod(x+z,32)
        ck('seam',mon(2*j*(y-x))==mon(2*j*z,-1 if wraps%2 else 1))
for j,k in product(range(-31,32,2),repeat=2):
    ck('thermal',add(*(mon(2*x*(j-k)) for x in range(32)))==mon(0,32*int(j==k)))

# Color rows, periodic links, and both directions of the shortest run.
U = Matrix([[0,1,0],[0,0,1],[1,0,0]])
V = diag(-1,-1,1)
O = [U if x%3 else V for x in range(32)]
Y = [(3*U**(x%3)).row_join(4*V**(x%2)) for x in range(32)]
def norm(T):
    return sum(z*z for z in T)
for Q in Y:
    ck('color',Q*Q.T==25*eye(3))
cost = sum(norm(Y[(x+1)%32]-O[x]*Y[x]) for x in range(32))
for z in range(-15,16):
    acc = loss = 0
    for x in range(32):
        y,H = x,eye(3)
        for step in range(abs(z)):
            if z>0:
                H,y = O[y]*H,(y+1)%32
            else:
                y = (y-1)%32
                H = O[y].T*H
        acc += norm(Y[y]*Y[x].T-25*H)
        loss += norm(Y[y]-H*Y[x])
    ck('path',acc<=25*loss<=25*z*z*cost)

for width in range(1,130):
    start = width.bit_length()
    upper = F(0)
    for i in range(start,start+64):
        term = F(3,4)**(i-start)
        ck('tail',term*term>=F(width,2**i))
        upper += term
    ck('sum',upper<4)

from sympy import symbols, series, sqrt, expand, integrate, pi
r,t,w = symbols('r t w')
for v in ((1,0,0,0),(2,-1,1,-1),(1,1,1,1),(0,3,-4,0)):
    a = sum(x*x for x in v)
    c = sum(x**4 for x in v)
    d0 = -1+a*r**2/2-c*r**4/24
    sin2 = a*r**2-c*r**4/3
    z = series((1+d0/sqrt(d0**2+sin2))/2,r,0,6).removeO()
    ck('symbol-series',expand(z-a*r**2/4-r**4*(F(a*a,16)-F(c,12)))==0)
vol = 2*pi**2*integrate(r**3,(r,0,2*t))/(2*pi)**4
ck('ball',12*vol==6*t**4/pi**2)
for m in (6,12):
    shell = expand(m*(vol.subs(t,t+w)-vol))
    ck('shell',shell.coeff(w,1)==2*m*t**3/pi**2)

print(' '.join(f'{k}={v}' for k,v in counts.items()))
print(sum(counts.values()), 'independent exact checks passed')
```

```text
rows=1 dual=1 edge=360 dual-band=1396 gap=736 residual=736 far=300 operator=192 trace=192 defect=192 narrow=672 symbol=32 spin=64 six=64 seam=31744 thermal=1024 color=32 path=31 tail=8256 sum=129 symbol-series=4 ball=1 shell=2
46161 independent exact checks passed
```

These are separate finite diagnostics. No physical gauge simulation, formal verification, external human refereeing, milestone or score change is claimed.

Signed by OpenAI Codex GPT-6 `/root/overlap_review`, under Li Botao.
