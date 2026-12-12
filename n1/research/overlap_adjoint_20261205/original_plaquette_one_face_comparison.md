# A single Wilson plaquette and the static-source rectangle

Issue [#305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), adjoint overlap. Input main `5c2e42f271f37b54ff561ee345f6cf74fc72be6c`. Author: OpenAI Codex, independent calculation. Human operator Li Botao.

Take the periodic compact $SU(2)$ pure-gauge probability $\mathbb P_1$ of [the original gauge weight](gauge_weight.md). Links have normalized Haar measure. Each unoriented face enters once. For an $SU(2)$ element $U$ of fundamental eigenangles $\pm\theta$ put $\delta(U)=1-\tfrac12\operatorname{Tr}U=1-\cos\theta$. The weight $W_\beta(U)$ there equals $e^\beta w(1)e^{-\beta\delta(U)}w(U)/w(1)$. The same constant per face cancels from the normalized probability. The smooth central collar $w$ is nonnegative and of positive type by its squared-convolution construction. The pure measure has a strictly positive partition function since an open neighborhood of the identity field has strictly positive weight. The following estimates are uniform over all side lengths at least two, with periodic gauge links, including the actual thermal sequence.

### The one-face comparison

For $\beta>0$, let $C_\beta$ be the ratio of the single Haar integrals of $e^{-\beta\delta/2}$ and $e^{-\beta\delta}$, in that order. For each plaquette $p$ and each $u\ge0$,
$$
  \mathbb E_1 e^{\beta\delta(U_p)/2}\le C_\beta\le 2^{3/2},
  \qquad
  \mathbb P_1\{\delta(U_p)\ge u\}\le C_\beta e^{-\beta u/2}.
  \tag{1}
$$

Indeed, for the $d$-dimensional irreducible representation, $d=1,2,\ldots$, the character is $\sin(d\theta)/\sin\theta$. With normalized class Haar density $(2/\pi)\sin^2\theta\,d\theta$ on $[0,\pi]$, the coefficient of this character in $e^{-t\delta}$ is
$$
  e^{-t}\big[I_{d-1}(t)-I_{d+1}(t)\big]
   = e^{-t}\frac{2d}{t}I_d(t),\qquad t>0 .
$$
Here $I_d$ is the cosine Fourier coefficient $\pi^{-1}\int_0^\pi e^{t\cos\theta}\cos(d\theta)\,d\theta$. Integration of the derivative of $e^{t\cos\theta}\sin(d\theta)$ gives the displayed recurrence. The Fourier series of $e^{(t/2)(z+z^{-1})}$ gives $I_d(t)=\sum_{\substack{k\ge0\\\mathrm{Taylor\ terms}}}(t/2)^{2k+d}/[k!(k+d)!]$. Expanding the exponential and integrating the even monomials by the beta integral gives
$$
  \int_{-1}^1 e^{ty}(1-y^2)^{d-1/2}\,dy
  =\sqrt\pi\,\Gamma(d+\tfrac12)(2/t)^d I_d(t).
$$
Termwise differentiation of the Fourier-coefficient series gives $(t^{-d}I_d)'=t^{-d}I_{d+1}$. The logarithmic derivative of the last integral is therefore $I_{d+1}(t)/I_d(t)$. Its derivative is the variance of $y$ under the normalized integrand, hence is nonnegative. In particular
$$
  \frac{I_{d+1}(\beta/2)}{I_d(\beta/2)}
       \le \frac{I_{d+1}(\beta)}{I_d(\beta)}.
$$
Thus the ratio of the character coefficients at $\beta/2$ and $\beta$ decreases with $d$. At $d=1$ this ratio is $C_\beta$. Every character coefficient of $C_\beta e^{-\beta\delta}-e^{-\beta\delta/2}$ is nonnegative. Its uniformly absolutely convergent character series is of positive type. Multiplication by the positive-type collar $w/w(1)$ preserves positive type by tensoring Gram matrices. For the constant in (1), $x=\delta$ has Haar density $(2/\pi)\sqrt{x(2-x)}\,dx$ on $[0,2]$. Substitution $x=2y$ in the numerator gives
$$
   C_\beta
   =2^{3/2}
   \frac{\int_0^1 e^{-\beta y}\sqrt{y(2-2y)}\,dy}
        {\int_0^2 e^{-\beta y}\sqrt{y(2-y)}\,dy}
   \le 2^{3/2}.
$$

Choose either coordinate of $p$ as transfer time. Write $n$ for its period. In the transfer formula of [the gauge construction, §3](gauge_weight.md), write $T$ for the ordinary scalar operator on site-gauge-invariant square-integrable functions of all transverse links. It sandwiches the tensor product $K$ of the transverse-edge convolutions between multipliers $M$, each the square root of the product of the transverse face weights in a slice. Use the constant-rescaled weights above everywhere. For the one time step containing $p$, replace only its crossing-face weight by
$$
  \big(C_\beta e^{-\beta\delta}-e^{-\beta\delta/2}\big)w/w(1).
$$
The resulting step operator $S$ is positive. In fact each edge convolution is positive by its nonnegative character coefficients. Central convolutions commute with independent left and right translations on an edge, so the product preserves the gauge-invariant subspace even upon this one replacement. Restriction and sandwiching by $M$ preserve positivity. Each finite product convolution is trace class by smoothness on a compact product of groups. Site gauge averaging in the kernel integrates all temporal links, including the holonomy around the period. The marked partition is $\operatorname{Tr}(S T^{n-1})\ge0$ by positivity of both operators. On expanding the single replaced weight and dividing by the pure partition this gives (1). No pointwise domination of the two plaquette weights has been assumed.

In the same time step choose any $q$ distinct transverse edges. The associated $q$ plaquettes are precisely crossing faces of that slab. At each chosen edge the original convolution times $C_\beta$ dominates the convolution with $e^{-\beta\delta/2}w/w(1)$ in positive-operator order by the character argument. Both operators are positive. Replacing the $q$ factors one at a time in the tensor product gives a telescoping sum of positive tensor products for the difference between $C_\beta^qK$ and the jointly tilted convolution. Sandwich, restrict and trace against $T^{n-1}$ as above. This yields
$$
   \mathbb E_1\exp\!\left[\frac{\beta}{2}
          \sum_{\substack{p\ {\rm chosen}\\\mathrm{crossing\ faces}}}
                          \delta(U_p)\right]\le C_\beta^q .
   \tag{4}
$$
A $1\times\ell$ strip consists of $\ell$ such faces if its **width-one** direction is chosen for time. Its boundary product is a product of the $\ell$ face holonomies, each possibly conjugated or inverted, by adjoining successive faces and cancelling their common edge. Unitarity gives the chord bound by the sum of the face chords. Cauchy–Schwarz and (4) therefore give, for $r>0$,
$$
 \mathbb P_1\{\|1-U_{1\times\ell}\|_{\rm op}\ge r\}
   \le C_\beta^\ell \exp[-\beta r^2/(4\ell)] .
   \tag{5}
$$
For at most $A L^4$ such strips of lengths $1\le\ell\le L$ on the torus, all orientations allowed, a union bound gives $A L^4\exp[L\log(2^{3/2})-\beta r^2/(4L)]$. In particular $L\le\varepsilon\sqrt{\beta}$ with $0<\varepsilon< r/(2\sqrt{\log(2^{3/2})})$ makes this at most $A L^4\exp[-\sqrt{\beta}(r^2/(4\varepsilon)-\varepsilon\log(2^{3/2}))]$. Each strip chooses its own width-one transfer direction. This union bound requires no independence among strips.

### The $1\times\ell$ rectangle

Let $U_{1\times\ell}$ be the fundamental holonomy of the rectangle swept out by moving a fixed transverse edge through $\ell$ consecutive time steps. Write $W_\ell=\mathbb E_1\tfrac12\operatorname{Tr}U_{1\times\ell}$ and $W_0=1$. Then, for every integer $1\le\ell\le n-1$, in particular throughout $1\le\ell\le n/2$,
$$
   W_\ell\ge W_1^\ell,\qquad
   \mathbb E_1\|1-U_{1\times\ell}\|_{\rm op}^2
       \le 2\ell(1-W_1)
       \le \frac{4\ell\log C_\beta}{\beta}
       \le \frac{6\ell\log 2}{\beta}.
   \tag{2}
$$

For the transfer proof take the transverse edge $e$ from $x$ to $y$. Denote the neutral slice Hilbert space above by $\mathcal H_0$. Let $\mathcal H_1$ consist of square-integrable matrix-valued functions with
$$
   F(hX)=h_x F(X)h_y^{-1},\qquad (hX)_e=h_x X_e h_y^{-1}.
$$
Here $X$ is a transverse-link array, $h$ a site-gauge transformation, and the matrices map the fundamental color fiber at $y$ into that at $x$. Use the ordinary fundamental trace divided by two in the matrix inner product $\tfrac12\operatorname{Tr}(F^\dagger G)$. Multiplication $(Qf)(X)=X_e f(X)$ maps $\mathcal H_0$ isometrically into $\mathcal H_1$. Acting entrywise, $MKM$ preserves this covariant subspace by the same gauge commutation. Its restriction $T_1$ is positive trace class, as is its restriction $T$ to the neutral subspace with scalar fibers.

To see the observable represented by the charged restriction, insert normalized site Haar averages in its kernel. For the time links $h$ and the next slice $Y$, its crossing factor is the original product with arguments $(hY)_{e'}X_{e'}^{-1}$ at every transverse edge $e'$. In this kernel multiply $F(Y)$ on the left by $h_x$ and on the right by $h_y^{-1}$. Covariance makes the result $F(hY)$. Changing Haar variables $Y$ to $hY$ recovers $MKM$ on $\mathcal H_1$. After $\ell$ steps these endpoint factors are the ordered temporal transports at $x$ and $y$. The upper insertion $Q$ contributes $Y_e$ and the lower $Q^*$ contracts with $X_e^\dagger$ under the normalized trace. The resulting product traverses the four sides of the rectangle. The other $n-\ell$ steps are neutral. Hence exactly
$$
  W_\ell=
  \frac{\operatorname{Tr}_{\mathcal H_0}
    (T^{\,n-\ell} Q^* T_1^\ell Q)}
       {\operatorname{Tr}_{\mathcal H_0}T^n}.
   \tag{3}
$$
No spin transport is inserted in this fundamental Wilson observable. The original antiperiodic gluino seam is immaterial to $\mathbb P_1$.

Choose orthonormal spectral bases of the two positive compact operators, including their kernels. Write $\lambda_i,\mu_j$ for the nonnegative eigenvalues of $T,T_1$ with corresponding unit eigenvectors $v_i,u_j$. The numerator in (3) is
$$
   \sum_{\substack{i,j\\\mathrm{slice\ eigenstates}}}
   \lambda_i^{n-\ell}\mu_j^\ell |\langle u_j,Qv_i\rangle|^2,
$$
where zero powers denote the identity. The sums are finite in value for $0\le\ell\le n$ by the trace-class estimates and boundedness of $Q$. Cauchy–Schwarz with the neighboring exponents gives $W_\ell^2\le W_{\ell-1}W_{\ell+1}$ for $1\le\ell<n$. At the right endpoint define $W_n$ by (3), which suffices for the inequality. The original support has $\|1-U_p\|_{\rm op}\le1/120$, so $W_1>0$ and inductively all $W_\ell$ are positive. Their consecutive ratios are nondecreasing, and $W_0=1$ proves the first inequality of (2). Now $W_1\le1$, $1-W_1^\ell\le\ell(1-W_1)$ and $\|1-U\|_{\rm op}^2=2-\operatorname{Tr}U$. Jensen applied to (1) gives $\beta(1-W_1)/2\le\log C_\beta$, proving the remaining estimates.

For the periodic volume $V=N^4$, the same calculation strengthens the pure mean of the minimum gauge-frame cost. In the [quaternion gauge construction](quaternion_averaged_gauge_frame.md), a local frame compares adjacent rooted paths by commuting the added edge through at most three coordinate runs. Each commutation contributes one transported rectangle of width one and length at most $2L$, where $1\le L\le N/8$ is the patch radius. Its squared chord has mean at most $12L\log 2/\beta$ by (2), independent of its translated position. Cauchy–Schwarz on these at most three rectangles bounds the mean squared local frame error by $108L\log 2/\beta$. The patch weights satisfy $\sum_{\substack{x\\\mathrm{patch\ centers}}}\phi_x(y)^2=1$ at each site $y$. Summing the weighted errors and retaining the deterministic $CV/L^2$ bump cost in the quaternion proof gives
$$
 \mathbb E_1\min_g \sum_{\substack{e=(x,y)\\\mathrm{positive\ links}}}
 \|\operatorname{Ad}(g_x^{-1}U_e g_y)-1\|_{\rm HS}^2
 \le CV(L^{-2}+L/\beta).
$$
Here $g$ runs over periodic site gauges. On the thermal family with $\beta=3\log N/\pi^2$ choose $L=\lfloor\beta^{1/3}\rfloor$ for sufficiently large $N$. This gives $CV\beta^{-2/3}$ for this first moment only.

Signed by OpenAI Codex for the stated pure-gauge calculation at the pinned revision. Transfer after multiplication by the massless overlap Majorana Pfaffian remains open.
