# Technical review of the moving one-sided Wilson mass exclusion

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the stated scope.** I found no blocking defect in (1)–(4) given the moving-cell bounds (1), (5) under separate review and the other pinned inputs. I previously reviewed the spectral-rate input. I checked its use here and authored neither file in this diff. This is internal AI review without Lean elaboration.

The submitted checker passed 31,336 exact checks. The independent diagnostic passed 6,813. The mass estimate is necessary under either physical floor. Existence of such a floor, the reverse mass inequality and a regular trajectory remain open.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_moving_exclusion_dec15.md` |
| Reviewed commit | `92a8837730df37959a20c7b6a797f64f0d5dc530` |
| Reviewed tree | `1edbc6bc81708e707c02959e8ffe62e06ccf557c` |
| Parent | `9c1beb0ca6f1ac5efa9a6c6f2750909f62d5baa6` |
| Parent tree | `c8ec0e0686f2f1b1ee9382f355bb978e4279c8ba` |
| Input main | `922fc36c9d7f77184b94d47245dd294c1da19fea` |
| Input-main tree | `8463657098795ead4213eabf9216e3eb9de07b05` |
| Reviewed diff | Two additions against the parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_moving_exclusion_dec15.md` | `1404a44f59046f1b6c84db17166b9c9de54104bd` | `860037d04e61c180707c440a82393984f3efbfa56f3b22522c5400fdd1fc470f` |
| `check_wilson_moving_exclusion_dec15.py` | `a125e392a1377078a7b55bb5949d62858bd782c3` | `3bc3f35a42c9c1db8d4b173ccd6c291b059a448c0fb0383e4c6da4beb1602a8c` |

## Pinned inputs

