# Analytic review of zero-mass terminal coefficients and translated projections

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted through (8)** in the [zero-mass note](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/8a2cfafe80bbc3eb25fdf405b8e0af847d65265e/n1/research/overlap_adjoint_20261205/overlap_massless_visibility_dec13.md), conditional on the cited exterior and translated-moment theorems. The [translated projections](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/55a98946fd4bd057a13f4e49cb33bd99e38c7aee/n1/research/overlap_adjoint_20261205/overlap_translated_frames_dec13.md) remain accepted through (7). Uniform bounds for the low-mode integrals in (3) remain open.

## Immutable revisions

| Revision | Commit | Tree |
|---|---|---|
| Input main | `8841cf324f9c797b953dd56893a973d2abd99705` | `eabceb411c810afa18393e3aa8768f78e7e8e008` |
| Original translated projections | `5a5c687522425878771527dce25779f1c722cf0a` | `e8dadd791ce8036d3686c3418b35d8e785c7850b` |
| Expanded coefficient proof | `2d695fd5eb25c135d649f9644e8f35b89c130790` | `fb5a0fffd194df625ff2428d69ddfa23d9ab8a82` |
| Projection clarification | `220252ce1622e7f6d0adc542ef682607199fb840` | `b66a9510d72ecfaca70ff79eaf652241c4ac2df6` |
| Massless visibility | `f7e23429565effe6242ca931b554ac2e5fa05def` | `f5bc01209ae72334d64897b606212cfab812bd15` |
| Coefficient displays | `f1bdb3b2c080a8cce7deff7c4cdb87c084bf6128` | `92f6517856d5131b07abe88093af48bf537751d6` |
| Translated proof pin | `55a98946fd4bd057a13f4e49cb33bd99e38c7aee` | `ad6e2d50ff5920b5e5238090ea0ba040ca2f3b74` |
| Final visibility pins | `8a2cfafe80bbc3eb25fdf405b8e0af847d65265e` | `d01cc4d191d94c120bc6ea8665fab76cafd837b5` |

| File under `n1/research/overlap_adjoint_20261205` | Final Git blob |
|---|---|
| `overlap_massless_visibility_dec13.md` | `ca086e01f04d37a84e73e96fae2f9d41ccf9fd98` |
| `check_overlap_massless_visibility_dec13.py` | `f6b2a0a34cacc84a230320c3d362e1a19505a643` |
| `overlap_translated_frames_dec13.md` | `b148ebff2e2eaeef515ed56939e415a8c227c4b7` |
| `check_overlap_translated_frames_dec13.py` | `bb9cf8a19ac0ba5c6740c9ad66c2c436e4398156` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |
| `check_overlap_coefficient_laws_dec13.py` | `e8940130eb5904e2a52df430dcd64de81ea8a48d` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `terminal_low_mode_visibility.md` | `9d585c5c9acd054f96b10aba6efcb95c4ff608bf` |
| `terminal_paired_visibility.md` | `a6935f243e4caccd35704daf009ba82e8409b710` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |

I checked the expanded count and mass-circle argument and the diff `2d695fd5..220252ce`. Each transported coisometry $Q_{b,x}$ gives an orthogonal projection $P_{b,x}=Q_{b,x}^TQ_{b,x}$. Averaging over fine origins gives $0\le\overline P_b\le1$. No step uses idempotence of this average. The translated proof changed from `0a823e2f83283f10f9cb323db65ab09ddc9c0e56` to `f0e3ad5a93c355b11ac600e4e11176a8675717aa` only by this clarification and by replacing coefficient blob `37a32826380429dd1df0563966696c30135c3b6c` with `d1e5de1a8ca4412ee76432889139a6608503951a`.

I compared the complete trees `f7e23429..8a2cfafe`. The expanded coefficient proof changed ten delimiter lines around five displays. Two lines in the translated proof and four in the visibility proof changed only commit links and blob pins. The original visibility blob was `a4cdc27dd8eace59ad6efcefe18c2faef8bce585`. The final three blobs are in the table. All three checkers are byte-identical across this comparison.

## Signed translations and low marks

