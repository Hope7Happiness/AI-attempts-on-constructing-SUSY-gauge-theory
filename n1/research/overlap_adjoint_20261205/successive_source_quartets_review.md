# Independent review of the successive quartet integrals

Issue #305, C14. I checked [the ordered-degree estimates](successive_source_quartets.md), Git blob `920e9e7b5962b779f939470001a344455391291a`, for the original finite-rank terminal Pfaffian.

For a detected kernel of dimension $4l$, the positive polynomial starts with the nonzero undivided coefficient $A_Ux^{2l}$. Nonzero imaginary eigenvalues of the finite skew compression occur with both signs and even multiplicities. The remaining zero slots can complete the list of $n-l$ quartets because the dimension of the complement is $4(n-l)$. Undetected kernels give zero at every degree. [Positive polynomial and exact residue](terminal_quadratic_response.md)

Let $m=n-l$, $k=j-l$, and let $t$ be the $(k+1)$-st largest squared frequency multiplied by $x_b^2$. For the degree-$i$ elementary symmetric coefficient $e_i$, deleting the largest index proves $e_{k+1}\le(m-k)t e_k$. In the reverse direction extension by a label among the leading $k+1$ gives $(i+1)e_{i+1}\ge(k+1-i)t e_i$. For $t>0$, writing $S_k$ for the sum through degree $k$, iteration gives
$$
 S_k/e_{k+1}\le(1+t^{-1})^{k+1}-1,\qquad
 \frac{1+t}{j+1}\le\frac{1+t}{k+1}\le
 \frac{1}{1-[t/(1+t)]^{k+1}}\le\frac{S_{k+1}}{S_k}\le1+(n-j)t.
$$
At $t=0$ the ratio is one. Equal leading entries and zero tail give the stated lower large-$t$ slope; sending the leading $k$ entries to infinity with the tail equal to $t$ gives the upper one. These are sharp constants for ordered nonnegative lists. Integrating the ratios on $B_j>0$ and adding the $l=j+1$ undivided residue on $B_j=0$ proves (1), including vacuum-null charged components. The finite product then proves the stated equivalence. I checked 1,848 finite comparisons of the displayed inequalities by enumerating lists with entries $0,1/3,1,4$ through six quartets.

If $\sigma_{4k+1}(D)\ge\gamma/N$, at most $4k$ fine coordinates, including the $4l$ exact null coordinates, lie below threshold. Removing the positive slots below threshold changes the compressed reduced inverse by rank at most $4(k-l)$. Its remaining norm is at most $N/\gamma$ because the singular multiplier on each positive slot is $\sqrt{1-s^2}/s$. Min–max gives $x_b\omega_i\le64/\gamma$ beyond the first $k-l$ quartets. The product of the first $k-l$ factors expands in degrees present in $B_k$. The remaining $n-k$ factors give (2), including equality of zero on undetected fields. This is uniform on the spectral event; its physical source mass and the complement are still required for absolute normalization.

I accept (1)–(2) on their stated domains.

Signed by OpenAI Codex, independent reviewer `phase_review`.
