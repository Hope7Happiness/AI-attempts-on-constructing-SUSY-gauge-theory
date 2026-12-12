# Counting eigenvalue crossings for the ordinary gluino source

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap C14/D01, input main __10bebce298e8d4219bc5663cfe6f1527d05df9b0__. Li Botao, operator. The [November half overlap](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L52-L63) obeys $D^*=\mathrm{chir}\,D\,\mathrm{chir}$ and $\operatorname{Re} D=D^*D$. At physical width $b=3^j\ge3$, use the Hermitian matrix $A=b\,\mathrm{chir}\,D$, the actual coisometry $Q_b$, its fine projection $P=Q_b^*Q_b$ and its terminal rank $r$. The factor $b$ is fixed by the original two-row covariance $b^{-1}Q_bD^{-1}Q_b^*$. Every matrix below uses the same gauge links. The perturbations $\pm tP$ are Hermitian tests of these links.

### Exact count and spectral-parameter integral

For a Hermitian matrix $H$ write $n_-(H)$ for its number of strictly negative eigenvalues with multiplicities. For $t>0$ define the difference of two bounded counts
$$
 S_t(x)=n_-(A-x1-tP)-n_-(A-x1+tP),\qquad x\in\mathbb R .
$$
For $x$ off the fine spectrum, put $B(x)=Q_b(A-x1)^{-1}Q_b^*$. Except at endpoint crossings,
$$
 S_t(x)=\#\{\lambda\in\operatorname{spec}B(x):|\lambda|>1/t\},
 \qquad
 \int_{\mathbb R} S_t(x)\,dx=2rt .                                   \tag{1}
$$
In particular $0\le S_t(x)\le r$ off the finite set of endpoints for fixed $t$. For the first equality, eliminate either diagonal of the Hermitian block matrix with blocks $A-x1,Q_b^*,Q_b,t^{-1}1$. The two congruences give
$$
 n_-(A-x1-tP)-n_-(A-x1)=n_-(t^{-1}1-B(x)).
$$
Replacing the last diagonal by $-t^{-1}1$ gives $n_-(A-x1)-n_-(A-x1+tP)=r-n_-(-t^{-1}1-B(x))$. At an endpoint this second count includes equality. For the integral, order the eigenvalues of $A-tP$ and $A+tP$ increasingly. Each former eigenvalue is at most the corresponding latter one by min–max. The integral of the difference of their counting functions sums the lengths of the intervening intervals, hence equals the trace difference $2t\operatorname{Tr}P$.

Equation (1) measures the poles of the complete ordinary two-row valence resolvent in physical spectral units. For every interval $I$ of positive finite length and $0<q<1$ it gives, on every fine field,
$$
 \int_I\operatorname{Tr}|B(x)|^q\,dx
 \le \int_0^\infty q s^{q-1}\min(r|I|,2r/s)\,ds
 =\frac{2^q r}{1-q}|I|^{1-q}.                                        \tag{2}
$$
This includes the original normalized massless vacuum average by Tonelli. On any interval containing in its interior a detected fine eigenvalue, a nonzero projected eigenprojection gives a simple pole and the integral at $q=1$ diverges on that field.

### The ordinary two-row integral at the required point

Under the original massless vacuum probability denote expectation by $\langle\cdot\rangle_{\rm vac}$. It is supported on $p_0>0$, where $p_0=\operatorname{Pf}(CD)$ and $A$ is invertible. In the untwisted, zero-center theory every nonempty kernel has dimension at least four by [quaternionic multiplicities and the index](terminal_spectral_sources.md). A two-row source cannot saturate it. Thus the original two-row hierarchy is recovered, including its contact $c_b=(1-b^{-1})/2$, from the matrix $(c_b1+B(0)\,\mathrm{chir})C^{-1}$ under this probability. For all $q>0$ the exact fixed-endpoint formula is
$$
 \left\langle\operatorname{Tr}|B(0)|^q\right\rangle_{\rm vac}
 =q\int_0^\infty
       \frac{\langle S_t(0)\rangle_{\rm vac}}{t^{q+1}}\,dt .           \tag{3}
$$
Apply the first equality of (1) at each field for almost every $t$, integrate the eigenvalue tails, and then use Tonelli. Values at exact crossings do not affect this calculation. For $q=1$ this is a necessary and sufficient criterion for uniform absolute control of the full matrix at fixed physical rank. In finite dimension the trace norm is bounded by the sum of the absolute matrix entries, and dominates the norm of any unit-row reading. If all complex row components can be tested against all bounded fine gauge spectators, each absolute entry integral can be recovered using its measurable phase. For a gauge-invariant subclass the full matrix criterion is sufficient. The bounded blocking contact and the unitary charge and chirality matrices do not affect uniformity. The part with $t\ge1$ in (3) is at most $r$. The remaining test is an ordinary expectation of negative-eigenvalue counts at the *physical point* $x=0$, at arbitrarily small positive $t$. Equation (2) averages over $x$ and cannot replace this test.

