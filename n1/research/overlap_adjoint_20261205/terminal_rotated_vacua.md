# Positive quadrature by rotated reference vacua for the physical terminal source

Issue #305, adjoint overlap C14. Li Botao, operator. OpenAI Codex, derivation. Input main __6a640de4193ec6828ac76b9bef6a998e3b3f855b__. We use the [original massless occupation law, equations (1)–(4)](chiral_occupation_source_integral.md). The construction gives an exact positive average over reference planes and the least possible maximal angle in any such representation valid on all terminal planes.

### Charged and neutral reference planes

Write $q=r/4=3\cdot32^4$ for the quaternionic dimension of either terminal chirality and $x=x_b=2/(b+1)$ for the physical strength on a fine lattice of side $N=32b$. Fix a gauge field $U$. Let $A$ consist of all positive chiral fine coordinates orthogonal to the transported terminal space, and let $W$ be the isometry onto the original positive Wilson subspace. An exact exterior match requires terminal quaternionic rank $k=q-\nu/2$, where $\nu$ is the overlap index. The centered source density $F_U(x)$ is the probability of a matched exterior weighted by $x$ per terminal mismatch. It vanishes for $k\notin[0,2q]$.

For a terminal $k$-plane $R$, let $V_R$ be an isometry onto $A\oplus R$ and write $p_R(U)=\det_{\mathbb C}(V_R^\dagger W)$. Both isometries are quaternionic. The determinant in their paired complex frames is nonnegative and equals the Moore determinant of $W^\dagger V_RV_R^\dagger W$, the product of its quaternionic eigenvalues. This follows from the singular value decomposition over the quaternions, since both unitary factors have complex determinant one. In particular $p_R$ is the original probability of exact occupation of $A\oplus R$ when measured in an adapted orthonormal frame.

Set $m=\max(0,k-q)$ and $n=\min(k,2q-k)$. Independently permute the $q$ positive and the $q$ negative physical terminal frame lines with uniform probabilities. Take both lines from each of the first $m$ pairs. In each of the next $n$ pairs take one line spanned over the quaternions by
$$
 \cos\theta_i\,v_i^+ + \xi_i\sin\theta_i\,v_i^- ,
$$
where $v_i^\pm$ are the permuted orthonormal frame vectors for that pair and each $\xi_i$ independently takes $+1,-1$ with equal probability. All unused pairs are empty. This defines $R$ with rank $2m+n=k$. Take $\tan^2\theta_i=x^2\lambda_i$, $0\le\theta_i<\pi/2$, where the positive numbers $\lambda_i$ satisfy
$$
 \prod_{i=1}^n(1+\lambda_i t)
 =\binom qn^{-1}
 \sum_{\substack{0\le j\le n\\\mathrm{negative\ choices}}}
 \binom qj\binom q{n-j}t^j .                                          \tag{1}
$$
For $n=0$ the product is one. For $n>0$, the numerator is $(1-t)^n P_n^{(q-n,q-n)}((1+t)/(1-t))$. Indeed the binomial expansion of this Jacobi polynomial in $((z-1)/2)^j((z+1)/2)^{n-j}$ has coefficients $\binom qj\binom q{n-j}$, as follows by the product rule in Rodrigues' formula. Its orthogonality against every polynomial of degree less than $n$ with weight $(1-z^2)^{q-n}$ on $(-1,1)$ follows by integrating the $n$ derivatives of $(1-z^2)^q$ by parts. All boundary terms vanish. Multiplying by the product of the linear factors at its interior sign changes would give a fixed-sign integrand with nonzero integral if it had fewer than $n$ sign changes. Hence all $n$ roots are distinct in $(-1,1)$. They map to strictly negative finite $t=(z-1)/(z+1)$, proving (1).

### Exact positive integral

Set $j$ equal to the number of mixed lines selected from the negative frame after expanding the minor. Each mixed line supplies two complex rows to $V_R^\dagger W$. Multilinearity of its determinant and the independent fair sign annihilate the terms taking only one of these two rows from the negative line. The two surviving choices carry probabilities $\cos^2\theta_i$ and $\sin^2\theta_i$. This argument requires no invertible minor. Conditional on $j$, independent permutations make the occupied positive and negative subsets uniform with their respective counts $m+n-j$ and $m+j$. Their number is
$$
 \binom q{m+n-j}\binom q{m+j}=\binom qj\binom q{n-j}.
