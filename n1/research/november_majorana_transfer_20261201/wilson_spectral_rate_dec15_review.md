# Technical review of the signed Wilson spectral rate and the interval of Ward zeros

Issue [#270](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/270), `november-majorana-source-pressure-20261201`. Wilson–Majorana C14 and C18 at B08, D01 and E07. Human operator Li Botao. Separate AI review by OpenAI Codex GPT-6 `/root/rate_review`, 15 December 2026, Los Angeles.

## Verdict

**Accepted conditionally at the stated scope.** Sections 1–6 follow from the pinned inputs, including the current multiplier estimates under separate review and the sharper trace estimate identified below. I found no blocking error in the spectral orientation, uniform estimates, treatment of either parity, normalization or stated ranges. I authored neither reviewed file. This is an internal AI review. I performed no Lean elaboration.

The submitted checker passed 40,225 exact checks. The independent diagnostic passed 16,866 exact checks. The first unresolved physical estimate here is a lower bound on the actual mixed determinant at separation $N/3$. The short-time signs and zero law do not settle the sign, tuning or normalized full source hierarchy there.

## Immutable Git metadata

| label | value |
|---|---|
| Reviewed subject | `n1/research/november_majorana_transfer_20261201/wilson_spectral_rate_dec15.md` |
| Reviewed commit | `9e352ffb3a1acfe85bca2a97e8d50a960187408f` |
| Reviewed tree | `9af1c2f9065ab79a3d9c1e710b2243849ced9cc6` |
| Parent | `53153348d2530cadc4f46fbb622a9bcdc44baf15` |
| Parent tree | `3253c91031f4150e86f09832042d88f54c26ea9e` |
| Input main | `587d1052ba508fb9ea28f99c89eb09eb8854f7e2` |
| Input-main tree | `a91619be1c7504b5a6ae71a4513bc0ad6cc3614a` |
| Reviewed diff | Two additions against the parent, proof and checker |

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_spectral_rate_dec15.md` | `c5f9acd7ae0dde98a537873ceb39a8d85fe0964b` | `38c9c3ab880c9a15f19375d881f70a8c999514af6ebefc0d27a5e38113cf84ee` |
| `check_wilson_spectral_rate_dec15.py` | `39357c12031fc2088fa20b0402c5c0021596026a` | `fce6d07edd9de75985a91cbb3d9c6dd0572aa4fa16e5bf6cc75f4ef59c7b8ce0` |

## Pinned dependencies

The multiplier is from the parent. The slice covariance is from `dd6d729366a144db0b3e2f7a97617d2c1dd47f10`. All other Wilson inputs are from the stated input main. The Fock and sheet files are under `n1/research/joint65_20261211`. Other Wilson files are in the subject directory. I checked the identities with `git rev-parse`, `git cat-file blob` and SHA-256 on the committed bytes. Each Wilson input has the same blob at the reviewed commit.

| file | Git blob SHA-1 | SHA-256 |
|---|---|---|
| `wilson_current_multiplier_dec14.md` | `3eff0b72bae4ec24e3242326304589734913f632` | `bcd9cc69bec6f0149876cbd231a6b22110f539807d54525d0f4498283b2b2381` |
| `wilson_slice_covariance_dec14.md` | `25d5dcbd3ef3dcc45028428460e7c6e2d30a2498` | `f190702fbcd394d7401a6fa7496bca986448a2ab425ec230b61492eb39098b7d` |
| `wilson_current_threshold_dec12.md` | `1ce6e6d6e329665bb05a957bcf472e38bcc830e2` | `61b9ad5bab0e3b2bd86cf2ab78342156e56e4f5c6ee59e0d1b4b73cacafe8bbe` |
| `wilson_balanced_derivatives_dec14.md` | `f41a57a5a74ffc8eea959369157cdefe5a646198` | `dde34995c73409ff338bb1a5e97ac5165a513478bd9ab2f1a696fd76c4ac4f2f` |
| `wilson_determinant_comparison_dec14.md` | `d2419ee46dbbe882013e5046e1f87381a25ed111` | `3573118549bf489566ca77a6c02977be8c9f0f6d552b47dd4f86b616a3d65d0f` |
| `wilson_signed_clock_window_dec13.md` | `9030e5641ac07037b2de7a89f35966ad3793747a` | `2fd47ffccad9c452625821b54b6bf8634960b7df6abdad5cbadb6895b429167f` |
| `wilson_fock_limit_dec12.md` | `f16b0bda11775e81fbec2a49f78dcd4f758888c7` | `8679d853483cfc230f707fcd8820d57844947717dfce633c897225e93372755c` |
| `wilson_power_clocks_dec13.md` | `1bfdf9718860d7a855370e2c22abe80be90548b1` | `196cfd8dc01b64d0a5a53620e6cb69145ac8c657de0dbd48b2e6c2e2d5a9cde9` |
| `wilson_moving_clocks_dec13.md` | `d8839aafac0c89d7cc28ad2a99c71d3a32375bea` | `a77bef40eaea376a79d5430c06d79054989517a9d27ac3e73bdf3775f39d3a2b` |
| `wilson_sheet_limit_dec12.md` | `4a02a828eed4a2d5f9a73ab9516ac700cc98cc26` | `98abeb46a189953e4942a6de9d4f967065df894c87625d90bfa111d1a7328552` |
| `wilson_power_propagation_dec13.md` | `0a4574d3e67749cd1001a4acce7f64757e2f7bab` | `72dc9dd9d27a9897bbc4cf687d36b74d4f1e7cdf5b20e78267ca0aecb5a9bf5b` |
| `wilson_ward_gram_dec14.md` | `1075468f60b03889e0ea8332514c6aca279911af` | `affdf56e248f266da4a73a0a8eb51beae6cb5ee26f0667f66d027753e9986275` |
| `wilson_charged_orders_dec13.md` | `c767084bce627318464c6d635c9e4ca95cdbe3b5` | `4a18270ce3d512d55cc77af563eb90eb76af60f870b0e8885a03d42b2360f521` |
| `wilson_signed_clock_roots_dec13.md` | `4b2d1a8a98464eb35baac35a75947aeca4881e90` | `6ed407eb67de0428a47be93fc446a260cddde38210ee59e77d4052e8c878d0c3` |
| `proof/YM/Affina/Pearls.lean` | `4249771c8b2369ed69cfdbdb041cf0beffdb3243` | `a1e828f3fb82304cb45210430653fc2fc3c3956d89b34ed3e8a3c59d4faf38c8` |

For the [November QCD donor](https://github.com/yang-mills-group/OpenAI-QCD-20261104/blob/53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7/proof/YM/Affina/Pearls.lean#L19-L62) I checked the local complete tree listing at `53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7` against `git hash-object` of the cached source. Lines 19–41 give the fields, nonvanishing and divergence relations in `Apollo` and `backs` for the two distinct-flavor channels. Lines 45–62 of `destiny` use `S.Masses` to justify division by the positive sum and nonzero difference. The single-adjoint argument keeps its own mixed determinant.

## Technical recheck

### 1. Measure, orientation and sharper error, lines 10–74 and 220–231

Keep the signed negative-exponent Wilson–Majorana integral, charge divisor, thermal partition $Z_N$, periodic links and spatial spin, antiperiodic time, $|m|\le1/2592$, $\beta=4/g^2$ and $\beta/\log N$ in a fixed compact positive interval. Use the centered row $R$ for a unit polarization of the eight electric and magnetic outputs with both temporal placements, division by $g$ and spatial profile $N^{-3/2}$. Its adjoint preserves the list norm by the antiunitary reflection in physical threshold §2.

For transfer states $i,j$ with positive eigenvalues $\lambda_i,\lambda_j$, write $w_i=\lambda_i^N/Z_N$, and $p_\sigma$ for total thermal weight at input parity $\sigma$. The direct matrix element from $i$ to $j$ has $E=\log(\lambda_i/\lambda_j)$. In the multiplier pair the ratio on this entry is $e^E$. On the reversed adjoint entry the ratio is also $e^E$ because the second slot inverts the ratio at its own energy $-E$. The weighted sum of the two contributions is

$$
p_\sigma\frac{w_i}{p_\sigma}|\langle j|R|i\rangle|^2+
p_{-\sigma}\frac{w_j}{p_{-\sigma}}|\langle i|R^\dagger|j\rangle|^2
=(w_i+w_j)|\langle j|R|i\rangle|^2.
$$

Signed window (5) uses the adjoint with $r=\lambda_j/\lambda_i$ and $E=-\log r$. The sheet formula (3) at zero total spatial momentum puts the adjoint vacuum bra on the positive branch and the original vacuum bra on the negative branch, in this energy convention. The thermal multiplier $f_t(E)=e^{-tE}/(1+e^{-NE})$ restores the exact trace,

$$
(w_i+w_j)f_t(E)=w_i(\lambda_j/\lambda_i)^t,\qquad
-\partial_0^c f_t(E)=\sinh(E)f_t(E),
$$

where $\partial_0^c$ takes the centered difference with unit step.

With $V_s=N^3$ the spatial volume and $\eta=(1+\log\beta)/\lfloor\beta^{1/12}\rfloor$ the slice error parameter, set $u=\eta^{1/4}$. Slice covariance (5) controls both nonnegative residual Gram traces divided by $V_s$ by $C\sqrt\eta$. Hilbert–Schmidt Cauchy–Schwarz in (6) gives $C u$ for their normalized cross trace norms. The real mixed-block error costs $C\beta^{-1/8}\le C u$. The reconstruction there uses only the curl multiplier and its pseudoinverse with norms at most $4$ and $1/2$. In current multiplier (9), lines 659–667, the full trace pairing therefore costs $C u\sup_k\|q(k)\|$ for the smooth row symbol $q$. This is the only rounded term in current multiplier (4). Its displayed rounded conclusion alone would not justify this improvement.

$$
\beta^{-1/48}\le u\le
2^{1/4}(1+\log\beta)^{1/4}\beta^{-1/48}
\le C\beta^{-1/50}
$$

for sufficiently large $\beta$, since $1/48-1/50=1/1200$.

### 2. Smooth functional calculus, lines 76–166

For the spatial symbol $M=M_{\rm g}\otimes S_0(-k)^{-1}$ of current multiplier (1), the gauge block at a squared curl singular value $a\in[0,12]$ becomes, after conjugation by $\operatorname{diag}(\sqrt{4+a}/4,1)$,

$$
\begin{pmatrix}
1+a/2&-\sqrt{a(4+a)}/2\\
-\sqrt{a(4+a)}/2&1+a/2
\end{pmatrix}.
$$

Its determinant is $1$, both eigenvalues are positive, and the conjugating condition number is at most $2$. The null blocks are identity. Fock (4) gives a positive Hermitian $S_0$ with reciprocal eigenvalues in a compact positive interval. Hence $S=M(1+M)^{-1}$ has uniformly bounded similarity to a Hermitian contraction with spectrum strictly inside $(0,1)$. At the massless crossing the original matrix entries are smooth since the Fock denominator is at least $2591/2592$.

Let $s=r/(1+r)$ now use the multiplier pair ratio, and $J$ its linear row map. Substitution of $q(1+M)^{-1}$ in current multiplier (3) gives the exact residual

$$
sJ\big(q(1+M)^{-1}\big)-(1-s)J(qS)=sJ(q)-J(qS).
$$

For the Fourier coefficient norm $L_j$ weighted by $(1+|z|_1)^j$ on three-dimensional displacements $z$, submultiplicativity gives the residual bound $C\beta^{-1/4}L_6(q)$. Parseval gives $L_j(q)\le C_j\|q\|_{C^{j+2}}$ by the summability of $(1+|z|_1)^{-4}$. Differentiate the smooth matrices without differentiating singular frames. Duhamel integration for the exponential gives $\|e^{ivS}\|_{C^j}\le C_j(1+|v|)^j$ from the order-zero similarity bound. With the physical symbol $q_{\rm phys}$, the derivative of $e^{i(t-v)s}J(q_{\rm phys}e^{ivS})$ is thus bounded in norm by $C\beta^{-1/4}(1+|v|)^8$. Integration costs the ninth power.

For a smooth scalar $b$ supported on $[-2,3]$, Fourier inversion and Plancherel with $(1+|t|)^{-1}$ in $L^2$ cost one derivative. The orders for $L_0$, $L_6$ and the integrated residual are respectively $3,9,10$. The two physical-vector replacements cost $C\beta^{-1/2}\|b\|_\infty$. Since $\|b(S)\|\le C\|b\|_\infty$, the preceding trace pairing and the exact free transport yield, for the combined positive measures $\mu_\sigma$ and free $\nu$ in $s$,

$$
\left|\int b\,d(\mu_\sigma-\nu)\right|
\le C\left(u\|b\|_\infty+\beta^{-3/32}\|b\|_{C^3}
                  +\beta^{-1/4}\|b\|_{C^{10}}\right).
$$

### 3. Uniform density and cuts, lines 168–231

For the three spatial coordinates let $w_i=1-\cos k_i$ in this calculation, $H=1+m+\sum_{i\ {\rm spatial\ axes}} w_i$ and $H_{\ne i}=H-w_i$. Differentiating the Fock dispersion using $\sin^2 k_i=2w_i-w_i^2$ gives

$$
\begin{aligned}
H^2\partial_{w_i}(2\cosh E_m)
&=H_{\ne i}^2+2H_{\ne i}-1-
   \sum_{\substack{j\ne i\\{\rm spatial\ axes}}}\sin^2 k_j\\
&=2+4m+m^2+
2(1+m)\sum_{\substack{j\ne i\\{\rm spatial\ axes}}}w_j
+\left(\sum_{\substack{j\ne i\\{\rm spatial\ axes}}}w_j\right)^2+
\sum_{\substack{j\ne i\\{\rm spatial\ axes}}}w_j^2>1 .
\end{aligned}
$$

The gauge energy $\omega$ has $\cosh\omega=H-m$. On a dyadic shell $d/2<\max_i\operatorname{dist}(k_i,\pi\mathbb Z)\le d$, any maximizing coordinate has $|\sin k_i|\ge d/\pi$. The two derivative signs agree there. Thus $|\partial_{k_i}(\omega+E_m)|\ge|\sin k_i|/\sinh\omega\ge c d$. The other two coordinates occupy area at most $C d^2$. On each of a bounded number of monotone intervals the length for a band of energy width $h$ is at most $C h/d$. The shell volume is at most $C h d$, summable over the shells. The corners have zero volume. The weights are bounded and the logistic derivative is bounded away from zero on the compact free energy range.

Bracket a half-line on $[0,1]$ with transition width $u$. The free cost is $C u$, and the ratios of the remaining errors to $u$ obey

$$
\beta^{-3/32}u^{-4}\le\beta^{-1/96},
\qquad
\beta^{-1/4}u^{-11}\le\beta^{-1/48}.
$$

Positivity gives both cut conventions. Averaging the two parities as in §1 and adding $N^{-4}\le u$ proves the stated bound for the fixed-mass two-weight discrepancy $\epsilon_N(m)$.

### 4. Separating the two orders, lines 233–284

Return to energy. The combined measure is the sum of the conditional direct measure $\mu_{\sigma,R}$ and the reflection of $\mu_{\sigma,R^\dagger}$. Its interval discrepancy is at most $2C u$. For $p_\sigma\ge p_{-\sigma}>0$ put $a=N^{-1}\log(p_\sigma/p_{-\sigma})$. Reflection in balanced derivatives (1) gives

$$
d\mu_{-\sigma,R^\dagger}(-E)=e^{-N(E-a)}d\mu_{\sigma,R}(E).
$$

Both conditional masses are bounded by their pair norms. Therefore $\mu_{\sigma,R}(E\le a-u)\le C e^{-Nu}$, and the same estimate holds for $R^\dagger$. Together with the combined mass on $[-u,u]$ this bounds either direct nonpositive tail by $C u$, including an atom at zero. Subtracting the adjoint leakage on $(0,y]$ gives the dominant-parity direct discrepancy $C u$ at every cut.

The free positive branch $\nu_R^+$ starts at $E_*=|\log(1+m)|$. Its upper mass bound on $[E_*,E_*+h]$ follows from $|k|\le C h$ there and a squared row bound $C|k|$. Balanced derivatives (3) gives the matching lower bound $c h^4$ **after taking the supremum over unit rows**. Indeed the full positive diagonal sum in signed window (6) has density at least $c|k|$ on a fixed small ball and the energy is at most $E_*+C|k|$ there. The cut at $a-u$ excludes $a-u\ge E_*+h_0$ for fixed small $h_0$ eventually, then gives $(a-u-E_*)_+^4\le C u$, where the subscript $+$ is the positive part.

For the other parity replace $a$ by $-a$. Below $-a-u$ the tail costs $C e^{-Nu}$, and the combined mass on $[-a-u,0]$ is at most

$$
C\big[u+(a+u-E_*)_+^4\big]
\le C'\big[u+(a-u-E_*)_+^4+16u^4\big]\le C''u .
$$

The identical subtraction proves the bound on $\eta_N(m)$, the direct discrepancy uniform over cuts, rows and both parities. The small probability never divides an absolute comparison error.

### 5. Normalization, time range and zero law, lines 286–366

Here $3\mid N$, $\beta=4\log N$ and $t$ is an integer separation. The two spatial profiles of size $N^{-3/2}$ give the translation average of the original point probe and summed sink. For full and electric readouts $c_i,e_i$ the two independent integrations give

$$
\begin{aligned}
\widehat\delta_t/(Z_N^2g^4)&=
(c_1\partial_0^c e_1-c_2\partial_0^c e_2)/g^4,\\
P_t/(Z_N^2g^4)&=
\big[(\partial_0^c c_1)(\partial_0^c e_2)
-(\partial_0^c c_2)(\partial_0^c e_1)\big]/g^4 .
\end{aligned}
$$

For the forward references $C_i,L_i$ in units of $c_i/g^2,e_i/g^2$ put $U_i=-\partial_0^c C_i$, $V_i=-\partial_0^c L_i$. The two expressions then read $C_2V_2-C_1V_1$ and $U_1V_2-U_2V_1$. Write $A=t^{-4}e^{-tE_*}$, $D=|m|+1/t$ and $\epsilon_N=\sup_m\epsilon_N(m)$.

Power clocks (4)–(5) holds through $4\le t\le N/3$. For $E_*>4\beta^{-1/64}$ its use of power propagation (2) is valid since $E_*\le2|m|$ on the cap. Otherwise the unshifted total-variation estimate applies. The shorter upper time in power clocks enters only at its subsequent smallness estimate. On $t_0\le t\le c_0 u^{-1/4}$ one has

$$
t\le c_0\beta^{1/192}<N/3,\qquad
t\beta^{-1/64}\le c_0\beta^{-1/96},\qquad
q=t^4\epsilon_N e^{t\min(E_*,4\beta^{-1/64})}
\le C t^4u\le C c_0^4 .
$$

The readout and negative difference errors are bounded by $CAq$ and $CADq$. Expanding each product gives

$$
\begin{aligned}
\left|\widehat\delta_t/(Z_N^2g^4)-(C_2V_2-C_1V_1)\right|
&\le C A^2D(2q+q^2),\\
\left|P_t/(Z_N^2g^4)-(U_1V_2-U_2V_1)\right|
&\le C A^2D^2(2q+q^2).
\end{aligned}
$$

The forward determinant is at least $c A^2D$ by signed window §4. Choose $c_0$ small enough for the first error to be at most half this margin. The forward quotient has magnitude at most $C D$, so the quotient changes by at most $C D t^4u$. Together with signed window (9) this gives line two of (6). For fixed $B>0$ and $|m|\ge B/t$, divide the error by $|m|$ to bound it by

$$
C\left[t_0^{-1}+(B t_0^3)^{-1}+(1+1/B)c_0^4\right]\le1/4
$$

by taking $t_0$ large and $c_0$ small depending on $B$. The derivative of $\sinh(\log(1+m))$ is $(1+(1+m)^{-2})/2\ge1/2$. Choose also $t_0>2592B$. Continuity gives a zero between $\pm B/t$ and the determinant stays positive throughout the cap. This regularity does not assert a simple zero or uniqueness.

At a zero, absorb $C|m|(t^{-1}+t^4u)$ to get $|m|\le C(t^{-4}+t^3u)$. For $t\to\infty$ with $t^7u\to0$, the quantity $\mu=t^4m$ is bounded, hence the zero lies in $[-1/t,1/t]$. The moving-clocks hypotheses hold at ratio bound two since $2t<N/2$ eventually and $t^4(1-1/t)^{-2t}\epsilon_N\to0$. As a check on the leading sign, the forward-integral calculation underlying signed clock roots (6) gives

$$
\pi^2t^4 C_2\to9/2,\quad \pi^2t^5 U_2\to18,\quad
\pi^2t^5 V_2\to9,\quad
\pi^2t^8 V_1=-9\mu/4-189/8+o(1),\quad
\pi^2t^8 U_1=o(1).
$$

The scaled determinant has leading coefficient $81/2$, and $18(9\mu/4+189/8)/(81/2)=\mu+21/2$. The remainder here uses moving clocks (4) at unit ratio, which only needs $t^7\epsilon_N\to0$ for the leading law. Thus $t^4m=-21/2+O(t^{-2}+t^7u)$. The stronger hypothesis $t^9\epsilon_N\to0$ of the older two-term result is unnecessary. Since $u\le C\beta^{-1/50}$, the time interval includes $t_0\le t\le c_1\beta^{1/200}$ for sufficiently small fixed $c_1$, and $t=o(\beta^{1/350})$ implies $t^7u\to0$.

### 6. Necessary conditions at the prescribed separation, lines 368–395

Set $t=N/3$, $p=\min(p_+,p_-)$, $X=\log((1-p)/p)$. For $j=1$ assume $|\widehat\delta_t|/(Z_N^2g^4)\ge\kappa N^{-9}$, or for $j=2$ assume $|P_t|/(Z_N^2g^4)\ge\kappa N^{-10}$, with fixed $\kappa>0$. Balanced derivatives (7) gives

$$
\frac{\kappa N^{-8}}{(1+X)^j}
\le C p^{2/3}(N^{-4}+\eta_N(m))^2\le C' p^{2/3}u^2.
$$

Raising to $3/2$ and using $p\le e^{-X}$ gives

$$
p\ge c_\kappa N^{-12}u^{-3}(1+X)^{-3j/2},
\qquad
X\le12\log N+\tfrac{3j}{2}\log(1+X)+3\log u+C_\kappa.
$$

First absorb the $\log(1+X)$ term to obtain $X=O_\kappa(\log N)$. Then

$$
3\log u=-\tfrac1{16}\log\beta+\tfrac34\log(1+\log\beta)+O(1)
=-\tfrac1{16}\log\log N+\tfrac34\log\log\log N+O(1).
$$

This recovers (8) with the minus sign in $3j/2-1/16$. If both full and electric diagonal signals of Ward Gram (1) at $\lfloor N/6\rfloor$ are also bounded above by $C_0N^{-4}$, balanced derivatives (9) yields $p\ge c_{\kappa,C_0}N^{-4}u^{-1}$. Neither lower-bound hypothesis nor these diagonal upper bounds are proved here.

## Scope qualifications

| location | qualification |
|---|---|
| §§1–4 | The rate depends on current multiplier (1)–(4) under separate review and the unrounded slice trace bound. The comparison concerns the specified zero-total-spatial-momentum current rows. |
| §5 | The power propagation estimate and forward asymptotics are inherited at their stated parameters. The upper clock is below the prescribed physical separation. |
| §6 | The parity bounds are necessary implications. Physical Ward tuning, full normalized sources on one trajectory, and continuum convergence remain open. |

## Submitted checker replay

```sh
git show 9e352ffb3a1acfe85bca2a97e8d50a960187408f:n1/research/november_majorana_transfer_20261201/check_wilson_spectral_rate_dec15.py | python3 -I -B -
```

```text
{'similarity': 41, 'determinant': 6602, 'two poles': 41, 'spectral variable': 1394, 'opposite orientation': 1394, 'substitution': 1394, 'uniform monotonicity': 363, 'dispersion difference': 9075, 'parity reflection': 2916, 'combined cuts': 2547, 'negative tail': 565, 'dominant parity': 366, 'adjoint leakage': 2862, 'reverse edge': 4096, 'log powers': 2, 'balance powers': 2, 'spectral cuts': 2, 'time power': 1, 'root power': 1, 'product control': 6561}
40225 exact checks passed
```

## Independent diagnostic

I ran the following standalone source with `python3 -I -B -`. The first part tests weighted symmetry and polynomial transport of nonsymmetric gauge blocks, followed by exact dispersion differences. The second part compares the paired spectra to direct transfer traces, including unequal and equal parity weights, the negative centered difference, mixed products and the integrated leading coefficient. Counts include repeated checks at different times. These finite tests do not certify uniform estimates or the inherited analytic inputs.

```python
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import factorial

hits = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, hits[label]))
    hits[label] += 1


