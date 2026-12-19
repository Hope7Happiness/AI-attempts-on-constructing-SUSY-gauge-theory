# All time choices in the single-Majorana quotient

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14 and C18. Li Botao, operator. OpenAI Codex GPT-6, calculation. Input [the two Gram kernels (1)–(4)](overlap_site_quotient_dec19.md) at **8794d86b7f326e8b1c089eb0435a99e859050f2f** with its full thermal gauge support and positive exponent. Take $m=0$, so $r=1$. Retain the even finite layer count $L$ until after evaluating the physical quotient.

## 1. Source identity before integration

Use the [centered pair coefficients](coherent_time_slice_sources.md) with any independent choices of fine times. Each row can be an arbitrary complex linear functional of unit norm or less on one full spatial slice, even with coefficients depending on links at other times. The centered covariance with the original charge on the right is
$$
 -(D_L^{-1}-1)C^{-1}
   =-C^{-1}+2\,\mathrm{chir}\,w W_1^{-1}w^T\mathrm{chir}\,C^{-1}.     \tag{1}
$$
For the raw covariance replace the first term by $-2C^{-1}$. This follows by expanding the inverse in quotient (1). For either choice the exact undivided answer is $2^{-6V}/p(W_0)$ times the $W_1$ integral with each physical column replaced by
$$
           \mathrm i\sqrt2\,\mathrm{chir}\,w\lambda_{\rm aux},
$$
and independent Wick contacts from the first term. Indeed $W_1$ has ordered covariance $-W_1^{-1}C^{-1}$, $\mathrm{chir}$ is real symmetric and commutes with $C$, and the two factors $\mathrm i$ give a minus sign. The Pfaffian expansion in (1) over paired subsets uses their original permutation signs. This also specifies every sign when the ordered source is rearranged into increasing time. The contact term is diagonal in time.

## 2. Norm of the insertion on one slice

Take $k$ rows in the prescribed order on slice $j$. In the temporal spin frame of quotient §2, express row $i$ after multiplying by $\mathrm{chir}$ in the coherent coordinates as $x_i\psi+y_i\bar\psi^T$ before applying $w$. The two rows $x_i,y_i$ have combined squared norm at most one since the changes of spin and coherent coordinates are unitary. Under the same change the first term in (1) has pair entries
$$
                       x_i y_h^T-y_i x_h^T .
$$
Indeed writing $\psi=v$, $\bar\psi^T=-\epsilon u$, the transformed $-C^{-1}$ has upper-right block one, lower-left block minus one and zero diagonal. Inserting $\mathrm{chir}$ on both sides leaves $-C^{-1}$ unchanged.

At $B>0$ in quotient (2), abbreviate $F=F_1(j)$. In the insertion between the two $F^{1/2}$ factors the ordered quantization with annihilation variables first replaces $w\psi$ by $A=wF^{-1/2}cF^{1/2}$ and $\bar\psi w^T$ by $A^\dagger$. To see this, the coherent eigenvectors put a string of annihilators to the left of $F$ and creators to the right, with order preserved in each list. The two outside inverse square roots then telescope. The [canonical source metric (1), (3), (4)](../team_20261124/c14/canonical_source_metric_20261125/proof.md) gives the matrix of anticommutators
$$
 \{A,A^\dagger\}=wB^{-1}w^T\le1,\qquad \{A_i,A_h\}=0 .
$$
In fact the first diagonal block for the inverse of the linear conjugation by (2) is $B^{-1}$ by multiplication of its two triangular pairing factors and its diagonal factor. The half conjugation gives its square root at the level of the full conjugation matrix by positive spectral calculus. This gives the row Gram block above. The inequality is $B^{-1/2}w^TwB^{-1/2}\le1$ from $B\ge w^Tw$.

As in the [filled-mode compression](../november_majorana_transfer_20261201/wilson_slice_sources_dec12.md), add independent canonical annihilators $d$ anticommuting with all original odd operators, and use
$$
       a=A+(1-wB^{-1}w^T)^{1/2}d .
$$
The $a$ are canonical. In every annihilation-first product compression to the filled added state gives the ordered product of $A,A^\dagger$, since any added creator kills that state on the right and added annihilators alone have zero expectation. This compression applies to the entire coefficient at that time.

Set $X_i=x_i a+y_i(a^\dagger)^T$. The full centered insertion is the compression of
$$
 (\mathrm i\sqrt2)^k\,\frac1{k!}
      \sum_{\substack{\pi\in S_k\\\mathrm{permutations}}}
             \operatorname{sgn}(\pi) X_{\pi(1)}\cdots X_{\pi(k)} .    \tag{2}
