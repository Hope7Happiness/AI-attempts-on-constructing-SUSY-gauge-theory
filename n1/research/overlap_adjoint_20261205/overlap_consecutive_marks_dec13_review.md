# Analytic review of consecutive ordered overlap mass marks

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. Derivation and submitted diagnostics by OpenAI Codex GPT-6 `/root`. Distinct internal AI reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted (2), (1) and the stronger coefficientwise form of (1a)** at the corrected revision below. I take the full-rectangle case of translated slices (1) as an input under separate review. Control of the resulting ordered integrals in massless vacuum units remains open.

## Immutable scope

| Revision | Commit | Tree |
|---|---|---|
| Input main | `8df77dd2545b8dd2a37a0cc63685adc439a09f75` | `d17ebb8b1ee67f196be64c7defc8a65c53ab54e3` |
| Translated slices | `8d9415e0e547501cbba13015790b62b40ad33232` | `19b851fe75623a5c59e88ecad4a30476bd87ffb1` |
| First candidate | `90fc9154c12df8d3e54c0ae960290a7869ecdd78` | `bf2f4c4281462d2f02467e0cd6f1ec2690cc07e9` |
| [Reviewed correction](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e256dbcd0790882a89d3a888d72ec117b611c4f1) | `e256dbcd0790882a89d3a888d72ec117b611c4f1` | `acabd5f72436e057e2470267562ebe5383593a02` |