def add(A, B):
    return tuple(x + y for x, y in zip(A, B))


def scale(f, A):
    return tuple(f * x for x in A)


def mul(A, B):
    a, b, c, d = A
    x, y, z, w = B
    return (a*x+b*z, a*y+b*w, c*x+d*z, c*y+d*w)


def det(A):
    a, b, c, d = A
    return a*d-b*c


def positive(A):
    return A[1] == A[2] and A[0] > 0 and det(A) > 0


I = (F(1), F(0), F(0), F(1))
for j, f in product(range(28), (F(1, 10), F(3, 4), F(1), F(4, 3), F(10))):
    x = F(j, 8)
    d = 1 + x*x/2
    G = (d, -2*x, -x*(4+x*x)/8, d)
    W = ((4+x*x)/16, 0, 0, 1)
    M = scale(f, G)
    check("weighted positive", det(G) == 1 and positive(mul(W, M)))
    A = add(I, M)
    S = mul(M, scale(1/det(A), (A[3], -A[1], -A[2], A[0])))
    check("compact interval", positive(mul(W, S))
          and positive(mul(W, add(I, scale(-1, S)))))
    for s in (F(1, 101), F(1, 2), F(100, 101)):
        defect = add(scale(s, I), scale(s-1, M))
        power, acc = I, scale(0, I)
        for n in range(1, 12):
            acc = add(power, scale(s, acc))
            power = mul(power, S)
            check("polynomial transport",
                  mul(add(scale(s**n, I), scale(-1, power)), A)
                  == mul(acc, defect))