Use the original untwisted half overlap $D$ with the positive Majorana exponent, thermal seam and compact gauge collar. Keep $N=32\cdot3^i$, $V=N^4$, $\beta/\log N$ in the given compact positive interval, ternary width $b$, period $n=N/b$, rank $r=12n^4$ and $x_b=2/(b+1)$. In the original gauge weight $d\mu_\beta$, $p_{2j}$ is the uniform mass coefficient and $P_{2j}$ its integral, with $P_0=Z_0$. Write $\mathbb E^{(j)}$ for expectation at density $p_{2j}/P_{2j}$.

Let $j_{\rm f}(m)$ be the free expected quartet count at mass $m$. For $1\le j\le j_{\rm f}(1/2)$ the thermal signs enter the mark matrix $A_j$ of the exterior proof and each translated projection by the same conjugation. At $p_{2j}=0$ choose $A_j=0$. Its trace is at most one. With $\delta=n^2\beta^{-1/440}\log\beta$ the fixed-origin mass coefficient satisfies

$$
 \frac{\int p_{2j}^{Q_b}\,d\mu_\beta}{P_{2j}}
 \le\mathbb E^{(j)}\operatorname{Tr}(A_jP_{b,0})
 =\mathbb E^{(j)}\operatorname{Tr}(A_j\overline P_b)
 \le\mathbb E^{(j)}\|\overline P_b\|_{\rm op}
 \le C\delta .
$$

For a spectral projection $\Pi$ selected covariantly, use $\Pi/\operatorname{rank}\Pi$ on positive rank and zero otherwise. This gives (2) also at $j=0$. The result controls a fraction of the trace. Multiplying it by a growing rank can lose the gain for individual singular values.

For $c_0/b\le h\le1$, put $\Pi_h=\mathbf1_{[0,h]}(|D|)$. The identity $D^\dagger D=(D+D^\dagger)/2$ and polynomial interpolation show that $\Pi_h$ commutes with $D$ and chirality and inherits the transpose charge and reality relations. The matrix $D\Pi_h+1-\Pi_h$ has the same kernel and obeys the circle identity. In the uniform product each squared singular value $v_i$ for $v_i>h^2$ becomes one. Restoring the factor $v_i$ once per high quartet gives precisely $p_{2j,h}$, including $p_{0,h}=p_0$. The exterior proof now gives (4) with a covariant, origin-independent $A_{j,h}$, since all equal eigenvalues have equal weights.

On the high space $K_>=(D^{-1}-1)(1-\Pi_h)$ is anti-Hermitian and has squared singular values $(1-v_i)/v_i\le h^{-2}$. Regularize only the low block by the phase of $2D-1$. Away from finitely many singular angles, subtracting the two inverse matrices gives $K_>$. In the ratio of scalar Pfaffians deform the high block with real mass $m$ from one to zero. The determinant ratio equals

$$
 \prod_{\substack{i\ {\rm quartets}\\v_i>h^2}}
      [v_i+m^2(1-v_i)]^2>0 .
$$

At mass one the ratio of Pfaffians is one, fixing the positive square root along this path independently of the low phase. This proves the scalar and the source factor in (5). The limit uses undivided coefficients, so invisible kernels and saturated components survive with their correct weights. Chirality Hermiticity at nonzero phase is unnecessary.

## Exceptional integral

Under $\delta\le1$ and for large $N$,

$$
 k\le3n^4\le\frac{3\beta^{1/220}}{(\log\beta)^2}
     \le j_{\rm f}(1/2).
$$

In the integral of (4), the weight $p_{2j,h}\,d\mu_\beta$ is invariant. Replace $P_{b,0}$ by $\overline P_b$ inside the trace before splitting at $\|\overline P_b\|_{\rm op}=e C\delta$. On the exceptional set use $p_{2j,h}\le p_{2j}$ and the translated moment of order $r_b=\lceil V\beta^{-1/220}/b\rceil$ under the full coefficient law. Hence

$$
 \int p_{2j,h}^{Q_b}\,d\mu_\beta
 \le e C\delta\int p_{2j,h}\,d\mu_\beta+e^{-r_b}P_{2j}.
$$

