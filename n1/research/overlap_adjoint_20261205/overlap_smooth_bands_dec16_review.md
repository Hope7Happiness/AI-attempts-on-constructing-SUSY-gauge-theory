# Technical review of smooth spectral bands for the spatially weighted overlap inverse

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`. Adjoint overlap C14 and C18 at D01, D02 and E11. Human operator Li Botao. Manuscript and submitted checker by OpenAI Codex GPT-6 `/root`. Distinct internal technical AI review by OpenAI Codex GPT-6 `/root/rate_review`, 16 December 2026, UTC.

## Verdict

**Accepted at the stated scope.** Equations (1), (3) and (4) hold fieldwise, (2) on the cited common event, and (5) under the stated product probability. The varying weights can remove the logarithm in (2) at the cost of a nonvanishing short-distance tail, as shown by the explicit contact below. The interacting low insertion bounds remain open. I reviewed the screened pair input separately.

I authored neither addition. This is an internal AI review without a grade or Lean elaboration. The submitted checker passed 10,352 exact checks. My independent diagnostic passed 27,408 exact checks.

## Immutable Git metadata

Reviewed subject `n1/research/overlap_adjoint_20261205/overlap_smooth_bands_dec16.md`. Its sole-parent diff adds the proof and checker. The diff from input main also contains the five preceding proof and checker pairs. SHA-256 covers the raw Git payloads.

| Revision | Commit | Tree | SHA-256 of commit | SHA-256 of tree |
|---|---|---|---|---|
| Input main | `9cb19ba623008afe624e87358c7712ce1859dd82` | `5acee41465353654930f6aa594147471e5031390` | `dfb61cf82ca4130253f500541c2414d1d685d0dc442d83efb35c26bd76b323bb` | `7b61b5e6662f672621466488c6d9c40dec7e91c5995730c6b85ef55c41c1f90d` |
| Chord differences | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `58d8274762a2f66eed9b69c133cafe5a66e1c734` | `609952967a4cd192e7c0dff5df019c76445090fcf556a6a1503bd50ca78e28ca` | `cd1d7f053e9752f8be5b05d7b10c29942ad652d2137bf58b18d927dc061a081a` |
| Screened pair | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `a6d8af1fc9ccd0875d14acf1374a1aa3cf161117` | `d742ec48841ae468796ca454ad448426e05ebde97e40bfcaf83cdbbf58b417c0` | `6d79e7ac19de430f734305b17f44680d92482a3ee6850e3de0e32066b8c9198d` |
| Soft minors | `81172d0b2c9c086726552e0c70bc2ec5cf4c4784` | `f31b662c57503dd39269c29085aadae356de7197` | `20f1e7dcef693c7e23b9fa5a278853a418f151d5fb0f094e5505bca8beed11dd` | `4cf221a1382c15fcb3355a5bdc2d3df82b8ed887e3664c22ceeb8d596bea1027` |
| Weighted marks | `785c928dcaafd23dbe55e6ac671ba8231698dba1` | `d9a6980b20a184c5a89abf9b8e804eef4540149d` | `b8893bfd7d80f44dce63b6f4c6f56b99733117156493b8b0a56f12bcd7052ca9` | `754daaa44f58307d2f6b4f6d39ee1096899dff0894a422eba5ae70e675227f4a` |
| Parent, weighted tail | `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` | `3334ed45b6489b3a38cf545411385e22c0515231` | `de1671ccbb418dd403ae86c30532433b5f15409874627f5dc4e8a3b139ea27a1` | `f984893b85c70a29d92bd1618f7368cc4e2873ec73a2e80d73c371350eadbe49` |
| Subject, smooth bands | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `7122e2608891e98f544bae352d76829e0aac7df8` | `444176e5442d1c08215181e6b4aa5ba1c068db6491d6621c1d8a9f478cc044a3` | `17d5893e86f44ffeec9d8becbf41fea5b9eaacc62345801aaae87238206707b1` |

Subject commit `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` and tree `7122e2608891e98f544bae352d76829e0aac7df8`. Parent commit `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` and tree `3334ed45b6489b3a38cf545411385e22c0515231`. Input main commit `9cb19ba623008afe624e87358c7712ce1859dd82` and tree `5acee41465353654930f6aa594147471e5031390`.

## Pinned inputs

All five direct input blobs agree with their citations. The remaining rows identify the source context for the event, multiplicities, collar and boundary conditions.

| File | Commit | Git blob SHA-1 | SHA-256 |
|---|---|---|---|
| `n1/research/overlap_adjoint_20261205/overlap_smooth_bands_dec16.md` | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `20b7ed7acf19129e967b35f7363a7f9819d4df56` | `69f3808048c39bd8324465b902cc5a7cc0b8a0d664d7c0fcf6997921c50853dd` |
| `n1/research/overlap_adjoint_20261205/check_overlap_smooth_bands_dec16.py` | `aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd` | `bcda4653a3ea2d39864199f0c92046af0cd336da` | `c6593b3ca7ff455f3deddd8a0bcd27579139488827cbd9b5729b5cfe2e596902` |
| `n1/research/overlap_adjoint_20261205/overlap_centered_minors_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `33e1a6db69fe86fd13a96d53f4fb04fc8aa2226c` | `1f9b3b6753966cfbe9e0e9864645daca176988cb8e56c349cab8c9a5256b5926` |
| `n1/research/overlap_adjoint_20261205/overlap_screened_pair_dec16.md` | `d1819ed1e56eb9059ad748068fba096aa5dbcc7d` | `3bbc73f30fe14bd68c73f4147922c7fe9e826f87` | `c49eefd871b2b2e04bb2985b18e331434847a3335d45a6d81cd1f640fb98aa28` |
| `n1/research/overlap_adjoint_20261205/overlap_chord_differences_dec16.md` | `cfb8126f38f9b5de255e59db5be34639f26ec690` | `4b880b08dc092981c91a07ef54db2cf03cd2b74a` | `414e645ead922176194250a0cb8c3eb74eae54e6817d327f18f9dffd80e92ced` |
| `n1/research/overlap_adjoint_20261205/overlap_weighted_tail_dec16.md` | `7ad78757416aab1bef61e70e8a5f9e8f73ad4437` | `8e318cdd64ab406c5373b8433e192205900c0f6f` | `febbcc899a3146a38057d80f57657b72d7d4cf44ea7e934c1993ad21736dbaa8` |
| `n1/research/overlap_adjoint_20261205/overlap_tree_moments_dec15.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `7fd558e7fbb2558c5ee66525e2478a86408f71f9` | `21437da4df1f10fab2accd582cf6b82a6afa9b1440d3eb12a3ccd058e1c5a857` |
| `n1/research/overlap_adjoint_20261205/overlap_spectral_windows_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `3297f2f010255e1e4d81b460b17a854f1e6c18b4` | `c5f490251a213877906cc50c4ffecdde1dbcf74f3e97bfd6d2a1fa4bbe6e02b6` |
| `n1/research/overlap_adjoint_20261205/overlap_threshold_erasure_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `8cbc9b166efa367fa3b6457ab8f4e26425ef2850` | `51fb3d0c64a91793320fbdfb473e53e79a8c3c1d503a674b0980f51f328f6b34` |
| `n1/research/overlap_adjoint_20261205/overlap_all_rank_inverse_dec13.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `225d9ac643890565229223ee7e157bb6db3b8901` | `8b38b013407369c2dedf2c020a1fbd80bd1cc5c7147a63b5af2ef1678879e2ba` |
| `n1/research/overlap_adjoint_20261205/measure_and_chiral.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `1fd51842e3580d4434ec28a75565c891257b1d13` | `9055d2f9277aab8a17c63934c7b89ebc5bead1fa73cfb06267add305f9326ca0` |
| `n1/research/overlap_adjoint_20261205/gauge_weight.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `b48862a87ad76d1e70707bb647f582671a73238f` | `a9a6ae89ee618ed675866a1e5916a867cd9c7c1aa22da1280ae411bb007a191b` |
| `n1/research/overlap_adjoint_20261205/free_anchor.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `a6630ce6ec7a0ac0f3a639699374b2165152c787` | `4917863916674420d9073e1cc5bf5e2c51c145a0661926a06cec1678e3c4f7f5` |
| `n1/research/overlap_adjoint_20261205/flat_holonomy.md` | `9cb19ba623008afe624e87358c7712ce1859dd82` | `1c4f6a42ff9f3da430e8e653f5cb72551acb1f53` | `2226df4cdafe76c90f391e94802e6888ca3c5e301aeca0a93c411367218520ef` |

Run from the repository root to reproduce the local object identities and digests.

```sh
git log -1 --format='%H %T %P' 9cb19ba623008afe624e87358c7712ce1859dd82
git log -1 --format='%H %T %P' cfb8126f38f9b5de255e59db5be34639f26ec690
git log -1 --format='%H %T %P' d1819ed1e56eb9059ad748068fba096aa5dbcc7d
git log -1 --format='%H %T %P' 81172d0b2c9c086726552e0c70bc2ec5cf4c4784
git log -1 --format='%H %T %P' 785c928dcaafd23dbe55e6ac671ba8231698dba1
git log -1 --format='%H %T %P' 7ad78757416aab1bef61e70e8a5f9e8f73ad4437
git log -1 --format='%H %T %P' aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd
git diff --name-status 9cb19ba623008afe624e87358c7712ce1859dd82 aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd
git diff --name-status 7ad78757416aab1bef61e70e8a5f9e8f73ad4437 aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd
python3 -I -B - <<'PY'
from hashlib import sha1,sha256
from subprocess import check_output
def git(*args):
    return check_output(["git",*args])