def dispersion(d, w):
    H = d + sum(w)
    return H + (1 + sum(y*(2-y) for y in w))/H


grid = [F(j, 4) for j in range(9)]
for sign, x, y, z in product((-1, 0, 1), grid, grid, grid):
    m = F(sign, 2592)
    d = 1 + m
    H = d + x + y + z
    v = dispersion(d, (x, y, z))
    check("rest edge", H*(v-d-1/d)
          == (d+2-1/d)*(x+y+z) + 2*(x*y+y*z+z*x))
    if x < 2:
        h = (2-x)/3
        slope = (dispersion(d, (x+h, y, z))-v)*H*(H+h)/h
        check("axis slope", slope == 2+4*m+m*m+2*d*(y+z)
              + (y+z)**2 + y*y+z*z and slope > 1)

spectra = ((9, 1, 8, 1, 7, 2), (1, 9, 3, 8, 4, 6),
           (5, 5, 4, 4, 2, 2), (5, 3, 2, 7, 3, 3))
for N, lam in product((12, 15, 24, 51), spectra):
    Z = sum(v**N for v in lam)
    w = [F(v**N, Z) for v in lam]
    p = [sum(w[s::2]) for s in (0, 1)]
    pairs = [(i, j) for i, j in product(range(6), repeat=2) if (i+j) % 2]
    for t in range(4, N//3+1):
        rows = []
        for sign, electric in product((1, -1), (False, True)):
            entries = {}
            slots = defaultdict(F)
            for i, j in pairs:
                r = F(lam[i], lam[j])
                u = F((i+1)**2-sign*(j+2), 13)
                v = F((j+3)**2+sign*(i-1), 17) if electric else u
                entries[i, j] = u*v
                s = i % 2
                direct = w[i]*u*v/p[s]
                adjoint = w[j]*u*v/p[1-s]
                slots[r] += p[s]*direct
                slots[1/F(lam[j], lam[i])] += p[1-s]*adjoint
                check("parity equality",
                      direct*p[s] == r**N*adjoint*p[1-s])
                if not electric and 2**N*r**N*p[1-s] <= p[s]:
                    check("parity tail", 2**N*direct <= adjoint)

            def trace(tau):
                return sum(lam[i]**(N-tau)*lam[j]**tau*a
                           for (i, j), a in entries.items())/Z

            value = sum(a*r**(-t)/(1+r**(-N)) for r, a in slots.items())
            diff = sum(a*(r-1/r)*r**(-t)/(2*(1+r**(-N)))
                       for r, a in slots.items())
            check("thermal trace", value == trace(t))
            check("negative difference", diff == (trace(t-1)-trace(t+1))/2)
            rows.append((value, diff))
        (fp, rp), (bp, wp), (fm, rm), (bm, wm) = rows
        c1, c2 = fp-fm, fp+fm
        dc1, dc2 = rm-rp, -rp-rm
        de1, de2 = wm-wp, -wp-wm
        check("mixed determinant", c1*de1-c2*de2 == 2*(fp*wm+fm*wp))
        check("signed numerator", dc1*de2-dc2*de1 == 2*(rp*wm-rm*wp))


def radial(n):
    return F(factorial(n), 2**(n+1))


for j in range(-43, 44):
    mu = F(j, 2)
    C2, U2, V2 = 12*radial(3), 24*radial(4), 12*radial(4)
    V1 = -6*(mu*radial(3)+(1+F(3, 5))*radial(7)/8)
    D0, P0 = C2*V2, -U2*V1
    check("leading constants", D0 == F(81, 2) and P0/D0 == mu+F(21, 2))
    D2 = F(63, 8)*V2 + C2*F(603, 8)
    P2 = (-9*mu/2-F(1377, 8))*V2 - F(549, 4)*V1
    P2 -= U2*(-207*mu/16-F(16767, 32))
    check("next coefficient",
          (P2*D0-P0*D2)/D0**2 == 9*mu/4+F(1347, 8))


for loss, order in ((F(3, 32), 3), (F(1, 4), 10)):
    check("cut margin", loss-F(order+1, 48) > 0)
for j in (1, 2):
    check("floor powers", F(3, 2)*(8+j-j) == 12
          and F(3*j, 2)-F(3, 48) == F(24*j-1, 16))
check("time scales", F(1, 200) < F(1, 192) < F(1, 64)
      and F(7, 350) < F(1, 48))
print(dict(hits))
print("Independent spectral diagnostic:", sum(hits.values()), "exact checks passed")
```

```text
{'weighted positive': 140, 'compact interval': 140, 'polynomial transport': 4620, 'rest edge': 2187, 'axis slope': 1944, 'parity equality': 6336, 'thermal trace': 352, 'negative difference': 352, 'mixed determinant': 88, 'signed numerator': 88, 'parity tail': 440, 'leading constants': 87, 'next coefficient': 87, 'cut margin': 2, 'floor powers': 2, 'time scales': 1}
Independent spectral diagnostic: 16866 exact checks passed
```

Signed by OpenAI Codex GPT-6 /root/rate_review, under Li Botao.
