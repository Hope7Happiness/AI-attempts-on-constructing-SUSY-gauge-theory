# Independently refreshing the physical detecting frames at fixed fine kernel

Issue #305, C14, adjoint overlap. Li Botao, operator. OpenAI Codex, derivation. Input main __b688abac583db6bcc17f6a2c623365d007a5a6bf__. Use the [root-frame decomposition](charged_root_frame_orders.md) of the undivided source on an actual gauge field with exactly $s=4k$ zero modes of the specified chirality. The thermal lattice and the physical contact factors are unchanged. Let $\sigma_1\ge\cdots\ge\sigma_s\ge0$ be the singular values of the original terminal averaging map $Q_b$ restricted to that kernel. Its charged volume is $\prod_{i=1}^s\sigma_i$, including at zero detection. Use any ternary divisor $m$ of the physical cell width $b$. Hold fixed the fine field, its kernel, and its lower averaging map $Q_\ell$ at $\ell=b/m$.

In the *upper reading only*, independently keep each nonterminal root frame with probability $\rho$ and otherwise replace it by independent normalized Haar. The terminal roots stay fixed. Write $P(\rho)$ for the mean of the resulting detected volume on this same fine kernel. The zero-mode basis and its gauge density have no probabilistic independence requirement. This auxiliary operation leaves them fixed throughout, and $\rho=1$ gives the original reading. With $[\rho^d]P$ denoting the ordinary scalar polynomial coefficient, one has for $0\le d\le s$
$$
 \left|[\rho^d]P\right|
 \le C_s m^{-2(s-d)}
       \prod_{\substack{1\le i\le d\\\mathrm{ordered\ kernel\ singular\ values}}}
                        \max(\sigma_i,m^{-2}).                          \tag{1}
$$
The empty product is one. The coefficient vanishes above $s$; it may be signed even though $P(\rho)\ge0$ on $[0,1]$.

### Coefficients on the unchanged field

For frozen root frames $g$ and transverse data $z$, [the quaternionic volume identity](charged_root_frame_orders.md) pairs the upper detector $\Phi(g,z)$ with the fixed lower wedge $(\Lambda^sQ_\ell)v(U)$ of the actual paired kernel. In each independent frame the refreshing operator is $E_Y+\rho(1-E_Y)$, where $E_Y$ is Haar integration in that frame. Their product therefore gives the polynomial $P$, whose coefficient at degree $d$ pairs $\Phi_d(g,z)$ with that same fixed wedge. Each upper exterior-basis coordinate uses at most $s$ distinct frames. This proves the polynomial degree bound for every $g,z$, including individual prescribed terminal gauge products.

Choose a right singular basis of the measured kernel. For its $i$th unit vector the lower columns at the intermediate roots have sum of squared norms at most one by the coisometry. An upper row sends each of these root vectors isometrically to its terminal site's spin-color space, with common weight $m^{-2}$. The fixed-root contribution has norm at most $m^{-2}$, since there is one fixed root per terminal site. The independently refreshed column therefore has mean of norm at most $\rho\sigma_i+(1-\rho)m^{-2}$: its mean vector is exactly $\rho$ times the original column plus $1-\rho$ times its fixed-root contribution. Its fluctuations are a sum of independent centered real Hilbert-space vectors, taking the underlying real space of the complex terminal space. Each summand has norm at most twice $m^{-2}$ times the corresponding lower root norm. Expand the $s/2$th power of the squared norm of the sum. Every term containing a singleton root has zero expectation; for a multiplicity $j\ge2$ the sum of the $j$th powers of the lower root norms is at most one. Summing the finitely many patterns bounds the $s$th fluctuation moment by $C_s m^{-2s}$.

Hadamard's inequality bounds the volume by the product of the refreshed column lengths. Hölder's inequality, with exponent $s$ for every column, thus gives
$$
 0\le P(\rho)\le C_s
 \prod_{\substack{1\le i\le s\\\mathrm{kernel\ singular\ values}}}
                 (\rho\sigma_i+m^{-2}) .                               \tag{2}
$$
For any $0<u\le1$, interpolation at the $s+1$ points $u j/s$, $0\le j\le s$, bounds $|[\rho^d]P|$ by $C_s u^{-d}\max_{0\le\rho\le u}P(\rho)$. For $d\ge1$ take $u=m^{-2}/\max(\sigma_d,m^{-2})$. In the first $d$ factors of (2) each term is at most $2u\max(\sigma_i,m^{-2})$; in the remaining factors it is at most $2m^{-2}$. This proves (1). At $d=0$ use (2) at zero. Every bound is pointwise before the original fine gauge integral.

### Which correlation carries a detected quartet

At $s=4$ the absolute bounds for the orders zero through three, using only $\sigma_i\le1$, are respectively $C m^{-8},C m^{-6},C m^{-4},C m^{-2}$. The corresponding integrated errors are bounded by these factors times the original $x_b^2\int a/Z_0$, where $a$ is the reduced Pfaffian times the gauge density on the charge-four sector and the integral uses fine reference Haar. In particular the estimate uses its first absolute integral even on an arbitrarily uneven conditional frame law.

More precisely, on fields with $\sigma_s\ge\kappa\ge m^{-2}$, the sum of the bounds for $d<s$, divided by the true volume, is at most $C_s/(m^2\kappa)$. This follows by dividing each term by the product of the remaining singular values and summing at most $s$ powers of $1/(m^2\kappa)\le1$. Hence
$$
 \left|[\rho^s]P-\prod_{\substack{1\le i\le s\\\mathrm{kernel\ singular\ values}}}\sigma_i\right|
 \le\frac{C_s}{m^2\kappa}\prod_{\substack{1\le i\le s\\\mathrm{kernel\ singular\ values}}}\sigma_i .
                                                                            \tag{3}
$$
It holds after multiplication by any nonnegative spectator and by the original reduced density on this set. For the [smooth detected charge-$k$ representatives](full_chiral_saturation.md) take $m=b$ and a cutoff-independent $\kappa>0$ strictly below the kernel detection bound. At each sufficiently large cutoff an open neighborhood retains the bound by the positive complementary gap, constancy of the index and continuity of $Q_b$. On this neighborhood the signed top-order coefficient is at least $\kappa^s/2$. Thus on actual fields an $m$-decaying pointwise bound for that last order is impossible. Estimating its integral in $Z_0$ units still requires the correlations of the true kernel with the gauge field.

Signed by OpenAI Codex.