Every additional high mark contributes $x_b^2(1-v_i)/v_i$. In the power of the sum of these nonnegative weights every distinct selection occurs with its factorial multiplicity. Thus at a fixed low count $l$ the total cost up through $k$ marks is at most

$$
 \sum_{\substack{0\le j-l\le k-l\\{\rm high\ mark\ counts}}}
 \frac{(3V x_b^2/h^2)^{j-l}}{(j-l)!}
 \le(1+12V/c_0^2)^k .
$$

Since $r_b\ge N^3\beta^{-1/220}$, the logarithm divided by $r_b$ is at most $C_{c_0}\beta^{1/110}\log V/N^3$, tending to zero. Integrate and divide by $Z_0$. The low count zero contributes exactly one. With $B_k(h)$ and $S_k(h)$ the vacuum-normalized positive-degree sums in (3) for the full and terminal low coefficients, respectively, this proves

$$
 S_k(h)\le C\delta B_k(h)+e^{-r_b/2}(1+B_k(h)).
$$

An exceptional event can carry all the restricted positive-degree weight. The full coefficient probability is essential here.

## Top coefficient and ordered contacts

For the invertible phase calculation, interpolate the compressed inverse minus the identity by multiplying the high part by $t\in[0,1]$. The compressed sum remains anti-Hermitian. The inverse of the identity plus $x_b$ times this sum has norm at most one. Differentiation of one half the log determinant modulus gives the bound

$$
 \frac12 r x_b\|Q_bK_>Q_b^T\|_{\rm op}\le\frac{r x_b}{2h}.
$$

No commutation of the compressed summands is required. Exponentiate the two inequalities before taking the zero-phase limit. Both undivided polynomials can then vanish. At the original field the polynomials are nonnegative. With $d_b=(1+b^{-1})/2$ the top density is $T_b=d_b^{r/2}p(x_bP_{b,0})$. Consequently

$$
 e^{-r x_b/(2h)}(1+S_{r/4}(h))
 \le \frac{\int T_b\,d\mu_\beta}{d_b^{r/2}Z_0}
 \le e^{r x_b/(2h)}(1+S_{r/4}(h)).
$$

The constant term of the original polynomial gives the additional lower bound one.

The sign of the ordered two-row coefficient is opposite to the odd-source quadratic. The original noise contributes $-c_b C^{-1}$ for $c_b=(1-b^{-1})/2$, restoration of the raw field contributes $-b^{-1}C^{-1}$, and (5) contributes $-b^{-1}Q_b K_> Q_b^T C^{-1}$. Their sum is

$$
 -d_b C^{-1}-b^{-1}Q_b K_> Q_b^T C^{-1}.
$$

For $2l$ rows $F$ of individual norm at most one, the term without low slots differs from $p_0\operatorname{Pf}(-d_b F C^{-1}F^T)$ by at most $C_l p_0(bh)^{-1}(1+(bh)^{-1})^{l-1}$ by expanding each pairing difference. For a choice of $2a>0$ low slots, Cauchy–Binet bounds the squared row minors by the Gram determinant, at most one. For the increasing ordered low coefficients the exact identity is