The parent adds the moving-cell result and its checker to input main. I checked the parent proof blob and the input-main blobs below against the reviewed revision by `git rev-parse` and hashed the committed bytes from `git cat-file blob`. Bare filenames are relative to the subject directory. The first seven rows are the direct references. The remaining rows support checks of their conventions and hypotheses.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_moving_cell_dec15.md` | `3a58b80703adf9c674d98fb9234ec21567b33d32` | `cf67c63fc2abe311e9978907e23986812df31dea3a1956f18b2c97889fea0c8a` |
| `wilson_one_loop_exclusion_dec13.md` | `8356333b95a52ba2c8135ff5ea0c855ca514ebca` | `c0ef6d174b97e0924f8c9ac3367371ab7f8f7337533d00670562ef2184832340` |
| `wilson_spectral_rate_dec15.md` | `c5f9acd7ae0dde98a537873ceb39a8d85fe0964b` | `38c9c3ab880c9a15f19375d881f70a8c999514af6ebefc0d27a5e38113cf84ee` |
| `wilson_residual_inverse_dec13.md` | `6d453ad30ab30b8d115e12e9153796c43f855654` | `8de1eeefbb1222d55e389547cd024011e9686bc53422aa1b10601b174cecb255` |
| `wilson_defect_cost_dec13.md` | `ddf655349c3d4c094d74a606e9473ce096e3d07a` | `f2231ced506b7be9e9073b02d83d6be737d36e76d77aca3e2aa2a86d8d3923e4` |
| `wilson_residual_winding_dec13.md` | `fce50a0781c00b6744b5cc14fec820e9b6c51dbe` | `0429d60f4671fa884a26557001274719f6bdef79d1a4168e962cadbc75930619` |
| `wilson_defect_exterior_dec13.md` | `0c714bb29691da2bb622e73988fe60d271efcd0e` | `c271f7002dc4481ac7007a68eb693b123272f267feee0ca685cd08c67fb7c92f` |
| `wilson_signed_pressure_dec12.md` | `893f67f7d8ca929e450324d9ac63a467876355fd` | `95b528d18ccfca00d08a133de66112a3c13b152aaa27e42f918fafcac7ccd929` |
| `wilson_residual_symbol_dec13.md` | `9651b85ba674f31e42fba0a50e92872f6205a1c5` | `d16fce9bafb398747face7a4626ba98892ff3876daafc8ef90a7528436f3ed06` |
| `wilson_shifted_winding_dec13.md` | `c8815192cf1f7bee3da09a3f96e0fa79f205287f` | `47e7bdc58ebcf61a3a6599bc76364ea2263ae5894a9097bf7c39ffdba59d9a47` |
| `wilson_typical_disks_dec13.md` | `a12a594219b1012da0853143f69559edc1854712` | `d294704ee47ebb1fd47da33de2559e7d75b22a48f51624adef640adfa62c86ec` |
| `wilson_balanced_derivatives_dec14.md` | `f41a57a5a74ffc8eea959369157cdefe5a646198` | `dde34995c73409ff338bb1a5e97ac5165a513478bd9ab2f1a696fd76c4ac4f2f` |
| `n1/research/wilson_local_gauge_marginal/README.md` | `8393ae439dccc08b75f87427447bc717fb9dd9af` | `398c00e96b43e7e5b73c9c3cbd88e969fbdfc99b89dcfddc58681a2cc84b3a9b` |

## Technical recheck

### 1. Measure and moving constants, lines 10–71

On the $V=N^4$ torus keep periodic gauge links, $g>0$, $\beta=4/g^2$ with $\beta/\log N$ in a fixed compact positive interval, and $|m|\le1/2592$. For spin signs $\eta$, original charge $C$ and product probability Haar $dU$, the signed partition is

$$
p_\eta=\frac{\operatorname{Pf}(-C D_W^\eta(m))}{\operatorname{Pf}(C)},\qquad
d\mu_{\rm g}=e^{-S_W/g^2}dU,\qquad Z_\eta=\int p_\eta\,d\mu_{\rm g}.
$$

With spatial spin periodic, temporal antiperiodicity gives the thermal partition $Z_N$. The two time signs in the gauge marginal §5 and one-loop exclusion §2 give $2p_-=1-Z_{\rm periodic}/Z_N$ for odd thermal probability $p_-$. The formal coefficient magnitude $\alpha_*=2G_0+4I_W>0$ is the positive integral in one-loop exclusion §1.

With $C_*,c_*>0$ fixed by moving cell (1), take

$$
\epsilon=g^{1/100},\quad \rho=\epsilon^{-2},\quad R=\lfloor\epsilon/g\rfloor,\quad
c'=\alpha_*-C_*\epsilon,\quad c=c'-\epsilon,\quad
h_0=c'g^2,\quad d=\epsilon g^2,\quad b=m+cg^2.
$$

Eventually $0<c<c'<\alpha_*$ and $N\ge4R$ since $R\le g^{-99/100}$ while $\log N$ is bounded below by a positive constant times $g^{-2}$. For (1) use $-cg^2<m\le0$. No uniformity in the thresholds of the older fixed-parameter exclusion is assumed.

### 2. Inverse and projected trace, lines 73–135

For a collection $S$ covering the failed boxes, let $P_S$ project onto its $n_S$ sites, including all spin and color components. For arbitrary unit seam phases, $D_0=D_W(0)$, $K=\operatorname{Re}D_0$, $D_S=D_0+h_0P_S$ and $K_S=K+h_0P_S$. From moving cell (5),

$$
K_S+\rho D_0^\dagger D_0\ge h_0 1,\qquad
K_S+2\rho D_S^\dagger D_S\ge(h_0-2\rho h_0^2)1 .
$$

For $\|E\|\le b+d/4$, $\|m+E\|\le-m+b+d/4=cg^2+d/4=\delta$. Put $f=(D_S+m+E)u$. Then

$$
\begin{aligned}
\langle u,K_Su\rangle&\le|\langle u,f\rangle|+\delta\|u\|^2,\\
(h_0-\delta-2\rho h_0^2-4\rho\delta^2)\|u\|^2
 &\le|\langle u,f\rangle|+4\rho\|f\|^2,\\
\frac{h_0-\delta-2\rho h_0^2-4\rho\delta^2}{d}
 &=\frac34-\epsilon^{197}\left(2(c')^2+4(c+\epsilon/4)^2\right)\ge\frac12 .
\end{aligned}
$$

If $\|f\|\le d\|u\|/4$ for $u\ne0$, division by $\|u\|^2$ gives $d/2\le d(1+\rho d)/4<d/2$ since $\rho d=\epsilon^{199}$. Thus $G=(D_S+m+E)^{-1}$ exists with $\|G\|\le4/d$. For $H=K+g^2 1$,

$$
\begin{aligned}
\|H^{1/2}u\|^2
 &\le\left(1+\frac{2(\delta+g^2)}d\right)|\langle u,f\rangle|
   +\frac{8\rho(\delta+g^2)}d\|f\|^2\\
 &\le \tfrac12\|H^{1/2}u\|^2+
 C_1(\epsilon^{-2}+\epsilon^{-3})\|H^{-1/2}f\|^2 .
\end{aligned}
$$

The last step uses $\|H\|\le9$. Hence $\|H^{1/2}GH^{1/2}\|\le C_1\epsilon^{-3/2}\le C_1\epsilon^{-2}$. For any $n'$-site projection $P'$, the unitary returning walks of residual inverse §3 and typical disks (3) give

$$
\begin{aligned}
\|H^{-1/2}P'\|_{\rm HS}^2
&\le C_1n'\int_0^\infty e^{-sg^2}\big[V^{-1}+(1+s)^{-2}\big]\,ds
 \le C_1n'\left(1+\frac1{Vg^2}\right),\\
\|P'GP'\|_{\rm tr}
&\le\|H^{-1/2}P'\|_{\rm HS}^2\|H^{1/2}GH^{1/2}\|\le C_1n'\epsilon^{-2}.
\end{aligned}
$$

Here the norms are Hilbert–Schmidt and trace norms. The constants $C_1$ may increase at each bound independently of the field, $S,N,g,m$ in this range.

### 3. Conditional measure, shifts and signs, lines 137–213

For real signs, $p_{\eta,S}$ uses $D_S+m$. Along the path from $m$ to zero the inverse estimate continues to apply at $E=0$. For positive mass the Hermitian part is strictly positive. Chirality gives a real determinant throughout this path. Nonvanishing and the positive leading sign $(-1)^{6V}=1$ give $p_{\eta,S}>0$ by continuity. The argument requires coverage of the failures.

Let $\Omega_S$ specify the exact failed set and $G_0^{\rm good}=\Omega_\varnothing$. Fix all links except the separate box interiors in $S$, including the between-box links among the fixed data. Each failure test uses only its own internal links. If any exterior box fails, $\Omega_S$ is empty. Otherwise coverage holds for all interior assignments, so the auxiliary weight $W=p_{\eta,S}$ is everywhere positive on this conditional space.

For one link moving at unit speed, $\partial D_0$ has bounded norm and support at its two endpoints. Thus

$$
|\partial\log W|
=\tfrac12|\operatorname{Re}\operatorname{Tr}[(D_S+m)^{-1}\partial D_0]|
\le C_1\epsilon^{-2}.
$$

The shorter arc length is at most $\pi/2$ times the chord. The required Lipschitz bound $\epsilon^{-4}$ follows for small $g$. In the conditional law weighted by $W$, moving cell (1) bounds each specified failure by $e^{-c_*\epsilon^9 n_B}$ with all other links fixed, where $n_B$ is that box's volume. Iterated conditioning works because the other failure indicators are measurable in those fixed links. The product bound is $e^{-c_*\epsilon^9 n_S}$. The conditional good probability is at least $1-N^4 e^{-c_*\epsilon^9 R^4}\ge1/2$, since

$$
\epsilon^9 R^4\ge\frac{\epsilon^{13}}{16g^4}=\frac{\epsilon^{-387}}{16},
\qquad \log N=O(\epsilon^{-200}).
$$

The unit weight gives positive gauge measure of the good set. Multiply the conditional ratio by its positive normalizer and integrate over the exterior to obtain

$$
\int_{\Omega_S}p_{\eta,S}\,d\mu_{\rm g}
 \le 2e^{-c_*\epsilon^9 n_S}\int_{G_0^{\rm good}}p_{\eta,S}\,d\mu_{\rm g}.
$$

The two determinant comparisons on the projected space have the required orientations,

$$
\begin{aligned}
G_0^{\rm good}:\quad (p_{\eta,S}/p_\eta)^2
 &=\det(1+h_0 P_S(D_0+m)^{-1}P_S),\\
\Omega_S:\quad (p_\eta/p_{\eta,S})^2
 &=\det(1-h_0 P_S(D_S+m)^{-1}P_S).
\end{aligned}
$$

The second formula permits $p_\eta=0$ and either sign of $p_\eta$. Each ratio in modulus costs at most $e^{C_1g^2\epsilon^{-2}n_S}$ by (3). For any fixed extra coefficient $A_0$, $(A_0+C_1)g^2\epsilon^{-2}=(A_0+C_1)\epsilon^{198}\le c_*\epsilon^9/2$ eventually. The sum over nonempty subsets relative to the unshifted good integral is bounded by

$$
2\left[(1+e^{-c_*\epsilon^9 R^4/2})^{N^4}-1\right]
\le4N^4 e^{-c_*\epsilon^9 R^4/2}
\le N^4 e^{-c_2\epsilon^{13}/g^4}
$$

for fixed $0<c_2<c_*/32$ and small $g$. Using the second comparison inside this budget proves the signed lower bound on $Z_\eta$ in (4).

### 4. Seam and removal of the shift, lines 215–279

Let $q=(1+b)^{-N}$ and first suppose $N^3q\le1/1000$. On $\Omega_S$ the forward time seam $w$ and reverse seam $w^{-1}$ in the shifted matrix $M(w)$ allow $q\le|w|\le q^{-1}$. Diagonal similarity leaves a unit phase and distributes the hop moduli $|w|^{\pm1/N}$. Since the two spin projections are complementary and orthogonal,

$$
\|E\|\le\max\!\left(\big||w|^{1/N}-1\big|,\big||w|^{-1/N}-1\big|\right)\le b .
$$

The inverse and local trace bounds apply in this frame. The similarity commutes with $P_S$ and preserves the compressed determinant. No invariance of the trace norm under nonunitary similarity is needed.

The scalar site shift respects $M(w)^T C=C M(1/w)$. Each seam rank is at most $2\cdot3N^3$. Thus $\det M(w)$ is a reciprocal Laurent polynomial of degree at most $6N^3$ in each direction. Multiplying by the power of $w$ given by its actual degree removes the pole without adding a zero at zero. Invertibility on the annulus pairs every inner root $u$ with $1/u$, giving the factors $(1-uw)(1-u/w)$ with $|u|<q$, including the empty product for a constant. At real signs $\eta,\xi$ positivity gives

$$
\left|\log\frac{p_{\eta,S}}{p_{\xi,S}}\right|
\le 6N^3\log\frac{1+q}{1-q}\le24N^3q,\qquad
\left|\frac{p_{\eta,S}}{p_{\xi,S}}-1\right|\le48N^3q .
$$

For complex seams use determinants only. For $|t'|\le2$, the projected determinant $\Delta(w,t')=\det(1-t'h_0P_SM(w)^{-1}P_S)$ is holomorphic across the closed annulus and bounded by $e^{M_*}$ with $M_*=C_1g^2\epsilon^{-2}n_S$. The Laurent coefficient at integer order $j$ has modulus at most $e^{M_*}q^{|j|}$ by using both circles. Only odd powers contribute to the difference at the two signs, at cost at most $4qe^{M_*}/(1-q)$.

For the real sign $\nu$ write $p_\nu(t')$ for the polynomial with shift $(1-t')h_0P_S$. Its square equals $p_{\nu,S}^2$ times the corresponding determinant $\Delta$. Hence

$$
\begin{aligned}
|p_\eta(t')^2-p_\xi(t')^2|
&\le e^{M_*}|p_{\eta,S}^2-p_{\xi,S}^2|+
 \frac{4qe^{M_*}}{1-q}p_{\xi,S}^2\\
&\le C_1N^3qe^{M_*}p_{\xi,S}^2.
\end{aligned}
$$

The polynomial $\Gamma=(p_\eta(t')+p_\xi(t'))/(p_{\eta,S}+p_{\xi,S})$ has $\Gamma(0)=1$ and $|\Gamma|\le e^{M_*/2}$ by positivity at zero. Thus $|\Gamma(p_\eta(t')-p_\xi(t'))|\le C_1N^3qe^{M_*}p_{\xi,S}$. In defect exterior (2) the circle mean of the negative part of $\log|\Gamma|$ is bounded by $M_*/2$ from the center value and the upper bound. The Poisson kernel at one has supremum $(r+1)/(r-1)$ for circle radius $1<r<2$, tending to three. Choosing radii avoiding zeros gives

$$
|p_\eta-p_\xi|\le C_1 N^3 q e^{M_*+3M_*/2}p_{\xi,S}.
$$

This works even if $\Gamma(1)=0$. The coefficient of $g^2\epsilon^{-2}n_S$ is fixed, so (4) covers the whole exponential. Adding $S=\varnothing$ and applying the signed lower bound in (4) gives $\int|p_\eta-p_\xi|\,d\mu_{\rm g}\le C_1 N^3q Z_\xi$. With $\xi$ thermal this proves (1). For $N^3q>1/1000$ use $p_-\le1$ and $C_1\ge1000$.

### 5. Physical floors and mass remainder, lines 281–308

Take $3\mid N$, $t=N/3$, $\beta=4\log N$, $g^2=1/\log N$. Spectral rate §§5–6 retains the two independent signed integrations, original clover placements, spatial sink, point probe and unit centered difference. For the determinant $\widehat\delta$ and numerator $P$ the separate floors are

$$
\frac{|\widehat\delta|}{Z_N^2g^4}\ge\kappa N^{-9}\quad(j=1),
\qquad
\frac{|P|}{Z_N^2g^4}\ge\kappa N^{-10}\quad(j=2).
$$

For fixed $\kappa>0$ either gives a lower bound $\kappa N^{-10}$ on the positive sum of one-loop exclusion §3, with $10\log N-\log\kappa=o(tg^2)$. Lines 188–191 there imply $\limsup m/g^2\le-\alpha_*<0$ along the selected periods without a limit hypothesis. Thus $m<0$ eventually.

For $b\le0$ the definition of $c$ directly gives (2). For $b>0$, use $p=\min(1-p_-,p_-)$, $X=\log((1-p)/p)$ and $u=((1+\log\beta)/\lfloor\beta^{1/12}\rfloor)^{1/4}$. Spectral rate (8) and (1) give

$$
c_\kappa N^{-12} u^{-3}(1+X)^{-3j/2}
\le p\le p_-\le C_1N^3(1+b)^{-N},\qquad X=O_\kappa(\log N).
$$

No short-time lower estimate has been extended to $N/3$. Taking logarithms,

$$
\begin{aligned}
3\log u&=-\tfrac1{16}\log\beta+\tfrac34\log(1+\log\beta)+O(1),\\
N\log(1+b)&\le15\log N+3\log u+\tfrac{3j}{2}\log(1+X)+C_\kappa\\
&\le15\log N+(\tfrac{3j}{2}-\tfrac1{16})\log\log N
 +\tfrac34\log\log\log N+C_\kappa .
\end{aligned}
$$

Since $0<b\le cg^2$, eventually $\log(1+b)\ge b/2$, so $b/g^{2+1/100}\le C_\kappa(\log N)^{401/200}/N\to0$. Consequently

$$
m=-\alpha_*g^2+(C_*+1)g^{2+1/100}+b
\le-\alpha_*g^2+C_\kappa g^{2+1/100}.
$$

Both alternatives share the same sufficiently large threshold after taking the larger of the two constants and thresholds.

## Reproduction

Submitted checker from the reviewed commit, run from the repository root.

```sh
git show 92a8837730df37959a20c7b6a797f64f0d5dc530:n1/research/november_majorana_transfer_20261201/check_wilson_moving_exclusion_dec15.py | python3 -I -B -
```

```text
{'absorption': 24, 'remainder': 24, 'inverse': 24, 'strip': 504, 'seam': 504, 'twice squared': 3024, 'shift square': 3024, 'volume': 24, 'defect scale': 24, 'moving exponent': 1, 'log-log': 2, 'conditional': 5376, 'good probability': 21, 'event ratio': 1524, 'subset expansion': 21, 'exterior roots': 60, 'shifted': 2160, 'polynomial': 2160, 'reciprocity': 2160, 'restoration': 2160, 'signed square': 720, 'division identity': 360, 'square zero': 360, 'unshifted difference': 60, 'zero and negative cases': 1, 'ratio': 2178, 'real endpoints': 4356, 'Laurent tail': 480}
31336 exact checks passed
```

Independent diagnostic, run with `python3 -I -B -` on the following block. The two-site rational matrix uses two identical charge partners. Direct four-dimensional Pfaffians at both real signs test the projected inverse formula, including endpoints with zero sum and nonzero difference. A dependent binary chain with unequal odds tests the full conditional argument. The finite tests check algebra and selected bounds. The asymptotic and analytic conclusions above depend on the stated proofs.

```python
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import prod

