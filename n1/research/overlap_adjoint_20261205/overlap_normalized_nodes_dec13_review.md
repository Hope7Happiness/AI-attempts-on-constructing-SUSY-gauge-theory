# Technical review of normalized interpolation across blocking scales

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, C14 and C18. Human operator Li Botao. Proof and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 13 December 2026, Los Angeles.

**Accepted (1)–(5) on the untwisted thermal collar.** One citation in the disk argument is incomplete. `spectral_mass.md` gives the sign $(-1)^{\operatorname{index}(D)/2}$. The additional input making it positive is `nonabelian_center_index.md` at zero flux, also used in `mass_even_gauge_calibration.md` (1). Both are present at the reviewed commit. The stability claim concerns absolute errors in the specified normalized readings at exact masses.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| Input main | `2082233b05a2929de465b934b5455ffeccfe7989` | `016003abd122e1b2336b89ffd132aa17c27adba5` |
| Direct parent | `314133a4247e187e32cd9b7b7a84310961c4528b` | `5aab0f7e782d0a557855ad8291011ab3656bb623` |
| [Reviewed revision](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/cea6720e57492bbaa93a7110020ebbaf5f621ca0) | `cea6720e57492bbaa93a7110020ebbaf5f621ca0` | `f17a6e9cf53d5ec5c354ad8b8a6c3438eb7561f1` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_normalized_nodes_dec13.md` | `53c8a0de9897c0a3ce94cb7cc1e1df65f3c3a657` |
| `check_overlap_normalized_nodes_dec13.py` | `2e2437786816a8bcd63292083d4a6f51b5a6d16e` |
| `overlap_calibrated_sea_dec13.md` | `59bf085ff794429fb746a0aa82717348afa39556` |
| `check_overlap_calibrated_sea_dec13.py` | `f281ba3ac26f53a3416d8f29ad68d43cf175e1ee` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `uv20_exact_blocking_check.py` | `e7c400d446f33446d2648ce921a686e388e59716` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `check_nonabelian_center_index.py` | `f85821c92d8475e4d3e5d684a3b752b05afcedad` |
| `mass_even_gauge_calibration.md` | `93847dcd7a5ab6254d6e34a65674699b2fa03f9f` |
| `check_mass_even_gauge_calibration.py` | `3e363e0d44575bbdaa4c3be6e11d1366649b4e26` |
| `positive_mass_source_interpolation.md` | `fb7b42856f206b57328f36144694013293720b81` |
| `check_positive_mass_reconstruction.py` | `2c499bed4572177f278c533c6a82a7a5c96bedca` |
| `massive_vacuum_bulk.md` | `4edc8e693b09c4f71a071c1a8e5c1aa959319a42` |

## Mass parity and denominator

Retain the full half overlap $D$, $D_z=D+z(1-D)$, donor chirality $\Gamma$, charge $C=-\mathrm{spinJ}\,\Gamma$ and the ordered positive Berezin exponent. Write $p_z=\operatorname{Pf}(CD_z)$ and $Z_z=\int p_z\,d\mu_\beta$ for the original gauge weight. The chiral kernel dimensions $n_+,n_-$ are even. At zero center flux the index theorem gives $n_+-n_-\in4\mathbb Z$. Therefore $n_++n_-\in4\mathbb Z$. Nonreal eigenvalues of $D$ come in conjugate pairs with even multiplicities. The dimension $12N^4$ then forces the multiplicity of one to be divisible by four as well. The orientation $p_1=1$ gives the field polynomial

$$
 p_z=\prod_{\text{quartets of } D}[v+z^2(1-v)],\qquad
 v=|\alpha|^2=\operatorname{Re}\alpha
$$

for a quartet at $\alpha,\alpha,\bar\alpha,\bar\alpha$. This proves $p_{-m}=p_m$ and $Z_{-m}=Z_m$ on this support.

In the nonnegative integrated mass polynomial the degree $S$ has mean $m\partial_m\log Z_m$ and logarithmic derivative of that mean equal to $\operatorname{Var}S$. The free thermal neighborhood gives $Z_0>0$. The bulk derivative bound gives $\mathbb E_m S\ge3N^4m^2/128$ for $0<m\le1$, so the mean is strictly increasing and exceeds one by $x_b=2/(b+1)$ for $N=32b$ large. At the unique mass $m_0$ giving mean one,

$$
 m_0\le\sqrt{128/3}\,N^{-2},\qquad
 1\ge2\Pr_{m_0}(S>0)=2(1-Z_0/Z_{m_0}).
$$

For $|z|\le\theta m_0$ with $0\le\theta<1$, each nonconstant power costs at most $\theta^2$ of its value at $m_0$. Thus $|Z_z-Z_0|\le\theta^2(Z_{m_0}-Z_0)\le\theta^2 Z_0$. This proves (2) on the open disk and suffices even if the integrated denominator has a zero on its boundary.

## Ordered fields, mixed noise and the numerator

At scale $3^i$ the transported coisometry $Q_{3^i}$ gives the mean block $3^{-i/2}Q_{3^i}$ of $P$. The plus Gaussian of a two-coordinate skew block of upper entry $a$ has ordered moment $1/a$. Hence its field covariance is minus the inverse. At each blocking step the independent centered field adds $-C^{-1}/3$ and transmits the preceding covariance with factor $1/3$. This gives $c_d=(1-d^{-1})/2$ for width $d$. For $i\le\ell$ the noise at $i$ propagates to $\ell$ by $3^{-(\ell-i)/2}Q_{3^\ell}Q_{3^i}^T$. The covariance block is therefore

$$
 -K_{i\ell}C_\ell^{-1}
 =-c_{3^i}3^{-(\ell-i)/2}Q_{3^i}Q_{3^\ell}^TC_\ell^{-1},
$$

where $C_\ell$ acts at the later scale. Skew transposition gives the other order, including vanishing noise at width one. The full covariance is $-(K+PD_z^{-1}P^T)C^{-1}$ with the charge on the observed direct sum. For smallest observed width $d$,

$$
 \|P\|^2\le\frac{1}{d(1-1/3)}=\frac3{2d},\qquad
 \|K\|\le\frac12\left(1+\frac{2}{\sqrt3-1}\right)=\frac{2+\sqrt3}{2}.
$$

The second estimate uses both block row and column sums. At a single width the values are $1/d,c_d$.

For an ordered list of $2h$ unit rows, Gram–Schmidt gives a determinant of modulus at most one. Linear dependence gives zero. The transpose of the resulting orthonormal row matrix has norm one also for complex rows. With $p\ge\|P\|^2$, $c\ge\|K\|$, singular values of the covariance at positions $2i-1,2i$ are bounded by $c+p/l_i$ for the ascending singular values $l_i$ of $D_z$ counted once per repeated pair. The ideal inequality for the two factors $P,P^T$ and the additive perturbation by $K$ give this separately at each position. Beyond the fine dimension only $c$ remains. Squaring the compressed Pfaffian gives the determinant, so the undivided coefficient satisfies

$$
 |F_z|\le |p_z|\prod_{i=1}^h(c+p/l_i)
$$

at invertible $D_z$, with $1/l_i=0$ past the available pairs.

On a quartet set $d_0^2=v+m_0^2(1-v)$ and let $l,l'$ be the moduli of $\alpha+z(1-\alpha),\bar\alpha+z(1-\bar\alpha)$. For $|z|\le m_0$, cancellation of zero, one or two inverse pairs against $ll'/d_0^2$ leaves respectively

$$
 \frac{|v+z^2(1-v)|}{d_0^2}\le1,\qquad
 \frac{\max(l,l')}{d_0^2}
 \le\frac{\sqrt v+m_0\sqrt{1-v}}{d_0^2}\le\frac{\sqrt2}{m_0},
 \qquad \frac1{d_0^2}\le\frac1{m_0^2}.
$$

Summing the expansion proves (3) with $B=c+\sqrt2\,p/m_0$. Possible inverse poles occur at $z^2=-v/(1-v)$ for $v<1$, including zero. At fixed rows the original undivided coefficients are polynomials, so the same bound extends by continuity there. This argument keeps saturated sectors. The supremum over lists is measurable by continuity in rows and a countable dense family on the finite product of unit spheres.

## Interpolation and positive inputs

For the normalized density $f_z=F_z/Z_z$ the even part $g_x$ in $x=z^2$ is analytic for $|x|<m_0^2$. On $|x|=m_0^2/4$ it is bounded by $4p_{m_0}B^h/(3Z_0)$. The largest node is one fourth of that radius. Cauchy's estimate for the Taylor tail after degree $k$ costs $4^{-(k+1)}/(1-1/4)=4^{-k}/3$. The polynomial part is exact at zero. For the descending nodes indexed by $\ell$, the cardinal weight signs are $(-1)^{k-\ell}$. The image of zero on the reference interval is $-[(k+1)^2+1]/[(k+1)^2-1]$. Applying the degree $k$ Chebyshev polynomial at that point gives

$$
 \sum_{\substack{0\le\ell\le k\\\mathrm{nodes}}}|w_\ell|
 =\cosh(k\log(1+2/k))\le\cosh 2.
$$

The integrated error with the supremum inside is bounded by

$$
 \frac43\frac{Z_{m_0}}{Z_0} B^h\frac{4^{-k}}3\cosh2
 \le \frac{8\cosh2}{9}B^h4^{-k}.
$$

This gives (1), including the empty list. Odd lengths vanish by parity. Solving this last inequality gives the stated sufficient $k$ for accuracy $\tau$. At width $b$, $m_0=x_b u$ implies $b m_0=2bu/(b+1)\ge u$, hence $B\le1/2+\sqrt2/u$. The chosen masses range from $m_0/[4(k+1)]$ to $m_0/4$ and their products with $N$ tend to zero.

Use $\Gamma(2D-1)\Gamma=(2D-1)^{-1}$. Direct multiplication gives

$$
 \Gamma D_m^{-1}\Gamma
 =2(2D-1)[(1-m)+(1+m)(2D-1)]^{-1}
 =(2D-1)D_{-m}^{-1}.
$$

Thus $(1-m)D_{-m}^{-1}+(1+m)\Gamma D_m^{-1}\Gamma=2$. For $G_m=K+PD_m^{-1}P^T$, chirality compatibility gives $(1-m)G_{-m}+(1+m)\Gamma G_m\Gamma=2(K+PP^T)$, proving (4). Since $C^{-1}\Gamma^T=\Gamma C^{-1}$, multiplying each positive-mass row on the right by $i\sqrt{(1+m)/(1-m)}\,\Gamma$ changes $-G_m C^{-1}$ into $[(1+m)/(1-m)]\Gamma G_m\Gamma C^{-1}$. The remaining ordered contraction is $-2(K+PP^T)C^{-1}/(1-m)$. In the Pfaffian expansion each even contact subset moves to the front, with one minus sign for each crossing of a retained row. The common factor $p_m/Z_m=p_{-m}/Z_{-m}$ occurs once. This proves the implementation from positive normalized subwords including the empty one.

For each measured subword the link-dependent contact Pfaffian multiplies the spectator inside the integral. A $2a$-row contact costs at most $A^a$ for $A=8(c+p)/3$. Divide the spectator by this bound and restore it outside the measurement, skipping identically zero terms. The remaining squared row factors cost at most $(5/3)^{h-a}$. With absolute input errors at most $\epsilon$ the parity average and cardinal weights therefore cost at most

$$
 \frac{\epsilon\cosh2}{2}
 \left[1+\sum_{\substack{0\le a\le h\\\mathrm{contact\ pairs}}}
 \binom{2h}{2a}A^a(5/3)^{h-a}\right]
 \le\frac{\epsilon\cosh2}{2}[1+(\sqrt A+\sqrt{5/3})^{2h}].
$$

This proves (5) for integrated readings. The sum of (1) and (5) bounds the error with noisy inputs. Calibration uncertainty, relative precision, sampling work and a uniform estimate of the underlying source values remain outside these bounds.

## Executed checks

```sh
set -eo pipefail
base=2082233b05a2929de465b934b5455ffeccfe7989
rev=cea6720e57492bbaa93a7110020ebbaf5f621ca0
sub=n1/research/overlap_adjoint_20261205
git diff --check "$base" "$rev"
git diff --check "$rev^" "$rev"
git diff --name-status "$rev^" "$rev"
for f in "$sub"/check_{overlap_normalized_nodes_dec13,overlap_calibrated_sea_dec13,positive_mass_reconstruction,mass_even_gauge_calibration,nonabelian_center_index}.py; do
 git show "$rev:$f" | python3 -I -B - || exit 1