base = "9cb19ba623008afe624e87358c7712ce1859dd82"
chord = "cfb8126f38f9b5de255e59db5be34639f26ec690"
screened = "d1819ed1e56eb9059ad748068fba096aa5dbcc7d"
soft = "81172d0b2c9c086726552e0c70bc2ec5cf4c4784"
marks = "785c928dcaafd23dbe55e6ac671ba8231698dba1"
parent = "7ad78757416aab1bef61e70e8a5f9e8f73ad4437"
subject = "aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd"
overlap = "n1/research/overlap_adjoint_20261205/"
def details(kind,oid):
    data = git("cat-file",kind,oid)
    assert sha1((kind+" "+str(len(data))+"\0").encode()+data).hexdigest()==oid
    return sha256(data).hexdigest()
pins = (base,chord,screened,soft,marks,parent,subject)
for earlier,later in zip(pins,pins[1:]):
    assert git("rev-parse",later+"^").decode().strip()==earlier
for pin in pins:
    tree = git("rev-parse",pin+"^{tree}").decode().strip()
    print(pin,tree,details("commit",pin),details("tree",tree))
for pin,name in ((subject,overlap+"overlap_smooth_bands_dec16.md"),
                 (subject,overlap+"check_overlap_smooth_bands_dec16.py"),
                 (base,overlap+"overlap_centered_minors_dec15.md"),
                 (screened,overlap+"overlap_screened_pair_dec16.md"),
                 (chord,overlap+"overlap_chord_differences_dec16.md"),
                 (parent,overlap+"overlap_weighted_tail_dec16.md"),
                 (base,overlap+"overlap_tree_moments_dec15.md"),
                 (base,overlap+"overlap_spectral_windows_dec13.md"),
                 (base,overlap+"overlap_threshold_erasure_dec13.md"),
                 (base,overlap+"overlap_all_rank_inverse_dec13.md"),
                 (base,overlap+"measure_and_chiral.md"),
                 (base,overlap+"gauge_weight.md"),
                 (base,overlap+"free_anchor.md"),
                 (base,overlap+"flat_holonomy.md")):
    oid = git("rev-parse",pin+":"+name).decode().strip()
    assert oid==git("rev-parse",subject+":"+name).decode().strip()
    print(pin,name,oid,details("blob",oid))