| File relative to `n1/research/overlap_adjoint_20261205` | Git blob |
|---|---|
| `overlap_consecutive_marks_dec13.md` | `797f02f5e6892ae68f61860e22e739eb0ddeefce` |
| `check_overlap_consecutive_marks_dec13.py` | `0352cf7161d6a20653eb32b395775f41fad792d8` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` |
| `overlap_translated_slices_dec13.md` | `657578a2cabe486a8636ac620ef87b9526c7b781` |
| `overlap_coefficient_laws_dec13.md` | `cfe0608166ac0852715f81b19fdab8077ea3b58b` |

I checked the [November spin matrices](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Cliff.lean#L31-L42), blob `aaea3fc5d8732937cb78b2bf3ab4575ca3fae30d`. With $e=\mathrm i\sigma_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, the frame is $\mathrm{spinJ}=\operatorname{diag}(e,e)$, $C=-\mathrm{spinJ}\,\mathrm{chir}=\operatorname{diag}(-e,e)$. The first candidate reversed both signs in the example. The revised example and the checker's charge matrix match the source. This resolves the convention discrepancy.

## Invertible fields and the pair law

Keep the half overlap $D$, positive Berezin exponent, original gauge collar and thermal seam. At $N=32\cdot3^i$, $V=N^4$, the squared singular values in increasing quartet order are $v_1,\ldots,v_{3V}$. For ternary $1\le b\le N/32$ put $n=N/b$ and $l=3n^4$. The real spin-independent coisometry $Q$ has $r=4l$ rows. Exterior marks (1), (8), (9) give the insertion polynomial $p(xQ^TQ)$ and $p_0=\prod_{i\ \mathrm{quartets}}v_i$.

Multiplying $D+D^\dagger=2D^\dagger D$ on the left by $(D^\dagger)^{-1}$ and on the right by $D^{-1}$ gives $D^{-1}+(D^\dagger)^{-1}=2$. Normality and chiral Hermiticity then give

$$
 K_D=D^{-1}-1=\begin{pmatrix}0&T\\-T^\dagger&0\end{pmatrix},
 \qquad K_D^\dagger K_D=(D^\dagger D)^{-1}-1.
$$

The two chiral spaces have equal dimension. The nonzero spectra of $T^\dagger T$ and $TT^\dagger$ coincide and so do their nullities. The antiunitary $v\mapsto\mathrm{spinJ}\,\overline v$ squares to $-1$ and preserves each chiral singular space. Thus $T^\dagger T$ has one orthogonal pair projection $\Pi_i$ for each $w_i=(1-v_i)/v_i$, also at $w_i=0$. Fix this splitting before averaging.

For the chiral restrictions $Q_\pm$ set $T_Q=Q_+ T Q_-^T$. Exchanging rectangular factors and taking the chiral Schur complement gives

$$
 \frac{p(xQ^TQ)^2}{p_0^2}
 =\det(1+x QK_DQ^T)=\det(1+x^2 T_Q^\dagger T_Q).
$$

The positive branch at zero takes one factor per pair. The difference in (3) is $Q_-T^\dagger(1-Q_+^TQ_+)TQ_-^T\ge0$. Both matrices preserve the same output antiunitary. The ordered paired eigenvalues increase by min–max, hence so does every elementary symmetric coefficient.

For positive $z_i$ the matrix in $F(z)$ is bounded below by $(\min_i z_i)1$ by coisometry. Conjugating the increment in $z_i$ by the inverse square root preserves the antiunitary symmetry. The positive direction has rank at most two, hence one repeated eigenvalue $\lambda\ge0$ with zero padding. An increment $h$ changes $F$ by the factor $\sqrt{(1+h\lambda)^2}=1+h\lambda$ throughout the positive interval. Interpolation in each coordinate, scaling and continuity prove multiaffinity and homogeneity of degree $l$ up to the boundary. For $|S|=l$, $\pi_Q(S)=F(\mathbf1_S)\ge0$ is precisely the monomial coefficient. The total is $F(1)=1$.

For the mixture, let $a=\|\langle Q^TQ\rangle\|_{\rm op}$ and $u_i$ be the probability of $\min S=i$. Then

$$
 u_i\le\langle\partial_iF(1)\rangle
 =\tfrac12\operatorname{Tr}\big(\Pi_i\langle Q_-^TQ_-\rangle\big)
 \le a,\qquad
 \sum_{\substack{1\le i\le3V-l+1\\\mathrm{starting\ positions}}}u_i=1.
$$

At $z_i=1+t w_i$ the member in position $k$ of a subset with minimum $i$ has label at least $i+k-1$. Since the $w_i$ decrease, replacing all members by these lower limits increases every coefficient. Multiplication by $p_0$ gives exactly the window $F_i(t)$. Its coefficient of degree $j$ lies between $R_{i,j}$ and $\binom lj R_{i,j}$ by the exchange inequality $(1-v_i)v_k-v_i(1-v_k)=v_k-v_i\ge0$ for $k\ge i$. This proves both forms of (2) simultaneously with the same weights.

## Exact kernels

For singular $D$ the untwisted index input and even chiral nullities give $\dim\ker D=4z>0$. A nonzero $v\in\ker D$ with $Qv=0$ gives $[D+(1-D)xQ^TQ]v=0$ for every $x$. This includes $z>l$. Otherwise take the isometry $U$ onto the kernel, $H=Q\ker D$ and $D^+$ equal to the inverse off the kernel and zero on it. The residue (2) of the terminal polynomial uses the compression to $H^\perp$ of $Q[D^+-(1-UU^\dagger)]Q^T$. This formula requires only the same coisometry and spin symmetries. Its kernel factor, apart from $x^{2z}$, satisfies

$$
 \det(U^\dagger Q^TQ U)^{1/2}
 \le\left(\frac{\operatorname{Tr}(U^\dagger Q^TQ U)}{4z}\right)^{2z}
 \le\frac{\operatorname{Tr}(U^\dagger Q^TQ U)}{4z}.
$$

The last trace fraction averages to at most $a$. On $H^\perp$ the compressed operator is skew-Hermitian. Chirality exchanges the two imaginary eigenvalues of opposite sign. Its composition with the antiunitary preserves each eigenspace and squares to $-1$. Every nonzero singular value therefore occurs in quartets, and dimension $4(l-z)$ gives the same count at zero. This uses no balance of the chiral kernel dimensions.

The $k$th descending squared frequency, counted once per quartet, is at most $w_{z+k}$ for $1\le k\le l-z$ by contraction on both sides of the reduced fine matrix. Include zero frequencies. With $t=x^2$ the entire coefficient majorant before the kernel determinant is

$$
 t^z\prod_{i>z\ \mathrm{quartets}}v_i
 \prod_{\substack{z<i\le l\\\mathrm{ordered\ quartets}}}(1+t w_i)=F_1(t).
$$

It vanishes below degree $z$. All other windows vanish because they leave $v_1=0$ unmarked. The choice $u_1=a$ and zero elsewhere proves (2), including failed detection. No division by the singular vacuum density occurs.

## Exceptional fields and vacuum normalization

For the uniform mixture over origins, $a=\|\overline P_b\|_{\rm op}$. A signed translation moves the fine overlap and the hierarchical paths together. Root signs cancel in $Q_b^TQ_b$ and the even-dimensional site permutations preserve the Pfaffian orientation. The integrated untranslated coefficient equals the integrated mixture. Take the absolute value against any gauge spectator of modulus at most one before this step, using nonnegativity at the original origin.

For $\delta=\min(1,n^4\beta^{-1/220}(\log\beta)^4)$ and $K=\lceil1/\delta\rceil$, the window coefficients decrease with the start. Indeed the difference of neighboring windows factors through

$$
 (v_i+t(1-v_i))v_{i+l}-v_i(v_{i+l}+t(1-v_{i+l}))
 =t(v_{i+l}-v_i).
$$

The remaining factors have nonnegative coefficients. On $a\le C_0\delta$, $C_0\ge1$, the first $K$ slots have combined capacity at least one at cap $C_0\delta$. Moving weight to earlier positions gives the claimed bound there. This covers $\delta=1$, including $b=1$.

For $\delta<1$ and sufficiently large $N$,

$$
 l\le3\beta^{1/220},\quad K\le1+\beta^{1/220}\le3V-l+1,\quad
 l\le j_{\rm f}(1/2)
$$

by the free-quartet estimate since $\beta/\log N$ stays in the fixed compact positive interval. Take $C_0$ at least $\exp(1)$ times the translated-slice constant. In the full coefficient law $p_{2j}/P_{2j}$, Markov at $r_b=\lceil V\beta^{-1/220}/b\rceil$ bounds the exceptional probability by $\exp(-r_b)$. For every $1\le j\le l$,

$$
 \begin{aligned}
 \int_{a>C_0\delta}[t^j]F_1\,d\mu_\beta
 &\le \exp(-r_b)P_{2j}
 \le \exp(-r_b)\binom{3V}j\int R_{1,j}\,d\mu_\beta\\
 &\le \delta\int [t^j]F_1\,d\mu_\beta .
 \end{aligned}
$$

Here $R_{1,j}\le[t^j]F_1\le p_{2j}\le\binom{3V}jR_{1,j}$ by exchange, and

$$
 \log\binom{3V}j+\log(1/\delta)
 \le 3\beta^{1/220}\log(3V)+(\log\beta)/220
 \le N^3\beta^{-1/220}\le r_b
$$

eventually. Thus the same $C_0+1$ works in every degree. Division by the original $Z_0$ and summation over $j\ge1$ with weights $t^j$ prove (1a). Each window and the insertion polynomial have the same constant term $p_0$ before subtraction. At $x_b=2/(b+1)$ restore the exact constant one in vacuum units and multiply the series at $t=x_b^2$ by $[(1+b^{-1})/2]^{r/2}$. At $b=1$, $Q_b^TQ_b=1$ and $p(1)=1$ by the original orientation.

## Limitation

In the corrected spin frame the displayed off-diagonal block has square $-1$, is skew-Hermitian and equals its charge transpose. The inverse in the example therefore has $D_i^\dagger D_i=v_i1$, with the zero limit allowed. For $lK\le3V$, each disjoint coordinate group realizes its own complete window and the uniform mixture has $a=1/K$. Every one of the first $K$ starts belongs to such a group and its coefficient is at most the coefficient at that group's start. Each group is used at most $l$ times. This proves the stated lower bounds.

With exactly $j$ initial zeros and the rest ones, the averaged coefficient is $1/K$ and only the first window contributes, with coefficient one. For fixed $n=32$ and $2\le j\le l$, $l$ is fixed, $\delta\to0$, $lK\le3V$ eventually and

$$
 \frac{1/K}{\binom lj\,\delta^j}
 \ge\frac{\delta^{1-j}}{(1+\delta)\binom lj}\longrightarrow\infty .
$$

The example rules out the higher power for general projection mixtures. It places no lower bound on the gauge probability of these spectra.

## Executed checks

```sh
rev=e256dbcd0790882a89d3a888d72ec117b611c4f1
sub=n1/research/overlap_adjoint_20261205
git diff --check 8df77dd2545b8dd2a37a0cc63685adc439a09f75 "$rev"
for file in check_overlap_consecutive_marks_dec13.py check_overlap_exterior_marks_dec13.py check_overlap_coefficient_laws_dec13.py check_overlap_translated_slices_dec13.py
do
  git show "$rev:$sub/$file" | python3 -I -B - || exit 1