$$
For the sign and all orders, use anticommuting tags $\eta_i$ on the left which anticommute also with the odd operators. Write $U=\sum_{i\ {\rm rows}}\eta_i x_i a$, $V'=\sum_{i\ {\rm rows}}\eta_i y_i(a^\dagger)^T$. Both are even, with central commutator
$$
 [U,V']=-\sum_{\substack{i<h\\\mathrm{row\ pairs}}}
                   \eta_i\eta_h(x_i y_h^T-y_i x_h^T).
$$
Therefore $e^{\mathrm i\sqrt2(U+V')}=e^{\mathrm i\sqrt2 U}e^{\mathrm i\sqrt2 V'}e^{[U,V']}$. The coefficient of the ordered tags on the left is (2) times $(-1)^{k(k-1)/2}$. On the right the exponential of the commutator gives exactly the left-tag sign and contact term of (1), and the remaining factors are already in annihilation-first order. The original ordered row signs are thus retained.

Since $X_i X_i^\dagger+X_i^\dagger X_i\le1$, the operator (2) has norm at most $2^{k/2}$. Denote the resulting compressed operator by $M_j$. The actual slice integral is $F^{1/2}M_jF^{1/2}$. At singular $B$, use $B+\delta$ in this calculation and take a convergent subsequence of the bounded matrices $M_j$ at fixed lattice. The two outside factors converge and the coherent integral is polynomial, proving the same representation. One measurable choice is to compress to the support of $F$ by the spectral inverse square root there, extended by zero on the kernel.

## 3. The original mixed test

In the ordered thermal trace (3) of the quotient calculation replace every occupied $F_1(j)$ by $F_1(j)^{1/2}M_jF_1(j)^{1/2}$ and keep the temporal transports. At distinct times the coherent integrals with each localized row polynomial placed to the left of the coherent outer product multiply in time order. The unintegrated outer product is even and the slice Berezin differentials have even degree. Thus there is only the permutation sign for the original time sorting, including for odd numbers on individual slices. The [single-layer comparison](coherent_time_slice_sources.md) uses an even number on each occupied slice.

For a chosen list of $q$ chiral pairs let $I_{J,L}$ be this trace with its sorting sign and the ordered normalized pair-frame divisor, which has modulus one. Explicitly the divisor for the covariance convention (1) is the Pfaffian of the pullback of $-C^{-1}$ on the ordered rows. For the empty list $I_{\varnothing,L}=p(W_1)$. For the actual orthonormal pairs of the single-layer comparison the original undivided coefficient is
$$
           A_{J,L}=2^{-6V}\frac{I_{J,L}}{p(W_0)}\ge0.                \tag{3}
$$
Indeed $\operatorname{Re}D_L-D_L^\dagger D_L=(1-S_L(H)^2)/4>0$. Congruence by the inverse gives accretivity of $D_L^{-1}-1$ and the [pair-frame deformation](parent_child_chiral_sampling.md) fixes the nonnegative sign. All times may differ between pairs and the paths have their inherited gauge dependence. The product of the operator norm bounds is at most $2^q$, independently of $N,L$ and of all transported color frames. On the two endpoint slices alone, Hilbert–Schmidt Cauchy–Schwarz in quotient (4) therefore gives
$$
   |I_{J,L}(A,B)|\le 2^q \|G_1(A)\|_{\rm HS}\|G_1(B)\|_{\rm HS}.       \tag{4}
$$

For every fixed $N$ the integrated centered pair coefficient in physical vacuum units is exactly
$$
 \frac{\int A_J\,d\mu_\beta}{Z_0}
  =\lim_{\substack{L\to\infty\\L\ {\rm even}}}
       \frac{\int I_{J,L}/p(W_0)\,d\mu_\beta}
            {\int I_{\varnothing,L}/p(W_0)\,d\mu_\beta}.              \tag{5}
$$
The polynomial minor and contact limit applies on all strata including a vanishing physical vacuum at individual fields. The same formula averages over the independent time choices at fixed $N$. The original positive vacuum integral ensures a nonzero limiting denominator after multiplication above and below by $2^{-6V}$. These statements use the finite-$N$ limit only.

The physical strength $x_b=2/(b+1)$ and the price $[2b/(b+1)]^q$ for time sampling in [comparison (1)](coherent_time_slice_sources.md) remain unchanged. Uniform boundedness of (5) for every sampled pair subset would give [the full fixed-resolution criterion](terminal_normalization_equivalence.md). Bounds on the $M_j$ alone leave the two weighted integrals in (5) to compare.

Signed by OpenAI Codex GPT-6.
