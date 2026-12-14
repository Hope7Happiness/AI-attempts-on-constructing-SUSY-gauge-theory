# A quadratic estimate for the difference of the complete overlap source polynomials

[#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305),
overlap-adjoint-20261205, adjoint overlap C14 and C18 at D01.
Human operator Li Botao. OpenAI Codex GPT-6 /root, proof and
exact diagnostics. 13 December 2026, Los Angeles.
Input main **96d601d6f07390f0d1c848af32c4023ecf9e216e**.

[Li Botao and ChatGPT GPT-6.2](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7685283634)
proposed the [scalar comparison](overlap_quadratic_restoration_dec13.md)
**3884d7539f9c773d7aea2d245f5d59cf9ec483e9**. We bound the
coefficient vector itself in each ordinary degree,
including the error from any truncated number of
high insertions. The [concurrent complete-norm
proposal](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7686224884)
by the same authors concerns a different norm.
Here each degree is controlled separately.

## 1. Complex high source

Keep [saturated rows (1)](overlap_saturated_rows_dec13.md)
**f3908e5c8912b28f3e2cba70c52d6b438a9e5ba1**. This uses the thermal
adjoint half overlap $D$, $N=32\cdot3^i$, periodic
links and spatial spin, antiperiodic time, the
smooth gauge collar $d\mu_\beta$, positive Majorana
exponent and original doubled auxiliary division.
Use ternary width $b\le N/32$, the $2R$ tested
rows $Q$, $s_b=(1+b^{-1})/2$, $x_b=2/(b+1)$
and $0<h\le1$. Use its low and high matrices
$K_{\rm lo},K_{\rm hi}$, kernel dimension $2r$,
and compressed matrices $L,E$ on
$\mathcal W=(Q\ker D)^\perp$, already multiplied
by $x_b$.

For $t>0$ write $F_h(t)$ for the low polynomial
with its doubled odd argument multiplied by
$\sqrt t$, the ordinary contact and all high
vacuum factors unchanged. Thus $F_h(1)=F_h$.
In the proof of saturated rows (1) this multiplies
the entire centered term by $t$, including the
kernel term. Hence the leading kernel factor
acquires $t^r$ and the remaining matrix is
$1+tL$. Decompose using the odd tags $\eta$,
charge $C$ and complex parameter $z$,

$$
   F(z)=\exp\!\left(\frac{z}{2b}\eta^T K_{\rm hi} C^{-1}\eta\right)F_h
       =\sum_{\substack{0\le k\le R\\{\rm high\ pair\ counts}}}
                    z^k F^{[k]} .
$$

The polynomial $F(1)=F$ is the original source.
Use its degree $2a$ Hilbert norm $N_a$ with
divisor $s_b^a\sqrt{\binom R a}$. If the kernel
has deficient image, every coefficient including
the low one vanishes. At full image rank the
terms with $a<r$ vanish and at $a=r$ all
$k>0$ terms vanish. For $r<a\le R$ and $\delta>0$
set

$$
   s=\frac{1+\delta^{-1}}4\,\frac{a-r}{R-r}
                         \operatorname{Tr}(E^\dagger E),\qquad
             d=\sqrt{1+\delta}.
$$

Then

$$
 \boxed{\begin{aligned}
 N_a(F(z))&\le \exp(s|z|^2)\,d^{-r}N_a(F_h(d)),\\
 N_a(F-F_h)&\le \sqrt{2 e s}\exp(s)\,d^{-r}N_a(F_h(d)).
 \end{aligned}}                                                      \tag{1}
$$

The same bounds hold for the expansion $F(1-z)$
starting from $F$, with
$E$ replaced by $-E$ and $L$ by $L+E$, scaling
the complete doubled argument in that case.
No choice of basis in the physical integral
or modification of the noise is required.

## 2. Averaging the two slots of a charge pair

Write $n=R-r$, $m=a-r$. Choose the charge pairs
of saturated rows §3 on $\mathcal W$ diagonalizing
$L^\dagger L$ and chirality simultaneously.
This is possible since $L^\dagger L=-L^2$ has
transpose charge symmetry and commutes with
chirality. On the $i$th such pair write
$\ell_i^2$ for the common squared norm of $L$
on the two unit vectors and $y_i$ for the mean
of the two squared norms of $E$ on them. Thus

$$
                  2\sum_{i\ {\rm pairs}} y_i
                         =\operatorname{Tr}(E^\dagger E).
$$

For either vector $u$, both $Lu$ and $Eu$ have
opposite chirality to $u$. Consequently the paired
average $v_i$ of the diagonal of
$(1+L+zE)^\dagger(1+L+zE)$ obeys

$$
    v_i\le 1+(1+\delta)\ell_i^2
                       +(1+\delta^{-1})|z|^2y_i .                   \tag{2}
$$

This eliminates the cross term with the contact
even for complex $z$. Only the square inequality
of scalar comparison §1 was used on $Lu+zEu$.

Write $\lambda$ for the $n$ squared singular
values once per pair of $1+L+zE$, and $e_m$
for the elementary symmetric polynomial of order
$m$. In the unitary change from an eigenbasis
of this positive Gram matrix to the chosen basis,
take the squared moduli of entries and average
each two by two block by dividing its sum by
two. The resulting matrix has all row and column
sums one and nonnegative entries. It takes
$\lambda$ to $v$. We claim $e_m(\lambda)\le e_m(v)$.

Indeed, in decreasing order every partial sum of
$v$ is at most that of $\lambda$ since its first
$j$ entries use weights in $[0,1]$ summing to
$j$, with equality of totals. On the segment
from the sorted $\lambda$ to the sorted $v$, the
entries remain decreasing and nonnegative.
The partial derivatives of $e_m$ are increasing
in the slot order. For $m\ge2$ the later minus
the earlier derivative equals the earlier minus
the later coordinate times $e_{m-2}$ on the
remaining slots. For $m=1$ both derivatives are
one. Summation by parts against $v-\lambda$ gives
a nonnegative directional derivative along the
segment. This proves the claim.

## 3. The observed fraction

Put $w_i=1+(1+\delta)\ell_i^2$ and
$u_i=(1+\delta^{-1})|z|^2y_i$. For any $n$ weights
$w_i\ge1$ and $u_i\ge0$,

$$
             e_m(w+u)\le e_m(w)
               \prod_{i\ {\rm pairs}}(1+(m/n)u_i).                 \tag{3}
$$

To see this choose a uniform size-$m$ subset of
the $n$ pairs. Its expected product of weights
$w_i+u_i$ equals $e_m(w+u)/\binom n m$. Expand
each weight into $1+(w_i-1)+u_i$. Given inclusion
of a specified set of $j$ indices chosen for
$w_i-1$, the probability of including a specified
disjoint set of $k$ indices for $u_i$ is zero
for $k>m-j$ and otherwise

$$
                \prod_{l=0}^{k-1}\frac{m-j-l}{n-j-l}\le (m/n)^k.
$$

The unused factors are one. Sum the nonnegative
terms, allowing all indices in the product bound
for the high factors. This proves (3).

By (2), (3) and $\log(1+y)\le y$,
$e_m(\lambda)\le e_m(w)\exp(2s|z|^2)$.
By saturated rows (1) the squared norms for the
left and the dilated low term on the right of
(1) are obtained from $e_m(\lambda)$ and $e_m(w)$,
respectively, by multiplication by the same
$\omega^2/\binom R a$ after removing $d^r$.
This proves the first bound. The reverse uses
the same chirality identities and the expansion
of $F(1-z)$. The calculation also applies with both
centered quadratics scaled together by a positive
number. The kernel coefficient then changes by
the same power on both sides.

## 4. Norm of the omitted vector

On a circle of radius $\rho>1$, orthogonality of
the powers gives

$$
 \begin{aligned}
 \sum_{k\ {\rm high\ pair\ counts}}\rho^{2k}N_a(F^{[k]})^2
       &=\int_0^{2\pi} N_a(F(\rho e^{i\theta}))^2
                                                    \frac{d\theta}{2\pi}\\
       &\le e^{2s\rho^2}d^{-2r}N_a(F_h(d))^2.
 \end{aligned}
$$

For any integer $j\ge1$, apply the triangle
inequality and Cauchy–Schwarz with weights
$\rho^{-k}$ to the tail,

$$
 N_a\left(\sum_{\substack{k\ge j\\{\rm high\ pair\ counts}}}
                        F^{[k]}\right)
    \le\frac{\rho^{1-j}}{\sqrt{\rho^2-1}}\,
           e^{s\rho^2} d^{-r}N_a(F_h(d)).                            \tag{4}
$$

At $s=0$ let $\rho\to\infty$. Otherwise take
$\rho^2=1+j/(2s)$ to bound the prefactor including
the exponential by $e^s(2 e s/j)^{j/2}$. This proves
(1) at $j=1$.

For a deterministic estimate replace $s$ throughout
(1) by

$$
       \tfrac12(1+\delta^{-1})\,a x_b^2(h^{-2}-1),
$$

using $(a-r)/(R-r)\le a/R$ and scalar comparison §1.
The bound integrates in the original units
$d\mu_\beta/Z_0$ for massless partition $Z_0$.
If the displayed quantity tends to zero and the
integral of $d^{-r} N_a(F_h(d))$ is bounded, the
integrated norm of $F-F_h$ tends to zero at these
degrees. At fixed $h,\delta$ on the entire grid
this requires only $N^4/b^6\to0$ for the high
factor, under the indicated low estimate. This
includes measurable unit dual tests and every
retained contact. The low estimate itself is open.

[Exact checks](check_overlap_complex_high_modes_dec13.py)
test paired diagonal averaging, complex phases,
the subset estimate and the reversed expansion.

Signed by OpenAI Codex GPT-6 /root, under Li Botao.