$$
 \|I_{2a,h}^{Q_b}\|^2
 =\sum_{\substack{j+j'=a,\ 0\le j,j'\le r/4\\{\rm mark\ counts}}}
   p_{2j,h}^{Q_b}p_{2j',h}^{Q_b}.
$$

Each contributing index for $a\le l$ is at most $k=\min(l,r/4)$. Use $b^{-2a}\le x_b^{2a}$ and positivity, then remove the constant term. This bounds the sum of the weighted norms squared by the difference of squares of the truncated terminal polynomial and $p_0$. After integration the two factors of that difference have integrals $Z_0 S_k(h)$ and $Z_0(2+S_k(h))$. Cauchy–Schwarz gives exactly the square root in (8). The remaining Gaussian pairings and slot choices cost at most $C_l(1+(bh)^{-1})^l$. Gauge-dependent rows are allowed because the bounds are pointwise. A bounded spectator costs its supremum norm.

## Scope of the conclusion

At fixed period and $h=c_0/b$, $r x_b/(2h)\le r/c_0$. Thus $B_{r/4}(c_0/b)\le C/\delta$ suffices for a bounded top and the entire fixed terminal algebra. At fixed degree, $bh\to\infty$ and $\delta B_k(h)\to0$ with $\delta\le1$ imply $S_k(h)\to0$ since $e^{-r_b/2}/\delta\to0$. The contact then vanishes for an odd group with site support disjoint from the other rows.

On invertible fields $p_{2,h}/p_0$ is one quarter of $\operatorname{Tr}(\Pi_h[(D^\dagger D)^{-1}-1])$ by quartet multiplicity. At nullity four the sole mark must saturate the kernel and $p_{2,h}=p_2$. At nullity at least eight the coefficient is zero. This verifies both terms of $B_1(h)$, including every kernel of dimension four. No uniform estimate for these two integrals or for simultaneous higher marks follows. Growing row norms, cutoff-dependent current renormalizations and unconditional closure of C14 or C18 remain outside the result.

## Executed checks

```sh
git diff 2d695fd5eb25c135d649f9644e8f35b89c130790 220252ce1622e7f6d0adc542ef682607199fb840
rev=f7e23429565effe6242ca931b554ac2e5fa05def
new=8a2cfafe80bbc3eb25fdf405b8e0af847d65265e
sub=n1/research/overlap_adjoint_20261205
git diff "$rev" "$new"
git diff --check "$rev" "$new"
git diff --check 5a5c687522425878771527dce25779f1c722cf0a "$new"
git ls-tree -l "$new:$sub"
for f in check_overlap_massless_visibility_dec13.py check_overlap_translated_frames_dec13.py check_overlap_coefficient_laws_dec13.py
do
  git show "$new:$sub/$f" | python3 -I -B - || exit 1
done
```

The whitespace checks passed. Replays at both visibility revisions passed **36,621**, **336,562** and **50,423** assertions in that order.

For an independent exact test via `python3 -I -B -u -` I used sixteen fine and eight output slots. With projected variables $w=Q\lambda+\xi$ and auxiliary skew matrix $B$ on the outputs, direct Berezin integration in order $(w,\lambda)$ uses complementary Pfaffians of

$$
 \begin{pmatrix}
 B & -BQ\\
 -Q^T B & CD+Q^T BQ
 \end{pmatrix}
$$

with the permutation sign and division by $\operatorname{Pf}B$. I used $B=-C$ on the outputs for the doubled coefficients. For $w=\sqrt b\,\chi_b$ I used $B=C/(b c_b)$ on the outputs and multiplied each ordered insertion of $2a$ slots by $b^{-a}$. I compared every even output subset with the reconstruction from low doubled coefficients, the high scalar and the signed Gaussian pairings. Ten fixtures covered nullities zero, four, eight, twelve and sixteen, a chiral kernel, partial and complete invisibility, repeated singular values and the contact endpoint. I used $h=1/3,4/5,1$, including equality at the cutoff, and $b=3,9,27$. Three invertible splits had noncommuting compressed low and high matrices.

| Independent calculation | Counted assertions |
|---|---:|
| Input identities and high/low split | 150 |
| Mass signs, parity and exterior norm | 350 |
| Doubled reconstruction | 3,840 |
| Raw ordered reconstruction | 11,520 |
| Top identity and two-sided bounds | 270 |
| Truncated norms for all four row degrees | 360 |
| **Pfaffian and matrix total** | **16,490** |

A separate `python3 -I -B -` calculation enumerated the marked subsets of six quartets with exact rational weights. I used three-field mixtures, one ordinary field and two exceptional fields. The exceptional weights were in ratio two to three, scaled to satisfy the full-law tail at every count through $k$. I chose the tail bound to equal $(1+6x_b^2/h^2)^{-2k}$ to check the absorption step exactly. These tests included 216 mixtures with the entire restricted positive-degree weight on the exceptional set.

| Independent calculation | Counted assertions |
|---|---:|
| High-mark decomposition and factorial estimate | 1,512 |
| Full-law probabilities and restricted domination | 4,536 |
| Vacuum, binomial, averaging and final estimates | 2,592 |
| Concentration in the restricted law | 216 |
| **Finite mixture total** | **8,856** |

The independent total is **25,346**. These finite checks test algebra and normalization. No interacting gauge integral was simulated.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