### The positive full terminal source, including vacuum-null fields

At any admitted field let $\Pi_0$ project onto $\ker D$, $d=\dim\ker D$, and $H=Q_b\ker D$ with dimension $d'$. Let $B_*$ be the compression of $Q_b A^+Q_b^*$ to $H^\perp$, where $A^+$ is the inverse on the kernel complement and zero on the kernel. Then for almost every $t>0$
$$
 S_t(0)=d'+\#\{\lambda\in\operatorname{spec}B_*:|\lambda|>1/t\}.
                                                                    \tag{4}
$$
Remove the common nullspace $\ker A\cap\ker Q_b$ from the fine space; it contributes zero to both negative counts. On the remaining fine kernel of dimension $d'$ the compression of $P$ is strictly positive. For sufficiently small nonzero real $t$, the Schur complement of the invertible hard block in $A+tP$ on this kernel is $tP|_{\ker A}+O(t^2)$ in compressed-matrix notation. Hence on the remaining space $\det(A\pm tP)$ is a nonzero polynomial in $t$ and has only finitely many zeros. At any other $t$ one may replace the kernel eigenvalues of $A$ by $\epsilon>0$ and let $\epsilon$ decrease to zero without changing the two endpoint counts in the limit.

For this invertible replacement its compressed inverse is $\epsilon^{-1}Q_b\Pi_0Q_b^*+Q_b A^+Q_b^*$. On $H$ the first coefficient is positive definite. For either fixed real threshold $\pm1/t$, subtract that threshold and eliminate the $H$ block. Its $d'$ positive eigenvalues remain positive as $\epsilon$ decreases, and the Schur complement tends to $B_*\mp t^{-1}1$ since the inverse of the $H$ block tends to zero. Avoid the finitely many thresholds in the spectrum of $B_*$ and apply (1). This proves (4) including kernels which the physical rows detect only partially.

For $d'<d$ the original full physical top $T_b$ vanishes, since the fine integral omits a Grassmann variable. For $d'=d$ put $a=c_b^2+2c_b/b>0$. The [original saturation formula, (5)](terminal_spectral_window.md) with the unfiltered rows gives the following equality:
$$
\begin{aligned}
 T_b={}&
 \left(\prod_{\substack{\sigma>0\\{\rm fine\ singular\ values}}}
             \sigma^{1/2}\right)
 b^{-d/2}\det\nolimits_H(Q_b\Pi_0Q_b^*)^{1/2}\, a^{(r-d)/4}\\
 &{}\times\exp\!\left\{\frac12\int_0^\infty
          \frac{S_t(0)-d}{t(1+a t^2)}\,dt\right\}.                    \tag{5}
\end{aligned}
$$
The determinant and product on zero-dimensional spaces equal one. To verify the hard factor, $H$ is invariant under chirality and $A^+=b^{-1}D^+\mathrm{chir}$. Consequently $B_*\,\mathrm{chir}$ is the compressed physical fine inverse divided by $b$, with Hermitian part $1/b$ on $H^\perp$: $\operatorname{Re}D^+=1-\Pi_0$ and $Q_b\Pi_0 Q_b^*$ has image $H$. Multiplying the hard contact matrix $c_b1+B_*\,\mathrm{chir}$ by its adjoint gives $a1+B_*^2$. The positive square root of its determinant modulus in the saturation formula thus contributes $\det_{H^\perp}(a1+B_*^2)^{1/4}$. For each real nonzero eigenvalue $\lambda$ of $B_*$,
$$
 \log(1+\lambda^2/a)
 =2\int_{1/|\lambda|}^\infty\frac{dt}{t(1+a t^2)} .
$$
Insert (4) and sum. This proves (5) without a valence displacement of the actual theory. The portion $t\ge1$ in its exponent lies between zero and $(r-d)\log(1+1/a)/4$, uniformly at $b\ge3$. On invertible fields the prefactor apart from $a^{r/4}$ is exactly $p_0$. On fully detected charged fields the original kernel determinant and the positive fine product remain in the integral. Bounding the resulting exponential of weak-perturbation crossings on the massless trajectory, with these charged weights in the same $Z_0$ units, is still required for C14.

Signed by OpenAI Codex.