PY
```

## Technical checks

### 1. Kernel and spectral order, lines 12–36 and 86–100

Keep the smooth collar, full massless adjoint half overlap $D$, spin chirality $\Gamma$, positive Majorana exponent, periodic gauge and space, and antiperiodic temporal seam. From normality, $D^*=\Gamma D\Gamma$ and $D+D^*=2D^*D$,

$$
\begin{aligned}
 A&=\Gamma D=A^*,\qquad A^2=D^*D,\qquad \|A\|\le1,\\
 \Gamma D^*D\Gamma&=DD^*=D^*D.
\end{aligned}
$$

Thus $\Gamma$ preserves the kernel included by $E$ and its complement. The zero extensions of the inverse on the complement satisfy $D^+=A^+\Gamma$. On a positive squared singular space of value $v$, the centered inverse satisfies

$$
 K=D^+-(1-EE^*)=\frac{D^*-D}{2v},\qquad
 K^*=-K,\qquad \Gamma K\Gamma=-K.
$$

The real even multiplier $\phi(A/d)$ acts by $\phi(\sqrt v/d)$ on that space, preserving the paired structure. Both original chiral kernels remain annihilated. Further modes can be killed by the cutoff. No Pfaffian factor is replaced.

For a dyadic band $t=2^q d<1$ the difference $f(s)=\phi(s/2)-\phi(s)$ vanishes near zero, so $g(s)=f(s)/s$ extends smoothly by zero. Without commuting $\Gamma$ past an odd function,

$$
\begin{aligned}
 B_t&=f(A/t)K=t^{-1}g(A/t)\Gamma-f(A/t),\\
 \|B_t\|&\le C_\phi/t,\qquad
 \operatorname{rank}B_t\le n(4t).
\end{aligned}
$$

The range lies in the spectral subspace $0<|A|\le4t$ of complex dimension $n(4t)$. The multiplier telescopes from $\phi(A/d)$ to the identity at the first scale at least one. This includes arbitrary initial $N^{-1}\le d\le1$ and the empty sum at $d=1$. Monotonicity of $\phi$ is unnecessary.

### 2. Fourier calculus, seam and rank, lines 102–135

For $N=32b$, $b=3^i\ge3$, let $U$ be the level $j$ multiplier $\exp(2\pi\mathrm i\,2^j X_\ell)$ on axis $\ell$ at physical site $X$. Write $m_j=2^j/N$, $\partial T=UT-TU$. The phase ratio across either oriented nearest-neighbor hop in that direction is $\exp(\pm 2\pi\mathrm i m_j)$ even at the seam. The thermal sign has modulus one. The phase difference is at most $2\pi m_j$. The screened pair contour uses the closed collar bounds $H^2\ge1/2$, $\|H\|\le13$ for the Wilson kernel $H$. Its estimate (4) and $[U,\Gamma]=0$ give $\|\partial^a A\|\le C_a m_j^a$ for $a=1,2,3$.

For real Fourier variable $u$ the derivative in the manuscript gives exactly

$$
 \partial e^{\mathrm i u A/t}
 =\frac{\mathrm i u}{t}\int_0^1
   e^{\mathrm i (1-s)u A/t}\,(\partial A)\,
   e^{\mathrm i s u A/t}\,ds .
$$

After two more differentiations, the ordered insertion lists are $(3)$, $(1,2)$, $(2,1)$ and $(1,1,1)$, with simplex coefficients $1,3,3,6$. Every intervening exponential is unitary. Hence

$$
 \|\partial^3 e^{\mathrm i u A/t}\|
 \le C m_j^3
       \left(\frac{|u|}{t}+\frac{|u|^2}{t^2}+\frac{|u|^3}{t^3}\right).
$$

For $F=f,g$, five integrations by parts give $|\widehat F(u)|\le C_\phi(1+|u|)^{-5}$ for its Fourier transform. Absolute moments through order three are finite. Fourier inversion and $t\le1$ yield $\|\partial^3 F(A/t)\|\le C_\phi(m_j/t)^3$.

$$
\begin{aligned}
 \partial^3 B_t&=U^3B_t-3U^2B_tU+3UB_tU^2-B_tU^3,\\
 \|\partial^3 B_t\|&\le C_\phi t^{-1}\min(1,(m_j/t)^3),\\
 \|\partial^3 B_t\|_{\rm HS}^2
 &\le 4n(4t)\|\partial^3 B_t\|^2 .
\end{aligned}
$$

Each summand has rank at most $n(4t)$. Coincident shifts, including $3\cdot 2^5=N$ at $N=96$, do not increase the rank bound. This proves (3) in the full complex Hilbert–Schmidt norm.

### 3. Uniform varying weights, lines 38–84 and 137–189

The hypotheses on $L$ imply for $s,h\ge0$

$$
 \frac{w_L(e^{-s-h})}{w_L(e^{-s})}
 =e^{-4h}\frac{L(s+h)^2}{L(s)^2}\le e^{-4h}(1+h)^2\le e^{-2h}.
$$

For distinct grid sites $X,Y$ let $a$ be their largest shortest coordinate separation, $1/N\le a\le1/2$. The largest $j$ with $2^j a\le1/2$ satisfies $1/4<2^j a\le1/2$ within the prescribed levels. The clipped chord satisfies $a\le t_{12}\le4\pi a$. Thus

$$
 1/4<2^j t_{12}\le2\pi,\qquad
 |U(X)-U(Y)|^6=(2\sin(\pi 2^j a))^6\ge8
$$

on a maximizing axis. The two arguments of $L$ differ by at most $\log(2\pi)$, giving a ratio bounded by $1+\log(2\pi)$ in either order. The entrywise cube of the phase difference acts on each block of $B$ in $\partial^3 B$. Sum squares with the diagonal mesh $w_L(1/N)$ to obtain (4).

Put $z=Nt$ and $r=\lfloor\log_2 z\rfloor$. Divide the frequency sum by $z^{-4}L(\log z)^2$. At integer offset $k=j-r$ each summand is at most

$$
 (2+|k|)^2
 \begin{cases}
 4^k,&k\le0,\\
 16^{1-k},&k>0.
 \end{cases}
$$

Both geometric tails converge independently of $L$ and $z$. The mesh ratio is at most one since $N\ge z$. Using $x_b=2/(b+1)\le64/N$ and the rank bound in the mesh term, the squared spatial norm satisfies

$$
 H_L(B_t)
 \le C_\phi x_b^2 n(4t)t^{-2} z^{-4} L(\log z)^2
 \le C_\phi n(4t) z^{-6} L(\log z)^2 .
$$

Apply the triangle inequality to $\sqrt{H_L}$ to get (1). On the common event of weighted tail §2 with $\beta/\log N$ in the stipulated compact positive interval, put $u_0=\sqrt{\log\beta/\beta}$. The count in spectral windows (3) extends by monotonicity below $u_0$ and by full dimension above its fixed window. With four complex coordinates per quartet and $V=N^4$, this gives

$$
\begin{aligned}
 \sqrt{n(4t)}&\le C N^2(t^2+u_0^2),\\
 \sqrt{H_L(K-K_{\le d})}
 &\le \frac{C_\phi L(\log(Nd))}{Nd}
 \sum_{\substack{q\ge0\\{\rm dyadic\ levels}}}
 (1+q\log2)\left(2^{-q}+\frac{u_0^2}{d^2}2^{-3q}\right).
\end{aligned}
$$

The sums are finite, proving (2). The exceptional fields receive no such count here.

### 4. Inverse tree test and contact, lines 191–238

Under $\lambda_N$, each label is independent and uniform on the $b^4$ sites of its assigned cell, even for repeated cells. Conditional on a parent site $X_i$, for $1/N\le u<1$,

$$
 \lambda_N(t_{ij}\le u\mid X_i)
 \le b^{-4}(1+Nu/2)^4\le C u^4.
$$

Indeed $2\sin(\pi a)\ge4a$ for shortest coordinate separation $a$. The probability is zero below the mesh and one at $u=1$. With $s=\log(1/u)$, monotonicity and the unit Lipschitz bound give

$$
\begin{aligned}
 \lambda_N\left(\frac{\mathbf1_{\{u/2<t_{ij}\le u\}}}{w_L(t_{ij})}\,\middle|\,X_i\right)
 &\le \frac{16 C}{L(s+\log 2)^2}\\
 &\le \frac{16 C(1+\log 2)^2}{\log 2}\int_s^{s+\log 2}\frac{dr}{L(r)^2}.
\end{aligned}
$$

Halving from one or from $\rho$ gives the conditional bounds $C'I_L(0)$ and $C'I_L(\log(1/\rho))$, where $I_L$ is the integral of $L^{-2}$ over the indicated upper ray. For $k\ge2$ labels, add a shortest edge to a minimizing tree if absent and remove another edge from its cycle. Its product cannot increase. Sum the inverse products over trees with a marked short edge. Integrating leaves gives the restricted bound once and the unrestricted bound $k-2$ times. Omitting the mark gives $k-1$ unrestricted bounds. This proves (5), including the empty product at $k=2$. Infinite integrals can make these upper bounds vacuous.

For $c=\log(Nd)$ and $a\ge0$, the minimum in $L(s)=1+\min(s,a+|s-c|)$ preserves the Lipschitz constant. Bounding its inverse square by the sum from the two branches gives $I_L(t)\le(1+t)^{-1}+2/(1+a)$. For $a$ tending to infinity, take a finite prefix of the sequence separately to get a uniformly vanishing tail. Conversely, take $a=0$, $d=1/2$, $k=2$ and a repeated cell. At $\rho=1/N$ only equality contributes, giving exactly

$$
 \lambda_N\left(\frac{\mathbf1_{\{t_{12}\le1/N\}}}{w_{N,L}}\right)
 =\frac{b^{-4} N^4}{L(\log N)^2}
 =\frac{32^4}{(1+\log 2)^2}.
$$

## Submitted checker rerun

I ran the committed checker directly.

```sh
git show aabbb3f9a61c07dfc3855c7f290477ccb0abe1bd:n1/research/overlap_adjoint_20261205/check_overlap_smooth_bands_dec16.py | python3 -I -B -
```

```text
{'band telescoping': 3860, 'initial rank': 4, 'entry identity': 12, 'rank': 12, 'four terms': 4, 'Lipschitz': 1600, 'increasing weight': 1600, 'inverse test': 800, 'summed frequency': 820, 'rank envelope': 1640}
10352 exact checks passed
```

## Independent exact diagnostic

The first test compares the ordered insertion expansion with the direct third commutator of powers through degree eight, after multiplying each exponential coefficient by its factorial. The half-overlap blocks test order, zero extension and support with a rational cutoff. The smooth Fourier bound is analytic. In the thermal basis the phase shifts odd momentum labels, and the third commutator of a diagonal mask is a cyclic shift times a diagonal third difference. Its rank is the number of nonzero entries. The final tests integrate the varying inverse square on affine pieces, enumerate tied edge costs, and check conditional leaf bounds on finite product cells. They make no interacting measure claim.

Run the following block with Python 3 and SymPy.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, prod
from sympy import Matrix, Rational as Q, diag, eye, zeros

tests=Counter()
def check(label,ok):
    if not ok:
        raise AssertionError(label)
    tests[label]+=1

# Noncommuting insertions in the coefficients of the exponential.
def parts(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in parts(n-i,k-1):
                yield (i,)+tail

U=Matrix([[0,1,0],[0,0,1],[1,0,0]])
def ad(B):
    return U*B-B*U
for A in [Matrix([[1,2,-3],[2,4,0],[-3,0,1]])/8,diag(-1,0,1)]:
    W=[A**i for i in range(9)]
    D=[A,ad(A),ad(ad(A)),ad(ad(ad(A)))]
    for n in range(9):
        S=zeros(3)
        for p in range(1,min(n,3)+1):
            for a in parts(3,p):
                if 0 in a:
                    continue
                c=factorial(3)//prod(factorial(x) for x in a)
                for b in parts(n-p,p+1):
                    T=W[b[0]]
                    for i,r in enumerate(a):
                        T=T*D[r]*W[b[i+1]]
                    S+=c*T
        check("ordered insertions",S==ad(ad(ad(W[n]))))

# Exact half-overlap blocks. Only the plateau and support are tested here.
G=diag(1,-1)
def phi(x):
    return max(0,min(1,(2-abs(x))**3)) if abs(x)<2 else 0
for m,k in [(1,1),(2,0),(2,1),(3,2),(19,18),(95,94)]:
    v=Q(m*m-k*k,m*m+k*k)
    s=Q(2*m*k,m*m+k*k)
    D=v*Matrix([[v,-s],[s,v]])
    A=G*D
    P=eye(2) if v else zeros(2)
    Ap=A/(v*v) if v else zeros(2)
    K=(D.inv() if v else zeros(2))-P
    check("circle",A==A.H and A*A==D.H*D and D.H+D==2*v*v*eye(2))
    check("order",K==Ap*G-P and K.H==-K and G*K==-K*G)
    if k and v:
        check("wrong order fails",K!=G*Ap-P)
    for d in [Q(1,96),Q(5,96),Q(3,10),Q(2,3),Q(1)]:
        t=d
        S=zeros(2)
        while t<1:
            f=phi(v/(2*t))-phi(v/t)
            gA=f*t*Ap
            B=gA*G/t-f*eye(2)
            check("active band",B==f*K and (t<v<4*t or B==zeros(2)))
            S+=B
            t*=2
        check("telescope",S==(1-phi(v/d))*K)

# Positive and negative seam hops, thermal modes indexed modulo 2N.
for N in [96,288,864]:
    levels=[1<<j for j in range((N//2).bit_length())]
    for r in range(1,N//2+1):
        h=max(h for h in levels if 2*h*r<=N)
        check("selected level",2*h*r<=N<4*h*r)
    for h in levels:
        for sign in (-1,1):
            for x in range(N):
                y=(x+sign)%N
                check("phase wraps",(h*(y-x)-sign*h)%N==0)
        modes=range(1,2*N,2)
        check("odd modes",{(l+2*h)%(2*N) for l in modes}==set(modes))
        for mask in [{1},{1,3,2*N-1},set(range(1,N//2,2))]:
            vec=[int(l in mask) for l in modes]
            for j in range(3):
                vec=[v-vec[(i+h)%N] for i,v in enumerate(vec)]
            rank=sum(v!=0 for v in vec)
            check("cyclic rank",rank<=4*len(mask))
            if 3*h==N and len(mask)==1:
                check("coincident shifts",rank==2)

    # Rational upper bounds for the translated logarithmic grid.
    for z in [F(N),F(1),F(N,7)]+[F(3*h,2) for h in levels]:
        r=max(i for i in range(N.bit_length()) if 2**i<=z)
        total=F(0)
        for j,h in enumerate(levels):
            k=j-r
            x=h/z
            v=(2+abs(k))**2*min(x**2,x**(-4))
            cap=(2+abs(k))**2*(F(4)**k if k<=0 else F(16)**(1-k))
            check("translated grid",v<=cap)
            total+=v
        check("summable grid",total<20)
    check("mesh mass",F(N**4,(N//32)**4)==32**4)

# Integrate the inverse square piecewise, leaving the final ray exact.
for a,c in product([F(0),F(1,5),F(4),F(29)], [F(0),F(1),F(7,2),F(12),F(30)]):
    def L(s):
        return 1+min(s,a+abs(s-c))
    check("moving center",L(c)==1+min(a,c))
    for t in [F(i,3) for i in range(100)]+[c,(a+c)/2]:
        pts=sorted({t,max(t,(a+c)/2),max(t,c)})
        tail=1/L(pts[-1])
        for i,j in zip(pts,pts[1:]):
            check("affine pieces",abs(L(i)-L(j))==j-i)
            tail+=(j-i)/(L(i)*L(j))
        check("inverse tail",tail<=1/(1+t)+2/(1+a))
        if a==0 and c==t:
            check("persistent tail",tail==1)

# Minimum tree exchange with ties and marked leaf integration.
for k in (2,3,4):
    edges=list(combinations(range(k),2))
    def connected(T):
        seen={0}
        for _ in range(k-1):
            for i,j in T:
                if i in seen or j in seen:
                    seen.update([i,j])
        return len(seen)==k
    trees=[T for T in combinations(edges,k-1) if connected(T)]
    for values in product(range(1,4),repeat=len(edges)):
        costs=dict(zip(edges,values))
        w={T:prod(costs[e] for e in T) for T in trees}
        opt=min(w.values())
        for e in edges:
            if costs[e]==min(values):
                check("shortest exchange",min(w[T] for T in trees if e in T)==opt)
    cells=[(0,1,2),(2,3,4),(0,1,2),(1,2,3)][:k]
    def edge(x,y):
        return F(1,1+abs(x-y))
    def limit(short):
        return max(sum(edge(x,y) for y in cells[j] if not short or x==y)/3
                   for i,j in product(range(k),repeat=2) if i!=j for x in cells[i])
    cap=limit(True)*limit(False)**(k-2)
    for T in trees:
        for i,j in T:
            marked=sum(prod(edge(X[u],X[v]) for u,v in T)
                       for X in product(*cells) if X[i]==X[j])/3**k
            check("marked leaves",marked<=cap)

print(dict(tests))
print(sum(tests.values()),"exact checks passed")
```

```text
{'ordered insertions': 18, 'circle': 6, 'order': 6, 'active band': 90, 'telescope': 30, 'wrong order fails': 4, 'selected level': 624, 'phase wraps': 21312, 'odd modes': 23, 'cyclic rank': 69, 'coincident shifts': 1, 'translated grid': 250, 'summable grid': 32, 'mesh mass': 3, 'moving center': 20, 'inverse tail': 2040, 'persistent tail': 10, 'affine pieces': 1114, 'shortest exchange': 1701, 'marked leaves': 55}
27408 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