checks = Counter()
def test(label, assertion):
    assert assertion, label
    checks[label] += 1

# Two sites, two charge partners. L(1/w)^T = L(w).
def L(a, b, w):
    return ((a, -1-1/w), (-1-w, b))

def det(L):
    return L[0][0]*L[1][1] - L[0][1]*L[1][0]

def pf(A):
    return A[0][1]*A[2][3] - A[0][2]*A[1][3] + A[0][3]*A[1][2]

def signed(L):
    (x,y), (z,v) = L
    assert y == z
    # -C diag(L,L) and C with off-diagonal blocks I and -I.
    return F(pf(((0,0,-x,-y), (0,0,-z,-v), (x,y,0,0), (z,v,0,0))),
             pf(((0,0,1,0), (0,0,0,1), (-1,0,0,0), (0,-1,0,0))))

events = Counter()
for n in (2, 3, 7, 11):
    q = F(1, 1000*n**3)
    for u in (q/2, q/5):
        a, b = 1+u, 1+1/u
        lo = u+1/u-q-1/q
        test("annulus", lo > 0)
        start = {w: signed(L(a,b,w)) for w in (F(-1),F(1))}
        test("positive", start[-1] > start[1] > 0)
        test("ratio", start[1]/start[-1] == ((1-u)/(1+u))**2)
        for k in range(-1,6):
            h = a-k/b
            bound = (1+2*h*b/lo)**2
            for t in map(F, (-2, -1, 0, F(1,3), 1, 2)):
                delta, p = {}, {}
                for w in (-q, q, -1/q, 1/q, F(-1), F(1)):
                    D = det(L(a,b,w))
                    T = L(a-t*h,b,w)
                    test("factor", D == (1-u*w)*(1-u/w)/u >= lo)
                    delta[w] = (1-t*h*b/D)**2
                    test("inverse", delta[w] == det(T)**2/D**2 <= bound)
                    if abs(w) == 1:
                        p[w] = signed(T)
                        test("square", p[w]**2 == start[w]**2*delta[w])
                test("tail", abs(delta[1]-delta[-1]) <= 4*q*bound/(1-q))
                gamma = (p[1]+p[-1])/(start[1]+start[-1])
                test("division", gamma*(p[1]-p[-1]) ==
                     (p[1]**2-p[-1]**2)/(start[1]+start[-1]))
                if t == 1:
                    test("value", (p[1],p[-1]) == (k-4,k))
                    test("difference", abs(p[1]-p[-1]) <= 4*q*start[-1])
                    events["zero"] += int(p[1]*p[-1] == 0)
                    events["both negative"] += int(max(p.values()) < 0)
                    events["zero sum"] += int(gamma == 0 and p[1] != p[-1])