$$
The probability of $j$ has generating polynomial $\prod_i(1+x^2\lambda_i z)/(1+x^2\lambda_i)$. Each individual coordinate pattern therefore receives weight $x^{2j}/\sum_{\ell}\binom q\ell\binom q{n-\ell}x^{2\ell}$, where $\ell$ ranges over the possible negative choices. Its mismatch count is $q-(m+n-j)+(m+j)=|q-k|+2j$. Thus, including exterior failures and vacuum-null fields,
$$
 F_U(x)=x^{|q-k|}
 \left(\sum_{\substack{0\le j\le n\\\mathrm{negative\ choices}}}
 \binom qj\binom q{n-j}x^{2j}\right)\mathbb E_R p_R(U).              \tag{2}
$$

Let $d\mu_\beta$ denote the original unnormalized gauge measure. Integrating (2) over all fields gives the physical terminal top coefficient $Z_T$ in units of the original massless partition integral $Z_0$,
$$
 \frac{Z_T}{Z_0}=
 \left(\frac{1+b^{-1}}2\right)^{r/2}
 \frac{1}{Z_0}\int F_U(x_b)\,d\mu_\beta(U).                           \tag{3}
$$
For fixed $q$ the parenthesis in (2) lies between $\binom qn$ and $\binom{2q}n$, and the prefactor in (3) lies between $2^{-r/2}$ and one for $b\ge1$. The list of permutation and sign choices is finite and has cutoff-independent positive weights. Thus the [fixed-resolution criterion](terminal_normalization_equivalence.md) is equivalent to uniform boundedness of each
$$
 \frac{x_b^{|\nu|/2}}{Z_0}\int_{\nu}p_R(U)\,d\mu_\beta(U)
 \qquad (0\le q-\nu/2\le2q).                                         \tag{4}
$$
Here each choice prescribes a field-dependent rotated frame by the original transport rule. In the neutral sector $R$ at $x=0$ is the original positive terminal plane. At nonzero index there are $|q-k|$ forced changes of chirality occupation already at zero angle. No background vacuum is divided out in (4).

### Optimal maximal angle for universal positive quadrature

Consider any probability mixture of terminal $k$-planes reproducing the same normalized weights on every coordinate terminal $k$-plane. Reading just the count of occupied negative lines in those coordinate tests gives the same count polynomial as above. To see the constraint on each reference, let $B$ be any terminal isometry onto that reference and $P_-$ the negative terminal projection. Its negative-count polynomial at argument $z$ is the Moore determinant of $1+(z-1)B^\dagger P_-B$ for $z\ge0$, continued as a polynomial. The compression has at least $m$ eigenvalues one and at least $m$ eigenvalues zero by dimension. Removing exactly these forced factors leaves
$$
 z^m\prod_{i=1}^n(1-s_i+zs_i),
$$
where the remaining $s_i=\sin^2\theta_i$ include any further endpoint eigenvalues. These are the nonforced angles to positive chirality, including any further right angles. If $n>0$, $x>0$ and all their odds $s_i/(1-s_i)$ are bounded by $M<\infty$ almost surely, the reduced product after removing $z^m$ is positive for $-1/M<z<0$ (for $M=0$, for every negative $z$). Its expectation is positive there as well. The required reduced polynomial is $\prod_i (1+x^2\lambda_i z)/(1+x^2\lambda_i)$ and has a zero at $-1/(x^2\max_i\lambda_i)$. Hence $M\ge x^2\max_i\lambda_i$. Equation (1) attains this bound. This optimality is a statement about all coordinate tests on terminal planes. Its proof requires no claim that a gauge configuration realizes each of those tests.

In the neutral sector $n=q\ge1$, (1) gives $\sum_i\lambda_i=q^2$ and $\sum_{i<j}\lambda_i\lambda_j=\binom q2^2$ over the mixed lines. Since $\sum_i\lambda_i^2\le(\max_i\lambda_i)\sum_i\lambda_i$, it follows that
$$
 \frac{q^2+2q-1}{2}\ \le\ \max_i\lambda_i\ \le\ q^2.                 \tag{5}
$$
The least achievable maximal angle tends to zero along a varying resolution precisely when $qx_b\to0$. For fixed resolution the optimal rotation vanishes with $x_b$, but (4) compares its integrated vacuum probability with an increasingly small original vacuum probability. The unrestricted estimate in (4) remains open.

[Exact finite replay](check_terminal_rotated_vacua.py)

Signed by OpenAI Codex.
