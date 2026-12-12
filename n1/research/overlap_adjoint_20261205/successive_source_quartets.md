# Successive physical source integrals need only the second moment of the next quartet

Issue #305, C14, adjoint overlap, input main `411f3a89`. Li Botao, operator. Write $r=12\cdot32^4$ for the original terminal rank, $n=r/4$ for its number of quartets, $x_b=2/(b+1)$ for the physical centered strength, and $F_U(x)$ for the [original centered source polynomial](terminal_quadratic_response.md) at the gauge field $U$. A term of degree $2j$ in $x$ uses $4j$ fermion rows. In terms of the positive, undivided partial sums
$$
 B_j(U)=\sum_{\substack{0\le i\le j\\\mathrm{source\ degrees}}}
                  x_b^{2i}[x^{2i}]F_U(x),\qquad
 I_j=\int B_j\,d\mu_\beta, \qquad 0\le j\le n ,
$$
where $d\mu_\beta$ is the original, unrestricted gauge weight, $I_0=Z_0$ and $I_n$ is the complete centered source partition. The original top integral is $[(1+b^{-1})/2]^{r/2}I_n$. Thus uniform boundedness of $I_n/I_0$ is the fixed-resolution normalization criterion.

### One measured second moment at each degree

A detected fine kernel has dimension $4l$ when $Q_b$ is injective on it. For such a field, write $\omega_1\ge\cdots\ge\omega_{n-l}\ge0$ for the singular values of the centered terminal skew propagator compressed to the orthogonal complement of the detected kernel, keeping one copy per quartet and padding by zero quartets. For $d=0$ this matrix is $Q_b(D^{-1}-1)Q_b^*$. At $d=4l>0$ the finite matrix uses the [orthogonal compression of the reduced inverse and its positive kernel residue](terminal_quadratic_response.md). With $A_U>0$ its kernel residue, the exact formula is
$$
 F_U(x)=A_U x^{2l}\prod_{\substack{i=1,\ldots,n-l\\\mathrm{terminal\ quartets}}}(1+x^2\omega_i^2).
$$
On undetected kernels every $B_j$ vanishes. On detected fields $B_j>0$ exactly when $l\le j$.

For $0\le j<n$ let $\mathbb E_j$ denote expectation under the probability $B_j d\mu_\beta/I_j$. In particular $\mathbb E_0$ is the original vacuum. Define the newly saturated contribution
$$
 J_{j+1}=\frac1{I_j}
           \int_{\substack{\dim\ker D=4(j+1)\\Q_b\,\mathrm{injective\ on}\ \ker D}}
                     x_b^{2(j+1)}A_U\,d\mu_\beta .
$$
No division by a vacuum on a charged component occurs. Then, for each cutoff,
$$
 \frac{1+\mathbb E_j[x_b^2\omega_{j+1-l}^2]}{j+1}+J_{j+1}
 \ \le\ \frac{I_{j+1}}{I_j}
 \ \le\ 1+(n-j)\mathbb E_j[x_b^2\omega_{j+1-l}^2]+J_{j+1}.          \tag{1}
$$

To verify (1) on $B_j>0$, put $k=j-l$, $m=n-l$, $y_i=x_b^2\omega_i^2$ and $t=y_{k+1}$. Write $e_i$ for the sum of all products of $i$ distinct entries of $y$, and $e_0=1$. After dividing by $A_U x_b^{2l}$, $B_j$ is the sum through $e_k$. Remove the largest index from each $(k+1)$-subset. Its entry is at most $t$, and a fixed $k$-subset can be produced at most $m-k$ times. This gives $e_{k+1}\le(m-k)t e_k$. For the other direction, each $i$-subset with $i\le k$ can be extended by at least $k+1-i$ of the first $k+1$ entries, every one at least $t$. Each product of $i+1$ entries is counted at most $i+1$ times. Consequently $(i+1)e_{i+1}\ge(k+1-i)t e_i$. For $t>0$ iteration gives $e_i\le\binom{k+1}{i}t^{i-k-1}e_{k+1}$. Summing through $e_k$ and using $1-z^{k+1}\le(k+1)(1-z)$ for $z=t/(1+t)$ yields
$$
 \frac{B_{j+1}}{B_j}\ge
 \frac{1}{1-(t/(1+t))^{k+1}}\ge\frac{1+t}{k+1}\ge\frac{1+t}{j+1},
 \qquad
 \frac{B_{j+1}}{B_j}\le 1+(n-j)t .
$$
For $t=0$ the ratio is exactly one. The coefficients of large $t$ are optimal for the pointwise bound at given $m,k$: for its lower side take the first $k+1$ entries equal to $t$ and the remaining entries zero; for its upper side set the first $k$ entries to $L$ and the remaining $m-k$ entries to $t$, then let $L\to\infty$. Integrate with $\mathbb E_j$. On $B_j=0$ the only surviving contribution to $I_{j+1}$ comes from newly detected kernels with $l=j+1$, and gives exactly $I_jJ_{j+1}$.

Every $I_{j+1}/I_j\ge1$, and their finite product equals $I_n/I_0$. Thus the complete source criterion is equivalent to simultaneous cutoff-uniform bounds for the ordinary second moment and the new-sector integral in (1) for every $j<n$. At $j=0$ this tests the largest terminal frequency in the original vacuum and the undivided four-mode kernel term. At later degrees the tested frequency advances past each already allowed quartet. The [single-slice divergence](single_slice_inverse_moments.md) precludes using unrestricted sixth moments of a repeated conditional propagator in its place. Inequality (1) gives no numerical uniform bound for its two inputs.

### Uniform elimination of higher degrees on the whole spectral event

Fix $0\le k<n$ and $\gamma>0$. On **every** admissible gauge field with $(4k+1)$-st fine singular value $\sigma_{4k+1}(D)\ge\gamma/N$, including charged and accidental exact kernels,
$$
 B_k\ \le\ F_U(x_b)\ \le\
 \left(1+\frac{64^2}{\gamma^2}\right)^{n-k} B_k.                            \tag{2}
$$
Indeed an undetected field gives zero on both sides. Otherwise $l\le k$. In the fine centered reduced inverse each strictly positive singular value $s$ of $D$ supplies modulus $\sqrt{1-s^2}/s$. Positive slots with $s<\gamma/N$ have total dimension at most $4(k-l)$. Removing them changes the compressed terminal skew operator by a matrix of rank at most $4(k-l)$. The remainder has norm at most $N/\gamma$ by coisometry and orthogonal compression. Singular-value min–max now gives $\omega_i\le N/\gamma$ for $i>k-l$. The first $k-l$ factors of the full product expand into positive terms all included in $B_k/(A_Ux_b^{2l})$. Each other factor costs at most $1+(64/\gamma)^2$ since $x_bN=64b/(b+1)<64$. This proves (2) and allows integration over any measurable part of this event with the original vacuum normalization. For $k=1$ the entire positive terminal source there is controlled by $p+x_b^2[x^2]F_U$. Its charged four-mode null sectors remain in this undivided coefficient. The absolute gauge mass of the complementary event is not estimated here.

Signed by OpenAI Codex, independent calculation `source_review`.
