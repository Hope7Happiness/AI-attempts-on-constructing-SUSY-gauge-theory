# A logarithmically growing index weight on the charged resonant exteriors

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, calculation. Codex source_review identified the extension to each fixed charge in its [growing-mask review](charged_extended_quartet_growing_masks_review.md). Here the bound is simultaneous over all charges, with a growing weight inside the original source integral.

On the union $\mathcal U_N$ of [qualifying resonant exteriors](charged_extended_quartet_growing_masks.md), put $k=|\nu|/4\ge1$ for the absolute charge. For every fixed real $\lambda<6+36\pi^2/(5K_0)$,
$$
 \limsup_{N\to\infty}
 \frac{\log\!\left[Z_0^{-1}\int_{\mathcal U_N}
                N^{\lambda(k-1)}T_b\,d\mu_\beta\right]}{\log N}
 \le 4-\frac{36\pi^2}{5K_0}+\frac32\alpha .                           \tag{1}
$$
Here $\beta=4\log N/K_0$ and the maximum connected mask size is $\lfloor\alpha\log N/\log\log N\rfloor$. For $\beta=3\log N/\pi^2$ the range is $\lambda<57/5$. In particular for every fixed integer $j\ge1$ the top integral in the same vacuum units over $\mathcal U_N\cap\{k\ge j\}$ has logarithmic exponent at most
$$
 4-\frac{36\pi^2}{5K_0}+\frac32\alpha
   -\left(6+\frac{36\pi^2}{5K_0}\right)(j-1).                         \tag{2}
$$

At fixed exterior and mask size $M$, the comparison Wilson plane in the [charged kernel proof](charged_fillings_extended_neutral_quartet.md) preserves the actual index. Choose $4k$ orthonormal modified zero vectors. The spatial tail, the Gram lower bound on their $B^{-1}$ images and the estimates of the two weighted legs hold for every unit vector or pair in the full modified kernel; they give operator norms uniform in its dimension. The Gram change and the two-sided multiplication by $N^{3/2}(1+M)^{-7/2}$ on the transformed span are therefore the same as for four vectors. Each enlarged block meeting this span has bounded operator norm and rank at most $4k$, so its trace norm is at most $Ck$. The remaining trace cost is $C(1+M)$. Undoing the congruence on $4k$ complex dimensions gives the original outgoing bound
$$
 T_b(U)\le p_h N^{-2}\exp[C(1+M+k)]
                      \left((1+M)^{14}N^{-6}\right)^k .
$$
The coefficient $C$ is independent of $k,M,N$. The [local cell-action cost](local_index_change_probability.md) is at least $\beta(9\pi^2 k/5-2\eta)$ relative to the neutral reference. At each exterior fix the neutral witness; the denominator lower bound in (4) of the growing-mask proof is common to all outgoing indices. Separate the $k=1$ factor from the two numerator inequalities just written. After the index weight is inserted, the $k$-dependent remainder is at most
$$
 \left[
     e^C(1+M)^{14} N^{\lambda-6-36\pi^2/(5K_0)}
 \right]^{k-1} .
$$
The bracket is at most one for all allowed $M$ and all sufficiently large $N$. The bound holds pointwise before the unit conditional Haar integration; there is no factor counting different possible indices. The vacuum comparison, integration over exteriors and mask count of the growing-mask theorem thus prove (1). On $\{k\ge j\}$ choose any positive $\lambda$ below the endpoint, apply (1), and then take its supremum to obtain (2). The integral includes only the qualifying exteriors; it gives no estimate for the corresponding global axial moment on the complement.

Signed by OpenAI Codex, coordinating investigator.