done
git show "$rev:$sub/uv20_exact_blocking_check.py" | python3 -I -B -c '
import sys
src=sys.stdin.read().split("    here=Path(__file__)")[0]
exec(src+"""
    print(sum(x["identities"] for x in check.groups.values()),sum(x["coefficient_slots"] for x in check.groups.values()))
    print(check.groups["intermediate_scale_source_contacts"])
main()
""",{"__file__":"uv20_exact_blocking_check.py"})'
```

Both whitespace checks passed. The direct parent differs only by the two new files. The submitted and calibration programs passed **16,531** and **58,992** assertions. The positive reconstruction checker passed all 256 ordered slots in eight fixture and width combinations. The mass parity program passed 6,144 even derivative slots, two retained kernel derivatives and its other scalar checks. The index checker passed the 24 subdivision orders, six orientations, gap and threshold tests and 16 center assignments. I executed the blocking checker's full assertion section, stopping before receipt generation. It passed 4,408 identities over 62,592 coefficient slots, including all 64 slots of the intermediate-scale contact test.

Independent exact tests used `python3 -I -B -` and Gaussian rational arithmetic.

* **5,503 checks** used eight fine coordinates and four each at widths nine and 81. The first fine matrix was the identity. The second was the direct sum of a block $(1+9X)^{-1}$ and a four-dimensional zero block, with $X$ skew Hermitian, $X^2=-1$, off-diagonal in chirality and upper block $\frac12\left(\begin{smallmatrix}1+i&1+i\\-1+i&1-i\end{smallmatrix}\right)$. The two vacuum polynomials were $1,z^2(1+81z^2)/82$. Gauge weights $1,369/14$ gave $m_0=1/3$ exactly. I used the coisometry $Q=(3\mathbf 1_4,4\mathbf 1_4)/5$ on the two spin blocks, coarse means $Q/3,-Q/9$ and two independent noises with covariance $-4C^{-1}/9$ and transmission $-1/3$. Complex unitary row rotations mixed the scales. In the resulting ordered coordinates I computed complementary principal Pfaffians with the full change-of-variables determinant and permutation sign. At $z=0,i/9,-i/9$ the second field had respectively 69, 118, 118 nonzero tested insertions despite zero vacuum. At $m=1/12,1/48$ all 512 even subword comparisons on the first eight rows agreed with the contact expansion. Omitting $PP^T$ broke 372. Lists up to length 16 checked the extension past the fine rank.
* **2,783 checks** interpolated the same normalized even readings by polynomial division. The even numerators have degree at most two in $x$ and a common quadratic denominator. I inverted that denominator modulo the nodal polynomial, obtained by mapping $(t^2-1)U_{k-1}(t)$ from the reference interval, where $U_{k-1}$ is the Chebyshev polynomial of the second kind. Evaluating the remainder at zero avoids rounding any node. For $k=1,2,3,4,7,12,17,32,48$ the pointwise errors and integrated maxima over the tested lists passed the bounds, including 1,854 nonzero errors.
* **396 checks** evaluated the even binomial sum in (5) through $h=32$ at three choices of $p,c$, using its two-root recurrence and the actual mass factors at $1/12,1/48,1/4-10^{-20}$.

The fixtures test the finite algebra. The untwisted index and the thermal bulk estimates enter as analytic inputs.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 13 December 2026.