# Dependent chain, unequal failure costs. Verify every prescribed subset.
for n in range(2,8):
    odds = [F(1, 3*n+i) for i in range(n)]
    weight = {}
    for state in product((0,1), repeat=n):
        weight[state] = prod(x**y for x,y in zip(odds,state)) / (
            2**sum(a*b for a,b in zip(state,state[1:])))
    total = sum(weight.values())
    good = weight[(0,)*n]
    test("union", good/total >= 1-sum(odds) >= F(1,2))
    for state in weight:
        for i in range(n):
            if state[i]:
                prev = state[:i]+(0,)+state[i+1:]
                test("conditional", weight[state]/(weight[prev]+weight[state]) <= odds[i])
        mass = sum(w for s,w in weight.items() if all(a<=b for a,b in zip(state,s)))
        cost = prod(x**y for x,y in zip(odds,state))
        test("tower", mass/total <= cost)
        test("ratio to good", mass/good <= 2*cost)

# Test the two coefficients in the weighted quadratic and the scale losses.
for e in (F(1,16), F(1,32), F(1,128)):
    g, rho = e**100, e**-2
    d, R = e*g*g, int(e/g)
    test("exponents", (rho*g**4/d,rho*d,g*g*rho,e**9*R**4)
                       == (e**197,e**199,e**198,e**-387))
    for cp in (F(1,4), F(3,2), F(3)):
        h = cp*g*g
        delta = h-3*d/4
        test("gap", h-delta-2*rho*h*h-4*rho*delta**2 >= d/2 > d/4+rho*d*d/4)
        A = 1+2*(delta+g*g)/d
        B = 8*rho*(delta+g*g)/d
        test("weighted", A*A+18*B <= 657*e**-3)
for j, target in ((1,23),(2,47)):
    test("logs", F(3*j,2)-F(3,4*12) == F(target,16))
print(dict(events))
print(dict(checks))
print(sum(checks.values()), "exact checks passed")
```

```text
{'zero': 16, 'both negative': 8, 'zero sum': 8}
{'annulus': 8, 'positive': 8, 'ratio': 8, 'factor': 2016, 'inverse': 2016, 'square': 672, 'tail': 336, 'division': 336, 'value': 56, 'difference': 56, 'union': 6, 'tower': 252, 'ratio to good': 252, 'conditional': 768, 'exponents': 3, 'gap': 9, 'weighted': 9, 'logs': 2}
6813 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
