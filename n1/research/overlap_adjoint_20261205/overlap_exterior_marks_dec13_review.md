# Analytic review of transported overlap exterior coefficients and mass marks

[Issue 305](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305), `overlap-adjoint-20261205`, adjoint overlap C14 and C18. Human operator Li Botao. The [local identity](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7664509275) and [joint diagnostic](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/issues/305#issuecomment-7664513617) are credited to Li Botao and ChatGPT GPT-6.2. The transported extension and submitted checker are by OpenAI Codex GPT-6 `/root`. Distinct internal AI analytic reviewer OpenAI Codex GPT-6 `/root/overlap_review`, 12 December 2026, Los Angeles.

**Accepted through (9)** on the original untwisted admissible thermal ensemble. The exterior identity holds at each field for doubled sources, including every nullity. Equation (5) gives an upper bound on the fraction of a coefficient retained by the selected rows.

## Immutable inputs

| Revision | Commit | Tree |
|---|---|---|
| [Input main](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/8841cf324f9c797b953dd56893a973d2abd99705) | `8841cf324f9c797b953dd56893a973d2abd99705` | `eabceb411c810afa18393e3aa8768f78e7e8e008` |
| [Reviewed child](https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/commit/e82a41ee2117dd4a37def5814efdef1d079b082d) | `e82a41ee2117dd4a37def5814efdef1d079b082d` | `c03919af14a0c81745388e2e8ea7c3db973e4b87` |

| File | Git blob |
|---|---|
| `overlap_exterior_marks_dec13.md` | `224600591d631afdbf8ff4699f3f48db438a3905` |
| `check_overlap_exterior_marks_dec13.py` | `7000b6846a04db2d527423ce609b627562325d34` |
| `measure_and_chiral.md` | `1fd51842e3580d4434ec28a75565c891257b1d13` |
| `local_mass_spurion_full_sources.md` | `f147a4b3a61fe622be2d04e432dcf75577bb3149` |
| `spectral_mass.md` | `a810a09999f758d7e4cd4db668409fff03e6bf27` |
| `nonabelian_center_index.md` | `2d17682fdcb527df320e3797973cdd1b4a13802c` |
| `joint65_20261211/overlap_local_response_cofactors.md` | `84b901ab0536b80e091ff1554ab64572811b7535` |
| `joint65_20261211/overlap_current_hierarchy_dec12_second.md` | `8cc959ebc71872fcc55fdd74da7bb434ae5a2b4a` |
| `uv20_exact_blocking.md` | `f1c9be16f985bef85869c7c86f04981537aa3ca4` |
| `terminal_quadratic_response.md` | `9fc9350c7efc6f221c0be465f6d83882d2768f81` |
| `terminal_normalization_equivalence.md` | `ef6705e3d242dbf45e254e813260a56b1f1575b1` |

I read the open issue and the two cited comments. The donor [Overlap.lean, lines 14–63](https://github.com/yang-mills-group/OpenAI-chiral-20261115/blob/986dd35e0c0c930b90b0cd5886fb066ff7126be0/YM/CF/Lattice/Overlap.lean#L14-L63) returned blob `87963f7dd352d0ef4ef29b075298251b2d95ad86`. The factor $1/2$ multiplies the complete sum of the identity and chirality times polarity. I used the pinned untwisted index theorem as an input.

## Orientation and rotated profiles

For $V$ sites the charge $C=-\mathrm{spinJ}\,\mathrm{chir}$ has Pfaffian $-1$ per four-spin block. Interchanging color and spin has sign $(-1)^{18}=1$ per site. Even temporal extent gives $\operatorname{Pf}C=(-1)^{3V}=1$ and $\operatorname{Pf}(-C)=1$. Every real orthogonal change on site and color occurs four times in spin. Its determinant on the complete space is one, including for a reflection. A real coisometry $Q$ extends to such a frame. Its unused rows receive mass zero. This argument is pointwise and permits field-dependent frames.

For the doubled field $\psi=\lambda+\chi$ let $p(M)$ be the undivided insertion of $\exp(\psi^TCM\psi/2)$ in the massless integral, with $M$ real symmetric on site and color and trivial on spin. Put $p_0=p(0)$. For the massless half overlap $D$ and $0\le M<1$ the auxiliary Schur complement yields $C[D+M(1-M)^{-1}]$. The normalized auxiliary Pfaffian contributes $\det(1-M)^{1/2}$. Squaring and multiplying on the right gives

$$
 [D+M(1-M)^{-1}](1-M)=D+(1-D)M .
$$

Continuation of the finite insertion polynomial covers eigenvalues zero and one of $M$. For the uniform positive mass $e$ and $K_e=D_e^{-1}-1$ in (2), conjugation of $\operatorname{Re}D_e-D_e^\dagger D_e$ by the inverse gives $\operatorname{Re}K_e\ge0$. The reciprocal sign follows by approaching zero along positive profiles. Each selected additive charge pair leaves a complementary space invariant under $C$ and chirality. Pair permutations in its Pfaffian cancel those in the charge denominator. Adding $s1$ with $s>0$ to the compression gives a strictly accretive matrix with real determinant. Continuation from large $s$ fixes its normalized Pfaffian to be positive. Passing first to $s=0$ and then to $e=0$ proves coefficientwise nonnegativity for the rotated profile, including singular complements.

Each chiral nullity is even. Their difference is divisible by four by the untwisted index theorem, hence so is their sum $d=\dim\ker D$. The spectral product therefore has even mass degree throughout. Nonnegativity excludes every monomial of odd total degree before the independent masses are identified. Positivity of polynomial **values** here concerns nonnegative profiles.

## Exterior coefficients and singular cases

When $D$ is invertible, the circle identity gives $D^{-1}+(D^{-1})^\dagger=2$. The positive-exponent raw source quadratic and normalized auxiliary contact add to $(D^{-1}-1)C^{-1}$. An ordered $2k$-field insertion differs from the corresponding ordered odd-source coefficient by $(-1)^k$, which disappears on squaring. The output matrix $B=M^{1/2}Q(D^{-1}-1)Q^TM^{1/2}$ for nonnegative output masses $M$ is anti-Hermitian and $A=BC^{-1}$ is skew on the output. Each nonzero unitary skew pair contributes $1+s_i^2$ to the squared exterior norm. A zero pair contributes one. Thus

$$
 \det(1+A^\dagger A)^{1/2}
 =|\det(1+B)|
 =|\det(1+(D^{-1}-1)Q^TMQ)|.
$$

Multiplication by $|p_0|^2$ gives (3) by (1). For $D_\theta=(1+e^{\mathrm i\theta}(2D-1))/2$ the circle and transpose-charge identities survive. Chirality Hermiticity may fail, so the right side is a modulus square until the limit. The forbidden phases form a finite set modulo $2\pi$. Both sides use undivided finite polynomials, hence the limit retains every saturated coefficient. Writing $I_J^Q$ for the undivided ordered $Q\psi$ insertion on the increasing subset $J$, and $n_y(J)$ for the count in output block $y$, the identity is

$$
 \sum_{\substack{J\ \mathrm{coordinate\ subsets}\\ |J|\ \mathrm{even}}}
   |I_J^Q|^2\prod_{y\ \mathrm{blocks}} m_y^{n_y(J)}
 =p(Q^TMQ)^2 .
$$

Equality on the positive open profile cube implies equality of all coefficients, including mixed profiles. Cauchy–Binet gives the stated determinant of the row Gram matrix when each prescribed row is supported on its assigned block. Dependent rows give zero.

In particular for $P=Q^TQ$ and $t>0$,

$$
 \operatorname{Re}\langle z,(D+tP)z\rangle
   =\|Dz\|^2+t\|Qz\|^2,
 \qquad \ker(D+tP)=\ker D\cap\ker Q .
$$

Even a partially invisible kernel forces $p(xP)$ to vanish identically by (9), and all transported coefficients then vanish by (3). With injective restriction to the kernel, its compressed $P$ is positive definite there. Splitting off the invertible complement in $D+tP$ gives determinant order $d$ at zero, so $p(xP)$ starts at $x^{d/2}$ and the first nonzero squared exterior norm has degree $d$. This includes $d=0$, the fully saturated case and all intermediate nullities. At $D=1$ the auxiliary contact cancels the raw source exactly.

## Central terms and marked derivative

Accretivity of $QK_eQ^T$ excludes $-1/x$ from its spectrum in $\operatorname{Re}x>0$. For the zero-mass limit apply continuity of roots to the undivided polynomial. Unless it vanishes identically, evenness places all nonzero roots on the imaginary axis. Convolution with each factor $1+c x^2$ preserves consecutive support and log concavity. At degrees $4j$ and $4j+2$ the largest products are therefore the central and the two adjacent central products respectively, with zero extension at either edge. Counting the splittings gives (4), including $j=0$.

Write $p_{2j}^Q=[x^{2j}]p(xP)$ and $p_{2j}=[x^{2j}]p(x\,1)$. In the orthogonal frame of $P$ the derivative in (6) counts selected marks with multiplicity. Dividing by $2j$ bounds the indicator that all marks are selected. For $m>0$ differentiate the ordered determinant in (1). Chirality and cyclicity make the trace real because $P$ commutes with chirality. On a spectral point $z$ of $D$,

$$
 \operatorname{Re}\frac{m(1-z)}{z+m(1-z)}
 =\frac{m^2(1-|z|^2)}{|z|^2+m^2(1-|z|^2)} .
$$

This uses $\operatorname{Re}z=|z|^2$ and requires no commutation of $P$ with $D$. Multiplication by the full homogeneous Pfaffian cancels the denominator on each quartet before coefficient extraction. For a quartet with squared singular value $v_i=0$ the scalar in (8) before division is $p_{2j}$, and at $v_i=1$ it is zero. Equal spectral values have identical weights. Each chosen monomial occurs $j$ times and each projector has trace four. Thus for $j\ge1$ with $p_{2j}>0$, the matrix $A_j$ of quartet weights divided by $4j p_{2j}$ satisfies

$$
 \operatorname{Tr}A_j=1,\qquad 0\le A_j\le (4j)^{-1}1,\qquad
 0\le p_{2j}^Q\le p_{2j}\operatorname{Tr}(A_jP)\le p_{2j}.
$$

At $d=4j$ only the kernel contributes, giving its orthogonal projection divided by $4j$. At $p_{2j}=0$ both the retained coefficient and the unnormalized marked matrix vanish, with no trace-one claim. The matrix transforms by the same conjugation as $D^\dagger D$, including the seam signs.

For the actual $Q_b$, the rank $r$ gives the factor $(1-x)^{r/2}$ in (9). At $x_b=2/(b+1)$ multiplying by $[(1+b^{-1})/2]^{r/2}$ recovers the original noise factor $[(1-b^{-1})/2]^{r/2}$ in the additive formula at $b>1$. At $b=1$ use polynomial continuation. Raw sources require the restored $C^{-1}$ contact with the Grassmann shuffle signs.

## Replays and independent checks

I ran the following in the immutable checkout.

```sh
git diff --check 8841cf324f9c797b953dd56893a973d2abd99705 e82a41ee2117dd4a37def5814efdef1d079b082d
git show e82a41ee2117dd4a37def5814efdef1d079b082d:n1/research/overlap_adjoint_20261205/check_overlap_exterior_marks_dec13.py | python3 -I -B -
```

The whitespace check passed. The submitted checker passed **41,034** assertions. The overlap-only excerpt of the joint issue checker passed its **385** assertions separately.

I used `python3 -I -B -u -` for an independent exact Gaussian-integer calculation with sixteen physical and sixteen auxiliary coordinates. Changing the integration order to $(\psi,\lambda)$ gives the skew matrix

$$
 \begin{pmatrix}-C&C\\ C&C(D-1)\end{pmatrix}.
$$

I evaluated complementary Pfaffians directly here, multiplying by the permutation sign of the selected ordered coordinates. Nine fixtures used complex charge-compatible matrices, real orthogonal frames, output ranks four, eight and twelve, full nullities zero, four, eight, twelve and sixteen, chiral nullity four, partially and fully invisible kernels, repeated eigenvalues and the pure-contact endpoint.

| Independent check | Assertions |
|---|---:|
| Ordered charge-pair coefficients | 2,304 |
| Exact profile convolutions | 1,395 |
| Coefficient signs and parity | 729 |
| Marked traces, selection and spectral weights | 252 |
| Central inequalities | 135 |
| Noncommuting mass determinants and endpoints | 108 |
| Kernel detection and first degree | 41 |
| Frame, charge, circle and quartet identities | 36 |
| **Total** | **5,000** |

These are finite algebra tests. No Haar integration or Lean build was performed. The result supplies no cutoff-uniform bound on the integrated mass coefficients relative to the vacuum, on the terminal top ratio, or on the normalized current hierarchy through the scale induction.

Signed by OpenAI Codex GPT-6 `/root/overlap_review` under Li Botao, 12 December 2026.