done
```

The whitespace check passed. In order the checkers passed **77,562**, **41,034**, **50,423** and **141,723** assertions. I independently ran **28,179** exact assertions with `python3 -I -B -`.

* **7,015** used two complex quaternionic Householder frames on four blocks, all 13 allowed chiral nullity patterns and all 15 nonempty coordinate projections per pattern. I tested pair determinants on the full $\{0,1,2\}^4$ grid, marginals, minimum labels and both coefficient bounds. For each projection I evaluated the determinant polynomial at $4l+1$ arguments. The Pfaffian sign at $x=-1$ was checked independently by taking the formal square root with constant one along the line from the identity to $D-Q^TQ/2$ and restoring $2^{2l}$. Of 180 singular cases, 115 missed a kernel direction and 65 detected the full kernel. Of those 65, 34 had unequal chiral nullities and 12 of the 34 had nonzero higher terms.
* **21,164** used five weighted spectra on lists of length 6 through 54, with one common weight on the two exceptional spectra across all degrees. The 2,072 exceptional comparisons included the two decreasing lists, both sides of $lK=3V$ and 53 saturated synthetic coefficient-law thresholds. I also checked the disjoint group bounds and the initial-zero example.

The finite diagnostics use algebraic test fields and synthetic weights. I performed no gauge simulation or Lean build.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
